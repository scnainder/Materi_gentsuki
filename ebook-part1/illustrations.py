#!/usr/bin/env python3
"""Original flat-vector illustrations for the gentsuki ebook. Run: python3 illustrations.py"""
import os, math

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svg')
OR = '#f97316'; ROAD = '#4b5563'; SIDE = '#d9dde3'; GRASS = '#cfe3c3'; RED = '#dc2626'
GRN = '#16a34a'; YEL = '#fbbf24'; BLUE = '#1d4ed8'; DARK = '#0f172a'; WHITE = '#ffffff'
SKIN = '#fcd9b6'; JACKET = '#2563eb'; PANTS = '#334155'; PANEL = '#f1f5f9'; GRAYL = '#94a3b8'
FONT = "'Noto Sans CJK JP','Noto Sans JP','IPAGothic','Hiragino Sans','Meiryo',sans-serif"


def el(tag, content='', **a):
    at = ' '.join(f'{k.rstrip("_").replace("_", "-")}="{v}"' for k, v in a.items())
    return f'<{tag} {at}>{content}</{tag}>' if content != '' else f'<{tag} {at}/>'

def R(x, y, w, h, rx=0, **k): return el('rect', x=x, y=y, width=w, height=h, rx=rx, **k)
def C(x, y, r, **k): return el('circle', cx=x, cy=y, r=r, **k)
def L(x1, y1, x2, y2, stroke=DARK, w=3, cap='round', **k): return el('line', x1=x1, y1=y1, x2=x2, y2=y2, stroke=stroke, stroke_width=w, stroke_linecap=cap, **k)
def P(d, **k): return el('path', d=d, **k)
def PG(pts, **k): return el('polygon', points=' '.join(f'{x},{y}' for x, y in pts), **k)
def G(content, t=None, **k):
    if t: k['transform'] = t
    return el('g', content, **k)
def T(x, y, s, fill=DARK, size=16, anchor='middle', w='bold', **k):
    return el('text', s, x=x, y=y, fill=fill, font_size=size, font_family=FONT, font_weight=w, text_anchor=anchor, **k)
def poly(pts, stroke, w, **k):
    return el('polyline', points=' '.join(f'{x},{y}' for x, y in pts), fill='none', stroke=stroke, stroke_width=w, stroke_linecap='round', stroke_linejoin='round', **k)

def arrowhead(x, y, ang, size=12, fill=DARK):
    a = math.radians(ang)
    p1 = (x, y)
    p2 = (x - size * math.cos(a) + size * .55 * math.sin(a), y - size * math.sin(a) - size * .55 * math.cos(a))
    p3 = (x - size * math.cos(a) - size * .55 * math.sin(a), y - size * math.sin(a) + size * .55 * math.cos(a))
    return PG([p1, p2, p3], fill=fill)

def arrow(x1, y1, x2, y2, color=DARK, w=4, size=13, dash=None, both=False):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    ex = x2 - size * .7 * math.cos(math.radians(ang)); ey = y2 - size * .7 * math.sin(math.radians(ang))
    sx, sy = x1, y1
    if both:
        sx = x1 + size * .7 * math.cos(math.radians(ang)); sy = y1 + size * .7 * math.sin(math.radians(ang))
    s = L(sx, sy, ex, ey, stroke=color, w=w, **({'stroke_dasharray': dash} if dash else {}))
    s += arrowhead(x2, y2, ang, size, color)
    if both: s += arrowhead(x1, y1, ang + 180, size, color)
    return s

def callout(n, x, y, tx=None, ty=None):
    s = ''
    if tx is not None:
        s += L(x, y, tx, ty, w=1.6) + C(tx, ty, 3, fill=DARK)
    s += C(x, y, 11, fill=DARK) + T(x, y + 5, n, WHITE, 14)
    return s

def xmark(cx, cy, s=28, w=9):
    return L(cx - s, cy - s, cx + s, cy + s, RED, w) + L(cx - s, cy + s, cx + s, cy - s, RED, w)

def okring(cx, cy, r=24, w=8): return C(cx, cy, r, fill='none', stroke=GRN, stroke_width=w)

def save(id_, vb, body):
    os.makedirs(OUT, exist_ok=True)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" stroke-linejoin="round">{body}</svg>'
    with open(os.path.join(OUT, id_ + '.svg'), 'w', encoding='utf-8') as f:
        f.write(svg)
    IDS.append(id_)
