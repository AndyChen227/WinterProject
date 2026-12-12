# -*- coding: utf-8 -*-
"""画笔：配色、文字、卡片、箭头、小车。

仓库里所有插图都是用这里的零件拼出来的，所以它们的颜色、线条、圆角是同一套。
风格：Google 式的简约——白底、大圆角、扁平的浅色块、细线条，颜色只用谷歌那几种；
动画少而顺：小车眨眼、四色小点跳动、一颗小圆点沿着箭头按顺序跑过去。
只用 Python 标准库，不需要安装任何东西。

双语：每张图画两遍。LANG = "zh" 时写 xxx.svg，LANG = "en" 时写 xxx.en.svg，
图里的中文在 en.py 里查英文（没查到的会在 build.py 跑完时列出来）。
"""
import math
import re
from html import escape

LANG = "zh"          # build.py 会把它切成 "en" 再画一遍
MISSING = set()      # 英文版里没找到翻译的中文

# ───────────────────────── 配色（Google / Material） ─────────────────────────
INK = "#202124"      # 主要文字
LINEC = "#5F6368"    # 线条：保存时把 INK 色的描边都换成它，看起来更轻
SUB = "#5F6368"      # 次要文字
FAINT = "#9AA0A6"    # 很淡的文字、虚线
PAPER = "#FFFFFF"    # 图的底色
CREAM = "#F1F3F4"    # 小车的身体
LINE = "#E8EAED"     # 淡边框
SCREEN = "#202124"   # 小车的屏幕
WHEEL = "#3C4043"    # 轮子
WHITE = "#FFFFFF"
BLACK = "#202124"
G_BLUE, G_RED, G_YELLOW, G_GREEN = "#4285F4", "#EA4335", "#FBBC04", "#34A853"
EYE = "#8AB4F8"      # 小车的眼睛

PAL = {
    #          浅底（tonal）     主色             深色（文字）
    "pink":   ("#FCE8E6", "#EA4335", "#C5221F"),   # 谷歌红
    "blue":   ("#E8F0FE", "#4285F4", "#1967D2"),   # 谷歌蓝
    "yellow": ("#FEF7E0", "#FBBC04", "#B06000"),   # 谷歌黄
    "green":  ("#E6F4EA", "#34A853", "#137333"),   # 谷歌绿
    "purple": ("#F3E8FD", "#A142F4", "#8430CE"),
    "orange": ("#FEEFE3", "#FA7B17", "#C26401"),
    "gray":   ("#F1F3F4", "#9AA0A6", "#3C4043"),
    "white":  ("#FFFFFF", "#DADCE0", "#202124"),
}


def bg(c): return PAL[c][0]
def mid(c): return PAL[c][1]
def deep(c): return PAL[c][2]


# 旧图里写死的颜色（原来的粉彩），保存时统一换成谷歌配色
REMAP = {
    "#FFC94D": "#FBBC04", "#8FD0FF": "#4285F4", "#FF9EBB": "#EA4335", "#7FD6A8": "#34A853", "#E8546B": "#EA4335",
    "#F6A06F": "#FA7B17", "#CFC6BF": "#BDC1C6", "#BBA2F2": "#A142F4", "#5B8DEF": "#4285F4", "#A2958C": "#9AA0A6",
    "#8FD8FF": "#8AB4F8", "#FFE07A": "#FDD663", "#C9C9D6": "#BDC1C6", "#D8CCC2": "#DADCE0", "#CFC3B8": "#DADCE0",
    "#FFF4CF": "#FEF7E0", "#FF7B7B": "#EA4335", "#EAD9C8": "#E8EAED", "#E9E6F0": "#E8EAED", "#3B3F58": "#3C4043",
    "#FFFDF8": "#FFFFFF", "#FFE9D2": "#FEEFE3", "#FF7FA6": "#EA4335", "#F0C25B": "#F9AB00", "#E4F3FF": "#E8F0FE",
    "#E3D8CE": "#E8EAED", "#D9D9E3": "#DADCE0", "#4A4A5A": "#3C4043", "#FFF7FA": "#FFFFFF", "#FFE9F0": "#FCE8E6",
    "#FFE3CF": "#FEEFE3", "#F6C9A0": "#FAD2CF", "#F5FAFF": "#F8F9FA", "#F2D3A2": "#FDE293", "#F0E8FF": "#F3E8FD",
    "#E6D3C2": "#E8EAED", "#E56B6F": "#EA4335", "#E4E0DC": "#DADCE0", "#E1F6EA": "#E6F4EA", "#DDF3FF": "#E8F0FE",
    "#DDF3E6": "#E6F4EA", "#D5CAC0": "#DADCE0", "#C9BDB3": "#BDC1C6", "#C3C3D0": "#BDC1C6", "#BFE8D1": "#CEEAD6",
    "#B9B4C8": "#BDC1C6", "#A8740A": "#B06000", "#8A8A99": "#80868B", "#6B6B7E": "#5F6368", "#5B4A42": "#3C4043",
    "#3A7BD5": "#1A73E8", "#34508C": "#174EA6", "#2F9C6A": "#34A853", "#2F7D5B": "#137333", "#1E7B50": "#137333",
}

