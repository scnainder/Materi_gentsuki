# Bank soal app — GS02 Tryout 6–9

Sumber kebenaran 4 tryout baru Gentsuki di app my.menkyo.me (batch `gs02-t6` … `gs02-t9`, masing-masing 46 teks + 2 ilustrasi = 50 poin).

- `t6.py` … `t9.py`: soal (ja/id/en + penjelasan) dan **sumber** tiap butir: bab buku gentsuki (`01-materi-inti.md`) + halaman/butir *Rules of the Road* (JAF).
- `KUNCI-T6-T9.md`: kunci jawaban + sumber (dihasilkan).
- Build: `python3 build.py ../../menkyo-app` → `menkyo-app/sites/gentsuki/soal/gs02-tN.jsonl`, lalu di menkyo-app:
  `python3 tools/soal/furigana.py sites/gentsuki/soal/gs02-t{6,7,8,9}.jsonl` (cek bacaan 第一種/一点),
  `python3 tools/bank-soal/build_images.py t6-47 t6-48 t7-47 t7-48 t8-47 t8-48 t9-47 t9-48`, `node tools/soal/check.js`, `npm test`.
