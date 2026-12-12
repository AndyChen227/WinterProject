# -*- coding: utf-8 -*-
"""每日记录的图：每天三步。输出到 journal/img/daily-loop.svg。"""
from kit import *
from icons import *


def daily_loop():
    b = ""
    steps = [
        (60, "blue", "1", "放好", "今天的代码、笔记、照片", "放进它该在的文件夹"),
        (435, "yellow", "2", "记一格", "打开 journal 这周的页面", "写几行：做了什么、卡在哪"),
        (810, "pink", "3", "推上去", None, "三条命令，GitHub 上就有了"),
    ]
    for i, (x, c, n, name, l1, l2) in enumerate(steps):
        b += card(x, 50, 330, 232, c)
        b += circle(x + 46, 96, 26, mid(c), INK, 3) + T(x + 46, 107, n, 30, 800, INK, "middle")
        b += T(x + 86, 110, name, 38, 800, INK)
        if l1:
            b += T(x + 30, 222, l1, 19, 500, INK, maxw=280)
        else:
            b += rect(x + 26, 198, 278, 36, 10, WHITE, mid(c), 2) + Tm(x + 165, 223, "git add · commit · push", 17, 700, deep(c), "middle")
        b += T(x + 30, 256, l2, 19, 500, SUB, maxw=280)
        if i < 2:
            b += arrow(x + 344, 166, x + 361, 166, INK, 5, 14)
    b += ic_doc(104, 164, 0.7) + ic_doc(150, 164, 0.7, label="</>") + ic_camera(202, 166, 0.7)
    b += arrow(240, 164, 276, 164, FAINT, 4, 10) + ic_folder(322, 164, 1.0)
    b += ic_pencil_note(486, 164, 0.95)
    for i, on in enumerate((1, 1, 1, 0, 0, 0, 0)):
        b += rect(540 + i * 30, 150, 24, 24, 7, mid("green") if on else WHITE, INK, 2.2)
    b += rect(626, 146, 32, 32, 9, "none", deep("pink"), 3, extra='stroke-dasharray="5 4"')
    b += ic_cloud_up(866, 160, 1.0) + mini_face(1066, 160, 30, "joy") + sparkle(1012, 132, 9, "#FFC94D") + sparkle(1116, 138, 7, "#FF9EBB")
    b += arrow(912, 160, 1010, 160, FAINT, 4, 10, dash="3 9")
    b += rect(60, 312, 520, 54, 27, bg("green"), mid("green"), 2.5)
    b += ic_calendar(96, 340, 0.55) + T(124, 347, "周日多一步：更新首页路线图和打卡墙", 19, 600, deep("green"))
    b += rect(620, 312, 520, 54, 27, bg("purple"), mid("purple"), 2.5)
    b += ic_ai(656, 341, 0.55) + T(684, 347, "懒得动手？告诉 Claude 今天做了什么", 19, 600, deep("purple"))
    return frame(1200, 400, b, back="paper", title="每天三步：放好 → 记一格 → 推上去")


def build(root):
    return [save(f"{root}/journal/img/daily-loop.svg", daily_loop())]
