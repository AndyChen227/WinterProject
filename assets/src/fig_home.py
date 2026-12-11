# -*- coding: utf-8 -*-
"""首页的图：横幅、认识一下它、路线图（小车每到一处一张）、仓库地图。输出到 assets/home/。"""
from kit import *
import kit
from icons import *
from levels import LEVELS      # 八关 + 检查站的名字，只在 levels.py 里改


# ───────────────────────── 横幅 ─────────────────────────
def banner():
    b = ""
    b += (sparkle(1120, 66, 17, "#FFC94D", 'class="tw1"') + sparkle(1158, 126, 9, "#FF9EBB", 'class="tw2"')
          + sparkle(500, 62, 10, "#8FD0FF", 'class="tw2"') + sparkle(56, 300, 8, "#FFC94D", 'class="tw1"')
          + sparkle(1090, 316, 12, "#8FD0FF", 'class="tw1"') + sparkle(404, 330, 7, "#FF9EBB", 'class="tw2"'))
    b += ellipse(214, 322, 100, 9, INK, extra='opacity="0.10"')
    b += '<g class="bob">' + mascot(70, 38, 1.2, "happy", shadow=False, halo=12) + "</g>"
    b += bubble(326, 56, 156, 56, "你好呀！", 25, tail="bl")
    for i, h in enumerate((18, 34, 26, 42, 22, 30, 14)):          # 说话时的声波，一跳一跳
        b += rect(410 + i * 12, 156 - h * 0.8, 6, h * 0.8, 2, NEON, extra=f'class="eq" style="animation-delay:{i * 0.13:.2f}s" opacity="0.8"')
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
    o += Tspans(x + 102, y + h / 2 - 4, [(name + " ", INK), (eq, deep(color))], 25, maxw=w - 116)
    o += T(x + 102, y + h / 2 + 26, sub, 17, 500, SUB, maxw=w - 116)
    return o


def _leader(x1, y1, x2, y2, color):
    return (line(x1, y1, x2, y2, WHITE, 7) + line(x1, y1, x2, y2, deep(color), 3, "2 8")
            + circle(x2, y2, 8, mid(color), INK, 3))


def anatomy():
    b = ""
    b += ellipse(600, 410, 150, 12, INK, extra='opacity="0.10"')
    b += mascot(420, 70, 1.5, "happy", shadow=False)
    b += _callout(40, 50, 320, 100, "pink", lambda x, y: ic_mic(x, y, 0.85), "麦克风", "= 耳朵", "听你说话")
    b += _callout(40, 190, 320, 100, "blue", lambda x, y: ic_screen(x, y, 0.85), "屏幕", "= 脸", "显示表情和动画")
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


def _diamond(x, y, r, fill, stroke, sw):
    return path(f"M {x} {y - r} L {x + r} {y} L {x} {y + r} L {x - r} {y} Z", fill, stroke, sw)


ROAD_XS = [160, 258, 356, 470, 584, 698, 812, 926, 1040]     # 九个点：第 1 关、检查站、第 2–8 关


