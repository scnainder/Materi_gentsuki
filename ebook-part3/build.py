"""Build ebook Part 3 in 3 bahasa: python3 build.py  ->  out/ebook-part3-{ja,en,id}.html (+ PDF via render_pdf.js)"""
import os, html
from content import UI, CHAPTERS, TREE, LIC_COLS, LIC_ROWS, LIC_NOTE, SIGNS9, SIGNS10_MAIN, SINGLE10, PAIRS10, SPEED_HEAD, SPEED_ROWS

HERE = os.path.dirname(os.path.abspath(__file__))
e = html.escape
CIRC = '①②③④⑤⑥⑦⑧⑨⑩⑪'


def svg(sid):
    # Rambu & marka pengemudi resmi (rambu-resmi/) diutamakan; fallback ke ilustrasi sendiri.
    p = os.path.join(os.path.dirname(HERE), 'rambu-resmi', 'svg', sid + '.svg')
    if not os.path.exists(p):
        p = os.path.join(HERE, 'svg', sid + '.svg')
    if not os.path.exists(p):
        return f'<div class="missing">[{e(sid)}]</div>'
    s = open(p, encoding='utf-8').read()
    return s[s.find('<svg'):]


CSS = """
@page{size:A5;margin:14mm 12mm}
*{box-sizing:border-box}
body{margin:0;font-family:"Noto Sans JP","Noto Sans CJK JP","Hiragino Sans",system-ui,sans-serif;color:#18212f;font-size:10.5pt;line-height:1.7;background:#fff}
.wrap{max-width:760px;margin:0 auto;padding:16px}
.cover{min-height:165mm;display:flex;flex-direction:column;justify-content:center;padding:24px;border-radius:14px;background:linear-gradient(160deg,#fff7ed,#ffedd5);border:2px solid #f97316;page-break-after:always}
.cover h1{font-size:24pt;line-height:1.3;margin:0 0 12px}.cover p{font-size:12pt;color:#7c2d12;margin:0}
.toc{page-break-after:always}.toc ol{padding-left:1.4em}.toc li{margin:4px 0}
.ch{page-break-before:always}
.tag{display:inline-block;background:#f97316;color:#fff;font-weight:700;font-size:8.5pt;padding:2px 10px;border-radius:999px}
h2{font-size:17pt;line-height:1.3;margin:6px 0 12px}h2 .n{display:inline-block;background:#0f172a;color:#fff;border-radius:8px;padding:0 10px;margin-right:8px}
h3{font-size:12pt;margin:18px 0 8px;border-left:5px solid #f97316;padding-left:8px}
.pts{background:#fff7ed;border:1px solid #fed7aa;border-radius:10px;padding:10px 14px 10px 32px;margin:0}
.pts li{margin:3px 0}
figure{margin:12px 0;break-inside:avoid}figure svg{width:100%;height:auto;display:block;background:#f8fafc;border-radius:8px}
figcaption{font-size:9pt;color:#475467;margin-top:4px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.grid figure{margin:0}.grid figure svg{max-height:150px}
.note{background:#eff6ff;border:1px solid #bfdbfe;border-radius:10px;padding:8px 14px;margin:10px 0;break-inside:avoid}
.note ul{margin:4px 0;padding-left:1.2em}
.upd{background:#fffbea;border:1px solid #f1dc8a;border-radius:10px;padding:8px 14px;margin:10px 0;font-size:9.5pt}
table{border-collapse:collapse;width:100%;font-size:8.5pt;margin:8px 0;break-inside:avoid}th,td{border:1px solid #cbd5e1;padding:3px;text-align:center}th{background:#f1f5f9}td.l{text-align:left;font-weight:700;white-space:nowrap}td.y{color:#dc2626;font-weight:900}
.tree ul{list-style:none;margin:0;padding-left:16px;border-left:2px solid #f97316}.tree li{margin:4px 0}.tree b{background:#0f172a;color:#fff;border-radius:6px;padding:0 8px}.tree small{color:#475467}
.cat{border:1px solid #e2e8f0;border-radius:10px;padding:8px 10px;margin:8px 0;break-inside:avoid}.cat p{margin:0 0 6px;font-size:9pt;color:#475467}
.pair{display:grid;grid-template-columns:110px 110px 1fr;gap:10px;align-items:center;border-bottom:1px dashed #cbd5e1;padding:8px 0;break-inside:avoid}
.single{display:grid;grid-template-columns:110px 1fr;gap:10px;align-items:center;border-bottom:1px dashed #cbd5e1;padding:8px 0;break-inside:avoid}
.pair svg,.single svg{width:100%;height:auto}
.quiz{border:2px solid #0f172a;border-radius:10px;padding:8px 14px;margin:14px 0;break-inside:avoid}
.quiz ol{padding-left:1.4em;margin:6px 0}.quiz li{margin:5px 0}
.ans li{margin:5px 0}.mk{display:inline-block;width:22px;text-align:center;font-weight:900;border-radius:5px;margin-right:6px}.ok{background:#dcfce7;color:#166534}.ng{background:#fee2e2;color:#991b1b}
.why{display:block;color:#475467;font-size:9.5pt;padding-left:28px}
.missing{border:2px dashed #dc2626;color:#dc2626;padding:20px;text-align:center}
.credit{font-size:8.5pt;color:#64748b;margin-top:30px;border-top:1px solid #e2e8f0;padding-top:8px}
"""


def fig(sid, cap, L):
    c = f'<figcaption>{e(cap[L])}</figcaption>' if cap else ''
    return f'<figure>{svg(sid)}{c}</figure>'


