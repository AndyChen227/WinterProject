# -*- coding: utf-8 -*-
"""小车贴纸：只留六张最常用的，一张 = 一个表情 + 一个小道具 + 一句话。输出到 assets/stickers/。"""
from kit import *

W, H = 340, 344
OX, OY = 20, 6     # 四周留白，贴纸的白边才不会被裁掉


def sticker(face, caption, props="", rot=0, pivot=(120, 150), behind="", my=18, shadow=True):
    sh = ellipse(150, 252, 82, 9, INK, extra='opacity="0.10"') if shadow else ""
    blink = 3.9 + (sum(map(ord, caption)) % 17) / 10.0      # 每张贴纸眨眼的节奏不一样
    body = (f'<g transform="translate({OX} {OY})">' + sh + '<g filter="url(#cut)">' + behind
            + mascot(30, my, 1.0, face, rot=rot, shadow=False, pivot=pivot, blink=blink)
            + props + T(150, 312, caption, 34, 800, INK, "middle") + "</g></g>")
    return frame(W, H, body, back="none", title=caption, animate=True)


def anim(cls, body):
    """给小道具加一点动画：tw1/tw2 闪烁、rise 上浮、pulse 跳动、sway 摇摆、bob 浮动。"""
    return f'<g class="{cls}">{body}</g>'


# ── 小道具 ──
def coin(cx, cy, r=17):
    return circle(cx, cy, r, "#FFC94D", INK, 3) + T(cx, cy + r * 0.42, "$", r * 1.25, 800, "#A8740A", "middle")


def qmark(x, y, size, color, rot=0):
    return g(T(0, 0, "?", size, 900, color, "middle"), f"translate({x} {y}) rotate({rot})")


def bang(x, y, size, color, rot=0):
    return g(T(0, 0, "!", size, 900, color, "middle"), f"translate({x} {y}) rotate({rot})")


def zed(x, y, size, rot=-10):
    return g(T(0, 0, "Z", size, 900, "#3A7BD5", "middle"), f"translate({x} {y}) rotate({rot})")


def drop(x, y, s=1.0):
    return path(f"M {x} {y} q {9 * s} {14 * s} 0 {22 * s} q {-9 * s} {-8 * s} 0 {-22 * s} Z", "#8FD8FF", INK, 2.5)


def flag(x, y):
    return (line(x, y + 118, x, y, INK, 5)
            + path(f"M {x} {y + 2} L {x + 44} {y + 20} L {x} {y + 40} Z", "#FF9EBB", INK, 3)
            + circle(x, y - 2, 5, "#FFC94D", INK, 2.5))


def check(cx, cy, r=28):
    return (circle(cx, cy, r, "#7FD6A8", INK, 3)
            + path(f"M {cx - r * .45} {cy + r * .02} l {r * .32} {r * .34} l {r * .6} {-r * .66}", "none", WHITE, r * .22))


def cloud_think(x, y):
    return (circle(x, y + 60, 5, WHITE, INK, 2.5) + circle(x + 12, y + 44, 8, WHITE, INK, 2.5)
            + path(f"M {x + 10} {y + 26} a 14 14 0 0 1 6 -26 a 17 17 0 0 1 32 -4 a 14 14 0 0 1 8 28 a 12 12 0 0 1 -14 8 "
                   f"a 14 14 0 0 1 -22 0 a 10 10 0 0 1 -10 -6 Z", WHITE, INK, 3)
            + circle(x + 20, y + 10, 3.4, INK) + circle(x + 32, y + 10, 3.4, INK) + circle(x + 44, y + 10, 3.4, INK))


def bag(x, y):
    return (path(f"M {x + 14} {y + 16} q 0 -18 14 -18 q 14 0 14 18", "none", INK, 3.5)
            + path(f"M {x} {y + 14} h 56 l -5 50 h -46 Z", "#FF9EBB", INK, 3)
            + heart(x + 28, y + 40, 8, WHITE))


def moon(x, y, r=20):
    return path(f"M {x + r * .5} {y - r} a {r} {r} 0 1 0 {r * .6} {r * 1.7} a {r * .78} {r * .78} 0 1 1 {-r * .6} {-r * 1.7} Z",
                "#FFE07A", INK, 3)


def book(x, y):
    return (path(f"M {x} {y + 8} q 22 -12 44 0 v 40 q -22 -12 -44 0 Z", WHITE, INK, 3)
            + path(f"M {x + 44} {y + 8} q 22 -12 44 0 v 40 q -22 -12 -44 0 Z", WHITE, INK, 3)
            + path(f"M {x + 9} {y + 18} q 13 -6 26 0 M {x + 9} {y + 29} q 13 -6 26 0", "none", "#8FD0FF", 2.5)
            + path(f"M {x + 53} {y + 18} q 13 -6 26 0 M {x + 53} {y + 29} q 13 -6 26 0", "none", "#FF9EBB", 2.5))


def pencil(x, y, rot=35, s=1.0):
    return g(rect(-7, -34, 14, 50, 2, "#FFC94D", INK, 3) + path("M -7 16 L 0 32 L 7 16 Z", "#FFE9D2", INK, 3)
             + path("M -2.4 26.5 L 0 32 L 2.4 26.5 Z", INK, None) + rect(-7, -44, 14, 12, 4, "#FF9EBB", INK, 3),
             f"translate({x} {y}) rotate({rot}) scale({s})")


