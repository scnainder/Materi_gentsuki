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

# ================================================================= CHAPTER 2
def ped_top(cx, cy, col=OR):
    return el('ellipse', cx=cx, cy=cy, rx=18, ry=9, fill=col) + C(cx, cy, 10, fill=SKIN, stroke=DARK, stroke_width=1.5)

def car_top(cx, cy, col=OR, up=True):
    return G(R(-13, -24, 26, 48, 9, fill=col) + R(-9, -12, 18, 14, 3, fill='#bfdbfe') + R(-9, 8, 18, 8, 2, fill='#bfdbfe'), f'translate({cx},{cy})')

def c02_roadside():
    b = ''
    kinds = [('solid', None), ('solid', 'dash'), ('solid', 'solid')]
    for i, (a, bb) in enumerate(kinds):
        x = 10 + i * 297; w = 280
        g = R(0, 0, w, 280, 14, fill=GRASS)
        g += R(0, 0, 200, 280, 0, fill=ROAD)
        g += R(190, 0, 20, 0, 0)
        g += ''.join(R(95, y, 10, 30, 3, fill=YEL) for y in (10, 100, 190))
        g += R(w - 80 - 0, 0, 80, 280, 0, fill='#6b7280')  # strip same asphalt tone, lighter
        g += R(200, 0, 80, 280, 0, fill='#6b7280')
        g += R(0, 0, 280, 280, 14, fill='none', stroke=PANEL, stroke_width=0)
        g += L(200, 0, 200, 280, WHITE, 6, cap='butt')
        if bb == 'dash':
            g += L(222, 0, 222, 280, WHITE, 6, cap='butt', stroke_dasharray='22 14')
        if bb == 'solid':
            g += L(222, 0, 222, 280, WHITE, 6, cap='butt')
        px = 211 if bb is None else 211
        ped_x = 250 if bb else 240
        g += ped_top(ped_x, 150)
        g += car_top(60, 80, OR) + car_top(150, 200, '#38bdf8')
        g += callout(i + 1, 24, 24)
        b += G(g, f'translate({x},0)', clip_path=f'url(#cp{i})')
        b = b.replace(f'<g transform="translate({x},0)"', f'<g transform="translate({x},10)"', 1)
    defs = ''.join(f'<clipPath id="cp{i}">{R(0,0,280,280,14)}</clipPath>' for i in range(3))
    save('c02-roadside', '0 0 900 300', f'<defs>{defs}</defs>' + b)

def c02_shoulder():
    b = R(0, 0, 400, 300, 14, fill='#e0f2fe')
    b += PG([(0, 160), (70, 160), (70, 300), (0, 300)], fill=GRASS)
    b += PG([(330, 160), (400, 160), (400, 300), (330, 300)], fill=GRASS)
    b += R(70, 160, 260, 30, 0, fill='#9ca3af') + R(70, 190, 260, 110, 0, fill='#a16207', opacity=.35)
    b += R(70, 160, 30, 30, 0, fill=SIDE) + R(300, 160, 30, 30, 0, fill=SIDE)
    b += R(100, 160, 200, 30, 0, fill=ROAD)
    b += L(100, 160, 100, 190, WHITE, 3, cap='butt') + L(300, 160, 300, 190, WHITE, 3, cap='butt')
    b += L(200, 160, 200, 190, YEL, 3, cap='butt', stroke_dasharray='10 8')
    b += ''.join(C(x, 160, 0) for x in (0,))
    # tiny car on road
    b += G(R(0, 0, 60, 22, 8, fill=OR) + R(12, -12, 34, 16, 6, fill=OR) + R(17, -9, 11, 10, 2, fill='#bfdbfe') + R(31, -9, 11, 10, 2, fill='#bfdbfe') + C(14, 22, 7, fill=DARK) + C(46, 22, 7, fill=DARK), 'translate(130,126)')
    # dimension over right shoulder
    b += L(300, 100, 300, 160, GRAYL, 1.5, stroke_dasharray='4 3') + L(330, 100, 330, 160, GRAYL, 1.5, stroke_dasharray='4 3')
    b += arrow(300, 110, 330, 110, DARK, 3, 10, both=True) + T(315, 88, '0.5m', DARK, 22)
    b += L(70, 100, 70, 160, GRAYL, 1.5, stroke_dasharray='4 3') + L(100, 100, 100, 160, GRAYL, 1.5, stroke_dasharray='4 3')
    b += arrow(70, 110, 100, 110, DARK, 3, 10, both=True) + T(85, 88, '0.5m', DARK, 22)
    save('c02-shoulder', '0 0 400 300', b)
c02_roadside(); c02_shoulder()

# ================================================================= CHAPTER 4
def c04_parts():
    ox, oy, s = 50, 50, 1.8
    b = R(0, 0, 640, 420, 14, fill=PANEL) + R(20, oy + 188 * s + 2, 600, 4, 2, fill=SIDE)
    b += G(moped(), f'translate({ox},{oy}) scale({s})')
    tg = lambda x, y: TP(x, y, ox, oy, s)
    items = [(1, (340, 70), (186, 52)), (2, (490, 50), (216, 48)), (3, (410, 28), (206, 18)), (4, (580, 150), (236, 72)),
             (5, (240, 70), (127, 109)), (6, (335, 404), (144, 146)), (7, (120, 404), (50, 170)), (8, (100, 250), (100, 138)),
             (9, (440, 404), (192, 165)), (10, (600, 250), (272, 150)), (11, (605, 365), (252, 140))]
    for n, (cx, cy), (tx, ty) in items:
        px, py = tg(tx, ty)
        b += callout(n, cx, cy, px, py)
    save('c04-parts', '0 0 640 420', b)