IDS = []

# ---------------------------------------------------------------- moped (cub, faces right, local 0..300 x 0..190)
def wheel(cx, cy):
    s = C(cx, cy, 38, fill=DARK) + C(cx, cy, 23, fill='#cbd5e1')
    for a in range(0, 360, 60):
        s += L(cx, cy, cx + 22 * math.cos(math.radians(a)), cy + 22 * math.sin(math.radians(a)), '#64748b', 2.5)
    return s + C(cx, cy, 7, fill='#475569')

def moped(body=OR):
    s = wheel(60, 150) + wheel(240, 150)
    s += P('M200,126 Q240,90 280,124 L272,131 Q240,104 208,134 Z', fill=body)
    s += L(240, 150, 222, 62, GRAYL, 7)
    s += P('M52,112 Q56,92 90,92 L160,96 L168,128 Q150,130 130,128 L100,126 Q60,126 52,112Z', fill=body)
    s += P('M206,62 L224,64 L214,128 L186,128 Q192,96 206,62 Z', fill=body)
    s += R(110, 122, 100, 14, 6, fill=body)
    s += R(68, 80, 100, 16, 8, fill=DARK)
    s += R(118, 128, 52, 32, 8, fill='#64748b')
    s += L(60, 141, 142, 136, '#1e293b', 3, stroke_dasharray='5 3') + L(60, 159, 142, 157, '#1e293b', 3, stroke_dasharray='5 3')
    s += C(60, 150, 9, fill='#94a3b8') + C(142, 147, 12, fill='#cbd5e1', stroke='#475569', stroke_width=2)
    s += R(34, 164, 104, 13, 6.5, fill='#94a3b8', stroke='#64748b', stroke_width=1.5) + R(30, 162, 10, 17, 4, fill='#475569')
    s += L(172, 150, 196, 166, DARK, 4) + R(190, 163, 14, 6, 3, fill=DARK)
    s += R(108, 98, 38, 22, 4, fill='#fde68a', stroke=DARK, stroke_width=1.5, stroke_dasharray='4 2')
    s += R(115, 94, 7, 5, 1, fill=RED) + R(132, 94, 7, 5, 1, fill=DARK)
    s += L(222, 62, 216, 48, DARK, 6) + L(216, 48, 198, 44, DARK, 6) + L(198, 48, 182, 54, GRAYL, 3.5)
    s += L(214, 50, 210, 22, DARK, 3) + el('ellipse', cx=206, cy=18, rx=11, ry=7, fill='#e2e8f0', stroke=DARK, stroke_width=2)
    s += C(236, 72, 10, fill=YEL, stroke=WHITE, stroke_width=2) + C(226, 92, 5, fill='#f59e0b') + R(44, 96, 12, 8, 2, fill=RED) + C(50, 112, 4, fill='#f59e0b')
    return s

RIDER = {
    'upright': dict(hip=(112, 72), knee=(168, 84), ankle=(180, 126), toe=(200, 132), shoulder=(122, 28), head=(127, 10), elbow=(160, 54), hand=(207, 48)),
    'hunch': dict(hip=(110, 72), knee=(168, 84), ankle=(180, 126), toe=(200, 132), shoulder=(150, 36), head=(170, 26), elbow=(182, 56), hand=(207, 48)),
    'tiptoe': dict(hip=(112, 72), knee=(162, 102), ankle=(168, 168), toe=(192, 184), shoulder=(122, 28), head=(127, 10), elbow=(160, 54), hand=(207, 48)),
    'phone': dict(hip=(112, 72), knee=(168, 84), ankle=(180, 126), toe=(200, 132), shoulder=(122, 28), head=(130, 10), elbow=(150, 42), hand=(158, 12)),
}

def limb(pts, color, w): return poly(pts, color, w)

