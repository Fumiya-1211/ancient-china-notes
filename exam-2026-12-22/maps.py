# -*- coding: utf-8 -*-
"""教科書に入れる地図（SVG）を作る。土台の陸地・湖・川は Natural Earth（パブリックドメイン）。
王朝の範囲・国の位置・道すじは、授業の理解のための「おおよそ」の描き込み（境界は簡略化）。
使い方: from maps import MAPS, render ; render("m1") → SVG 文字列
データ: _geo/ne_50m_land.geojson, ne_50m_lakes.geojson, ne_10m_rivers_lake_centerlines.geojson
"""
import json
import math
import re
from functools import lru_cache
from pathlib import Path

GEO = Path(__file__).resolve().parent / "_geo"

SEA = "#e2ebf1"
LAND = "#fbfbf9"
COAST = "#aab6c1"
RIVER = "#5f93bb"
INK = "#1b1d22"
BRAND = "#1f4e6b"
GREEN = "#2f6b3a"
RUST = "#a3402c"
FILL = {"blue": BRAND, "green": GREEN, "rust": RUST, "grey": "#646b78"}

RIVER_NAMES = {"Yellow", "Huang", "Yangtze", "Tongtian", "Huai", "Wei", "Han", "Fen", "Jialing", "Xiang", "Gan",
               "Min", "Liao", "Xi", "Yalu", "Luo", "Jing", "Yongding", "Hai", "Amu Darya", "Syr Darya", "Tarim",
               "Brahmaputra", "Mekong", "Red", "Yarlung"}


@lru_cache(None)
def load(name):
    return json.loads((GEO / f"{name}.geojson").read_text(encoding="utf-8"))["features"]


def rings(geom):
    t, c = geom["type"], geom["coordinates"]
    if t == "Polygon":
        return [c[0]]
    if t == "MultiPolygon":
        return [p[0] for p in c]
    if t == "LineString":
        return [c]
    if t == "MultiLineString":
        return c
    return []


class Proj:
    def __init__(self, lon0, lon1, lat0, lat1, width):
        self.lon0, self.lon1, self.lat0, self.lat1 = lon0, lon1, lat0, lat1
        self.c = math.cos(math.radians((lat0 + lat1) / 2))
        self.k = width / ((lon1 - lon0) * self.c)
        self.w = width
        self.h = (lat1 - lat0) * self.k

    def __call__(self, lon, lat):
        return (lon - self.lon0) * self.k * self.c, (self.lat1 - lat) * self.k

    def inside(self, ring, pad=2):
        xs = [p[0] for p in ring]
        ys = [p[1] for p in ring]
        return not (max(xs) < self.lon0 - pad or min(xs) > self.lon1 + pad or max(ys) < self.lat0 - pad or min(ys) > self.lat1 + pad)


def path(P, ring, close=True, minstep=0.9):
    pts, last = [], None
    mx, my = P.w * 0.08, P.h * 0.08
    for lon, lat in ring:
        x, y = P(lon, lat)
        x = min(max(x, -mx), P.w + mx)
        y = min(max(y, -my), P.h + my)
        if last and abs(x - last[0]) + abs(y - last[1]) < minstep:
            continue
        pts.append(f"{x:.1f},{y:.1f}")
        last = (x, y)
    if len(pts) < 2:
        return ""
    return "M" + " L".join(pts) + (" Z" if close else "")


def smooth(P, pts, close=False):
    """手で置いた点を、なめらかな線（Catmull-Rom）でつなぐ。"""
    xy = [P(*p) for p in pts]
    if close:
        xy = xy + xy[:3]
    if len(xy) < 3:
        return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    d = [f"M{xy[0][0]:.1f},{xy[0][1]:.1f}"]
    rng = range(0, len(xy) - 1) if not close else range(1, len(xy) - 2)
    if close:
        d = [f"M{xy[1][0]:.1f},{xy[1][1]:.1f}"]
    for i in rng:
        p0 = xy[i - 1] if i > 0 else xy[i]
        p1, p2 = xy[i], xy[i + 1]
        p3 = xy[i + 2] if i + 2 < len(xy) else p2
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}")
    return " ".join(d) + (" Z" if close else "")


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")


