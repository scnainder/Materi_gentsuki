#!/usr/bin/env python3
"""Ekstrak rambu resmi (MLIT 道路標識一覧) menjadi SVG inline-safe.

Pemakaian:
    python3 extract.py [--pdf ichiran.pdf] [--work DIR] [--out DIR] [--fetch]

Kebutuhan: poppler (pdftoppm, pdftocairo), pypdf, numpy, scipy, Pillow.

Alur:
 1. (opsional --fetch) unduh ichiran.pdf dari MLIT.
 2. render halaman 400 dpi (abu-abu) -> cari bounding box rapat tiap rambu
    di dalam jendela sel (koordinat pt, y dari atas, halaman 1190.55 x 841.89).
 3. potong PDF (mediabox+cropbox) -> pdftocairo -svg.
 4. bersihkan SVG cairo: buang filter/mask/compositing-group (tidak portabel
    di browser), pertahankan isi gambar saja; beri prefix unik pada semua id.
 5. rakit rambu tunggal / komposit (rambu utama + 補助標識, ditumpuk vertikal).
 6. tulis svg/<id>.svg dan preview.png (contact sheet; butuh Playwright).
"""
import argparse, os, re, subprocess, sys, tempfile, shutil
import xml.etree.ElementTree as ET
import numpy as np
import cv2
from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.generic import RectangleObject

Image.MAX_IMAGE_PIXELS = None
URL = "https://www.mlit.go.jp/road/sign/sign/douro/ichiran.pdf"
H = 841.89
DPI = 400
S = DPI / 72.0
SVGNS = "http://www.w3.org/2000/svg"
XLNS = "http://www.w3.org/1999/xlink"
ET.register_namespace("", SVGNS)
ET.register_namespace("xlink", XLNS)

# ---------------------------------------------------------------- grid ----
# Pusat kolom (pt) dan pita baris (top,bottom) hasil analisis komponen halaman.
COL_REG = {301: 284.5, 302: 333.3, 303: 382.2, 304: 431.4, 305: 480.0, 306: 529.0,
           307: 577.9, 308: 626.7, 309: 675.7, 310: 724.6, 311: 773.4, 312: 822.4}
COL = [284.5, 333.3, 382.2, 431.4, 480.0, 529.0, 577.9, 626.7, 675.7, 724.6, 773.4, 822.4]
ROW = {  # blok kanan (規制)
    1: (474.5, 513.0), 2: (532.6, 571.1), 3: (591.1, 629.5),
    4: (649.4, 687.8), 5: (707.9, 745.4), 6: (766.8, 803.3)}
LCOL = [65.8, 108.0, 150.3, 192.5, 234.7]  # blok kiri (警戒)
LROW = {1: (476.3, 513.2), 2: (533.9, 570.8), 3: (591.7, 628.4),
        4: (649.3, 686.2), 5: (706.9, 743.8), 6: (764.6, 801.4)}
ICOL = [870.0, 913.0, 956.0]  # blok 指示
IROW = {1: (475.4, 513.0), 2: (533.7, 571.1), 3: (591.7, 629.5), 4: (649.4, 687.6)}


def reg(col, row):   # 規制
    return ("win", (COL[col] - 20, ROW[row][0] - .3, COL[col] + 20, ROW[row][1] + .3))


def warn(col, row):  # 警戒
    return ("win", (LCOL[col] - 20, LROW[row][0] - .3, LCOL[col] + 20, LROW[row][1] + .3))


def inst(col, row):  # 指示
    return ("win", (ICOL[col] - 20, IROW[row][0] - .3, ICOL[col] + 20, IROW[row][1] + .3))


def win(x0, y0, x1, y1):
    return ("win", (x0, y0, x1, y1))


# Jendela papan tambahan (補助標識) — di bawah label masing-masing.
P_505A = win(1072.8, 582.8, 1115.3, 597.3)      # 始まり (panah merah ->)
P_507A = win(984.0, 672.0, 1026.2, 686.2)       # 終わり (panah merah <-)
P_506 = win(1117.2, 613.5, 1159.6, 627.8)     # 区間内 (panah dua arah)
P_503A = win(1116.8, 467.3, 1159.5, 481.4)    # 車両の種類 「大 貨」
P_504 = win(980.6, 581.8, 1022.7, 598.4)      # 駐車余地 6m

# Hapus teks waktu "8-20" di rambu 316/317 (pada gambar resmi rambu itu
# berisi contoh waktu; untuk 駐車禁止/駐車余地 biasa waktu tidak dipakai).
# region (x0,y0,x1,y1) relatif pojok kiri-atas crop, dalam pt.
STRIP_TIME = (6, 3, 33, 14)

