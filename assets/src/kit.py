# -*- coding: utf-8 -*-
"""画笔：配色、文字、卡片、箭头、小车。

仓库里所有插图都是用这里的零件拼出来的，所以它们的颜色、线条、圆角是同一套。
风格：深色底 + 霓虹线条 + 切角卡片，像机甲的仪表盘；每张图都带一点动画。
只用 Python 标准库，不需要安装任何东西。

双语：每张图画两遍。LANG = "zh" 时写 xxx.svg，LANG = "en" 时写 xxx.en.svg，
图里的中文在 en.py 里查英文（没查到的会在 build.py 跑完时列出来）。
"""
import math
import re
from html import escape

LANG = "zh"          # build.py 会把它切成 "en" 再画一遍
MISSING = set()      # 英文版里没找到翻译的中文

# ───────────────────────── 配色 ─────────────────────────
INK = "#E2E8F0"      # 线条和主要文字（亮灰白）
SUB = "#94A3B8"      # 次要文字
FAINT = "#475569"    # 很淡的文字、虚线
PAPER = "#0B1120"    # 图的底色（深夜蓝）
CREAM = "#1E293B"    # 小车的装甲（枪灰）
LINE = "#1E2A3D"     # 淡边框、网格
SCREEN = "#04060C"   # 小车的面罩
WHEEL = "#0F172A"    # 轮子
WHITE = "#0F1629"    # 「底板」：图标圆、气泡、卡片里的小格子（原来是白的，深色风格里换成深板）
BLACK = "#04060C"
NEON = "#22D3EE"     # 主霓虹色（青）
EYE = "#5EEAFF"      # 小车眼睛

PAL = {
    #          底色（深）       霓虹             亮字
    "pink":   ("#2A0E1A", "#FF3B6B", "#FF8FAB"),   # 赛车红
    "blue":   ("#082033", "#22D3EE", "#7DEBFF"),   # 电光青
    "yellow": ("#271D06", "#FBBF24", "#FCD96B"),   # 琥珀
    "green":  ("#06231A", "#34D399", "#86F0C4"),   # 荧光绿
    "purple": ("#1B1235", "#A78BFA", "#CDBEFF"),   # 电紫
    "orange": ("#2A1407", "#FB923C", "#FFC08A"),   # 橙
    "gray":   ("#141B28", "#64748B", "#CBD5E1"),   # 钢灰
    "white":  ("#0F1629", "#334155", "#E2E8F0"),
}


def bg(c): return PAL[c][0]
def mid(c): return PAL[c][1]
def deep(c): return PAL[c][2]


# 旧图里写死的浅色，统一在保存时换成深色风格里的对应颜色
REMAP = {
    "#FFC94D": "#FBBF24", "#8FD0FF": "#22D3EE", "#FF9EBB": "#FF3B6B", "#7FD6A8": "#34D399", "#E8546B": "#F43F5E",
    "#F6A06F": "#FB923C", "#CFC6BF": "#475569", "#BBA2F2": "#A78BFA", "#5B8DEF": "#3B82F6", "#A2958C": "#64748B",
    "#8FD8FF": "#22D3EE", "#FFE07A": "#FCD34D", "#C9C9D6": "#64748B", "#D8CCC2": "#334155", "#CFC3B8": "#334155",
    "#FFF4CF": "#271D06", "#FF7B7B": "#F43F5E", "#EAD9C8": "#1E293B", "#E9E6F0": "#1E293B", "#3B3F58": "#1E293B",
    "#FFFDF8": "#0F1629", "#FFE9D2": "#3B2A1A", "#FF7FA6": "#FF3B6B", "#F0C25B": "#F59E0B", "#E4F3FF": "#082033",
    "#E3D8CE": "#1E293B", "#D9D9E3": "#94A3B8", "#4A4A5A": "#0F172A", "#FFF7FA": "#1A0F18", "#FFE9F0": "#2A0E1A",
    "#FFE3CF": "#2A1407", "#F6C9A0": "#7C4A21", "#F5FAFF": "#0A1424", "#F2D3A2": "#8B5E34", "#F0E8FF": "#1B1235",
    "#E6D3C2": "#1E293B", "#E56B6F": "#F43F5E", "#E4E0DC": "#94A3B8", "#E1F6EA": "#06231A", "#DDF3FF": "#082033",
    "#DDF3E6": "#06231A", "#D5CAC0": "#334155", "#C9BDB3": "#475569", "#C3C3D0": "#64748B", "#BFE8D1": "#065F46",
    "#B9B4C8": "#64748B", "#A8740A": "#FCD96B", "#8A8A99": "#94A3B8", "#6B6B7E": "#94A3B8", "#5B4A42": "#94A3B8",
    "#3A7BD5": "#3B82F6", "#34508C": "#93C5FD", "#2F9C6A": "#34D399", "#2F7D5B": "#86F0C4", "#1E7B50": "#86F0C4",
}

