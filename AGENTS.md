# AGENTS.md — Instruksi untuk Agent AI

Kamu adalah agent AI yang meng-clone repo ini untuk memperbaiki sebuah
channel YouTube. Ikuti aturan ini persis.

## Urutan baca wajib

1. `README.md` — gambaran alur 7 tahap.
2. Skill tahap yang sedang kamu kerjakan di `skills/NN-*/SKILL.md`.
3. Template terkait di `templates/` sebelum menulis prompt/teks.
4. `examples/faded-melody/CASE_STUDY.md` sebagai contoh hasil akhir.

Jangan generate gambar dari ingatan sebelum membaca skill tahapnya.
Kesalahan paling mahal dalam pekerjaan ini adalah generate dulu, baca
aturan kemudian.

## Gerbang persetujuan (approval gates)

- **Gate 1 — sesudah audit**: sampaikan vonis + bukti + rencana perbaikan.
  Tunggu persetujuan pemilik sebelum membuat aset.
- **Gate 2 — sesudah generate**: tunjukkan thumbnail/logo/banner hasil
  generate. Tunggu persetujuan sebelum memasang ke channel live.
- **Gate 3 — penerapan**: hanya ubah lingkup yang disetujui (mis. hanya
  video publik; video pribadi jangan disentuh). Jangan ubah visibilitas
  atau setelan lain tanpa perintah eksplisit.

## Aturan kejujuran

- Tracklist, chapter, dan klaim durasi harus berasal dari isi video yang
  terverifikasi. Bila data riil tidak tersedia, katakan apa adanya dan
  tawarkan pilihan; jangan mengarang.
- Jangan menjanjikan lolos YPP/monetisasi. Metadata bersih ≠ isi unik.
- Laporkan kegagalan apa adanya: video mana yang gagal, sebabnya, dan
  pilihan berikutnya. Jangan menyatakan selesai sebelum terverifikasi.

## Verifikasi wajib

Selesai berarti terbukti di permukaan publik:

- Judul: cocokkan lewat oEmbed (`https://www.youtube.com/oembed?url=...`).
- Thumbnail: unduh `https://i.ytimg.com/vi/<id>/maxresdefault.jpg`,
  pastikan 1280×720 dan gambarnya yang baru (cache CDN bisa menampilkan
  yang lama; pakai cache-bust untuk membuktikan).
- Logo/banner: ambil URL `yt3.googleusercontent.com` dari halaman channel,
  pastikan ID gambar berubah dari sebelumnya.
- Deskripsi channel: pastikan teks baru terbaca di halaman channel publik.
- Bila pemilik bilang "tampilannya belum update", percaya layar pemilik:
  itu biasanya cache profil browser. Buktikan dengan hard refresh /
  jendela incognito, jangan membantah dengan data API saja.

## Batas kerja

- Jangan menghapus/privatisasi video tanpa keputusan pemilik.
- Jangan mengubah kata sandi, PIN, atau setelan keamanan.
- Simpan semua aset hasil generate + laporan audit sebagai file, supaya
  pemilik bisa memeriksa dan mengulang pekerjaan ini.
