# -*- coding: utf-8 -*-
"""画笔：配色、文字、卡片、箭头、小车。

仓库里所有插图都是用这里的零件拼出来的，所以它们的颜色、线条、圆角是同一套。
只用 Python 标准库，不需要安装任何东西。
"""
import math
from html import escape

# ───────────────────────── 配色 ─────────────────────────
INK = "#5B4A42"      # 线条和主要文字（暖棕色）
SUB = "#8A7A72"      # 次要文字
FAINT = "#B9ACA3"    # 很淡的文字、虚线
PAPER = "#FFFBF5"    # 图的底色
CREAM = "#FFF7EE"    # 小车的身体
LINE = "#EFE4DA"     # 淡边框
SCREEN = "#2E3150"   # 小车的屏幕
WHEEL = "#4A4A5A"    # 轮子
WHITE = "#FFFFFF"

PAL = {
    #          浅底            中间色           深色（文字）
    "pink":   ("#FFE9F0", "#FF9EBB", "#C2456E"),
    "blue":   ("#E4F3FF", "#8FD0FF", "#2C6FB0"),
    "yellow": ("#FFF4CF", "#FFC94D", "#A8740A"),
    "green":  ("#E1F6EA", "#7FD6A8", "#1E7B50"),
    "purple": ("#F0E8FF", "#BBA2F2", "#5E3FA6"),
    "orange": ("#FFEADC", "#F6A06F", "#B5532A"),
    "gray":   ("#F3EFEB", "#CFC6BF", "#6F625B"),
    "white":  ("#FFFFFF", "#EFE4DA", "#5B4A42"),
}


def bg(c): return PAL[c][0]
def mid(c): return PAL[c][1]
def deep(c): return PAL[c][2]


FONT = "'PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans CJK SC','Noto Sans SC',sans-serif"
MONO = "'SF Mono','Cascadia Code',Consolas,Menlo,'DejaVu Sans Mono',monospace"


# ───────────────────────── 文字 ─────────────────────────
def tw(s, size, weight=500, mono=False):
    """估算一行字有多宽（不同电脑字体略有差别，所以留了余量）。"""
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


def T(x, y, s, size=24, weight=500, fill=INK, anchor="start", family=None, opacity=None, extra=""):
    fam = family or FONT
    op = f' opacity="{opacity}"' if opacity is not None else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" font-family="{fam}"{op} {extra}>{escape(s)}</text>')


def Tm(x, y, s, size=20, weight=600, fill=INK, anchor="start", **kw):
    """等宽字，用来写文件夹名和代码。"""
    return T(x, y, s, size, weight, fill, anchor, family=MONO, **kw)


def Tout(x, y, s, size=30, weight=800, fill=INK, anchor="middle", halo=WHITE, hw=8):
    """带白色描边的字（贴纸上的字）。"""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{halo}" stroke="{halo}" '
            f'stroke-width="{hw}" stroke-linejoin="round" text-anchor="{anchor}" font-family="{FONT}">{escape(s)}</text>'
            + T(x, y, s, size, weight, fill, anchor))


def Tspans(x, y, parts, size, weight=800, anchor="start"):
    """一行字里有几种颜色。parts = [(文字, 颜色), ...]"""
    inner = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in parts)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" '
            f'font-family="{FONT}" xml:space="preserve">{inner}</text>')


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
    tr = f' transform="{transform}"' if transform else ""
    return f"<g{tr} {extra}>{body}</g>"


def card(x, y, w, h, color="pink", rx=22, sw=3, shadow=6, fill=None, stroke=INK, dash=None):
    """圆角卡片：下面压一条淡淡的影子，像一张贴纸。"""
    out = ""
    if shadow:
        out += rect(x, y + shadow, w, h, rx, INK, extra='opacity="0.13"')
    da = f'stroke-dasharray="{dash}"' if dash else ""
    out += rect(x, y, w, h, rx, fill or bg(color), stroke, sw, extra=da)
    return out