FONT_ZH = "'PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans CJK SC','Noto Sans SC',sans-serif"
FONT_EN = "'Segoe UI','Inter','Helvetica Neue',Arial,'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif"
FONT = FONT_ZH
MONO = "'SF Mono','Cascadia Code',Consolas,Menlo,'DejaVu Sans Mono',monospace"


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
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" font-family="{fam}"{op} {extra}>{escape(t)}</text>')


def Tm(x, y, s, size=20, weight=600, fill=INK, anchor="start", **kw):
    """等宽字，用来写文件夹名和代码。"""
    return T(x, y, s, size, weight, fill, anchor, family=MONO, **kw)


def Tout(x, y, s, size=30, weight=800, fill=INK, anchor="middle", halo=BLACK, hw=8):
    """带描边的字（贴纸上的字）。"""
    t, sz = _fit(s, size, weight, False)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{sz:.1f}" font-weight="{weight}" fill="{halo}" stroke="{halo}" '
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
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size:.1f}" font-weight="{weight}" text-anchor="{anchor}" '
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
    """切角矩形的路径：四个角各切掉 c。"""
    c = max(0, min(c, w / 2, h / 2))
    return (f"M {x + c:.1f} {y:.1f} H {x + w - c:.1f} L {x + w:.1f} {y + c:.1f} V {y + h - c:.1f} "
            f"L {x + w - c:.1f} {y + h:.1f} H {x + c:.1f} L {x:.1f} {y + h - c:.1f} V {y + c:.1f} Z")


def card(x, y, w, h, color="pink", rx=22, sw=2.5, shadow=6, fill=None, stroke=None, dash=None):
    """切角卡片：深色底、霓虹边，左上角一条亮色「标签」，像仪表盘上的一块面板。"""
    c = min(16, rx * 0.7, h / 3)
    out = ""
    if shadow:
        out += path(chamfer(x + 4, y + shadow, w, h, c), BLACK, None, extra='opacity="0.55"')
    da = f'stroke-dasharray="{dash}"' if dash else ""
    st = stroke if stroke not in (None, INK) else mid(color)
    out += path(chamfer(x, y, w, h, c), fill or bg(color), st, sw, extra=da)
    if not dash:
        L = min(64, w * 0.28)
        out += path(f"M {x + c + 6:.1f} {y:.1f} h {L:.1f}", "none", mid(color), 5, cap="butt", extra='filter="url(#glow)"')
    return out


def pill(cx, cy, label, color="pink", size=20, padx=18, h=None, weight=700, solid=False, mono=False, w=None):
    """标签，(cx, cy) 是中心。"""
    h = h or size * 1.9
    w = w or tw(label, size, weight, mono) + padx * 2
    fill = mid(color) if solid else bg(color)
    txt = BLACK if solid else deep(color)
    fam = MONO if mono else None
    return (path(chamfer(cx - w / 2, cy - h / 2, w, h, h * 0.28), fill, mid(color), 2)
            + T(cx, cy + size * 0.36, label, size, weight, txt, "middle", family=fam))


def badge(cx, cy, r, label, color="pink", size=None, solid=True):
    """编号（六边形）。"""
    size = size or r * 0.95
    fill = mid(color) if solid else bg(color)
    pts = " ".join(f"{cx + r * 1.08 * math.cos(math.radians(30 + 60 * i)):.1f},{cy + r * 1.08 * math.sin(math.radians(30 + 60 * i)):.1f}"
                   for i in range(6))
    return (f'<polygon points="{pts}" fill="{fill}" stroke="{mid(color)}" stroke-width="2.5"/>'
            + T(cx, cy + size * 0.36, label, size, 800, BLACK if solid else deep(color), "middle"))