def rider(mode='upright', helmet=True, phone=False):
    p = RIDER[mode]
    s = limb([p['hip'], p['knee'], p['ankle']], PANTS, 14)
    s += L(*p['ankle'], *p['toe'], DARK, 9)
    s += L(*p['hip'], *p['shoulder'], JACKET, 26)
    s += C(*p['shoulder'], 12, fill=JACKET)
    hx, hy = p['head']
    s += C(hx, hy, 13, fill=SKIN)
    if helmet:
        s += P(f'M{hx-15},{hy+2} A15 15 0 0 1 {hx+15},{hy+2} Z', fill=YEL, stroke='#d97706', stroke_width=1.5) + R(hx + 4, hy - 2, 13, 4, 2, fill='#d97706')
    s += L(hx + 6, hy + 1, hx + 8, hy + 1, DARK, 3)
    s += limb([p['shoulder'], p['elbow'], p['hand']], JACKET, 11)
    s += C(*p['hand'], 6, fill=SKIN)
    if phone:
        s += R(p['hand'][0] - 4, p['hand'][1] - 20, 11, 20, 3, fill=DARK, stroke='#64748b', stroke_width=1)
    return s

def moped_rider(mode='upright', **k): return moped() + rider(mode, **k)

def at(x, y, s=1.0, content=''): return G(content, f'translate({x},{y}) scale({s})')
def TP(x, y, ox, oy, s): return (ox + x * s, oy + y * s)

def panel(x, y, w, h, n, fill=PANEL):
    return R(x, y, w, h, 14, fill=fill) + callout(n, x + 24, y + 24)

def person_front(cx, cy, s=1.0, shirt=JACKET, helmet=False):
    """small standing person, head center (cx,cy)"""
    g = L(0, 18, 0, 62, shirt, 22) + C(0, 0, 12, fill=SKIN)
    g += L(-8, 70, -9, 108, PANTS, 10) + L(8, 70, 9, 108, PANTS, 10)
    g += L(-10, 22, -20, 56, shirt, 8) + L(10, 22, 20, 56, shirt, 8)
    if helmet: g += P('M-14,2 A14 14 0 0 1 14,2 Z', fill=YEL)
    return G(g, f'translate({cx},{cy}) scale({s})')