def pill(cx, cy, label, color="pink", size=20, padx=18, h=None, weight=700, solid=False, mono=False, w=None):
    """胶囊标签，(cx, cy) 是中心。"""
    h = h or size * 1.9
    w = w or tw(label, size, weight, mono) + padx * 2
    fill = mid(color) if solid else bg(color)
    txt = WHITE if solid and color not in ("yellow", "white") else deep(color)
    fam = MONO if mono else FONT
    return (rect(cx - w / 2, cy - h / 2, w, h, h / 2, fill)
            + T(cx, cy + size * 0.36, label, size, weight, txt, "middle", family=fam))


def badge(cx, cy, r, label, color="pink", size=None, solid=True):
    """圆形编号。"""
    size = size or r * 0.95
    fill = mid(color) if solid else bg(color)
    return (circle(cx, cy, r, fill, INK, 3)
            + T(cx, cy + size * 0.36, label, size, 800, INK, "middle"))


def sparkle(cx, cy, r, fill="#FFC94D", extra=""):
    k = r * 0.18
    d = (f"M {cx} {cy - r} Q {cx + k} {cy - k} {cx + r} {cy} Q {cx + k} {cy + k} {cx} {cy + r} "
         f"Q {cx - k} {cy + k} {cx - r} {cy} Q {cx - k} {cy - k} {cx} {cy - r} Z")
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def heart(cx, cy, s, fill="#FF7FA6", stroke=None, sw=0):
    d = (f"M {cx} {cy + 0.95 * s} C {cx - 1.7 * s} {cy - 0.15 * s}, {cx - 0.75 * s} {cy - 1.35 * s}, {cx} {cy - 0.42 * s} "
         f"C {cx + 0.75 * s} {cy - 1.35 * s}, {cx + 1.7 * s} {cy - 0.15 * s}, {cx} {cy + 0.95 * s} Z")
    return path(d, fill, stroke, sw)


def star(cx, cy, r, fill="#FFC94D", stroke=None, sw=0, inner=0.46, rot=-90):
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 36)
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    return f'<polygon points="{" ".join(pts)}" fill="{fill}"{st}/>'


def _head(x, y, ang, size, color):
    a1, a2 = ang + math.radians(152), ang - math.radians(152)
    p1 = (x + size * math.cos(a1), y + size * math.sin(a1))
    p2 = (x + size * math.cos(a2), y + size * math.sin(a2))
    return (f'<path d="M {p1[0]:.1f} {p1[1]:.1f} L {x:.1f} {y:.1f} L {p2[0]:.1f} {p2[1]:.1f}" fill="none" stroke="{color}" '
            f'stroke-width="{max(3, size * 0.3):.1f}" stroke-linecap="round" stroke-linejoin="round"/>')


def arrow(x1, y1, x2, y2, color=INK, sw=4, head=13, dash=None, both=False):
    """直线箭头。"""
    ang = math.atan2(y2 - y1, x2 - x1)
    out = line(x1, y1, x2, y2, color, sw, dash)
    out += _head(x2, y2, ang, head, color)
    if both:
        out += _head(x1, y1, ang + math.pi, head, color)
    return out


def carrow(x1, y1, cx, cy, x2, y2, color=INK, sw=4, head=13, dash=None):
    """弯箭头（二次曲线），(cx, cy) 是把线拉弯的那个点。"""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    out = (f'<path d="M {x1:.1f} {y1:.1f} Q {cx:.1f} {cy:.1f} {x2:.1f} {y2:.1f}" fill="none" stroke="{color}" '
           f'stroke-width="{sw}" stroke-linecap="round"{da}/>')
    out += _head(x2, y2, math.atan2(y2 - cy, x2 - cx), head, color)
    return out


def bubble(x, y, w, h, text, size=22, tail="bl", fill=WHITE, weight=700, color=INK):
    """对话气泡。tail：尾巴在哪个角（bl 左下 / br 右下 / none）。"""
    out = ""
    if tail == "bl":
        out += path(f"M {x + 26} {y + h - 6} L {x + 10} {y + h + 20} L {x + 50} {y + h - 4} Z", fill, INK, 3)
    elif tail == "br":
        out += path(f"M {x + w - 26} {y + h - 6} L {x + w - 10} {y + h + 20} L {x + w - 50} {y + h - 4} Z", fill, INK, 3)
    out += rect(x, y, w, h, h / 2, fill, INK, 3)
    if tail == "bl":
        out += rect(x + 14, y + h - 9, 40, 7, 0, fill)
    elif tail == "br":
        out += rect(x + w - 54, y + h - 9, 40, 7, 0, fill)
    out += T(x + w / 2, y + h / 2 + size * 0.36, text, size, weight, color, "middle")
    return out


