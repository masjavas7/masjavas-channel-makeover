# MASJAVAS Channel Makeover

Repo publik berisi **skill, template, dan tools untuk agent AI** (dan manusia)
yang ingin mengaudit dan memperbaiki channel YouTube musik/playlist secara
menyeluruh: judul, deskripsi, thumbnail, logo profil, banner, deskripsi
channel, dan keyword channel.

Metode ini lahir dari pekerjaan nyata pada 25 Desember 2026: audit channel
**Faded Melody** (@FadedMelody4) yang berisiko konten berulang tinggi,
lalu perbaikan 8 video publik + profil channel sampai terverifikasi live.
Contoh sebelum–sesudahnya ada di [`examples/faded-melody/`](examples/faded-melody/).

> Judul + thumbnail + deskripsi adalah nyawa sebuah channel: pintu masuk
> pertama sebelum video diputar. Pintu masuk itu harus benar-benar hype,
> jujur, dan tidak berulang.

## Alur kerja (7 tahap)

| Tahap | Skill | Hasil |
|---|---|---|
| 1 | [Audit konten berulang](skills/01-audit-konten-berulang/SKILL.md) | Vonis risiko + bukti per video |
| 2 | [Judul & deskripsi video](skills/02-judul-deskripsi-video/SKILL.md) | Judul formula + deskripsi playlist jujur |
| 3 | [Thumbnail formula tracklist](skills/03-thumbnail-formula-tracklist/SKILL.md) | Thumbnail 1280×720, tracklist 15+15 |
| 4 | [Logo profil channel](skills/04-logo-profil-channel/SKILL.md) | Monogram terbaca di ukuran kecil |
| 5 | [Banner area aman](skills/05-banner-area-aman/SKILL.md) | Banner 2560×1440, teks tidak kepotong |
| 6 | [Deskripsi & keyword channel](skills/06-deskripsi-keyword-channel/SKILL.md) | Deskripsi ≤1000, keyword ≤500 karakter |
| 7 | [Terapkan & verifikasi di Studio](skills/07-terapkan-verifikasi-studio/SKILL.md) | Terpasang + terbukti live di publik |

## Clone & install

```bash
git clone https://github.com/masjavas7/masjavas-channel-makeover.git
cd masjavas-channel-makeover
bash install.sh
```

`install.sh` menyiapkan Pillow untuk tools (venv lokal bila perlu) dan
menguji tools-nya. Sesudah itu agent tinggal membaca `AGENTS.md` dan
mengerjakan skill 01 sampai 07 berurutan.

## Untuk agent AI yang meng-clone repo ini

1. Baca [`AGENTS.md`](AGENTS.md) dulu — aturan main dan urutan baca.
2. Kerjakan tahap 1→7 berurutan. Jangan generate gambar sebelum audit selesai.
3. Minta persetujuan pemilik channel sebelum menerapkan apa pun ke channel
   live. Tunjukkan dulu thumbnail/logo/banner hasil generate.
4. Verifikasi hasil akhir dari permukaan publik (halaman channel, oEmbed,
   CDN thumbnail), bukan hanya dari tombol "tersimpan".

## Template & tools

- [`templates/`](templates/) — prompt thumbnail/logo/banner siap isi,
  kerangka deskripsi video & channel, lembar audit, rencana perbaikan.
- [`tools/banner_safe_area.py`](tools/banner_safe_area.py) — mengunci teks
  banner ke area aman tengah + membuat preview crop HP/desktop.
- [`tools/check_image.py`](tools/check_image.py) — cek dimensi & ukuran file
  thumbnail/logo/banner sebelum upload.
- [`tools/keyword_counter.py`](tools/keyword_counter.py) — hitung karakter
  keyword channel (maks 500) dan deskripsi channel (maks 1000).

## Prinsip yang tidak boleh dilanggar

- **Jujur**: jangan karang lagu, chapter, durasi, atau klaim. Tracklist
  hanya dari isi yang terverifikasi; bila sumbernya terbatas, nyatakan
  terus terang kepada pemilik channel.
- **Tidak berulang**: judul identik, thumbnail template sama, dan deskripsi
  salin-tempel adalah sinyal konten berulang. Setiap video harus berbeda
  secara nyata: adegan, keyword, dan susunan lagu.
- **Metadata bukan jaminan YPP**: perbaikan judul/deskripsi/thumbnail
  membersihkan sinyal berulang di metadata, tetapi tidak menyembuhkan isi
  audio/visual yang sama antarvideo dan tidak menghapus Content ID.
- **Pemilik channel memutuskan**: perubahan live, privatisasi, dan aturan
  produksi berikutnya adalah keputusan pemilik, bukan agent.

## Lisensi

MIT — lihat [LICENSE](LICENSE). Gambar contoh adalah milik channel
Faded Melody, disertakan sebagai studi kasus.
