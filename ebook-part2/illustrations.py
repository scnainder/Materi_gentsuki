#!/usr/bin/env python3
"""Part 2 illustrations (ch11-20). Reuses part-1 helpers. Run: python3 illustrations.py"""
import os, sys, math, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
P1 = os.path.join(os.path.dirname(HERE), 'ebook-part1')
OUT = os.path.join(HERE, 'svg')

# ---- load part-1 helpers without writing part-1 files
def save(*a, **k): pass
_src = open(os.path.join(P1, 'illustrations.py'), encoding='utf-8').read()
_src = _src.replace('def save(', 'def _p1_save(').split("if __name__ == '__main__':")[0]
exec(compile(_src, 'part1', 'exec'), globals())

IDS = []
def save(id_, vb, body):
    os.makedirs(OUT, exist_ok=True)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" stroke-linejoin="round">{body}</svg>'
    with open(os.path.join(OUT, id_ + '.svg'), 'w', encoding='utf-8') as f:
        f.write(svg)
    IDS.append(id_)

for n in 's-tsuko-tomare s-shariyo-tomare m-tachiiri s-nidankai s-kokomawari m-teishi-kinshi'.split():
    os.makedirs(OUT, exist_ok=True)
    shutil.copy(os.path.join(P1, 'svg', n + '.svg'), os.path.join(OUT, n + '.svg'))

# ------------------------------------------------------------------ helpers
BUSR = '#dc2626'; CARB = '#3b82f6'; CARG = '#94a3b8'; TRK = '#9ca3af'; SKY = '#e0f2fe'; WET = '#cbd5e1'
CID = [0]

def clipped(body, w, h, rx=14):
    CID[0] += 1; i = f'cl{CID[0]}'
    return f'<defs><clipPath id="{i}">{R(0, 0, w, h, rx)}</clipPath></defs>' + G(body, clip_path=f'url(#{i})')

def rot(g, x, y, ang, s=1.0): return G(g, f'translate({x},{y}) rotate({ang}) scale({s})')

def vcar(x, y, ang=0, col=CARB, s=1.0):
    g = R(-13, -24, 26, 48, 8, fill=col) + R(-9, -14, 18, 9, 3, fill='#dbeafe') + R(-9, 11, 18, 7, 2, fill='#dbeafe') + R(-9, -2, 18, 12, 3, fill=col, stroke='#00000022', stroke_width=1)
    return rot(g, x, y, ang, s)

def vtruck(x, y, ang=0, col=TRK, s=1.0):
    g = R(-15, -8, 30, 70, 3, fill='#cbd5e1', stroke=GRAYL, stroke_width=1.5) + R(-14, -38, 28, 32, 7, fill=col) + R(-10, -32, 20, 9, 3, fill='#dbeafe')
    return rot(g, x, y, ang, s)

def vbus(x, y, ang=0, s=1.0, col=BUSR):
    g = R(-16, -50, 32, 100, 7, fill=WHITE, stroke=GRAYL, stroke_width=1.5) + R(-16, -50, 32, 14, 7, fill=col) + R(-12, -46, 24, 8, 3, fill='#dbeafe') + R(-16, -14, 32, 8, 0, fill=col) + R(-10, 34, 20, 8, 2, fill='#e2e8f0')
    g += ''.join(R(-8, y0, 16, 6, 1.5, fill='#bfdbfe') for y0 in (-28, -20, 4, 12, 20))
    return rot(g, x, y, ang, s)

def vmoped(x, y, ang=0, s=1.0, col=OR):
    g = R(-5, -20, 10, 40, 5, fill=col) + R(-12, -13, 24, 4, 2, fill=DARK) + R(-4, 14, 8, 6, 2, fill=RED)
    g += el('ellipse', cx=0, cy=-1, rx=10, ry=6, fill=JACKET) + C(0, -1, 7, fill=YEL, stroke='#d97706', stroke_width=1.5)
    return rot(g, x, y, ang, s)

def rays(cx, cy, r=10, col=YEL, n=8, w=2.5):
    s = ''
    for a in range(0, 360, 360 // n):
        ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
        s += L(cx + (r + 3) * ca, cy + (r + 3) * sa, cx + (r + 10) * ca, cy + (r + 10) * sa, col, w)
    return s

def lightbar(x, y, w=18, ang=0):
    return rot(R(-w / 2, -3, w, 6, 2, fill=RED, stroke=DARK, stroke_width=1) + rays(-w / 2 - 6, 0, 2, YEL, 4, 1.8) + rays(w / 2 + 6, 0, 2, YEL, 4, 1.8), x, y, ang)

def vfire(x, y, ang=0, s=1.0):
    g = R(-15, -8, 30, 70, 3, fill=RED) + R(-14, -38, 28, 32, 7, fill=RED) + R(-10, -32, 20, 9, 3, fill='#dbeafe') + R(-2, -4, 4, 62, 0, fill=WHITE) + L(-8, 0, -8, 56, GRAYL, 2) + L(8, 0, 8, 56, GRAYL, 2) + ''.join(L(-8, yy, 8, yy, GRAYL, 2) for yy in range(6, 56, 8))
    g += lightbar(0, -20, 20)
    return rot(g, x, y, ang, s)

def vamb(x, y, ang=0, s=1.0):
    g = R(-15, -36, 30, 80, 8, fill=WHITE, stroke=GRAYL, stroke_width=1.5) + R(-10, -30, 20, 9, 3, fill='#dbeafe') + R(-15, -2, 30, 6, 0, fill=RED) + R(-3, 16, 6, 18, 0, fill=RED) + R(-9, 22, 18, 6, 0, fill=RED)
    g += lightbar(0, -14, 20)
    return rot(g, x, y, ang, s)

def vpatrol(x, y, ang=0, s=1.0):
    g = R(-13, -24, 26, 48, 8, fill=DARK) + R(-13, -6, 26, 22, 0, fill=WHITE) + R(-9, -17, 18, 9, 3, fill='#dbeafe') + R(-9, 14, 18, 7, 2, fill='#dbeafe')
    g += lightbar(0, 0, 16)
    return rot(g, x, y, ang, s)

def vpmoto(x, y, ang=0, s=1.0):
    g = R(-5, -20, 10, 40, 5, fill='#f8fafc', stroke=GRAYL, stroke_width=1.2) + R(-12, -13, 24, 4, 2, fill=DARK) + el('ellipse', cx=0, cy=-1, rx=10, ry=6, fill='#1e3a8a') + C(0, -1, 7, fill=WHITE, stroke=DARK, stroke_width=1.5) + C(0, 18, 3, fill=RED) + rays(0, 18, 3, RED, 6, 1.8)
    return rot(g, x, y, ang, s)

def star(cx, cy, r, col=YEL, n=10):
    pts = []
    for i in range(n * 2):
        a = math.pi * i / n; rr = r if i % 2 == 0 else r * .52
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return PG(pts, fill=col, stroke=RED, stroke_width=3)

def pa(d, end, ang, col=GRN, w=5, dash=None):
    s = P(d, fill='none', stroke=col, stroke_width=w, stroke_linecap='round', **({'stroke_dasharray': dash} if dash else {}))
    return s + arrowhead(end[0], end[1], ang, 12, col)

def dim(x1, y1, x2, y2, label, col=DARK, off=-10, size=18):
    return arrow(x1, y1, x2, y2, col, 2.5, 9, both=True) + T((x1 + x2) / 2 + (off if y1 != y2 else 0), (y1 + y2) / 2 + (off if y1 == y2 else 5), label, col, size)

def okb(x, y, r=17): return okring(x, y, r, 7)
def xb(x, y, s=13): return xmark(x, y, s, 7)

def inter(w, h, cx, cy, rw=110, stops=True, bg=GRASS):
    a, b = cx - rw / 2, cx + rw / 2; c, d = cy - rw / 2, cy + rw / 2
    s = R(0, 0, w, h, 0, fill=bg)
    for x0, y0, ww, hh in ((0, 0, a, c), (b, 0, w - b, c), (0, d, a, h - d), (b, d, w - b, h - d)):
        s += R(x0, y0, ww, hh, 0, fill=SIDE)
    s += R(a, 0, rw, h, 0, fill=ROAD) + R(0, c, w, rw, 0, fill=ROAD)
    dsh = dict(stroke_dasharray='14 10')
    s += L(cx, 0, cx, c, WHITE, 3, cap='butt', **dsh) + L(cx, d, cx, h, WHITE, 3, cap='butt', **dsh) + L(0, cy, a, cy, WHITE, 3, cap='butt', **dsh) + L(b, cy, w, cy, WHITE, 3, cap='butt', **dsh)
    if stops:
        s += L(a, d + 8, cx, d + 8, WHITE, 6, cap='butt') + L(cx, c - 8, b, c - 8, WHITE, 6, cap='butt')
        s += L(a - 8, c, a - 8, cy, WHITE, 6, cap='butt') + L(b + 8, cy, b + 8, d, WHITE, 6, cap='butt')
    return s

def road_v(x, y, w, h, lines=(), col=ROAD, centre=None):
    s = R(x, y, w, h, 0, fill=col)
    for lx, kind in lines:
        s += L(lx, y, lx, y + h, WHITE, 3, cap='butt', **({'stroke_dasharray': '16 12'} if kind == 'd' else {}))
    return s

def bez(p, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p; u = 1 - t
    x = u**3 * x0 + 3 * u * u * t * x1 + 3 * u * t * t * x2 + t**3 * x3
    y = u**3 * y0 + 3 * u * u * t * y1 + 3 * u * t * t * y2 + t**3 * y3
    dx = 3 * u * u * (x1 - x0) + 6 * u * t * (x2 - x1) + 3 * t * t * (x3 - x2)
    dy = 3 * u * u * (y1 - y0) + 6 * u * t * (y2 - y1) + 3 * t * t * (y3 - y2)
    return x, y, dx, dy

def bez_off(p, t, off):
    x, y, dx, dy = bez(p, t); n = math.hypot(dx, dy)
    return x - dy / n * off, y + dx / n * off, math.degrees(math.atan2(dx, -dy))

def flat_arrow(x, y, ang, col=WHITE, s=1.0):
    return rot(PG([(-6, 14), (-6, -2), (-12, -2), (0, -16), (12, -2), (6, -2), (6, 14)], fill=col), x, y, ang, s)

def oneway_sign(x, y, ang=180, s=1.0):
    g = L(0, 0, 0, 44, '#64748b', 4) + R(-14, -36, 28, 40, 4, fill=BLUE, stroke=WHITE, stroke_width=1.5) + G(PG([(-5, -14), (-5, -28), (-9, -28), (0, -32 + 0), (9, -28), (5, -28), (5, -14)], fill=WHITE), 'translate(0,2) rotate(%d) translate(0,-4)' % (ang - 0) if False else '')
    # arrow inside sign
    arr = G(PG([(-3, 10), (-3, -6), (-8, -6), (0, -16), (8, -6), (3, -6), (3, 10)], fill=WHITE), f'translate(0,-17) rotate({ang + 180 if ang in (0, 180) else ang})')
    g = L(0, 0, 0, 44, '#64748b', 4) + R(-14, -38, 28, 40, 4, fill=BLUE, stroke=WHITE, stroke_width=1.5) + arr
    return G(g, f'translate({x},{y}) scale({s})')

def panel_bg(w, h, n=None, fill=PANEL):
    return R(0, 0, w, h, 14, fill=fill) + (callout(n, 22, 22) if n else '')

def tiny_signal(x, y, lit='g', s=1.0):
    g = L(0, 20, 0, 70, '#64748b', 4) + R(-24, -12, 48, 28, 14, fill=DARK) + lamp(-13, 2, GRN, lit == 'g', 8) + lamp(0, 2, YEL, lit == 'y', 8) + lamp(13, 2, RED, lit == 'r', 8)
    return G(g, f'translate({x},{y}) scale({s})')

def cone(x, y, s=1.0):
    return G(PG([(-9, 8), (9, 8), (4, -12), (-4, -12)], fill=OR) + R(-5, -6, 10, 4, 0, fill=WHITE) + R(-11, 8, 22, 4, 1, fill=DARK), f'translate({x},{y}) scale({s})')

def drop(x, y, col='#60a5fa'): return L(x, y, x - 5, y + 14, col, 2.5)
def rain(x0, y0, w, h, step=26):
    s = ''
    for i, xx in enumerate(range(0, w, step)):
        for j, yy in enumerate(range(0, h, 30)):
            s += drop(x0 + xx + (j % 2) * 12, y0 + yy + (i % 3) * 6)
    return s
def cloud(x, y, s=1.0, col='#94a3b8'):
    return G(C(0, 0, 20, fill=col) + C(24, -10, 24, fill=col) + C(52, 0, 18, fill=col) + R(-12, 0, 76, 18, 9, fill=col), f'translate({x},{y}) scale({s})')
def sun(x, y, r=18):
    return C(x, y, r, fill=YEL) + rays(x, y, r, YEL, 12, 4)
def tire(x, y, worn=False, r=26):
    g = C(x, y, r, fill=DARK) + C(x, y, r * .5, fill='#cbd5e1') + C(x, y, 5, fill='#475569')
    if not worn:
        for a in range(0, 360, 30):
            ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))
            g += L(x + (r - 8) * ca, y + (r - 8) * sa, x + r * ca, y + r * sa, '#64748b', 3, cap='butt')
    else:
        g += C(x, y, r - 4, fill='none', stroke='#475569', stroke_width=1.5)
    return g

