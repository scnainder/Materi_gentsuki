# rambu-resmi

Gambar rambu lalu lintas (`s-*`) dan marka pengemudi (`mk-*`) yang diambil/dilacak dari sumber resmi pemerintah Jepang, untuk menggantikan gambar buatan sendiri.

## Sumber (diunduh 2026-12-03)

| Sumber | URL | Dipakai untuk |
|---|---|---|
| 国土交通省 (MLIT) 道路標識一覧, PDF vektor 1 halaman A3 | https://www.mlit.go.jp/road/sign/sign/douro/ichiran.pdf | semua `s-*` (dipotong langsung dari vektor, bukan digambar ulang) |
| e-Gov 法令検索 API v2: 道路交通法施行規則 (昭和35年総理府令第60号) lampiran figur 別記様式第五の二〜第五の二の四, 第十一 | https://laws.e-gov.go.jp/api/2/attachment/335M50000002060_20260901_506M60000002067 (isi zip: `pict/2FH000000032{33,34,35,36,48}.pdf`) | semua `mk-*` |
| e-Gov: 道路標識、区画線及び道路標示に関する命令 (標識令) | https://laws.e-gov.go.jp/api/2/law_data/335M50004002003_20260901_508M60000802003 | hanya untuk memeriksa nomor rambu (mis. 314/314の2 memakai satu figur) |

Dasar hukum: desain rambu ditetapkan dalam 「道路標識、区画線及び道路標示に関する命令」(標識令) dan marka pengemudi dalam 道路交通法施行規則 別記様式. Isi peraturan perundang-undangan bukan objek hak cipta (著作権法第13条), sehingga boleh dipakai.

## Cara membuat ulang

```
python3 extract.py --pdf ichiran.pdf --work /tmp/rambu-work --fetch
```

Butuh poppler (`pdftoppm`, `pdftocairo`, `pdfimages`), `pypdf`, `numpy`, `scipy`, `Pillow`, `opencv-python-headless`, `shapely`, `fonttools`, dan `google-chrome` (untuk `preview.png`). Tiap SVG: tanpa prolog XML, `viewBox` ada, `width="100%"`, semua `id` dan referensinya diberi awalan `<id>-` (komposit: `<id>-a-`, `<id>-b-`), tanpa filter/mask (aman di-inline).

## Status per id

### Resmi, dipotong dari vektor MLIT (nomor rambu pada 一覧)
`s-tsuko-tomare` (301), `s-shariyo-tomare` (302), `s-nirin-igai` (304), `s-shitei-hoko` (311-A), `s-shariyo-odan-kinshi` (312), `s-tenkai-kinshi` (313), `s-oikoshi-migi` (314), `s-oikoshi-kinshi` (314 + papan 「追越し禁止」, lihat catatan), `s-chuteisha-kinshi-820` (315, gambar resmi memang memuat "8-20"), `s-chusha-kinshi` (316), `s-takasa` (321), `s-hokousha-senyo` (325の4), `s-ippo` (326-A), `s-bus-senyo` (327の4), `s-bus-yusen` (327の5), `s-nidankai` (327の8), `s-kokomawari` (327の9), `s-keiteki` (328), `s-jokou` (329-A), `s-fumikiri` (207-A), `s-gakko` (208), `s-koji` (213), `s-chusha-ka` (403), `s-yusen-doro` (405), `s-odan-hodo` (407-A), `s-anzen-chitai` (408), `s-taihijo` (116の5), `s-hoko-kyori` (105-B: 熱海/沼津 contoh resmi, bukan 東京/横浜), `s-hojo-start` (505-A 始まり), `s-hojo-end` (507-A 終わり).

### Komposit (rambu utama + 補助標識 ditumpuk vertikal, skala lembar resmi)
- `s-chusha-kinshi-start` = 316 + 505-A
- `s-chusha-yoyu` = 317 + 504 (駐車余地6m)
- `s-keiteki-kukan` = 328の2 + 506 (区間内 ↔)
- `s-speed40-daikan` = 323 + 503-A (plat resmi berbunyi 「大　貨」, bukan 「大貨等」)

### Catatan modifikasi pada gambar resmi
- 316/317 pada lembar resmi memuat contoh waktu "8-20"; untuk `s-chusha-kinshi`, `-start`, `-yoyu` teks itu dihapus (path glyph-nya dibuang, bukan ditimpa).
- `s-speed40-daikan`: lembar resmi menampilkan 最高速度 **50**; angka diganti "40" (huruf Noto Sans CJK Bold dipaskan ke kotak angka resmi) agar cocok dengan caption. Angka pada 標識令 memang "例示" (contoh). Untuk versi 100% asli ganti dengan nomor 50 dan ubah caption.
- 314 dan 314の2 memakai **satu figur yang sama** pada 標識令/lembar MLIT; di jalan, 追越し禁止 (314の2) dibedakan dengan papan tambahan bertuliskan 「追越し禁止」. Karena itu `s-oikoshi-kinshi` = figur resmi 314 + papan 「追越し禁止」 (dibuat manual setelah extract.py; jangan ditimpa).
- `s-nidankai` dan `s-kokomawari`: label teks tetangga yang ikut terpotong dibuang.

### Marka pengemudi (`mk-*`): sumber resmi hanya raster
Figur di e-Gov berupa pindaian raster bergaris ukuran (kecuali 第十一), bukan vektor. Bentuk **digambar ulang sebagai vektor mengikuti figur resmi** dan warna sesuai 備考 (hukum hanya menyebut nama warna; kode warna adalah padanan umum):
- `mk-shoshinsha` (第五の二): bentuk dilacak dari raster 1745x2223 (flood-fill), jarak garis tepi dari ukuran raster; kiri kuning, kanan hijau, tepi putih, garis tepi hitam. Akurasi tinggi.
- `mk-shintai` (第五の二の四): hati daun semanggi dilacak dari raster, tangkai dari radius R1.46/R1.84 dan lingkaran Ø11.6/Ø12.2; putih di atas biru. Akurasi baik (takik tengah daun kiri/kanan sedikit tertutup).
- `mk-chokaku` (第五の二の三): kupu-kupu kuning di atas hijau, tepi putih. Raster resmi kasar, kontur didigitasi manual dari raster 3x (dicek dengan overlay). Akurasi baik.
- `mk-koreisha` (第五の二の二, desain 4 warna terbaru): empat cuping 黄緑/橙/緑/黄, pita 水色 dan 黒 di luar, ruang putih di tengah, digambar ulang secara geometris oleh `mk_koreisha.py` mengikuti figur resmi (4 tetes simetris titik: エ黄緑 atas, オ橙 kiri, カ緑 kanan, キ黄 bawah; pemisah putih; tepi 水色 + 黒). File ini menggantikan hasil extract.py.
- `mk-karimen` (第十一): digambar dari spesifikasi: 30x17 cm, putih, huruf hitam, 仮免許 4 cm/huruf, 練習中 tinggi 8 cm x lebar 7 cm. (Gambar lama kita memakai huruf merah; resmi hitam.)

### Masih gambar sendiri
- `s-sasetsu-ka` (papan 「左折可」): tidak ada di lembar 道路標識一覧 (itu papan penanda pada lampu lalu lintas, bukan 標識令).

## preview.png
Contact sheet semua keluaran dengan id.
