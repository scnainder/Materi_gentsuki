#!/usr/bin/env python3
"""Part 3 illustrations (ch21-30). Reuses part-1 + part-2 helpers. Run: python3 illustrations.py"""
import os, sys, math, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
P1 = os.path.join(ROOT, 'ebook-part1')
P2 = os.path.join(ROOT, 'ebook-part2')
OUT = os.path.join(HERE, 'svg')

# ---- part-1 helpers (no file writes)
def save(*a, **k): pass
_src = open(os.path.join(P1, 'illustrations.py'), encoding='utf-8').read()
_src = _src.replace('def save(', 'def _p1_save(').split("if __name__ == '__main__':")[0]
exec(compile(_src, 'part1', 'exec'), globals())

# ---- part-2 helper section only
_s2 = open(os.path.join(P2, 'illustrations.py'), encoding='utf-8').read()
_a = _s2.index('# ------------------------------------------------------------------ helpers')
_b = _s2.index('# ================================================================== CH 11')
exec(compile(_s2[_a:_b], 'part2-helpers', 'exec'), globals())

IDS = []
def save(id_, vb, body):
    os.makedirs(OUT, exist_ok=True)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" stroke-linejoin="round">{body}</svg>'
    with open(os.path.join(OUT, id_ + '.svg'), 'w', encoding='utf-8') as f:
        f.write(svg)
    IDS.append(id_)

os.makedirs(OUT, exist_ok=True)
for n in 's-odan-hodo s-oikoshi-migi m-tenkai-kinshi'.split():
    shutil.copy(os.path.join(P1, 'svg', n + '.svg'), os.path.join(OUT, n + '.svg'))
    IDS.append(n)

# ------------------------------------------------------------------ local helpers
def grid(bodies, cols, pw, ph, gap=10, numbered=True):
    n = len(bodies); rows = math.ceil(n / cols)
    W = cols * pw + (cols - 1) * gap; H = rows * ph + (rows - 1) * gap
    out = ''
    for i, b in enumerate(bodies):
        r, c = divmod(i, cols)
        k = min(cols, n - r * cols)
        x0 = (W - (k * pw + (k - 1) * gap)) / 2 + c * (pw + gap)
        if numbered: b += callout(i + 1, 20, 20)
        out += G(clipped(b, pw, ph), f'translate({x0},{r * (ph + gap)})')
    return f'0 0 {W} {H}', out

def blink(x, y): return C(x, y, 3.5, fill=OR) + rays(x, y, 3, OR, 6, 2.5)
def pedt(x, y, col=OR, s=.7): return G(ped_top(0, 0, col), f'translate({x},{y}) scale({s})')
def ghost(g, op=.4): return G(g, opacity=op)
def rdash(d, end, ang, col=RED, w=5): return pa(d, end, ang, col, w, '9 6')
def dim30(x, y1, y2, label='30m'):
    return arrow(x, y1, x, y2, DARK, 2.5, 9, both=True) + R(x + 8, (y1 + y2) / 2 - 11, 50, 22, 6, fill=WHITE, stroke=DARK, stroke_width=1.5) + T(x + 33, (y1 + y2) / 2 + 7, label, DARK, 17)

def vtram(x, y, ln=140, doors=False):
    g = R(-19, -ln / 2, 38, ln, 8, fill='#e5e7eb', stroke=GRAYL, stroke_width=2) + R(-19, -ln / 2 + 6, 38, 10, 4, fill=GRN) + R(-19, ln / 2 - 16, 38, 10, 4, fill=GRN)
    for yy in range(int(-ln / 2 + 24), int(ln / 2 - 26), 24):
        g += R(-12, yy, 24, 14, 3, fill='#bfdbfe')
    g += R(-8, -6, 16, 12, 2, fill='#64748b').replace('', '')
    if doors:
        for yy in (-ln / 4, ln / 4): g += R(-24, yy - 8, 6, 16, 2, fill=YEL)
    return G(g, f'translate({x},{y})')

def rails(x, y0, y1):
    s = ''
    for yy in range(int(y0), int(y1), 14): s += L(x - 14, yy, x + 14, yy, '#78716c', 3, cap='butt')
    return s + L(x - 8, y0, x - 8, y1, '#e2e8f0', 3, cap='butt') + L(x + 8, y0, x + 8, y1, '#e2e8f0', 3, cap='butt')

def vroad(W, H, x0, x1, side=SIDE, center=None, dashed=True, ln=WHITE):
    s = R(0, 0, W, H, 0, fill=side) + R(x0, 0, x1 - x0, H, 0, fill=ROAD)
    if center is not None:
        s += L(center, 0, center, H, ln, 3, cap='butt', **({'stroke_dasharray': '16 12'} if dashed else {}))
    return s

def zebra(x0, x1, y, h=34):
    s = R(x0, y, x1 - x0, h, 0, fill=ROAD)
    for xx in range(int(x0) + 6, int(x1) - 8, 20): s += R(xx, y + 2, 11, h - 4, 0, fill=WHITE)
    return s

def ban(x, y, r=14): return C(x, y, r, fill=WHITE, stroke=RED, stroke_width=5) + L(x - r * .7, y - r * .7, x + r * .7, y + r * .7, RED, 5)

def horn(x, y, ang=0):
    g = ''
    for r in (16, 26, 36): g += P(f'M{-r * .7},{-r} Q0,{-r - 10} {r * .7},{-r}', fill='none', stroke=OR, stroke_width=4, stroke_linecap='round')
    return rot(g, x, y, ang)