def sprocket(cx, cy, r, n=14):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n; rr = r if i % 2 == 0 else r - 9
        pts += [(cx + rr * math.cos(a), cy + rr * math.sin(a))]
    return PG(pts, fill='#94a3b8', stroke='#475569', stroke_width=3) + C(cx, cy, r - 24, fill='#e2e8f0', stroke='#475569', stroke_width=3) + C(cx, cy, 8, fill='#475569')

def c04_chain():
    b = R(0, 0, 460, 300, 14, fill=PANEL)
    b += sprocket(100, 160, 56) + sprocket(300, 160, 56)
    top = [(100, 104), (200, 134), (300, 104)]
    b += poly(top, '#1e293b', 11) + poly(top, '#cbd5e1', 6, stroke_dasharray='7 5')
    b += poly([(100, 216), (300, 216)], '#1e293b', 11) + poly([(100, 216), (300, 216)], '#cbd5e1', 6, stroke_dasharray='7 5')
    # finger from above
    b += R(184, 8, 32, 96, 16, fill=SKIN, stroke='#e0a577', stroke_width=2) + R(194, 20, 12, 20, 6, fill='#f5c9a0') + R(176, 0, 48, 24, 0, fill=SKIN)
    b += arrow(200, 4, 200, 124, OR, 5, 13, dash='2 7')
    b += L(200, 104, 345, 104, GRAYL, 1.5, stroke_dasharray='4 3') + L(200, 134, 345, 134, GRAYL, 1.5, stroke_dasharray='4 3')
    b += arrow(335, 104, 335, 134, DARK, 3, 10, both=True) + T(405, 125, '20–30mm', DARK, 18)
    save('c04-chain', '0 0 460 300', b)
c04_parts(); c04_chain()

# ================================================================= CHAPTER 5
def c05_posture():
    ox, oy, s = 40, 60, 1.8
    b = R(0, 0, 640, 420, 14, fill=PANEL) + R(20, oy + 188 * s + 2, 600, 4, 2, fill=SIDE)
    b += G(moped_rider('upright'), f'translate({ox},{oy}) scale({s})')
    tg = lambda x, y: TP(x, y, ox, oy, s)
    hx, hy = tg(134, 10)
    b += arrow(hx, hy, 600, hy + 6, RED, 3, 12, dash='9 6')
    b += callout(1, 560, hy - 34, 540, hy + 4)
    for n, (cx, cy), (tx, ty) in [(2, (400, 118), (160, 54)), (3, (480, 200), (207, 48)), (4, (430, 262), (168, 84)), (5, (150, 150), (95, 80)), (6, (480, 335), (190, 130))]:
        px, py = tg(tx, ty); b += callout(n, cx, cy, px, py)
    save('c05-posture', '0 0 640 420', b)

def ground_line(y, x0=10, x1=390): return R(x0, y, x1 - x0, 5, 2, fill=SIDE)

def c05_tiptoe():
    b = R(0, 0, 800, 300, 14, fill=PANEL)
    b += L(400, 20, 400, 280, SIDE, 3, stroke_dasharray='8 6')
    g1 = 250 - 188 * .85
    b += ground_line(252, 20, 380) + ground_line(252, 420, 780)
    b += G(moped_rider('tiptoe'), f'translate(60,{g1}) scale(.85)')
    b += okring(360, 45, 20, 7)
    s2 = 1.15
    b += G(moped() + rider('upright'), f'translate(430,{250-188*s2}) scale({s2})')
    gx, gy = TP(190, 134, 430, 250 - 188 * s2, s2)
    b += arrow(gx + 8, gy + 4, gx + 8, 247, RED, 3, 10, dash='4 4', both=True)
    b += xmark(760, 45, 17, 8)
    save('c05-tiptoe', '0 0 800 300', b)

def c05_hunch():
    b = R(0, 0, 800, 300, 14, fill=PANEL) + L(400, 20, 400, 280, SIDE, 3, stroke_dasharray='8 6')
    b += ground_line(252, 20, 380) + ground_line(252, 420, 780)
    s = .9; oy = 250 - 188 * s
    b += G(moped_rider('hunch'), f'translate(50,{oy}) scale({s})')
    hx, hy = TP(176, 28, 50, oy, s)
    b += arrow(hx, hy, hx + 70, hy + 105, RED, 3, 12, dash='7 5') + xmark(360, 45, 17, 8)
    b += G(moped_rider('upright'), f'translate(450,{oy}) scale({s})')
    hx, hy = TP(134, 10, 450, oy, s)
    b += arrow(hx, hy, 770, hy, GRN, 3, 12, dash='9 6') + okring(760, 45, 20, 7)
    save('c05-hunch', '0 0 800 300', b)
c05_posture(); c05_tiptoe(); c05_hunch()

