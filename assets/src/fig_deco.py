# -*- coding: utf-8 -*-
"""装饰用的图：每个文件夹的封面、分隔线、首页页脚。
封面输出到各文件夹的 img/cover.svg，分隔线和页脚输出到 assets/deco/。"""
import random

from kit import *
import kit
from icons import *
from fig_stickers import ladybug, pencil


def _pattern(color, seed):
    """封面右半边撒一点小图案：加号、圆圈、小星星。"""
    rnd = random.Random(seed)
    c, o = mid(color), ""
    for _ in range(26):
        x, y = rnd.uniform(430, 1180), rnd.uniform(14, 196)
        if 760 < x < 1170 and 34 < y < 180:
            continue
        k = rnd.choice("pcs")
        if k == "p":
            o += path(f"M {x - 6:.0f} {y:.0f} h 12 M {x:.0f} {y - 6:.0f} v 12", "none", c, 3, extra='opacity="0.6"')
        elif k == "c":
            o += circle(x, y, rnd.choice((4, 6)), "none", c, 3, extra='opacity="0.6"')
        else:
            o += sparkle(x, y, rnd.choice((7, 9)), c, 'opacity="0.7"')
    return o


def cover(title, folder, sub, color, art, seed=1):
    gid = "cg"
    b = (f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{bg(color)}"/>'
         f'<stop offset="1" stop-color="{PAPER}"/></linearGradient></defs>')
    b += rect(1, 1, 1198, 208, 28, f"url(#{gid})", mid(color), 2)
    b += _pattern(color, seed)
    b += T(60, 104, title, 60, 800, INK)
    fw = tw(folder, 21, 700, mono=True) + 30
    b += rect(60, 136, fw, 40, 12, WHITE, mid(color), 2.5) + Tm(60 + fw / 2, 163, folder, 21, 700, deep(color), "middle")
    b += T(76 + fw, 163, sub, 21, 500, SUB, maxw=780 - 76 - fw)
    # 一道光从左往右扫过封面
    b += ('<clipPath id="cc"><rect x="1" y="1" width="1198" height="208" rx="28"/></clipPath>'
          '<linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>'
          '<stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.10"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>'
          '<g clip-path="url(#cc)"><rect x="0" y="-40" width="180" height="300" fill="url(#gl)" transform="skewX(-20)" class="glint"/></g>')
    b += path("M 60 188 h 120", "none", mid(color), 4, cap="butt", extra='filter="url(#glow)" class="glowpulse"')
    b += art()
    return frame(1200, 210, b, back="none", title=f"{title} {folder}：{sub}")


# ── 每个封面右边的小画 ──
def _bulb(x, y, s=1.0):
    return g(path("M -16 -14 l -8 -8 M 16 -14 l 8 -8 M 0 -24 v -11", "none", "#FFC94D", 4)
             + path("M 0 -18 a 16 16 0 0 1 9 29 v 5 h -18 v -5 a 16 16 0 0 1 9 -29 Z", "#FFE07A", INK, 3)
             + rect(-7, 18, 14, 7, 3, "#CFC6BF", INK, 2.5), f"translate({x} {y}) scale({s})")


def art_docs():
    return (ic_book(930, 112, 2.5) + _bulb(826, 70, 1.05)
            + line(1094, 124, 1124, 156, INK, 11) + circle(1074, 102, 32, "#E4F3FF", INK, 4)
            + path("M 1056 96 q 6 -14 20 -15", "none", WHITE, 5))


def _pin(x, y, fill):
    return path(f"M {x} {y} l -11 -19 a 13 13 0 1 1 22 0 Z", fill, INK, 3) + circle(x, y - 26, 4.5, WHITE)


def art_plan():
    d = "M 800 164 C 850 96, 904 184, 952 132 S 1040 64, 1110 104"
    return (path(d, "none", WHITE, 14) + path(d, "none", deep("pink"), 4, extra='stroke-dasharray="2 11"')
            + ic_check(800, 164, 14) + _pin(906, 150, "#8FD0FF") + _pin(1002, 96, "#FFC94D") + ic_flag(1124, 78, 1.25))


def _box(x, y, w, h, fill="#F2D3A2"):
    return (rect(x, y, w, h, 7, fill, INK, 3) + rect(x + w / 2 - 8, y, 16, h, 0, "#FFF4CF", INK, 2.5)
            + path(f"M {x} {y + 16} h {w}", "none", INK, 2.5))


def art_bom():
    tag = g(path("M -26 -15 h 36 l 16 15 l -16 15 h -36 Z", "#FFE07A", INK, 3) + circle(10, 0, 4, WHITE, INK, 2.5)
            + T(-10, 8, "$", 22, 800, deep("yellow"), "middle"), "translate(1118 60) rotate(-14)")
    return ic_cart(890, 108, 2.5) + _box(1004, 104, 78, 64) + _box(1024, 58, 54, 46, "#F6C9A0") + tag


