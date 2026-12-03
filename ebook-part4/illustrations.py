#!/usr/bin/env python3
"""Part 4 illustrations (ch31-43). Reuses part-1 + part-2 helpers. Run: python3 illustrations.py"""
import os, sys, math, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
P1 = os.path.join(ROOT, 'ebook-part1')
P2 = os.path.join(ROOT, 'ebook-part2')
OUT = os.path.join(HERE, 'svg')

def save(*a, **k): pass
_src = open(os.path.join(P1, 'illustrations.py'), encoding='utf-8').read()
_src = _src.replace('def save(', 'def _p1_save(').split("if __name__ == '__main__':")[0]
exec(compile(_src, 'part1', 'exec'), globals())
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
for n in 's-chuteisha-kinshi-820 s-fumikiri'.split():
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
def lbl(x, y, s, size=16): return R(x - len(s) * size * .31 - 6, y - size * .85, len(s) * size * .62 + 12, size * 1.2, 5, fill=WHITE, stroke=DARK, stroke_width=1.3) + T(x, y, s, DARK, size)
def dimh(x1, x2, y, s, size=15): return arrow(x1, y, x2, y, DARK, 2.5, 9, both=True) + lbl((x1 + x2) / 2, y - 6, s, size)
def dimv(x, y1, y2, s, size=15): return arrow(x, y1, x, y2, DARK, 2.5, 9, both=True) + lbl(x, (y1 + y2) / 2 + 5, s, size)
def ext(x1, y1, x2, y2): return L(x1, y1, x2, y2, GRAYL, 1.6, stroke_dasharray='4 3')
def mp(x, y, s=.4, rid=True, mode='upright', body=OR): return G(moped(body) + (rider(mode) if rid else ''), f'translate({x},{y}) scale({s})')
def vroadL(W, H, x0, x1, side=GRASS, center=None, dashed=True):
    s = R(0, 0, W, H, 0, fill=side) + R(x0, 0, x1 - x0, H, 0, fill=ROAD) + L(x0, 0, x0, H, WHITE, 3, cap='butt') + L(x1, 0, x1, H, WHITE, 3, cap='butt')
    if center is not None: s += L(center, 0, center, H, WHITE, 3, cap='butt', **({'stroke_dasharray': '16 12'} if dashed else {}))
    return s
def zebra(x0, x1, y, h=34):
    s = R(x0, y, x1 - x0, h, 0, fill=ROAD)
    for xx in range(int(x0) + 6, int(x1) - 8, 20): s += R(xx, y + 2, 11, h - 4, 0, fill=WHITE)
    return s
def ban(x, y, r=14): return C(x, y, r, fill=WHITE, stroke=RED, stroke_width=5) + L(x - r * .7, y - r * .7, x + r * .7, y + r * .7, RED, 5)
def clock(x, y, r=18, mins='5'):
    return C(x, y, r, fill=WHITE, stroke=DARK, stroke_width=3) + L(x, y, x, y - r * .6, DARK, 2.5) + L(x, y, x + r * .45, y + r * .2, DARK, 2.5) + (T(x + r + 6, y + 6, mins, DARK, 18, anchor='start') if mins else '')
def eye(x, y, s=1.0):
    return G(P('M-18,0 Q0,-16 18,0 Q0,16 -18,0Z', fill=WHITE, stroke=DARK, stroke_width=2.5) + C(0, 0, 6.5, fill=BLUE) + C(0, 0, 3, fill=DARK), f'translate({x},{y}) scale({s})')
def ear(x, y, s=1.0):
    return G(P('M-8,10 Q-16,-18 2,-18 Q18,-18 14,-2 Q12,6 4,10 Q2,22 -8,18', fill=SKIN, stroke=DARK, stroke_width=2.5) + P('M2,-8 Q8,-8 6,0', fill='none', stroke=DARK, stroke_width=2) + P('M22,-12 Q28,0 22,12', fill='none', stroke=OR, stroke_width=3, stroke_linecap='round') + P('M28,-18 Q38,0 28,18', fill='none', stroke=OR, stroke_width=3, stroke_linecap='round'), f'translate({x},{y}) scale({s})')
def phone(x, y, s=1.0):
    return G(R(-10, -17, 20, 34, 4, fill=DARK) + R(-7, -12, 14, 22, 2, fill='#93c5fd') + C(0, 13, 1.8, fill=WHITE), f'translate({x},{y}) scale({s})')
def keyic(x, y, s=1.0, ang=0):
    return G(C(0, 0, 9, fill='none', stroke=YEL, stroke_width=5) + L(9, 0, 34, 0, YEL, 5) + L(26, 0, 26, 8, YEL, 4) + L(33, 0, 33, 7, YEL, 4), f'translate({x},{y}) rotate({ang}) scale({s})')
def shield(x, y, s=1.0, col=BLUE, fill=True):
    d = 'M0,-30 L24,-22 L24,2 Q24,22 0,32 Q-24,22 -24,2 L-24,-22Z'
    return G(P(d, fill=col if fill else 'none', stroke=col, stroke_width=5, **({} if fill else {'stroke_dasharray': '7 5'})), f'translate({x},{y}) scale({s})')
def doc(x, y, s=1.0, col=WHITE):
    return G(R(-18, -24, 36, 48, 4, fill=col, stroke=DARK, stroke_width=2.5) + ''.join(L(-10, yy, 10, yy, GRAYL, 3) for yy in (-12, -4, 4)) + P('M-8,15 l5,5 l11,-11', fill='none', stroke=GRN, stroke_width=4, stroke_linecap='round'), f'translate({x},{y}) scale({s})')
def box(x, y, w, h, col='#d6a35a'):
    return R(x, y, w, h, 3, fill=col, stroke='#92613a', stroke_width=2) + L(x + w / 2, y, x + w / 2, y + h, '#92613a', 2)
def cog(x, y, r=14, col=DARK):
    pts = []
    for i in range(16):
        a = math.pi * i / 8; rr = r if i % 2 == 0 else r * .78
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    return PG(pts, fill=col) + C(x, y, r * .35, fill=WHITE)
def sdisc(x, y, s, slash=1, extra=''):
    g = C(100, 100, 94, fill=RED) + C(100, 100, 74, fill=BLUE) + L(52, 52, 148, 148, RED, 18, cap='butt') + (L(148, 52, 52, 148, RED, 18, cap='butt') if slash == 2 else '') + ring_top() + extra
    return G(g, f'translate({x},{y}) scale({s})')
def car_s(x, y, s=1.0, col=CARB, flip=False):
    return G(car_side(0, 0, 1.0, col), f'translate({x},{y}) scale({-s if flip else s},{s})')
def speedlines(x, y, n=3, col=GRAYL, ln=30): return ''.join(L(x, y + i * 9, x - ln + i * 4, y + i * 9, col, 3) for i in range(n))
def stripes_c(x, y, w, h, col=RED, op=.55, gap=14):
    cid = f'sc{abs(hash((x, y, w, h, col))) % 99999}'
    s = f'<defs><clipPath id="{cid}">{R(x, y, w, h)}</clipPath></defs>' + R(x, y, w, h, 0, fill=col, opacity=.18)
    g = ''.join(L(x + i * gap - h, y + h, x + i * gap, y, col, 3, cap='butt', opacity=op) for i in range(0, int((w + h) / gap) + 2))
    return s + G(g, clip_path=f'url(#{cid})') + R(x, y, w, h, 0, fill='none', stroke=col, stroke_width=2, stroke_dasharray='6 4')

def horn(x, y, ang=0):
    g = ''
    for r in (16, 26, 36): g += P(f'M{-r * .7},{-r} Q0,{-r - 10} {r * .7},{-r}', fill='none', stroke=OR, stroke_width=4, stroke_linecap='round')
    return rot(g, x, y, ang)