SPEC = {
    # id: (daftar bagian, opsi)
    "s-tsuko-tomare": ([reg(0, 1)], {}),                      # (301) 通行止め
    "s-shariyo-tomare": ([reg(1, 1)], {}),                    # (302) 車両通行止め
    "s-nirin-igai": ([reg(3, 1)], {}),                        # (304) 二輪の自動車以外の自動車通行止め
    "s-shitei-hoko": ([reg(0, 2)], {}),                       # (311-A) 指定方向外進行禁止 (直進・左折)
    "s-shariyo-odan-kinshi": ([reg(6, 2)], {}),               # (312) 車両横断禁止
    "s-tenkai-kinshi": ([reg(7, 2)], {}),                     # (313) 転回禁止
    "s-oikoshi-migi": ([reg(8, 2)], {}),                      # (314) 追越しのための右側部分はみ出し通行禁止
    "s-oikoshi-kinshi": ([reg(8, 2)], {}),                    # (314の2) 追越し禁止 (gambar bersama 314)
    "s-chuteisha-kinshi-820": ([reg(9, 2)], {}),              # (315) 駐停車禁止 (+8-20 di gambar resmi)
    "s-chusha-kinshi": ([reg(10, 2)], {"strip": {0: STRIP_TIME}}),   # (316) 駐車禁止
    "s-chusha-kinshi-start": ([reg(10, 2), P_505A], {"strip": {0: STRIP_TIME}}),  # 316 + (505-A)
    "s-chusha-yoyu": ([reg(10, 2), P_504], {"strip": {0: STRIP_TIME}}),           # (317) + (504)
    "s-takasa": ([reg(2, 3)], {}),                            # (321) 高さ制限
    "s-hokousha-senyo": ([reg(9, 3)], {}),                    # (325の4) 歩行者等専用
    "s-ippo": ([reg(3, 4)], {}),                              # (326-A) 一方通行
    "s-bus-senyo": ([reg(10, 4)], {}),                        # (327の4) 専用通行帯
    "s-bus-yusen": ([reg(0, 5)], {}),                         # (327の5) 路線バス等優先通行帯
    "s-nidankai": ([reg(6, 5)], {"fix_top": ROW[5][0], "drop_use_top": 1.5}),                          # (327の8) 原付の右折方法(二段階)
    "s-kokomawari": ([reg(7, 5)], {"fix_top": ROW[5][0], "drop_use_top": 1.5}),                        # (327の9) 原付の右折方法(小回り)
    "s-keiteki": ([reg(0, 6)], {}),                           # (328) 警笛鳴らせ
    "s-keiteki-kukan": ([reg(0, 6), P_506], {}),              # (328の2) + (506) 区間内
    "s-jokou": ([reg(1, 6)], {}),                             # (329-A) 徐行
    "s-speed40-daikan": ([reg(4, 3), P_503A], {"num": "40"}), # (323) + (503-A)
    "s-fumikiri": ([warn(0, 3)], {}),                         # (207-A) 踏切あり
    "s-gakko": ([warn(2, 3)], {}),                            # (208) 学校、幼稚園、保育所等あり
    "s-koji": ([warn(3, 5)], {}),                             # (213) 道路工事中
    "s-chusha-ka": ([inst(2, 1)], {}),                        # (403) 駐車可
    "s-yusen-doro": ([inst(1, 2)], {}),                       # (405) 優先道路
    "s-odan-hodo": ([inst(1, 3)], {}),                        # (407-A) 横断歩道
    "s-anzen-chitai": ([inst(2, 4)], {}),                     # (408) 安全地帯
    "s-hoko-kyori": ([win(598.5, 89.5, 647, 124)], {}),       # (105-B) 方面、方向及び距離
    "s-taihijo": ([win(455.5, 295.5, 484, 337)], {}),         # (116の5) 待避所
    "s-hojo-start": ([P_505A], {}),                           # (505-A) 始まり
    "s-hojo-end": ([P_507A], {}),                             # (507-A) 終わり
}


# ----------------------------------------------------------- raster/crop --
def render_gray(pdf, work):
    base = os.path.join(work, "g400")
    subprocess.run(["pdftoppm", "-r", str(DPI), "-gray", "-png", pdf, base], check=True)
    f = [x for x in os.listdir(work) if x.startswith("g400") and x.endswith(".png")][0]
    return np.array(Image.open(os.path.join(work, f)).convert('L'))


def tight(gray, rect, thr=250):
    x0, y0, x1, y1 = rect
    sub = gray[int(y0 * S):int(y1 * S), int(x0 * S):int(x1 * S)] < thr
    ys, xs = np.where(sub)
    if len(xs) == 0:
        raise RuntimeError("empty window %r" % (rect,))
    return (x0 + xs.min() / S, y0 + ys.min() / S, x0 + (xs.max() + 1) / S, y0 + (ys.max() + 1) / S)