def sparkle(cx, cy, r, fill="#FBBF24", extra=""):
    """亮点：一个十字准星 + 中间一颗小菱形。"""
    k = r * 0.32
    return (f'<g {extra}><path d="M {cx - r:.1f} {cy:.1f} H {cx + r:.1f} M {cx:.1f} {cy - r:.1f} V {cy + r:.1f}" '
            f'stroke="{fill}" stroke-width="{max(1.6, r * 0.16):.1f}" stroke-linecap="round" opacity="0.75"/>'
            f'<path d="M {cx} {cy - k:.1f} L {cx + k:.1f} {cy} L {cx} {cy + k:.1f} L {cx - k:.1f} {cy} Z" fill="{fill}"/></g>')


def heart(cx, cy, s, fill="#FF3B6B", stroke=None, sw=0):
    d = (f"M {cx} {cy + 0.95 * s} C {cx - 1.7 * s} {cy - 0.15 * s}, {cx - 0.75 * s} {cy - 1.35 * s}, {cx} {cy - 0.42 * s} "
         f"C {cx + 0.75 * s} {cy - 1.35 * s}, {cx + 1.7 * s} {cy - 0.15 * s}, {cx} {cy + 0.95 * s} Z")
    return path(d, fill, stroke, sw)


def star(cx, cy, r, fill="#FBBF24", stroke=None, sw=0, inner=0.46, rot=-90):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 36)
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"{st}/>'


def _head(x, y, ang, size, color):
    a1, a2 = ang + math.radians(150), ang - math.radians(150)
    p1 = (x + size * math.cos(a1), y + size * math.sin(a1))
    p2 = (x + size * math.cos(a2), y + size * math.sin(a2))
    return (f'<path d="M {p1[0]:.1f} {p1[1]:.1f} L {x:.1f} {y:.1f} L {p2[0]:.1f} {p2[1]:.1f} Z" fill="{color}" stroke="{color}" '
            f'stroke-width="{max(2, size * 0.16):.1f}" stroke-linejoin="round"/>')


def _flow_color(color):
    return EYE if color in (INK, SUB, FAINT) else color


def arrow(x1, y1, x2, y2, color=INK, sw=4, head=13, dash=None, both=False):
    """直线箭头：底下一条暗线，上面一串亮点顺着箭头方向流动（像数据在传）。"""
    ang = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - head * 0.55 * math.cos(ang), y2 - head * 0.55 * math.sin(ang)
    sx, sy = (x1 + head * 0.55 * math.cos(ang), y1 + head * 0.55 * math.sin(ang)) if both else (x1, y1)
    fc = _flow_color(color)
    out = line(sx, sy, hx, hy, color, sw * 0.9, extra='opacity="0.35"')
    out += line(sx, sy, hx, hy, fc, sw, "2 14" if dash else "10 12", extra='class="flow"')
    out += _head(x2, y2, ang, head, fc)
    if both:
        out += _head(x1, y1, ang + math.pi, head, fc)
    return out


def carrow(x1, y1, cx, cy, x2, y2, color=INK, sw=4, head=13, dash=None):
    """弯箭头（二次曲线），(cx, cy) 是把线拉弯的那个点。"""
    fc = _flow_color(color)
    d = f"M {x1:.1f} {y1:.1f} Q {cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}"
    out = path(d, "none", color, sw * 0.9, extra='opacity="0.35"')
    out += path(d, "none", fc, sw, extra=f'stroke-dasharray="{"2 14" if dash else "10 12"}" class="flow"')
    out += _head(x2, y2, math.atan2(y2 - cy, x2 - cx), head, fc)
    return out


def bubble(x, y, w, h, text, size=22, tail="bl", fill=WHITE, weight=700, color=INK):
    """对话框（切角）。tail：尾巴在哪个角（bl 左下 / br 右下 / none）。"""
    out = ""
    c = min(12, h * 0.3)
    if tail == "bl":
        out += path(f"M {x + 22} {y + h - 2} L {x + 10} {y + h + 20} L {x + 46} {y + h - 2} Z", fill, NEON, 2.5)
    elif tail == "br":
        out += path(f"M {x + w - 22} {y + h - 2} L {x + w - 10} {y + h + 20} L {x + w - 46} {y + h - 2} Z", fill, NEON, 2.5)
    out += path(chamfer(x, y, w, h, c), fill, NEON, 2.5)
    if tail == "bl":
        out += rect(x + 20, y + h - 4, 30, 6, 0, fill)
    elif tail == "br":
        out += rect(x + w - 50, y + h - 4, 30, 6, 0, fill)
    out += T(x + w / 2, y + h / 2 + size * 0.36, text, size, weight, color, "middle")
    return out


