# -*- coding: utf-8 -*-
"""学习部分的图：课程路线，和两篇笔记的配图。输出到 study/ 下各自的 img/。"""
from kit import *
from icons import *


def journey():
    st = [  # x, y, 编号, 名字, 学什么, 时间, 颜色
        (170, 178, "1", "C 入门", "变量 · 循环 · 函数", "11 月 – 12 月中", "blue"),
        (395, 158, "2", "C 进阶", "指针 · 内存 · 位运算", "寒假第 1 周", "blue"),
        (620, 182, "3", "ESP32 入门", "GPIO · 屏幕 · Wi-Fi", "寒假第 1–3 周", "green"),
        (845, 158, "4", "FreeRTOS", "任务 · 队列 · 信号量", "2027.01", "yellow"),
    ]
    end = (1068, 172)
    pts = [(58, 190)] + [(s[0], s[1]) for s in st] + [end]
    d = f"M {pts[0][0]} {pts[0][1]}"
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        h = (x2 - x1) / 2
        d += f" C {x1 + h} {y1}, {x2 - h} {y2}, {x2} {y2}"
    b = ""
    b += pill(152, 56, "四门课 → 一台车", "yellow", 20, w=196)
    b += T(264, 63, "学的东西，都是为了把小车做出来", 19, 500, SUB)
    b += path(d, "none", "#EAD9C8", 28) + path(d, "none", WHITE, 3, extra='stroke-dasharray="14 14"')
    b += ic_flag(56, 164, 0.75)
    for x, y, n, name, what, when, c in st:
        b += circle(x, y, 40, bg(c), INK, 3) + T(x, y + 13, n, 36, 800, deep(c), "middle")
        b += T(x, 262, name, 25, 800, INK, "middle") + T(x, 291, what, 17, 500, SUB, "middle")
        b += pill(x, 324, when, c, 16, 14)
    ex, ey = end
    b += circle(ex, ey, 60, bg("pink"), INK, 3) + mini_face(ex, ey + 8, 40, "star")
    b += sparkle(ex + 66, ey - 54, 12, "#FFC94D") + sparkle(ex - 70, ey - 40, 8, "#FF9EBB")
    b += T(ex, 262, "AI 宠物小车", 25, 800, INK, "middle") + T(ex, 291, "把学到的装成一台车", 17, 500, SUB, "middle")
    b += pill(ex, 324, "寒假 – 春季学期", "pink", 16, 14)
    b += rect(60, 366, 1080, 44, 22, bg("purple"), mid("purple"), 2.5)
    b += ic_puzzle(92, 388, 0.5) + T(122, 395, "LeetCode：每天 1 题，用 C 写", 19, 700, deep("purple"))
    b += line(430, 388, 930, 388, mid("purple"), 3, "2 12") + T(1118, 395, "寒假结束前 50 题", 18, 600, deep("purple"), "end")
    b += rect(730, 420, 410, 44, 22, bg("orange"), mid("orange"), 2.5)
    b += T(756, 449, "面试准备", 19, 700, deep("orange"), maxw=120) + line(884, 442, 1000, 442, mid("orange"), 3, "2 12")
    b += T(1118, 449, "2027.01 – 03", 18, 600, deep("orange"), "end")
    b += T(60, 449, "这两条线一直陪着跑", 17, 500, FAINT)
    return frame(1200, 490, b, back="paper", title="学习路线：C 入门 → C 进阶 → ESP32 入门 → FreeRTOS → AI 宠物小车")


def _box(x, y, w, h, c, title, sub):
    return (card(x, y, w, h, c) + Tm(x + w / 2, y + 52, title, 28, 800, INK, "middle")
            + T(x + w / 2, y + 88, sub, 18, 500, SUB, "middle"))


