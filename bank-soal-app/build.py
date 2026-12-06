"""Bangun bank soal GS02 T6–T9 → menkyo-app/sites/gentsuki/soal/gs02-tN.jsonl + kunci jawaban berisi sumber.
Pakai: python3 build.py [path menkyo-app]  (default ../../menkyo-app)
"""
import json, os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
APP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'menkyo-app')
OUT = os.path.join(APP, 'sites', 'gentsuki', 'soal')
md = ['# Kunci jawaban & sumber — GS02 Tryout 6–9', '',
      'Dihasilkan oleh `build.py`. Sumber: **Buku** = buku ujian gentsuki (lihat `01-materi-inti.md`, kode bab), **RotR** = *Rules of the Road* (JAF, rev. 2022), halaman & butir.', '']
for n in (6, 7, 8, 9):
    m = importlib.import_module(f't{n}')
    assert len(m.TEXT) == 46 and len(m.ILL) == 2, (n, len(m.TEXT))
    rows = []
    md += [f'## Tryout {n}', '', '| No | Kat | Jwb | Pernyataan (ID) | Sumber |', '|---|---|---|---|---|']
    for i, (cat, ans, ja, idl, en, xja, xid, xen, src, img) in enumerate(m.TEXT, 1):
        q = dict(key=f'T{n}-{i:02d}', ja=ja, id_lang=idl, en=en, answer=ans, category=cat,
                 explain_ja=xja, explain_id=xid, explain_en=xen)
        if img: q['image_url'] = img
        rows.append(q)
        md.append(f"| {i} | {cat} | {'○' if ans else '×'} | {idl}{' (gambar)' if img else ''} | {src} |")
    for il in m.ILL:
        for j, (ans, ja, idl, en, xja, xid, xen) in enumerate(il['st'], 1):
            rows.append(dict(key=f"T{n}-{il['n']}-{j}", ja=f"{il['sit_ja']}（{j}）{ja}", id_lang=f"{il['sit_id']} ({j}) {idl}",
                             en=f"{il['sit_en']} ({j}) {en}", answer=ans, category='safety',
                             explain_ja=xja, explain_id=xid, explain_en=xen, image_url=il['img']))
            md.append(f"| {il['n']}-{j} | ilustrasi | {'○' if ans else '×'} | ({j}) {idl} | {il['src']} |")
    md.append('')
    ones = sum(r['answer'] for r in rows)
    print(f'gs02-t{n}: {len(rows)} baris, ○ {ones} ({ones*100//len(rows)}%)')
    with open(os.path.join(OUT, f'gs02-t{n}.jsonl'), 'w') as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
open(os.path.join(HERE, 'KUNCI-T6-T9.md'), 'w').write('\n'.join(md) + '\n')
