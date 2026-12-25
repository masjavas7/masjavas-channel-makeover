---
name: banner-area-aman
description: Membuat banner channel YouTube 2560x1440 profesional dengan seluruh teks terkunci di area aman tengah 1235x338 agar tidak terpotong di HP, desktop, dan TV.
---

# Skill 05 — Banner Area Aman

## Fakta ukuran

- File banner: **2560×1440**, maks 6 MB.
- Area aman semua perangkat: **1235×338 di tengah persis**
  (x 662–1897, y 551–889). Di luar itu bisa terpotong.
- Desktop menampilkan pita tengah ±2560×423; HP menampilkan crop tengah
  yang jauh lebih sempit. Blok teks tinggi (emblem di atas + judul +
  tagline di bawah) pasti kepotong.

## Formula banner

- Adegan sinematik memenuhi frame (mis. perempuan main gitar di kafe
  senja, golden hour, bokeh), subjek di kanan, gradasi gelap di tengah.
- Blok teks **ringkas, hanya 2 baris**, di pita tengah:
  baris 1 nama channel kapital serif emas besar;
  baris 2 tagline keyword kapital kecil berjarak lebar,
  mis. `ACOUSTIC CHILL ENGLISH • DEEP SLEEP • RAINY CAFE`.
- Emblem monogram kecil **di kiri judul, sejajar**, bukan di atas.
- Palet sama dengan logo profil. Ejaan persis, tanpa teks lain.

Prompt siap isi: `templates/prompt-banner.txt`.

## Kunci area aman (wajib)

Model gambar hampir selalu membuat teks terlalu lebar/tinggi. Jangan
percaya prompt saja — kunci dengan tools:

```bash
python3 tools/banner_safe_area.py banner-mentah.jpg banner-final.jpg
```

Tools ini mengecilkan desain (skala 0,68, geser +50px) di atas latar
blur gelap dari gambar yang sama, lalu menulis preview crop area aman
dan crop desktop. Periksa kedua preview: seluruh teks + emblem harus
utuh di dalam crop area aman sebelum ditunjukkan ke pemilik.