def roadmap(pos):
    """pos：-1 还没出发；0–8 小车在 LEVELS 里的第几个；9 全部完成。"""
    n = len(LEVELS)
    start, finish, ry = 84, 1132, 198
    here = start if pos < 0 else finish if pos >= n else ROAD_XS[pos]
    b = ""
    b += line(56, ry, 1152, ry, "#EAD9C8", 24)
    if here > start:
        b += line(56, ry, here, ry, "#BFE8D1", 24)
    b += line(62, ry, 1146, ry, WHITE, 3, "14 14")
    b += ic_flag(start - 42, ry - 40, 0.62, "#FFC94D") if pos >= 0 else ""
    b += ic_finish(finish + 34, ry - 42, 0.7) if pos < n else ""
    en = kit.LANG == "en"
    s_sub = rowsize([lv[k] for lv in LEVELS for k in ("l1", "l2")], 15, 500, 104)
    s_tag = rowsize([lv["tag"] for lv in LEVELS], 16, 700, 80)
    dy = 18 if en else 0                       # 英文版名字可能拆成两行，下面整体往下挪一点
    for i, lv in enumerate(LEVELS):
        x = ROAD_XS[i]
        stop = lv["stars"] == 0                     # 检查站画成菱形，和八关区分开
        state = "done" if i < pos else "now" if i == pos else "todo"
        if state == "done":
            b += ic_check(x, ry, 16)
            pc, ink, sub = "green", INK, SUB
        elif state == "now":
            b += circle(x, ry, 22, "none", mid("pink"), 3, extra='class="ping"')
            b += _diamond(x, ry, 19, WHITE, mid("pink"), 7) if stop else circle(x, ry, 17, WHITE, mid("pink"), 7)
            pc, ink, sub = "pink", INK, SUB
        else:
            b += _diamond(x, ry, 16, WHITE, "#D8CCC2", 5) if stop else circle(x, ry, 15, WHITE, "#D8CCC2", 5)
            pc, ink, sub = "gray", SUB, "#A2958C"
        w = tw(lv["tag"], s_tag, 700, maxw=80) + 26
        if stop:
            b += path(chamfer(x - w / 2, 233, w, 30, 8), WHITE, mid(pc), 2.5, extra='stroke-dasharray="5 4"')
            b += T(x, 254, lv["tag"], s_tag, 700, deep(pc), "middle", maxw=80)
        else:
            b += pill(x, 248, lv["tag"], pc, s_tag, 13, h=30, solid=state != "todo")
        names = wrap(lv["name"], 17, 800, 100) if en else [lv["name"]]
        if len(names) == 1:
            b += T(x, 292 + dy / 2, names[0], 17 if en else 20, 800, ink, "middle", maxw=104)
        else:
            b += T(x, 286, names[0], 17, 800, ink, "middle", maxw=104) + T(x, 305, names[1], 17, 800, ink, "middle", maxw=104)
        b += (T(x, 319 + dy, lv["l1"], s_sub, 500, sub, "middle", maxw=104)
              + T(x, 341 + dy, lv["l2"], s_sub, 500, sub, "middle", maxw=104))
    at_stop = 0 <= pos < n and LEVELS[pos]["stars"] == 0
    face = "happy" if pos < 0 else "star" if pos >= n else "glasses" if at_stop else "fire"
    word = "准备出发" if pos < 0 else "全部完成！" if pos >= n else "现在在这"
    b += mascot(here - 60, ry - 122, 0.5, face, shadow=False, halo=14)
    b += _tag(here, 22, word, "pink")
    lx = 60
    for label, fill, stroke in (("做完了", mid("green"), INK), ("正在做", mid("pink"), INK), ("还没到", WHITE, "#D8CCC2")):
        b += circle(lx + 8, 380 + dy, 8, fill, stroke, 3) + T(lx + 24, 386 + dy, label, 16, 500, SUB)
        lx += max(100, tw(label, 16) + 48)
    b += _diamond(lx + 8, 380 + dy, 8, WHITE, "#D8CCC2", 3) + T(lx + 24, 386 + dy, "检查站：不写代码，只验货", 16, 500, SUB)
    b += T(1140, 386 + dy, "每一关要做什么，写在 plan/ 里对应的那一页", 16, 500, "#A2958C", "end")
    name = "还没出发" if pos < 0 else "全部完成" if pos >= n else f"现在在{LEVELS[pos]['tag']}「{LEVELS[pos]['name']}」"
    return frame(1200, 410 + dy, b, back="paper", title=f"小车路线图：{name}")


# ───────────────────────── 仓库地图 ─────────────────────────
def _chev(cx, cy):
    return path(f"M {cx - 5} {cy - 9} l 9 9 l -9 9", "none", FAINT, 4.5)