# ───────────────────────── 小车 ─────────────────────────
# 小车画在 240×240 的格子里，屏幕圆心 (120, 96)，半径 54。
def _eye(cx, cy=92):
    return (ellipse(cx, cy, 13, 17, "#8FD8FF") + ellipse(cx, cy + 4, 8, 11, "#3A7BD5")
            + circle(cx - 5, cy - 7, 5, WHITE) + circle(cx + 5, cy + 9, 2.2, WHITE))


def _blush(): return (ellipse(80, 116, 9, 5, "#FF9EBB", extra='opacity="0.85"')
                      + ellipse(160, 116, 9, 5, "#FF9EBB", extra='opacity="0.85"'))


def _mouth_cat(): return path("M110 118 q5 6 10 0 q5 6 10 0", "none", WHITE, 3)
def _mouth_open(): return path("M108 116 Q120 134 132 116 Z", "#FF7FA6", WHITE, 3)
def _mouth_flat(): return path("M112 121 h16", "none", WHITE, 3)
def _mouth_o(): return ellipse(120, 121, 4, 5, "none", WHITE, 3)
def _mouth_wavy(): return path("M108 122 q4 -6 8 0 q4 6 8 0 q4 -6 8 0", "none", WHITE, 3)
def _arc_up(cx, cy=94): return path(f"M{cx - 13} {cy + 4} q13 -16 26 0", "none", WHITE, 4.5)
def _arc_dn(cx, cy=92): return path(f"M{cx - 13} {cy} q13 12 26 0", "none", WHITE, 4.5)


def _spiral(cx, cy=93):
    return path(f"M{cx} {cy} a3 3 0 0 1 6 0 a6 6 0 0 1 -12 0 a9 9 0 0 1 18 0 a12 12 0 0 1 -24 0", "none", "#8FD8FF", 3.2, extra='class="spin"')


FACES = {
    "happy": lambda: _eye(96) + _eye(144) + _blush() + _mouth_cat(),
    "wink": lambda: (_eye(96) + path("M154 84 l-14 8 l14 8", "none", WHITE, 4.5) + _blush() + _mouth_cat()),
    "love": lambda: (heart(96, 93, 11) + heart(144, 93, 11) + _blush() + _mouth_cat()),
    "star": lambda: (star(96, 92, 15) + star(144, 92, 15) + _blush() + _mouth_open()),
    "joy": lambda: (_arc_up(96) + _arc_up(144) + _blush() + _mouth_open()),
    "think": lambda: (ellipse(96, 92, 13, 17, "#8FD8FF") + ellipse(100, 87, 8, 10, "#3A7BD5") + circle(96, 81, 4, WHITE)
                      + ellipse(144, 92, 13, 17, "#8FD8FF") + ellipse(148, 87, 8, 10, "#3A7BD5") + circle(144, 81, 4, WHITE)
                      + _blush() + _mouth_flat()),
    "sleepy": lambda: (_arc_dn(96) + _arc_dn(144) + _blush() + _mouth_o()),
    "dizzy": lambda: (_spiral(93) + _spiral(141) + _blush() + _mouth_wavy()),
    "shock": lambda: (circle(96, 92, 15, WHITE) + circle(96, 92, 5.5, "#3A7BD5") + circle(144, 92, 15, WHITE)
                      + circle(144, 92, 5.5, "#3A7BD5") + ellipse(120, 122, 6, 8, "#FF7FA6", WHITE, 3)),
    "fire": lambda: (_eye(96, 95) + _eye(144, 95) + path("M80 72 l28 9", "none", WHITE, 5) + path("M160 72 l-28 9", "none", WHITE, 5)
                     + _blush() + _mouth_open()),
    "money": lambda: (circle(96, 92, 15, "#FFC94D", "#FFE9A8", 3) + T(96, 100, "$", 22, 800, "#A8740A", "middle")
                      + circle(144, 92, 15, "#FFC94D", "#FFE9A8", 3) + T(144, 100, "$", 22, 800, "#A8740A", "middle")
                      + _blush() + _mouth_open()),
    "cry": lambda: (_arc_dn(96, 88) + _arc_dn(144, 88) + rect(90, 98, 9, 26, 4.5, "#8FD8FF") + rect(141, 98, 9, 26, 4.5, "#8FD8FF")
                    + _mouth_wavy()),
    "cool": lambda: (path("M76 82 h88 v10 q0 16 -17 16 h-8 q-14 0 -17 -14 h-4 q-3 14 -17 14 h-8 q-17 0 -17 -16 Z", "#15172B", WHITE, 3)
                     + path("M86 88 l12 0", "none", WHITE, 3, extra='opacity="0.7"') + _blush() + _mouth_cat()),
    "glasses": lambda: (_eye(96) + _eye(144) + circle(96, 93, 21, "none", "#FFE07A", 4) + circle(144, 93, 21, "none", "#FFE07A", 4)
                        + path("M117 93 h6", "none", "#FFE07A", 4) + _blush() + _mouth_cat()),
    "focus": lambda: (ellipse(96, 96, 13, 13, "#8FD8FF") + ellipse(96, 99, 8, 8, "#3A7BD5") + circle(92, 93, 4, WHITE)
                      + ellipse(144, 96, 13, 13, "#8FD8FF") + ellipse(144, 99, 8, 8, "#3A7BD5") + circle(140, 93, 4, WHITE)
                      + rect(78, 76, 36, 11, 0, SCREEN) + rect(126, 76, 36, 11, 0, SCREEN)
                      + path("M81 86 h30", "none", WHITE, 4) + path("M129 86 h30", "none", WHITE, 4)
                      + _blush() + path("M113 121 q7 4 14 0", "none", WHITE, 3)),
}


