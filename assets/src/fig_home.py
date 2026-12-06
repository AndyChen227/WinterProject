# -*- coding: utf-8 -*-
"""首页的图：横幅、认识一下它、路线图（每一站一张）、仓库地图。输出到 assets/home/。"""
from kit import *
from icons import *

# 六个阶段：编号、名字、做完之后（两行）。plan/ 里的页面和这里一一对应。
STAGES = [
    ("L0", "硬件验收", "元件到齐", "面包板上全亮"),
    ("L1", "上手", "自己点灯", "读按键 看串口"),
    ("L2", "表情 + 电机", "屏幕做表情", "轮子转起来"),
    ("L3", "听和说", "能录能播", "接上 AI 对话"),
    ("L4", "语音控制 + 上车", "听指令行动", "装车满桌跑"),
    ("L5", "完善", "唤醒词 传感器", "越来越像宠物"),
]


# ───────────────────────── 横幅 ─────────────────────────
def banner():
    b = ""
    b += (sparkle(1120, 66, 17, "#FFC94D", 'class="tw1"') + sparkle(1158, 126, 9, "#FF9EBB", 'class="tw2"')
          + sparkle(500, 62, 10, "#8FD0FF", 'class="tw2"') + sparkle(56, 300, 8, "#FFC94D", 'class="tw1"')
          + sparkle(1090, 316, 12, "#8FD0FF", 'class="tw1"') + sparkle(404, 330, 7, "#FF9EBB", 'class="tw2"'))
    b += ellipse(214, 322, 100, 9, INK, extra='opacity="0.10"')
    b += '<g class="bob">' + mascot(70, 38, 1.2, "happy", shadow=False, halo=12) + "</g>"
    b += bubble(326, 56, 156, 56, "你好呀！", 25, tail="bl")
    b += T(520, 172, "AI 电子宠物小车", 66, 800, INK)
    b += T(523, 224, "会聊天 · 会做表情 · 会到处跑的桌面小伙伴", 26, 500, SUB)
    x = 522
    for label, c in (("ESP32-S3", "pink"), ("C + FreeRTOS", "blue"), ("大模型对话", "yellow")):
        w = tw(label, 20, 700) + 40
        b += rect(x, 258, w, 42, 21, WHITE, mid(c), 3) + T(x + w / 2, 286, label, 20, 700, deep(c), "middle")
        x += w + 14
    return frame(1200, 360, b, back="soft", animate=True, title="AI 电子宠物小车：会聊天、会做表情、会到处跑的桌面小伙伴")


# ───────────────────────── 认识一下它 ─────────────────────────
def _callout(x, y, w, h, color, icon, name, eq, sub):
    o = card(x, y, w, h, color)
    o += circle(x + 54, y + h / 2, 34, WHITE, INK, 3) + icon(x + 54, y + h / 2)
    o += Tspans(x + 102, y + h / 2 - 4, [(name + " ", INK), (eq, deep(color))], 25)
    o += T(x + 102, y + h / 2 + 26, sub, 17, 500, SUB)
    return o


def _leader(x1, y1, x2, y2, color):
    return (line(x1, y1, x2, y2, WHITE, 7) + line(x1, y1, x2, y2, deep(color), 3, "2 8")
            + circle(x2, y2, 8, mid(color), INK, 3))