def crop_svg(pdf, box, tmp, name, pad=0.4):
    x0, y0, x1, y1 = box
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    r = PdfReader(pdf)
    p = r.pages[0]
    rect = RectangleObject([x0, H - y1, x1, H - y0])
    p.mediabox = rect
    p.cropbox = rect
    w = PdfWriter()
    w.add_page(p)
    pp = os.path.join(tmp, name + ".pdf")
    w.write(pp)
    sp = os.path.join(tmp, name + ".svg")
    subprocess.run(["pdftocairo", "-svg", pp, sp], check=True)
    return open(sp, encoding="utf8").read(), (x1 - x0, y1 - y0)


# ------------------------------------------------------------ svg clean ---
def q(tag):
    return "{%s}%s" % (SVGNS, tag)


def clean_cairo(svg_text):
    """Kembalikan (w, h, defs_children, content_group) tanpa filter/mask."""
    root = ET.fromstring(svg_text.split("?>", 1)[1] if svg_text.startswith("<?xml") else svg_text)
    w = float(root.get("viewBox").split()[2]); h = float(root.get("viewBox").split()[3])
    defs = root.find(q("defs"))
    byid = {e.get("id"): e for e in defs.iter() if e.get("id")}
    content = None
    for g in defs.iter(q("g")):
        if g.get("mask") and len(g) == 1 and g[0].tag == q("use"):
            ref = g[0].get("{%s}href" % XLNS).lstrip("#")
            content = byid[ref]
    keep = []
    for ch in defs:
        i = ch.get("id") or ""
        if ch.tag in (q("filter"), q("mask")) or i.startswith("compositing-group"):
            continue
        if ch.tag == q("g") and not i:  # pembungkus <g> glyph tanpa id: ratakan
            keep.extend(list(ch))
        else:
            keep.append(ch)
    if content is None:  # tanpa transparency group: ambil semua anak root selain defs
        grp = ET.Element(q("g"))
        for ch in root:
            if ch is not defs:
                grp.append(ch)
        content = grp
    else:
        content = ET.fromstring(ET.tostring(content))
        content.attrib.pop("id", None)
        content.attrib.pop("transform", None)  # dibatalkan oleh translate negatif di grup luar
        for ch in root:  # elemen tingkat-root (mis. teks glyph) yang digambar di atas grup
            if ch is not defs and not ch.get("filter"):
                content.append(ch)
    return w, h, keep, content


def uniquify(elems, prefix):
    """Beri prefix pada semua id dan referensinya di dalam pohon elems."""
    ids = set()
    for e in elems:
        for x in e.iter():
            if x.get("id"):
                ids.add(x.get("id"))
    def fix(v):
        if v is None:
            return v
        for i in sorted(ids, key=len, reverse=True):
            v = v.replace("url(#%s)" % i, "url(#%s%s)" % (prefix, i))
        if v.startswith("#") and v[1:] in ids:
            v = "#" + prefix + v[1:]
        return v
    for e in elems:
        for x in e.iter():
            for k in list(x.attrib):
                if k == "id":
                    x.set(k, prefix + x.get(k))
                else:
                    x.set(k, fix(x.get(k)))


def num_round(s):
    return re.sub(r"-?\d+\.\d{4,}", lambda m: ("%.3f" % float(m.group())).rstrip("0").rstrip("."), s)


def path_bbox(d):
    nums = [float(x) for x in re.findall(r"-?\d+\.?\d*", d)]
    xs, ys = nums[0::2], nums[1::2]
    return min(xs), min(ys), max(xs), max(ys)


def strip_paths(content, region):
    """Hapus <path fill=...> (tanpa stroke) yang bbox-nya seluruhnya di dalam region."""
    x0, y0, x1, y1 = region
    n = 0
    for par in list(content.iter()):
        for ch in list(par):
            if ch.tag == q("path") and ch.get("stroke") is None and ch.get("transform") is None:
                a, b, c, d = path_bbox(ch.get("d"))
                if a >= x0 and b >= y0 and c <= x1 and d <= y1:
                    par.remove(ch); n += 1
    return n


# ------------------------------------------------------------- numerals ---
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"


def digit_paths(text, cells, fill, y0, y1):
    """Gambar angka sebagai <path> dari glyph Noto Sans CJK JP Bold, masing-masing
    dipaskan ke sel (x0,x1) x (y0,y1) — meniru angka tebal-sempit pada rambu resmi."""
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.pens.transformPen import TransformPen
    f = TTFont(FONT_BOLD, fontNumber=0)  # fontNumber 0 = JP
    gs = f.getGlyphSet(); cmap = f.getBestCmap()
    out = []
    for ch, (cx0, cx1) in zip(text, cells):
        g = gs[cmap[ord(ch)]]
        bp = BoundsPen(gs); g.draw(bp)
        bx0, by0, bx1, by1 = bp.bounds
        sx = (cx1 - cx0) / (bx1 - bx0); sy = (y1 - y0) / (by1 - by0)
        sp = SVGPathPen(gs, lambda v: ("%.3f" % v).rstrip("0").rstrip("."))
        # font y naik -> svg y turun
        tp = TransformPen(sp, (sx, 0, 0, -sy, cx0 - bx0 * sx, y1 + by0 * sy))
        g.draw(tp)
        e = ET.Element(q("path")); e.set("fill", fill); e.set("d", sp.getCommands())
        out.append(e)
    return out


