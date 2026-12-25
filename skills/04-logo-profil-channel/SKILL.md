---
name: logo-profil-channel
description: Membuat logo/foto profil channel YouTube berupa monogram inisial besar berkontras tinggi yang terbaca di ukuran avatar kecil dan aman crop lingkaran.
---

# Skill 04 — Logo Profil Channel

## Diagnosis logo lama

Logo gagal biasanya karena: hanya satu huruf, gradasi pucat kontras
rendah, tulisan nama + tagline kecil tidak terbaca, dan sudut putih
terbuang saat crop lingkaran. Periksa logo lama pada ukuran 48×48 —
kalau tidak terbaca, itu masalahnya.

## Formula logo baru

- Persegi, latar **full-bleed** (tanpa sudut putih), komposisi aman
  crop lingkaran: elemen penting di tengah.
- **Monogram inisial channel** (mis. `FM`) sangat besar, serif elegan,
  warna emas/terang di atas latar gelap hangat (charcoal-plum → amber).
- Motif genre menyatu halus: senar/sound-hole gitar, soundwave tipis.
- Nama channel kapital bold di bawah monogram, ejaan persis.
- Tanpa tagline kecil, tanpa orang, tanpa logo platform, tanpa watermark.
- Ekspor PNG 1024×1024 (syarat YouTube: min 98×98, maks 4 MB).

Prompt siap isi: `templates/prompt-logo.txt`.

## QA

- Kecilkan ke 48×48 dan 98×98: monogram harus tetap dikenali.
- Crop lingkaran: nama channel tidak terpotong di tepi.
- Nyambung dengan banner & thumbnail: palet dan monogram yang sama.