def special(kind, L):
    if kind == 'tree':
        def walk(nodes):
            o = '<ul>'
            for name, sub in nodes:
                if isinstance(sub, dict):
                    o += f'<li><b>{e(name[L])}</b> <small>{e(sub[L])}</small></li>'
                elif sub:
                    o += f'<li><b>{e(name[L])}</b>{walk(sub)}</li>'
                else:
                    o += f'<li><b>{e(name[L])}</b></li>'
            return o + '</ul>'
        return f'<div class="tree">{walk(TREE)}</div>'
    if kind == 'license':
        h = ''.join(f'<th>{e(c[L])}</th>' for c in LIC_COLS)
        rows = ''.join(f'<tr><td class="l">{e(n[L])}</td>' + ''.join(f'<td class="y">{"★" if b == "1" else ""}</td>' for b in bits) + '</tr>' for n, bits in LIC_ROWS)
        return f'<table><tr><th></th>{h}</tr>{rows}</table><p class="upd">{e(LIC_NOTE[L])}</p>'
    if kind == 'signs9':
        o = ''
        for cat, desc, items in SIGNS9:
            o += f'<div class="cat"><h4 style="margin:0">{e(cat[L])}</h4><p>{e(desc[L])}</p><div class="grid">' + ''.join(fig(s, c, L) for s, c in items) + '</div></div>'
        return o
    if kind == 'pairs':
        o = '<div class="grid">' + ''.join(fig(s, c, L) for s, c in SIGNS10_MAIN) + '</div>'
        o += f'<h3>{e({"ja": "意味をまちがえやすい標識", "en": "Signs whose meaning is easy to mistake", "id": "Rambu yang artinya sering salah dipahami"}[L])}</h3>'
        o += ''.join(f'<div class="single">{svg(s)}<div>{e(t[L])}</div></div>' for s, t in SINGLE10)
        o += f'<h3>{e({"ja": "まぎらわしいペア", "en": "Confusing pairs", "id": "Pasangan yang membingungkan"}[L])}</h3>'
        o += ''.join(f'<div class="pair">{svg(a)}{svg(b)}<div>{e(t[L])}</div></div>' for a, b, t in PAIRS10)
        return o
    if kind == 'speedtable':
        o = f'<table class="speed"><tr><th>{e(SPEED_HEAD[0][L])}</th><th>{e(SPEED_HEAD[1][L])}</th></tr>'
        for grp, rows in SPEED_ROWS:
            o += f'<tr><th colspan="2" style="text-align:left">{e(grp[L])}</th></tr>'
            o += ''.join(f'<tr><td style="text-align:left">{e(n[L])}</td><td class="y" style="white-space:nowrap">{e(v)} km/h</td></tr>' for n, v in rows)
        return o + '</table>'
    return ''


def build(L):
    o = [f'<!doctype html><html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(UI["book"][L])}</title><style>{CSS}</style></head><body><div class="wrap">']
    o.append(f'<section class="cover"><h1>{e(UI["book"][L])}</h1><p>{e(UI["sub"][L])}</p></section>')
    o.append(f'<section class="toc"><h2>{e(UI["toc"][L])}</h2><ol start="21">' + ''.join(f'<li>{e(c["title"][L])}</li>' for c in CHAPTERS) + '</ol></section>')
    for n, c in enumerate(CHAPTERS, 21):
        o.append(f'<section class="ch"><span class="tag">{e(c["tag"][L])}</span><h2><span class="n">{n}</span>{e(c["title"][L])}</h2>')
        o.append(f'<h3>{e(UI["points"][L])}</h3><ol class="pts">' + ''.join(f'<li>{e(p[L])}</li>' for p in c['points']) + '</ol>')
        o.append(f'<h3>{e(UI["summary"][L])}</h3>')
        for sid, cap in c['figs']:
            o.append(special(sid, L) if cap is None else fig(sid, cap, L))
        for head, items in c['notes']:
            o.append(f'<div class="note"><strong>{e(head[L])}</strong><ul>' + ''.join(f'<li>{e(i[L])}</li>' for i in items) + '</ul></div>')
        if c.get('extra_note'):
            o.append(f'<p class="upd">{e(c["extra_note"][L])}</p>')
        o.append(f'<div class="quiz"><h3 style="margin-top:6px">{e(UI["quiz"][L])}</h3><p style="margin:0">{e(UI["quiz_hint"][L])}</p>')
        if c.get('quiz_figs'):
            o.append('<div class="grid">' + ''.join(f'<figure>{svg(s)}<figcaption>{k}</figcaption></figure>' for k, s in enumerate(c['quiz_figs'], 1)) + '</div>')
        o.append('<ol>' + ''.join(f'<li>{e(q[L])}</li>' for q, ok, w in c['quiz']) + '</ol></div>')
        o.append(f'<div class="ans"><h3>{e(UI["answers"][L])}</h3><ol style="list-style:none;padding:0">' + ''.join(
            f'<li><span class="mk {"ok" if ok else "ng"}">{"○" if ok else "×"}</span>{k}. {e(q[L])}<span class="why">→ {e(w[L])}</span></li>'
            for k, (q, ok, w) in enumerate(c['quiz'], 1)) + '</ol></div></section>')
    o.append(f'<p class="credit">{e(UI["credit"][L])}</p></div></body></html>')
    return ''.join(o)


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'out'), exist_ok=True)
    for L in ('ja', 'en', 'id'):
        p = os.path.join(HERE, 'out', f'ebook-part3-{L}.html')
        open(p, 'w', encoding='utf-8').write(build(L))
        print(p)