# =========================================================== driver marks ==
# Sumber: 道路交通法施行規則 別記様式 (e-Gov) — gambar resmi berupa pindaian raster
# bergaris-ukuran, bukan vektor. Bentuk dilacak dari raster resmi (flood-fill wilayah
# di dalam garis kontur) lalu digambar ulang sebagai vektor dengan warna sesuai 備考.
from scipy import ndimage as ndi
from shapely.geometry import Polygon, MultiPolygon
from shapely.ops import unary_union

MARK_PDF = {  # nama figur di lampiran e-Gov (law_id 335M50000002060)
    "mk-shoshinsha": "2FH00000003233",   # 別記様式第五の二      初心運転者標識
    "mk-koreisha": "2FH00000003234",     # 別記様式第五の二の二  高齢運転者標識
    "mk-chokaku": "2FH00000003235",      # 別記様式第五の二の三  (kupu-kupu) 聴覚障害者標識
    "mk-shintai": "2FH00000003236",      # 別記様式第五の二の四  (daun semanggi) 身体障害者標識
    "mk-karimen": "2FH00000003248",      # 別記様式第十一        仮免許練習標識
}
# Warna: hukum hanya menyebut nama warna (備考); nilai di bawah adalah padanan umum.
C_YELLOW, C_GREEN, C_BLACK, C_WHITE = "#FFD400", "#009944", "#1A1A1A", "#FFFFFF"
C_ORANGE, C_LGREEN, C_LBLUE, C_BLUE = "#F39800", "#9FC93C", "#7FCDF2", "#1E5FB5"


def egov_image(mkdir, name, mode="L"):
    pdf = os.path.join(mkdir, name + ".pdf")
    subprocess.run(["pdfimages", "-png", pdf, os.path.join(mkdir, "im_" + name)], check=True)
    return Image.open(os.path.join(mkdir, "im_%s-000.png" % name)).convert(mode)


def fill_region(white, seed, win=45):
    """Wilayah putih terhubung di sekitar seed (y,x); isi lubang (huruf/panah)."""
    w = ndi.binary_erosion(white, iterations=1)
    dist = ndi.distance_transform_edt(w)
    y, x = seed
    sub = dist[max(0, y - win):y + win, max(0, x - win):x + win]
    dy, dx = np.unravel_index(np.argmax(sub), sub.shape)  # titik terjauh dari garis/huruf
    seed = (max(0, y - win) + dy, max(0, x - win) + dx)
    lab, _ = ndi.label(w)
    l = lab[seed]
    assert l > 0, "seed jatuh di garis"
    m = lab == l
    return ndi.binary_fill_holes(m)