# ================================================================= CHAPTER 6
def c06_gear():
    BR = '#facc15'
    b = R(0, 0, 600, 400, 14, fill=PANEL) + R(20, 346, 560, 4, 2, fill=SIDE)
    cx = 170
    g = ''
    # legs & boots
    g += L(cx - 14, 215, cx - 18, 320, PANTS, 24) + L(cx + 14, 215, cx + 18, 320, PANTS, 24)
    g += R(cx - 42, 322, 38, 20, 8, fill=DARK) + R(cx + 4, 322, 38, 20, 8, fill=DARK)
    g += R(cx - 30, 252, 24, 22, 8, fill='#64748b') + R(cx + 6, 252, 24, 22, 8, fill='#64748b')
    # torso, arms
    g += R(cx - 38, 100, 76, 118, 22, fill=BR)
    g += L(cx - 34, 114, cx - 62, 172, BR, 22) + L(cx - 62, 172, cx - 66, 222, BR, 20)
    g += L(cx + 34, 114, cx + 62, 172, BR, 22) + L(cx + 62, 172, cx + 66, 222, BR, 20)
    g += R(cx - 72, 158, 22, 22, 8, fill='#64748b') + R(cx + 50, 158, 22, 22, 8, fill='#64748b')
    g += C(cx - 66, 232, 11, fill=DARK) + C(cx + 66, 232, 11, fill=DARK)
    g += R(cx - 38, 196, 76, 8, 0, fill='#fb923c')
    g += R(cx - 7, 88, 14, 18, 4, fill=SKIN) + C(cx, 66, 28, fill=SKIN)
    g += P(f'M{cx-32},68 A32 32 0 0 1 {cx+32},68 L{cx+32},72 L{cx-32},72 Z', fill=OR, stroke='#c2410c', stroke_width=2) + R(cx - 30, 62, 60, 7, 3, fill=DARK)
    g += L(cx - 12, 80, cx - 12, 80, DARK, 5) + L(cx + 12, 80, cx + 12, 80, DARK, 5)
    b += g
    b += G(moped(), 'translate(300,175) scale(.9)')
    for n, (c1, c2), (t1, t2) in [(1, (70, 40), (cx - 26, 52)), (2, (275, 125), (cx + 28, 140)), (3, (45, 168), (cx - 72, 168)), (4, (40, 245), (cx - 70, 235)),
                                  (5, (270, 250), (cx + 20, 290)), (6, (60, 335), (cx - 38, 332))]:
        b += callout(n, c1, c2, t1, t2)
    # inset: geta / heel
    ins = R(0, 0, 160, 110, 12, fill=WHITE, stroke=SIDE, stroke_width=2)
    ins += R(12, 52, 64, 11, 4, fill='#b45309') + R(22, 63, 10, 18, 2, fill='#92400e') + R(56, 63, 10, 18, 2, fill='#92400e')
    ins += P('M92,64 Q110,52 128,66 L148,70 L148,78 L92,78 Z', fill=RED) + L(98, 78, 98, 98, DARK, 5)
    ins += xmark(80, 55, 44, 8) .replace(str(RED), RED)
    b += G(ins, 'translate(425,18)')
    save('c06-gear', '0 0 600 400', b)

def head_panel(i, state):
    x = 15 + i * 195; cx = x + 92; y = 15
    g = R(x, y, 185, 270, 14, fill=PANEL)
    g += R(cx - 66, 232, 132, 60, 28, fill=JACKET) + R(cx - 15, 190, 30, 44, 8, fill=SKIN)
    g += C(cx, 150, 50, fill=SKIN) + L(cx - 18, 152, cx - 18, 152, DARK, 8) + L(cx + 18, 152, cx + 18, 152, DARK, 8) + P(f'M{cx-14},176 q14,10 28,0', fill='none', stroke=DARK, stroke_width=3, stroke_linecap='round')
    def dome(b_, col=OR, shift=0, rot=0):
        d = P(f'M{cx-60},{b_} C{cx-60},{b_-100} {cx+60},{b_-100} {cx+60},{b_} Z', fill=col, stroke='#9a3412' if col == OR else '#b45309', stroke_width=3)
        d += R(cx - 62, b_ - 6, 124, 10, 5, fill='#9a3412' if col == OR else '#d97706')
        return G(d, f'rotate({rot} {cx} {b_})') if rot else d
    if state == 'ok':
        g += dome(128)
        g += L(cx - 54, 130, cx - 24, 196, DARK, 4) + L(cx + 54, 130, cx + 24, 196, DARK, 4) + R(cx - 20, 190, 40, 12, 5, fill=YEL, stroke=DARK, stroke_width=2)
        g += C(cx - 20, 100, 14, fill=WHITE, stroke=DARK, stroke_width=1.5) + T(cx - 20, 103, 'PS(C)', DARK, 8.5)
        g += R(cx + 6, 90, 34, 18, 4, fill=WHITE, stroke=DARK, stroke_width=1.5) + T(cx + 23, 104, 'JIS', DARK, 12)
        g += okring(x + 164, y + 22, 13, 6)
    elif state == 'fwd':
        g += dome(166) + L(cx - 54, 168, cx - 30, 200, DARK, 4) + L(cx + 54, 168, cx + 30, 200, DARK, 4)
        g += xmark(x + 164, y + 22, 10, 6)
    elif state == 'back':
        g += dome(108, rot=-14) + L(cx - 56, 112, cx - 24, 196, DARK, 4) + L(cx + 56, 112, cx + 24, 196, DARK, 4)
        g += xmark(x + 164, y + 22, 10, 6)
    else:
        g += dome(128, YEL) + L(cx, 52, cx, 88, '#d97706', 6) + R(cx - 66, 122, 132, 9, 4, fill='#d97706')
        g += xmark(x + 164, y + 22, 10, 6)
    g += callout(i + 1, x + 24, y + 24)
    return g

def c06_helmet():
    save('c06-helmet', '0 0 800 300', ''.join(head_panel(i, s) for i, s in enumerate(['ok', 'fwd', 'back', 'hard'])))
c06_gear(); c06_helmet()