def anatomy():
    b = ""
    b += ellipse(600, 410, 150, 12, INK, extra='opacity="0.10"')
    b += mascot(420, 70, 1.5, "happy", shadow=False)
    b += _callout(40, 50, 320, 100, "pink", lambda x, y: ic_mic(x, y, 0.85), "麦克风", "= 耳朵", "听你说话")
    b += _callout(40, 190, 320, 100, "blue", lambda x, y: ic_screen(x, y, 0.85), "屏幕", "= 脸", "显示表情，住着看板娘小橙")
    b += _callout(40, 330, 320, 100, "purple", lambda x, y: ic_wheel(x, y, 0.85), "电机 ×2", "= 腿", "前进、后退、原地转圈")
    b += _leader(360, 100, 528, 126, "pink") + _leader(360, 240, 526, 226, "blue") + _leader(360, 380, 484, 368, "purple")
    b += _callout(840, 70, 320, 100, "green", lambda x, y: ic_chip(x, y, 0.85), "ESP32-S3", "= 大脑", "巴掌大的开发板，指挥全身")
    b += _leader(840, 120, 676, 150, "green")
    b += _callout(840, 300, 320, 100, "gray", lambda x, y: ic_laptop(x, y, 0.85), "电脑上的大模型", "", "真正「思考」的那部分")
    b += arrow(1000, 186, 1000, 288, deep("green"), 4, 12, dash="3 9", both=True)
    b += circle(1000, 237, 30, PAPER, mid("green"), 3) + ic_wifi(1000, 230, 0.72)
    b += T(1044, 244, "Wi-Fi", 19, 700, deep("green"))
    b += _callout(270, 480, 320, 92, "yellow", lambda x, y: ic_speaker(x, y, 0.85), "喇叭", "= 嘴巴", "把回答说出来")
    b += _callout(610, 480, 320, 92, "orange", lambda x, y: ic_battery(x, y, 0.85), "电池", "= 肚子", "7.4 V 锂电池，不用插线")
    b += _leader(470, 480, 594, 356, "yellow") + _leader(740, 480, 668, 392, "orange")
    return frame(1200, 600, b, back="paper", title="认识小车：麦克风是耳朵，屏幕是脸，喇叭是嘴巴，电机是腿，电池是肚子，ESP32-S3 是大脑")


# ───────────────────────── 路线图 ─────────────────────────
def _tag(cx, y, text, color):
    w = tw(text, 17, 700) + 30
    return (path(f"M {cx - 9} {y + 34} L {cx} {y + 46} L {cx + 9} {y + 34} Z", WHITE, INK, 3)
            + rect(cx - w / 2, y, w, 36, 18, WHITE, INK, 3) + rect(cx - 8, y + 30, 16, 6, 0, WHITE)
            + T(cx, y + 24, text, 17, 700, deep(color), "middle"))


def roadmap(pos):
    """pos：-1 还没出发；0–5 正在做第几站；6 全部完成。"""
    xs = [216 + i * 160 for i in range(6)]
    start, finish, ry = 86, 1132, 198
    here = start if pos < 0 else finish if pos > 5 else xs[pos]
    b = ""
    b += line(60, ry, 1150, ry, "#EAD9C8", 24)
    if here > start:
        b += line(60, ry, here, ry, "#BFE8D1", 24)
    b += line(66, ry, 1144, ry, WHITE, 3, "14 14")
    b += ic_flag(start - 42, ry - 40, 0.62, "#FFC94D") if pos >= 0 else ""
    b += ic_finish(finish + 34, ry - 42, 0.7) if pos <= 5 else ""
    for i, (code, name, l1, l2) in enumerate(STAGES):
        x = xs[i]
        state = "done" if i < pos else "now" if i == pos else "todo"
        if state == "done":
            b += ic_check(x, ry, 16)
            pc, solid, ink, sub = "green", True, INK, SUB
        elif state == "now":
            b += circle(x, ry, 17, WHITE, mid("pink"), 7)
            pc, solid, ink, sub = "pink", True, INK, SUB
        else:
            b += circle(x, ry, 15, WHITE, "#D8CCC2", 5)
            pc, solid, ink, sub = "gray", False, SUB, "#A2958C"
        b += pill(x, 248, code, pc, 19, 18, solid=solid)
        b += T(x, 292, name, 20, 800, ink, "middle")
        b += T(x, 320, l1, 16, 500, sub, "middle") + T(x, 343, l2, 16, 500, sub, "middle")
    face = "happy" if pos < 0 else "star" if pos > 5 else "fire"
    word = "准备出发" if pos < 0 else "全部完成！" if pos > 5 else "现在在这"
    b += mascot(here - 60, ry - 122, 0.5, face, shadow=False, halo=14)
    b += _tag(here, 22, word, "pink")
    lx = 60
    for label, fill, stroke in (("做完了", mid("green"), INK), ("正在做", mid("pink"), INK), ("还没到", WHITE, "#D8CCC2")):
        b += circle(lx + 8, 380, 8, fill, stroke, 3) + T(lx + 24, 386, label, 16, 500, SUB)
        lx += 100
    b += T(1140, 386, "每一站要做什么，写在 plan/ 里对应的那一页", 16, 500, "#A2958C", "end")
    name = "还没出发" if pos < 0 else "全部完成" if pos > 5 else f"正在做 {STAGES[pos][0]} {STAGES[pos][1]}"
    return frame(1200, 410, b, back="paper", title=f"小车路线图：{name}")