BLINKERS = {"happy", "think", "fire", "glasses", "focus"}   # 会眨眼的表情


def _car_shapes(fill_body=CREAM, stroke=INK, sw=4, sil=False):
    """小车的外形。sil=True 时只画剪影（给贴纸做白边用）。"""
    wf = stroke if sil else WHEEL
    bf = stroke if sil else fill_body
    o = ""
    o += rect(28, 168, 34, 56, 14, wf, stroke, sw) + rect(178, 168, 34, 56, 14, wf, stroke, sw)
    if not sil:
        o += circle(45, 196, 7, "#C9C9D6") + circle(195, 196, 7, "#C9C9D6")
    o += rect(50, 150, 140, 70, 26, bf, stroke, sw)
    if not sil:
        o += rect(52, 180, 136, 12, 0, "#FF9EBB") + circle(120, 186, 9, "#FFE07A", stroke, 3)
    o += rect(108, 140, 24, 16, 6, bf, stroke, sw)
    o += path("M58 62 L64 8 L104 36 Z", bf, stroke, sw) + path("M182 62 L176 8 L136 36 Z", bf, stroke, sw)
    if not sil:
        o += path("M68 50 L71 22 L92 37 Z", "#FF9EBB", None) + path("M172 50 L169 22 L148 37 Z", "#FF9EBB", None)
    o += circle(120, 96, 66, bf, stroke, sw)
    return o


def mascot(x, y, s=1.0, face="happy", rot=0, shadow=True, cls="", halo=0, pivot=(120, 150), blink=4.6):
    """画一台小车。(x, y) 是 240×240 格子的左上角，s 是缩放，face 是表情名。
    halo>0 时在外面加一圈白边（贴纸效果）。"""
    o = f'<g transform="translate({x:.1f} {y:.1f}) scale({s})" {cls}>'
    if shadow:
        o += ellipse(120, 226, 78, 8, INK, extra='opacity="0.12"')
    o += f'<g transform="rotate({rot} {pivot[0]} {pivot[1]})">'
    if halo:
        o += g(_car_shapes(stroke=WHITE, sw=halo, sil=True), extra='filter="url(#ds)"')
    o += _car_shapes()
    o += circle(120, 96, 54, SCREEN)
    o += ellipse(102, 64, 18, 7, WHITE, extra='opacity="0.12" transform="rotate(-25 102 64)"')
    if blink and face in BLINKERS:
        o += f'<g class="face" style="animation-duration:{blink}s">{FACES[face]()}</g>'
    else:
        o += f"<g>{FACES[face]()}</g>"
    o += "</g></g>"
    return o