# ================================================================= CHAPTER 7  (signals)
def lamp(cx, cy, col, lit, r=14, flash=False):
    dim = {GRN: '#14532d', YEL: '#78350f', RED: '#7f1d1d'}[col]
    s = ''
    if lit:
        s += C(cx, cy, r + 5, fill=col, opacity=.3)
    s += C(cx, cy, r, fill=col if lit else dim)
    if lit and flash:
        for a in range(0, 360, 45):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            s += L(cx + (r + 8) * ca, cy + (r + 8) * sa, cx + (r + 16) * ca, cy + (r + 16) * sa, col, 3)
    return s

def sig_head(lit, arrows=None, flash=False):
    """lit in 'g','y','r'; arrows: dict dir->color or None. Head centered at x=130."""
    s = R(55, 6, 150, 40, 20, fill=DARK)
    s += lamp(90, 26, GRN, lit == 'g') + lamp(130, 26, YEL, lit == 'y', flash=flash and lit == 'y') + lamp(170, 26, RED, lit == 'r', flash=flash and lit == 'r')
    if arrows is not None:
        s += R(70, 50, 120, 28, 14, fill=DARK)
        for i, d in enumerate(('l', 'u', 'r')):
            cx = 95 + i * 35; col = arrows.get(d)
            fill = {GRN: GRN, YEL: YEL}.get(col, '#374151')
            ang = {'l': 180, 'u': -90, 'r': 0}[d]
            ar = G(PG([(-9, -3), (1, -3), (1, -8), (10, 0), (1, 8), (1, 3), (-9, 3)], fill=fill), f'translate({cx},64) rotate({ang})')
            s += ar
    return s

def mini_x(arrows=False):
    """top-down mini intersection: returns svg, vertical road x 110..150, horizontal y y0+..; center (130,cy)"""
    return ''

def inter(cy, arrows=False):
    s = R(0, cy - 60, 260, 120, 0, fill=GRASS)
    s += R(110, cy - 60, 40, 120, 0, fill=ROAD) + R(10, cy - 20, 240, 40, 0, fill=ROAD) + R(0, cy - 20, 10, 40, 0, fill=ROAD)
    s += L(130, cy - 60, 130, cy - 20, WHITE, 2, stroke_dasharray='6 5') + L(130, cy + 20, 130, cy + 60, WHITE, 2, stroke_dasharray='6 5')
    s += L(110, cy + 28, 130, cy + 28, WHITE, 5, cap='butt')
    return s

def car_up(cx, cy, col=OR):
    return G(R(-8, -13, 16, 26, 5, fill=col) + R(-5, -7, 10, 6, 1.5, fill='#bfdbfe'), f'translate({cx},{cy})')

def c07(id_, lit, arrows=None, flash=False, scene=''):
    b = R(0, 0, 260, 200, 12, fill=PANEL) + sig_head(lit, arrows, flash)
    cy = 142
    b += G(inter(cy), '')
    b += scene.replace('CY', str(cy))
    save(id_, '0 0 260 200', b)

def curve_arrow(d, col, end, ang, w=5):
    return P(d, fill='none', stroke=col, stroke_width=w, stroke_linecap='round') + arrowhead(end[0], end[1], ang, 11, col)

def c07_all():
    cy = 142
    # green
    sc = car_up(120, cy + 44)
    sc += arrow(120, cy + 28, 120, cy - 52, GRN, 4, 11)
    sc += curve_arrow(f'M120,{cy+14} C120,{cy+4} 90,{cy+8} 24,{cy+8}', GRN, (14, cy + 8), 180, 4)
    sc += curve_arrow(f'M124,{cy+12} C132,{cy-10} 160,{cy-10} 238,{cy-10}', GRN, (248, cy - 10), 0, 4)
    mp = G(at(0, 0, .2, moped_rider('upright', helmet=True)), 'translate(176,174) scale(.7)')
    mp = G(moped(), 'translate(181,170) scale(.2)') + P('M221,174 q10,-4 16,-14', fill='none', stroke=DARK, stroke_width=3, stroke_linecap='round') + arrowhead(237, 160, -40, 8, DARK)
    sc += mp + xmark(222, 178, 12, 4)
    c07('c07-green', 'g', scene=sc)
    # yellow
    sc = car_up(120, cy + 44) + xmark(130, cy - 4, 18, 6)
    c07('c07-yellow', 'y', scene=sc)
    # red
    sc = car_up(120, cy + 44) + xmark(130, cy - 4, 18, 6)
    c07('c07-red', 'r', scene=sc)
    # green arrow
    sc = car_up(120, cy + 40) + curve_arrow(f'M120,{cy+24} C120,{cy+4} 150,{cy-10} 238,{cy-10}', GRN, (248, cy - 10), 0, 5)
    c07('c07-green-arrow', 'r', arrows={'r': GRN}, scene=sc)
    # yellow arrow with tram
    tram = G(R(-12, -24, 24, 48, 6, fill=WHITE, stroke=GRN, stroke_width=3) + ''.join(R(-7, y, 14, 8, 1.5, fill='#bfdbfe') for y in (-18, -6, 6, 18)), f'translate(140,{cy+4}) rotate(0)')
    sc = L(136, cy - 52, 136, cy + 60, '#9ca3af', 2) + L(144, cy - 52, 144, cy + 60, '#9ca3af', 2)
    sc += tram + curve_arrow(f'M146,{cy-22} C150,{cy-30} 190,{cy-12} 240,{cy-8}', YEL, (250, cy - 8), 0, 5)
    sc += car_up(120, cy + 46) + xmark(120, cy + 4, 12, 5)
    c07('c07-yellow-arrow', 'r', arrows={'r': YEL}, scene=sc)
    # flash yellow
    sc = car_up(120, cy + 6) + arrow(120, cy - 12, 120, cy - 54, GRN, 4, 11)
    sc += P(f'M146,{cy-30} l10,-10 l10,10 z', fill=YEL, stroke=DARK, stroke_width=2) + T(156, cy - 28, '!', DARK, 11)
    c07('c07-flash-yellow', 'y', flash=True, scene=sc)
    # flash red
    sc = car_up(120, cy + 44) + P(f'M120,{cy+22} C120,{cy+10} 120,{cy+2} 120,{cy-8}', fill='none', stroke=GRN, stroke_width=0)
    sc += arrow(100, cy + 56, 100, cy + 36, RED, 0, 1) if False else ''
    sc += arrow(120, cy + 20, 120, cy - 52, GRN, 3, 10, dash='7 6')
    sc += G(R(-9, -9, 18, 18, 3, fill=RED) + T(0, 4, 'S', WHITE, 12), f'translate(168,{cy+44})')
    c07('c07-flash-red', 'r', flash=True, scene=sc)