# ================================================================== CH 31
def ch31():
    W, H = 400, 260
    def base(): return vroadL(W, H, 40, 360, GRASS, 200)
    # gap
    g = base() + pedt(62, 105, OR, .9) + vcar(272, 82, 180, CARG, 1.2) + vmoped(138, 190, 0, 1.3)
    g += pa('M138,160 L138,40', (138, 26), -90, GRN, 6, '9 7')
    g += arrow(88, 105, 126, 105, DARK, 3, 9, both=True) + arrow(150, 125, 248, 125, DARK, 3, 9, both=True)
    g += R(116, 76, 44, 58, 6, fill='none', stroke=GRN, stroke_width=3, stroke_dasharray='6 4')
    save('c31-gap', f'0 0 {W} {H}', clipped(g, W, H))
    # obstacle
    g = base() + R(105, 80, 70, 30, 4, fill=YEL, stroke=DARK, stroke_width=2) + ''.join(PG([(x, 110), (x + 10, 110), (x + 20, 80), (x + 10, 80)], fill=DARK) for x in (105, 125, 145)) + cone(100, 72, 1.3) + cone(180, 72, 1.3) + cone(100, 126, 1.3) + cone(180, 126, 1.3)
    g += vcar(272, 150, 180, CARG, 1.2) + pa('M272,118 L272,200', (272, 214), 90, GRN, 6) + callout(1, 330, 150)
    g += vmoped(138, 205, 0, 1.3) + L(120, 168, 156, 168, RED, 7, cap='butt') + ghost(P('M138,168 C138,140 205,150 205,100 C205,60 138,70 138,40', fill='none', stroke=GRAYL, stroke_width=5, stroke_dasharray='9 7'), .9) + callout(2, 100, 205)
    save('c31-obstacle', f'0 0 {W} {H}', clipped(g, W, H))
    # slope
    def hill(ang=-18):
        return P('M0,240 L0,200 L400,60 L400,240Z', fill='#a7d19a') + L(0, 200, 400, 60, ROAD, 10, cap='butt')
    a = math.degrees(math.atan2(-140, 400))
    def on(x, g_): return G(g_, f'translate({x},{200 - x * .35}) rotate({a})')
    mop = G(moped() + rider('upright'), 'translate(-120,-80) scale(.4)')
    g = R(0, 0, 200, 260, 0, fill=SKY) + hill()
    g1 = R(0, 0, 220, 240, 0, fill=SKY) + P('M0,235 L0,150 L220,60 L220,235Z', fill='#a7d19a') + L(0, 150, 220, 60, ROAD, 10, cap='butt')
    aa = math.degrees(math.atan2(-90, 220))
    on2 = lambda x, y, gg: G(gg, f'translate({x},{y}) rotate({aa})')
    g1 += on2(60, 143 - 0, G(moped() + rider('upright'), 'translate(-120,-80) scale(.4)')) if False else ''
    g1 += G(moped() + rider('upright'), f'translate({50-100*.4*1.0},{150-90*.41-188*.4+40}) scale(.4)') if False else ''
    # moped uphill (faces right) at x~70
    mx = 70; my = 150 - mx * 90 / 220
    g1 += G(G(moped() + rider('upright'), 'translate(-96,-76) scale(.4)'), f'translate({mx},{my - 4}) rotate({aa})')
    cx_ = 168; cy_ = 150 - cx_ * 90 / 220
    g1 += G(G(car_side(0, 0, 1.0, CARB).replace('', ''), 'translate(40,-46) scale(-.95,.95)'), f'translate({cx_},{cy_ + 2}) rotate({aa})')
    g1 += pa(f'M{mx+10},{my-50} L{mx+50},{my-64}', (mx + 62, my - 68), aa, GRN, 5) + L(cx_ - 78, cy_ - 22, cx_ - 78, cy_ + 4, RED, 6)
    g1 += okring(mx - 16, my - 70, 14, 6) + callout(1, 190, 25).replace('', '')
    g1 = g1.replace(callout(1, 190, 25), '')
    # panel 2 top-down with bay
    g2 = R(0, 0, 220, 240, 0, fill=GRASS) + R(80, 0, 90, 240, 0, fill=ROAD) + R(40, 96, 40, 64, 0, fill=ROAD) + L(170, 0, 170, 240, WHITE, 3, cap='butt') + L(80, 0, 80, 96, WHITE, 3, cap='butt') + L(80, 160, 80, 240, WHITE, 3, cap='butt') + L(40, 96, 40, 160, WHITE, 3, cap='butt') + L(40, 96, 80, 96, WHITE, 3, cap='butt') + L(40, 160, 80, 160, WHITE, 3, cap='butt')
    g2 += L(125, 0, 125, 240, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    # bay sign
    g2 += G(R(0, 0, 28, 28, 4, fill=BLUE, stroke=WHITE, stroke_width=1.5) + T(14, 20, '待', WHITE, 17), 'translate(12,36)') + L(26, 64, 26, 86, '#64748b', 3)
    g2 += vmoped(100, 200, 0, 1.3) + pa('M100,168 C100,140 90,134 66,130', (56, 128), 190, GRN, 5) + vcar(150, 70, 180, CARG, 1.2) + pa('M150,100 L150,180', (150, 194), 90, GRN, 5) + okring(60, 160, 13, 5).replace('', '')
    for gg in (g1, g2): pass
    save('c31-slope', '0 0 450 240', G(clipped(g1, 220, 240)) + G(clipped(g2 + callout(2, 20, 20), 220, 240), 'translate(230,0)') + callout(1, 20, 20))
    # cliff
    g = R(0, 0, W, H, 0, fill=GRASS) + R(0, 0, 100, H, 0, fill=SKY) + P('M100,0 L88,40 L102,70 L84,110 L98,150 L86,200 L100,260 L130,260 L130,0Z', fill='#b5895a')
    g += R(130, 0, 200, H, 0, fill=ROAD) + L(130, 0, 130, H, WHITE, 3, cap='butt') + L(330, 0, 330, H, WHITE, 3, cap='butt')
    g += P('M330,0 L330,260 L400,260 L400,0Z', fill='#8b6b4a') + ''.join(PG([(340 + i % 2 * 24, 20 + i * 36), (362 + i % 2 * 24, 20 + i * 36), (351 + i % 2 * 24, -4 + i * 36)], fill='#3f7d3f') for i in range(8))
    g += ''.join(L(104, 20 + i * 46, 116, 28 + i * 46, '#7a5a38', 3) for i in range(5))
    g += vmoped(165, 200, 0, 1.4) + L(140, 168, 190, 168, RED, 7, cap='butt') + vcar(280, 90, 180, CARG, 1.3) + pa('M280,125 L280,230', (280, 244), 90, GRN, 6) + okring(165, 130, 17, 7).replace('', '')
    g += G(PG([(0, -14), (13, 10), (-13, 10)], fill=YEL, stroke=RED, stroke_width=3) + T(0, 8, '!', RED, 14), 'translate(60,60)')
    save('c31-cliff', f'0 0 {W} {H}', clipped(g, W, H))
ch31()

# ================================================================== CH 32
def ch32():
    W, H = 420, 270
    def card(x, y, body, bg=WHITE): return R(x, y, 120, 100, 10, fill=bg, stroke=GRAYL, stroke_width=2) + G(body, f'translate({x},{y})')
    g = R(0, 0, W, H, 14, fill=PANEL)
    # left group: parking (red band)
    g += R(8, 8, 196, 254, 12, fill='#fee2e2') + R(216, 8, 196, 254, 12, fill='#dbeafe')
    g += C(34, 32, 18, fill=BLUE) + T(34, 40, 'P', WHITE, 24) + C(242, 32, 18, fill=BLUE) + T(242, 41, '停', WHITE, 20).replace('', '')
    # parking cards (stack 3 mini rows)
    def mini(x, y, inner): return R(x, y, 184, 62, 8, fill=WHITE, stroke=GRAYL, stroke_width=1.5) + G(inner, f'translate({x},{y})')
    # 1 rider away
    p1 = mp(6, 8, .24, False) + G(L(0, 14, 0, 38, JACKET, 12) + C(0, 4, 7, fill=SKIN) + L(-3, 40, -3, 56, PANTS, 5) + L(3, 40, 6, 56, PANTS, 5), 'translate(128,2)') + arrow(142, 30, 168, 30, GRN, 3, 8)
    # 2 breakdown/wait
    p2 = mp(8, 10, .24, False) + C(62, 18, 6, fill='#94a3b8') + C(70, 10, 7, fill='#cbd5e1') + C(80, 4, 8, fill='#e2e8f0') + clock(138, 30, 16, '')
    # 3 long loading
    p3 = mp(6, 10, .24, False) + box(78, 22, 26, 22) + box(104, 28, 20, 16) + clock(152, 31, 16, '') + L(152, 31, 152, 19, DARK, 2.5) + R(120, 10, 0, 0)
    g += mini(16, 52, p1) + mini(16, 122, p2) + mini(16, 192, p3)
    # stop: boarding, 5 min loading, rider ready
    q1 = car_s(10, 12, .5, CARB) + G(C(0, 0, 6, fill=SKIN) + L(0, 8, 0, 26, OR, 9) + L(0, 26, -3, 40, PANTS, 5) + L(0, 26, 3, 40, PANTS, 5), 'translate(100,12)') + arrow(112, 30, 80, 30, GRN, 3, 8)
    q2 = mp(8, 10, .24, False) + box(78, 22, 24, 20) + clock(136, 30, 15, '5') + C(0, 0, 0)
    q3 = mp(10, 6, .24, True) + rays(14, 46, 4, GRAYL, 5, 2)
    g += mini(224, 52, q1) + mini(224, 122, q2) + mini(224, 192, q3)
    g += callout(1, 20, 250).replace('', '') + callout(2, 228, 250).replace('', '')
    save('c32-park-stop', f'0 0 {W} {H}', g)

    # places
    def pt(obj, zones, sc, dims=True, strip=SIDE, extra=''):
        s = R(0, 0, 200, 170, 0, fill=strip) + R(60, 0, 140, 170, 0, fill=ROAD) + L(60, 0, 60, 170, WHITE, 3, cap='butt') + L(130, 0, 130, 170, WHITE, 3, cap='butt', stroke_dasharray='14 10')
        for (ya, yb, lb) in zones:
            s += stripes_c(60, ya, 36, yb - ya, RED)
            if lb: s += dimv(112, ya, yb, lb, 14)
        return s + extra + obj
    # 1 sign + yellow dashed curb
    p = R(0, 0, 200, 170, 0, fill=SIDE) + R(60, 0, 140, 170, 0, fill=ROAD) + L(54, 0, 54, 170, YEL, 7, cap='butt', stroke_dasharray='28 16') + L(60, 0, 60, 170, '#e5e7eb', 5, cap='butt')
    p += L(28, 130, 28, 60, '#64748b', 4) + sdisc(8, 22, .2, 1) + L(130, 0, 130, 170, WHITE, 3, cap='butt', stroke_dasharray='14 10')
    ps = [p]
    # 2 fire alarm post 1m
    s = 11
    obj = L(28, 100, 28, 70, '#64748b', 4) + R(14, 52, 28, 32, 3, fill=RED, stroke=DARK, stroke_width=1.5) + C(28, 62, 5, fill=YEL) + L(20, 74, 36, 74, WHITE, 3)
    ps.append(pt(obj, [(85 - 11, 85 + 11, '1m')], s))
    # 3 garage 3m
    obj = R(0, 52, 52, 66, 3, fill='#e2e8f0', stroke=GRAYL, stroke_width=2) + R(20, 60, 40, 50, 0, fill=ROAD).replace('', '') + R(52, 72, 8, 26, 0, fill=ROAD) + R(8, 68, 38, 34, 3, fill='#475569') + L(14, 72, 40, 72, '#64748b', 3)
    ps.append(pt(obj, [(85 - 13 - 33, 85 - 13, '3m'), (85 + 13, 85 + 13 + 33, '3m')], 11) )
    # 4 road works 5m
    obj = R(60, 68, 26, 34, 3, fill=YEL, stroke=DARK, stroke_width=2) + cone(70, 64, .8) + cone(70, 106, .8)
    ps.append(pt(obj, [(68 - 55, 68, '5m'), (102, 102 + 55, '5m')], 11))
    # 5 fire station
    obj = R(0, 50, 54, 70, 3, fill='#fecaca', stroke=RED, stroke_width=2) + R(10, 70, 34, 40, 2, fill=WHITE) + R(54, 70, 6, 30, 0, fill=SIDE) + PG([(27, 60), (36, 70), (18, 70)], fill=RED)
    ps.append(pt(obj, [(70 - 55, 70, '5m'), (100, 100 + 55, '5m')], 11))
    # 6 hydrant
    obj = R(20, 80, 16, 22, 4, fill=RED, stroke=DARK, stroke_width=1.5) + R(16, 76, 24, 7, 3, fill=RED, stroke=DARK, stroke_width=1.5) + R(36, 88, 8, 8, 2, fill=YEL)
    ps.append(pt(obj, [(91 - 55, 91 + 55, '5m')], 11))
    vb, body = grid(ps, 2, 200, 170)
    save('c32-places', vb, body)

    # signs
    save('s-chusha-kinshi', '0 0 200 200', C(100, 100, 94, fill=RED) + C(100, 100, 74, fill=BLUE) + L(52, 52, 148, 148, RED, 18, cap='butt') + ring_top())
    # curb topdown
    g = R(0, 0, 200, 200, 14, fill=SIDE) + R(0, 70, 200, 130, 0, fill=ROAD) + R(0, 60, 200, 10, 0, fill='#e5e7eb') + L(0, 78, 200, 78, YEL, 8, cap='butt', stroke_dasharray='30 18') + L(0, 160, 200, 160, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    for x in range(10, 200, 40): g += L(x, 20, x + 30, 20, '#c5cad3', 3)
    save('m-chusha-kinshi', '0 0 200 200', g)
    plate = R(26, 206, 148, 66, 8, fill=WHITE, stroke=DARK, stroke_width=4) + L(100, 196, 100, 206, '#64748b', 6) + L(46, 239, 128, 239, RED, 11) + PG([(124, 220), (158, 239), (124, 258)], fill=RED)
    save('s-chusha-kinshi-start', '0 0 200 280', G(sdisc(0, 0, 1, 1)) + plate)
ch32()

# ================================================================== CH 33
def ch33():
    def pt(obj, zones, strip=SIDE, bg=None):
        s = R(0, 0, 200, 170, 0, fill=strip) + R(60, 0, 140, 170, 0, fill=ROAD) + L(60, 0, 60, 170, WHITE, 3, cap='butt') + L(130, 0, 130, 170, WHITE, 3, cap='butt', stroke_dasharray='14 10')
        for (ya, yb, lb) in zones:
            s += stripes_c(60, ya, 36, yb - ya, RED)
            if lb: s += dimv(112, ya, yb, lb, 13)
        return s + obj
    ps = []
    p = R(0, 0, 200, 170, 0, fill=SIDE) + R(60, 0, 140, 170, 0, fill=ROAD) + L(55, 0, 55, 170, YEL, 7, cap='butt') + L(130, 0, 130, 170, WHITE, 3, cap='butt', stroke_dasharray='14 10')
    p += L(28, 130, 28, 60, '#64748b', 4) + sdisc(8, 22, .2, 2)
    ps.append(p)
    # 2 tram
    s = R(0, 0, 200, 170, 0, fill=SIDE) + R(30, 0, 170, 170, 0, fill=ROAD) + L(30, 0, 30, 170, WHITE, 3, cap='butt') + rails(110, 0, 170) + vtram_s(110, 80, 150) if False else R(0, 0, 200, 170, 0, fill=SIDE) + R(30, 0, 170, 170, 0, fill=ROAD) + L(30, 0, 30, 170, WHITE, 3, cap='butt') + rails_g(110, 0, 170)
    s += G(mp(0, 0, .0, False), '') + vmoped(66, 110, 0, 1.2) + ban(150, 30)
    ps.append(s)
    # 3 hill
    s = R(0, 0, 200, 170, 0, fill=SKY) + P('M0,170 L0,110 Q50,40 100,48 L200,130 L200,170Z', fill='#a7d19a') + P('M0,110 Q50,40 100,48 L200,130', fill='none', stroke=ROAD, stroke_width=9)
    s += stripes_c(40, 20, 40, 18, RED).replace('', '') if False else ''
    s += G(G(moped() + rider('upright'), 'translate(-96,-76) scale(.28)'), 'translate(52,66) rotate(-24)') + ban(38, 24) 
    s += G(G(moped() + rider('upright'), 'translate(-96,-76) scale(.28)'), 'translate(150,100) rotate(26)') + ban(160, 40).replace('', '')
    s += dimv(0, 0, 0, '', 1).replace('', '')
    ps.append(s)
    # 4 tunnel
    s = R(0, 0, 200, 170, 0, fill='#86b87a') + R(20, 0, 160, 62, 0, fill='#78716c') + P('M52,64 L52,40 Q100,-6 148,40 L148,64Z', fill='#111827') + R(52, 62, 96, 108, 0, fill=ROAD) + L(100, 62, 100, 170, WHITE, 3, cap='butt', stroke_dasharray='12 9') + L(52, 62, 52, 170, WHITE, 3, cap='butt') + L(148, 62, 148, 170, WHITE, 3, cap='butt')
    s += vmoped(76, 130, 0, 1.1) + ban(172, 140)
    ps.append(s)
    # 5 intersection 5m
    s = R(0, 0, 200, 170, 0, fill=SIDE) + R(60, 0, 100, 170, 0, fill=ROAD) + R(0, 14, 200, 56, 0, fill=ROAD) + L(110, 70, 110, 170, WHITE, 3, cap='butt', stroke_dasharray='14 10') + L(60, 70, 60, 170, WHITE, 3, cap='butt') + L(160, 70, 160, 170, WHITE, 3, cap='butt')
    s += stripes_c(60, 70, 36, 55, RED) + dimv(112, 70, 125, '5m', 13) + vmoped(82, 150, 0, 1.0).replace('', '') + R(0, 70, 60, 100, 0, fill=SIDE)
    ps.append(s)
    # 6 corner
    s = R(0, 0, 200, 170, 0, fill=SIDE) + P('M200,60 L120,60 Q80,60 80,100 L80,170', fill='none', stroke=ROAD, stroke_width=70, stroke_linecap='butt') + P('M200,60 L120,60 Q80,60 80,100 L80,170', fill='none', stroke=WHITE, stroke_width=2.5, stroke_dasharray='12 9')
    s += stripes_c(45, 108, 12, 50, RED, .55, 8) + stripes_c(120, 25, 50, 12, RED, .55, 8) + dimv(30, 108, 158, '5m', 13) + dimh(122, 172, 20, '5m', 13)
    ps.append(s)
    # 7 crosswalk
    s = pt(zebra(60, 200, 71, 28) + L(60, 71, 60, 99, WHITE, 3, cap='butt'), [(71 - 55, 71, '5m'), (99, 99 + 55, '5m')])
    s += zebra(60, 200, 71, 28)
    s = s.replace('', '')
    ps.append(s)
    # 8 railroad +-10m
    s = pt('', [(80 - 70, 80, '10m'), (92, 92 + 70, '10m')])
    s += ''.join(L(xx, 80, xx, 92, '#78716c', 4, cap='butt') for xx in range(0, 200, 12)) + L(0, 83, 200, 83, '#e2e8f0', 2.5) + L(0, 89, 200, 89, '#e2e8f0', 2.5)
    s += R(60, 80, 140, 12, 0, fill='#6b7280').replace('', '') if False else ''
    ps.append(s)
    # 9 safety zone
    s = pt('', [(60 - 70, 60, ''), (110, 110 + 70, '')])
    s = R(0, 0, 200, 170, 0, fill=SIDE) + R(60, 0, 140, 170, 0, fill=ROAD) + L(60, 0, 60, 170, WHITE, 3, cap='butt')
    s += stripes_c(60, 0, 36, 170, RED, .45) if False else stripes_c(60, 0, 28, 170, RED, .5)
    s += R(100, 56, 44, 66, 0, fill='#e5e7eb', stroke=YEL, stroke_width=4, stroke_dasharray='9 6') + L(100, 0, 100, 170, WHITE, 3, cap='butt', stroke_dasharray='14 10').replace('', '')
    s += dimv(172, 56 - 56, 56, '10m', 13) + dimv(172, 122, 170, '10m', 13) + ext(144, 56, 186, 56) + ext(144, 122, 186, 122) + ban(28, 30, 12).replace('', '')
    ps.append(s)
    # 10 bus stop
    s = pt('', [(85 - 70, 85 + 70, '10m')])
    s += L(28, 120, 28, 50, '#64748b', 4) + C(28, 40, 20, fill=BLUE, stroke=WHITE, stroke_width=2.5) + G(R(-12, -9, 24, 15, 3, fill=WHITE) + R(-9, -6, 18, 6, 1, fill=BLUE) + C(-6, 8, 3, fill=WHITE) + C(6, 8, 3, fill=WHITE), 'translate(28,40)')
    s += vbus(165, 85, 0, .8, '#f59e0b').replace('', '')
    ps.append(s)
    vb, body = grid(ps, 2, 200, 170)
    save('c33-places', vb, body)

def rails_g(x, y0, y1):
    s = ''.join(L(x - 20, yy, x + 20, yy, '#78716c', 3, cap='butt') for yy in range(int(y0), int(y1), 12))
    return s + L(x - 12, y0, x - 12, y1, '#e2e8f0', 3, cap='butt') + L(x + 12, y0, x + 12, y1, '#e2e8f0', 3, cap='butt')
ch33()

# ================================================================== CH 34
def ch34():
    W, H = 400, 260
    g = R(0, 0, W, H, 0, fill=GRASS) + R(50, 0, 320, H, 0, fill=ROAD) + L(50, 0, 50, H, WHITE, 3, cap='butt') + L(370, 0, 370, H, WHITE, 3, cap='butt') + L(285, 0, 285, H, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    g += vmoped(82, 150, 0, 1.7) + vcar(330, 80, 180, CARG, 1.3) + pa('M330,112 L330,170', (330, 184), 90, GRN, 5)
    g += ext(100, 100, 100, 215) + ext(285, 100, 285, 215) + dimh(100, 285, 205, '3.5m', 18)
    save('c34-yoyu', f'0 0 {W} {H}', clipped(g, W, H))
    save('s-chusha-yoyu', '0 0 200 280', sdisc(0, 0, 1, 1) + R(14, 206, 172, 66, 8, fill=WHITE, stroke=DARK, stroke_width=4) + L(100, 196, 100, 206, '#64748b', 6) + T(100, 236, '駐車余地', DARK, 22) + T(100, 262, '6m', DARK, 24))
    save('s-chusha-ka', '0 0 200 200', R(8, 8, 184, 184, 18, fill=BLUE, stroke=WHITE, stroke_width=0) + R(14, 14, 172, 172, 14, fill='none', stroke=WHITE, stroke_width=3) + T(100, 150, 'P', WHITE, 140))
    # how
    ps = []
    def base(x0, strip=None, sx=None):
        s = R(0, 0, 200, 200, 0, fill=GRASS) + R(x0, 0, 200 - x0, 200, 0, fill=ROAD)
        return s
    ps.append(base(40) + L(40, 0, 40, 200, WHITE, 2, cap='butt').replace('', '') + L(130, 0, 130, 200, WHITE, 3, cap='butt', stroke_dasharray='16 12') + vmoped(54, 110, 0, 1.4) + arrow(70, 160, 46, 160, GRN, 4, 10) + okring(128, 40, 15, 6).replace('', ''))
    s = R(0, 0, 200, 200, 0, fill=GRASS) + R(40, 0, 22, 200, 0, fill='#6b7280') + R(62, 0, 138, 200, 0, fill=ROAD) + L(62, 0, 62, 200, WHITE, 4, cap='butt') + L(140, 0, 140, 200, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    ps.append(s + vmoped(76, 110, 0, 1.4) + dimh(40, 62, 40, '0.75m', 12) + okring(160, 60, 15, 6).replace('', ''))
    s = R(0, 0, 200, 200, 0, fill=GRASS) + R(14, 0, 80, 200, 0, fill='#6b7280') + R(94, 0, 106, 200, 0, fill=ROAD) + L(94, 0, 94, 200, WHITE, 4, cap='butt') + L(150, 0, 150, 200, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    ps.append(s + vmoped(76, 120, 0, 1.4) + dimh(14, 62, 50, '0.75m', 12) + L(14, 40, 14, 100, GRAYL, 1.5, stroke_dasharray='4 3') + L(62, 40, 62, 100, GRAYL, 1.5, stroke_dasharray='4 3'))
    s = R(0, 0, 200, 200, 0, fill=GRASS) + R(0, 0, 44, 200, 0, fill='#b8bec8') + ''.join(L(0, yy, 44, yy, '#9aa1ad', 2) for yy in range(0, 200, 22)) + L(44, 0, 44, 200, '#e5e7eb', 5, cap='butt') + R(48, 0, 152, 200, 0, fill=ROAD) + L(140, 0, 140, 200, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    ps.append(s + vmoped(62, 120, 0, 1.4) + pedt(22, 60, OR, .8) + okring(165, 50, 15, 6).replace('', ''))
    vb, body = grid(ps, 2, 200, 200)
    save('c34-how', vb, body)
    # no-enter
    ps = []
    def dbl(kind):
        s = R(0, 0, 200, 200, 0, fill=GRASS) + R(18, 0, 28, 200, 0, fill='#6b7280') + R(46, 0, 154, 200, 0, fill=ROAD) + R(0, 0, 18, 200, 0, fill=GRASS)
        s += L(18, 0, 18, 200, WHITE, 3.5, cap='butt', **({'stroke_dasharray': '24 16'} if kind == 'a' else {})) + L(46, 0, 46, 200, WHITE, 3.5, cap='butt')
        s += L(120, 0, 120, 200, WHITE, 3, cap='butt', stroke_dasharray='16 12')
        s += vmoped(32, 150, 0, 1.2) + xb(32, 110, 12) + vmoped(76, 150, 0, 1.2) + okring(76, 110, 13, 6) + stripes_c(0, 0, 14, 200, RED, .5, 12)
        return s
    ps += [dbl('a'), dbl('b')]
    vb, body = grid(ps, 2, 200, 200)
    save('c34-no-enter', vb, body)
ch34()

# ================================================================== CH 35
def ch35():
    W, H = 400, 260
    s = .5; gy = 232
    g = R(0, 0, W, H, 14, fill=PANEL) + R(10, gy + 2, 380, 6, 3, fill=SIDE)
    fw = 215  # front wheel x
    ox = fw - 240 * s; oy = gy - 188 * s
    mop = G(moped() + rider('upright') + box(12, 36, 92, 46) + L(106, 40, 112, 28, DARK, 0), f'translate({ox},{oy}) scale({s})')
    g += mop
    # carrier end x=?? local 52 ; box end local 12
    xe = ox + 52 * s; xb_ = ox + 12 * s
    g += ext(xe, oy + 70, xe, gy - 8) + ext(xb_, oy + 70, xb_, gy - 8) + dimh(xb_, xe, 150, '0.3m', 13)
    g += lbl(ox + 58 * s + 18, oy + 55 * s + 10, '30kg', 14)
    g += L(8, 40, 220, 40, RED, 2.5, stroke_dasharray='8 5') + dimv(24, 40, gy, '2m', 15)
    # rear view
    rx = 300
    g += R(rx - 9, 128, 18, 78, 8, fill=DARK) + R(rx - 22, 80, 44, 54, 12, fill=OR) + R(rx - 30, 66, 60, 12, 5, fill=DARK)
    g += R(rx - 40, 30, 80, 38, 3, fill='#d6a35a', stroke='#92613a', stroke_width=2) + L(rx, 30, rx, 68, '#92613a', 2) + L(rx - 30, 78, rx + 30, 78, GRAYL, 5)
    g += ext(rx - 30, 24, rx - 30, 90) + ext(rx - 40, 22, rx - 40, 40) + ext(rx + 30, 24, rx + 30, 90) + ext(rx + 40, 22, rx + 40, 40)
    g += dimh(rx - 40, rx - 30, 22, '0.15m', 12).replace('', '') if False else ''
    g += arrow(rx - 30, 18, rx - 40, 18, DARK, 2, 7) + arrow(rx + 30, 18, rx + 40, 18, DARK, 2, 7) + lbl(rx, 14, '0.15m', 12)
    save('c35-moped-load', f'0 0 {W} {H}', g)

    # tandem
    g = R(0, 0, W, H, 14, fill=PANEL) + R(10, 222, 380, 6, 3, fill=SIDE)
    pas = L(86, 70, 78, 28, '#10b981', 24) + C(76, 8, 13, fill=SKIN) + P('M62,6 A15 15 0 0 1 92,6 Z', fill='#ec4899') + L(80, 36, 110, 52, '#10b981', 9) + L(84, 74, 120, 84, PANTS, 13) + L(120, 84, 128, 120, PANTS, 12)
    g += G(moped() + pas.replace('', '') + rider('upright'), 'translate(70,36) scale(.75)') if False else G(moped() + rider('upright') + L(68, 76, 60, 30, '#10b981', 24) + C(58, 10, 13, fill=SKIN) + P('M44,8 A15 15 0 0 1 74,8 Z', fill='#ec4899') + L(66, 40, 96, 58, '#10b981', 9), 'translate(60,36) scale(.8)')
    g += ban(340, 50, 30)
    save('c35-tandem', f'0 0 {W} {H}', g)

    # rear car
    g = R(0, 0, W, H, 14, fill=PANEL) + R(10, 222, 380, 6, 3, fill=SIDE)
    g += G(moped() + rider('upright'), 'translate(170,60) scale(.6)')
    # cart
    g += R(20, 150, 100, 42, 4, fill='#cbd5e1', stroke=GRAYL, stroke_width=3) + box(36, 128, 30, 22) + box(70, 134, 36, 16) + C(70, 202, 20, fill=DARK) + C(70, 202, 11, fill='#cbd5e1') + C(70, 202, 4, fill='#475569')
    g += L(120, 176, 190, 190, DARK, 5) + lbl(70, 112, '120kg', 17) + okring(350, 50, 20, 7)
    g += L(20, 222, 380, 222, SIDE, 0)
    save('c35-rear-car', f'0 0 {W} {H}', g)

    # small special
    g = R(0, 0, W, H, 14, fill=PANEL) + R(10, 222, 380, 6, 3, fill=SIDE)
    # tractor (faces right)
    tr = C(60, 190, 34, fill=DARK) + C(60, 190, 19, fill='#cbd5e1') + C(60, 190, 6, fill='#475569') + C(176, 202, 20, fill=DARK) + C(176, 202, 10, fill='#cbd5e1')
    tr += R(40, 150, 120, 20, 4, fill='#16a34a') + R(144, 128, 52, 46, 4, fill='#16a34a') + R(84, 100, 46, 50, 3, fill='#bbf7d0', stroke='#15803d', stroke_width=3) + R(90, 108, 34, 18, 2, fill='#dbeafe') + R(8, 130, 70, 22, 3, fill='#cbd5e1', stroke=GRAYL, stroke_width=2)
    tr += R(150, 120, 6, 12, 1, fill=DARK) + C(196, 148, 5, fill=YEL)
    g += tr + box(8, 98, 62, 32).replace('', '')
    g += dimh(8, 196, 236, '', 1).replace('', '') if False else ''
    g += ext(8, 130, 8, 112) + P('M8,246 L8,240 L196,240 L196,246', fill='none', stroke=DARK, stroke_width=2.5) + P('M-1,246 L-1,240', fill='none', stroke=DARK).replace('', '')
    g += lbl(102, 232, '×1.1', 14).replace('', '')
    g += L(210, 40, 210, 222, RED, 0)
    g += L(20, 40, 300, 40, RED, 2.5, stroke_dasharray='8 5') + dimv(330, 40, 222, '2m', 15) + ext(300, 222, 336, 222) + ext(300, 40, 336, 40)
    g += lbl(310, 100, '500kg', 15).replace('', '') if False else lbl(100, 80, '500kg', 15)
    save('c35-small-special', f'0 0 {W} {H}', g)
ch35()

# ================================================================== CH 36
def xing(extra='', road=(66, 134)):
    x0, x1 = road
    s = R(0, 0, 200, 170, 0, fill=GRASS) + R(x0, 0, x1 - x0, 170, 0, fill=ROAD) + L(100, 100, 100, 170, WHITE, 2.5, cap='butt', stroke_dasharray='12 9') + L(100, 0, 100, 36, WHITE, 2.5, cap='butt', stroke_dasharray='12 9')
    s += ''.join(L(xx, 44, xx, 66, '#78716c', 4, cap='butt') for xx in range(0, 200, 14)) + L(0, 49, 200, 49, '#e2e8f0', 3) + L(0, 61, 200, 61, '#e2e8f0', 3)
    return s + extra
def ch36():
    stopl = L(66, 96, 100, 96, WHITE, 6, cap='butt')
    ps = []
    ps.append(xing(stopl + vmoped(84, 135, 0, 1.0) + eye(158, 120, 1.0) + ear(172, 150, .9).replace('', '') + L(70, 118, 70, 118, DARK, 0)))
    sig = L(150, 76, 150, 36, '#64748b', 4) + R(138, 14, 24, 30, 6, fill=DARK) + C(150, 24, 5, fill=GRN) + C(150, 36, 5, fill='#374151')
    ps.append(xing(vmoped(84, 140, 0, 1.0) + pa('M84,112 L84,24', (84, 12), -90, GRN, 5) + R(138, 70, 24, 24, 0, fill='none').replace('', '') + G(R(-14, -16, 28, 32, 6, fill=DARK) + C(0, -6, 6, fill=GRN) + C(0, 8, 6, fill='#374151'), 'translate(156,24)') + L(156, 40, 156, 80, '#64748b', 4)))
    bar = R(66, 40, 68, 5, 0, fill=WHITE) + ''.join(PG([(66 + i * 14, 40), (66 + i * 14 + 8, 40), (66 + i * 14 + 8, 45), (66 + i * 14, 45)], fill=RED) for i in range(0, 5, 2))
    barx = R(66, 36, 68, 8, 0, fill=WHITE, stroke=DARK, stroke_width=1) + ''.join(R(68 + i * 17, 36, 8, 8, 0, fill=RED) for i in range(4))
    lamps = G(C(0, 0, 6, fill=RED) + C(14, 0, 6, fill=RED) + rays(0, 0, 4, RED, 6, 2) + rays(14, 0, 4, RED, 6, 2), 'translate(36,78)')
    ps.append(xing(barx + lamps + vmoped(84, 135, 0, 1.0) + xb(84, 80, 12) + L(66, 96, 100, 96, WHITE, 6, cap='butt')))
    ps.append(xing(vcar(84, 10, 0, CARG, .8) + vcar(116, 24, 180, CARB, .8).replace('', '') + vcar(84, 90, 0, CARB, .9) + vmoped(84, 148, 0, 1.0) + xb(130, 110, 12) + L(104, 100, 130, 100, RED, 0)))
    vb, body = grid(ps, 2, 200, 170)
    save('c36-crossing', vb, body)
    # inside
    def lanes():
        return R(0, 0, 200, 190, 0, fill=GRASS) + R(46, 0, 108, 190, 0, fill=ROAD) + L(100, 0, 100, 40, WHITE, 2.5, cap='butt', stroke_dasharray='12 9') + L(100, 100, 100, 190, WHITE, 2.5, cap='butt', stroke_dasharray='12 9')
    track = ''.join(L(xx, 50, xx, 90, '#78716c', 5, cap='butt') for xx in range(0, 200, 14)) + L(0, 56, 200, 56, '#e2e8f0', 3.5) + L(0, 84, 200, 84, '#e2e8f0', 3.5)
    p1 = lanes() + track + vmoped(80, 150, 0, 1.2) + pa('M80,122 L80,20', (80, 8), -90, GRN, 6) + R(150, 100, 40, 40, 10, fill=WHITE, stroke=DARK, stroke_width=2) + cog(170, 120, 13) + L(160, 134, 180, 106, RED, 4).replace('', '') + L(158, 108, 182, 132, RED, 4)
    p2 = lanes() + track + R(46, 50, 4, 40, 0, fill='#1f2937') + vmoped(86, 150, 0, 1.2) + pa('M86,122 L86,20', (86, 8), -90, GRN, 6) + G(C(0, 0, 12, fill=DARK) + C(0, 0, 6, fill='#cbd5e1'), 'translate(58,70)') + xb(58, 100, 11).replace('', '') + okring(130, 120, 15, 6)
    vb, body = grid([p1, p2], 2, 200, 190)
    save('c36-inside', vb, body)
ch36()

# ================================================================== CH 37-39 (night etc.)
NIGHT = '#0f172a'
def night_road(hy=62, col='#334155', ground='#1e293b', sky=NIGHT):
    s = R(0, 0, 200, 170, 0, fill=sky) + R(0, hy, 200, 170 - hy, 0, fill=ground) + PG([(10, 170), (190, 170), (108, hy), (92, hy)], fill=col)
    for i, (a, b) in enumerate(((150, 170), (118, 130), (96, 108))):
        w = 1 + i * 0
        s += L(100 + (0), a, 100, b, '#e2e8f0', 3 - i * .6, cap='butt') if False else ''
    s += PG([(98, 150), (102, 150), (103, 166), (97, 166)], fill='#e2e8f0') + PG([(99, 116), (101, 116), (101.6, 128), (98.4, 128)], fill='#e2e8f0') + PG([(99.4, 94), (100.6, 94), (100.9, 100), (99.1, 100)], fill='#e2e8f0')
    return s
def beam(x, y, tx0, tx1, ty, op=.45, col='#fde68a'): return PG([(x, y), (tx0, ty), (tx1, ty)], fill=col, opacity=op)
def moped_back(x, y, s=1.0):
    return G(R(-6, 0, 12, 34, 5, fill=DARK) + R(-18, -30, 36, 36, 10, fill=JACKET) + C(0, -40, 12, fill=YEL, stroke='#d97706', stroke_width=1.5) + R(-4, 16, 8, 6, 2, fill=RED) + L(-26, -20, -16, -4, JACKET, 8) + L(26, -20, 16, -4, JACKET, 8), f'translate({x},{y}) scale({s})')
def lamp_pair(x, y, d=18, r=4, col='#fef08a', rays_=True):
    s = ''
    for dx in (-d, d):
        s += C(x + dx, y, r, fill=col) + (rays(x + dx, y, r, col, 8, 2) if rays_ else '')
    return s
def ch37():
    ps = []
    # 1 far ahead
    s = night_road() + beam(100, 170, 40, 160, 66, .35) + eye(160, 26, 1.0).replace('', '') + moped_back(100, 150, .7) + P('M100,120 L100,70', fill='none', stroke=GRN, stroke_width=4, stroke_linecap='round', stroke_dasharray='6 5') + arrowhead(100, 62, -90, 12, GRN) + eye(152, 30, .9)
    ps.append(s)
    # 2 oncoming glare
    s = night_road() + beam(100, 170, 40, 130, 66, .3) + C(128, 84, 14, fill='#fef9c3', opacity=.5) + lamp_pair(124, 84, 10, 4) + lamp_pair(124, 84, 10, 9, '#ffffff', False).replace('', '') + moped_back(80, 150, .7)
    s += pa('M62,120 L40,76', (36, 66), -115, GRN, 4) + eye(30, 30, .9) + ban(172, 32, 0).replace('', '')
    ps.append(s)
    # 3 evaporation: two beams, ped between
    s = R(0, 0, 200, 170, 0, fill=NIGHT) + R(0, 80, 200, 90, 0, fill='#334155')
    s += PG([(0, 120), (110, 70), (110, 150)], fill='#fde68a', opacity=.4) + PG([(200, 120), (90, 70), (90, 150)], fill='#fde68a', opacity=.4)
    s += lamp_pair(10, 120, 0, 8) + lamp_pair(190, 120, 0, 8)
    s += G(C(0, -26, 8, fill='none', stroke='#e2e8f0', stroke_width=2, stroke_dasharray='3 3') + L(0, -16, 0, 14, '#e2e8f0', 6, stroke_dasharray='3 3') + L(0, 14, -7, 36, '#e2e8f0', 3.5, stroke_dasharray='3 3') + L(0, 14, 7, 36, '#e2e8f0', 3.5, stroke_dasharray='3 3'), 'translate(100,100)')
    s += G(L(0, 0, 0, 0, WHITE, 0), '')
    ps.append(s)
    # 4 flash before blind
    s = R(0, 0, 200, 170, 0, fill=NIGHT) + R(70, 0, 60, 170, 0, fill='#334155') + R(0, 50, 200, 50, 0, fill='#334155') + R(0, 100, 70, 70, 4, fill='#475569') + R(130, 100, 70, 70, 4, fill='#475569') + R(0, 0, 70, 50, 4, fill='#475569') + R(130, 0, 70, 50, 4, fill='#475569')
    s += L(100, 100, 100, 170, '#e2e8f0', 2, cap='butt', stroke_dasharray='10 8')
    s += G(R(-5, -20, 10, 40, 5, fill=OR) + C(0, -1, 7, fill=YEL), 'translate(85,138) scale(1.2)') + PG([(85, 118), (60, 70), (110, 70)], fill='#fde68a', opacity=.45) + rays(85, 114, 4, YEL, 8, 3) + rays(85, 114, 10, '#fef08a', 8, 3).replace('', '')
    s += R(113, 108, 8, 8, 0, fill=YEL, opacity=0)
    ps.append(s)
    # 5 busy city: low beam
    s = R(0, 0, 200, 170, 0, fill=NIGHT) + ''.join(R(x, 20 + (x * 7 % 30), 38, 90, 2, fill='#1e293b') + ''.join(R(x + 6 + 12 * i, 30 + (x * 7 % 30) + 16 * j, 6, 8, 1, fill=YEL if (i + j + x) % 3 else '#475569') for i in range(3) for j in range(4)) for x in (0, 42, 128, 166))
    s += R(0, 110, 200, 60, 0, fill='#334155') + PG([(30, 170), (170, 170), (106, 110), (94, 110)], fill='#3f4a5c')
    s += beam(100, 150, 70, 130, 124, .5) + moped_back(100, 158, .55)
    s += ''.join(lamp_pair(x, 126, 6, 2.5, '#fef08a') for x in (62, 140)) + vcar(130, 125, 180, CARG, .0).replace('', '')
    ps.append(s)
    # 6 brake lights
    s = night_road() + beam(100, 170, 40, 160, 80, .25) + moped_back(100, 158, .6)
    s += R(82, 92, 36, 22, 5, fill='#475569') + C(88, 108, 4.5, fill=RED) + C(112, 108, 4.5, fill=RED) + rays(88, 108, 4, RED, 8, 2.5) + rays(112, 108, 4, RED, 8, 2.5) + eye(158, 30, .9)
    ps.append(s)
    vb, body = grid(ps, 2, 200, 170)
    save('c37-night', vb, body)
ch37()

def ch38():
    ps = []
    def base(sky, gr='#1e293b'):
        return R(0, 0, 200, 170, 0, fill=sky) + R(0, 130, 200, 40, 0, fill='#4b5563') + L(0, 150, 200, 150, WHITE, 2, cap='butt', stroke_dasharray='14 10')
    def mm(x=40, lit=True, op=1.0):
        s = G(moped() + rider('upright'), f'translate({x},{128-188*.45}) scale(.45)')
        if lit: s += PG([(x + 118 * .45 + 8, 128 - 118 * .45 + 8 * 0 - 30 + 30), (x + 118 * .45 + 8, 128 - 116 * .45 + 10), (x + 118 * .45 + 70, 128 - 116 * .45 - 6)], fill='#fde68a', opacity=.0)
        return s
    def head(x, col='#fde68a'):
        hx = x + 236 * .45 + 0; hy = 128 - 188 * .45 + 72 * .45
        return PG([(hx, hy), (hx + 52, hy - 14), (hx + 52, hy + 26)], fill=col, opacity=.6) + C(hx, hy, 4, fill='#fff7c2')
    # 1 night
    s = base(NIGHT) + ''.join(C(x, y, 1.8, fill=WHITE) for x, y in ((30, 20), (80, 40), (150, 18), (120, 60), (180, 70))) + C(50, 40, 18, fill='#fef9c3') + C(58, 36, 16, fill=NIGHT) + mm(30) + head(30)
    ps.append(s)
    # 2 street lamps
    s = base('#1e293b') + L(150, 130, 150, 36, '#64748b', 5) + L(150, 36, 120, 36, '#64748b', 5) + R(110, 34, 20, 8, 3, fill='#fef9c3') + PG([(105, 42), (135, 42), (160, 130), (80, 130)], fill='#fde68a', opacity=.18) + mm(30) + head(30)
    ps.append(s)
    # 3 tunnel
    s = R(0, 0, 200, 170, 0, fill='#78716c') + P('M0,170 L0,60 Q100,-30 200,60 L200,170Z', fill='#111827') + R(0, 130, 200, 40, 0, fill='#374151') + ''.join(C(x, 30 + abs(x - 100) * .25, 4, fill='#fde68a') for x in (40, 70, 100, 130, 160)) + mm(30) + head(30)
    ps.append(s)
    # 4 fog
    s = base('#cbd5e1') + ''.join(R(0, y, 200, 14, 7, fill='#e2e8f0', opacity=.85) for y in (30, 60, 90, 110)) + mm(24) + head(24, '#fef08a') + dimh(60, 170, 20, '50m', 14)
    s += L(60, 12, 60, 128, GRAYL, 1.5, stroke_dasharray='4 3').replace('', '') + L(170, 12, 170, 30, GRAYL, 1.5, stroke_dasharray='4 3').replace('', '')
    ps.append(s)
    # 5 daytime
    s = base('#bae6fd') + sun(160, 34, 16) + mm(30) + head(30, '#fde68a')
    ps.append(s)
    vb, body = grid(ps, 2, 200, 170)
    save('c38-lights', vb, body)
ch38()

def gauge(x, y, lvl=.2, r=18):
    a = math.radians(180 + 180 * lvl)
    return C(x, y, r, fill=WHITE, stroke=DARK, stroke_width=3) + P(f'M{x-r+4},{y} A{r-4} {r-4} 0 0 1 {x+r-4},{y}', fill='none', stroke=GRAYL, stroke_width=3) + L(x, y, x + (r - 5) * math.cos(a), y + (r - 5) * math.sin(a), RED, 3)
def flake(x, y, r=6):
    return ''.join(L(x - r * math.cos(math.radians(a)), y - r * math.sin(math.radians(a)), x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)), '#93c5fd', 2) for a in (0, 60, 120))
def ch39():
    ps = []
    # rain
    s = R(0, 0, 200, 170, 0, fill='#cbd5e1') + R(0, 128, 200, 42, 0, fill='#64748b') + cloud(30, 30, 1.0, '#64748b') + rain(10, 40, 190, 80, 24) + '' + L(0, 156, 200, 156, WHITE, 2, cap='butt', stroke_dasharray='14 10')
    s += G(moped() + rider('upright'), 'translate(110,50) scale(.4)') + car_s(8, 100, .6, CARB, True).replace('', '') + gauge(30, 100, .15, 16) + dimh(70, 112, 140, '', 1).replace('', '')
    s = R(0, 0, 200, 170, 0, fill='#cbd5e1') + R(0, 128, 200, 42, 0, fill='#64748b') + L(0, 152, 200, 152, WHITE, 2, cap='butt', stroke_dasharray='14 10') + cloud(30, 30, 1.0, '#64748b') + rain(6, 46, 190, 80, 24)
    s += car_s(8, 100, .62, CARB, True).replace('', '') + G(moped() + rider('upright'), f'translate({150-240*.4},{128-188*.4}) scale(.4)') + arrow(78, 118, 106, 118, DARK, 2.5, 8, both=True) + gauge(168, 24, .15, 15)
    s = s.replace(car_s(8, 100, .62, CARB, True), '')
    s += car_s(0, 98, .62, CARB, False).replace('', '')
    ps.append(s)
    # fog
    s = R(0, 0, 200, 170, 0, fill='#e2e8f0') + R(0, 110, 200, 60, 0, fill='#6b7280') + L(100, 170, 100, 100, YEL, 3, cap='butt', stroke_dasharray='14 10') + ''.join(R(0, y, 200, 16, 8, fill='#f1f5f9', opacity=.8) for y in (28, 60, 88))
    s += R(80, 92, 40, 22, 5, fill='#94a3b8') + C(88, 106, 4, fill=RED) + C(112, 106, 4, fill=RED) + moped_back(100, 158, .6) + beam(100, 140, 60, 140, 104, .4) + horn(150, 70, 70).replace('', '')
    s += horn(158, 118, 90)
    ps.append(s)
    # snow top-down
    s = R(0, 0, 200, 170, 0, fill='#f1f5f9') + R(40, 0, 120, 170, 0, fill='#e2e8f0') + L(70, 0, 70, 170, '#6b7280', 12, cap='butt', opacity=.7) + L(130, 0, 130, 170, '#6b7280', 12, cap='butt', opacity=.7) + vmoped(70, 120, 0, 1.2) + pa('M70,92 L70,20', (70, 8), -90, GRN, 5)
    s += ''.join(flake(x, y) for x, y in ((20, 20), (170, 30), (30, 90), (180, 110), (100, 60), (20, 150), (150, 150)))
    s += gauge(168, 60, .2, 0).replace('', '')
    ps.append(s)
    # wet steel / mud
    s = R(0, 0, 200, 170, 0, fill=GRASS) + R(40, 0, 120, 170, 0, fill=ROAD) + R(52, 52, 60, 40, 3, fill='#94a3b8', stroke='#cbd5e1', stroke_width=2) + ''.join(C(x, y, 2.5, fill='#64748b') for x in (58, 106) for y in (58, 86)) + P('M120,40 Q140,36 148,52 Q150,70 130,72 Q112,68 120,40Z', fill='#8b6b4a') + L(100, 0, 100, 40, WHITE, 2.5, cap='butt', stroke_dasharray='12 9')
    s += vmoped(76, 140, 0, 1.2) + gauge(160, 140, .2, 15) + pa('M76,110 L76,98', (76, 98), -90, GRN, 0).replace('', '') + pa('M76,114 L76,102', (76, 96), -90, GRN, 5)
    ps.append(s)
    vb, body = grid(ps, 2, 200, 170)
    save('c39-weather', vb, body)
ch39()

# ================================================================== CH 40
def ch40():
    ps = []
    # 1 engine stuck
    s = R(0, 0, 200, 170, 0, fill=PANEL) + R(10, 150, 180, 6, 3, fill=SIDE) + G(moped() + rider('upright'), 'translate(20,26) scale(.5)')
    s += ''.join(P(f'M{18-i*8},{108+i*0} q-8,-8 0,-16', fill='none', stroke=GRAYL, stroke_width=3.5, stroke_linecap='round') for i in range(0)) + speedlines(46, 110, 3, GRAYL, 26)
    s += R(120, 12, 66, 52, 8, fill=WHITE, stroke=DARK, stroke_width=2.5) + keyic(138, 38, .8, 0).replace('', '') + C(160, 38, 14, fill=WHITE, stroke=RED, stroke_width=4) + L(160, 24, 160, 38, RED, 4) + arrow(126, 80, 126, 80, RED, 0, 1).replace('', '')
    s = s.replace(keyic(138, 38, .8, 0), '') + G(keyic(0, 0, .7, 0), 'translate(132,38)') 
    ps.append(s)
    # 2 brake fail downhill
    a = math.degrees(math.atan2(60, 200))
    s = R(0, 0, 200, 170, 0, fill=SKY) + P('M0,60 L200,125 L200,170 L0,170Z', fill='#a7d19a') + L(0, 60, 150, 109, ROAD, 9, cap='butt') + P('M150,100 Q175,92 200,108 L200,140 L150,125Z', fill='#8b6b4a').replace('', '')
    s += P('M146,106 Q172,86 200,100 L200,130Z', fill='#a16207') + G(G(moped() + rider('upright'), 'translate(-96,-80) scale(.3)'), f'translate(62,{60+62*.3-14}) rotate({a})')
    s += G(R(-5, -3, 30, 6, 3, fill=DARK) + L(30, 0, 40, -8, DARK, 4) + L(14, -14, 38, 12, RED, 4) + L(38, -14, 14, 12, RED, 4), 'translate(12,86)') if False else ''
    s += P('M80,60 C110,72 130,78 150,94', fill='none', stroke=GRN, stroke_width=4, stroke_dasharray='7 5') + arrowhead(158, 98, 30, 11, GRN)
    s += R(10, 18, 40, 40, 8, fill=WHITE, stroke=DARK, stroke_width=2) + L(18, 44, 40, 30, DARK, 5) + xb(30, 38, 12) + R(60, 18, 40, 40, 8, fill=WHITE, stroke=DARK, stroke_width=2) + cog(80, 38, 12) + arrow(80, 56, 80, 46, DARK, 2, 6).replace('', '') + arrow(112, 32, 112, 52, DARK, 3, 9)
    ps.append(s)
    # 3 puncture
    s = R(0, 0, 200, 170, 0, fill=PANEL) + R(10, 150, 180, 6, 3, fill=SIDE) + G(moped() + rider('upright'), 'translate(20,36) scale(.5)')
    s += el('ellipse', cx=140 + 0, cy=134, rx=0, ry=0).replace('', '') + R(0, 0, 0, 0)
    s = s.replace(R(0, 0, 0, 0), '')
    s += G(C(0, 0, 0), '') 
    s += R(130, 12, 60, 60, 8, fill=WHITE, stroke=DARK, stroke_width=2) + L(144, 56, 176, 56, DARK, 9) + R(138, 48, 10, 16, 4, fill=GRAYL) + R(172, 48, 10, 16, 4, fill=GRAYL) + L(160, 24, 160, 44, DARK, 4)
    s += L(150, 94, 190, 94, DARK, 0) + ''.join(L(x, 106, x, 128, RED, 5) for x in (148, 162, 176)) + P('M140,138 q10,-8 20,0 q10,8 20,0', fill='none', stroke=DARK, stroke_width=0)
    s += G(C(0, 0, 0), '') + C(60 + 0, 136, 0, fill='none')
    ps.append(s)
    # 4 head on
    s = vroadL(200, 170, 50, 170, GRASS, 110) + vcar(80, 70, 180, CARG, 1.0) + vmoped(80, 140, 0, 1.2) + pa('M80,114 C80,100 34,100 30,60', (30, 44), -95, GRN, 5) + R(0, 0, 50, 170, 0, fill=GRASS) + ''.join(PG([(10, 20 + i * 40), (24, 40 + i * 40), (-4, 40 + i * 40)], fill='#3f7d3f') for i in range(3)) if False else ''
    s = R(0, 0, 200, 170, 0, fill=GRASS) + R(50, 0, 120, 170, 0, fill=ROAD) + L(50, 0, 50, 170, WHITE, 3, cap='butt') + L(170, 0, 170, 170, WHITE, 3, cap='butt') + L(110, 0, 110, 170, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    s += vcar(80, 36, 180, CARG, 1.1) + vmoped(80, 150, 0, 1.2) + pa('M76,120 C70,100 38,100 26,76', (22, 66), -110, GRN, 5)
    s += G(PG([(0, -14), (13, 10), (-13, 10)], fill=YEL, stroke=RED, stroke_width=3) + T(0, 8, '!', RED, 14), 'translate(140,100)')
    ps.append(s)
    # 5 skid
    s = R(0, 0, 200, 170, 0, fill=ROAD) + L(100, 0, 100, 170, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    s += P('M80,170 C80,140 84,120 90,100', fill='none', stroke='#1f2937', stroke_width=5, opacity=.7) + P('M96,170 C96,140 104,126 112,106', fill='none', stroke='#1f2937', stroke_width=5, opacity=.7)
    s += vmoped(100, 92, 24, 1.5)
    s += pa('M82,150 C70,138 66,122 66,106', (66, 100), -95, RED, 4).replace('', '') + P('M64,150 L40,120', fill='none', stroke=RED, stroke_width=0)
    s += pa('M130,130 C150,126 160,116 164,100', (164, 90), -80, RED, 4, '7 5').replace('', '')
    # rear skids to the right (bottom swings right): rear arrow right, steer arrow right
    s += arrow(110, 140, 150, 140, RED, 4, 11) + arrow(126, 64, 160, 56, GRN, 4, 11)
    ps.append(s)
    # 6 breakdown
    s = R(0, 0, 200, 170, 0, fill=GRASS) + R(0, 0, 150, 170, 0, fill=ROAD) + R(150, 0, 14, 170, 0, fill=SIDE) + L(150, 0, 150, 170, WHITE, 3, cap='butt') + L(60, 0, 60, 170, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    s += vmoped(120, 110, 0, 1.2) + pa('M96,140 C98,126 112,124 120,126', (120, 126), 0, GRN, 0).replace('', '') + phone(176, 40, 1.4).replace('', '') + G(PG([(0, -14), (13, 10), (-13, 10)], fill=YEL, stroke=RED, stroke_width=3) + T(0, 8, '!', RED, 14), 'translate(120,54)')
    s += pa('M60,150 C80,150 100,150 118,140', (118, 140), -20, GRN, 4)
    s += R(164, 10, 36, 60, 8, fill=WHITE, stroke=DARK, stroke_width=2).replace('', '') + phone(182, 40, 1.4)
    ps.append(s)
    vb, body = grid(ps, 2, 200, 170)
    save('c40-emergency', vb, body)
ch40()

# ================================================================== CH 41
def ch41():
    ps = []
    # 1 move to safe place
    s = R(0, 0, 200, 200, 0, fill=GRASS) + R(0, 0, 130, 200, 0, fill=ROAD) + R(130, 0, 18, 200, 0, fill=SIDE) + L(130, 0, 130, 200, WHITE, 3, cap='butt') + L(60, 0, 60, 200, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    s += ghost(vmoped(90, 120, 0, 1.3), .4) + vmoped(160, 150, 0, 1.3) + pa('M100,130 C120,136 140,142 148,148', (150, 149), 15, GRN, 4) + ''.join(cone(x, y, 1.1) for x, y in ((90, 60), (110, 60), (100, 40)))
    ps.append(s)
    # 2 ambulance, first aid
    s = R(0, 0, 200, 200, 0, fill=PANEL) + R(0, 150, 200, 50, 0, fill='#6b7280')
    s += G(R(0, 0, 70, 44, 8, fill=WHITE, stroke=GRAYL, stroke_width=2) + R(70, 12, 28, 32, 6, fill=WHITE, stroke=GRAYL, stroke_width=2) + R(76, 16, 16, 12, 2, fill='#dbeafe') + R(22, 8, 8, 28, 0, fill=RED) + R(12, 18, 28, 8, 0, fill=RED) + C(18, 48, 9, fill=DARK) + C(80, 48, 9, fill=DARK) + R(40, -6, 18, 6, 2, fill=RED), 'translate(12,50)')
    s += phone(150, 40, 1.4) + rays(150, 40, 22, OR, 6, 3).replace('', '')
    s += G(C(0, 0, 10, fill=SKIN) + R(-40, 8, 56, 18, 8, fill=JACKET) + L(16, 18, 46, 18, PANTS, 12), 'translate(96,166)') + R(70, 162, 14, 14, 3, fill=WHITE, stroke=RED, stroke_width=2).replace('', '') + P('M80,152 l8,0 l0,8 l-8,0Z', fill='none')
    s += arrow(120, 140, 150, 140, DARK, 3, 9).replace('', '') + L(130, 130, 156, 130, DARK, 0)
    s += xb(60, 128, 11)
    s += P('M44,150 L26,150', fill='none', stroke=DARK, stroke_width=0)
    ps.append(s)
    # 3 police
    s = R(0, 0, 200, 200, 0, fill=PANEL) + R(0, 150, 200, 50, 0, fill='#6b7280')
    s += G(R(0, 14, 96, 28, 10, fill=WHITE, stroke=DARK, stroke_width=2) + P('M18,16 Q26,-6 46,-6 L66,-6 Q82,-4 88,16 Z', fill=WHITE, stroke=DARK, stroke_width=2) + R(0, 26, 96, 8, 0, fill=DARK) + R(36, -12, 22, 6, 2, fill=RED) + C(24, 42, 9, fill=DARK) + C(74, 42, 9, fill=DARK) + rays(47, -9, 2, RED, 6, 2), 'translate(20,100)')
    s += phone(150, 52, 1.5) + C(150, 52, 28, fill='none', stroke=OR, stroke_width=3, stroke_dasharray='4 5') + G(R(-18, -22, 36, 44, 4, fill=WHITE, stroke=DARK, stroke_width=2) + ''.join(L(-10, y, 10, y, GRAYL, 3) for y in (-10, -2, 6)), 'translate(100,60)')
    ps.append(s)
    vb, body = grid(ps, 3, 200, 200)
    save('c41-accident', vb, body)

    ps = []
    # quake 1 stop left + radio
    s = R(0, 0, 200, 170, 0, fill=GRASS) + R(40, 0, 120, 170, 0, fill=ROAD) + L(40, 0, 40, 170, WHITE, 3, cap='butt') + L(100, 0, 100, 170, WHITE, 3, cap='butt', stroke_dasharray='16 12') + vmoped(60, 120, 0, 1.2)
    s += G(R(-18, -10, 36, 22, 4, fill=DARK) + C(-6, 1, 6, fill='#64748b') + L(8, -3, 14, -3, GRAYL, 2) + L(8, 3, 14, 3, GRAYL, 2) + L(10, -10, 22, -26, DARK, 3) + P('M-26,-14 Q-34,0 -26,14', fill='none', stroke=OR, stroke_width=3) + P('M26,-14 Q34,0 26,14', fill='none', stroke=OR, stroke_width=3).replace('', ''), 'translate(150,40)')
    s += P('M120,100 L130,86 L124,86 L134,70', fill='none', stroke=YEL, stroke_width=4).replace('', '')
    ps.append(s)
    # 2 off road
    s = R(0, 0, 200, 170, 0, fill=GRASS) + R(0, 0, 110, 170, 0, fill=ROAD) + R(110, 0, 16, 170, 0, fill=SIDE) + L(110, 0, 110, 170, WHITE, 3, cap='butt') + L(50, 0, 50, 170, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    s += ghost(vmoped(80, 110, 0, 1.2), .4) + vmoped(152, 100, 0, 1.2) + pa('M92,108 L132,104', (140, 104), 0, GRN, 4)
    ps.append(s)
    # 3 key in
    s = R(0, 0, 200, 170, 0, fill=PANEL) + G(moped() + '', 'translate(20,24) scale(.55)') + R(10, 150, 180, 6, 3, fill=SIDE) + C(86, 52, 20, fill='none', stroke=GRN, stroke_width=3) + keyic(160, 50, 1.3, 0)
    s = s.replace(keyic(160, 50, 1.3, 0), '') + G(keyic(0, 0, 1.2), 'translate(136,38)') + L(140, 60, 100, 78, GRAYL, 2, stroke_dasharray='4 3')
    ps.append(s)
    # 4 evac by vehicle x
    s = R(0, 0, 200, 170, 0, fill=GRASS) + R(40, 0, 120, 170, 0, fill=ROAD) + L(100, 0, 100, 170, WHITE, 3, cap='butt', stroke_dasharray='16 12')
    for i, y in enumerate((20, 76, 132)): s += vcar(70, y, 0, (CARB, CARG, '#f59e0b')[i], 1.0) + vcar(130, y + 20, 180, (CARG, CARB, '#dc2626')[i], 1.0)
    s += ban(100, 85, 26).replace('', '') + xb(100, 85, 22) + walker(20, 120, 1.4, DARK).replace('', '')
    ps.append(s)
    vb, body = grid(ps, 2, 200, 170)
    save('c41-quake', vb, body)
ch41()

# ================================================================== CH 42
def ch42():
    W, H = 420, 270
    g = R(0, 0, W, H, 14, fill=PANEL)
    g += C(110, 130, 96, fill=WHITE, stroke=BLUE, stroke_width=8) + C(310, 130, 96, fill=WHITE, stroke=GRAYL, stroke_width=6, stroke_dasharray='10 8')
    g += shield(110, 88, 1.5, BLUE) + P('M96,84 l10,10 l20,-22', fill='none', stroke=WHITE, stroke_width=7, stroke_linecap='round')
    g += doc(64, 184, 1.0) + G(moped() + rider('upright'), 'translate(98,168) scale(.22)').replace('', '') + mp(98, 160, .22, True) + arrow(84, 200, 104, 188, DARK, 2, 7).replace('', '')
    g += shield(310, 90, 1.5, GRAYL, False) + P('M310,76 L310,106 M295,91 L325,91', fill='none', stroke=GRAYL, stroke_width=7, stroke_linecap='round') + mp(272, 160, .22, True, 'upright', GRAYL).replace('', '') + mp(284, 160, .24, True)
    g = g.replace(mp(272, 160, .22, True, 'upright', GRAYL), '')
    g += doc(352, 184, .8, '#f8fafc').replace('', '') 
    save('c42-insurance', f'0 0 {W} {H}', g)
    # sticker
    W, H = 420, 270
    g = R(0, 0, W, H, 14, fill=PANEL)
    # moped rear panel
    g += R(30, 40, 200, 150, 18, fill=OR) + R(60, 60, 140, 12, 5, fill=DARK) + R(50, 150, 160, 12, 3, fill=DARK).replace('', '') + C(62, 80, 6, fill=YEL) + C(198, 80, 6, fill=YEL)
    g += R(60, 90, 140, 78, 6, fill=WHITE, stroke=DARK, stroke_width=3) + T(130, 118, 'さ', DARK, 20) + T(130, 154, '56-78', DARK, 32)
    g += R(172, 94, 24, 24, 2, fill=GRN, stroke=WHITE, stroke_width=1.5) + T(184, 103, '28', WHITE, 8).replace('', '') + T(184, 113, '12', WHITE, 11)
    g += C(332, 130, 80, fill=WHITE, stroke=DARK, stroke_width=4) + R(282, 80, 100, 100, 6, fill=GRN, stroke=WHITE, stroke_width=3) + T(332, 112, '28', WHITE, 24) + T(332, 168, '12', WHITE, 54)
    g += L(196, 100, 262, 70, GRAYL, 2, stroke_dasharray='5 4') + L(196, 120, 262, 190, GRAYL, 2, stroke_dasharray='5 4').replace('', '')
    save('c42-sticker', f'0 0 {W} {H}', g)
ch42()

# ================================================================== CH 43 (rider POV)
HY = 105
def rxp(y, off):
    t = (y - HY) / (260 - HY)
    return 200 + off * (6 + 134 * t)
def pov(sky='#bfdbfe'):
    s = R(0, 0, 400, HY, 0, fill=sky) + R(0, HY, 400, 155, 0, fill='#9ca3af')
    s += PG([(rxp(260, -1) , 260), (rxp(260, 1), 260), (rxp(HY, 1), HY), (rxp(HY, -1), HY)], fill=ROAD)
    for (a, b) in ((258, 232), (214, 196), (176, 164), (146, 140), (126, 122)):
        t1 = (a - HY) / (260 - HY); t2 = (b - HY) / (260 - HY)
        s += PG([(200 - 2.5 * (.3 + t1 * 2), a), (200 + 2.5 * (.3 + t1 * 2), a), (200 + 2.5 * (.3 + t2 * 2), b), (200 - 2.5 * (.3 + t2 * 2), b)], fill=WHITE)
    return s
def handlebar():
    s = P('M60,260 Q80,236 140,232 L260,232 Q320,236 340,260Z', fill=DARK) + R(170, 226, 60, 34, 10, fill='#1e293b') + C(188, 244, 10, fill='#cbd5e1') + C(212, 244, 10, fill='#cbd5e1') + L(188, 244, 193, 238, RED, 2) + L(212, 244, 207, 240, DARK, 2)
    for x in (70, 330):
        s += L(x, 236, x + (25 if x < 200 else -25), 190, '#64748b', 5) + el('ellipse', cx=x + (28 if x < 200 else -28), cy=176, rx=26, ry=18, fill='#e2e8f0', stroke=DARK, stroke_width=4)
    return s
def dots(items):
    return ''.join(callout(n, x, y) for n, x, y in items)
def car_front(x, y, s=1.0, col=CARG, turn=False):
    g = R(-30, -34, 60, 34, 8, fill=col) + R(-22, -52, 44, 22, 8, fill=col) + R(-18, -48, 36, 14, 3, fill='#dbeafe') + R(-26, -22, 14, 8, 2, fill='#fef9c3') + R(12, -22, 14, 8, 2, fill='#fef9c3') + R(-12, -12, 24, 8, 1, fill=WHITE, stroke=DARK, stroke_width=.8) + R(-28, 0, 10, 8, 2, fill=DARK) + R(18, 0, 10, 8, 2, fill=DARK)
    if turn: g += C(-33, -16, 4, fill=OR) + rays(-33, -16, 4, OR, 6, 2.5)
    return G(g, f'translate({x},{y}) scale({s})')
def bus_front(x, y, s=1.0):
    g = R(-34, -76, 68, 76, 8, fill=BUSR) + R(-28, -70, 56, 30, 4, fill='#dbeafe') + R(-34, -36, 68, 6, 0, fill=WHITE) + R(-26, -22, 12, 8, 2, fill='#fef9c3') + R(14, -22, 12, 8, 2, fill='#fef9c3') + R(-32, 0, 14, 10, 2, fill=DARK) + R(18, 0, 14, 10, 2, fill=DARK)
    return G(g, f'translate({x},{y}) scale({s})')
def tsig(x, y, s=1.0, flash=True):
    return G(L(0, 0, 0, 60, '#64748b', 5) + R(-34, -22, 68, 22, 11, fill=DARK) + C(-20, -11, 7, fill='#374151') + C(0, -11, 7, fill=YEL) + rays(0, -11, 7, YEL, 8, 2.5) + C(20, -11, 7, fill='#374151'), f'translate({x},{y}) scale({s})')
def bld(x, y, w, h, col='#cbd5e1'): return R(x, y, w, h, 2, fill=col, stroke='#94a3b8', stroke_width=1.5) + ''.join(R(x + 6 + 14 * i, y + 8 + 16 * j, 8, 8, 1, fill='#e0f2fe') for i in range(int((w - 8) // 14)) for j in range(int((h - 8) // 16)))
def ped_front(x, y, s=1.0, col=OR):
    return G(L(0, 10, 0, 34, col, 10) + C(0, 0, 8, fill=SKIN) + L(-3, 36, -4, 56, PANTS, 5) + L(3, 36, 4, 56, PANTS, 5), f'translate({x},{y}) scale({s})')
def ch43():
    W, H = 400, 260
    g = pov() + R(0, HY - 6, 400, 6, 0, fill='#94a3b8').replace('', '')
    g += bld(0, 40, 90, 66) + bld(310, 30, 90, 76, '#e5e7eb') + R(0, HY, 130, 10, 0, fill='#d1d5db')
    # sidewalk left
    g += PG([(0, 260), (rxp(260, -1) - 0, 260), (rxp(HY, -1), HY), (0, HY)], fill='#d1d5db') if False else ''
    g += R(200 - 160, 0, 0, 0, 0, fill='none')
    # cross road
    g += R(0, HY, 400, 12, 0, fill=ROAD) + L(0, HY + 6, 400, HY + 6, WHITE, 1.5, cap='butt', stroke_dasharray='8 6')
    g += tsig(200, 36, .9) + G(C(0, 0, 4, fill=YEL), 'translate(0,0)').replace('', '')
    g += car_front(240, HY + 14, .9, CARG, True) + bus_front(236, HY + 8, .55).replace('', '')
    g = g.replace(car_front(240, HY + 14, .9, CARG, True), bus_front(244, HY + 10, .55) + car_front(228, HY + 20, .62, CARG, True))
    g += ped_front(60, HY + 30, .8, '#a855f7')
    g += handlebar()
    g += dots([(1, 250, 30), (2, 280, HY + 14), (3, 296, HY - 40), (4, 96, HY + 6), (5, 100, 176)])
    save('c43-checkpoints', f'0 0 {W} {H}', clipped(g, W, H))

    # q1 truck parked left before crosswalk
    g = pov('#dbeafe')
    g += R(0, HY, 120, 10, 0, fill='#d1d5db') + bld(310, 40, 90, 66, '#e5e7eb') + bld(0, 30, 80, 76)
    g += zebra_pov(142)
    # truck rear (left)
    g += R(0, 80, 140, 120, 3, fill='#f8fafc', stroke=GRAYL, stroke_width=3).replace('', '') if False else ''
    g += R(10, 90, 130, 110, 3, fill='#e2e8f0', stroke=GRAYL, stroke_width=3) + R(14, 98, 122, 94, 2, fill='#475569') + box(22, 130, 36, 34) + box(60, 150, 30, 30) + R(8, 200, 134, 8, 0, fill=DARK) + R(20, 208, 22, 14, 2, fill=DARK) + R(106, 208, 22, 14, 2, fill=DARK) + C(40, 74 + 0, 0, fill='none')
    g += L(0, 220, 0, 220, DARK, 0)
    g += G(L(0, 20, 0, 56, GRN, 12) + C(0, 4, 10, fill=SKIN) + P('M-11,4 A12 12 0 0 1 11,4Z', fill=YEL) + L(0, 28, 26, 34, GRN, 7) + L(-3, 56, -4, 84, PANTS, 7) + L(3, 56, 12, 84, PANTS, 7) + box(18, 22, 20, 20), 'translate(162,170)')
    g += ped_front(4, 120, .6, '#ec4899').replace('', '') + R(0, HY, 0, 0, 0, fill='none')
    g += handlebar() + dots([(1, 100, 82), (2, 172, 150), (3, 230, 130)])
    save('c43-q1', f'0 0 {W} {H}', clipped(g, W, H))

    # q2: oncoming car waiting to turn right, pedestrians on crosswalk to right
    g = pov('#dbeafe')
    g += bld(0, 40, 80, 66) + bld(310, 36, 90, 70, '#e5e7eb') + R(0, HY, 400, 12, 0, fill=ROAD)
    g += zebra_pov(126, right=True)
    g += car_front(254, HY + 52, 1.1, CARG, True)
    g += ped_front(340, HY + 22, .9, '#a855f7') + ped_front(362, HY + 24, .75, '#ec4899')
    g += handlebar() + dots([(1, 254, HY - 30), (2, 346, HY + 10)])
    save('c43-q2', f'0 0 {W} {H}', clipped(g, W, H))

def zebra_pov(y, right=False):
    s = ''
    t = (y - HY) / (260 - HY)
    x0, x1 = rxp(y, -1), rxp(y, 1)
    s += R(x0, y, x1 - x0, 22 * t + 8, 0, fill=ROAD)
    xx = x0 + 6
    while xx < x1 - 10:
        s += R(xx, y + 2, 12 * (.4 + t), 16 * t + 6, 0, fill=WHITE); xx += 24 * (.4 + t)
    return s
ch43()

if __name__ == '__main__':
    print(len(IDS), 'figures written to', OUT)