def render(key, width=760):
    m = MAPS[key]
    lon0, lon1, lat0, lat1 = m["box"]
    P = Proj(lon0, lon1, lat0, lat1, width)
    W, H = width, P.h
    o = [f'<svg class="map" viewBox="0 0 {W:.0f} {H:.0f}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="{esc(m["title"])}">',
         '<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         f'<path d="M0,0 L10,5 L0,10 z" fill="{RUST}"/></marker>'
         '<marker id="arrb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
         f'<path d="M0,0 L10,5 L0,10 z" fill="{BRAND}"/></marker></defs>',
         f'<rect width="{W:.0f}" height="{H:.0f}" fill="{SEA}"/>']
    # 陸地
    land = [path(P, r) for f in load("ne_50m_land") for r in rings(f["geometry"]) if P.inside(r)]
    land_d = " ".join(x for x in land if x)
    o.append(f'<clipPath id="clip-{key}"><path d="{land_d}"/></clipPath>')
    o.append(f'<path d="{land_d}" fill="{LAND}" stroke="{COAST}" stroke-width="0.7" fill-rule="evenodd"/>')
    # 範囲（王朝・国）＝陸の形で切り抜く
    o.append(f'<g clip-path="url(#clip-{key})">')
    for rg in m.get("regions", []):
        col = FILL[rg.get("color", "blue")]
        if "ellipse" in rg:
            (lon, lat), rx, ry = rg["ellipse"]
            x, y = P(lon, lat)
            o.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx * P.k * P.c:.1f}" ry="{ry * P.k:.1f}" fill="{col}" fill-opacity="{rg.get("op", 0.14)}" stroke="{col}" stroke-opacity=".5" stroke-width="1"{" stroke-dasharray=\"5 4\"" if rg.get("dash") else ""}/>')
        else:
            o.append(f'<path d="{path(P, rg["pts"], minstep=0)}" fill="{col}" fill-opacity="{rg.get("op", 0.13)}" stroke="{col}" stroke-opacity=".55" stroke-width="1.2"{" stroke-dasharray=\"6 4\"" if rg.get("dash") else ""}/>')
    o.append("</g>")
    # 湖と川
    lakes = [path(P, r) for f in load("ne_50m_lakes") for r in rings(f["geometry"]) if P.inside(r, 0)]
    o.append(f'<path d="{" ".join(x for x in lakes if x)}" fill="{SEA}" stroke="{COAST}" stroke-width="0.5"/>')
    wide = (lon1 - lon0) > 30
    for f in load("ne_10m_rivers_lake_centerlines"):
        pr = f["properties"]
        n = pr.get("name_en") or pr.get("name") or ""
        if n not in RIVER_NAMES:
            continue
        sr = pr.get("scalerank") or 9
        if wide and sr > 6:
            continue
        sw = 1.7 if sr <= 3 else 1.0
        for r in rings(f["geometry"]):
            if P.inside(r, 0):
                d = path(P, r, close=False, minstep=1.2)
                if d:
                    o.append(f'<path d="{d}" fill="none" stroke="{RIVER}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>')
    # 線（境界・長城・運河・道すじ）
    for ln in m.get("lines", []):
        kind = ln.get("kind", "route")
        d = smooth(P, ln["pts"])
        if kind == "border":
            o.append(f'<path d="{d}" fill="none" stroke="{FILL[ln.get("color", "blue")]}" stroke-width="2" stroke-dasharray="7 4"/>')
        elif kind == "wall":
            o.append(f'<path d="{d}" fill="none" stroke="#5b4a3a" stroke-width="3.2" stroke-dasharray="1.5 2.2"/>')
        elif kind == "canal":
            o.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="5.5" stroke-linecap="round"/>'
                     f'<path d="{d}" fill="none" stroke="{RUST}" stroke-width="3" stroke-linecap="round"/>')
        else:
            col = RUST if ln.get("color", "rust") == "rust" else BRAND
            mk = "arrb" if col == BRAND else "arr"
            o.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.2" stroke-dasharray="7 4" marker-end="url(#{mk})"/>')
    # 点
    for pt in m.get("points", []):
        x, y = P(*pt["at"])
        if pt.get("cap"):
            o.append(f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" fill="{INK}" stroke="#fff" stroke-width="1.2"/>')
        elif pt.get("battle"):
            o.append(f'<path d="M{x - 4:.1f},{y - 4:.1f} L{x + 4:.1f},{y + 4:.1f} M{x + 4:.1f},{y - 4:.1f} L{x - 4:.1f},{y + 4:.1f}" stroke="{RUST}" stroke-width="2.4"/>')
        else:
            o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6" fill="{INK}" stroke="#fff" stroke-width="1.2"/>')
        dx, dy = pt.get("off", (7, 4))
        anchor = "end" if dx < 0 else ("middle" if dx == 0 else "start")
        o.append(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}" text-anchor="{anchor}" class="pl">{esc(pt["name"])}</text>')
    # 文字（地域名・国名）
    for lb in m.get("labels", []):
        x, y = P(*lb["at"])
        cls = lb.get("cls", "rl")
        o.append(f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="middle" class="{cls}">{esc(lb["text"])}</text>')
    # 凡例
    if m.get("legend"):
        lx, ly = (14, H - 14 - 18 * (len(m["legend"]) - 1)) if m.get("legend_pos", "bl") == "bl" else (W - 190, 22)
        for i, (sym, txt) in enumerate(m["legend"]):
            y = ly + 18 * i
            if sym == "cap":
                o.append(f'<rect x="{lx}" y="{y - 8}" width="8" height="8" fill="{INK}"/>')
            elif sym == "pt":
                o.append(f'<circle cx="{lx + 4}" cy="{y - 4}" r="3.6" fill="{INK}"/>')
            elif sym == "battle":
                o.append(f'<path d="M{lx},{y - 8} L{lx + 8},{y} M{lx + 8},{y - 8} L{lx},{y}" stroke="{RUST}" stroke-width="2.4"/>')
            elif sym == "route":
                o.append(f'<path d="M{lx - 2},{y - 4} L{lx + 14},{y - 4}" stroke="{RUST}" stroke-width="2.2" stroke-dasharray="5 3"/>')
            elif sym == "wall":
                o.append(f'<path d="M{lx - 2},{y - 4} L{lx + 14},{y - 4}" stroke="#5b4a3a" stroke-width="3.2" stroke-dasharray="1.5 2.2"/>')
            elif sym == "canal":
                o.append(f'<path d="M{lx - 2},{y - 4} L{lx + 14},{y - 4}" stroke="{RUST}" stroke-width="3"/>')
            elif sym == "border":
                o.append(f'<path d="M{lx - 2},{y - 4} L{lx + 14},{y - 4}" stroke="{BRAND}" stroke-width="2" stroke-dasharray="5 3"/>')
            elif sym in FILL:
                o.append(f'<rect x="{lx - 2}" y="{y - 10}" width="16" height="11" fill="{FILL[sym]}" fill-opacity=".22" stroke="{FILL[sym]}" stroke-opacity=".6"/>')
            o.append(f'<text x="{lx + 20}" y="{y}" class="lg">{esc(txt)}</text>')
    o.append("</svg>")
    return add_halo("".join(o))


# 文字の白い縁取り。stroke で描くと Chrome の PDF が字を1つずつ図形(Type3)にして重くなる
# （地図9枚で約5MB）ので、白い同じ文字を8方向に少しずらして下に敷く。
HALO = [(-1.3, 0), (1.3, 0), (0, -1.3), (0, 1.3), (-0.95, -0.95), (0.95, -0.95), (-0.95, 0.95), (0.95, 0.95)]
TEXT_RE = re.compile(r'<text x="([-\d.]+)" y="([-\d.]+)"([^>]*?) class="(\w+)">(.*?)</text>')


def add_halo(svg):
    def rep(m):
        x, y, attrs, cls, body = float(m[1]), float(m[2]), m[3], m[4], m[5]
        if cls == "lg":
            return m[0]
        under = "".join(f'<text x="{x + dx:.1f}" y="{y + dy:.1f}"{attrs} class="{cls} halo">{body}</text>' for dx, dy in HALO)
        return under + m[0]
    return TEXT_RE.sub(rep, svg)


SVG_CSS = """
svg.map{display:block;width:100%;height:auto;border-radius:4px}
svg.map text{font-family:"BIZ UDPGothic","Yu Gothic","Hiragino Kaku Gothic ProN",sans-serif}
svg.map text.halo{fill:#fff}
svg.map .pl{font-size:12.5px;fill:#1b1d22;font-weight:700}
svg.map .rl{font-size:15px;fill:#1f4e6b;font-weight:700;letter-spacing:.08em}
svg.map .rl2{font-size:13px;fill:#646b78;letter-spacing:.06em}
svg.map .rv{font-size:12px;fill:#2f6e98;font-weight:700}
svg.map .kg{font-size:20px;fill:#1f4e6b;font-weight:700;letter-spacing:.1em}
svg.map .lg{font-size:11.5px;fill:#3a404c}
"""

# 位置（経度, 緯度）
XIAN = (108.93, 34.27)
LUOYANG = (112.45, 34.62)
ANYANG = (114.35, 36.1)
BEIJING = (116.4, 39.9)
NANJING = (118.78, 32.06)
CHENGDU = (104.07, 30.67)
YANGZHOU = (119.42, 32.39)
HANGZHOU = (120.16, 30.27)
QIN = [(103.9, 35.4), (104.6, 37.6), (106.4, 39.8), (108.5, 41.3), (111.0, 41.4), (114.0, 41.9), (118.0, 42.5), (121.0, 42.2),
       (124.2, 41.6), (126.0, 40.0), (125.0, 36.0), (124.0, 31.0), (123.5, 27.0), (120.5, 22.5), (115.0, 20.5), (110.5, 18.0),
       (108.2, 20.0), (107.6, 21.6), (106.6, 22.6), (105.6, 23.2), (104.4, 24.0), (103.6, 25.6), (103.0, 27.4), (102.4, 29.0),
       (102.0, 30.6), (102.7, 32.4), (103.3, 33.8)]
TANG = [(94.0, 40.6), (98.0, 40.4), (102.0, 39.4), (104.8, 38.9), (106.6, 40.2), (108.5, 41.3), (111.5, 41.6), (115.0, 42.2), (119.0, 42.6),
        (122.5, 42.6), (124.6, 41.4), (126.0, 40.0), (125.0, 36.0), (124.0, 31.0), (123.5, 27.0), (120.5, 22.5), (115.0, 20.5), (110.5, 17.5),
        (108.2, 20.0), (107.6, 21.6), (106.6, 22.6), (105.6, 23.2), (104.4, 24.0), (103.4, 25.4), (102.4, 27.2), (101.8, 29.2),
        (102.0, 31.2), (102.4, 33.0), (101.6, 35.0), (99.5, 37.4), (96.5, 38.8), (93.6, 39.8)]
HAN_HEXI = [(104.6, 37.6), (102.0, 38.9), (99.0, 40.0), (95.5, 40.6), (93.4, 40.4), (93.6, 39.4), (97.0, 38.6), (100.8, 37.0), (103.4, 35.8)]
HAN_KOREA = [(124.2, 41.6), (126.6, 42.3), (128.6, 40.8), (128.0, 39.0), (126.6, 37.6), (124.0, 37.4), (124.2, 39.6)]
HAN_VIET = [(106.6, 22.6), (104.2, 22.8), (104.3, 20.6), (105.4, 18.6), (106.7, 16.8), (108.2, 15.4), (110.0, 15.6), (108.6, 19.6), (107.6, 21.6)]

MAPS = {
    "m1": dict(
        title="中国の地形と、新石器〜殷の主な遺跡", box=(99, 124, 21.5, 42.5),
        caption="北の黄河（粟・麦の畑作）と南の長江（稲作）。文明は一か所でなく各地で育った（多元的）。二里頭は夏の都という説がある。",
        labels=[dict(at=(106.8, 37.6), text="黄土高原", cls="rl2"), dict(at=(111.5, 42.0), text="草原（遊牧民の世界）", cls="rl2"),
                dict(at=(101.4, 35.6), text="チベット高原", cls="rl2"), dict(at=(123.0, 26.0), text="東シナ海", cls="rl2"),
                dict(at=(109.6, 41.25), text="黄河", cls="rv"), dict(at=(114.6, 29.0), text="長江", cls="rv"),
                dict(at=(108.2, 34.75), text="渭水", cls="rv"), dict(at=(116.0, 33.0), text="淮河", cls="rv")],
        points=[dict(at=(109.05, 34.27), name="半坡（仰韶）", off=(-8, 16)), dict(at=(111.8, 34.78), name="仰韶村", off=(-8, -6)),
                dict(at=(112.7, 34.7), name="二里頭", off=(8, 14)), dict(at=ANYANG, name="殷墟（安陽）", off=(8, 4)),
                dict(at=(117.5, 36.7), name="竜山（城子崖）", off=(8, 4)), dict(at=(121.35, 30.0), name="河姆渡", off=(8, 12)),
                dict(at=(120.0, 30.4), name="良渚", off=(-8, -6)), dict(at=(104.2, 31.0), name="三星堆", off=(8, 4))],
    ),
    "m2": dict(
        title="殷・周の都と、春秋時代の大国", box=(103, 123.5, 27.5, 41.5),
        caption="周は西の鎬京から東へ広がり、一族や功臣を諸侯にした（封建）。前771年に犬戎が鎬京を攻め、翌年に都は洛邑へ（東周）。春秋の大国の位置はおおよそ。",
        regions=[dict(ellipse=((107.3, 34.6), 1.8, 1.0), color="grey"), dict(ellipse=((112.2, 37.0), 1.8, 1.6)),
                 dict(ellipse=((118.4, 36.3), 1.9, 1.1)), dict(ellipse=((112.6, 31.3), 3.0, 1.9), color="green"),
                 dict(ellipse=((116.8, 40.0), 1.8, 0.9)), dict(ellipse=((120.0, 31.6), 1.3, 0.8), color="green"),
                 dict(ellipse=((120.4, 29.6), 1.1, 0.6), color="green")],
        labels=[dict(at=(106.6, 35.75), text="秦", cls="kg"), dict(at=(111.7, 38.4), text="晋", cls="kg"), dict(at=(119.6, 37.2), text="斉", cls="kg"),
                dict(at=(112.3, 30.7), text="楚", cls="kg"), dict(at=(117.6, 40.9), text="燕", cls="kg"), dict(at=(121.4, 32.0), text="呉", cls="kg"),
                dict(at=(121.6, 29.3), text="越", cls="kg"), dict(at=(109.6, 41.25), text="黄河", cls="rv"), dict(at=(116.2, 29.8), text="長江", cls="rv")],
        points=[dict(at=XIAN, name="鎬京（西周の都）", cap=True, off=(-8, 18)), dict(at=LUOYANG, name="洛邑（東周の都）", cap=True, off=(-4, -10)),
                dict(at=ANYANG, name="殷墟（殷の都）", cap=True, off=(8, 4)), dict(at=(113.9, 35.3), name="牧野の戦い 前1046", battle=True, off=(8, 14)),
                dict(at=(117.0, 35.6), name="曲阜（魯・孔子）", off=(8, 14)), dict(at=(118.3, 36.85), name="臨淄", off=(8, 4))],
        lines=[dict(pts=[(104.0, 36.6), (106.4, 35.6), (108.5, 34.45)]), dict(pts=[(109.3, 34.0), (110.8, 34.0), (112.1, 34.45)], color="blue")],
        legend=[("cap", "都"), ("battle", "戦い"), ("route", "犬戎の侵入（前771）"), ("blue", "春秋の大国（位置のめやす）")],
    ),
    "m3": dict(
        title="戦国の七雄（前4〜前3世紀ごろ）", box=(102, 124, 26.5, 42.5),
        caption="位置のめやす（境界は簡略化）。西の秦が商鞅の改革で強くなり、前260年の長平の戦いで趙を破って、統一への勝負を決めた。",
        regions=[dict(ellipse=((106.8, 34.9), 3.0, 1.6), color="rust", op=0.18), dict(ellipse=((104.3, 30.6), 1.8, 1.4), color="rust", op=0.12),
                 dict(ellipse=((113.6, 31.0), 4.0, 2.2), color="green"), dict(ellipse=((118.6, 36.4), 1.9, 1.1)),
                 dict(ellipse=((117.2, 40.4), 2.6, 1.0)), dict(ellipse=((113.8, 38.0), 1.6, 1.5)),
                 dict(ellipse=((114.4, 35.0), 1.0, 0.65)), dict(ellipse=((112.7, 34.15), 0.85, 0.55))],
        labels=[dict(at=(106.0, 36.2), text="秦", cls="kg"), dict(at=(104.3, 29.5), text="（巴・蜀）", cls="rl2"), dict(at=(113.8, 30.3), text="楚", cls="kg"),
                dict(at=(119.6, 37.3), text="斉", cls="kg"), dict(at=(118.6, 41.1), text="燕", cls="kg"), dict(at=(113.1, 39.3), text="趙", cls="kg"),
                dict(at=(115.7, 35.1), text="魏", cls="kg"), dict(at=(111.6, 33.4), text="韓", cls="kg"), dict(at=(109.6, 41.25), text="黄河", cls="rv"),
                dict(at=(117.0, 30.0), text="長江", cls="rv")],
        points=[dict(at=(108.7, 34.33), name="咸陽", cap=True, off=(-8, 16)), dict(at=(114.5, 36.6), name="邯鄲", cap=True, off=(8, 4)),
                dict(at=(114.3, 34.8), name="大梁", cap=True, off=(8, 14)), dict(at=(113.7, 34.4), name="新鄭", cap=True, off=(6, 16)),
                dict(at=(118.3, 36.85), name="臨淄", cap=True, off=(8, 4)), dict(at=BEIJING, name="薊", cap=True, off=(8, 4)),
                dict(at=(112.2, 30.35), name="郢", cap=True, off=(8, 4)), dict(at=(112.9, 35.8), name="長平の戦い 前260", battle=True, off=(-8, -8))],
        legend=[("cap", "都"), ("battle", "戦い"), ("rust", "秦")],
    ),
    "m4": dict(
        title="秦と前漢の広がり・長城・シルクロード", box=(62, 132, 17, 47),
        caption="青＝秦（前210ごろ）、緑＝前漢の武帝が広げた地域、破線＝西域都護府（前60〜）。点線は長城、赤い破線は張騫の道（前139〜前126）＝のちのシルクロード。範囲はおおよそ。",
        regions=[dict(pts=QIN, color="blue", op=0.16),
                 dict(pts=HAN_HEXI, color="green", op=0.24),
                 dict(pts=HAN_KOREA, color="green", op=0.24),
                 dict(pts=HAN_VIET, color="green", op=0.24),
                 dict(ellipse=((83.5, 40.2), 8.0, 3.2), color="green", op=0.06, dash=True)],
        lines=[dict(kind="wall", pts=[(93.9, 40.4), (98.5, 40.3), (102.5, 38.9), (105.8, 39.6), (108.5, 40.9), (111.5, 41.3), (115.5, 41.9), (119.5, 42.2), (123.5, 41.6)]),
               dict(pts=[XIAN, (102.6, 37.9), (98.5, 39.7), (94.7, 40.1), (89.2, 42.9), (82.9, 41.7), (76.0, 39.5), (72.2, 40.6), (68.5, 37.4)])],
        labels=[dict(at=(104.0, 44.8), text="匈 奴", cls="kg"), dict(at=(83.5, 38.6), text="西域", cls="rl2"), dict(at=(88.0, 32.5), text="チベット高原", cls="rl2"),
                dict(at=(69.0, 43.4), text="中央アジア", cls="rl2"), dict(at=(112.5, 31.0), text="秦・漢", cls="kg")],
        points=[dict(at=XIAN, name="長安（咸陽）", cap=True, off=(-8, 18)), dict(at=LUOYANG, name="洛陽", cap=True, off=(8, 4)),
                dict(at=(94.66, 40.14), name="敦煌", off=(-4, 18)), dict(at=(125.75, 39.0), name="楽浪郡", off=(8, 14)),
                dict(at=(113.26, 23.13), name="番禺（南越）", off=(8, 12)), dict(at=(72.2, 40.6), name="大宛", off=(-8, -6)),
                dict(at=(68.5, 37.4), name="大月氏", off=(0, 18)), dict(at=(76.0, 39.5), name="カシュガル", off=(-6, 18))],
        legend=[("blue", "秦"), ("green", "前漢が広げた地域"), ("wall", "長城"), ("route", "張騫の道")], legend_pos="bl",
    ),
    "m5a": dict(
        title="三国（3世紀）", box=(100, 124, 21, 41.5), width=372,
        caption="", regions=[],
        lines=[dict(kind="border", pts=[(103.2, 34.0), (105.0, 33.5), (107.4, 33.2), (109.6, 32.8), (110.6, 32.0)]),
               dict(kind="border", pts=[(110.6, 32.0), (112.6, 31.5), (114.6, 31.2), (116.3, 31.7), (118.0, 32.3), (119.6, 32.9), (120.8, 33.3)]),
               dict(kind="border", pts=[(110.6, 32.0), (110.0, 29.6), (109.2, 27.4), (108.0, 25.0), (106.8, 22.6)])],
        labels=[dict(at=(113.0, 37.6), text="魏", cls="kg"), dict(at=(104.0, 27.0), text="蜀", cls="kg"), dict(at=(115.5, 26.5), text="呉", cls="kg")],
        points=[dict(at=LUOYANG, name="洛陽", cap=True, off=(8, 4)), dict(at=CHENGDU, name="成都", cap=True, off=(8, 4)),
                dict(at=NANJING, name="建業", cap=True, off=(8, 4)), dict(at=(113.9, 29.7), name="赤壁 208", battle=True, off=(8, 14))],
    ),
    "m5b": dict(
        title="南北朝（5〜6世紀）", box=(100, 124, 21, 41.5), width=372,
        caption="",
        regions=[],
        lines=[dict(kind="border", color="rust", pts=[(103.4, 33.6), (106.5, 33.2), (109.0, 33.0), (111.5, 32.5), (113.6, 32.3), (116.0, 32.6), (118.0, 32.9), (119.6, 33.4), (120.6, 33.7)])],
        labels=[dict(at=(111.0, 38.2), text="北朝", cls="kg"), dict(at=(111.0, 36.9), text="北魏→東魏・西魏", cls="rl2"),
                dict(at=(111.0, 35.9), text="→北斉・北周", cls="rl2"), dict(at=(113.0, 27.4), text="南朝", cls="kg"),
                dict(at=(113.0, 26.1), text="宋・斉・梁・陳", cls="rl2")],
        points=[dict(at=(113.3, 40.1), name="平城・雲岡", cap=True, off=(8, 4)), dict(at=LUOYANG, name="洛陽・竜門（494〜）", cap=True, off=(8, 14)),
                dict(at=NANJING, name="建康", cap=True, off=(8, 4)), dict(at=(116.8, 32.6), name="淝水 383", battle=True, off=(-8, -8))],
    ),
    "m6": dict(
        title="隋の大運河（605〜610年が中心）", box=(105.5, 127, 27.5, 41.8),
        caption="黄河と長江を結び、豊かな南の米を北へ運んだ。北の涿郡へ向かう永済渠は高句麗遠征の補給路にもなった。運河の道すじはおおよそ。",
        lines=[dict(kind="canal", pts=[XIAN, (110.3, 34.6)]),
               dict(kind="canal", pts=[LUOYANG, (113.7, 34.8), (115.6, 34.4), (117.0, 33.6), (118.5, 33.1), (119.2, 33.5), (119.42, 32.39)]),
               dict(kind="canal", pts=[LUOYANG, (113.9, 35.1), (114.6, 35.8), (115.4, 36.7), (116.0, 37.7), (116.2, 38.7), BEIJING]),
               dict(kind="canal", pts=[(119.45, 32.2), (120.3, 31.6), (120.6, 31.3), (120.3, 30.7), HANGZHOU]),
               dict(pts=[(117.0, 39.9), (120.6, 40.7), (123.6, 40.4)])],
        labels=[dict(at=(113.6, 37.9), text="永済渠", cls="pl"), dict(at=(116.3, 34.9), text="通済渠", cls="pl"), dict(at=(119.9, 33.5), text="山陽瀆", cls="pl"),
                dict(at=(121.6, 30.9), text="江南河", cls="pl"), dict(at=(109.6, 35.2), text="広通渠", cls="pl"), dict(at=(125.4, 39.6), text="高句麗", cls="kg"),
                dict(at=(109.6, 41.25), text="黄河", cls="rv"), dict(at=(115.5, 29.8), text="長江", cls="rv"), dict(at=(115.8, 32.4), text="淮河", cls="rv")],
        points=[dict(at=XIAN, name="大興城（長安）", cap=True, off=(-8, 18)), dict(at=LUOYANG, name="洛陽", cap=True, off=(-8, -8)),
                dict(at=BEIJING, name="涿郡", off=(8, 4)), dict(at=YANGZHOU, name="江都（揚州）", off=(8, 4)), dict(at=HANGZHOU, name="余杭（杭州）", off=(8, 12))],
        legend=[("canal", "大運河"), ("route", "高句麗遠征")],
    ),
    "m7": dict(
        title="唐の最盛期（7〜8世紀）と周りの国々", box=(60, 142, 15, 50),
        caption="青＝唐の本土、破線＝都護府が置かれた地域（ゆるやかな支配・時期で変わる）。新羅・渤海・日本は唐中心の冊封の秩序に入った。範囲はおおよそ。",
        regions=[dict(pts=TANG, color="blue", op=0.18),
                 dict(pts=[(103.4, 35.6), (97, 38.4), (90, 39.2), (80, 36.6), (73.5, 38.4), (74.5, 41.6), (82, 43.6), (90, 45.2), (97, 43.2), (103.5, 39.8)], color="blue", op=0.06, dash=True)],
        labels=[dict(at=(87.5, 32.0), text="吐蕃", cls="kg"), dict(at=(102.0, 47.6), text="突厥 → ウイグル", cls="kg"), dict(at=(129.4, 36.0), text="新羅", cls="rl"),
                dict(at=(137.5, 37.2), text="日本", cls="rl"), dict(at=(129.6, 44.3), text="渤海", cls="rl"), dict(at=(100.5, 24.3), text="南詔", cls="rl"),
                dict(at=(65.5, 33.0), text="アッバース朝", cls="rl"), dict(at=(67.6, 37.4), text="ソグディアナ", cls="rl2"), dict(at=(112.5, 31.0), text="唐", cls="kg")],
        points=[dict(at=XIAN, name="長安", cap=True, off=(-8, 18)), dict(at=LUOYANG, name="洛陽", cap=True, off=(8, 4)),
                dict(at=(82.9, 41.7), name="安西都護府（亀茲）", off=(0, -10)), dict(at=(125.75, 39.0), name="安東都護府", off=(-8, 16)),
                dict(at=(105.8, 21.0), name="安南都護府", off=(-8, 14)), dict(at=(71.4, 42.9), name="タラス 751", battle=True, off=(8, -6)),
                dict(at=(66.96, 39.65), name="サマルカンド", off=(8, 14)), dict(at=(135.8, 34.68), name="平城京", off=(8, 14)),
                dict(at=(91.1, 29.65), name="ラサ", off=(8, 4))],
        legend=[("blue", "唐の本土"), ("border", "都護府の地域（めやす）"), ("battle", "戦い")],
    ),
    "m8": dict(
        title="安史の乱（755〜763年）", box=(102, 121, 28.5, 41.6),
        caption="安禄山は范陽（今の北京あたり）で挙兵し、洛陽・長安を落とした。玄宗は四川の成都へ逃れ、途中の馬嵬で楊貴妃が殺された。",
        lines=[dict(pts=[BEIJING, (115.6, 37.8), (114.4, 35.8), (113.4, 34.9), (112.6, 34.7)]),
               dict(pts=[(112.2, 34.6), (110.5, 34.55), (109.3, 34.3)]),
               dict(color="blue", pts=[(108.7, 34.15), (108.4, 34.25), (107.0, 33.2), (106.0, 32.3), (104.4, 30.9)])],
        labels=[dict(at=(109.6, 41.25), text="黄河", cls="rv"), dict(at=(113.4, 29.6), text="長江", cls="rv")],
        points=[dict(at=BEIJING, name="范陽（挙兵 755）", off=(8, 4)), dict(at=LUOYANG, name="洛陽（755末に陥落）", cap=True, off=(8, 16)),
                dict(at=(110.3, 34.6), name="潼関", off=(0, -10)), dict(at=XIAN, name="長安（756）", cap=True, off=(6, 17)),
                dict(at=(108.45, 34.3), name="馬嵬", off=(-8, 16)), dict(at=CHENGDU, name="成都（玄宗が逃れる）", off=(8, 4))],
        legend=[("route", "安禄山の軍"), ("border", "玄宗の逃げ道")],
    ),
}