# ───────────────────────── 小车 ─────────────────────────
# 小车画在 240×240 的格子里，面罩中心 (120, 96)。外形是一台小机甲：
# 切角头盔 + 黑色面罩（眼睛是发光的 LED）+ 两根天线 + 装甲底盘 + 履带轮。
TEAR = "#3B82F6"


def _eye(cx, cy=92):
    """默认的眼睛：一块斜切的 LED，靠鼻梁那一侧高、外侧低，看起来专注、有点酷。"""
    k = -1 if cx < 120 else 1                   # 左眼往右上斜，右眼往左上斜
    xo, xi = cx + 15 * k, cx - 15 * k          # 外侧、内侧
    d = f"M {xi} {cy - 11} L {xo} {cy - 4} L {xo} {cy + 11} L {xi} {cy + 11} Z"
    return path(d, EYE, EYE, 2) + rect(cx - 3 - 6 * k, cy - 2, 6, 6, 1, "#E0FBFF", extra='opacity="0.8"')


def _mouth_line(): return path("M110 121 q10 4 20 0", "none", EYE, 3.5)
def _mouth_open(): return path("M108 116 H132 L126 128 H114 Z", EYE, EYE, 2)
def _mouth_flat(): return path("M111 121 h18", "none", EYE, 3.5)
def _mouth_o(): return rect(115, 115, 10, 11, 3, "none", EYE, 3)
def _mouth_wavy(): return path("M106 122 l5 -5 l5 5 l5 -5 l5 5 l5 -5 l5 5", "none", EYE, 3)
def _chev_up(cx, cy=96): return path(f"M{cx - 13} {cy + 4} L{cx} {cy - 10} L{cx + 13} {cy + 4}", "none", EYE, 5.5)
def _bar(cx, cy=94): return path(f"M{cx - 13} {cy} h26", "none", EYE, 5.5)


def _spiral(cx, cy=93):
    return path(f"M{cx} {cy} a3 3 0 0 1 6 0 a6 6 0 0 1 -12 0 a9 9 0 0 1 18 0 a12 12 0 0 1 -24 0", "none", EYE, 3.2, extra='class="spin"')


def _hud(cx, cy=93, r=19, c="#FBBF24"):
    k = 7
    return path(f"M{cx - r} {cy - r + k} V{cy - r} H{cx - r + k} M{cx + r - k} {cy - r} H{cx + r} V{cy - r + k} "
                f"M{cx + r} {cy + r - k} V{cy + r} H{cx + r - k} M{cx - r + k} {cy + r} H{cx - r} V{cy + r - k}", "none", c, 3.5)


FACES = {
    "happy": lambda: _eye(96) + _eye(144) + _mouth_line(),
    "wink": lambda: _eye(96) + path("M154 82 l-15 10 l15 10", "none", EYE, 5) + _mouth_line(),
    "love": lambda: heart(96, 93, 12, "#FF3B6B") + heart(144, 93, 12, "#FF3B6B") + _mouth_line(),
    "star": lambda: star(96, 92, 16, "#FBBF24") + star(144, 92, 16, "#FBBF24") + _mouth_open(),
    "joy": lambda: _chev_up(96) + _chev_up(144) + _mouth_open(),
    "think": lambda: (rect(92, 76, 18, 24, 4, EYE) + rect(140, 76, 18, 24, 4, EYE) + _mouth_flat()
                      + path("M136 66 l22 4", "none", EYE, 3.5)),
    "sleepy": lambda: _bar(96, 96) + _bar(144, 96) + _mouth_o(),
    "dizzy": lambda: _spiral(93) + _spiral(141) + _mouth_wavy(),
    "shock": lambda: (rect(82, 78, 28, 28, 3, "none", EYE, 4) + rect(92, 88, 8, 8, 1, EYE)
                      + rect(130, 78, 28, 28, 3, "none", EYE, 4) + rect(140, 88, 8, 8, 1, EYE) + _mouth_o()),
    "fire": lambda: (_eye(96, 97) + _eye(144, 97) + path("M80 72 l30 10", "none", "#FF3B6B", 5.5)
                     + path("M160 72 l-30 10", "none", "#FF3B6B", 5.5) + _mouth_flat()),
    "money": lambda: (rect(82, 78, 28, 30, 4, "none", "#FBBF24", 3) + T(96, 101, "$", 24, 800, "#FBBF24", "middle")
                      + rect(130, 78, 28, 30, 4, "none", "#FBBF24", 3) + T(144, 101, "$", 24, 800, "#FBBF24", "middle")
                      + _mouth_open()),
    "cry": lambda: (_bar(96, 88) + _bar(144, 88) + rect(91, 98, 8, 24, 3, TEAR) + rect(141, 98, 8, 24, 3, TEAR)
                    + _mouth_wavy()),
    "cool": lambda: (path("M72 80 H168 V92 L160 106 H134 L126 94 H114 L106 106 H80 L72 92 Z", BLACK, EYE, 3)
                     + path("M84 88 h16", "none", EYE, 3, extra='opacity="0.8"') + path("M112 122 h12 l6 -4", "none", EYE, 3.5)),
    "glasses": lambda: _eye(96) + _eye(144) + _hud(96) + _hud(144) + _mouth_line(),
    "focus": lambda: (rect(85, 92, 22, 16, 4, EYE) + rect(133, 92, 22, 16, 4, EYE)
                      + path("M82 86 h28 M130 86 h28", "none", EYE, 4) + _mouth_flat()),
}