def iron(x, y):
    """电烙铁，烙铁头朝左下。"""
    return g(rect(-9, -64, 18, 46, 8, "#8FD0FF", INK, 3) + rect(-6, -20, 12, 10, 2, "#C9C9D6", INK, 3)
             + rect(-3, -10, 6, 30, 2, "#E4E0DC", INK, 2.5) + path("M -3 20 L 0 32 L 3 20 Z", "#F6A06F", INK, 2.5)
             + path("M 0 -64 q 10 -14 0 -26", "none", INK, 3),
             f"translate({x} {y}) rotate(38)")


def smoke(x, y):
    return (path(f"M {x} {y} q -10 -10 0 -20 q 10 -10 0 -20", "none", FAINT, 3.5)
            + path(f"M {x + 14} {y - 6} q -8 -8 0 -16 q 8 -8 0 -16", "none", FAINT, 3))


def ladybug(cx, cy, s=1.0):
    return g(path("M -17 2 l -9 -5 M -17 9 l -10 2 M 17 2 l 9 -5 M 17 9 l 10 2 M -6 -18 q -4 -9 -11 -9 M 6 -18 q 4 -9 11 -9",
                  "none", INK, 2.6)
             + circle(0, -11, 9, INK) + ellipse(0, 5, 18, 15, "#FF7B7B", INK, 3) + line(0, -8, 0, 19, INK, 2.5)
             + circle(-8, 1, 3.3, INK) + circle(8, 1, 3.3, INK) + circle(-7, 11, 2.6, INK) + circle(7, 11, 2.6, INK),
             f"translate({cx} {cy}) scale({s})")


def notepad(x, y):
    o = rect(x, y, 54, 66, 7, WHITE, INK, 3)
    for i in range(4):
        o += circle(x + 9 + i * 12, y, 3.6, PAPER, INK, 2.5)
    o += path(f"M {x + 10} {y + 20} h 34 M {x + 10} {y + 33} h 34 M {x + 10} {y + 46} h 22", "none", "#8FD0FF", 3)
    return o


def tile(cx, cy, label, color, rot=0):
    return g(rect(-33, -24, 66, 48, 12, bg(color), INK, 3) + Tm(0, 8, label, 24, 800, deep(color), "middle"),
             f"translate({cx} {cy}) rotate({rot})")


def folded_map(x, y):
    return (path(f"M {x} {y + 8} l 22 -8 l 22 8 l 22 -8 v 52 l -22 8 l -22 -8 l -22 8 Z", "#E1F6EA", INK, 3)
            + path(f"M {x + 22} {y} v 52 M {x + 44} {y + 8} v 52", "none", INK, 2)
            + path(f"M {x + 9} {y + 46} q 10 -16 22 -8 q 10 6 20 -12", "none", "#F6A06F", 3, extra='stroke-dasharray="1 7"')
            + path(f"M {x + 54} {y + 10} a 8 8 0 1 1 0.1 0 Z M {x + 54} {y + 26} l -6 -10 h 12 Z", "#FF7B7B", INK, 2.2)
            + circle(54 + x, y + 2, 2.6, WHITE))


def sparkles(*pts):
    cols = ["#FFC94D", "#FF9EBB", "#8FD0FF"]
    return "".join(sparkle(x, y, r, cols[i % 3], extra=f'class="tw{i % 2 + 1}"') for i, (x, y, r) in enumerate(pts))


def burst(x, y):
    return path(f"M {x} {y} l 14 -10 M {x + 4} {y + 14} l 18 -2 M {x - 6} {y - 12} l 8 -16", "none", "#FFC94D", 4)


STICKERS = {
    "hi": lambda: sticker("happy", "你好呀", bubble(214, 30, 78, 46, "嗨！", 24, tail="bl") + sparkles((40, 60, 12), (62, 96, 7))),
    "go": lambda: sticker("fire", "开工！", anim("sway", flag(252, 62))
                          + anim("tw1", path("M 18 150 h 34 M 8 172 h 40 M 22 194 h 28", "none", "#FFC94D", 5))),
    "done": lambda: sticker("joy", "搞定啦", anim("pulse", check(256, 64, 30)) + sparkles((40, 54, 14), (66, 92, 7), (270, 128, 8))),
    "think": lambda: sticker("think", "想一想", anim("bob", cloud_think(214, 22))),
    "buy": lambda: sticker("money", "买买买", coin(42, 60, 18) + coin(66, 104, 13) + bag(232, 34) + sparkles((270, 118, 8))),
    "oops": lambda: sticker("dizzy", "翻车了", burst(246, 208) + g(burst(0, 0), "translate(54 208) scale(-1 1)")
                            + sparkles((40, 50, 9), (266, 60, 9)), rot=180, pivot=(120, 120), my=8, shadow=False),
}


def build(root):
    out = []
    for name, fn in STICKERS.items():
        out.append(save(f"{root}/assets/stickers/{name}.svg", fn()))
    return out