# ───────────────────────── 仓库地图 ─────────────────────────
def _chev(cx, cy):
    return path(f"M {cx - 5} {cy - 9} l 9 9 l -9 9", "none", FAINT, 4.5)


def repo_map():
    b = ""
    # 第一排：图解
    b += card(60, 44, 1080, 96, "blue")
    b += circle(118, 92, 34, WHITE, INK, 3) + ic_book(118, 92, 0.95)
    b += T(170, 104, "图解", 34, 800, deep("blue")) + Tm(252, 101, "docs/", 20, 700, INK)
    b += T(1112, 100, "第一次来先看这里：四张图看懂小车", 19, 500, SUB, "end")
    # 第二排：动手的五步
    row = [
        ("计划", "plan/", "一站一页，做完打勾", "pink", lambda x, y: ic_flag(x + 4, y + 2, 0.8)),
        ("采购", "bom/", "买什么、多少钱", "orange", lambda x, y: ic_cart(x + 1, y, 0.8)),
        ("硬件", "hardware/", "怎么接线、怎么供电", "green", lambda x, y: ic_chip(x, y, 0.8)),
        ("固件", "firmware/", "小车上的程序", "purple", lambda x, y: mini_face(x, y + 5, 25, "happy")),
        ("服务", "server/", "电脑上的 AI", "gray", lambda x, y: ic_laptop(x, y, 0.8)),
    ]
    for i, (zh, folder, sub, c, icon) in enumerate(row):
        x = 60 + i * 221
        b += card(x, 176, 196, 168, c)
        b += circle(x + 44, 222, 30, WHITE, INK, 3) + icon(x + 44, 222)
        b += T(x + 86, 234, zh, 32, 800, deep(c))
        b += Tm(x + 18, 290, folder, 19, 700, INK) + T(x + 18, 320, sub, 16, 500, SUB)
        if i < 4:
            b += _chev(x + 208.5, 260)
    # 第三排：记录
    b += card(60, 380, 1080, 96, "yellow")
    b += circle(118, 428, 34, WHITE, INK, 3) + ic_calendar(118, 430, 0.92)
    b += T(170, 440, "记录", 34, 800, deep("yellow")) + Tm(252, 437, "journal/", 20, 700, INK)
    b += T(380, 437, "每天做了什么 + 踩过的坑", 19, 500, SUB)
    for i in range(7):
        x = 812 + i * 44
        on = i in (0, 1, 3, 4)
        b += rect(x, 411, 34, 34, 10, mid("green") if on else WHITE, INK, 2.5)
        if on:
            b += path(f"M {x + 8} 429 l 7 7 l 11 -13", "none", WHITE, 3.5)
    # 第四排：两个小的
    b += rect(60, 508, 440, 58, 29, bg("purple"), mid("purple"), 2.5)
    b += ic_puzzle(98, 538, 0.5) + T(126, 546, "学习", 22, 800, deep("purple")) + Tm(180, 545, "study/", 18, 700, INK)
    b += T(258, 545, "辅助：课程笔记和刷题", 16, 500, SUB)
    b += rect(520, 508, 380, 58, 29, bg("green"), mid("green"), 2.5)
    b += ic_palette(558, 538, 0.55) + T(586, 546, "图库", 22, 800, deep("green")) + Tm(640, 545, "assets/", 18, 700, INK)
    b += T(726, 545, "贴纸和插图", 16, 500, SUB)
    b += T(1140, 534, "每个文件夹点进去", 16, 500, "#A2958C", "end") + T(1140, 556, "第一眼都是一页 README", 16, 500, "#A2958C", "end")
    return frame(1200, 600, b, back="paper", title="仓库地图：docs 图解，plan 计划，bom 采购，hardware 硬件，firmware 固件，server 服务，journal 记录，study 学习，assets 图库")


def build(root):
    d = f"{root}/assets/home"
    out = [save(f"{d}/banner.svg", banner()), save(f"{d}/anatomy.svg", anatomy()), save(f"{d}/repo-map.svg", repo_map())]
    out.append(save(f"{d}/roadmap/at-start.svg", roadmap(-1)))
    for i in range(6):
        out.append(save(f"{d}/roadmap/at-L{i}.svg", roadmap(i)))
    out.append(save(f"{d}/roadmap/finished.svg", roadmap(6)))
    return out