c07_all()

# ================================================================= CHAPTER 8  (officer)
def road8():
    s = R(0, 0, 360, 360, 0, fill=GRASS)
    s += R(130, 0, 100, 360, 0, fill=ROAD) + R(0, 130, 360, 100, 0, fill=ROAD)
    s += ''.join(R(x, y, 100, 100, 0, fill=SIDE) for x, y in ((20, 20), (240, 20), (20, 240), (240, 240)))
    s += ''.join(L(a, b_, c, d, WHITE, 2, stroke_dasharray='8 6') for a, b_, c, d in ((180, 0, 180, 125), (180, 235, 180, 360), (0, 180, 125, 180), (235, 180, 360, 180)))
    return s

def car8(cx, cy, ang, col):
    return G(R(-13, -22, 26, 44, 8, fill=col) + R(-9, -10, 18, 12, 3, fill='#bfdbfe') + R(-9, 8, 18, 8, 2, fill='#bfdbfe'), f'translate({cx},{cy}) rotate({ang})')

def bars(col):
    """parallel traffic = left/right gets col; facing = top/bottom red"""
    s = ''
    for x, ang, dx in ((100, 90, 1), (260, -90, -1)):
        s += R(x - 4, 132, 8, 96, 4, fill=col) + arrow(x - 40 * dx + 0, 180, x + 28 * dx, 180, col, 6, 16)
        s += car8(x - 60 * dx, 150 if dx > 0 else 210, ang, '#38bdf8')
    for y, dy, ang in ((100, 1, 180), (260, -1, 0)):
        s += R(132, y - 4, 96, 8, 4, fill=RED)
        s += car8(150 if dy > 0 else 210, y - 52 * dy, ang, '#a78bfa')
    return s

def officer_top(mode):
    s = ''
    # arms
    if mode in ('h', 'swing'):
        s += L(150, 180, 210, 180, '#1e3a8a', 10) + C(150, 180, 0)
        s += L(150, 180, 100, 180, '#1e3a8a', 10) + L(210, 180, 260, 180, '#1e3a8a', 10) + C(97, 180, 6, fill=WHITE) + C(263, 180, 6, fill=WHITE)
    elif mode in ('v', 'up'):
        s += L(210, 178, 228, 168, '#1e3a8a', 10) + C(230, 166, 8, fill=WHITE) + C(230, 166, 14, fill='none', stroke=YEL, stroke_width=3) + C(230, 166, 22, fill='none', stroke=YEL, stroke_width=2, opacity=.6)
        s += L(150, 180, 140, 196, '#1e3a8a', 10) + C(138, 199, 6, fill=WHITE)
    if mode == 'swing':
        s += L(263, 180, 286, 150, RED, 6) + P('M300,120 Q330,150 300,200', fill='none', stroke=OR, stroke_width=3, stroke_dasharray='6 4') + arrowhead(300, 200, 120, 10, OR)
        s += P('M62,190 Q40,150 70,110', fill='none', stroke=OR, stroke_width=0)
    if mode == 'up':
        s += C(230, 166, 5, fill=RED)
    s += el('ellipse', cx=180, cy=180, rx=34, ry=14, fill=JACKET) + C(180, 180, 14, fill='#e5e7eb', stroke=DARK, stroke_width=2) + R(172, 190, 16, 6, 3, fill=DARK) + C(180, 178, 4, fill=DARK)
    return s

def front_officer(x, y, s, mode):
    g = L(-7, 74, -8, 112, PANTS, 10) + L(7, 74, 8, 112, PANTS, 10) + L(0, 16, 0, 62, JACKET, 24) + R(-12, 56, 24, 5, 0, fill=WHITE)
    if mode == 'h':
        g += L(-10, 20, -48, 20, JACKET, 8) + L(10, 20, 48, 20, JACKET, 8) + C(-50, 20, 5, fill=WHITE) + C(50, 20, 5, fill=WHITE)
    elif mode == 'v':
        g += L(10, 20, 16, -26, JACKET, 8) + C(16, -30, 5, fill=WHITE) + L(-10, 22, -16, 56, JACKET, 8)
    elif mode == 'swing':
        g += L(10, 20, 44, 22, JACKET, 8) + L(44, 22, 60, -14, RED, 5) + L(-10, 22, -16, 56, JACKET, 8)
        g += P('M70,-20 Q86,6 68,30', fill='none', stroke=OR, stroke_width=2.5, stroke_dasharray='4 3') + P('M-50,-20 Q-66,6 -48,30', fill='none', stroke=OR, stroke_width=0)
    else:
        g += L(10, 20, 14, -22, JACKET, 8) + L(14, -22, 14, -52, RED, 5) + L(-10, 22, -16, 56, JACKET, 8)
    g += C(0, 0, 11, fill=SKIN) + P('M-13,0 A13 13 0 0 1 13,0 Z', fill='#1e3a8a') + R(-14, -1, 28, 3, 1, fill=DARK)
    return G(g, f'translate({x},{y}) scale({s})')

