---
name: thumbnail-formula-tracklist
description: Membuat thumbnail YouTube musik 1280x720 sekali generate (gambar + teks utuh) dengan judul raksasa 3 baris dan tracklist 15 kiri + 15 kanan, adegan berbeda per video, QA ejaan per karakter.
---

# Skill 03 — Thumbnail Formula Tracklist

Thumbnail adalah pintu masuk pertama. Thumbnail tanpa tracklist/playlist
lagu **ditolak** untuk channel playlist: penonton harus melihat isi
playlist-nya langsung dari thumbnail.

## Formula visual (wajib)

- **Sekali generate utuh**: gambar + semua teks dalam satu generasi model
  gambar. Dilarang overlay teks sendiri (PIL/editor) di atas gambar polos.
- Ukuran akhir **1280×720**, JPEG **< 2 MB**.
- Judul raksasa bold italic condensed di tengah atas, 3 baris:
  baris 1 keyword warna kuning terang, baris 2 keyword putih,
  baris 3 `= {TAHUN} =`, drop shadow tebal.
- **Tracklist 15 kiri (rata kiri) + 15 kanan (rata kanan)**, cermin
  seimbang; format kanan `Judul Lagu.01` sampai `.15`.
- Visual ultra detailed photorealistic, cinematic golden hour, creamy
  bokeh, shallow depth of field, light particles.
- **Adegan/orang/setting berbeda per video** — template yang sama adalah
  sinyal konten berulang.
- Watermark logo inisial channel di tengah bawah (mis. emblem `FM` +
  nama channel script).
- Tanpa logo platform, tanpa teks ekstra di luar formula.

Prompt siap isi: `templates/prompt-thumbnail.txt`.

## Sumber tracklist (kejujuran)

Urutan sumber yang sah:

1. Manifest/tracklist riil isi video (paling baik).
2. Chapter terverifikasi dari deskripsi lama yang cocok dengan durasi.
3. Tracklist yang pernah tampil di thumbnail lama channel itu sendiri,
   dideduplikasi dan dibersihkan — **dengan catatan jujur ke pemilik**
   bahwa ini belum terverifikasi sebagai isi audio riil.

Jangan pernah mengarang judul lagu dari pool umum.

## QA sebelum tunjukkan ke pemilik

- Ejaan setiap judul lagu di tracklist diperiksa per karakter.
- Judul 3 baris tidak pecah jadi 4 baris; tahun benar.
- Tidak ada teks garbled (dashboard, papan, kemasan sering rusak —
  hindari permukaan berteks di adegan).
- Maksimal **2 generasi** per thumbnail; bila gagal dua kali, ganti
  adegan/sudut, jangan bakar kuota.
- Buat contact sheet semua thumbnail untuk persetujuan sekaligus
  (Gate 2), lalu sheet thumbnail live sesudah terpasang.