def mini_face(cx, cy, r, face="happy", blink=False):
    """只画一张圆脸（屏幕），做小图标用。blink=True 时会眨眼（图要开 animate）。"""
    s = r / 66.0
    o = f'<g transform="translate({cx - 120 * s:.1f} {cy - 96 * s:.1f}) scale({s:.3f})">'
    o += path("M58 62 L64 8 L104 36 Z", CREAM, INK, 4.5) + path("M182 62 L176 8 L136 36 Z", CREAM, INK, 4.5)
    o += path("M68 50 L71 22 L92 37 Z", "#FF9EBB", None) + path("M172 50 L169 22 L148 37 Z", "#FF9EBB", None)
    o += circle(120, 96, 66, CREAM, INK, 4.5) + circle(120, 96, 54, SCREEN)
    o += f'<g class="face">{FACES[face]()}</g>' if blink else FACES[face]()
    return o + "</g>"


# ───────────────────────── 画布 ─────────────────────────
DEFS = """
<linearGradient id="gsoft" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF1F5"/><stop offset="1" stop-color="#EAF6FF"/></linearGradient>
<linearGradient id="gwarm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFF6E8"/><stop offset="1" stop-color="#FFEFF4"/></linearGradient>
<pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="#EFE2D6"/></pattern>
<filter id="ds" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="3.5" flood-color="#5B4A42" flood-opacity="0.22"/></filter>
<filter id="cut" x="-12%" y="-12%" width="124%" height="128%" color-interpolation-filters="sRGB"><feMorphology in="SourceAlpha" operator="dilate" radius="6" result="fat"/><feGaussianBlur in="fat" stdDeviation="2.4" result="soft"/><feComponentTransfer in="soft" result="edge"><feFuncA type="linear" slope="9" intercept="-3.4"/></feComponentTransfer><feFlood flood-color="#FFFFFF" result="white"/><feComposite in="white" in2="edge" operator="in" result="outline"/><feDropShadow in="outline" dx="0" dy="3" stdDeviation="3" flood-color="#5B4A42" flood-opacity="0.28" result="cutout"/><feMerge><feMergeNode in="cutout"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
"""

ANIM = """
@keyframes blink{0%,91%,100%{transform:scaleY(1)}95%{transform:scaleY(.08)}}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}
@keyframes twinkle{0%,100%{opacity:1}50%{opacity:.3}}
@keyframes roll{to{stroke-dashoffset:-56}}
.face{transform-box:fill-box;transform-origin:center;animation:blink 4.6s infinite}
.bob{animation:bob 3.2s ease-in-out infinite}
.tw1{animation:twinkle 2.4s ease-in-out infinite}.tw2{animation:twinkle 3.1s ease-in-out .8s infinite}
.roll{animation:roll 1.6s linear infinite}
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


def frame(w, h, body, back="paper", rx=28, animate=False, title=""):
    """把内容装进一张图里。back：paper 纸面 / soft 粉蓝渐变 / warm 暖色渐变 / none 透明。"""
    style = f"<style>{ANIM}</style>" if animate else ""
    o = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">'
         f'<title>{escape(title)}</title><defs>{DEFS}</defs>{style}')
    if back == "paper":
        o += rect(1, 1, w - 2, h - 2, rx, PAPER, LINE, 2) + rect(14, 14, w - 28, h - 28, rx - 8, "url(#dots)")
    elif back == "soft":
        o += rect(0, 0, w, h, rx, "url(#gsoft)")
    elif back == "warm":
        o += rect(0, 0, w, h, rx, "url(#gwarm)")
    return o + body + "</svg>"


def save(path_, svg):
    import os
    os.makedirs(os.path.dirname(path_), exist_ok=True)
    with open(path_, "w", encoding="utf-8") as f:
        f.write(svg)
    return path_