def c08(id_, mode, col):
    b = road8() + bars(col) + officer_top(mode)
    b += R(8, 8, 98, 124, 12, fill=WHITE, opacity=.9) + front_officer(57, 50, .95, mode)
    save(id_, '0 0 360 360', b)

def c08_left():
    b = R(0, 0, 360, 360, 14, fill=PANEL)
    # signal on pole
    b += L(80, 70, 80, 330, '#64748b', 7) + R(14, 24, 132, 40, 20, fill=DARK) + lamp(44, 44, GRN, False) + lamp(80, 44, YEL, False) + lamp(116, 44, RED, True)
    b += R(35, 78, 90, 56, 6, fill=WHITE, stroke=DARK, stroke_width=2.5) + PG([(50, 106), (74, 90), (74, 100), (110, 100), (110, 112), (74, 112), (74, 122)], fill=BLUE)
    # intersection top-down
    b += R(170, 150, 180, 200, 0, fill=GRASS) + R(190, 20, 100, 330, 0, fill=ROAD) + R(150, 150, 60, 80, 0, fill=ROAD) + R(150, 150, 40, 80, 0, fill=ROAD) + R(170, 20, 20, 130, 0, fill=GRASS)
    b = b.replace('', '')
    b += R(290, 20, 60, 130, 0, fill=GRASS) + R(150, 230, 40, 120, 0, fill=GRASS) + L(240, 20, 240, 145, WHITE, 2, stroke_dasharray='8 6') + L(240, 240, 240, 350, WHITE, 2, stroke_dasharray='8 6')
    b += L(190, 300, 240, 300, WHITE, 5, cap='butt')
    b += curve_arrow('M214,290 L214,250 C214,200 190,196 160,196', GRN, (152, 196), 180, 6)
    mp = G(L(0, -18, 0, 18, OR, 10) + C(0, -4, 7, fill=JACKET) + C(0, -8, 8, fill=YEL) + R(-9, -22, 18, 4, 2, fill=DARK) + R(-9, 17, 18, 4, 2, fill=DARK), 'translate(214,276)')
    b += mp + okring(300, 60, 0)
    save('c08-leftturn', '0 0 360 360', b)

c08('c08-arms-h', 'h', GRN); c08('c08-arms-v', 'v', YEL); c08('c08-light-swing', 'swing', GRN); c08('c08-light-up', 'up', YEL); c08_left()

# ================================================================= CHAPTER 9/10  signs & markings
def sv(id_, body): save(id_, '0 0 200 200', body)
def red_ring(inner=WHITE):
    return C(100, 100, 94, fill=RED) + C(100, 100, 74, fill=inner)
def ring_top(): return C(100, 100, 84, fill='none', stroke=RED, stroke_width=20)

def diamond(fill=YEL):
    return PG([(100, 6), (194, 100), (100, 194), (6, 100)], fill=fill, stroke=DARK, stroke_width=7) + PG([(100, 6), (194, 100), (100, 194), (6, 100)], fill='none', stroke=DARK, stroke_width=7, transform='translate(0,0)')
def bsquare(): return R(8, 8, 184, 184, 18, fill=BLUE, stroke=WHITE, stroke_width=0) + R(14, 14, 172, 172, 14, fill='none', stroke=WHITE, stroke_width=3)

def walker(x, y, s=1.0, col=DARK, mirror=False):
    g = C(0, -30, 7, fill=col) + L(0, -22, 2, 6, col, 10) + L(0, -18, 12, -4, col, 5) + L(0, -18, -10, -2, col, 5) + L(2, 6, 12, 28, col, 6) + L(2, 6, -8, 28, col, 6)
    return G(g, f'translate({x},{y}) scale({-s if mirror else s},{s})')

def car_icon(x, y, s, col=DARK, w=100):
    g = R(0, 14, 100, 28, 10, fill=col) + P('M18,16 Q26,-6 46,-6 L66,-6 Q82,-4 88,16 Z', fill=col) + P('M26,14 Q31,0 46,0 L52,0 L52,14Z', fill=WHITE) + P('M58,0 L66,0 Q76,2 80,14 L58,14Z', fill=WHITE) + C(24, 42, 9, fill=col, stroke=WHITE, stroke_width=3) + C(76, 42, 9, fill=col, stroke=WHITE, stroke_width=3)
    return G(g, f'translate({x},{y}) scale({s})')