def art_hardware():
    o = rect(808, 46, 324, 124, 14, "#FFFDF8", INK, 3) + line(820, 108, 1120, 108, "#E3D8CE", 6)
    for r, y in enumerate((62, 78, 94, 122, 138, 154)):
        for cix in range(19):
            o += circle(826 + cix * 16, y, 2.6, "#D5CAC0")
    o += ic_chip(884, 108, 1.0) + rect(1012, 84, 74, 48, 8, "#8FD0FF", INK, 3) + rect(1034, 96, 30, 24, 4, INK)
    o += path("M 914 80 C 950 30, 1000 30, 1024 84", "none", "#FF7FA6", 5.5)
    o += path("M 914 108 C 956 124, 980 124, 1012 108", "none", "#FFC94D", 5.5)
    o += path("M 914 136 C 950 190, 1010 186, 1040 132", "none", "#7FD6A8", 5.5)
    return o


def art_firmware():
    o = rect(800, 40, 250, 136, 14, WHITE, INK, 3) + path("M 800 70 h 250", "none", INK, 3)
    o += circle(820, 55, 5, "#FF9EBB") + circle(838, 55, 5, "#FFC94D") + circle(856, 55, 5, "#7FD6A8")
    for y, x0, w, c in ((90, 820, 70, "#BBA2F2"), (90, 898, 96, "#8FD0FF"), (112, 838, 120, "#FF9EBB"), (134, 838, 64, "#7FD6A8"),
                        (134, 910, 84, "#FFC94D"), (156, 820, 40, "#BBA2F2")):
        o += rect(x0, y - 6, w, 12, 6, c)
    o += arrow(1060, 108, 1090, 108, INK, 5, 12) + ic_chip(1130, 108, 1.0)
    return o


def _cloud(x, y, s=1.0):
    return g(path("M -30 22 a 20 20 0 0 1 -4 -39 a 28 28 0 0 1 54 -9 a 22 22 0 0 1 9 48 Z", WHITE, INK, 3),
             f"translate({x} {y}) scale({s})")


def art_server():
    return (ic_laptop(880, 116, 2.5) + _cloud(1064, 78, 1.0) + ic_ai(1090, 146, 0.9)
            + path("M 968 70 q 26 -22 54 -8", "none", deep("green"), 4, extra='stroke-dasharray="3 8"'))


def art_journal():
    photo = g(rect(-44, -50, 88, 100, 6, WHITE, INK, 3) + rect(-36, -42, 72, 62, 3, "#FFE9F0")
              + mini_face(0, -8, 22, "joy") + path("M -22 34 h 44", "none", "#CFC6BF", 3), "translate(1052 108) rotate(8)")
    return ic_calendar(890, 106, 2.5) + photo + pencil(1136, 96, 28, 1.25)


def art_pitfalls():
    warn = (path("M 1118 96 l 38 66 h -76 Z", "#FFE07A", INK, 3.5) + line(1118, 120, 1118, 140, INK, 5) + circle(1118, 151, 3.2, INK))
    return ladybug(880, 112, 2.6) + ic_wrench(1010, 104, 2.1) + warn


def art_study():
    o = rect(806, 136, 176, 34, 8, "#8FD0FF", INK, 3) + rect(820, 102, 150, 34, 8, "#FF9EBB", INK, 3)
    o += rect(812, 68, 160, 34, 8, "#FFC94D", INK, 3)
    for y in (153, 119, 85):
        o += path(f"M 836 {y} h 60", "none", WHITE, 4)
    o += g(rect(-30, -30, 60, 60, 14, bg("blue"), INK, 3) + T(0, 15, "C", 42, 800, deep("blue"), "middle"), "translate(1044 84) rotate(8)")
    o += ic_puzzle(1108, 142, 1.25)
    return o


def art_assets():
    brush = g(rect(-6, -62, 12, 54, 5, "#F6A06F", INK, 3) + rect(-8, -10, 16, 14, 3, "#CFC6BF", INK, 3)
              + path("M -8 4 q 8 34 8 34 q 0 0 8 -34 Z", "#FF7FA6", INK, 3), "translate(1066 112) rotate(32)")
    return ic_palette(900, 108, 2.5) + brush + star(1128, 66, 17, "#FFC94D", INK, 3) + sparkle(1132, 142, 12, "#8FD0FF")


COVERS = [  # 输出路径, 标题, 文件夹, 一句话, 颜色, 小画
    ("docs/img/cover.svg", "图解", "docs/", "四张图看懂这台小车", "blue", art_docs),
    ("plan/img/cover.svg", "计划", "plan/", "八关，一关一页，做完打勾", "pink", art_plan),
    ("bom/img/cover.svg", "采购清单", "bom/", "买什么、多少钱、干嘛用", "orange", art_bom),
    ("hardware/img/cover.svg", "硬件", "hardware/", "怎么接线、怎么供电", "green", art_hardware),
    ("firmware/img/cover.svg", "固件", "firmware/", "小车上的程序：C + FreeRTOS", "purple", art_firmware),
    ("server/img/cover.svg", "服务端", "server/", "电脑上的 AI 服务：Python", "gray", art_server),
    ("journal/img/cover.svg", "每日记录", "journal/", "每天几行，一周一页", "yellow", art_journal),
    ("journal/pitfalls/img/cover.svg", "踩坑记录", "journal/pitfalls/", "一个问题一篇", "orange", art_pitfalls),
    ("study/img/cover.svg", "学习", "study/", "辅助：课程笔记和刷题", "purple", art_study),
    ("assets/img/cover.svg", "图库", "assets/", "贴纸、插图和画它们的脚本", "green", art_assets),
]