FONT_ZH = "'PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans CJK SC','Noto Sans SC',sans-serif"
FONT_EN = "'Google Sans','Product Sans','Segoe UI',Roboto,'Helvetica Neue',Arial,'PingFang SC','Microsoft YaHei',sans-serif"
FONT = FONT_ZH
MONO = "'Roboto Mono','SF Mono','Cascadia Code',Consolas,Menlo,'DejaVu Sans Mono',monospace"
_WMAP = {900: 700, 800: 600, 700: 500, 600: 500}     # 谷歌风格的字不那么粗


def _w(weight):
    return _WMAP.get(weight, weight)


def _font():
    return FONT_EN if LANG == "en" else FONT_ZH


# ───────────────────────── 双语 ─────────────────────────
_CJK = re.compile(r"[⺀-鿿＀-￯　-〿]")
_EN = None


def has_cjk(s):
    return bool(_CJK.search(s))


def tr(s):
    """英文版里把中文换成英文；中文版原样返回。"""
    global _EN
    if LANG != "en" or not has_cjk(s):
        return s
    if _EN is None:
        from en import EN
        _EN = EN
    core = s.strip()
    if core in _EN:
        return s[:len(s) - len(s.lstrip())] + _EN[core] + s[len(s.rstrip()):]
    MISSING.add(core)
    return s


# ───────────────────────── 文字 ─────────────────────────
def _raw_w(s, size, weight=500, mono=False):
    w = 0.0
    for ch in s:
        o = ord(ch)
        if mono:
            w += 0.61 if o < 0x2E80 else 1.0
        elif o >= 0x2E80 or ch in "·—…":
            w += 1.0
        elif ch == " ":
            w += 0.30
        elif ch in "il.,:;!|'":
            w += 0.30
        elif ch in "mwMW":
            w += 0.90
        elif ch.isupper():
            w += 0.68
        elif ch.isdigit():
            w += 0.58
        else:
            w += 0.57
    return w * size * (1.05 if weight >= 700 else 1.0)


GROW = 1.35    # 英文最多比中文宽这么多（中文一个字很宽，英文一般放得下），再宽就把字缩小


def _fit(s, size, weight, mono, maxw=None):
    """返回（要画的字, 字号）。英文太长时缩小字号：不超过 maxw（给了的话），也不超过中文宽度的 GROW 倍。"""
    t = tr(s)
    if t is s or t == s:
        return s, size
    zw, ew = _raw_w(s, size, weight, mono), _raw_w(t, size, weight, mono)
    limit = max(zw * GROW, size * 4.2) if maxw is None else maxw    # 很短的词（中文一两个字）一般有地方放
    if ew > limit and ew > 0:
        size = size * max(0.6, limit / ew)
    return t, size