def mask_polys(mask, eps=1.3, min_area=50, sigma=2.0):
    mask = ndi.gaussian_filter(mask.astype(float), sigma) > 0.5   # haluskan goyangan raster
    cs, _ = cv2.findContours(mask.astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    out = []
    for c in cs:
        c = cv2.approxPolyDP(c, eps, True)[:, 0, :].astype(float)
        if len(c) >= 3 and cv2.contourArea(c.astype(np.float32)) > min_area:
            out.append(Polygon(c).buffer(0))
    return unary_union(out)


def geom_path(g, ox, oy):
    polys = [g] if isinstance(g, Polygon) else list(g.geoms)
    d = []
    for p in polys:
        for ring in [p.exterior] + list(p.interiors):
            pts = list(ring.coords)
            d.append("M" + "L".join("%.1f %.1f" % (x - ox, y - oy) for x, y in pts[:-1]) + "Z")
    return "".join(d)


def mark_svg(layers, bbox, pad=2):
    """layers: [(geom|svgfragment, fill)] -> svg string dengan viewBox sesuai bbox."""
    x0, y0, x1, y1 = bbox
    x0 -= pad; y0 -= pad; x1 += pad; y1 += pad
    body = ""
    for g, fill in layers:
        if isinstance(g, str):
            body += g
        else:
            body += '<path fill="%s" fill-rule="evenodd" d="%s"/>' % (fill, geom_path(g, x0, y0))
    return ('<svg xmlns="%s" viewBox="0 0 %.0f %.0f" width="100%%">%s</svg>'
            % (SVGNS, x1 - x0, y1 - y0, body))


def build_shoshinsha(mkdir):
    a = np.array(egov_image(mkdir, MARK_PDF["mk-shoshinsha"], "1"))
    white = a.astype(bool)
    L = mask_polys(fill_region(white, (1000, 450)))
    R = mask_polys(fill_region(white, (1000, 1000)))
    ground = unary_union([L, R])
    # jarak pusat-garis (px, diukur pada raster): C->B = 49, B->A = 27, ditambah 4.5 setengah tebal garis
    b = ground.buffer(53.5, join_style=1)   # tepi putih (縁)
    a_ = ground.buffer(80.5, join_style=1)  # garis tepi hitam (縁線)
    return mark_svg([(a_.simplify(1.2), C_BLACK), (b.simplify(1.2), C_WHITE), (L, C_YELLOW), (R, C_GREEN)], a_.bounds)


def line_erase(black, minrun=150):
    """Hapus garis lurus (horizontal/vertikal) yang sangat panjang: garis ukuran/penunjuk."""
    out = black.copy()
    for axis in (0, 1):
        b = black if axis == 1 else black.T
        o = out if axis == 1 else out.T
        for i in range(b.shape[0]):
            d = np.diff(np.concatenate([[0], b[i].astype(np.int8), [0]]))
            for s, e in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
                if e - s >= minrun:
                    o[i, s:e] = False
    return out


def disk(r):
    y, x = np.ogrid[-r:r + 1, -r:r + 1]
    return x * x + y * y <= r * r


def build_koreisha(mkdir):
    g = np.array(egov_image(mkdir, MARK_PDF["mk-koreisha"], "L"))
    black = ndi.binary_dilation(g < 140, iterations=1)
    white = ~black
    # Diagram berhuruf (bagian bawah). Garis penunjuk panjang memotong lobus カ dan エ menjadi
    # beberapa pecahan: tiap lobus dibangun dari beberapa seed (y, x) lalu pecahan digabung.
    seeds = {"e": [(528, 400), (603, 367)], "o": [(633, 243), (700, 280)],
             "ka": [(693, 450), (770, 450)], "ki": [(793, 320)]}
    lobes = {}
    for k, ss in seeds.items():
        m = np.zeros(g.shape, bool)
        for s in ss:
            m |= fill_region(white, s, win=22)
        m = ndi.binary_closing(m, iterations=4)             # sambung pecahan di balik garis penunjuk
        m = ndi.binary_opening(ndi.binary_fill_holes(m), structure=disk(9))  # putus pita tipis (ruang S)
        m = ndi.binary_dilation(m, iterations=2)            # kompensasi tebal garis
        lobes[k] = mask_polys(m)
    allp = unary_union(list(lobes.values()))
    G = allp.buffer(14, join_style=1).buffer(-14, join_style=1)   # + ruang putih S di tengah (ウ)
    G = unary_union([Polygon(p.exterior) for p in (G.geoms if hasattr(G, "geoms") else [G])])  # tutup lubang tengah
    ib = G.buffer(11, join_style=1)   # イ 水色 (tepi lobus -> garis tengah: 11 px)
    ab = G.buffer(20, join_style=1)   # ア 黒 (garis tengah -> tepi luar: 9 px)
    layers = [(ab.simplify(1.2), C_BLACK), (ib.simplify(1.2), C_LBLUE), (G.simplify(1.0), C_WHITE),
              (lobes["e"], C_LGREEN), (lobes["o"], C_ORANGE), (lobes["ka"], C_GREEN), (lobes["ki"], C_YELLOW)]
    return mark_svg(layers, ab.bounds)


def fragments_in(white_lab, n, poly, minarea=40):
    """Gabungan pecahan wilayah (label) yang centroid-nya jatuh di dalam poly kasar."""
    from shapely.geometry import Point
    P = Polygon(poly)
    m = np.zeros(white_lab.shape, bool)
    objs = ndi.find_objects(white_lab)
    for i, sl in enumerate(objs, 1):
        if sl is None:
            continue
        sub = white_lab[sl] == i
        if sub.sum() < minarea or sub.sum() > 60000:
            continue
        cy, cx = ndi.center_of_mass(sub)
        if P.contains(Point(sl[1].start + cx, sl[0].start + cy)):
            m[sl] |= sub
    return m


def build_shintai(mkdir):
    a = np.array(egov_image(mkdir, MARK_PDF["mk-shintai"], "1"))
    black = ndi.binary_dilation(line_erase(~a), iterations=2)
    lab, n = ndi.label(~black)
    mirror = lambda pts: [(1078 - x, y) for x, y in pts]
    top = [(432, 330), (445, 295), (480, 282), (520, 300), (540, 320), (560, 300), (600, 282), (635, 295),
           (650, 330), (640, 380), (600, 440), (540, 488), (480, 440), (440, 380)]
    left = [(320, 440), (345, 410), (400, 407), (450, 422), (480, 470), (506, 505), (506, 520), (480, 560),
            (440, 600), (380, 606), (337, 596), (320, 560), (320, 480)]
    bot = [(540, 545), (500, 572), (452, 620), (434, 680), (446, 718), (490, 733), (520, 715), (540, 722),
           (560, 715), (596, 733), (636, 718), (648, 680), (632, 620), (580, 572)]
    parts = {}
    for k, poly in (("top", top), ("left", left), ("right", mirror(left)), ("bot", bot)):
        m = fragments_in(lab, n, poly)
        pm = cv2.fillPoly(np.zeros(a.shape, np.uint8), [np.array(poly, np.int32)], 1).astype(bool)
        m |= pm & black                      # garis bantu/ukuran di dalam hati ikut terisi
        m = ndi.binary_closing(m, structure=disk(6))
        m = ndi.binary_dilation(ndi.binary_fill_holes(m), iterations=3)    # kompensasi tebal garis
        parts[k] = mask_polys(m, sigma=1.5)
    cx, cy, s = 539.0, 590.0, 60.3
    ang = np.linspace(0, np.pi, 60)
    r1, r2 = 1.46 * s, 1.84 * s
    sx, sy = 438.0, 770.0
    outer = [(sx + r2 * np.cos(a_), sy + r2 * np.sin(a_)) for a_ in ang]
    inner = [(sx + r1 * np.cos(a_), sy + r1 * np.sin(a_)) for a_ in ang[::-1]]
    stem = Polygon(outer + inner + [(sx + r1, 716), (sx + r2, 716)]).buffer(0)
    cap = Point_(sx - (r1 + r2) / 2, sy, (r2 - r1) / 2)
    mark = unary_union([parts["top"], parts["left"], parts["right"], parts["bot"], stem, cap])
    disc_o = Point_(cx, cy, 6.1 * s)
    disc_i = Point_(cx, cy, 5.8 * s)
    layers = [(disc_o, C_WHITE), (disc_i, C_BLUE), (mark, C_WHITE)]
    return mark_svg(layers, disc_o.bounds)


def Point_(x, y, r):
    from shapely.geometry import Point
    return Point(x, y).buffer(r, 64)


def catmull(pts, closed=True, n=14):
    """Spline Catmull-Rom melalui titik-titik (hasil digitasi dari raster) -> polygon rapat."""
    P = np.array(pts, float)
    N = len(P)
    out = []
    for i in range(N if closed else N - 1):
        p0, p1, p2, p3 = (P[(i - 1) % N], P[i % N], P[(i + 1) % N], P[(i + 2) % N]) if closed else \
            (P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, N - 1)])
        for tt in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * tt + (2 * p0 - 5 * p1 + 4 * p2 - p3) * tt ** 2
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * tt ** 3))
    return Polygon(out).buffer(0)