def qb(p0, p1, p2, t):
    u = 1 - t
    x = u * u * p0[0] + 2 * u * t * p1[0] + t * t * p2[0]; y = u * u * p0[1] + 2 * u * t * p1[1] + t * t * p2[1]
    dx = 2 * u * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0]); dy = 2 * u * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1])
    return x, y, math.degrees(math.atan2(dy, dx))

def side_moped_on(x, y, ang, s=.2):
    # moped (faces right) with front wheel touching (x,y), rotated to slope
    return G(moped_side(x, y, s), f'rotate({ang} {x} {y})')

# ================================================================== CH 21
def ch21():
    W, H = 400, 260
    def stbase():
        return vroad(W, H, 40, W, SIDE) + L(40, 0, 40, H, WHITE, 3, cap='butt')
    # safety zone
    def zone(): return R(205, 20, 60, 200, 8, fill='#e5e7eb', stroke=YEL, stroke_width=4, stroke_dasharray='10 6') + L(205, 20, 205, 220, WHITE, 3)
    def pb(people):
        g = stbase() + rails(300, 0, H) + zone() + vtram(300, -20, 120)
        if people:
            for (x, y, c) in ((225, 60, OR), (245, 105, '#a855f7'), (230, 155, '#ec4899')): g += pedt(x, y, c, .8)
            g += pa('M130,215 L130,150', (130, 138), -90, GRN, 6, '9 7') + vmoped(130, 218, 0, 1.3) + callout(1, 24, 24)
        else:
            g += pa('M130,200 L130,40', (130, 26), -90, GRN, 6) + vmoped(130, 218, 0, 1.3) + okb(80, 120, 15) + callout(2, 24, 24)
        return g
    save('c21-safety-zone', '0 0 810 260', G(clipped(pb(True), W, H), 'translate(0,0)') + G(clipped(pb(False), W, H), 'translate(410,0)'))

    # tram stop, no zone: passengers crossing to the sidewalk
    g = stbase() + rails(190, 0, H) + vtram(190, 75, 150, True)
    for (x, y, c) in ((140, 62, OR), (110, 92, '#a855f7'), (80, 70, '#ec4899')): g += pedt(x, y, c, .8)
    g += arrow(128, 62, 56, 62, GRN, 3.5, 9) + arrow(98, 92, 52, 92, GRN, 3.5, 9)
    g += R(45, 168, 108, 7, 0, fill=RED) + vmoped(100, 218, 0, 1.3)
    save('c21-tram-stop', f'0 0 {W} {H}', clipped(g, W, H))

    # tram, no zone, nobody boarding: keep 1.5 m
    g = stbase() + rails(290, 0, H) + vtram(290, 110, 150)
    g += pa('M150,170 L150,50', (150, 36), -90, GRN, 6, '9 7') + vmoped(150, 190, 0, 1.3)
    g += L(168, 190, 168, 228, GRAYL, 2, stroke_dasharray='4 4') + L(271, 185, 271, 228, GRAYL, 2, stroke_dasharray='4 4')
    g += arrow(168, 222, 271, 222, DARK, 3, 10, both=True) + R(193, 228, 54, 24, 6, fill=WHITE, stroke=DARK, stroke_width=1.5) + T(220, 246, '1.5m', DARK, 18)
    g += okb(90, 120, 16)
    save('c21-tram-ok', f'0 0 {W} {H}', clipped(g, W, H))

    # parked car with opening door and child
    g = vroad(W, H, 60, 380, SIDE, 260) + L(60, 0, 60, H, WHITE, 3, cap='butt')
    g += vcar(92, 140, 0, CARG, 1.15)
    g += G(R(0, -2, 30, 5, 2, fill='#64748b', stroke=DARK, stroke_width=1), 'translate(107,128) rotate(-40)')
    g += pedt(150, 92, '#facc15', .85) + arrow(128, 92, 168, 92, RED, 3.5, 10)
    g += C(190, 60, 17, fill=YEL, stroke=RED, stroke_width=4) + T(190, 72, '!', RED, 26)
    g += vmoped(215, 205, 0, 1.3) + pa('M215,170 L215,60', (215, 46), -90, GRN, 6)
    g += arrow(114, 232, 202, 232, DARK, 3, 10, both=True) + L(114, 160, 114, 240, GRAYL, 2, stroke_dasharray='4 4') + L(202, 190, 202, 240, GRAYL, 2, stroke_dasharray='4 4')
    save('c21-parked-car', f'0 0 {W} {H}', clipped(g, W, H))
ch21()