def tw(s, size, weight=500, mono=False, maxw=None):
    """估算一行字有多宽（不同电脑字体略有差别，所以留了余量）。"""
    t, sz = _fit(s, size, weight, mono, maxw)
    return _raw_w(t, sz, weight, mono)


def wrap(s, size, weight=500, maxw=100):
    """英文太长时拆成两行（按空格，尽量拆得一样长）。中文版原样返回一行。"""
    t = tr(s)
    if LANG != "en" or _raw_w(t, size, weight) <= maxw or " " not in t:
        return [s]
    words = t.split(" ")
    best = min(range(1, len(words)), key=lambda k: max(_raw_w(" ".join(words[:k]), size, weight),
                                                       _raw_w(" ".join(words[k:]), size, weight)))
    return [" ".join(words[:best]), " ".join(words[best:])]


def rowsize(texts, size, weight=500, maxw=None):
    """同一排的几段字用同一个字号：取每段缩完以后最小的那个（英文版才会变）。"""
    return min(_fit(t, size, weight, False, maxw)[1] for t in texts)


def T(x, y, s, size=24, weight=500, fill=INK, anchor="start", family=None, opacity=None, extra="", maxw=None):
    t, size = _fit(s, size, weight, family == MONO, maxw)
    fam = family or _font()
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" font-weight="{_w(weight)}" fill="{fill}" '
            f'text-anchor="{anchor}" font-family="{fam}"{op} {extra}>{escape(t)}</text>')


def Tm(x, y, s, size=20, weight=600, fill=INK, anchor="start", **kw):
    """等宽字，用来写文件夹名和代码。"""
    return T(x, y, s, size, weight, fill, anchor, family=MONO, **kw)


def Tout(x, y, s, size=30, weight=800, fill=INK, anchor="middle", halo=WHITE, hw=8):
    """带描边的字（贴纸上的字）。"""
    t, sz = _fit(s, size, weight, False)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz:.1f}" font-weight="{_w(weight)}" fill="{halo}" stroke="{halo}" '
            f'stroke-width="{hw}" stroke-linejoin="round" text-anchor="{anchor}" font-family="{_font()}">{escape(t)}</text>'
            + T(x, y, s, size, weight, fill, anchor))


def Tspans(x, y, parts, size, weight=800, anchor="start", maxw=None):
    """一行字里有几种颜色。parts = [(文字, 颜色), ...]"""
    zh = "".join(t for t, _ in parts)
    en = "".join(tr(t) for t, _ in parts)
    if LANG == "en" and en != zh:
        zw, ew = _raw_w(zh, size, weight), _raw_w(en, size, weight)
        limit = zw * GROW if maxw is None else maxw
        if ew > limit:
            size = size * max(0.6, limit / ew)
    inner = "".join(f'<tspan fill="{c}">{escape(tr(t))}</tspan>' for t, c in parts)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" font-weight="{_w(weight)}" text-anchor="{anchor}" '
            f'font-family="{_font()}" xml:space="preserve">{inner}</text>')


# ───────────────────────── 基本形状 ─────────────────────────
def rect(x, y, w, h, rx=0, fill="none", stroke=None, sw=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st} {extra}/>'


def circle(cx, cy, r, fill="none", stroke=None, sw=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}"{st} {extra}/>'


def ellipse(cx, cy, rx, ry, fill="none", stroke=None, sw=0, extra=""):
    st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}"{st} {extra}/>'


def path(d, fill="none", stroke=INK, sw=3, extra="", cap="round", join="round"):
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linecap="{cap}" stroke-linejoin="{join}"' if stroke else ""
    return f'<path d="{d}" fill="{fill}"{st} {extra}/>'


def line(x1, y1, x2, y2, stroke=INK, sw=3, dash=None, extra=""):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linecap="round"{da} {extra}/>')


def g(body, transform="", extra=""):
    tr_ = f' transform="{transform}"' if transform else ""
    return f"<g{tr_} {extra}>{body}</g>"