# ── 分隔线和页脚 ──
def divider():
    b = line(70, 20, 520, 20, "#CFC3B8", 3, "1 12") + line(680, 20, 1130, 20, "#CFC3B8", 3, "1 12")
    b += sparkle(560, 20, 9, "#FF9EBB") + sparkle(600, 20, 14, "#FFC94D") + sparkle(640, 20, 9, "#8FD0FF")
    return frame(1200, 40, b, back="none", title="分隔线")


def divider_tracks():
    b = ""
    for x in range(70, 1040, 34):
        b += rect(x, 9, 18, 7, 3.5, "#CFC3B8", extra='transform="skewX(-20)"') + rect(x, 27, 18, 7, 3.5, "#CFC3B8", extra='transform="skewX(-20)"')
    b += mini_face(1092, 24, 17, "joy")
    return frame(1200, 44, b, back="none", title="分隔线：小车开过的轮胎印")


def footer():
    b = ""
    b += (sparkle(120, 50, 10, "#FFC94D", 'class="tw1"') + sparkle(1084, 44, 12, "#8FD0FF", 'class="tw2"')
          + sparkle(960, 96, 7, "#FF9EBB", 'class="tw1"') + sparkle(250, 100, 7, "#8FD0FF", 'class="tw2"'))
    b += line(60, 132, 1140, 132, "#E6D3C2", 7, "24 16", 'class="roll"')
    b += path("M 392 70 h 60 M 372 92 h 70 M 400 114 h 48", "none", "#FFC94D", 5)
    b += '<g class="bob">' + mascot(480, 14, 0.52, "joy", shadow=False, halo=12, blink=0) + "</g>"
    b += bubble(618, 34, 196, 46, "明天接着开！", 21, tail="bl")
    b += ic_flag(900, 104, 0.8, "#FF9EBB") + ic_flag(1010, 104, 0.8, "#8FD0FF")
    return frame(1200, 160, b, back="soft", animate=True, title="明天接着开")


# ── 语言切换按钮：每一页右上角那颗。中文页放 lang-zh.svg（亮的是中文），英文页放 lang-en.svg ──
def lang_switch(cur):
    W, H = 300, 52
    on = {"zh": (110, 196), "en": (198, 292)}         # 两个格子的左右边界
    b = path(chamfer(2, 2, W - 4, H - 4, 12), PAPER, "#334155", 2)
    # 地球图标
    b += (circle(30, 26, 13, "none", NEON, 2.4) + ellipse(30, 26, 5.5, 13, "none", NEON, 2)
          + line(17, 26, 43, 26, NEON, 2) + path("M 19 19 h 22 M 19 33 h 22", "none", NEON, 1.6))
    b += f'<text x="52" y="32" font-size="15" font-weight="700" fill="{SUB}" font-family="{MONO}">LANG</text>'
    for k, label, fam in (("zh", "中文", FONT_ZH), ("en", "English", FONT_EN)):
        x0, x1 = on[k]
        act = k == cur
        b += path(chamfer(x0, 8, x1 - x0 - 4, H - 16, 8), NEON if act else "none", NEON if act else "#475569", 2,
                  extra='filter="url(#glow)"' if act else "")
        b += (f'<text x="{(x0 + x1 - 4) / 2}" y="32" font-size="16" font-weight="800" text-anchor="middle" '
              f'fill="{BLACK if act else INK}" font-family="{fam}">{label}</text>')
        if not act:      # 没亮的那一格：下面一条小光点在跑，提示「点这里切换」
            b += line(x0 + 10, H - 12, x1 - 14, H - 12, NEON, 2, "3 9", 'class="flow"')
    title = "当前：中文 · 点击切换到 English" if cur == "zh" else "Current: English · click to switch to 中文"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">'
            f'<title>{title}</title><defs>{DEFS}</defs><style>{ANIM}</style>{b}</svg>')


def build(root):
    out = [save(f"{root}/{p}", cover(t, f, s, c, art, seed=i + 3)) for i, (p, t, f, s, c, art) in enumerate(COVERS)]
    d = f"{root}/assets/deco"
    out += [save(f"{d}/divider.svg", divider()), save(f"{d}/divider-tracks.svg", divider_tracks()), save(f"{d}/footer.svg", footer())]
    if kit.LANG == "zh":          # 切换按钮两种语言各一张，只在第一遍画
        out += [save(f"{d}/lang-zh.svg", lang_switch("zh")), save(f"{d}/lang-en.svg", lang_switch("en"))]
    return out
