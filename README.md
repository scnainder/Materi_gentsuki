# Materi Gentsuki — Sumber Pusat

Basis materi resmi Gentsuki untuk ujian SIM 原付 (原動機付自転車) di Jepang. Isinya diolah dari buku persiapan ujian 原付 (157 halaman: aturan lalu lintas, buku hlm. 4–78, plus 8 tryout × 48 soal, buku hlm. 80–159).

## Isi
| File | Isi | Dipakai untuk |
|---|---|---|
| [01-materi-inti.md](01-materi-inti.md) | Semua aturan per bab (A Dasar, B Cara melewati jalan, C Aturan penting, D Berkendara aman) dalam Bahasa Indonesia, plus istilah Jepang | Modul kelas, e-book, skrip video |
| [02-cheatsheet-angka.md](02-cheatsheet-angka.md) | Semua angka yang wajib dihafal dalam tabel | Lead magnet gratis, poster, story IG |
| [03-jebakan-soal.md](03-jebakan-soal.md) | Pola jebakan dan pasangan yang sering tertukar | Konten harian, sesi review sebelum ujian |
| [ebook-part1/](ebook-part1/) | E-book Part 1 (bab 1–10, buku hlm. 12–31) dalam 3 bahasa: Jepang, Inggris, Indonesia + 51 ilustrasi SVG orisinal. Hasil: `ebook-part1/out/ebook-part1-{ja,en,id}.pdf` / `.html` | Sumber ebook di app, potongan konten IG/TikTok |
| [ebook-part2/](ebook-part2/) | E-book Part 2 (bab 11–20, buku hlm. 32–51) 3 bahasa + 41 ilustrasi SVG baru. Hasil: `ebook-part2/out/` | Sumber ebook di app, konten |
| [ebook-part3/](ebook-part3/) | E-book Part 3 (bab 21–30, buku hlm. 52–71) 3 bahasa + 37 ilustrasi SVG. Hasil: `ebook-part3/out/` | Sumber ebook di app, konten |
| [ebook-part4/](ebook-part4/) | E-book Part 4 (bab 31–43, buku hlm. 72–98: papasan, parkir, muatan, 踏切, malam, cuaca, darurat, kecelakaan/gempa, asuransi, prediksi bahaya) 3 bahasa + 34 ilustrasi SVG. Hasil: `ebook-part4/out/` | Sumber ebook di app, konten |
| [ebook-lengkap/](ebook-lengkap/) | **E-book lengkap 43 bab** (gabungan Part 1–4) per bahasa: `ebook-lengkap/out/ebook-lengkap-{ja,en,id}.pdf` (±215–250 hlm. A5). Build: jalankan `build.py` tiap part, lalu `python3 build_full.py && node render_pdf.js` | Arsip PDF lengkap (tidak dijual; ebook dibundel gratis di app member) |
| [rambu-resmi/](rambu-resmi/) | 39 rambu & stiker pengemudi dari **sumber resmi** (MLIT 道路標識一覧 vektor, e-Gov 道路交通法施行規則 別記様式). Dipakai otomatis oleh semua part & aplikasi | Gambar rambu akurat untuk ebook/konten |
| [04-bank-soal.md](04-bank-soal.md) | 384 soal ○/× (8 tryout) beserta jawaban dan alasan | Kuis, tryout berbayar, latihan grup |
| [bank-soal-app/](bank-soal-app/) | Tryout app GS02 T6–T9 (184 soal + 8 ilustrasi), tiap butir dicek ke buku + Rules of the Road; kunci | [04-bank-soal.md](04-bank-soal.md) | 384 soal ○/× (8 tryout) beserta jawaban dan alasan | Kuis, tryout berbayar, latihan grup | sumber di `KUNCI-T6-T9.md` | Bank soal app my.menkyo.me |

## Status: SELESAI (Desember 2026)
- Buku hlm. 12–98 (bab 1–43) sudah diolah semua, dalam 3 bahasa (ja/en/id), dengan ±170 ilustrasi orisinal dan rambu resmi.
- Tiap bab dicek **Supervisor** ke foto buku, plus **Language checker**. Kunci ○/× semua bab cocok dengan buku.
- Ebook TIDAK dijual terpisah — sudah dibundel di app my.menkyo.me (57 sub-bab, 3 bahasa). Arsip PDF: `ebook-lengkap/out/ebook-lengkap-{ja,en,id}.pdf`. Per part ada di `ebook-partN/out/`.
- Isi yang sama sudah masuk ke ebook di aplikasi (repo menkyo-app, bab A–D).

## Build ulang semua
```
./build_all.sh
```

## Catatan
- Soal di 04 sudah diparafrasekan. Jangan menyebar scan atau terjemahan buku secara utuh, karena bukunya berhak cipta. Buat soal latihan sendiri dari aturan di 01–03.
- Aturan bisa berubah (contoh: 特定小型原付 sejak 2023). Cek ulang ke 警察庁 atau 試験場 setempat sebelum merilis materi berbayar.
- Persyaratan dokumen untuk WNA (住民票, 在留カード) dan bahasa ujian berbeda per prefektur. Tambahkan info prefektur target di file terpisah bila perlu.

## E-book Part 1 — cara build ulang
```
cd ebook-part1
python3 illustrations.py   # gambar SVG -> svg/
python3 build.py           # HTML 3 bahasa -> out/
node render_pdf.js         # PDF A5 -> out/ (butuh font fonts-noto-cjk)
```
Teks ada di `content.py` (setiap teks = T(ja, en, id)). Teks ditulis ulang dengan kata-kata sendiri, bukan salinan buku. Foto sumber: `sumber/buku-hlm-*/` (untuk internal, jangan disebar).