# ================================================================== CH 22
def ch22():
    W, H = 400, 260
    g = vroad(W, H, 110, 290, GRASS, 200, True) + L(110, 0, 110, H, WHITE, 3, cap='butt') + L(290, 0, 290, H, WHITE, 3, cap='butt')
    g += zebra(110, 290, 50, 40) + L(110, 150, 200, 150, WHITE, 7, cap='butt')
    g += pedt(150, 70, OR, .9) + arrow(125, 70, 180, 70, DARK, 3, 9)
    g += vmoped(155, 205, 0, 1.3) + arrow(155, 178, 155, 160, RED, 5, 10) + L(138, 158, 172, 158, RED, 6, cap='butt').replace('', '')
    save('c22-crosswalk', f'0 0 {W} {H}', clipped(g, W, H))

    g = vroad(W, H, 70, 392, GRASS, 330, True) + L(70, 0, 70, H, WHITE, 3, cap='butt') + L(392, 0, 392, H, WHITE, 3, cap='butt')
    g += zebra(70, 392, 40, 40) + L(70, 130, 330, 130, WHITE, 6, cap='butt')
    g += vcar(150, 160, 0, CARB, 1.2) + pedt(215, 60, OR, .9) + arrow(235, 60, 290, 60, DARK, 3, 9)
    g += vmoped(270, 215, 0, 1.3) + pa('M270,180 L270,148', (270, 138), -90, RED, 5) + L(254, 136, 286, 136, RED, 6, cap='butt')
    g += xb(270, 100, 15) + L(215, 62, 215, 62, DARK, 1)
    save('c22-stopped-car', f'0 0 {W} {H}', clipped(g, W, H))

    b = road_bg() + zebra(0, 200, 14, 36).replace('', '')
    b = R(0, 0, 200, 200, 14, fill='#9ca3af') + R(0, 14, 200, 38, 0, fill='#9ca3af')
    for xx in range(14, 190, 22): b += R(xx, 14, 12, 38, 0, fill=WHITE)
    for cy in (100, 156):
        b += PG([(100, cy - 24), (122, cy), (100, cy + 24), (78, cy)], fill='none', stroke=WHITE, stroke_width=5)
    b += L(100, 200, 100, 180, WHITE, 5, cap='butt').replace('', '')
    save('m-diamond', '0 0 200 200', b)
ch22()