BLINKERS = {"happy", "think", "fire", "glasses", "focus"}   # 会眨眼的表情

HEAD = chamfer(50, 32, 140, 128, 20)
VISOR = chamfer(62, 48, 116, 96, 14)
BODY = chamfer(48, 150, 144, 70, 14)


def _car_shapes(fill_body=CREAM, stroke="#CBD5E1", sw=4, sil=False):
    """小车的外形。sil=True 时只画剪影（给贴纸做描边用）。"""
    wf = stroke if sil else WHEEL
    bf = stroke if sil else fill_body
    o = ""
    # 履带轮
    for wx in (26, 178):
        o += path(chamfer(wx, 164, 36, 60, 9), wf, stroke, sw)
        if not sil:
            for ty in range(174, 220, 10):
                o += line(wx + 6, ty, wx + 30, ty, "#334155", 3)
            o += rect(wx + 12, 186, 12, 16, 2, "#334155")
    # 底盘
    o += path(BODY, bf, stroke, sw)
    if not sil:
        o += rect(58, 178, 124, 6, 2, NEON, extra='filter="url(#glow)" class="glowpulse"')
        o += path("M120 188 l11 6.5 v13 l-11 6.5 l-11 -6.5 v-13 Z", "#0B1120", "#FBBF24", 3)
        o += circle(120, 201, 4, "#FBBF24", extra='class="glowpulse"')
        o += path("M62 196 h22 M62 204 h22 M156 196 h22 M156 204 h22", "none", "#475569", 3)
    # 脖子
    o += rect(106, 140, 28, 16, 3, bf, stroke, sw)
    # 天线
    o += line(80, 40, 68, 8, stroke, sw) + line(160, 40, 172, 8, stroke, sw)
    if sil:
        o += circle(68, 8, 7, stroke) + circle(172, 8, 7, stroke)
    else:
        o += circle(68, 8, 6, "#FF3B6B", extra='filter="url(#glow)" class="led1"')
        o += circle(172, 8, 6, "#FF3B6B", extra='filter="url(#glow)" class="led2"')
    # 头盔两侧的「耳机」
    o += rect(38, 76, 16, 40, 4, bf, stroke, sw) + rect(186, 76, 16, 40, 4, bf, stroke, sw)
    o += path(HEAD, bf, stroke, sw)
    if not sil:
        o += rect(43, 86, 6, 20, 1, NEON, extra='opacity="0.75"') + rect(191, 86, 6, 20, 1, NEON, extra='opacity="0.75"')
        o += path("M98 38 h44", "none", "#475569", 3)
    return o