def repo_map():
    b = ""
    # 第一排：图解
    b += card(60, 44, 1080, 96, "blue")
    b += circle(118, 92, 34, WHITE, INK, 3) + ic_book(118, 92, 0.95)
    b += T(170, 104, "图解", 34, 800, deep("blue")) + Tm(186 + tw("图解", 34, 800), 101, "docs/", 20, 700, INK)
    b += T(1112, 100, "第一次来先看这里：四张图看懂小车", 19, 500, SUB, "end")
    # 第二排：动手的五步
    row = [
        ("计划", "plan/", "一关一页，做完打勾", "pink", lambda x, y: ic_flag(x + 4, y + 2, 0.8)),
        ("采购", "bom/", "买什么、多少钱", "orange", lambda x, y: ic_cart(x + 1, y, 0.8)),
        ("硬件", "hardware/", "怎么接线、怎么供电", "green", lambda x, y: ic_chip(x, y, 0.8)),
        ("固件", "firmware/", "小车上的程序", "purple", lambda x, y: mini_face(x, y + 5, 25, "happy")),
        ("服务", "server/", "电脑上的 AI", "gray", lambda x, y: ic_laptop(x, y, 0.8)),
    ]
    for i, (zh, folder, sub, c, icon) in enumerate(row):
        x = 60 + i * 221
        b += card(x, 176, 196, 168, c)
        b += circle(x + 44, 222, 30, WHITE, INK, 3) + icon(x + 44, 222)
        b += T(x + 86, 234, zh, 32, 800, deep(c), maxw=100)
        b += Tm(x + 18, 290, folder, 19, 700, INK) + T(x + 18, 320, sub, 16, 500, SUB, maxw=164)
        if i < 4:
            b += _chev(x + 208.5, 260)
    # 第三排：记录
    b += card(60, 380, 1080, 96, "yellow")
    b += circle(118, 428, 34, WHITE, INK, 3) + ic_calendar(118, 430, 0.92)
    jx = 186 + tw("记录", 34, 800)
    b += T(170, 440, "记录", 34, 800, deep("yellow")) + Tm(jx, 437, "journal/", 20, 700, INK)
    b += T(jx + 128, 437, "每天做了什么 + 踩过的坑", 19, 500, SUB)
    for i in range(7):
        x = 812 + i * 44
        on = i in (0, 1, 3, 4)
        b += rect(x, 411, 34, 34, 10, mid("green") if on else WHITE, INK, 2.5)
        if on:
            b += path(f"M {x + 8} 429 l 7 7 l 11 -13", "none", WHITE, 3.5)
    # 第四排：两个小的
    b += rect(60, 508, 440, 58, 29, bg("purple"), mid("purple"), 2.5)
    sx = 136 + tw("学习", 22, 800)
    b += ic_puzzle(98, 538, 0.5) + T(126, 546, "学习", 22, 800, deep("purple")) + Tm(sx, 545, "study/", 18, 700, INK)
    b += T(sx + 78, 545, "辅助：课程笔记和刷题", 16, 500, SUB, maxw=480 - sx - 78)
    b += rect(520, 508, 380, 58, 29, bg("green"), mid("green"), 2.5)
    ax = 596 + tw("图库", 22, 800)
    b += ic_palette(558, 538, 0.55) + T(586, 546, "图库", 22, 800, deep("green")) + Tm(ax, 545, "assets/", 18, 700, INK)
    b += T(ax + 86, 545, "贴纸和插图", 16, 500, SUB, maxw=884 - ax - 86)
    b += T(1140, 534, "每个文件夹点进去", 16, 500, "#A2958C", "end") + T(1140, 556, "第一眼都是一页 README", 16, 500, "#A2958C", "end")
    return frame(1200, 600, b, back="paper", title="仓库地图：docs 图解，plan 计划，bom 采购，hardware 硬件，firmware 固件，server 服务，journal 记录，study 学习，assets 图库")


def build(root):
    d = f"{root}/assets/home"
    out = [save(f"{d}/banner.svg", banner()), save(f"{d}/anatomy.svg", anatomy()), save(f"{d}/repo-map.svg", repo_map())]
    out.append(save(f"{d}/roadmap/at-start.svg", roadmap(-1)))
    for i, lv in enumerate(LEVELS):
        out.append(save(f"{d}/roadmap/at-{lv['key']}.svg", roadmap(i)))
    out.append(save(f"{d}/roadmap/finished.svg", roadmap(len(LEVELS))))
    return out