def note_compile():
    b = ""
    b += _box(60, 70, 280, 120, "blue", "hello.c", "源代码：给人看的菜谱")
    b += _box(460, 70, 280, 120, "yellow", "hello", "程序：做好的菜")
    b += card(860, 70, 280, 120, "white") + rect(876, 86, 248, 88, 10, SCREEN)
    b += Tm(894, 122, "$ ./hello", 18, 600, "#8FD8FF") + Tm(894, 152, "hello, world", 18, 700, WHITE)
    b += arrow(352, 130, 446, 130, INK, 5, 14) + arrow(752, 130, 846, 130, INK, 5, 14)
    b += rect(346, 62, 108, 34, 17, WHITE, INK, 2.5) + Tm(400, 85, "make", 17, 800, deep("blue"), "middle")
    b += T(400, 168, "编译", 17, 700, SUB, "middle")
    b += rect(746, 62, 108, 34, 17, WHITE, INK, 2.5) + Tm(800, 85, "./hello", 17, 800, deep("yellow"), "middle")
    b += T(800, 168, "运行", 17, 700, SUB, "middle")
    b += carrow(600, 204, 400, 276, 200, 204, deep("pink"), 4, 12, dash="3 9")
    b += rect(250, 236, 300, 38, 19, bg("pink"), mid("pink"), 2.5) + T(400, 262, "改了代码？一定要重新 make", 17, 700, deep("pink"), "middle", maxw=280)
    return frame(1200, 300, b, back="paper", title="写 → 编译 → 运行：hello.c 经过 make 变成程序 hello，再用 ./hello 运行")


def note_variable():
    b = ""
    b += Tm(60, 70, 'get_string("What\'s your pet\'s name? ")', 19, 700, INK)
    b += Tm(700, 70, 'get_int("How old is it? ")', 19, 700, INK)
    b += arrow(250, 86, 250, 122, deep("blue"), 4.5, 12) + T(266, 110, "返回值", 15, 600, SUB)
    b += arrow(830, 86, 830, 122, deep("orange"), 4.5, 12) + T(846, 110, "返回值", 15, 600, SUB)
    for x, c, typ, name, val in ((120, "blue", "string", "name", '"Cora"'), (700, "orange", "int", "age", "3")):
        b += card(x, 132, 260, 110, c)
        b += rect(x + 16, 118, tw(typ, 16, 700, mono=True) + 24, 30, 10, mid(c), INK, 2.5) + Tm(x + 28, 139, typ, 16, 700, INK)
        b += Tm(x + 130, 186, val, 30, 800, deep(c), "middle") + T(x + 130, 222, f"盒子的名字：{name}", 16, 500, SUB, "middle")
    b += rect(250, 290, 700, 50, 14, SCREEN)
    b += (f'<text x="600" y="322" font-size="20" font-weight="700" text-anchor="middle" font-family="{MONO}" xml:space="preserve">'
          f'<tspan fill="#FFFFFF">printf("</tspan><tspan fill="#8FD0FF">%s</tspan><tspan fill="#FFFFFF"> is </tspan>'
          f'<tspan fill="#F6A06F">%i</tspan><tspan fill="#FFFFFF"> years old\\n", </tspan><tspan fill="#8FD0FF">name</tspan>'
          f'<tspan fill="#FFFFFF">, </tspan><tspan fill="#F6A06F">age</tspan><tspan fill="#FFFFFF">);</tspan></text>')
    b += carrow(250, 250, 300, 276, 392, 286, deep("blue"), 4, 11, dash="3 8") + carrow(830, 250, 700, 270, 502, 286, deep("orange"), 4, 11, dash="3 8")
    b += arrow(600, 346, 600, 372, INK, 4.5, 12)
    b += rect(430, 380, 340, 44, 22, bg("green"), mid("green"), 2.5) + Tm(600, 409, "Cora is 3 years old", 19, 800, deep("green"), "middle")
    b += T(1140, 322, "按顺序一个萝卜一个坑", 16, 500, SUB, "end")
    return frame(1200, 446, b, back="paper", title="变量是带类型的盒子：get_string 的返回值装进 string name，printf 再按顺序把值填进 %s 和 %i")


def build(root):
    d = f"{root}/study/01-c-basics/notes/img"
    return [save(f"{root}/study/img/journey.svg", journey()), save(f"{d}/01-write-compile-run.svg", note_compile()),
            save(f"{d}/02-variable-box.svg", note_variable())]
