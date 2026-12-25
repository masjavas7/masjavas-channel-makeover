---
name: audit-konten-berulang
description: Audit channel YouTube musik/playlist terhadap risiko konten berulang (reused content) dan klaim menyesatkan, menghasilkan vonis berbukti per video sebelum perbaikan apa pun.
---

# Skill 01 — Audit Konten Berulang

## Tujuan

Menilai apakah channel aman dari indikasi konten berulang (kebijakan
monetisasi YouTube / YPP) dan menemukan semua sinyal bermasalah di
judul, thumbnail, dan deskripsi — dengan bukti, bukan perasaan.

## Data yang dikumpulkan

Untuk setiap video **publik** (video pribadi dicatat, tidak diaudit dalam):

- Video ID, tanggal publik, durasi riil, views.
- Judul persis, deskripsi lengkap (termasuk chapter/timestamp).
- Thumbnail (unduh `maxresdefault.jpg`).
- Label di YouTube Studio bila pemilik memberi akses lihat: mis.
  "Potensi pembatasan penghasilan" (Content ID).

## Sinyal risiko yang dicari

1. **Judul identik/nyaris identik** antarvideo.
2. **Thumbnail template sama**: orang/adegan/teks sama, hanya ganti kecil.
3. **Tracklist thumbnail tidak cocok** dengan chapter/deskripsi/isi.
4. **Chapter palsu**: timestamp melebihi durasi riil, atau lagu yang
   disebut tidak ada di video.
5. **Klaim durasi menyesatkan**: "[2 Hours]" pada video 1 jam 18 menit.
6. **Keyword spam**: deskripsi/chapter berisi tumpukan kata kunci playlist
   yang bukan isi video.
7. **Content ID di semua video** + metadata seragam = risiko berlipat.

## Vonis

Tulis vonis satu kalimat (RENDAH / SEDANG / TINGGI) diikuti bukti
terhitung, contoh format:

> Risiko konten berulang TINGGI: 3/8 video berjudul identik persis,
> 8/8 thumbnail nyaris identik, chapter 1 video melebihi durasi riil,
> klaim "[2 Hours]" menyesatkan di 2 video, Content ID 8/8.

Sertakan batas jujur: audit metadata tidak menilai kesamaan audio/visual
antarvideo; itu perlu didengar/dilihat dan keputusan pemilik.

## Keluaran

- Tabel per video: ID, judul lama, masalah, tindakan yang diusulkan.
- Rencana perbaikan sampai selesai (lihat `templates/plan-perbaikan.md`).
- Berhenti di Gate 1: tunggu persetujuan pemilik.