def mascot(x, y, s=1.0, face="happy", rot=0, shadow=True, cls="", halo=0, pivot=(120, 150), blink=4.6):
    """画一台小车。(x, y) 是 240×240 格子的左上角，s 是缩放，face 是表情名。
    halo>0 时在外面加一圈描边（贴纸效果）。"""
    o = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" {cls}>'
    if shadow:
        o += ellipse(120, 228, 84, 8, NEON, extra='opacity="0.18"')
    o += f'<g transform="rotate({rot} {pivot[0]} {pivot[1]})">'
    if halo:
        o += g(_car_shapes(stroke=PAPER, sw=halo + 4, sil=True))
    o += _car_shapes()
    o += path(VISOR, SCREEN, "#334155", 2.5)
    o += '<g clip-path="url(#visor)">'
    o += rect(62, 44, 116, 6, 0, NEON, extra='opacity="0.22" class="scan"')
    o += path("M70 140 L120 50 H138 L88 140 Z", "#FFFFFF", None, extra='opacity="0.05"')
    o += "</g>"
    fx = 'filter="url(#glow)"'
    if blink and face in BLINKERS:
        o += f'<g class="face" style="animation-duration:{blink}s" {fx}>{FACES[face]()}</g>'
    else:
        o += f"<g {fx}>{FACES[face]()}</g>"
    o += "</g></g>"
    return o


def mini_face(cx, cy, r, face="happy", blink=False):
    """只画一个头（面罩 + 表情），做小图标用。blink=True 时会眨眼。"""
    s = r / 66.0
    o = f'<g transform="translate({cx - 120 * s:.1f} {cy - 96 * s:.1f}) scale({s:.3f})">'
    o += line(80, 40, 68, 8, "#CBD5E1", 4.5) + line(160, 40, 172, 8, "#CBD5E1", 4.5)
    o += circle(68, 8, 7, "#FF3B6B") + circle(172, 8, 7, "#FF3B6B")
    o += path(HEAD, CREAM, "#CBD5E1", 4.5) + path(VISOR, SCREEN)
    fx = 'filter="url(#glow)"'
    o += f'<g class="face" {fx}>{FACES[face]()}</g>' if blink else f"<g {fx}>{FACES[face]()}</g>"
    return o + "</g>"


# ───────────────────────── 画布 ─────────────────────────
DEFS = f"""
<linearGradient id="gsoft" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1324"/><stop offset="0.55" stop-color="#0A0F1E"/><stop offset="1" stop-color="#170F2E"/></linearGradient>
<linearGradient id="gwarm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#10131F"/><stop offset="1" stop-color="#1D0F1F"/></linearGradient>
<linearGradient id="gscan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NEON}" stop-opacity="0"/><stop offset="0.85" stop-color="{NEON}" stop-opacity="0.04"/><stop offset="1" stop-color="{NEON}" stop-opacity="0.12"/></linearGradient>
<radialGradient id="gglow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{NEON}" stop-opacity="0.22"/><stop offset="1" stop-color="{NEON}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M 32 0 H 0 V 32" fill="none" stroke="#16213A" stroke-width="1"/><circle cx="0" cy="0" r="1.6" fill="#22324F"/></pattern>
<clipPath id="visor" clipPathUnits="userSpaceOnUse"><path d="{VISOR}"/></clipPath>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="ds" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#000000" flood-opacity="0.5"/></filter>
<filter id="cut" x="-12%" y="-12%" width="124%" height="128%" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="7" result="fat"/><feGaussianBlur in="fat" stdDeviation="2" result="soft"/><feComponentTransfer in="soft" result="edge"><feFuncA type="linear" slope="9" intercept="-3.4"/></feComponentTransfer><feMorphology in="edge" operator="dilate" radius="2.5" result="ring0"/><feFlood flood-color="{NEON}" result="cy"/><feComposite in="cy" in2="ring0" operator="in" result="ring"/><feFlood flood-color="{PAPER}" result="dark"/><feComposite in="dark" in2="edge" operator="in" result="plate"/><feMerge><feMergeNode in="ring"/><feMergeNode in="plate"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
"""