def moped_side(fw, ground, s, mode='upright', op=1.0):
    tx = fw - 240 * s; ty = ground - 188 * s
    return G(moped() + rider(mode), f'translate({tx},{ty}) scale({s})', **({'opacity': op} if op < 1 else {}))

def car_side(x, y, s=1.0, col=CARB):
    g = R(0, 14, 100, 28, 10, fill=col) + P('M18,16 Q26,-6 46,-6 L66,-6 Q82,-4 88,16 Z', fill=col) + P('M26,14 Q31,0 46,0 L52,0 L52,14Z', fill='#dbeafe') + P('M58,0 L66,0 Q76,2 80,14 L58,14Z', fill='#dbeafe') + C(24, 42, 9, fill=DARK, stroke=WHITE, stroke_width=2) + C(76, 42, 9, fill=DARK, stroke=WHITE, stroke_width=2)
    return G(g, f'translate({x},{y}) scale({s})')

def truck_side(x, y, s=1.0):
    g = R(0, -20, 78, 56, 4, fill='#cbd5e1', stroke=GRAYL, stroke_width=2) + P('M82,0 L108,0 L120,20 L120,36 L82,36Z', fill=TRK) + P('M90,6 L104,6 L112,20 L90,20Z', fill='#dbeafe') + C(22, 40, 10, fill=DARK, stroke=WHITE, stroke_width=2) + C(100, 40, 10, fill=DARK, stroke=WHITE, stroke_width=2)
    return G(g, f'translate({x},{y}) scale({s})')

# ================================================================== CH 11
def c11():
    sv('s-speed40-daikan', '')
def sv2(id_, vb, body): save(id_, vb, body)

def ch11():
    b = C(100, 100, 94, fill=RED) + C(100, 100, 74, fill=WHITE) + T(100, 128, '40', BLUE, 78)
    b += R(28, 206, 144, 56, 6, fill=WHITE, stroke=DARK, stroke_width=4) + T(100, 244, '大貨等', DARK, 30)
    b += L(100, 194, 100, 206, '#64748b', 6)
    save('s-speed40-daikan', '0 0 200 272', b)

    def speed_badge(x, y, v):
        return C(x, y, 28, fill=RED) + C(x, y, 22, fill=WHITE) + T(x, y + 10, v, BLUE, 28)
    b = ''
    for i in range(3):
        b += G(panel_bg(290, 260, i + 1), f'translate({10 + i * 300},10)')
    # 1 truck towing car
    ox = 10
    g = L(0, 214, 270, 214, SIDE, 4)
    g += car_side(20, 150, 1.0, CARG) + truck_side(140, 140, 1.0)
    g += poly([(120, 178), (136, 192), (142, 180)], '#92400e', 3).replace('fill="none"', 'fill="none"')
    b += G(g, f'translate({ox},25)') + G(speed_badge(235, 60, '40'), f'translate({ox},10)')
    # rope between car front (x=120) and truck rear (140)
    # 2 car towing car
    ox = 310
    g = L(0, 214, 270, 214, SIDE, 4) + car_side(14, 160, 1.0, CARG) + car_side(150, 160, 1.0, CARB)
    g += poly([(114, 202), (128, 208), (150, 202)], '#92400e', 3)
    b += G(g, f'translate({ox},15)') + G(speed_badge(235, 60, '30'), f'translate({ox},10)')
    # 3 moped towing a rear cart
    ox = 610
    g = L(0, 214, 270, 214, SIDE, 4)
    g += G(moped_rider('upright'), 'translate(125,92) scale(.52)')
    # cart
    g += R(8, 150, 62, 34, 4, fill='#fbbf24', stroke='#b45309', stroke_width=2.5) + C(24, 192, 11, fill=DARK, stroke=WHITE, stroke_width=2) + C(54, 192, 11, fill=DARK, stroke=WHITE, stroke_width=2)
    g += L(70, 172, 150, 182, '#92400e', 3.5)
    b += G(g, f'translate({ox},20)') + G(speed_badge(235, 60, '25'), f'translate({ox},10)')
    save('c11-tow', '0 0 900 280', b)
ch11()

