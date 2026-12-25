---
name: terapkan-verifikasi-studio
description: Menerapkan perbaikan judul, deskripsi, thumbnail, logo, banner, dan keyword lewat YouTube Studio dengan lingkup persis persetujuan pemilik, lalu memverifikasi hasil di permukaan publik.
---

# Skill 07 — Terapkan & Verifikasi di Studio

## Sebelum mulai

- Lingkup tertulis: video mana saja (mis. hanya yang publik), field apa
  saja (judul/deskripsi/thumbnail), profil apa saja (logo/banner/
  deskripsi/keyword). Di luar itu jangan disentuh.
- Semua aset sudah disetujui pemilik (Gate 2) dan file-nya siap di
  folder yang bisa diakses saat dialog pilih file.
- Bila mengendalikan PC pemilik: minta pemilik melepas mouse/keyboard
  selama penerapan; input bersamaan membuat klik ditolak/gagal.

## Urutan penerapan

1. **Pilot satu video dulu**: ganti judul + deskripsi + thumbnail,
   klik Simpan, pastikan muncul "Perubahan disimpan" /
   "Semua perubahan telah disimpan."
2. Lanjut video berikutnya satu per satu dengan resep yang sama,
   verifikasi tersimpan tiap video sebelum lanjut. Bila Studio
   menampilkan masalah simpan, tunggu retry-nya dan buktikan tersimpan.
3. **Profil**: Penyesuaian channel → Profil: Ubah banner (dialog crop →
   Selesai), Ubah foto profil (crop → Selesai), isi deskripsi,
   klik **Publikasikan**.
4. **Keyword**: Setelan → Channel → Info dasar → Kata kunci: tempel
   daftar dipisah koma sampai jadi chip per frasa, klik **Simpan**.
   Konfirmasi: "Semua perubahan telah disimpan" + "Perubahan
   dipublikasikan".

## Verifikasi publik (wajib, lihat AGENTS.md)

Judul via oEmbed, thumbnail via CDN `maxresdefault.jpg`, logo/banner
via URL `yt3.googleusercontent.com` halaman channel, deskripsi terbaca
di halaman publik. Buat contact sheet bukti.

Cache adalah musuh verifikasi: thumbnail/avatar lama bisa tampil dari
cache CDN atau cache profil browser pemilik. Buktikan dengan
cache-bust/incognito/hard refresh, dan laporkan apa adanya bagian mana
yang masih lama di layar pemilik.

## Laporan akhir

Per video: ID + judul baru + link. Profil: logo/banner/deskripsi/
keyword status. Sisa risiko jujur: Content ID, kesamaan isi antarvideo,
dan keputusan yang masih menunggu pemilik (aturan produksi berikutnya,
pantau performa H+1/H+7).