# Kupu-kupu: raster resmi (481x434) terlalu kasar/bergaris-ukuran untuk flood-fill, jadi
# kontur didigitasi dari raster yang diperbesar 3x (koordinat di bawah dalam satuan 3x itu).
BF_LEFT = [(575, 578), (560, 520), (520, 470), (470, 430), (400, 408), (330, 405), (270, 430), (235, 480),
           (225, 540), (230, 610), (255, 670), (295, 720), (335, 765), (352, 792), (342, 830), (340, 880),
           (355, 925), (390, 945), (440, 942), (490, 925), (535, 890), (565, 845), (585, 790), (592, 740),
           (590, 690), (584, 635)]
BF_RIGHT = [(640, 600), (700, 520), (760, 450), (820, 410), (870, 402), (920, 425), (955, 470), (965, 530),
            (960, 600), (945, 680), (915, 750), (878, 775), (850, 795), (845, 830), (848, 880), (835, 915),
            (800, 940), (745, 948), (690, 935), (645, 900), (618, 860), (605, 810), (598, 760), (597, 720),
            (606, 670), (620, 630)]
BF_ANT_R = [(610, 572), (618, 520), (640, 455), (675, 395), (715, 345), (738, 325), (750, 335), (752, 360),
            (742, 390), (705, 425), (665, 465), (635, 520), (620, 572)]
BF_ANT_L = [(578, 580), (568, 520), (545, 455), (515, 395), (492, 350), (470, 335), (450, 345), (452, 370),
            (480, 400), (520, 460), (548, 520), (574, 580)]


def build_chokaku(mkdir):
    parts = [catmull(BF_LEFT), catmull(BF_RIGHT), catmull(BF_ANT_R), catmull(BF_ANT_L)]
    mark = unary_union(parts)
    cx, cy, ro = 592.0, 629.0, 444.0
    disc_o, disc_i = Point_(cx, cy, ro), Point_(cx, cy, ro * 5.8 / 6.1)
    return mark_svg([(disc_o, C_WHITE), (disc_i, C_GREEN), (mark.simplify(0.8), C_YELLOW)], disc_o.bounds)