# ================================================================== CH 12
def ch12():
    s = .42; fw = [150, 470, 800]; ground = 250
    b = R(0, 0, 900, 380, 14, fill=PANEL) + R(0, ground, 900, 44, 0, fill=ROAD) + L(0, ground + 22, 900, ground + 22, WHITE, 3, cap='butt', stroke_dasharray='18 14')
    for x in fw: b += L(x, 40, x, 330, GRAYL, 2, stroke_dasharray='6 6')
    b += moped_side(fw[0], ground, s, op=.55) + moped_side(fw[1], ground, s, op=.55) + moped_side(fw[2], ground, s)
    # danger noticed bubble
    hx = fw[0] - 240 * s + 127 * s
    b += C(hx + 40, 70, 24, fill=YEL, stroke=RED, stroke_width=4) + T(hx + 40, 82, '!', RED, 34)
    # brake light at second position
    bx = fw[1] - 240 * s + 50 * s; by = ground - 188 * s + 112 * s
    b += C(bx, by, 6, fill=RED) + rays(bx, by, 6, RED, 8, 2.5)
    # skid
    b += L(fw[1], ground + 12, fw[2], ground + 12, '#111827', 4) + L(fw[1], ground + 32, fw[2], ground + 32, '#111827', 4)
    y1 = 322
    b += arrow(fw[0], y1, fw[1], y1, OR, 5, 13, both=True) + arrow(fw[1], y1, fw[2], y1, RED, 5, 13, both=True)
    b += callout(1, (fw[0] + fw[1]) / 2, y1 - 22) + callout(2, (fw[1] + fw[2]) / 2, y1 - 22)
    b += arrow(fw[0], 358, fw[2], 358, DARK, 5, 13, both=True) + callout(3, (fw[0] + fw[2]) / 2, 358 - 0).replace('', '')
    save('c12-stopdist', '0 0 900 380', b)

    # wet
    s = .4
    b = R(0, 0, 900, 170, 14, fill=SKY) + R(0, 170, 900, 170, 14, fill=WET)
    b += R(0, 140, 900, 30, 0, fill=ROAD) + R(0, 310, 900, 30, 0, fill=ROAD)
    b += sun(640, 52) + cloud(580, 218, 1.2, '#64748b') + rain(520, 232, 200, 70)
    for gy, endx, col, sx in ((140, 330, GRN, 0), (310, 640, RED, 0)):
        pass
    b += moped_side(170, 140, s) + moped_side(170, 310, s, 'upright')
    b += arrow(170, 155, 340, 155, GRN, 5, 13) + L(340, 130, 340, 170, GRN, 4)
    b += arrow(170, 325, 500, 325, RED, 5, 13) + L(500, 300, 500, 340, RED, 4)
    b += tire(790, 90, False, 30) + tire(790, 260, True, 30)
    b += okb(860, 36) + xb(860, 206) + callout(1, 22, 22) + callout(2, 22, 192)
    save('c12-wet', '0 0 900 340', b)

    # gap
    b = R(0, 0, 700, 300, 14, fill=WET) + cloud(120, 56, 1.2, '#64748b') + cloud(430, 40, 1.0, '#64748b') + rain(40, 80, 640, 120)
    b += R(0, 232, 700, 52, 0, fill=ROAD) + L(0, 258, 700, 258, WHITE, 3, cap='butt', stroke_dasharray='18 14')
    b += moped_side(190, 232, .45) + car_side(520, 197, 1.5, CARB)
    b += arrow(215, 250, 520, 250, YEL, 5, 13, both=True)
    save('c12-gap', '0 0 700 300', b)
ch12()

