"""Gabungkan Part 1–4 jadi satu ebook lengkap per bahasa.
Jalankan dulu build.py di tiap part, lalu: python3 build_full.py && node render_pdf.js"""
import os, re, html
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PARTS = [1, 2, 3, 4]
TITLE = {'ja': ('原付免許 合格テキスト 完全版', '全43章・図解・○×練習問題つき（Part 1〜4）'),
         'en': ('Moped License Exam Guide — Complete Edition', 'All 43 chapters with illustrations and true/false practice (Parts 1–4)'),
         'id': ('Panduan Ujian SIM Gentsuki — Edisi Lengkap', '43 bab lengkap dengan ilustrasi dan latihan soal ○/× (Part 1–4)')}
TOC = {'ja': '目次', 'en': 'Contents', 'id': 'Daftar Isi'}
PARTNAME = {'ja': 'Part {}', 'en': 'Part {}', 'id': 'Part {}'}


def part_html(p, L):
    return open(os.path.join(ROOT, f'ebook-part{p}', 'out', f'ebook-part{p}-{L}.html'), encoding='utf-8').read()


def build(L):
    css, chapters, credit = [], [], ''
    for p in PARTS:
        s = part_html(p, L)
        c = re.search(r'<style>(.*?)</style>', s, re.S).group(1)
        if c not in css:
            css.append(c)
        body = s[s.find('</section>', s.find('class="toc"')) + len('</section>'):s.rfind('<p class="credit">')]
        # id SVG (clipPath dll.) dibuat unik per part supaya tidak bentrok
        body = re.sub(r'id="([^"]+)"', lambda m: f'id="p{p}-{m.group(1)}"', body)
        body = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#p{p}-{m.group(1)})', body)
        body = re.sub(r'href="#([^"]+)"', lambda m: f'href="#p{p}-{m.group(1)}"', body)
        titles = re.findall(r'<h2><span class="n">(\d+)</span>(.*?)</h2>', body)
        chapters.append((p, titles, body))
        credit = re.search(r'<p class="credit">.*?</p>', s, re.S).group(0)
    t, sub = TITLE[L]
    o = [f'<!doctype html><html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(t)}</title><style>{"".join(css)}.toc h4{{margin:10px 0 2px}}</style></head><body><div class="wrap">',
         f'<section class="cover"><h1>{html.escape(t)}</h1><p>{html.escape(sub)}</p></section>',
         f'<section class="toc"><h2>{TOC[L]}</h2>']
    for p, titles, _ in chapters:
        o.append(f'<h4>{PARTNAME[L].format(p)}</h4><ol start="{titles[0][0]}">' + ''.join(f'<li>{tt}</li>' for _, tt in titles) + '</ol>')
    o.append('</section>')
    o += [b for _, _, b in chapters]
    o.append(credit + '</div></body></html>')
    return ''.join(o)


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    for L in ('ja', 'en', 'id'):
        p = os.path.join(HERE, 'out', f'ebook-lengkap-{L}.html')
        open(p, 'w', encoding='utf-8').write(build(L))
        print(p)
