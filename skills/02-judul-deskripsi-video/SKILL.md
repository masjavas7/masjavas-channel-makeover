---
name: judul-deskripsi-video
description: Menulis ulang judul dan deskripsi video playlist musik dengan formula keyword + tahun + format + dua lagu hit, deskripsi berisi playlist lagu jujur, tanpa klaim menyesatkan.
---

# Skill 02 — Judul & Deskripsi Video

## Formula judul

```
{Keyword} {Tahun} 🔥 {Format} 🎧 {Hit1}, {Hit2}
```

Contoh nyata:

- `Acoustic Chill English 2027 🔥 Playlist Guitar Santai 🎧 Someone You Loved, Perfect`
- `Deep Sleep Acoustic Guitar 2027 🔥 Playlist Tidur Nyenyak 🎧 Chill Vibes, You Are The Reason`
- `Rainy Cafe Acoustic Chill 2027 🔥 Playlist Kafe Santai 🎧 Someone You Loved, Perfect`

Aturan:

- Keyword berbeda per video (sudut/use-case berbeda: deep sleep, rainy
  cafe, morning coffee, golden hour, late night drive, dst).
- Hit1/Hit2 adalah lagu yang benar-benar ada di playlist video itu.
- Panjang wajar ±58–70 karakter, tidak ada kata gantung, tidak ada klaim
  durasi yang tidak sesuai durasi riil.
- Judul antarvideo tidak boleh identik atau hanya beda satu kata.

## Kerangka deskripsi

Lihat `templates/deskripsi-video.md`. Urutannya:

1. Baris pembuka: keyword + tahun + format + use-case + dua hit.
2. Paragraf singkat sesuai tema video (bahasa audiens utama).
3. `🎵 Playlist lagu:` lalu daftar bernomor 01–15 (atau sesuai isi riil).
4. Ajakan subscribe/komentar yang wajar.
5. Kredit kurasi channel.
6. Catatan hak cipta/Content ID yang jujur.
7. Maksimal 3 hashtag relevan.

## Larangan

- Chapter/timestamp karangan. Chapter hanya bila timestamp terverifikasi
  dari isi riil dan tidak melebihi durasi.
- Keyword spam, daftar tag tersembunyi, klaim "no copyright" palsu.
- Menyalin deskripsi yang sama persis ke semua video; tema dan playlist
  tiap video harus tercermin.
