# Studi Kasus: Faded Melody (@FadedMelody4) — 25 Desember 2026

Channel playlist Acoustic Chill English, 8 video publik (durasi ±1 jam
lebih), dikerjakan dalam satu malam: audit → perbaikan → terverifikasi live.

## Temuan audit (skill 01)

Vonis: **risiko konten berulang TINGGI**.

- 3/8 video publik berjudul identik persis.
- 8/8 thumbnail nyaris identik: orang sama, teks sama, tracklist lagu
  terkenal tumpang tindih dan tidak cocok dengan chapter/deskripsi.
- Chapter palsu: timestamp sampai 01:44:33 pada video berdurasi 1:11:49.
- Klaim "[2 Hours]" menyesatkan di 2 video berdurasi ±1:18–1:19.
- 8/8 video berlabel potensi pembatasan penghasilan (Content ID).
- Deskripsi channel kosong; keyword channel kosong.
- Logo lama: satu huruf "F" pucat + tulisan kecil, tidak terbaca kecil.

![Thumbnail lama](thumbnail-lama-sheet.jpg)
![Logo sebelum](logo-sebelum.jpg)
![Banner sebelum](banner-sebelum.jpg)

## Perbaikan

Lingkup disetujui pemilik: hanya 8 video publik (video pribadi tidak
disentuh), hanya judul + deskripsi + thumbnail, lalu profil channel.

1. **Judul** formula `{Keyword} 2027 🔥 {Format} 🎧 {Hit1}, {Hit2}`,
   keyword berbeda per video: Acoustic Chill English, Deep Sleep
   Acoustic Guitar, Rainy Cafe, Golden Hour, Morning Coffee,
   Late Night Acoustic Drive, Midnight Acoustic Strings,
   Peaceful Evening Acoustic.
2. **Deskripsi** baru per video: pembuka keyword, paragraf tema,
   playlist lagu 01–15, ajakan subscribe, kredit kurasi, catatan
   hak cipta, maks 3 hashtag.
3. **Thumbnail** formula tracklist 15+15 sekali generate, adegan
   berbeda per video, emblem FM tengah bawah. Versi pertama tanpa
   tracklist ditolak pemilik dan dibuat ulang — thumbnail playlist
   wajib disertai track/playlist lagunya.
   Catatan jujur: tracklist disusun dari thumbnail lama channel sendiri
   (dideduplikasi), belum terverifikasi sebagai isi audio riil.
4. **Logo** monogram FM emas di latar gelap hangat, nama channel bold.
5. **Banner** 2560×1440, teks 2 baris terkunci area aman tengah
   (skill 05 + `tools/banner_safe_area.py`).
6. **Deskripsi channel** 969/1000 karakter; **keyword** 15 frasa,
   335/500 karakter.

![Thumbnail baru](thumbnail-baru-sheet.jpg)
![Logo sesudah](logo-sesudah.jpg)
![Banner sesudah](banner-sesudah.jpg)

## Penerapan & verifikasi (skill 07)

- Pilot 1 video di YouTube Studio, lalu 7 sisanya satu per satu;
  tiap video terverifikasi "Perubahan disimpan".
- Profil dipublikasikan; keyword disimpan ("Semua perubahan telah
  disimpan" + "Perubahan dipublikasikan").
- Verifikasi publik: judul 8/8 cocok via oEmbed; thumbnail CDN 8/8
  1280×720 versi baru (satu video sempat cache lama, terbukti baru
  dengan cache-bust); avatar/banner ID gambar berubah; deskripsi
  terbaca di halaman publik.
- Di layar pemilik (profil browser khusus) thumbnail sempat tampil
  lama karena cache — diselesaikan hard refresh, bukan bantahan data.

## Sisa risiko (jujur)

Perbaikan metadata membersihkan sinyal berulang dan klaim menyesatkan,
tetapi tidak menghapus Content ID (tetap 8/8) dan tidak menjamin lolos
YPP bila isi audio/visual antarvideo sama. Langkah berikutnya yang
menunggu keputusan pemilik: aturan produksi berikutnya (larang judul
identik/template/chapter karangan), pantau performa H+1/H+7, dan
penilaian isi riil antarvideo.