def signs():
    sv('s-shariyo-tomare', red_ring() + L(50, 50, 150, 150, RED, 22, cap='butt') + ring_top())
    sv('s-tsuko-tomare', red_ring() + L(52, 62, 148, 158, RED, 16, cap='butt') + L(148, 62, 52, 158, RED, 16, cap='butt') + ring_top() + T(100, 62, '通行止', RED, 22) .replace('fill="#dc2626"', 'fill="#dc2626"'))
    sv('s-hokousha-senyo', C(100, 100, 94, fill=BLUE) + C(100, 100, 86, fill='none', stroke=WHITE, stroke_width=3) + walker(76, 120, 2.0, WHITE) + walker(128, 138, 1.5, WHITE) + L(88, 108, 118, 118, WHITE, 5))
    sv('s-yusen-doro', bsquare() + R(88, 52, 24, 120, 3, fill=WHITE) + PG([(100, 22), (140, 66), (60, 66)], fill=WHITE) + R(34, 106, 132, 8, 2, fill=WHITE))
    tri = PG([(100, 30), (172, 160), (28, 160)], fill=WHITE, stroke=WHITE, stroke_width=10)
    sv('s-odan-hodo', bsquare() + tri + ''.join(R(46 + i * 18, 140, 9, 14, 0, fill=DARK) for i in range(6)) + walker(100, 112, 1.5, DARK))
    loco = R(40, 96, 78, 34, 8, fill=DARK) + R(112, 76, 38, 54, 4, fill=DARK) + R(118, 82, 26, 20, 2, fill=YEL) + R(52, 80, 14, 20, 2, fill=DARK) + R(48, 74, 22, 8, 2, fill=DARK) + L(40, 140, 160, 140, DARK, 5) + C(60, 134, 12, fill=DARK) + C(88, 134, 12, fill=DARK) + C(134, 134, 12, fill=DARK) + C(60, 134, 4, fill=YEL) + C(88, 134, 4, fill=YEL) + C(134, 134, 4, fill=YEL) + C(34, 62, 9, fill=DARK) + C(24, 46, 7, fill=DARK) + PG([(36, 140), (22, 150), (36, 150)], fill=DARK)
    sv('s-fumikiri', diamond() + loco)
    worker = C(0, 0, 11, fill=DARK) + P('M-14,2 A14 14 0 0 1 14,2 Z', fill=DARK) + L(2, 10, -8, 40, DARK, 14) + L(-8, 40, -22, 66, DARK, 8) + L(-8, 40, 8, 64, DARK, 8) + L(4, 18, 34, 36, DARK, 7) + L(34, 36, 56, 60, DARK, 5) + P('M50,58 L74,50 L68,70 Z', fill=DARK)
    sv('s-koji', diamond() + G(worker, 'translate(78,56) scale(.9)') + P('M40,150 Q70,122 100,150 Z', fill=DARK) + R(46, 150, 108, 6, 2, fill=DARK))
    sign = R(6, 44, 188, 112, 10, fill=BLUE) + R(11, 49, 178, 102, 7, fill='none', stroke=WHITE, stroke_width=3)
    sign += G(PG([(-9, -3), (1, -3), (1, -8), (10, 0), (1, 8), (1, 3), (-9, 3)], fill=WHITE), 'translate(28,78) rotate(180) scale(1.2)') + T(60, 86, '東京', WHITE, 24, anchor='start') + T(186, 86, '4km', WHITE, 18, anchor='end')
    sign += G(PG([(-9, -3), (1, -3), (1, -8), (10, 0), (1, 8), (1, 3), (-9, 3)], fill=WHITE), 'translate(28,126) rotate(-90) scale(1.2)') + T(60, 134, '横浜', WHITE, 24, anchor='start') + T(186, 134, '12km', WHITE, 18, anchor='end')
    sv('s-hoko-kyori', sign)
    sv('s-taihijo', bsquare() + T(100, 66, '待避所', WHITE, 36) + R(30, 92, 20, 70, 0, fill=WHITE) + R(150, 92, 20, 70, 0, fill=WHITE) + R(30, 150, 140, 12, 0, fill=WHITE) + R(50, 96, 0, 0, 0) + R(30, 92, 56, 12, 0, fill=WHITE) + R(114, 92, 56, 12, 0, fill=WHITE) + G(R(0, 0, 50, 22, 8, fill=BLUE) + R(2, 2, 46, 18, 7, fill=WHITE) + R(14, -2, 24, 12, 4, fill=WHITE), 'translate(75,118)') + R(88, 96, 0, 0, 0))
    plate = lambda: R(8, 52, 184, 96, 10, fill=WHITE, stroke=DARK, stroke_width=4)
    sv('s-hojo-start', plate() + R(28, 66, 10, 68, 3, fill=RED) + R(38, 94, 100, 12, 0, fill=RED) + PG([(130, 78), (170, 100), (130, 122)], fill=RED))
    sv('s-hojo-end', plate() + R(162, 66, 10, 68, 3, fill=RED) + R(30, 94, 100, 12, 0, fill=RED) + PG([(120, 78), (160, 100), (120, 122)], fill=RED))
    sv('s-oikoshi-migi', red_ring() + G(R(-11, -22, 22, 44, 8, fill=DARK) + R(-8, -8, 16, 10, 3, fill='#9ca3af'), 'translate(74,122) scale(1.3)') + G(R(-11, -22, 22, 44, 8, fill=RED) + R(-8, -8, 16, 10, 3, fill='#fecaca'), 'translate(128,84) scale(1.3)') + L(54, 54, 146, 146, RED, 14, cap='butt') + ring_top())
    sv('s-chuteisha-kinshi-820', C(100, 100, 94, fill=RED) + C(100, 100, 74, fill=BLUE) + L(52, 52, 148, 148, RED, 18, cap='butt') + L(148, 52, 52, 148, RED, 18, cap='butt') + ring_top() + T(100, 54, '8-20', WHITE, 17))
    sv('s-anzen-chitai', R(8, 8, 184, 184, 18, fill=DARK) + R(16, 16, 168, 168, 12, fill=BLUE) + poly([(116, 50), (70, 100), (116, 150)], WHITE, 22).replace('stroke-linecap="round"', 'stroke-linecap="butt"') + '')
    sv('s-takasa', red_ring() + PG([(100, 36), (72, 54), (128, 54)], fill=DARK) + PG([(100, 164), (72, 146), (128, 146)], fill=DARK) + T(100, 112, '3.3', DARK, 46) + T(150, 112, 'm', DARK, 18))
    sv('s-nirin-igai', red_ring() + car_icon(50, 78, .95) + L(54, 54, 146, 146, RED, 14, cap='butt') + ring_top())
    kids = walker(76, 112, 1.6, DARK) + walker(124, 120, 1.3, DARK) + L(82, 100, 118, 106, DARK, 4)
    sv('s-gakko', diamond() + kids)
    ar = lambda col, bg, rot=180: G(PG([(-60, -14), (10, -14), (10, -34), (60, 0), (10, 34), (10, 14), (-60, 14)], fill=col), f'translate(100,100) rotate({rot})')
    sv('s-ippo', R(10, 40, 180, 120, 14, fill=DARK) + R(16, 46, 168, 108, 10, fill=BLUE) + R(26, 56, 148, 88, 6, fill='none', stroke=WHITE, stroke_width=3, opacity=0) + ar(WHITE, BLUE))
    sv('s-sasetsu-ka', R(10, 40, 180, 120, 14, fill=WHITE, stroke=DARK, stroke_width=5) + ar(BLUE, WHITE))
    sv('s-nidankai', C(100, 100, 94, fill=BLUE) + C(100, 100, 86, fill='none', stroke=WHITE, stroke_width=3) + T(100, 70, '原付', WHITE, 30) + poly([(62, 168), (62, 124), (130, 124)], WHITE, 12) + arrowhead(158, 124, 0, 24, WHITE) + L(62, 168, 62, 168, WHITE, 0))
    sv('s-kokomawari', red_ring() + T(100, 66, '原付', DARK, 28) + P('M64,160 L64,116 Q64,92 90,92 L128,92', fill='none', stroke=DARK, stroke_width=13) + arrowhead(150, 92, 0, 24, DARK) + L(52, 52, 148, 148, RED, 14, cap='butt') + ring_top())