# ================================================================== CH 23
def ch23():
    def pbg(): return R(0, 0, 200, 200, 14, fill=PANEL)
    # 1 child alone
    p1 = pbg() + G(person_front(0, 0, 1.0, '#ef4444', True), 'translate(100,52) scale(.85)')
    # 2 wheelchair
    p2 = pbg() + G(C(0, 0, 12, fill=SKIN) + L(0, 18, 0, 60, JACKET, 22) + L(0, 64, 30, 64, PANTS, 12) + L(30, 66, 32, 104, PANTS, 10) + R(26, 100, 14, 6, 2, fill=DARK)
                   + C(-6, 88, 34, fill='none', stroke=DARK, stroke_width=6) + C(-6, 88, 26, fill='none', stroke='#94a3b8', stroke_width=2) + C(-6, 88, 5, fill=DARK) + L(-18, 40, -34, 36, DARK, 5) + L(0, 40, 24, 56, JACKET, 8),
                   'translate(96,46) scale(.95)')
    # 3 white cane
    p3 = pbg() + G(person_front(0, 0, 1.0, '#7c3aed') + R(-10, -3, 20, 6, 2, fill=DARK) + L(22, 52, 44, 116, DARK, 7) + L(22, 52, 44, 116, WHITE, 4) + L(33, 84, 38, 102, RED, 4), 'translate(88,50) scale(.85)')
    # 4 guide dog
    dog = el('ellipse', cx=64, cy=94, rx=26, ry=13, fill='#d6a35a') + C(94, 80, 11, fill='#d6a35a') + P('M98,70 L106,84 L96,84Z', fill='#92613a') + C(98, 80, 2, fill=DARK) + L(46, 102, 46, 122, '#d6a35a', 6) + L(80, 102, 80, 122, '#d6a35a', 6) + L(54, 102, 54, 120, '#b8843c', 5) + L(72, 102, 72, 120, '#b8843c', 5) + P('M40,88 Q26,80 28,66', fill='none', stroke='#d6a35a', stroke_width=5, stroke_linecap='round') + L(58, 82, 78, 82, DARK, 4) + L(20, 56, 66, 84, DARK, 2.5)
    p4 = pbg() + G(person_front(0, 0, 1.0, '#0d9488') + R(-10, -3, 20, 6, 2, fill=DARK) + dog, 'translate(58,48) scale(.85)')
    vb, body = grid([p1, p2, p3, p4], 2, 200, 200)
    save('c23-vulnerable', vb, body)

    # school bus
    W, H = 400, 260
    g = vroad(W, H, 45, W, SIDE) + L(45, 0, 45, H, WHITE, 3, cap='butt') + L(330, 0, 330, H, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += vbus(110, 110, 0, 1.15, '#f59e0b') + R(88, 100, 6, 24, 1, fill=GRN)
    g += rays(92, 56, 3, YEL, 6, 2.5) + rays(128, 56, 3, YEL, 6, 2.5)
    g += pedt(66, 96, '#ef4444', .6) + pedt(70, 140, OR, .6) + pedt(176, 150, '#facc15', .6)
    g += vmoped(245, 215, 0, 1.3) + pa('M245,180 L245,130', (245, 116), -90, GRN, 6, '9 7')
    g += C(176, 118, 14, fill=YEL, stroke=RED, stroke_width=3.5) + T(176, 128, '!', RED, 20)
    save('c23-school-bus', f'0 0 {W} {H}', clipped(g, W, H))

    # marks
    save('mk-shoshinsha', '0 0 200 200',
         PG([(22, 22), (100, 66), (100, 186), (36, 98)], fill='#f5b800', stroke='#ffffff', stroke_width=4) +
         PG([(178, 22), (100, 66), (100, 186), (164, 98)], fill='#15803d', stroke='#ffffff', stroke_width=4) +
         '')
    # elderly: four leaves in 4 colours
    leaf = lambda col, a: G(P('M0,0 C14,-30 50,-44 70,-34 C74,-12 56,18 0,0 Z', fill=col, stroke=WHITE, stroke_width=3), f'translate(100,100) rotate({a})')
    save('mk-koreisha', '0 0 200 200', C(100, 100, 94, fill='#f1f5f9') + leaf('#f97316', 180) + leaf('#a3e635', -90) + leaf('#facc15', 90) + leaf('#15803d', 0))
    cl = ''.join(G(C(0, -24, 22, fill=WHITE) + C(0, -24, 22, fill=WHITE), f'rotate({a} 100 100) translate(100,100)') for a in (0, 90, 180, 270))
    clover = ''.join(G(C(-13, -22, 20, fill=WHITE) + C(13, -22, 20, fill=WHITE), f'translate(100,98) rotate({a})') for a in (0, 90, 180, 270))
    save('mk-shintai', '0 0 200 200', C(100, 100, 94, fill='#1e3a8a') + clover + P('M100,128 L100,160 Q100,178 118,176', fill='none', stroke=WHITE, stroke_width=7, stroke_linecap='round'))
    def wing(a, col): return G(P('M0,0 C-8,-34 -52,-62 -70,-40 C-80,-18 -52,6 0,0 Z', fill=col, stroke=WHITE, stroke_width=2), f'translate(100,92) scale({a},1)')
    bf = wing(1, '#facc15') + wing(-1, '#16a34a')
    bf += G(P('M0,2 C-6,24 -40,52 -52,38 C-56,24 -30,8 0,2Z', fill='#facc15', stroke=WHITE, stroke_width=2), 'translate(100,100)') + G(P('M0,2 C-6,24 -40,52 -52,38 C-56,24 -30,8 0,2Z', fill='#16a34a', stroke=WHITE, stroke_width=2), 'translate(100,100) scale(-1,1)')
    bf += el('ellipse', cx=100, cy=104, rx=5, ry=30, fill=DARK) + L(98, 76, 88, 58, DARK, 2.5) + L(102, 76, 112, 58, DARK, 2.5)
    save('mk-chokaku', '0 0 200 200', C(100, 100, 94, fill='#334155') + bf)
    save('mk-karimen', '0 0 200 200', R(10, 46, 180, 108, 8, fill=WHITE, stroke=DARK, stroke_width=5) + T(100, 94, '仮免許', RED, 38) + T(100, 138, '練習中', RED, 38))
ch23()

# ================================================================== CH 24
def place(kind, W=200, H=170, flag=None):
    """one 200x170 'special place' panel: kind in bend blind top down tunnel rail cross. flag: '30'"""
    g = R(0, 0, W, H, 0, fill=GRASS)
    mx, my = 88, 138; hn = None; edge = None
    if kind == 'bend':
        g += P('M62,190 L62,100 Q62,40 125,40 L230,40', fill='none', stroke=ROAD, stroke_width=56) + P('M62,190 L62,100 Q62,40 125,40 L230,40', fill='none', stroke=WHITE, stroke_width=2.5, stroke_dasharray='12 9')
        g += C(120, 100, 24, fill='#6aa86a') + C(142, 120, 20, fill='#5b9a5b') + C(106, 118, 14, fill='#6aa86a')
        g += vmoped(48, 128, 0, 1.0); hn = (48, 98)
    elif kind == 'blind':
        g += R(74, 0, 52, H, 0, fill=ROAD) + R(0, 40, W, 52, 0, fill=ROAD) + L(100, 92, 100, H, WHITE, 2.5, cap='butt', stroke_dasharray='12 9') + L(100, 0, 100, 40, WHITE, 2.5, cap='butt', stroke_dasharray='12 9')
        for x0 in (0, 126): g += R(x0, 100, 74 if x0 == 0 else 74, 70, 0, fill=GRASS).replace('', '') + R(x0 + 4 if x0 == 0 else x0 + 2, 104, 66, 62, 4, fill='#cbd5e1', stroke='#94a3b8', stroke_width=2) + R((x0 + 12) if x0 == 0 else x0 + 10, 112, 50, 46, 2, fill='#e2e8f0')
        mx, my = 88, 138; edge = 92; g += vmoped(88, 138, 0, 1.0); hn = (88, 108)
    elif kind in ('top', 'down'):
        g = R(0, 0, W, H, 0, fill=SKY)
        if kind == 'top':
            p = ((-10, 150), (100, 20), (210, 150))
            land = 'M-10,150 Q100,20 210,150 L210,180 L-10,180Z'; t = .3
        else:
            p = ((-10, 40), (90, 50), (210, 165)); land = 'M-10,40 Q90,50 210,165 L210,180 L-10,180Z'; t = .42
        g += P(land, fill='#a7d19a') + P(f'M{p[0][0]},{p[0][1]} Q{p[1][0]},{p[1][1]} {p[2][0]},{p[2][1]}', fill='none', stroke=ROAD, stroke_width=10)
        x, y, a = qb(*p, t)
        g += side_moped_on(x + 18, y - 4, a, .2)
        hn = (x + 40, y - 52 + (10 if kind == 'down' else 0))
    elif kind == 'tunnel':
        g += R(0, 0, W, 60, 0, fill='#86b87a') + R(30, 0, 140, 62, 0, fill='#78716c') + P('M64,62 L64,40 Q100,-2 136,40 L136,62Z', fill='#111827') + R(74, 0, 52, H, 0, fill=ROAD).replace('', '')
        g += R(66, 62, 68, H - 62, 0, fill=ROAD) + L(100, 62, 100, H, WHITE, 2.5, cap='butt', stroke_dasharray='12 9')
        g += vmoped(84, 135, 0, 1.0); hn = (84, 105); edge = 70
    elif kind == 'rail':
        g += R(66, 0, 68, H, 0, fill=ROAD) + L(100, 90, 100, H, WHITE, 2.5, cap='butt', stroke_dasharray='12 9') + L(100, 0, 100, 40, WHITE, 2.5, cap='butt', stroke_dasharray='12 9')
        for xx in range(0, 200, 14): g += L(xx, 44, xx, 66, '#78716c', 4, cap='butt')
        g += L(0, 49, 200, 49, '#e2e8f0', 3) + L(0, 61, 200, 61, '#e2e8f0', 3)
        g += R(36, 78, 36, 7, 0, fill=RED) + R(36, 78, 12, 7, 0, fill=WHITE) + R(60, 78, 12, 7, 0, fill=WHITE) + L(36, 82, 36, 120, DARK, 3) + C(36, 66, 5, fill=RED) + C(48, 66, 5, fill=YEL)
        g += vmoped(84, 135, 0, 1.0); hn = (84, 105); edge = 84
    elif kind == 'cross':
        g += R(66, 0, 68, H, 0, fill=ROAD) + L(100, 80, 100, H, WHITE, 2.5, cap='butt', stroke_dasharray='12 9') + L(100, 0, 100, 24, WHITE, 2.5, cap='butt', stroke_dasharray='12 9')
        for xx in range(70, 130, 14): g += R(xx, 32, 9, 48, 0, fill=WHITE)
        g += pedt(100, 56, OR, .55)
        g += vmoped(84, 135, 0, 1.0); hn = (84, 105); edge = 84
    if flag:
        g += dim30(128, 130, edge if edge else 84)
    return g, hn

def ch24():
    ps = [place(k)[0] for k in ('bend', 'blind', 'top', 'down')]
    vb, body = grid(ps, 2, 200, 170)
    save('c24-places', vb, body)
    save('s-jokou', '0 0 200 200',
         PG([(100, 182), (14, 34), (186, 34)], fill=WHITE, stroke=RED, stroke_width=16) + T(100, 82, '徐行', DARK, 38) + T(100, 112, 'SLOW', DARK, 21))
ch24()

# ================================================================== CH 25
def rear(mode):
    g = R(-7, 88, 14, 46, 6, fill=DARK) + R(-18, 52, 36, 42, 10, fill=OR) + R(-24, 40, 48, 14, 7, fill=DARK) + R(-19, -12, 38, 56, 12, fill=JACKET)
    g += L(-50, 20, 34, 20, DARK, 5) + L(-16, 0, -46, 20, JACKET, 10) + C(-46, 20, 6, fill=SKIN)
    pts = {'left': [(16, -2), (46, 0), (46, -36)], 'right': [(16, -2), (72, -2)], 'slow': [(16, -2), (52, 40)]}[mode]
    g += poly(pts, JACKET, 10) + C(*pts[-1], 6.5, fill=SKIN)
    g += C(0, -30, 15, fill=YEL, stroke='#d97706', stroke_width=1.5) + R(-3, -44, 6, 14, 2, fill='#d97706')
    return g

def ch25():
    ps = []
    for mode in ('left', 'right', 'slow'):
        b = R(0, 0, 200, 250, 14, fill=PANEL) + G(rear(mode), 'translate(96,84)')
        if mode == 'left': b += arrow(150, 236, 50, 236, DARK, 6, 15)
        if mode == 'right': b += arrow(50, 236, 150, 236, DARK, 6, 15)
        if mode == 'slow': b += arrow(100, 198, 100, 232, RED, 6, 14) + L(76, 240, 124, 240, RED, 7, cap='butt')
        ps.append(b)
    vb, body = grid(ps, 3, 200, 250)
    save('c25-hand-signals', vb, body)

    # timing
    W, H = 400, 320
    g = inter(W, H, 200, 90, 110, False)
    lx = 178
    g += pa(f'M{lx},300 L{lx},140 Q{lx},112 150,112 L40,112', (22, 112), 180, GRN, 6, '10 7')
    g += vmoped(lx, 190, 0, 1.3) + blink(lx - 18, 168)
    g += L(262, 190, 330, 190, GRAYL, 2, stroke_dasharray='5 4') + L(262, 145, 330, 145, GRAYL, 2, stroke_dasharray='5 4')
    g += arrow(300, 190, 300, 145, DARK, 3, 11, both=True) + R(262, 153, 0, 0, 0)
    g += R(312, 154, 56, 26, 6, fill=WHITE, stroke=DARK, stroke_width=1.5) + T(340, 173, '30m', DARK, 19)
    save('c25-timing', f'0 0 {W} {H}', clipped(g, W, H))

    # roundabout
    W = H = 400; c = 200
    g = R(0, 0, W, H, 0, fill=GRASS) + R(155, 0, 90, H, 0, fill=ROAD) + R(0, 155, W, 90, 0, fill=ROAD) + C(c, c, 122, fill=ROAD)
    g += C(c, c, 55, fill=GRASS, stroke=SIDE, stroke_width=6) + C(c, c, 30, fill='#a8cf98').replace('', '')
    for (x1, y1, x2, y2) in ((200, 0, 200, 70), (200, 330, 200, 400), (0, 200, 70, 200), (330, 200, 400, 200)):
        g += L(x1, y1, x2, y2, WHITE, 3, cap='butt', stroke_dasharray='14 10')
    r = 88
    sx, sy = c - 30, c + math.sqrt(r * r - 30 * 30)
    ex, ey = c - 22, c - math.sqrt(r * r - 22 * 22)
    g += P(f'M{c-22},400 L{sx},{sy} A{r} {r} 0 0 1 {ex} {ey} L{c-22},60', fill='none', stroke=GRN, stroke_width=6, stroke_linecap='round')
    g += arrowhead(c - 22, 34, -90, 16, GRN)
    # previous exit (left arm), dashed grey
    g += P('M115,222 L60,222', fill='none', stroke=GRAYL, stroke_width=5, stroke_dasharray='9 7') + arrowhead(34, 222, 180, 14, GRAYL)
    g += L(112, 232, 112, 262, DARK, 2, stroke_dasharray='4 4').replace('', '')
    g += vmoped(c - 22, 366, 0, 1.3)
    px = c - math.sqrt(r * r - 22 * 22)
    g += G(vmoped(0, 0, -6, 1.3), f'translate({px},222)') + blink(px - 14, 200)
    g += C(px, 222, 20, fill='none', stroke=OR, stroke_width=3.5, stroke_dasharray='4 4') .replace('', '')
    g += callout(1, 24, 24)
    save('c25-roundabout', f'0 0 {W} {H}', clipped(g, W, H))
ch25()

# ================================================================== CH 26
def sign_odan():
    car = G(R(-12, -22, 24, 44, 8, fill=WHITE) + R(-8, -10, 16, 10, 3, fill=BLUE), 'translate(70,126) rotate(0) scale(1.15)')
    arr = P('M70,98 L70,70 Q70,46 100,46 L140,46', fill='none', stroke=WHITE, stroke_width=13)
    return C(100, 100, 94, fill=RED) + C(100, 100, 74, fill=BLUE) + car + arr + arrowhead(160, 46, 0, 24, WHITE) + L(52, 52, 148, 148, RED, 16, cap='butt') + ring_top()

def ch26():
    # yellow line
    W, H = 300, 260
    def lane(kind):
        g = R(0, 0, W, H, 0, fill=GRASS) + R(40, 0, 220, H, 0, fill=ROAD) + L(40, 0, 40, H, WHITE, 3, cap='butt') + L(260, 0, 260, H, WHITE, 3, cap='butt')
        g += L(144, 0, 144, H, WHITE, 3.5, cap='butt', stroke_dasharray='16 12') + L(156, 0, 156, H, YEL, 4, cap='butt')
        g += T(95, 34, 'A', WHITE, 28) + T(205, 34, 'B', WHITE, 28)
        if kind == 'ok':
            g += vcar(95, 215, 0, CARB, 1.15) + pa('M95,180 C95,130 205,130 205,80', (205, 66), -90, GRN, 6) + okb(150, 126, 17)
        else:
            g += vcar(205, 215, 0, CARB, 1.15) + pa('M205,180 C205,130 95,130 95,80', (95, 66), -90, RED, 6) + xb(150, 126, 14)
        return g
    save('c26-yellow-line', '0 0 610 260', G(clipped(lane('ok'), W, H), 'translate(0,0)') + G(clipped(lane('x'), W, H), 'translate(310,0)'))

    # roadside facility
    W, H = 400, 280
    g = R(0, 0, W, H, 0, fill='#d1d5db') + R(100, 0, 160, H, 0, fill=ROAD) + L(180, 0, 180, H, YEL, 4, cap='butt')
    g += R(80, 0, 20, H, 0, fill=SIDE) + R(260, 0, 20, H, 0, fill=SIDE) + R(80, 100, 20, 46, 0, fill=ROAD) + R(260, 96, 20, 46, 0, fill=ROAD)
    g += R(310, 150, 80, 110, 6, fill='#e2e8f0', stroke='#94a3b8', stroke_width=2) + R(310, 150, 80, 20, 6, fill=RED) + R(10, 170, 50, 90, 6, fill='#e2e8f0', stroke='#94a3b8', stroke_width=2) + R(10, 170, 50, 16, 6, fill=BLUE)
    g += vcar(140, 245, 0, CARB, 1.15)
    g += pa('M146,205 L146,170 Q146,120 192,120 L262,120', (276, 120), 0, RED, 6) + xb(226, 120, 13)
    g += pa('M134,205 L134,180 Q134,128 112,126 L96,124', (84, 124), 180, GRN, 6) + okb(116, 90, 0).replace('', '')
    g += okring(60, 124, 17, 7).replace('', '')
    g += G(sign_odan(), 'translate(284,16) scale(.26)')
    save('c26-facility', f'0 0 {W} {H}', clipped(g, W, H))

    save('s-shariyo-odan-kinshi', '0 0 200 200', sign_odan())
    u = P('M66,160 L66,84 Q66,48 100,48 Q134,48 134,84 L134,104', fill='none', stroke=WHITE, stroke_width=15)
    save('s-tenkai-kinshi', '0 0 200 200', C(100, 100, 94, fill=RED) + C(100, 100, 74, fill=BLUE) + u + arrowhead(134, 136, 90, 28, WHITE) + L(52, 52, 148, 148, RED, 16, cap='butt') + ring_top())
ch26()

# ================================================================== CH 27
def horn_sign():
    h = P('M46,86 L82,86 L130,58 L130,142 L82,114 L46,114 Z', fill=WHITE) + R(58, 114, 18, 28, 3, fill=WHITE)
    h += P('M144,80 Q158,100 144,120', fill='none', stroke=WHITE, stroke_width=7, stroke_linecap='round') + P('M156,64 Q184,100 156,136', fill='none', stroke=WHITE, stroke_width=7, stroke_linecap='round')
    return C(100, 100, 94, fill=BLUE) + C(100, 100, 85, fill='none', stroke=WHITE, stroke_width=3) + G(h, 'translate(-8,0)')

def ch27():
    save('s-keiteki', '0 0 200 200', horn_sign())
    plate = R(10, 154, 180, 92, 10, fill=WHITE, stroke=DARK, stroke_width=4) + T(100, 194, '区間内', DARK, 30) + arrow(30, 226, 170, 226, DARK, 5, 14, both=True)
    save('s-keiteki-kukan', '0 0 200 256', G(horn_sign(), 'translate(28,0) scale(.72)') + plate)
    ps = []
    for k in ('blind', 'bend', 'top'):
        g, hn = place(k)
        if k == 'blind': g += horn(88, 118)
        elif k == 'bend': g += horn(48, 108)
        else: g += horn(hn[0] - 14, hn[1] + 30, 60)
        ps.append(g)
    vb, body = grid(ps, 2, 200, 170)
    save('c27-places', vb, body)
ch27()

# ================================================================== CH 28
def road_pn(W, H, x0, x1, lines):
    g = R(0, 0, W, H, 0, fill=GRASS) + R(x0, 0, x1 - x0, H, 0, fill=ROAD) + L(x0, 0, x0, H, WHITE, 3, cap='butt') + L(x1, 0, x1, H, WHITE, 3, cap='butt')
    for lx, d in lines: g += L(lx, 0, lx, H, WHITE, 3, cap='butt', **({'stroke_dasharray': '16 12'} if d else {}))
    return g

def ch28():
    W, H = 400, 200
    def row(over):
        g = R(0, 0, W, H, 0, fill=GRASS) + R(0, 25, W, 150, 0, fill=ROAD) + L(0, 25, W, 25, WHITE, 3, cap='butt') + L(0, 175, W, 175, WHITE, 3, cap='butt') + L(0, 100, W, 100, WHITE, 3, cap='butt', stroke_dasharray='16 12')
        if over:
            g += vcar(230, 62, 90, CARG, 1.15) + vmoped(60, 62, 90, 1.3)
            g += pa('M90,62 C150,62 150,138 210,138 L290,138 C335,138 335,62 360,62', (378, 62), 0, RED, 6)
            g += ghost(vmoped(378, 62, 90, 1.3), .45).replace('', '')
        else:
            g += vcar(230, 138, 90, CARG, 1.15) + vmoped(60, 62, 90, 1.3) + pa('M90,62 L350,62', (378, 62), 0, RED, 6)
        g += callout(1, 24, 24) if False else ''
        return g
    t = clipped(row(True), W, H); b = clipped(row(False), W, H)
    n = callout(1, 22, 22) + callout(2, 22, 22)
    save('c28-oikoshi-oinuki', f'0 0 {W} 410', G(t) + G(b, 'translate(0,210)') + callout(1, 22, 22) + callout(2, 22, 232))

    # prohibited
    Wp, Hp = 200, 200
    def base(): return road_pn(Wp, Hp, 40, 160, [(100, True)])
    ps = []
    g = base() + vcar(70, 80, 0, CARG, .95) + vmoped(70, 160, 0, 1.15) + vcar(130, 36, 180, CARB, .95) + rdash('M70,128 C70,104 130,112 130,76', (130, 68), -90) + xb(100, 98, 14)
    ps.append(g)
    g = base() + vcar(70, 84, 0, CARG, .95) + blink(83, 56) + vmoped(70, 165, 0, 1.15) + rdash('M70,132 C70,104 130,108 130,52', (130, 40), -90) + xb(130, 96, 14)
    ps.append(g)
    g = base() + vcar(70, 38, 0, CARG, .95) + vmoped(70, 104, 0, 1.15) + vcar(112, 168, 10, '#dc2626', .95) + blink(124, 142) + rdash('M70,72 C70,56 130,60 130,22', (130, 12), -90) + xb(130, 50, 14)
    ps.append(g)
    g = base() + vcar(70, 98, 0, CARG, .95) + vcar(70, 20, 0, CARB, .8) + vmoped(70, 176, 0, 1.15) + rdash('M70,144 C70,120 130,130 130,76 C130,52 104,52 82,56', (74, 58), 180) + xb(102, 40, 13)
    ps.append(g)
    vb, body = grid(ps, 2, Wp, Hp)
    save('c28-prohibited', vb, body)

    # double overtaking
    Wd, Hd = 210, 240
    def base3(): return road_pn(Wd, Hd, 30, 180, [(80, True), (130, True)])
    g = base3() + vcar(55, 118, 0, CARG, .95) + vcar(105, 96, 0, '#dc2626', .95) + vmoped(105, 205, 0, 1.15) + rdash('M105,172 C105,150 155,150 155,70', (155, 58), -90) + xb(155, 112, 15) + callout(1, 22, 22)
    g2 = base3() + vmoped(55, 116, 0, 1.0) + vcar(105, 96, 0, '#dc2626', .95) + vmoped(105, 205, 0, 1.15) + pa('M105,172 C105,150 155,150 155,70', (155, 58), -90, GRN, 6) + okb(155, 112, 17) + callout(2, 22, 22)
    save('c28-double', '0 0 430 240', G(clipped(g, Wd, Hd)) + G(clipped(g2, Wd, Hd), 'translate(220,0)'))
ch28()

# ================================================================== CH 29
def ch29():
    save('s-oikoshi-kinshi', '0 0 200 270',
         C(100, 100, 94, fill=RED) + C(100, 100, 74, fill=BLUE) +
         G(R(-11, -22, 22, 44, 8, fill=WHITE) + R(-8, -8, 16, 10, 3, fill='#9ca3af'), 'translate(74,124) scale(1.3)') +
         G(R(-11, -22, 22, 44, 8, fill=RED, stroke=WHITE, stroke_width=2) + R(-8, -8, 16, 10, 3, fill='#fecaca'), 'translate(128,82) scale(1.3)') +
         L(52, 52, 148, 148, RED, 16, cap='butt') + ring_top() +
         R(22, 202, 156, 58, 8, fill=WHITE, stroke=DARK, stroke_width=4) + L(100, 192, 100, 202, '#64748b', 6) + T(100, 240, '追越し禁止', DARK, 27))
    ps = []
    for k, fl in (('blind', '30'), ('bend', None), ('top', None), ('down', None), ('tunnel', None), ('rail', '30'), ('cross', '30')):
        g, hn = place(k, flag=fl)
        g += ban(172, 24) if k not in ('top', 'down') else ban(172, 24)
        ps.append(g)
    vb, body = grid(ps, 2, 200, 170)
    save('c29-places', vb, body)
ch29()

# ================================================================== CH 30
def ch30():
    Wp, Hp = 210, 250
    def base(): return road_pn(Wp, Hp, 25, 185, [(105, True)])
    g = base() + vcar(65, 105, 0, CARG, 1.05) + vmoped(65, 205, 0, 1.2) + pa('M65,172 C65,150 145,150 145,95 C145,60 145,40 145,30', (145, 16), -90, GRN, 6) + okb(125, 140, 0).replace('', '')
    g += okring(145, 130, 16, 7) + callout(1, 22, 22)
    g2 = base() + vcar(108, 100, 8, CARG, 1.05) + blink(122, 70) + vmoped(65, 205, 0, 1.2) + pa('M65,172 L65,30', (65, 16), -90, GRN, 6) + okring(65, 118, 16, 7) + callout(2, 22, 22)
    save('c30-how', '0 0 430 250', G(clipped(g, Wp, Hp)) + G(clipped(g2, Wp, Hp), 'translate(220,0)'))

    W, H = 400, 280
    g = R(0, 0, W, H, 0, fill=GRASS) + R(50, 0, 300, H, 0, fill=ROAD) + L(50, 0, 50, H, WHITE, 3, cap='butt') + L(350, 0, 350, H, WHITE, 3, cap='butt') + rails(200, 0, H) + vtram(200, 100, 150)
    g += vmoped(115, 215, 0, 1.3) + pa('M115,180 L115,40', (115, 26), -90, GRN, 6) + okring(115, 112, 17, 7)
    save('c30-tram', f'0 0 {W} {H}', clipped(g, W, H))

    # centre lines
    Wp, Hp = 210, 260
    def lanes(lines):
        g = R(0, 0, Wp, Hp, 0, fill=GRASS) + R(25, 0, 160, Hp, 0, fill=ROAD) + L(25, 0, 25, Hp, WHITE, 3, cap='butt') + L(185, 0, 185, Hp, WHITE, 3, cap='butt')
        for lx, kind in lines:
            g += L(lx, 0, lx, Hp, YEL if kind == 'y' else WHITE, 4, cap='butt', **({'stroke_dasharray': '16 12'} if kind == 'd' else {}))
        return g + T(65, 252, 'A', WHITE, 26) + T(145, 30, 'B', WHITE, 26)
    def pair(top_ok):
        g = vcar(65, 215, 0, CARB, 1.1) + pa('M65,185 C65,150 145,150 145,112', (145, 100), -90, RED, 6) + xb(105, 150, 14)
        g += vcar(145, 110, 0, '#f59e0b', 1.0)
        return g
    # A: our side (left lane, going up)  B: oncoming (right lane, going down)
    cars = lambda: vcar(65, 200, 0, CARB, 1.0) + vcar(145, 62, 180, '#f59e0b', 1.0)
    a_path = lambda col: pa('M65,172 C65,145 145,152 145,128', (145, 116), -90, col, 6)
    b_path = lambda col: pa('M145,90 C145,113 65,107 65,130', (65, 142), 90, col, 6)
    g = lanes([(105, 'y')]) + cars() + a_path(RED) + b_path(RED) + xb(105, 149, 13) + xb(105, 110, 13) + callout(1, 22, 22)
    g2 = lanes([(99, 'y'), (111, 'd')]) + cars() + a_path(RED) + b_path(GRN) + xb(105, 149, 13) + okring(105, 110, 14, 6) + callout(2, 22, 22)
    save('c30-centerline', '0 0 430 260', G(clipped(g, Wp, Hp)) + G(clipped(g2, Wp, Hp), 'translate(220,0)'))
ch30()

if __name__ == '__main__':
    print(len(IDS), 'figures written to', OUT)