def glyph_paths(text, centers, y0, w, h, fill, fontnum=0):
    """Huruf CJK sebagai path (Noto Sans CJK JP Bold), tiap huruf kotak em w x h, pusat x di centers."""
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f = TTFont(FONT_BOLD, fontNumber=fontnum)
    gs = f.getGlyphSet(); cmap = f.getBestCmap()
    out = ""
    for ch, cx in zip(text, centers):
        sp = SVGPathPen(gs, lambda v: ("%.2f" % v).rstrip("0").rstrip("."))
        # kotak em ideograf: y dari -120 (bawah) .. 880 (atas)
        TransformPen_ = TransformPen(sp, (w / 1000.0, 0, 0, -h / 1000.0, cx - w / 2, y0 + 0.88 * h))
        gs[cmap[ord(ch)]].draw(TransformPen_)
        out += '<path fill="%s" d="%s"/>' % (fill, sp.getCommands())
    return out


def build_karimen(mkdir):
    """別記様式第十一: 30cm x 17cm (minimum), putih, huruf hitam. 仮免許 tiap huruf 4cm,
    練習中 tiap huruf tinggi 8cm x lebar 7cm (angka minimum dalam 備考 3). 1 cm = 10 unit."""
    body = '<rect x="1" y="1" width="298" height="168" fill="%s" stroke="%s" stroke-width="2"/>' % (C_WHITE, C_BLACK)
    body += glyph_paths("仮免許", (101, 149.5, 198), 15, 40, 40, C_BLACK)
    body += glyph_paths("練習中", (85, 150, 215), 69, 70, 80, C_BLACK)
    return '<svg xmlns="%s" viewBox="0 0 300 170" width="100%%">%s</svg>' % (SVGNS, body)


def ensure_egov(workdir):
    """Unduh lampiran figur 道路交通法施行規則 dari e-Gov API v2 (jika belum ada)."""
    import json, urllib.request, zipfile
    mk = os.path.join(workdir, "egov-mk")
    if all(os.path.exists(os.path.join(mk, v + ".pdf")) for v in MARK_PDF.values()):
        return mk
    os.makedirs(mk, exist_ok=True)
    hdr = {"User-Agent": "Mozilla/5.0"}
    j = json.load(urllib.request.urlopen(urllib.request.Request(
        "https://laws.e-gov.go.jp/api/2/laws?law_id=335M50000002060", headers=hdr), timeout=60))
    rev = j["laws"][0]["revision_info"]["law_revision_id"]
    zp = os.path.join(workdir, "att.zip")
    open(zp, "wb").write(urllib.request.urlopen(urllib.request.Request(
        "https://laws.e-gov.go.jp/api/2/attachment/" + rev, headers=hdr), timeout=300).read())
    with zipfile.ZipFile(zp) as z:
        for v in MARK_PDF.values():
            open(os.path.join(mk, v + ".pdf"), "wb").write(z.read("pict/%s.pdf" % v))
    return mk


MARK_BUILD = {"mk-shoshinsha": build_shoshinsha, "mk-koreisha": build_koreisha, "mk-chokaku": build_chokaku,
              "mk-shintai": build_shintai, "mk-karimen": build_karimen}


# --------------------------------------------------------------- build ----
def build_sign(sid, parts, opts, gray, pdf, tmp, gap=3.0):
    cleaned = []
    for i, (kind, rect) in enumerate(parts):
        box = tight(gray, rect[:1] + (rect[1] + 1.6,) + rect[2:]) if i == 0 and "fix_top" in opts else tight(gray, rect)
        if i == 0 and "fix_top" in opts:  # jendela dipotong di bawah teks label; tepi atas lingkaran = fix_top
            box = (box[0], opts["fix_top"], box[2], box[3])
        svg, (cw, ch) = crop_svg(pdf, box, tmp, "%s-%d" % (sid, i))
        w, h, keep, content = clean_cairo(svg)
        if i == 0 and "drop_use_top" in opts:  # buang glyph teks label yang ikut terpotong di tepi atas
            for par in list(content.iter()):
                for ch_ in list(par):
                    if ch_.tag == q("use") and ch_.get("y") and float(ch_.get("y")) < opts["drop_use_top"]:
                        par.remove(ch_)
        if i in opts.get("strip", {}):
            n = strip_paths(content, opts["strip"][i])
            assert n >= 1, (sid, "strip kosong")
        if i == 0 and "num" in opts:
            blues = [e for e in content if e.tag == q("path") and "10.8" in (e.get("fill") or "")]
            assert len(blues) == 2, (sid, len(blues))
            bb = [path_bbox(e.get("d")) for e in blues]
            for e in blues:
                content.remove(e)
            bb.sort()
            cells = [(bb[0][0], bb[0][2]), (bb[1][0], bb[1][2])]
            for e in digit_paths(opts["num"], cells, blues[0].get("fill"), bb[0][1], bb[0][3]):
                content.append(e)
        cleaned.append((w, h, keep, content))
    W = max(c[0] for c in cleaned)
    Ht = sum(c[1] for c in cleaned) + gap * (len(cleaned) - 1)
    root = ET.Element(q("svg"), {"viewBox": "0 0 %.2f %.2f" % (W, Ht), "width": "100%"})
    y = 0.0
    for i, (w, h, keep, content) in enumerate(cleaned):
        pre = "%s-%s-" % (sid, "abcd"[i])
        inner = ET.Element(q("svg"), {"x": "%.2f" % ((W - w) / 2), "y": "%.2f" % y,
                                      "width": "%.2f" % w, "height": "%.2f" % h,
                                      "viewBox": "0 0 %.2f %.2f" % (w, h)})
        inner.append(content)
        used = set(re.findall(r"#([\w-]+)", ET.tostring(content, encoding="unicode")))
        for k in keep:  # glyph/clipPath: buang yang tak dipakai (glyph bisa merujuk glyph lain: abaikan)
            used |= set(re.findall(r"#([\w-]+)", ET.tostring(k, encoding="unicode")))
        d = ET.Element(q("defs"))
        for k in keep:
            if k.get("id") in used:
                d.append(k)
        inner.insert(0, d)
        uniquify([inner], pre)
        root.append(inner)
        y += h + gap
    if len(cleaned) == 1:  # tanpa pembungkus: naikkan isi nested
        inner = root[0]
        root.remove(inner)
        for k in list(inner):
            root.append(k)
        root.set("viewBox", inner.get("viewBox"))
    return finalize(root)


