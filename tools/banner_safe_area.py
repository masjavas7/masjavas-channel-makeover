#!/usr/bin/env python3
"""Kunci teks banner YouTube ke area aman tengah 1235x338.

Model gambar hampir selalu membuat blok teks banner terlalu lebar/tinggi
sehingga terpotong di HP/desktop. Tools ini mengecilkan desain utuh
(skala 0.68, geser +50px) di atas latar blur gelap dari gambar yang sama,
lalu menulis preview crop area aman dan crop desktop untuk QA visual.

Pakai: python3 tools/banner_safe_area.py banner-mentah.jpg banner-final.jpg
"""
import sys
from PIL import Image, ImageFilter, ImageEnhance

W, H = 2560, 1440
SAFE_W, SAFE_H = 1235, 338
DESKTOP_H = 423
SCALE, SHIFT_X = 0.68, 50


def main(src_path, out_path):
    src = Image.open(src_path).convert("RGB")
    if src.size != (W, H):
        src = src.resize((W, H), Image.LANCZOS)
    back = src.resize((W, H)).filter(ImageFilter.GaussianBlur(60))
    back = ImageEnhance.Brightness(back).enhance(0.55)
    fg = src.resize((int(W * SCALE), int(H * SCALE)), Image.LANCZOS)
    back.paste(fg, ((W - fg.width) // 2 + SHIFT_X, (H - fg.height) // 2))
    back.save(out_path, quality=92)
    stem = out_path.rsplit(".", 1)[0]
    back.crop(((W - SAFE_W) // 2, (H - SAFE_H) // 2,
               (W + SAFE_W) // 2, (H + SAFE_H) // 2)).save(
        stem + "-preview-aman.jpg", quality=92)
    back.crop((0, (H - DESKTOP_H) // 2, W, (H + DESKTOP_H) // 2)).save(
        stem + "-preview-desktop.jpg", quality=92)
    print(f"OK {out_path} + preview aman/desktop")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