# ================================================================== CH 13
def ch13():
    b = R(0, 0, 600, 420, 14, fill=GRASS) + R(105, 0, 390, 420, 0, fill=ROAD)
    b += L(235, 0, 235, 420, WHITE, 3, cap='butt', stroke_dasharray='16 12') + L(365, 0, 365, 420, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    b += PG([(284, 150), (284, 400), (118, 400)], fill=RED, opacity=.28) + PG([(316, 150), (316, 400), (482, 400)], fill=RED, opacity=.28)
    b += vcar(300, 130, 0, CARB, 1.9)
    b += vmoped(190, 330, 0, 1.7)
    b += callout(1, 24, 24) + callout(2, 190, 380)
    # mirrors cue
    b += L(262, 118, 220, 200, GRAYL, 2, stroke_dasharray='5 4') + L(338, 118, 380, 200, GRAYL, 2, stroke_dasharray='5 4')
    save('c13-blindspot', '0 0 600 420', b)

    # force
    W, H = 290, 310
    def pan(i): return G(panel_bg(W, H, i), f'translate({10 + i * 0},0)')
    g1 = panel_bg(W, H, 1)
    gp, sp = 'M20,115 Q145,75 270,115', 'M30,290 Q145,150 260,290'
    for d in (gp, sp):
        g1 += P(d, fill='none', stroke=ROAD, stroke_width=40) + P(d, fill='none', stroke=WHITE, stroke_width=2.5, stroke_dasharray='10 8')
    g1 += vmoped(145, 95, 90, 1.0) + arrow(145, 72, 145, 50, RED, 4, 10)
    g1 += vmoped(145, 220, 90, 1.0) + arrow(145, 198, 145, 148, RED, 9, 18)
    g2 = panel_bg(W, H, 2) + R(246, 46, 24, 244, 4, fill='#78716c') + ''.join(L(246, yy, 270, yy, '#a8a29e', 2) for yy in range(60, 290, 20))
    g2 += vmoped(120, 120, 90, 1.0) + arrow(110, 86, 160, 86, GRN, 5, 12) + star(240, 120, 16)
    g2 += vmoped(120, 230, 90, 1.0) + arrow(60, 196, 160, 196, GRN, 5, 12) + star(240, 230, 32) + T(112, 184, '×2', DARK, 20) + T(210, 280, '×4', RED, 22)
    g3 = panel_bg(W, H, 3)
    g3 += R(10, 110, 260, 36, 0, fill=ROAD) + R(10, 230, 260, 36, 0, fill=ROAD)
    g3 += vmoped(34, 128, 90, 1.0) + arrow(26, 96, 66, 96, GRN, 5, 11) + T(48, 80, '×1', DARK, 18)
    g3 += arrow(52, 160, 92, 160, RED, 4, 10) + L(92, 106, 92, 150, DARK, 3, stroke_dasharray='5 4')
    g3 += vmoped(34, 248, 90, 1.0) + arrow(26, 212, 106, 212, GRN, 5, 11) + T(66, 200, '×2', DARK, 18)
    g3 += arrow(52, 282, 212, 282, RED, 4, 10) + L(212, 226, 212, 272, DARK, 3, stroke_dasharray='5 4') + T(130, 304, '×4', RED, 20)
    g3 = g3.replace('', '')
    b = G(g1, 'translate(5,5)') + G(g2, 'translate(305,5)') + G(g3, 'translate(605,5)')
    save('c13-force', '0 0 900 320', b)

    # friction
    b = R(0, 0, 760, 360, 14, fill=PANEL)
    b += R(10, 28, 740, 130, 12, fill=ROAD) + R(10, 200, 740, 130, 12, fill='#374151')
    b += sun(700, 64, 18) + cloud(590, 238, 1.1, '#64748b') + rain(520, 250, 220, 60)
    b += vmoped(220, 93, 90, 1.5) + arrow(250, 93, 330, 93, GRN, 6, 14) + L(332, 58, 332, 128, WHITE, 3, stroke_dasharray='5 4')
    b += vmoped(220, 265, 90, 1.5)
    b += P('M215,255 Q350,250 400,262 T520,266', fill='none', stroke='#111827', stroke_width=4) + P('M215,277 Q350,282 400,272 T520,278', fill='none', stroke='#111827', stroke_width=4)
    b += arrow(250, 265, 540, 265, RED, 6, 14) + L(542, 230, 542, 300, WHITE, 3, stroke_dasharray='5 4')
    b += okb(60, 62) + xb(60, 236) + callout(1, 24, 24) + callout(2, 24, 196)
    save('c13-friction', '0 0 760 360', b)
ch13()

# ================================================================== CH 14
def ch14():
    # oneway
    b = R(0, 0, 520, 440, 14, fill=GRASS) + R(110, 0, 300, 440, 0, fill=ROAD) + R(0, 0, 110, 440, 0, fill=SIDE) + R(410, 0, 110, 440, 0, fill=SIDE)
    b += L(110, 0, 110, 440, WHITE, 4, cap='butt') + L(410, 0, 410, 440, WHITE, 4, cap='butt')
    b += oneway_sign(66, 90, 180, 1.4)
    b += vcar(200, 300, 180, CARB, 1.5) + vmoped(330, 230, 180, 1.5)
    b += arrow(200, 340, 200, 400, GRN, 5, 13) + arrow(330, 270, 330, 330, GRN, 5, 13)
    b += arrow(125, 70, 395, 70, GRN, 4, 12, both=True) + okb(470, 36)
    save('c14-oneway', '0 0 520 440', clipped(b, 520, 440))

    # right cases
    W, H = 440, 310
    # 1
    g = R(0, 0, W, H, 14, fill=GRASS) + R(130, 0, 180, H, 0, fill=ROAD) + L(130, 0, 130, H, WHITE, 4, cap='butt') + L(310, 0, 310, H, WHITE, 4, cap='butt')
    g += oneway_sign(95, 250, 0, 1.0) + vcar(190, 200, 0, CARB, 1.0) + vmoped(275, 170, 0, 1.0) + arrow(275, 135, 275, 55, GRN, 5, 12) + callout(1, 24, 24) + okb(404, 36)
    p1 = clipped(g, W, H)
    # 2 curve
    pts = [(130, 340), (130, 190), (330, 190), (330, -30)]
    g = R(0, 0, W, H, 14, fill=GRASS)
    d = 'M130,340 C130,190 330,190 330,-30'
    g += P(d, fill='none', stroke=ROAD, stroke_width=100) + P(d, fill='none', stroke=WHITE, stroke_width=2.5, stroke_dasharray='14 10')
    for t in (.22, .5):
        x, y, a = bez_off(pts, t, 25); g += flat_arrow(x, y, a, WHITE, 1.1)
    x, y, a = bez_off(pts, .78, 25); g += vmoped(x, y, a, 1.0)
    x2, y2, a2 = bez_off(pts, .9, 25); g += arrow(x, y - 8, x2 + 4, y2 - 24, GRN, 5, 11)
    # steep gradient hints: contour lines on grass, slope chevrons on road, side-view slope inset
    cont = ''
    for k in range(1, 7):
        cont += P(f'M0,{40*k+20} Q{W/2},{40*k-30} {W},{40*k+20}', fill='none', stroke='#a7c79a', stroke_width=2, opacity=.8)
    g = g.replace(P(d, fill='none', stroke=ROAD, stroke_width=100), cont + P(d, fill='none', stroke=ROAD, stroke_width=100), 1)
    for t in (.12, .36, .62, .88):
        x, y, a = bez_off(pts, t, -22)
        g += rot(poly([(-9, 5), (0, -4), (9, 5)], YEL, 3) + poly([(-9, 13), (0, 4), (9, 13)], YEL, 3), x, y, a)
    ins = R(0, 0, 130, 82, 8, fill=WHITE, stroke=GRAYL, stroke_width=2) + PG([(10, 70), (120, 70), (120, 20)], fill='#9ca3af') + L(10, 70, 120, 20, DARK, 3) + G(moped_rider('upright'), 'translate(54,26) rotate(-24) scale(.2)') + P('M44,70 A34 34 0 0 1 36,58', fill='none', stroke=RED, stroke_width=3)
    g += G(ins, 'translate(10,214)')
    g += callout(2, 24, 24) + okb(404, 36)
    p2 = clipped(g, W, H)
    # 3 roadworks
    g = R(0, 0, W, H, 14, fill=GRASS) + R(110, 0, 220, H, 0, fill=ROAD) + L(220, 0, 220, H, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += R(124, 100, 34, 100, 4, fill=WHITE, stroke=DARK, stroke_width=2) + ''.join(PG([(124, 100 + i * 20), (158, 100 + i * 20 - 14), (158, 100 + i * 20 + 0), (124, 100 + i * 20 + 14)], fill=OR) for i in range(1, 6) if 100 + i * 20 + 14 <= 200)
    g += cone(141, 90) + cone(141, 212) + cone(150, 238) + cone(150, 64)
    g += vmoped(165, 270, 0, 1.0) + pa('M165,240 C165,200 262,210 262,150 L262,60', (262, 44), -90, GRN, 5)
    g += callout(3, 24, 24) + okb(404, 36)
    p3 = clipped(g, W, H)
    # 4 narrow left < 6m
    g = R(0, 0, W, H, 14, fill=GRASS) + R(70, 0, 300, H, 0, fill=ROAD) + L(190, 0, 190, H, YEL, 4, cap='butt')
    g += vtruck(130, 150, 0, TRK, 1.0) + vmoped(130, 270, 0, 1.0) + pa('M130,240 C130,205 250,215 250,110 L250,50', (250, 36), -90, GRN, 5)
    g += dim(70, 292, 190, 292, '6m', DARK, -0, 18).replace('', '') + L(70, 284, 70, 300, DARK, 2) + L(190, 284, 190, 300, DARK, 2)
    g += L(250, 30, 250, 6, GRAYL, 2, stroke_dasharray='4 4') + callout(4, 24, 24) + okb(404, 36)
    p4 = clipped(g, W, H)
    b = G(p1, 'translate(0,0)') + G(p2, 'translate(460,0)') + G(p3, 'translate(0,330)') + G(p4, 'translate(460,330)')
    save('c14-right-cases', '0 0 900 640', b)

    # lanes
    W, H = 440, 400
    g = R(0, 0, W, H, 14, fill=GRASS) + R(60, 0, 320, H, 0, fill=ROAD)
    g += L(220, 0, 220, H, YEL, 4, cap='butt') + L(140, 0, 140, H, WHITE, 3, cap='butt', stroke_dasharray='16 12') + L(300, 0, 300, H, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += vmoped(100, 300, 0, 1.2) + vcar(180, 230, 0, CARB, 1.1) + pa('M180,190 L180,70', (180, 54), -90, GRN, 5) + pa('M180,194 L180,194', (180, 194), -90, GRN, 0)
    g += vcar(260, 120, 180, CARG, 1.1) + vcar(340, 300, 180, CARG, 1.1)
    g += callout(1, 24, 24)
    q1 = clipped(g, W, H)
    g = R(0, 0, W, H, 14, fill=GRASS) + R(20, 0, 400, H, 0, fill=ROAD)
    g += L(220, 0, 220, H, YEL, 4, cap='butt')
    for lx in (73, 126, 314, 367): g += L(lx, 0, lx, H, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += vmoped(46, 290, 0, 1.2) + vcar(100, 220, 0, CARB, 1.1) + vcar(170, 140, 0, CARG, 1.1) + vcar(260, 100, 180, CARG, 1.1) + vcar(340, 280, 180, CARG, 1.1)
    g += arrow(46, 255, 46, 130, GRN, 5, 12) + callout(2, 24, 24)
    q2 = clipped(g, W, H)
    b = G(q1, 'translate(0,0)') + G(q2, 'translate(460,0)')
    save('c14-lanes', '0 0 900 400', b)

    # uchu tsuko marking
    b = road_bg() + P('M60,200 C60,120 140,110 140,40', fill='none', stroke='#6b7280', stroke_width=0)
    b += L(30, 0, 30, 200, WHITE, 5, cap='butt') + L(170, 0, 170, 200, WHITE, 5, cap='butt')
    b += pa('M120,196 C120,150 150,130 150,86', (150, 74), -90, WHITE, 7) + pa('M92,196 C92,150 118,126 118,86', (118, 74), -90, WHITE, 7).replace('', '')
    b += T(100, 50, '右側通行', WHITE, 24)
    save('m-uchu-tsuko', '0 0 200 200', b)
ch14()

# ================================================================== CH 15
def ch15():
    W, H = 560, 380
    g = R(0, 0, W, H, 14, fill=GRASS)
    g += R(60, 20, 300, 130, 6, fill='#cbd5e1', stroke=GRAYL, stroke_width=3) + R(160, 30, 100, 120, 0, fill='#475569') + ''.join(L(160, 40 + i * 14, 260, 40 + i * 14, '#64748b', 2) for i in range(7))
    g += R(0, 150, W, 80, 0, fill=SIDE) + L(0, 150, W, 150, '#b6bcc6', 3) + L(0, 230, W, 230, '#9ca3af', 4)
    g += R(0, 230, W, 150, 0, fill=ROAD) + L(0, 340, W, 340, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += L(110, 244, 250, 244, WHITE, 6, cap='butt')
    g += vmoped(210, 285, 0, 1.4) + pa('M210,262 L210,200 L210,120', (210, 88), -90, GRN, 5, '10 7').replace('', '')
    g += G(C(0, 0, 9, fill=SKIN, stroke=DARK, stroke_width=1.5) + el('ellipse', cx=0, cy=0, rx=16, ry=8, fill='#10b981') + C(0, 0, 8, fill=SKIN, stroke=DARK, stroke_width=1.5), 'translate(400,190)') + arrow(380, 190, 330, 190, GRAYL, 3, 9, dash='5 4').replace('', '')
    g += callout(1, 24, 24)
    save('c15-sidewalk', f'0 0 {W} {H}', clipped(g, W, H))

    # pedestrian street
    W, H = 760, 400
    g = R(0, 0, W, H, 14, fill='#fef3c7')
    for i in range(0, W, 60): g += R(i, 0, 30, H, 0, fill='#fde68a', opacity=.35)
    g += C(80, 90, 62, fill=BLUE) + C(80, 90, 56, fill='none', stroke=WHITE, stroke_width=2.5) + walker(62, 108, 1.35, WHITE) + walker(104, 120, 1.0, WHITE) + L(70, 100, 96, 108, WHITE, 4)
    for px, py in ((300, 80), (380, 130), (450, 70), (520, 150), (330, 210), (590, 90), (470, 230)):
        g += ped_top(px, py, '#34d399' if (px // 10) % 2 else '#f472b6')
    g += vmoped(180, 290, 90, 1.5) + arrow(205, 290, 290, 290, DARK, 5, 12, dash='8 6') + xb(335, 290, 24)
    ins = R(0, 0, 250, 150, 12, fill=WHITE, stroke=GRN, stroke_width=4) + ped_top(45, 40, '#f472b6') + ped_top(190, 40, '#34d399') + ped_top(50, 110, '#34d399') + vmoped(100, 80, 90, 1.2) + ''.join(L(52 - i * 4, 68 + i * 12, 40 - i * 4, 68 + i * 12, GRAYL, 3) for i in range(0, 2)) + arrow(125, 80, 175, 80, DARK, 4, 10) + okring(212, 112, 18, 7)
    g += G(ins, 'translate(480,240)') + callout(1, 24, 24)
    save('c15-hokosha-doro', f'0 0 {W} {H}', clipped(g, W, H))

    # kidoshiki
    W, H = 520, 420
    g = R(0, 0, W, H, 14, fill=GRASS) + R(100, 0, 320, H, 0, fill=ROAD)
    g += R(190, 0, 140, H, 0, fill='#a8a29e')
    for yy in range(0, H, 22): g += R(196, yy, 128, 6, 0, fill='#78716c')
    g += L(214, 0, 214, H, '#e5e7eb', 5, cap='butt') + L(306, 0, 306, H, '#e5e7eb', 5, cap='butt')
    g += G(R(-34, -70, 68, 140, 12, fill=WHITE, stroke=GRN, stroke_width=4) + ''.join(R(-26, yy, 52, 16, 3, fill='#bfdbfe') for yy in (-60, -34, -8, 18, 44)) + R(-34, -70, 68, 14, 8, fill=GRN), 'translate(260,110)')
    g += vcar(140, 260, 0, CARB, 1.1) + vmoped(260, 330, 0, 1.4) + xb(260, 270, 30)
    g += L(110, 200, 190, 200, WHITE, 3, cap='butt', stroke_dasharray='12 8').replace('', '') + callout(1, 24, 24)
    save('c15-kidoshiki', f'0 0 {W} {H}', clipped(g, W, H))

    # jam
    def jam(rail):
        W, H = 440, 420
        g = R(0, 0, W, H, 14, fill=SIDE) + R(150, 0, 140, H, 0, fill=ROAD)
        cy = 190
        if rail:
            g += R(0, cy - 30, W, 60, 0, fill='#a8a29e') + ''.join(R(xx, cy - 28, 8, 56, 0, fill='#78716c') for xx in range(0, W, 20)) + L(0, cy - 14, W, cy - 14, '#e5e7eb', 5, cap='butt') + L(0, cy + 14, W, cy + 14, '#e5e7eb', 5, cap='butt')
            g += R(150, cy - 30, 140, 60, 0, fill='#a8a29e', opacity=0) + ''.join(R(xx, cy - 28, 8, 56, 0, fill='#78716c') for xx in range(150, 290, 20)) + L(150, cy - 14, 290, cy - 14, '#e5e7eb', 5, cap='butt') + L(150, cy + 14, 290, cy + 14, '#e5e7eb', 5, cap='butt')
            half = 30
        else:
            g += R(0, cy - 70, W, 140, 0, fill=ROAD) + L(0, cy, 150, cy, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(290, cy, W, cy, WHITE, 3, cap='butt', stroke_dasharray='14 10')
            half = 70
        g += L(220, 0, 220, cy - half, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(220, cy + half, 220, H, WHITE, 3, cap='butt', stroke_dasharray='14 10')
        g += vcar(185, cy - half - 36, 0, CARG, 1.0) + vtruck(185, cy - half - 100 - 40, 0, TRK, .8).replace('', '')
        g += vcar(185, cy + 2, 0, CARB, 1.0) + xb(185, cy + 2, 26)
        g += L(150, cy + half + 12, 220, cy + half + 12, WHITE, 6, cap='butt')
        g += vmoped(185, cy + half + 60, 0, 1.3) + okb(260, cy + half + 70, 17)
        return g
    g1 = jam(False) + callout(1, 24, 24); g2 = jam(True) + callout(2, 24, 24)
    b = G(clipped(g1, 440, 420), 'translate(0,0)') + G(clipped(g2, 440, 420), 'translate(460,0)')
    save('c15-jam', '0 0 900 420', b)
ch15()

# ================================================================== CH 16
def ch16():
    W, H = 440, 440; cx = cy = 220; rw = 120
    base = inter(W, H, cx, cy, rw)
    lx = cx - rw / 4
    # left
    g = base + pa(f'M{lx},400 L{lx},{cy+30} Q{lx},{cy+30} {lx},{cy+30}', (lx, cy + 30), -90, GRN, 0)
    g += pa(f'M{lx},330 L{lx},{cy+45} C{lx},{cy+25} {lx-10},{cy+25} {lx-36},{cy+25} L{20},{cy+25}'.replace(f'{lx-36}', f'{lx-30}'), (6, cy + 30), 180, GRN, 6, None)
    g = base + pa(f'M{lx},340 L{lx},{cy+60} Q{lx},{cy+30} {lx-30},{cy+30} L40,{cy+30}', (22, cy + 30), 180, GRN, 6)
    g += vmoped(lx, 380, 0, 1.4) + L(cx - rw / 2, 395, lx - 20, 395, YEL, 0) + callout(1, 24, 24)
    save('c16-left', f'0 0 {W} {H}', clipped(g, W, H))

    # right
    g = base
    diamond_pts = [(cx, cy - 22), (cx + 22, cy), (cx, cy + 22), (cx - 22, cy)]
    g += PG(diamond_pts, fill='none', stroke=WHITE, stroke_width=3, stroke_dasharray='6 5')
    g += pa(f'M{lx},390 C{lx},350 {cx-8},350 {cx-8},300', (cx - 8, 292), -90, GRN, 5, '10 7')
    g += pa(f'M{cx-8},300 L{cx-8},{cy+16} C{cx-8},{cy-22} {cx-4},{cy-30} {cx+30},{cy-30} L{W-20},{cy-30}', (W - 6, cy - 30), 0, GRN, 6)
    g += vmoped(lx, 400, 0, 1.4)
    g += callout(1, 24, 24)
    save('c16-right', f'0 0 {W} {H}', clipped(g, W, H))

    # two-stage
    W, H = 520, 480; cx, cy = 230, 270
    g = inter(W, H, cx, cy, rw)
    lx = cx - rw / 4
    top = cy - rw / 2
    g += pa(f'M{lx},450 L{lx},{top+38}', (lx, top + 18), -90, GRN, 6)
    g += vmoped(lx, 424, 0, 1.2).replace('', '')
    g += vmoped(lx, top - 14, 90, 1.2)
    g += R(lx - 14, top - 40, 28, 52, 0, fill='none', stroke=YEL, stroke_width=0)
    g += pa(f'M{lx+22},{top-14} L{W-70},{top-14}', (W - 54, top - 14), 0, GRN, 6, '10 7') if False else ''
    g += pa(f'M{lx+22},{top-14} L{cx+rw/2+10},{top-14} L{cx+rw/2+10},{top+8} L{W-40},{top+8}'.replace(f'L{cx+rw/2+10},{top-14} L{cx+rw/2+10},{top+8}', f'Q{cx+rw/2+10},{top-14} {cx+rw/2+10},{top+8}'), (W - 24, top + 8), 0, GRN, 6, '10 7')
    g += tiny_signal(cx + rw / 2 + 48, top - 30, 'g', 1.0)
    g += callout(1, 24, 24) + callout(2, lx - 40, top - 14) + callout(3, W - 90, top + 40)
    save('c16-twostage', f'0 0 {W} {H}', clipped(g, W, H))

    # marking
    b = road_bg() + R(0, 0, 200, 200, 14, fill='#9ca3af')
    b += PG([(100, 36), (164, 100), (100, 164), (36, 100)], fill='none', stroke=WHITE, stroke_width=5, stroke_dasharray='9 7')
    b += L(100, 200, 100, 150, WHITE, 6, cap='butt') + arrowhead(100, 134, -90, 18, WHITE).replace('', '')
    b += pa('M100,150 L100,112 Q100,84 130,84 L150,84', (162, 84), 0, WHITE, 6)
    b += PG([(0, 0), (30, 0), (0, 30)], fill=SIDE).replace('', '') + PG([(200, 0), (170, 0), (200, 30)], fill=SIDE) + PG([(0, 200), (30, 200), (0, 170)], fill=SIDE) + PG([(200, 200), (170, 200), (200, 170)], fill=SIDE)
    save('m-uosetsu-hoho', '0 0 200 200', b)

def c16_wrong():
    W, H = 440, 440; cx = cy = 220; rw = 120
    g = inter(W, H, cx, cy, rw)
    a = cx - rw / 2
    g += PG([(cx, cy - 22), (cx + 22, cy), (cx, cy + 22), (cx - 22, cy)], fill='none', stroke=WHITE, stroke_width=3, stroke_dasharray='6 5')
    x0 = a + 12
    g += pa(f'M{x0},380 L{x0},{cy-20} C{x0},{cy-95} {cx+40},{cy-95} {cx+60},{cy-30} L{W-20},{cy-30}'.replace(f'{cx+60},{cy-30} L', f'{cx+70},{cy-30} L'), (W - 6, cy - 30), 0, RED, 6)
    g += vmoped(x0, 400, 0, 1.4) + callout(1, 24, 24) + xb(W - 36, 36, 16)
    save('c16-wrong', f'0 0 {W} {H}', clipped(g, W, H))
c16_wrong()

# ================================================================== CH 17
def ch17():
    W, H = 440, 560
    g = R(0, 0, W, H, 14, fill=SIDE) + R(50, 150, 340, 410, 0, fill=ROAD) + R(50, 0, 340, 150, 0, fill=ROAD)
    g += L(130, 0, 130, H, WHITE, 3, cap='butt', stroke_dasharray='16 12') + L(250, 0, 250, H, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g = R(0, 0, W, H, 14, fill=GRASS) + R(60, 0, 360, H, 0, fill=ROAD) + R(0, 0, 60, H, 0, fill=SIDE)
    for xx in (180, 300): g += L(xx, 110, xx, H, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += L(60, 0, 60, H, WHITE, 4, cap='butt') + L(420, 0, 420, H, WHITE, 4, cap='butt') + L(60, 230, 420, 230, WHITE, 7, cap='butt')
    # gantry
    g += R(0, 18, W, 8, 0, fill='#64748b')
    def sgn(x, kind):
        s = R(x - 42, 30, 84, 62, 8, fill=BLUE, stroke=WHITE, stroke_width=3)
        if kind == 'l': s += pa(f'M{x+14},80 L{x+14},58 Q{x+14},50 {x+6},50 L{x-22},50', (x - 32, 50), 180, WHITE, 8)
        if kind == 's': s += pa(f'M{x},82 L{x},44', (x, 36), -90, WHITE, 8)
        if kind == 'r': s += pa(f'M{x-14},80 L{x-14},58 Q{x-14},50 {x-6},50 L{x+22},50', (x + 32, 50), 0, WHITE, 8)
        return s
    g += sgn(120, 'l') + sgn(240, 's') + sgn(360, 'r')
    def road_arrow(x, kind):
        s = ''
        if kind == 'l': s = pa(f'M{x+8},330 L{x+8},300 Q{x+8},282 {x-10},282 L{x-26},282', (x - 36, 282), 180, WHITE, 9)
        if kind == 's': s = pa(f'M{x},330 L{x},276', (x, 262, ), -90, WHITE, 9)
        if kind == 'r': s = pa(f'M{x-8},330 L{x-8},300 Q{x-8},282 {x+10},282 L{x+26},282', (x + 36, 282), 0, WHITE, 9)
        return s
    g += road_arrow(120, 'l') + road_arrow(240, 's') + road_arrow(360, 'r')
    g += vmoped(120, 450, 0, 1.4) + vcar(240, 480, 0, CARB, 1.2) + vcar(360, 420, 0, CARG, 1.2) + vtruck(240, 380, 0, TRK, .8) .replace('', '')
    save('c17-lanes', f'0 0 {W} {H}', clipped(g, W, H))

    # s-shitei-hoko
    b = C(100, 100, 94, fill=BLUE) + C(100, 100, 86, fill='none', stroke=WHITE, stroke_width=3)
    b += L(112, 164, 112, 70, WHITE, 18, cap='butt') + arrowhead(112, 34, -90, 38, WHITE).replace('', '')
    b += L(112, 118, 68, 118, WHITE, 18, cap='butt') + arrowhead(36, 118, 180, 38, WHITE)
    save('s-shitei-hoko', '0 0 200 200', b)

    # oncoming
    W, H = 460, 460; cx = cy = 230; rw = 120
    def scene(a_ang, show_moped=True, labels=False, a_type='moped'):
        g = inter(W, H, cx, cy, rw)
        return g
    g = inter(W, H, cx, cy, rw)
    g += PG([(cx, cy - 22), (cx + 22, cy), (cx, cy + 22), (cx - 22, cy)], fill='none', stroke=WHITE, stroke_width=3, stroke_dasharray='6 5')
    lx, rx = cx - rw / 4, cx + rw / 4
    g += vmoped(cx - 10, cy + 12, 0, 1.4) + pa(f'M{cx-10},{cy-6} C{cx-10},{cy-30} {cx-8},{cy-32} {cx+26},{cy-30} L{W-24},{cy-30}', (W - 8, cy - 30), 0, GRY if False else '#94a3b8', 6, '10 7')
    g += vcar(rx - 10, cy - 175, 180, CARB, 1.2) + arrow(rx - 10, cy - 140, rx - 10, cy + 140, GRN, 5, 12)
    g += vmoped(rx + 12, cy - 105, 180, 1.4) + pa(f'M{rx+12},{cy-80} L{rx+12},{cy-62} Q{rx+12},{cy-30} {rx+42},{cy-30} L{W-24},{cy-30}', (W - 8, cy - 30), 0, GRN, 5)
    g += callout(1, cx - 44, cy + 12) + callout(2, rx - 40, cy - 175) + callout(3, rx + 38, cy - 120)
    # oncoming left-turn moped path
    g += pa(f'M{rx},{cy-154} L{rx},{cy-96} Q{rx},{cy-30} {rx+40},{cy-30} L{W-30},{cy-30}', (W - 10, cy - 30), 0, GRN, 5) if False else ''
    save('c17-oncoming', f'0 0 {W} {H}', clipped(g, W, H))

    # A/B
    g = inter(W, H, cx, cy, rw)
    g += PG([(cx, cy - 22), (cx + 22, cy), (cx, cy + 22), (cx - 22, cy)], fill='none', stroke=WHITE, stroke_width=3, stroke_dasharray='6 5')
    g += vcar(cx - 12, cy + 14, 0, OR, 1.2)
    g += pa(f'M{cx-12},{cy-20} C{cx-12},{cy-34} {cx-6},{cy-32} {cx+30},{cy-30} L{W-20},{cy-30}', (W - 6, cy - 30), 0, '#94a3b8', 6, '10 7')
    g += vcar(rx, cy - 110, 180, CARB, 1.2) + arrow(rx, cy - 74, rx, cy + 150, GRN, 5, 12)
    g += C(cx - 56, cy + 22, 15, fill=DARK) + T(cx - 56, cy + 29, 'A', WHITE, 20) + C(rx + 40, cy - 110, 15, fill=DARK) + T(rx + 40, cy - 103, 'B', WHITE, 20)
    save('c17-ab', f'0 0 {W} {H}', clipped(g, W, H))

    # uchirinsa
    W, H = 480, 480
    g = R(0, 0, W, H, 14, fill=SIDE) + R(220, 0, 260, H, 0, fill=ROAD).replace('', '')
    g = R(0, 0, W, H, 14, fill=SIDE) + R(150, 0, 140, H, 0, fill=ROAD) + R(0, 150, W, 140, 0, fill=ROAD)
    g += R(0, 0, 150, 150, 0, fill=SIDE) + R(290, 0, 190, 150, 0, fill=SIDE) + R(0, 290, 150, 190, 0, fill=SIDE) + R(290, 290, 190, 190, 0, fill=SIDE)
    g += L(220, 0, 220, 150, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(220, 290, 220, 480, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(0, 220, 150, 220, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(290, 220, 480, 220, WHITE, 3, cap='butt', stroke_dasharray='14 10')
    # tracks: front outer, rear inner
    fr = 'M185,470 L185,330 C185,260 160,246 40,246'
    rr = 'M165,470 L165,330 C165,280 150,262 40,262'
    g += PG([(185, 470), (185, 330), (172, 285), (130, 252), (40, 246), (40, 262), (120, 268), (150, 290), (165, 330), (165, 470)], fill=RED, opacity=.25)
    g += P('M185,470 L185,330 C185,282 150,246 40,246', fill='none', stroke=DARK, stroke_width=3, stroke_dasharray='8 6') + P('M158,470 L158,330 C158,296 130,262 40,262', fill='none', stroke=RED, stroke_width=3, stroke_dasharray='8 6')
    g += vtruck(198, 328, -22, TRK, 1.6)
    g += vmoped(128, 332, 0, 1.4) + C(112, 300, 15, fill=YEL, stroke=RED, stroke_width=3) + T(112, 310, '!', RED, 22)
    g += callout(1, 24, 24)
    save('c17-uchirinsa', f'0 0 {W} {H}', clipped(g, W, H))
GRY = '#94a3b8'
ch17()

# ================================================================== CH 18
def ch18():
    W, H = 460, 460; cx = cy = 230; rw = 110
    def prio_sign(x, y, s=1.0):
        g = L(0, 0, 0, 44, '#64748b', 4) + R(-20, -48, 40, 48, 5, fill=BLUE, stroke=WHITE, stroke_width=2) + PG([(0, -44), (11, -30), (-11, -30)], fill=WHITE) + R(-4, -32, 8, 28, 0, fill=WHITE) + R(-14, -20, 28, 3, 0, fill=WHITE)
        return G(g, f'translate({x},{y}) scale({s})')
    # priority: centre line continues through intersection
    g = inter(W, H, cx, cy, rw, stops=False)
    g += L(cx, 0, cx, H, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(cx - rw / 2, 0, cx - rw / 2, H, WHITE, 4, cap='butt').replace('', '') + L(cx + rw / 2, 0, cx + rw / 2, H, WHITE, 4, cap='butt').replace('', '')
    g += R(cx - rw / 2, cy - rw / 2, rw, rw, 0, fill=ROAD) + L(cx, cy - rw / 2, cx, cy + rw / 2, WHITE, 3, cap='butt', stroke_dasharray='14 10')
    g += L(cx - rw / 2 - 8, cy - rw / 2, cx - rw / 2 - 8, cy, WHITE, 6, cap='butt')
    g += prio_sign(cx - rw / 2 - 30, 110, 1.2) + vcar(cx + 27, 100, 180, CARB, 1.1) + arrow(cx + 27, 135, cx + 27, 400, GRN, 5, 12)
    g += vmoped(60, cy - 30, 90, 1.3) + callout(1, 24, 24)
    save('c18-priority', f'0 0 {W} {H}', clipped(g, W, H))

    # wide vs narrow
    g = R(0, 0, W, H, 14, fill=SIDE) + R(170, 0, 200, H, 0, fill=ROAD) + R(0, 195, 170, 70, 0, fill=ROAD) + R(370, 195, 90, 70, 0, fill=ROAD)
    g += L(270, 0, 270, 195, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(270, 265, 270, H, WHITE, 3, cap='butt', stroke_dasharray='14 10')
    g += T(40, 246, '狭', WHITE, 34)
    g += vcar(230, 90, 180, CARB, 1.2) + arrow(230, 130, 230, 400, GRN, 5, 12)
    g += vmoped(115, 230, 90, 1.3) + pa('M140,230 L185,230', (200, 230), 0, '#94a3b8', 5, '8 6') + xb(176, 230, 12)
    g += callout(1, 24, 24) + R(0, 0, 0, 0).replace('', '')
    g += T(320, 340, '広', WHITE, 44)
    save('c18-wide', f'0 0 {W} {H}', clipped(g, W, H))

    # left first (two panels)
    W2, H2 = 440, 440; c2 = 220; r2 = 110
    g = inter(W2, H2, c2, c2, r2)
    g += vmoped(c2 - 27, c2 + 130, 0, 1.4) + vcar(60, c2 + 28, 90, CARB, 1.2).replace('', '') + arrow(20, c2 + 28, 140, c2 + 28, GRN, 5, 12).replace('', '')
    g = inter(W2, H2, c2, c2, r2)
    # car from left (west) heading east in north half
    g += vcar(60, c2 - 27, 90, CARB, 1.2) + arrow(95, c2 - 27, 190, c2 - 27, GRN, 5, 12)
    g += vmoped(c2 - 27, c2 + 150, 0, 1.4) + pa(f'M{c2-27},{c2+110} L{c2-27},{c2+80}', (c2 - 27, c2 + 76), -90, '#94a3b8', 5, '6 5') + xb(c2 - 27, c2 + 60, 14)
    g += callout(1, 24, 24)
    p1 = clipped(g, W2, H2)
    g = inter(W2, H2, c2, c2, r2).replace(WHITE, WHITE)
    g += R(c2 - 8, 0, 16, H2, 0, fill='#a8a29e', opacity=0)
    g += L(c2 + 56, 0, c2 + 56, c2 - 55, '#e5e7eb', 3)
    tram = G(R(-32, -17, 64, 34, 8, fill=WHITE, stroke=GRN, stroke_width=3) + ''.join(R(xx, -11, 12, 22, 2, fill='#bfdbfe') for xx in (-26, -8, 10)) , f'translate({c2+130},{c2-27})')
    g += R(c2 + 55, c2 - 40, 130, 26, 0, fill='#a8a29e').replace('', '')
    g += R(c2 + 55, c2 - 42, 140, 30, 0, fill='#a8a29e') + ''.join(R(xx, c2 - 40, 6, 26, 0, fill='#78716c') for xx in range(c2 + 56, c2 + 195, 14)) + L(c2 + 55, c2 - 36, W2, c2 - 36, '#e5e7eb', 3) + L(c2 + 55, c2 - 18, W2, c2 - 18, '#e5e7eb', 3)
    tram = G(R(-34, -16, 68, 32, 8, fill=WHITE, stroke=GRN, stroke_width=3) + ''.join(R(xx, -10, 14, 20, 2, fill='#bfdbfe') for xx in (-26, -7, 12)), f'translate({c2+120},{c2-27})')
    g += tram + arrow(c2 + 80, c2 - 27, c2 + 40, c2 - 27, GRN, 5, 12)
    g += vmoped(c2 - 27, c2 + 150, 0, 1.4) + xb(c2 - 27, c2 + 70, 14) + callout(2, 24, 24)
    p2 = clipped(g, W2, H2)
    save('c18-left-first', '0 0 900 440', G(p1, 'translate(0,0)') + G(p2, 'translate(460,0)'))

    # stop sign
    tri = lambda: PG([(8, 14), (192, 14), (100, 176)], fill=WHITE) + PG([(30, 28), (170, 28), (100, 152)], fill=RED)
    sign = tri() + T(100, 68, '止まれ', WHITE, 26)
    W, H = 640, 400
    g = R(0, 0, W, H, 14, fill=GRASS) + R(0, 0, 0, 0)
    g = R(0, 0, W, H, 14, fill=SIDE) + R(0, 150, W, 100, 0, fill=ROAD) + R(300, 0, 120, 400, 0, fill=ROAD) + R(300, 150, 120, 100, 0, fill=ROAD)
    g = R(0, 0, W, H, 14, fill=SIDE) + R(200, 0, 120, H, 0, fill=ROAD) + R(200, 0, 120, H, 0, fill=ROAD) + R(200, 130, 440, 100, 0, fill=ROAD)
    g = R(0, 0, W, H, 14, fill=SIDE) + R(30, 150, 580, 100, 0, fill=ROAD) + R(30, 150, 100, 100, 0, fill=ROAD)
    g = R(0, 0, W, H, 14, fill=SIDE) + R(0, 110, W, 120, 0, fill=ROAD) + R(210, 230, 120, 170, 0, fill=ROAD)
    g += L(0, 170, 210, 170, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(330, 170, W, 170, WHITE, 3, cap='butt', stroke_dasharray='14 10')
    g += L(210, 230, 330, 230, WHITE, 3, cap='butt', stroke_dasharray='0 0').replace('', '')
    g += L(210, 262, 270, 262, WHITE, 8, cap='butt')
    g += vmoped(240, 300, 0, 1.4) + vcar(120, 140, 90, CARB, 1.2) + arrow(150, 140, 230, 140, GRN, 4, 11) + vcar(520, 205, 270, CARB, 1.2) + arrow(470, 205, 370, 205, GRN, 4, 11)
    g += G(L(100, 150, 100, 300, '#64748b', 5) + sign, 'translate(110,240) scale(.5)')
    g += okb(580, 30) + callout(1, 24, 24)
    save('c18-stop-sign', f'0 0 {W} {H}', clipped(g, W, H))

    # flash red
    W, H = 560, 380
    g = R(0, 0, W, H, 14, fill=PANEL)
    sc = inter(300, 300, 150, 150, 110)
    g += G(clipped(sc, 300, 300, 10), 'translate(240,70)')
    g += vmoped(240 + 123, 70 + 235, 0, 1.4)
    g += vcar(240 + 56, 70 + 123, 90, CARB, 1.2).replace('', '') + vcar(240 + 255, 70 + 177, 270, CARG, 1.1)
    g += G(sig_head('r', None, True), 'translate(8,60) scale(1.2)') + L(52, 100, 52, 360, '#64748b', 7)
    g += callout(1, 24, 24)
    save('c18-flash-red', f'0 0 {W} {H}', g)

    # practice
    W, H = 460, 460
    g = R(0, 0, W, H, 14, fill=SIDE) + R(150, 0, 160, H, 0, fill=ROAD) + R(0, 190, 150, 70, 0, fill=ROAD) + R(310, 190, 150, 70, 0, fill=ROAD)
    g += L(230, 0, 230, 190, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(230, 260, 230, H, WHITE, 3, cap='butt', stroke_dasharray='14 10')
    g += vmoped(90, 237, 90, 1.4) + vcar(260, 90, 180, CARB, 1.3) + arrow(260, 130, 260, 380, GRN, 5, 12)
    g += C(60, 180, 15, fill=DARK) + T(60, 187, 'A', WHITE, 20) + C(300, 60, 15, fill=DARK) + T(300, 67, 'B', WHITE, 20)
    g += T(75, 300, '狭い', DARK, 24) + T(375, 330, '広い', DARK, 24)
    save('c18-practice', f'0 0 {W} {H}', clipped(g, W, H))
ch18()

# ================================================================== CH 19
def ch19():
    b = R(0, 0, 880, 230, 14, fill=PANEL)
    ground = 176
    # fire
    g = R(0, 50, 118, 62, 4, fill=RED) + R(118, 66, 56, 46, 8, fill=RED) + P('M124,72 L150,72 L162,92 L124,92Z', fill='#dbeafe') + R(0, 78, 174, 8, 0, fill=WHITE)
    g += L(8, 40, 100, 40, GRAYL, 4) + L(8, 48, 100, 48, GRAYL, 4) + ''.join(L(x, 40, x, 48, GRAYL, 2) for x in range(16, 100, 12))
    g += lightbar(138, 60, 28) + C(40, 114, 17, fill=DARK) + C(140, 114, 17, fill=DARK) + C(40, 114, 6, fill='#cbd5e1') + C(140, 114, 6, fill='#cbd5e1')
    b += G(g, 'translate(26,50)')
    # ambulance
    g = R(0, 20, 118, 92, 8, fill=WHITE, stroke=GRAYL, stroke_width=2) + R(118, 50, 54, 62, 8, fill=WHITE, stroke=GRAYL, stroke_width=2) + P('M126,56 L150,56 L162,76 L126,76Z', fill='#dbeafe') + R(0, 86, 172, 8, 0, fill=RED)
    g += R(52, 34, 14, 40, 0, fill=RED) + R(39, 47, 40, 14, 0, fill=RED) + lightbar(134, 44, 28) + C(36, 114, 17, fill=DARK) + C(138, 114, 17, fill=DARK) + C(36, 114, 6, fill='#cbd5e1') + C(138, 114, 6, fill='#cbd5e1')
    b += G(g, 'translate(243,52)')
    # patrol
    g = R(0, 52, 176, 36, 12, fill=DARK) + P('M32,54 Q44,14 76,14 L112,14 Q142,16 152,54 Z', fill=WHITE, stroke=DARK, stroke_width=3) + P('M44,52 Q52,24 76,24 L88,24 L88,52Z', fill='#dbeafe') + P('M98,24 L112,24 Q130,26 138,52 L98,52Z', fill='#dbeafe') + R(0, 66, 176, 6, 0, fill=WHITE)
    g += lightbar(94, 8, 30) + C(40, 90, 17, fill=DARK, stroke=WHITE, stroke_width=3) + C(138, 90, 17, fill=DARK, stroke=WHITE, stroke_width=3)
    b += G(g, 'translate(470,68)')
    # moto
    g = moped('#f8fafc') + rider('upright')
    g += C(50, 100, 7, fill=RED) + rays(50, 100, 7, RED, 8, 3)
    b += G(g, 'translate(680,34) scale(.62)')
    b += L(20, 188, 860, 188, SIDE, 5)
    save('c19-vehicles', '0 0 880 230', b)

    # intersection
    W, H = 440, 440; c = 220; rw = 110
    g = inter(W, H, c, c, rw)
    g += vfire(60, c - 27, 90, 1.2).replace('', '')
    g = inter(W, H, c, c, rw)
    # emergency approaching from right (west bound) in south half
    g += vfire(380, c + 27, 270, 1.2) + arrow(330, c + 27, 240, c + 27, RED, 5, 12)
    g += vmoped(c - 27, c + 135, 0, 1.4) + okb(c + 20, c + 135, 14).replace('', '')
    g += callout(1, 24, 24)
    p1 = clipped(g, W, H)
    g = R(0, 0, W, H, 14, fill=SIDE) + R(100, 0, 240, H, 0, fill=ROAD) + R(0, 150, 100, 240, 0, fill=ROAD).replace('', '')
    g = inter(W, H, c, c, rw)
    g += oneway_sign(c - 105, c - 120, 0, 1.0)
    g += vfire(c - 27, c + 180, 0, 1.2) + arrow(c - 27, c + 120, c - 27, c + 60, RED, 5, 12).replace('', '')
    g += vmoped(c + 27, c + 150, 0, 1.4)
    g += callout(2, 24, 24)
    p2 = clipped(g, W, H)
    save('c19-intersection', '0 0 900 440', G(p1, 'translate(0,0)') + G(p2, 'translate(460,0)'))

    # road
    W, H = 440, 440
    g = R(0, 0, W, H, 14, fill=GRASS) + R(70, 0, 300, H, 0, fill=ROAD) + L(220, 0, 220, H, WHITE, 3, cap='butt', stroke_dasharray='16 12') + R(0, 0, 70, H, 0, fill=SIDE)
    g += vmoped(130, 310, 0, 1.4) + vamb(170, 400, 0, 1.2).replace('', '') + vamb(190, 140, 0, 1.0).replace('', '')
    g = R(0, 0, W, H, 14, fill=GRASS) + R(70, 0, 300, H, 0, fill=ROAD) + L(220, 0, 220, H, WHITE, 3, cap='butt', stroke_dasharray='16 12') + R(0, 0, 70, H, 0, fill=SIDE)
    g += vmoped(112, 250, 0, 1.4) + vamb(172, 400, 0, 1.2) + arrow(172, 350, 172, 130, RED, 5, 12, dash='8 6') + arrow(112, 215, 90, 215, GRN, 0, 1).replace('', '')
    g += arrow(130, 262, 100, 262, GRN, 4, 11).replace('', '') + callout(1, 24, 24)
    q1 = clipped(g, W, H)
    g = R(0, 0, W, H, 14, fill=GRASS) + R(70, 0, 300, H, 0, fill=ROAD) + L(70, 0, 70, H, WHITE, 4, cap='butt') + L(370, 0, 370, H, WHITE, 4, cap='butt') + L(220, 0, 220, H, WHITE, 3, cap='butt', stroke_dasharray='16 12', opacity=0.0)
    g += oneway_sign(40, 130, 0, 1.0) + vmoped(335, 250, 0, 1.4) + vamb(210, 400, 0, 1.2) + arrow(210, 350, 210, 130, RED, 5, 12, dash='8 6') + callout(2, 24, 24)
    q2 = clipped(g, W, H)
    save('c19-road', '0 0 900 440', G(q1, 'translate(0,0)') + G(q2, 'translate(460,0)'))
ch19()

# ================================================================== CH 20
def bus_sym(x=100, y=60, s=1.0, bg=BLUE):
    g = R(-48, -26, 96, 52, 10, fill=WHITE) + R(-40, -18, 24, 18, 3, fill=bg) + R(-10, -18, 24, 18, 3, fill=bg) + R(20, -18, 20, 18, 3, fill=bg) + R(-48, 8, 96, 6, 0, fill=bg) + C(-28, 28, 9, fill=WHITE, stroke=bg, stroke_width=3) + C(28, 28, 9, fill=WHITE, stroke=bg, stroke_width=3)
    return G(g, f'translate({x},{y}) scale({s})')

def ch20():
    W, H = 640, 300
    g = R(0, 0, W, H, 14, fill=SIDE) + R(0, 66, W, 190, 0, fill=ROAD) + L(0, 160, W, 160, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += R(0, 60, W, 6, 0, fill='#9ca3af') + R(250, 16, 110, 34, 4, fill='#cbd5e1', stroke=GRAYL, stroke_width=2) + R(262, 26, 86, 6, 0, fill=BLUE)
    g += vbus(300, 112, 90, .9) + C(255, 128, 6, fill=OR) + rays(255, 128, 6, OR, 8, 2.5) + C(345, 128, 6, fill=OR) + rays(345, 128, 6, OR, 8, 2.5)
    g += pa('M360,112 C430,112 430,205 530,205', (546, 205), 0, GRY, 5, '10 7')
    g += vmoped(100, 112, 90, 1.3) + pa('M126,112 C190,112 220,205 300,205 L420,205 C440,205 440,150 452,140', (458, 134), -50, RED, 5, '8 6') + xb(455, 195, 14)
    g += callout(1, 24, 24)
    save('c20-bus-start', f'0 0 {W} {H}', clipped(g, W, H))

    def bsign(txt):
        return bsquare() + bus_sym(100, 58, 1.0) + L(100, 140, 100, 98, WHITE, 0).replace('', '') + PG([(100, 92), (118, 114), (82, 114)], fill=WHITE).replace('', '') + R(94, 100, 12, 20, 0, fill=WHITE).replace('', '') + T(100, 178, txt, WHITE, 38)
    def bsign2(txt):
        s = bsquare() + bus_sym(100, 52, .95) + PG([(100, 76), (116, 96), (84, 96)], fill=WHITE) + R(95, 94, 10, 22, 0, fill=WHITE) + T(100, 160, txt, WHITE, 40)
        return s
    save('s-bus-senyo', '0 0 200 200', bsign2('専用'))
    save('s-bus-yusen', '0 0 200 200', bsign2('優先'))

    def bm(txt, dashed=False):
        g = R(0, 0, 200, 270, 14, fill='#9ca3af') + L(32, 0, 32, 270, WHITE, 5, cap='butt') + L(168, 0, 168, 270, WHITE, 5, cap='butt', **({'stroke_dasharray': '24 16'} if dashed else {}))
        for i, ch in enumerate(txt): g += T(100, 56 + i * 44, ch, WHITE, 40)
        g += T(100, 252, '7-9', WHITE, 32)
        return g
    save('m-bus-senyo', '0 0 200 270', bm('バス専用'))
    save('m-bus-yusen', '0 0 200 270', bm('バス優先', True))

    W, H = 440, 440
    def lane_sign(x, y):
        return G(bsquare() + bus_sym(100, 78, 1.1) + PG([(100, 112), (116, 132), (84, 132)], fill=WHITE) + R(95, 130, 10, 24, 0, fill=WHITE), f'translate({x},{y}) scale(.36)')
    g = R(0, 0, W, H, 14, fill=GRASS) + R(40, 0, 360, H, 0, fill=ROAD) + R(130, 0, 270, H, 0, fill='#6b7280').replace('', '')
    g = R(0, 0, W, H, 14, fill=GRASS) + R(40, 0, 360, H, 0, fill=ROAD) + R(40, 0, 130, H, 0, fill='#a35a3a', opacity=.55)
    g += L(170, 0, 170, H, WHITE, 4, cap='butt') + L(285, 0, 285, H, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += lane_sign(54, 14) + vmoped(105, 280, 0, 1.4) + vcar(230, 200, 0, CARB, 1.2).replace('', '') + vcar(340, 300, 0, CARB, 1.2)
    g += okb(150, 280, 15) + callout(1, 24, 24)
    p1 = clipped(g, W, H)
    g = R(0, 0, W, H, 14, fill=GRASS) + R(40, 0, 360, H, 0, fill=ROAD) + R(40, 0, 130, H, 0, fill='#a35a3a', opacity=.55)
    g += L(170, 0, 170, H, WHITE, 3, cap='butt', stroke_dasharray='16 12') + L(285, 0, 285, H, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += lane_sign(54, 14) + vmoped(105, 170, 0, 1.4) + arrow(105, 135, 105, 70, GRN, 5, 12) + vbus(105, 360, 0, 1.0) + vcar(230, 250, 0, CARB, 1.2)
    g += pa('M150,220 C150,190 200,190 225,150', (230, 142), -60, GRN, 5).replace('', '') + callout(2, 24, 24) + okb(150, 170, 15)
    p2 = clipped(g, W, H)
    save('c20-lanes', '0 0 900 440', G(p1, 'translate(0,0)') + G(p2, 'translate(460,0)'))
ch20()

if __name__ == '__main__':
    print(len(IDS), 'figures written to', OUT)