ANIM = """
@keyframes blink{0%,91%,100%{transform:scaleY(1)}95%{transform:scaleY(.08)}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
@keyframes twinkle{0%,100%{opacity:1}50%{opacity:.25}}
@keyframes roll{to{stroke-dashoffset:-56}}
@keyframes flow{to{stroke-dashoffset:-44}}
@keyframes scan{0%{transform:translateY(0);opacity:0}10%{opacity:1}90%{opacity:1}100%{transform:translateY(96px);opacity:0}}
@keyframes sweep{0%{transform:translateY(-160px)}100%{transform:translateY(var(--h,700px))}}
@keyframes led{0%,100%{opacity:1}50%{opacity:.25}}
@keyframes glowpulse{0%,100%{opacity:1}50%{opacity:.45}}
.face{transform-box:fill-box;transform-origin:center;animation:blink 4.6s infinite}
.bob{animation:bob 3.2s ease-in-out infinite}
.tw1{animation:twinkle 2.4s ease-in-out infinite}.tw2{animation:twinkle 3.1s ease-in-out .8s infinite}
.roll{animation:roll 1.6s linear infinite}
.flow{animation:flow 1.4s linear infinite}
.scan{animation:scan 3.6s linear infinite}
.sweep{animation:sweep 7s linear infinite}
.led1{animation:led 1.3s steps(2,jump-none) infinite}.led2{animation:led 1.3s steps(2,jump-none) .65s infinite}
.glowpulse{animation:glowpulse 2.2s ease-in-out infinite}
@keyframes ping{0%{transform:scale(.8);opacity:.9}100%{transform:scale(1.9);opacity:0}}
.ping{transform-box:fill-box;transform-origin:center;animation:ping 1.6s ease-out infinite}
@keyframes eq{0%,100%{transform:scaleY(.25)}50%{transform:scaleY(1)}}
.eq{transform-box:fill-box;transform-origin:50% 100%;animation:eq .9s ease-in-out infinite}
@keyframes glint{0%{transform:translateX(-400px)}60%,100%{transform:translateX(1500px)}}
.glint{animation:glint 6s ease-in-out infinite}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.14)}}
@keyframes rise{0%{transform:translateY(5px);opacity:.3}55%{opacity:1}100%{transform:translateY(-6px);opacity:.3}}
@keyframes sway{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
.spin{transform-box:fill-box;transform-origin:center;animation:spin 2.4s linear infinite}
.pulse{transform-box:fill-box;transform-origin:center;animation:pulse 1.7s ease-in-out infinite}
.rise{animation:rise 2.8s ease-in-out infinite}
.sway{transform-box:fill-box;transform-origin:50% 100%;animation:sway 2.6s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""


def _corners(w, h, k=26, inset=10, c=NEON):
    i = inset
    d = (f"M {i} {i + k} V {i} H {i + k} M {w - i - k} {i} H {w - i} V {i + k} "
         f"M {w - i} {h - i - k} V {h - i} H {w - i - k} M {i + k} {h - i} H {i} V {h - i - k}")
    return path(d, "none", c, 3, cap="square", join="miter", extra='opacity="0.9"')


def frame(w, h, body, back="paper", rx=28, animate=True, title=""):
    """把内容装进一张图里。back：paper 网格面板 / soft 深色渐变 / warm 暗红渐变 / none 透明。
    除了透明底的图，每张图都有一道慢慢扫下来的光和四角的准星框。"""
    style = f"<style>{ANIM}</style>"
    o = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
         f'<title>{escape(tr(title))}</title><defs>{DEFS}</defs>{style}')
    if back in ("paper", "soft", "warm"):
        fill = {"paper": PAPER, "soft": "url(#gsoft)", "warm": "url(#gwarm)"}[back]
        o += f'<clipPath id="fr"><rect x="0" y="0" width="{w}" height="{h}" rx="14"/></clipPath>'
        o += rect(0, 0, w, h, 14, fill)
        o += f'<g clip-path="url(#fr)">' + rect(0, 0, w, h, 0, "url(#dots)")
        o += ellipse(w * 0.5, h * 0.45, w * 0.55, h * 0.6, "url(#gglow)")
        o += f'<rect x="0" y="0" width="{w}" height="160" fill="url(#gscan)" class="sweep" style="--h:{h + 20}px"/></g>'
        o += rect(1, 1, w - 2, h - 2, 14, "none", "#1F2B44", 2)
        o += _corners(w, h)
    return o + body + "</svg>"


_HEX = re.compile(r"#[0-9A-Fa-f]{6}\b")


def save(path_, svg):
    import os
    svg = _HEX.sub(lambda m: REMAP.get(m.group(0).upper(), m.group(0)), svg)
    if LANG == "en":
        path_ = path_[:-4] + ".en.svg"
    os.makedirs(os.path.dirname(path_), exist_ok=True)
    with open(path_, "w", encoding="utf-8") as f:
        f.write(svg)
    return path_