# ================================================================= CHAPTER 1
def c01():
    b = ''
    pw, ph = 280, 240
    def pos(i): return 10 + (i % 3) * 300, 10 + (i // 3) * 255
    def ground(x, y, fill=ROAD): return R(x, y + 185, pw, 45, 0, fill=fill)
    def mark(x, y, ok): return okring(x + 250, y + 30, 18, 7) if ok else xmark(x + 250, y + 30, 13, 7)
    # 1 crosswalk
    x, y = pos(0)
    b += panel(x, y, pw, ph, 1) + G(R(0, 185, pw, 45, fill=ROAD) + ''.join(P(f'M{160+i*30},185 l16,0 l-10,45 l-16,0Z', fill=WHITE) for i in range(3)) + R(0, 228, pw, 2, 0, fill=DARK), f'translate({x},{y})')
    b += G(moped_rider('upright'), f'translate({x+8},{y+72}) scale(.6)')
    b += G(C(0, 0, 9, fill=SKIN) + L(0, 10, 0, 40, '#10b981', 12) + L(-1, 40, -9, 68, PANTS, 7) + L(1, 40, 9, 68, PANTS, 7) + L(0, 18, -12, 34, '#10b981', 5) + L(0, 18, 12, 34, '#10b981', 5), f'translate({x+225},{y+130}) scale(1)')
    b += mark(x, y, True)
    # 2 phone
    x, y = pos(1)
    b += panel(x, y, pw, ph, 2) + G(ground(0, 0), f'translate({x},{y})')
    b += G(moped_rider('phone', phone=True), f'translate({x+6},{y+72}) scale(.6)')
    b += G(R(0, 0, 48, 86, 9, fill=DARK) + R(5, 8, 38, 66, 4, fill='#475569') + el('path', d='M24,24 v12', stroke=WHITE, stroke_width=4, stroke_linecap='round', fill='none') + el('path', d='M16,28 a11 11 0 1 0 16,0', stroke=WHITE, stroke_width=4, fill='none', stroke_linecap='round'), f'translate({x+205},{y+80})')
    b += mark(x, y, False)
    # 3 beer
    x, y = pos(2)
    b += panel(x, y, pw, ph, 3) + G(ground(0, 0), f'translate({x},{y})')
    b += G(moped_rider('upright'), f'translate({x+8},{y+72}) scale(.6)')
    mug = R(0, 14, 44, 62, 7, fill=YEL, stroke='#d97706', stroke_width=2) + ''.join(C(cx, 14, 10, fill=WHITE) for cx in (8, 22, 36)) + P('M44,28 h12 a11 11 0 0 1 0 32 h-12', fill='none', stroke='#d97706', stroke_width=7) + ''.join(C(bx, by, 2.5, fill='#fde68a') for bx, by in ((12, 40), (26, 54), (32, 34)))
    b += G(mug, f'translate({x+205},{y+100})') + mark(x, y, False)
    # 4 pills
    x, y = pos(3)
    b += panel(x, y, pw, ph, 4) + G(ground(0, 0), f'translate({x},{y})')
    b += G(moped_rider('upright'), f'translate({x+8},{y+72}) scale(.6)')
    pill = R(0, 12, 40, 62, 6, fill=WHITE, stroke=DARK, stroke_width=2) + R(-2, 0, 44, 16, 5, fill=RED) + R(6, 30, 28, 24, 3, fill='#bfdbfe') + el('g', R(0, 0, 22, 10, 5, fill=WHITE, stroke=DARK, stroke_width=2, transform='translate(-36,66) rotate(-25)') + R(0, 0, 22, 10, 5, fill=YEL, stroke=DARK, stroke_width=2, transform='translate(46,72) rotate(20)'))
    b += G(pill, f'translate({x+205},{y+100})') + T(x + 232, y + 90, 'Zz', DARK, 26, font_style='italic') + mark(x, y, False)
    # 5 noisy
    x, y = pos(4)
    b += R(x, y, pw, ph, 14, fill='#1e293b') + callout(5, x + 24, y + 24) + C(x + 120, y + 40, 16, fill=YEL) + C(x + 127, y + 36, 14, fill='#1e293b')
    b += ''.join(C(x + sx, y + sy, 2, fill=WHITE) for sx, sy in ((70, 30), (180, 25), (210, 60), (95, 70), (240, 90)))
    b += G(''.join(PG([(hx, 170), (hx, 128), (hx + 20, 112), (hx + 40, 128), (hx + 40, 170)], fill='#475569') + R(hx + 12, 138, 8, 10, 0, fill=YEL) for hx in (20, 90, 175)) + R(0, 185, pw, 45, fill=ROAD) + P('M10,212 C70,196 110,224 160,208 S240,196 270,208', fill='none', stroke=WHITE, stroke_width=3, stroke_dasharray='8 6'), f'translate({x},{y})')
    b += G(moped_rider('upright'), f'translate({x+60},{y+72}) scale(.6)')
    b += ''.join(P(f'M{x+34-i*7},{y+172-i*10} q-8,10 0,20', fill='none', stroke=YEL, stroke_width=3.5, stroke_linecap='round') for i in range(3)) + C(x + 50, y + 178, 7, fill='#cbd5e1') + C(x + 40, y + 172, 5, fill='#94a3b8')
    b += xmark(x + 250, y + 30, 13, 7)
    # 6 license
    x, y = pos(5)
    b += panel(x, y, pw, ph, 6)
    b += G(L(0, 40, 0, 120, JACKET, 62) + C(0, 0, 30, fill=SKIN) + P('M-32,6 A32 32 0 0 1 32,6 Z', fill=YEL) + L(-8, 14, -8, 14, DARK, 5) + L(10, 14, 10, 14, DARK, 5) + P('M-8,26 q8,6 16,0', fill='none', stroke=DARK, stroke_width=2.5, stroke_linecap='round') + L(26, 56, 70, 66, JACKET, 18) + C(76, 68, 10, fill=SKIN), f'translate({x+80},{y+90})')
    b += G(R(0, 0, 100, 64, 8, fill=WHITE, stroke=DARK, stroke_width=2.5) + R(0, 0, 100, 16, 0, fill=GRN) + R(8, 24, 28, 32, 3, fill='#bfdbfe') + C(22, 36, 7, fill=SKIN) + P('M10,56 q12,-14 24,0Z', fill=JACKET) + ''.join(R(46, 26 + i * 10, 46 - i * 6, 4, 2, fill=GRAYL) for i in range(3)), f'translate({x+150},{y+105}) rotate(-6)')
    b += mark(x, y, True)
    save('c01-rules', '0 0 900 520', b)
c01()
