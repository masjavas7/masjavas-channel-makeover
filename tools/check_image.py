#!/usr/bin/env python3
"""Cek dimensi & ukuran file aset channel sebelum upload.

Syarat: thumbnail 1280x720 <2MB; logo persegi >=98x98 <4MB;
banner 2560x1440 <6MB.
Pakai: python3 tools/check_image.py thumbnail|logo|banner file...
"""
import os, sys
from PIL import Image

RULES = {
    "thumbnail": ((1280, 720), 2 * 1024 * 1024),
    "logo": (None, 4 * 1024 * 1024),
    "banner": ((2560, 1440), 6 * 1024 * 1024),
}

kind, files = sys.argv[1], sys.argv[2:]
want, max_bytes = RULES[kind]
ok = True
for f in files:
    im = Image.open(f)
    size = os.path.getsize(f)
    good = size <= max_bytes and (want is None or im.size == want)
    if kind == "logo":
        good = good and im.width == im.height and im.width >= 98
    ok = ok and good
    print(f"{'OK ' if good else 'GAGAL'} {f}: {im.width}x{im.height}, {size} byte")
sys.exit(0 if ok else 1)
