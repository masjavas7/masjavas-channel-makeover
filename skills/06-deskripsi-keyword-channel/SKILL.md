---
name: deskripsi-keyword-channel
description: Menulis deskripsi channel YouTube maksimal 1000 karakter dan keyword channel maksimal 500 karakter yang mencerminkan niche, use-case, dan keyword video channel.
---

# Skill 06 — Deskripsi & Keyword Channel

## Deskripsi channel (maks 1000 karakter)

Sering kosong — itu temuan audit yang harus diperbaiki. Kerangka di
`templates/deskripsi-channel.md`:

1. Baris pembuka: nama channel + niche utama.
2. Paragraf sambutan + use-case (deep sleep, rainy cafe, morning
   coffee, late-night drive, study, peaceful evening).
3. Daftar isi channel (bullet) sesuai seri video yang benar-benar ada.
4. Ajakan subscribe + pemberitahuan upload berkala (hanya bila benar).
5. Satu baris bahasa kedua bila audiens campuran.
6. Petunjuk kontak bisnis. Maksimal 3 hashtag.

Hitung karakter sebelum pasang: `python3 tools/keyword_counter.py`.

## Keyword channel (maks 500 karakter)

Di Studio: Setelan → Channel → Info dasar → Kata kunci, dipisah koma.
Susun dari keyword video channel sendiri, urutan dari paling utama:

```
acoustic chill english, acoustic guitar playlist, chill acoustic music,
relaxing guitar music, deep sleep acoustic guitar, rainy cafe acoustic,
morning coffee music, late night acoustic, peaceful evening music,
nostalgic chill pop, acoustic cover playlist, study and sleep music,
cafe chill playlist, golden hour acoustic, faded melody
```

(335/500 karakter — sisakan ruang, jangan penuhi dengan spam.)

Aturan: frasa pencarian nyata, bukan nama artis yang tidak ada di
channel, bukan pengulangan kata yang sama dalam banyak variasi.