def chamfer(x, y, w, h, c):
    """圆角矩形的路径（名字是上一版留下的；现在四个角是圆的）。"""
    r = max(0, min(c, w / 2, h / 2))
    return (f"M {x + r:.1f} {y:.1f} H {x + w - r:.1f} A {r:.1f} {r:.1f} 0 0 1 {x + w:.1f} {y + r:.1f} V {y + h - r:.1f} "
            f"A {r:.1f} {r:.1f} 0 0 1 {x + w - r:.1f} {y + h:.1f} H {x + r:.1f} A {r:.1f} {r:.1f} 0 0 1 {x:.1f} {y + h - r:.1f} "
            f"V {y + r:.1f} A {r:.1f} {r:.1f} 0 0 1 {x + r:.1f} {y:.1f} Z")


def card(x, y, w, h, color="pink", rx=22, sw=2, shadow=6, fill=None, stroke=None, dash=None):
    """卡片：浅色块 + 大圆角，没有粗边框；白卡片加一条很淡的边。"""
    r = max(rx, 18)
    if dash:
        return rect(x, y, w, h, r, fill or bg(color), mid(color), 1.8, extra=f'stroke-dasharray="{dash}"')
    st = LINE if color in ("white", "gray") and not fill else None
    return rect(x, y, w, h, r, fill or bg(color), st, 1.5 if st else 0)


def pill(cx, cy, label, color="pink", size=20, padx=18, h=None, weight=700, solid=False, mono=False, w=None):
    """胶囊标签，(cx, cy) 是中心。"""
    h = h or size * 1.9
    w = w or tw(label, size, weight, mono) + padx * 2
    fill = mid(color) if solid else bg(color)
    txt = WHITE if solid and color not in ("yellow", "white") else deep(color)
    fam = MONO if mono else None
    return (rect(cx - w / 2, cy - h / 2, w, h, h / 2, fill)
            + T(cx, cy + size * 0.36, label, size, weight, txt, "middle", family=fam))


def badge(cx, cy, r, label, color="pink", size=None, solid=True):
    """圆形编号。"""
    size = size or r * 0.95
    fill = mid(color) if solid else bg(color)
    return circle(cx, cy, r, fill) + T(cx, cy + size * 0.36, label, size, 800, WHITE if solid else deep(color), "middle")


def sparkle(cx, cy, r, fill="#FBBC04", extra=""):
    """点缀：一颗小圆点（谷歌风格不用星星闪光）。"""
    return circle(cx, cy, max(2.5, r * 0.38), fill, extra=extra + ' opacity="0.9"')


def heart(cx, cy, s, fill="#EA4335", stroke=None, sw=0):
    d = (f"M {cx} {cy + 0.95 * s} C {cx - 1.7 * s} {cy - 0.15 * s}, {cx - 0.75 * s} {cy - 1.35 * s}, {cx} {cy - 0.42 * s} "
         f"C {cx + 0.75 * s} {cy - 1.35 * s}, {cx + 1.7 * s} {cy - 0.15 * s}, {cx} {cy + 0.95 * s} Z")
    return path(d, fill, stroke, sw)


def star(cx, cy, r, fill="#FBBC04", stroke=None, sw=0, inner=0.46, rot=-90):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 36)
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{fill}" stroke-linejoin="round"/>'


def gdots(cx, cy, r=7, gap=22, bounce=True):
    """谷歌四色小点（蓝红黄绿），一个接一个轻轻跳。"""
    o = ""
    for i, c in enumerate((G_BLUE, G_RED, G_YELLOW, G_GREEN)):
        x = cx + (i - 1.5) * gap
        cls = f'class="hop" style="animation-delay:{i * 0.14:.2f}s"' if bounce else ""
        o += circle(x, cy, r, c, extra=cls)
    return o