signs()

def road_bg(): return R(0, 0, 200, 200, 14, fill='#9ca3af')
def stripes(x, y, w, h, col, gap=26, sw=11, clip='c'):
    s = ''
    for i in range(-int(h / gap) - 1, int(w / gap) + 3):
        x0 = x + i * gap
        s += PG([(x0, y + h), (x0 + sw, y + h), (x0 + sw + h * .7, y), (x0 + h * .7, y)], fill=col)
    return s

def markings():
    # tachiiri
    cp = '<defs><clipPath id="t1"><rect x="62" y="22" width="76" height="156" rx="38"/></clipPath></defs>'
    sv('m-tachiiri', road_bg() + cp + R(62, 22, 76, 156, 38, fill='#9ca3af') + G(stripes(40, 22, 120, 156, WHITE, 36, 16), clip_path='url(#t1)') + R(62, 22, 76, 156, 38, fill='none', stroke=YEL, stroke_width=7))
    # teishi kinshi
    sv('m-teishi-kinshi', road_bg() + R(36, 30, 128, 140, 0, fill='none', stroke=WHITE, stroke_width=9) + L(36, 30, 164, 170, WHITE, 9, cap='butt') + L(164, 30, 36, 170, WHITE, 9, cap='butt'))
    def curb(dash):
        s = R(0, 0, 200, 200, 14, fill='#9ca3af') + PG([(0, 0), (200, 0), (200, 60), (0, 118)], fill=SIDE)
        for i in range(1, 9): s += L(i * 24, 118 - i * 24 * .29 + 0, i * 24 + 6, 0, '#b6bcc6', 1.5) if False else ''
        s += PG([(0, 118), (200, 60), (200, 82), (0, 148)], fill='#e5e7eb')
        s += PG([(0, 148), (200, 82), (200, 200), (0, 200)], fill=ROAD)
        s += L(0, 134, 200, 72, YEL, 8, cap='butt', **({'stroke_dasharray': '34 20'} if dash else {}))
        return s
    sv('m-chuteisha-curb', curb(False)); sv('m-chusha-curb', curb(True))
    cp = '<defs><clipPath id="t2"><rect x="56" y="40" width="88" height="120"/></clipPath></defs>'
    sv('m-anzen-chitai', road_bg() + cp + R(56, 40, 88, 120, 0, fill='#9ca3af') + G(stripes(20, 40, 160, 120, WHITE, 28, 12), clip_path='url(#t2)') + R(56, 40, 88, 120, 0, fill='none', stroke=YEL, stroke_width=7))
    sv('m-zenpo-yusen', road_bg() + L(100, 0, 100, 200, WHITE, 4, stroke_dasharray='20 14') + PG([(40, 28), (84, 28), (62, 112)], fill=WHITE) + PG([(116, 88), (160, 88), (138, 172)], fill=WHITE))
    sv('m-tenkai-kinshi', road_bg() + P('M64,176 L64,84 Q64,40 100,40 Q136,40 136,84 L136,150', fill='none', stroke=YEL, stroke_width=11, stroke_linecap='butt') + PG([(116, 146), (156, 146), (136, 182)], fill=YEL))
    cp = '<defs><clipPath id="t3"><rect x="70" y="22" width="60" height="156" rx="30"/></clipPath></defs>'
    sv('m-tenkai-owari', road_bg() + cp + R(70, 22, 60, 156, 30, fill='#9ca3af') + G(L(70, 120, 130, 60, WHITE, 9, cap='butt'), clip_path='url(#t3)') + R(70, 22, 60, 156, 30, fill='none', stroke=WHITE, stroke_width=7) + L(30, 40, 30, 180, YEL, 6, cap='butt') + L(170, 40, 170, 180, YEL, 6, cap='butt'))
markings()

if __name__ == '__main__':
    print(len(IDS), 'figures written to', OUT)