def finalize(root):
    s = ET.tostring(root, encoding="unicode")
    head = s.split(">", 1)[0]
    if "xmlns:xlink=" not in head:
        s = s.replace('<svg xmlns="%s"' % SVGNS, '<svg xmlns="%s" xmlns:xlink="%s"' % (SVGNS, XLNS), 1)
    s = re.sub(r'\s+xmlns:ns\d+="[^"]*"', "", s)
    s = num_round(s)
    s = re.sub(r">\s+<", "><", s)
    return s


def preview(out, ids, png):
    """Contact sheet via Chrome headless (cadangan: Playwright)."""
    cells = "".join(
        '<figure><div class="b"><img src="svg/%s.svg"></div><figcaption>%s</figcaption></figure>' % (i, i)
        for i in ids)
    html = ('<!doctype html><meta charset="utf-8"><style>body{margin:0;padding:12px;background:#fff;'
            'font:11px sans-serif;display:flex;flex-wrap:wrap;gap:10px}figure{margin:0;width:150px;text-align:center}'
            '.b{height:150px;display:flex;align-items:center;justify-content:center;background:#f1f5f9}'
            'img{max-width:140px;max-height:140px}</style>' + cells)
    hp = os.path.join(out, "_preview.html")
    open(hp, "w", encoding="utf8").write(html)
    rows = (len(ids) + 7) // 8
    subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
                    "--screenshot=" + png, "--window-size=1320,%d" % (rows * 190 + 40), "file://" + hp],
                   check=True, stderr=subprocess.DEVNULL)
    os.remove(hp)


def finalize_text(s):
    s = num_round(s)
    return re.sub(r">\s+<", "><", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", default="ichiran.pdf")
    ap.add_argument("--work", default=None)
    ap.add_argument("--out", default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument("--fetch", action="store_true")
    ap.add_argument("--only", default=None)
    a = ap.parse_args()
    work = a.work or tempfile.mkdtemp(prefix="rambu-")
    os.makedirs(work, exist_ok=True)
    if a.fetch or not os.path.exists(a.pdf):
        import urllib.request
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        open(a.pdf, "wb").write(urllib.request.urlopen(req, timeout=120).read())
    gray = render_gray(a.pdf, work)
    svgdir = os.path.join(a.out, "svg"); os.makedirs(svgdir, exist_ok=True)
    for sid, (parts, opts) in SPEC.items():
        if a.only and sid != a.only:
            continue
        s = build_sign(sid, parts, opts, gray, a.pdf, work)
        open(os.path.join(svgdir, sid + ".svg"), "w", encoding="utf8").write(s)
        print(sid, len(s))
    mk = ensure_egov(work)
    for mid, fn in MARK_BUILD.items():
        if a.only and mid != a.only:
            continue
        s = finalize_text(fn(mk))
        open(os.path.join(svgdir, mid + ".svg"), "w", encoding="utf8").write(s)
        print(mid, len(s))
    ids = sorted(f[:-4] for f in os.listdir(svgdir) if f.endswith(".svg"))
    try:
        preview(a.out, ids, os.path.join(a.out, "preview.png"))
    except Exception as e:  # pragma: no cover
        print("preview dilewati:", e)


if __name__ == "__main__":
    main()