def _head(x, y, ang, size, color):
    a1, a2 = ang + math.radians(145), ang - math.radians(145)
    k = size * 0.85
    p1 = (x + k * math.cos(a1), y + k * math.sin(a1))
    p2 = (x + k * math.cos(a2), y + k * math.sin(a2))
    return (f'<path d="M {p1[0]:.1f} {p1[1]:.1f} L {x:.1f} {y:.1f} L {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="{max(2.2, size * 0.22):.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


_FLOW = [0]          # 箭头计数：每张图里的小圆点按画箭头的顺序依次出发


def _dot_color(color):
    return G_BLUE if color in (INK, SUB, FAINT, LINEC) else color


def _traveler(d, color):
    """一颗小圆点沿着路径 d 从头跑到尾：慢起、快走、慢停（Material 的标准缓动），跑完淡出。"""
    i = _FLOW[0]
    _FLOW[0] += 1
    begin = f"{(i % 6) * 0.45:.2f}s"
    return (f'<circle r="5" fill="{_dot_color(color)}" opacity="0">'
            f'<animateMotion dur="2.7s" begin="{begin}" repeatCount="indefinite" path="{d}" '
            f'keyPoints="0;1;1" keyTimes="0;0.6;1" calcMode="spline" keySplines="0.2 0 0 1;0 0 1 1"/>'
            f'<animate attributeName="opacity" dur="2.7s" begin="{begin}" repeatCount="indefinite" '
            f'values="0;1;1;0;0" keyTimes="0;0.08;0.5;0.62;1"/></circle>')


def arrow(x1, y1, x2, y2, color=INK, sw=4, head=13, dash=None, both=False):
    """直线箭头：一条细线，上面有一颗小圆点顺着方向跑（像消息在传）。"""
    c = "#BDC1C6" if color in (INK, SUB, FAINT) else color
    out = line(x1, y1, x2, y2, c, max(2, sw * 0.6), "1 8" if dash else None)
    out += _head(x2, y2, math.atan2(y2 - y1, x2 - x1), head, c)
    if both:
        out += _head(x1, y1, math.atan2(y1 - y2, x1 - x2), head, c)
    if math.hypot(x2 - x1, y2 - y1) > 24:
        out += _traveler(f"M {x1:.1f} {y1:.1f} L {x2:.1f} {y2:.1f}", color)
    return out


def carrow(x1, y1, cx, cy, x2, y2, color=INK, sw=4, head=13, dash=None):
    """弯箭头（二次曲线），(cx, cy) 是把线拉弯的那个点。"""
    c = "#BDC1C6" if color in (INK, SUB, FAINT) else color
    d = f"M {x1:.1f} {y1:.1f} Q {cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}"
    da = ' stroke-dasharray="1 8"' if dash else ""
    out = (f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{max(2, sw * 0.6):.1f}" stroke-linecap="round"{da}/>')
    out += _head(x2, y2, math.atan2(y2 - cy, x2 - cx), head, c)
    return out + _traveler(d, color)


def bubble(x, y, w, h, text, size=22, tail="bl", fill=WHITE, weight=700, color=INK):
    """对话气泡：白色圆角块 + 淡淡的影子，尾巴是一个小圆角。"""
    out = '<g filter="url(#ds)">'
    if tail == "bl":
        out += path(f"M {x + 18} {y + h - 10} L {x + 12} {y + h + 16} L {x + 42} {y + h - 4} Z", fill, None)
    elif tail == "br":
        out += path(f"M {x + w - 18} {y + h - 10} L {x + w - 12} {y + h + 16} L {x + w - 42} {y + h - 4} Z", fill, None)
    out += rect(x, y, w, h, h / 2, fill) + "</g>"
    out += T(x + w / 2, y + h / 2 + size * 0.36, text, size, weight, color, "middle")
    return out


# ───────────────────────── 小车 ─────────────────────────
# 小车画在 240×240 的格子里，屏幕中心 (120, 96)。外形很简单：
# 圆角方头 + 黑色屏幕（眼睛是两块浅蓝的圆角条）+ 一根天线 + 圆角车身（身上四颗谷歌色的小灯）+ 两个轮子。
TEAR = "#8AB4F8"


def _eye(cx, cy=92):
    return rect(cx - 9, cy - 15, 18, 30, 9, EYE)


def _mouth_line(): return path("M110 120 q10 6 20 0", "none", EYE, 3.5)
def _mouth_open(): return path("M108 115 h24 q0 14 -12 14 q-12 0 -12 -14 Z", EYE, None)
def _mouth_flat(): return path("M111 121 h18", "none", EYE, 3.5)
def _mouth_o(): return circle(120, 121, 5, "none", EYE, 3)
def _mouth_wavy(): return path("M106 122 q3.5 -5 7 0 t7 0 t7 0 t7 0", "none", EYE, 3)
def _arc_up(cx, cy=96): return path(f"M{cx - 12} {cy + 3} q12 -16 24 0", "none", EYE, 5)
def _bar(cx, cy=94): return path(f"M{cx - 11} {cy} h22", "none", EYE, 5)


def _spiral(cx, cy=93):
    return path(f"M{cx} {cy} a3 3 0 0 1 6 0 a6 6 0 0 1 -12 0 a9 9 0 0 1 18 0 a12 12 0 0 1 -24 0", "none", EYE, 3, extra='class="spin"')


FACES = {
    "happy": lambda: _eye(96) + _eye(144) + _mouth_line(),
    "wink": lambda: _eye(96) + path("M154 84 l-14 8 l14 8", "none", EYE, 4.5) + _mouth_line(),
    "love": lambda: heart(96, 93, 11, G_RED) + heart(144, 93, 11, G_RED) + _mouth_line(),
    "star": lambda: star(96, 92, 15, G_YELLOW) + star(144, 92, 15, G_YELLOW) + _mouth_open(),
    "joy": lambda: _arc_up(96) + _arc_up(144) + _mouth_open(),
    "think": lambda: rect(93, 78, 16, 24, 8, EYE) + rect(141, 78, 16, 24, 8, EYE) + _mouth_flat(),
    "sleepy": lambda: _bar(96, 96) + _bar(144, 96) + _mouth_o(),
    "dizzy": lambda: _spiral(93) + _spiral(141) + _mouth_wavy(),
    "shock": lambda: (circle(96, 92, 14, "none", EYE, 4) + circle(144, 92, 14, "none", EYE, 4) + _mouth_o()),
    "fire": lambda: (_eye(96, 96) + _eye(144, 96) + path("M82 74 l26 8", "none", EYE, 5) + path("M158 74 l-26 8", "none", EYE, 5)
                     + _mouth_flat()),
    "money": lambda: (T(96, 102, "$", 30, 800, G_YELLOW, "middle") + T(144, 102, "$", 30, 800, G_YELLOW, "middle") + _mouth_open()),
    "cry": lambda: (_bar(96, 88) + _bar(144, 88) + rect(91, 98, 8, 22, 4, TEAR) + rect(141, 98, 8, 22, 4, TEAR) + _mouth_wavy()),
    "cool": lambda: (rect(76, 80, 88, 26, 13, "#000000", EYE, 2.5) + path("M88 88 h14", "none", EYE, 3) + _mouth_line()),
    "glasses": lambda: (_eye(96) + _eye(144) + circle(96, 92, 21, "none", G_YELLOW, 3.5) + circle(144, 92, 21, "none", G_YELLOW, 3.5)
                        + path("M117 92 h6", "none", G_YELLOW, 3.5) + _mouth_line()),
    "focus": lambda: (rect(87, 92, 18, 16, 8, EYE) + rect(135, 92, 18, 16, 8, EYE) + path("M84 86 h24 M132 86 h24", "none", EYE, 4)
                      + _mouth_flat()),
}


BLINKERS = {"happy", "think", "fire", "glasses", "focus"}   # 会眨眼的表情
LOOKERS = {"happy", "glasses"}                               # 会左右看看的表情


def _car_shapes(fill_body=CREAM, stroke="#DADCE0", sw=3, sil=False):
    """小车的外形。sil=True 时只画剪影（给贴纸做白边用）。"""
    wf = stroke if sil else WHEEL
    bf = stroke if sil else fill_body
    o = ""
    o += rect(30, 170, 30, 52, 15, wf) + rect(180, 170, 30, 52, 15, wf)
    if not sil:
        o += circle(45, 196, 6, "#80868B") + circle(195, 196, 6, "#80868B")
    o += rect(48, 152, 144, 66, 26, bf, None if sil else stroke, 0 if sil else sw)
    if not sil:
        for i, c in enumerate((G_BLUE, G_RED, G_YELLOW, G_GREEN)):
            o += circle(93 + i * 18, 186, 5.5, c)
    o += rect(110, 140, 20, 16, 4, bf)
    o += line(120, 34, 120, 12, "#9AA0A6" if not sil else stroke, 4 if not sil else 12)
    o += circle(120, 10, 7 if not sil else 12, G_BLUE if not sil else stroke, extra='class="ant"' if not sil else "")
    o += rect(52, 32, 136, 124, 34, bf, None if sil else stroke, 0 if sil else sw)
    return o


def mascot(x, y, s=1.0, face="happy", rot=0, shadow=True, cls="", halo=0, pivot=(120, 150), blink=4.6):
    """画一台小车。(x, y) 是 240×240 格子的左上角，s 是缩放，face 是表情名。
    halo>0 时在外面加一圈白边（贴纸效果）。"""
    o = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" {cls}>'
    if shadow:
        o += ellipse(120, 228, 80, 7, "#000000", extra='opacity="0.08"')
    o += f'<g transform="rotate({rot} {pivot[0]} {pivot[1]})">'
    if halo:
        o += g(_car_shapes(stroke=WHITE, sw=halo, sil=True), extra='filter="url(#ds)"')
    o += _car_shapes()
    o += rect(66, 50, 108, 90, 24, SCREEN)
    look = ' class="look"' if face in LOOKERS else ""
    if blink and face in BLINKERS:
        o += f'<g{look}><g class="face" style="animation-duration:{blink}s">{FACES[face]()}</g></g>'
    else:
        o += f"<g{look}>{FACES[face]()}</g>"
    o += "</g></g>"
    return o


def mini_face(cx, cy, r, face="happy", blink=False):
    """只画一个头（屏幕 + 表情），做小图标用。blink=True 时会眨眼。"""
    s = r / 66.0
    o = f'<g transform="translate({cx - 120 * s:.1f} {cy - 96 * s:.1f}) scale({s:.3f})">'
    o += line(120, 34, 120, 14, "#9AA0A6", 5) + circle(120, 12, 8, G_BLUE)
    o += rect(52, 32, 136, 124, 34, CREAM, "#DADCE0", 4) + rect(66, 50, 108, 90, 24, SCREEN)
    o += f'<g class="face">{FACES[face]()}</g>' if blink else FACES[face]()
    return o + "</g>"


# ───────────────────────── 画布 ─────────────────────────
DEFS = """
<linearGradient id="gsoft" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E8F0FE"/></linearGradient>
<linearGradient id="gwarm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#FEF7E0"/></linearGradient>
<filter id="ds" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="1.5" stdDeviation="2" flood-color="#3C4043" flood-opacity="0.18"/><feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#3C4043" flood-opacity="0.10"/></filter>
<filter id="cut" x="-12%" y="-12%" width="124%" height="128%" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="6" result="fat"/><feGaussianBlur in="fat" stdDeviation="2.4" result="soft"/><feComponentTransfer in="soft" result="edge"><feFuncA type="linear" slope="9" intercept="-3.4"/></feComponentTransfer><feFlood flood-color="#FFFFFF" result="white"/><feComposite in="white" in2="edge" operator="in" result="outline"/><feDropShadow in="outline" dx="0" dy="2" stdDeviation="3" flood-color="#3C4043" flood-opacity="0.22" result="cutout"/><feMerge><feMergeNode in="cutout"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
"""

# 动画只用 Material 的缓动曲线：standard (0.2,0,0,1)，进出都顺
ANIM = """
@keyframes blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.1)}}
@keyframes look{0%,40%,100%{transform:translateX(0)}48%,58%{transform:translateX(-6px)}66%,76%{transform:translateX(6px)}84%{transform:translateX(0)}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}
@keyframes hop{0%,60%,100%{transform:translateY(0)}20%{transform:translateY(-9px)}40%{transform:translateY(0)}}
@keyframes ant{0%,22%{fill:#4285F4}25%,47%{fill:#EA4335}50%,72%{fill:#FBBC04}75%,97%{fill:#34A853}100%{fill:#4285F4}}
@keyframes ripple{0%{transform:scale(.9);opacity:.55}100%{transform:scale(2.1);opacity:0}}
@keyframes twinkle{0%,100%{opacity:1}50%{opacity:.35}}
@keyframes roll{to{stroke-dashoffset:-56}}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
@keyframes rise{0%{transform:translateY(4px);opacity:.4}55%{opacity:1}100%{transform:translateY(-5px);opacity:.4}}
@keyframes sway{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}
@keyframes eq{0%,100%{transform:scaleY(.3)}50%{transform:scaleY(1)}}
.face{transform-box:fill-box;transform-origin:center;animation:blink 4.6s cubic-bezier(.2,0,0,1) infinite}
.look{animation:look 9s cubic-bezier(.2,0,0,1) infinite}
.bob{animation:bob 4s cubic-bezier(.45,0,.55,1) infinite}
.hop{animation:hop 1.6s cubic-bezier(.2,0,0,1) infinite}
.ant{animation:ant 8s steps(1) infinite}
.ping{transform-box:fill-box;transform-origin:center;animation:ripple 2s cubic-bezier(.2,0,0,1) infinite}
.tw1{animation:twinkle 2.8s ease-in-out infinite}.tw2{animation:twinkle 3.4s ease-in-out .8s infinite}
.roll{animation:roll 1.6s linear infinite}
.spin{transform-box:fill-box;transform-origin:center;animation:spin 2.4s linear infinite}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 2s cubic-bezier(.2,0,0,1) infinite}
.rise{animation:rise 2.8s ease-in-out infinite}
.sway{transform-box:fill-box;transform-origin:50% 100%;animation:sway 3s cubic-bezier(.45,0,.55,1) infinite}
.eq{transform-box:fill-box;transform-origin:50% 100%;animation:eq 1s cubic-bezier(.2,0,0,1) infinite}
.flow,.glint,.glowpulse,.scan,.sweep,.led1,.led2{animation:none}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def frame(w, h, body, back="paper", rx=24, animate=True, title=""):
    """把内容装进一张图里。back：paper 白底 / soft 白到浅蓝 / warm 白到浅黄 / none 透明。"""
    _FLOW[0] = 0
    o = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
         f'<title>{escape(tr(title))}</title><defs>{DEFS}</defs><style>{ANIM}</style>')
    if back == "paper":
        o += rect(1, 1, w - 2, h - 2, rx, PAPER, LINE, 2)
    elif back == "soft":
        o += rect(1, 1, w - 2, h - 2, rx, "url(#gsoft)", LINE, 2)
    elif back == "warm":
        o += rect(1, 1, w - 2, h - 2, rx, "url(#gwarm)", LINE, 2)
    return o + body + "</svg>"


_HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")
_SW = re.compile(r'stroke-width="([0-9.]+)"')


def save(path_, svg):
    import os
    svg = _HEX.sub(lambda m: REMAP.get(m.group(0).upper(), m.group(0)), svg)
    svg = svg.replace(f'stroke="{INK}"', f'stroke="{LINEC}"')                       # 描边比文字浅一点
    svg = _SW.sub(lambda m: f'stroke-width="{float(m.group(1)) * 0.72:.1f}"', svg)   # 线条整体细一点
    if LANG == "en":
        path_ = path_[:-4] + ".en.svg"
    os.makedirs(os.path.dirname(path_), exist_ok=True)
    with open(path_, "w", encoding="utf-8") as f:
        f.write(svg)
    return path_
