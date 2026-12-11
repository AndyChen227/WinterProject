# -*- coding: utf-8 -*-
"""计划用的图：台阶总览，每一关一张卡片（用到什么 + 学什么 = 看到什么）。输出到 plan/img/。"""
from kit import *
import kit
from icons import *
from levels import LEVELS, REAL
import fig_bom as P        # 零件小画，和采购清单那张货架图是同一套


def _speaker(): return g(P.p_speaker(), "translate(-7 0)")       # 喇叭的线往右伸，往左挪一点才居中


def _stars(cx, cy, n, r=7.5, more=False):
    """一排星星，(cx, cy) 是这一排的中心。more=True 时后面跟一个「起」。"""
    gap = r * 2.35
    x0 = cx - (n - 1) * gap / 2 - (9 if more else 0)
    o = "".join(star(x0 + i * gap, cy, r, "#FFC94D", INK, 1.8) for i in range(n))
    if more:
        o += T(x0 + (n - 1) * gap + r + 5, cy + 5, "起", 13, 700, SUB)
    return o


# ───────────────────────── 台阶总览 ─────────────────────────
def stairs():
    x0, sw_, ground = 152, 126, 500
    top = lambda i: 372 - i * 36
    b = ""
    # 左上角：一句话 + 图例
    b += T(56, 82, "一关一关往上走", 34, 800, INK)
    b += T(58, 118, "每一关只学一样新东西，做完都有看得见的成果", 17, 500, SUB)
    b += rect(58, 140, 62, 28, 14, WHITE, mid("green"), 2.5) + T(89, 160, "GPIO", 15, 700, deep("green"), "middle")
    b += T(130, 160, "这一关新学的", 15, 500, SUB)
    b += _stars(272, 154, 2) + T(298, 160, "难度", 15, 500, SUB)
    # 地面
    b += line(30, ground, 1170, ground, INK, 3)
    # 八级台阶
    for i, lv in enumerate(REAL):
        x, t, c = x0 + i * sw_, top(i), lv["color"]
        d = (f"M {x} {ground} V {t + 14} Q {x} {t} {x + 14} {t} H {x + sw_ - 14} "
             f"Q {x + sw_} {t} {x + sw_} {t + 14} V {ground} Z")
        b += path(d, mid(c), INK, 3) + rect(x + 1.5, t + 16, sw_ - 3, ground - t - 17.5, 0, bg(c))
        cx = x + sw_ / 2
        b += circle(cx, t, 20, WHITE, INK, 3) + T(cx, t + 8, lv["key"], 23, 800, deep(c), "middle")
        names = wrap(lv["name"], 18, 800, sw_ - 16)
        k = 0 if len(names) == 1 else 20                  # 英文名字拆成两行时，下面往下挪
        for j, nm in enumerate(names):
            b += T(cx, t + 54 + j * 21, nm, 20 if k == 0 and kit.LANG != "en" else 18, 800, INK, "middle", maxw=sw_ - 12)
        w = tw(lv["skill"], 15, 700, maxw=sw_ - 30) + 24
        b += rect(cx - w / 2, t + 68 + k, w, 28, 14, WHITE, mid(c), 2.5) + T(cx, t + 88 + k, lv["skill"], 15, 700, deep(c), "middle", maxw=sw_ - 30)
        b += _stars(cx, t + 114 + k, lv["stars"], more=lv["key"] == "8")
    # 检查站的小路牌：插在第 1 关和第 2 关之间
    px = x0 + sw_ - 22
    b += line(px, top(0), px, top(0) - 44, INK, 3.5)
    sw2 = max(112, tw("检查站 · 验货", 14, 700, maxw=150) + 24)
    b += rect(px - sw2 / 2, top(0) - 70, sw2, 30, 15, WHITE, INK, 2.5, extra='stroke-dasharray="6 4"')
    b += T(px, top(0) - 49, "检查站 · 验货", 14, 700, INK, "middle", maxw=150)
    # 起点的小车，终点的旗
    b += mascot(22, ground - 113, 0.5, "fire", shadow=False)
    b += bubble(24, 326, 104, 40, "出发！", 20, tail="bl")
    b += ic_finish(x0 + 8 * sw_ - 24, top(7) - 27, 0.9)
    b += (sparkle(984, 92, 13, "#FFC94D", 'class="tw1"') + sparkle(764, 148, 9, "#FF9EBB", 'class="tw2"')
          + sparkle(620, 196, 8, "#8FD0FF", 'class="tw1"') + sparkle(1034, 50, 7, "#8FD0FF", 'class="tw2"')
          + sparkle(872, 118, 7, "#FFC94D", 'class="tw2"'))
    b += T(1168, 530, "上一关没做稳，不开下一关", 16, 500, "#A2958C", "end")
    b += T(34, 530, "从这里出发", 16, 500, "#A2958C")
    return frame(1200, 552, b, back="paper", animate=True,
                 title="八关台阶：会亮、有脸、会动、会听会说、会聊天、听指挥、下地跑、像宠物，一关只学一样新东西")


# ───────────────────────── 关卡卡片的骨架 ─────────────────────────
PX, PW, PY, PH = [36, 424, 838], [342, 368, 326], 62, 236


def _head(x, text, c):
    w = tw(text, 17, 800) + 32
    return rect(x + 20, PY - 17, w, 34, 17, mid(c)) + T(x + 20 + w / 2, PY + 6, text, 17, 800, INK if c == "yellow" else WHITE, "middle")


def _parts_panel(c, items, note):
    x, w, n = PX[0], PW[0], len(items)
    s = {1: 1.25, 2: 1.12, 3: 0.95, 4: 0.76}[n]
    cell = (w - 28) / n
    b = card(x, PY, w, PH, "white") + _head(x, "这一关用到", c)
    b += rect(x + 18, PY + 138, w - 36, 8, 4, WHITE, INK, 2.5)
    for i, (fn, name) in enumerate(items):
        cx = x + 14 + cell * (i + 0.5)
        b += g(fn(), f"translate({cx:.1f} {PY + 92}) scale({s})")
        b += T(cx, PY + 172, name, rowsize([nm for _, nm in items], 15 if n > 3 else 16, 700, cell - 8), 700, INK, "middle", maxw=cell - 8)
    b += T(x + w / 2, PY + 210, note, 15, 500, SUB, "middle", maxw=w - 30)
    return b


def _concept_panel(c, name, full, text, diagram, head="只学一样新东西"):
    x, w = PX[1], PW[1]
    b = card(x, PY, w, PH, c) + _head(x, head, c)
    b += T(x + 26, PY + 64, name, 34, 800, deep(c))
    if full:
        b += T(x + 26 + tw(name, 34, 800) + 12, PY + 62, full, 16, 600, SUB)
    b += T(x + 26, PY + 94, text, 16, 600, INK, maxw=w - 44)
    b += g(diagram(c), f"translate({x + 20} {PY + 110})")       # 小图：328 × 112
    return b


def _scene_panel(c, scene, cap1, cap2):
    x, w = PX[2], PW[2]
    b = card(x, PY, w, PH, "white") + _head(x, "做完你会看到", c)
    b += g(scene(c), f"translate({x + 14} {PY + 26})")          # 小画：298 × 146
    b += (T(x + w / 2, PY + PH - 36, cap1, 16, 800, INK, "middle", maxw=w - 24)
          + T(x + w / 2, PY + PH - 13, cap2, 15, 500, SUB, "middle", maxw=w - 24))
    return b


def _card(lv, parts, concept, scene):
    c = lv["color"]
    cy = PY + PH / 2
    b = _parts_panel(c, *parts) + _concept_panel(c, *concept) + _scene_panel(c, *scene)
    px = (PX[0] + PW[0] + PX[1]) / 2
    b += line(px - 10, cy, px + 10, cy, INK, 5) + line(px, cy - 10, px, cy + 10, INK, 5)
    ax = PX[1] + PW[1]
    b += arrow(ax + 10, cy, ax + 36, cy, INK, 5, 12)
    title = f"{lv['tag']} · {lv['name']}"
    b += T(1164, 34, title, 16, 700, FAINT, "end")
    if lv["stars"]:
        b += _stars(1164 - tw(title, 16, 700) - 16 - (lv["stars"] - 1) * 7.5, 28, lv["stars"], 6.4)
    return frame(1200, 334, b, back="paper", animate=True,
                 title=f"{title}：{parts[1]}；{concept[0]}，{concept[2]}；做完你会看到：{scene[1]}，{scene[2]}")


def _lab(cx, cy, text, color, size=13):
    """压在线上的小标签。"""
    w = tw(text, size, 800) + 18
    return rect(cx - w / 2, cy - 12, w, 24, 12, WHITE, color, 2) + T(cx, cy + size * 0.37, text, size, 800, color, "middle")


def _wave(x, y, w, h, duty, cycles, color, sw=3.5):
    """方波。duty 是一个周期里「开」占多少。"""
    per = w / cycles
    d = f"M {x} {y + h}"
    for _ in range(cycles):
        d += f" v {-h} h {per * duty:.1f} v {h} h {per * (1 - duty):.1f}"
    return path(d, "none", color, sw)


def _chev(cx, cy, color=FAINT):
    return path(f"M {cx - 4} {cy - 7} l 7 7 l -7 7", "none", color, 3.5)


# ───────────────────────── 第 1 关 · 会亮 ─────────────────────────
def d_gpio(c):
    D = deep(c)
    b = pill(34, 24, "输出", "white", 15, 12, h=28) + _wave(74, 12, 96, 24, 0.5, 3, D)
    b += arrow(182, 24, 204, 24, INK, 3.5, 9) + ic_led(232, 28, 0.62) + T(262, 30, "灯亮灭", 15, 700, INK)
    b += pill(34, 84, "输入", "white", 15, 12, h=28) + ic_button(104, 86, 0.62)
    b += arrow(140, 84, 162, 84, INK, 3.5, 9)
    b += rect(172, 69, 66, 30, 9, WHITE, INK, 2.5) + Tm(205, 90, "0 / 1", 15, 700, D, "middle")
    b += T(250, 90, "按没按", 15, 700, INK)
    return b


def s_light(c):
    b = ic_button(40, 42, 0.8) + T(40, 84, "按一下", 14, 700, SUB, "middle") + arrow(80, 40, 104, 40, INK, 3.5, 9)
    for i, f in enumerate(("#FF9EBB", "#FFC94D", "#8FD0FF")):
        b += ic_led(140 + i * 56, 44, 0.62, f)
        if i < 2:
            b += _chev(168 + i * 56, 44)
    b += T(196, 84, "灯换颜色", 14, 700, SUB, "middle")
    b += rect(14, 96, 270, 50, 10, SCREEN, INK, 2.5)
    b += Tm(28, 117, "I (328) pet: hello!", 13, 600, "#7FD6A8") + Tm(28, 136, "> led blue", 13, 600, WHITE)
    return b


# ───────────────────────── 检查站 · 验货 ─────────────────────────
def d_checkout(c):
    b = ic_doc(48, 44, 1.0, label=".bin") + T(48, 100, "小智固件", 15, 700, INK, "middle")
    b += arrow(96, 44, 182, 44, INK, 4, 11) + _lab(138, 44, "烧进去", INK, 14)
    b += g(P.p_mcu(), "translate(256 44) scale(1.12)") + T(256, 100, "你的开发板", 15, 700, INK, "middle")
    return b


def s_checkout(c):
    b = ""
    rows = ((ic_screen, "屏幕亮了，有表情"), (ic_mic, "对它说话，听得懂"), (ic_speaker, "喇叭里有回答"))
    for i, (ic, text) in enumerate(rows):
        y = 24 + i * 50
        b += circle(30, y, 21, WHITE, INK, 2.5) + ic(30, y, 0.5) + T(64, y + 6, text, 16, 700, INK) + ic_check(276, y, 12)
    return b


# ───────────────────────── 第 2 关 · 有脸 ─────────────────────────
def d_spi(c):
    D = deep(c)
    b = ""
    for y, label, dash in ((20, "SCK 打拍子", None), (54, "MOSI 送画面", "14 14"), (88, "CS 喊它听", None)):
        b += line(66, y, 258, y, D, 4, dash, 'class="roll"' if dash else "") + _lab(162, y, label, D)
    b += ic_chip(34, 54, 0.85) + ic_screen(294, 54, 0.9)
    return b


def s_face(c):
    b = ""
    for i, (face, name) in enumerate((("happy", "开心"), ("sleepy", "困"), ("think", "思考"))):
        cx = 52 + i * 97
        b += mini_face(cx, 66, 38, face, blink=i == 0) + T(cx, 132, name, 15, 700, INK, "middle")
        if i < 2:
            b += _chev(cx + 49, 70)
    return b


# ───────────────────────── 第 3 关 · 会动 ─────────────────────────
def d_pwm(c):
    D = deep(c)
    b = ""
    for y, duty, text in ((4, 0.25, "开 25% = 慢"), (62, 0.75, "开 75% = 快")):
        b += rect(0, y, 212, 44, 12, WHITE) + _wave(14, y + 10, 184, 24, duty, 4, D)
        b += T(226, y + 28, text, 15, 800, INK)
    return b


def _topcar(cx, cy, left, right):
    """从上往下看的小车。left / right：+1 这个轮子往前转，-1 往后转。"""
    b = rect(cx - 27, cy - 16, 11, 32, 5, WHEEL, INK, 2.5) + rect(cx + 16, cy - 16, 11, 32, 5, WHEEL, INK, 2.5)
    b += rect(cx - 17, cy - 23, 34, 46, 10, CREAM, INK, 2.5) + circle(cx, cy - 8, 9, SCREEN)
    for side, d in ((-1, left), (1, right)):
        x = cx + side * 37
        b += arrow(x, cy + 13 * d, x, cy - 13 * d, deep("purple"), 3.8, 8)
    return b


def s_motion(c):
    b = ""
    for i, (l, r, name) in enumerate(((1, 1, "前进"), (-1, -1, "后退"), (1, -1, "原地转圈"))):
        cx = 47 + i * 102
        b += rect(cx - 47, 14, 94, 92, 16, bg("purple")) + _topcar(cx, 60, l, r) + T(cx, 130, name, 15, 700, INK, "middle")
    return b


# ───────────────────────── 第 4 关 · 会听会说 ─────────────────────────
def d_i2s(c):
    D = deep(c)
    f = lambda x: 44 - 30 * math.sin((x - 6) / 132 * math.pi * 3)
    b = rect(0, 4, 144, 80, 12, WHITE)
    b += line(6, 44, 138, 44, FAINT, 2, "3 5")
    b += path("M " + " L ".join(f"{x} {f(x):.1f}" for x in range(6, 139, 3)), "none", mid(c), 3.5)
    for x in range(12, 139, 14):
        b += line(x, 44, x, f(x), D, 2) + circle(x, f(x), 3.6, D)
    b += T(72, 104, "声音的波", 14, 700, SUB, "middle") + arrow(152, 44, 174, 44, INK, 3.5, 9)
    for i, v in enumerate(("12", "87", "-45", "3")):
        x = 184 + i * 36
        b += rect(x, 28, 34, 32, 7, WHITE, INK, 2.5) + Tm(x + 17, 49, v, 13, 700, D, "middle")
    b += T(255, 104, "一格一个数", 14, 700, SUB, "middle")
    return b


def s_voice(c):
    b = circle(40, 56, 31, WHITE, INK, 3) + ic_mic(40, 56, 0.85) + T(40, 116, "录", 15, 700, INK, "middle")
    b += rect(90, 30, 118, 52, 16, bg("pink"), INK, 2.5)
    for i, h in enumerate((10, 20, 32, 22, 36, 14, 28, 34, 18, 24, 10)):
        b += line(104 + i * 9, 56 - h / 2, 104 + i * 9, 56 + h / 2, deep("pink"), 4)
    b += T(149, 116, "3 秒", 15, 800, INK, "middle")
    b += circle(258, 56, 31, WHITE, INK, 3) + ic_speaker(256, 56, 0.85) + T(258, 116, "播", 15, 700, INK, "middle")
    b += _chev(80, 56, INK) + _chev(218, 56, INK)
    return b


# ───────────────────────── 第 5 关 · 会聊天 ─────────────────────────
def d_wifi(c):
    D = deep("green")
    b = arrow(82, 36, 240, 36, D, 4, 11) + _lab(160, 36, "你的录音", D)
    b += arrow(240, 72, 82, 72, D, 4, 11) + _lab(160, 72, "它的回答", D)
    b += mini_face(40, 54, 27, "happy") + ic_laptop(286, 52, 0.95)
    b += T(40, 106, "小车", 14, 700, SUB, "middle") + T(286, 106, "电脑", 14, 700, SUB, "middle")
    return b


def s_chat(c):
    b = bubble(8, 6, 136, 40, "今天好累啊", 17, tail="bl")
    b += circle(46, 108, 32, bg("blue"), INK, 2.5) + ic_person(46, 110, 0.85)
    b += mascot(186, 46, 0.44, "joy", shadow=False)
    b += bubble(150, 0, 112, 38, "辛苦啦！", 17, tail="br")
    return b


# ───────────────────────── 第 6 关 · 听指挥 ─────────────────────────
def d_rtos(c):
    b = ""
    lw = 62 if kit.LANG == "en" else 40          # 英文的任务名长一点，左边多留点地方
    for i, (name, lc) in enumerate((("音频", "pink"), ("网络", "green"), ("显示", "yellow"), ("电机", "purple"))):
        y = 2 + i * 28
        b += T(0, y + 16, name, 14, 800, INK)
        b += rect(lw, y, 258 - lw, 22, 11, WHITE, INK, 2.2)
        b += line(lw + 14, y + 11, 244, y + 11, mid(lc), 9, "14 14", 'class="roll"')
    b += path("M 268 4 q 10 0 10 10 v 30 q 0 10 9 10 q -9 0 -9 10 v 30 q 0 10 -10 10", "none", SUB, 2.5)
    for i, ch in enumerate(["all", "at", "once"] if kit.LANG == "en" else "同时跑"):
        b += T(308, 38 + i * 20, ch, 16, 800, INK, "middle")
    return b


def s_command(c):
    b = bubble(4, 4, 138, 40, "转个圈吧！", 18, tail="bl")
    b += mascot(152, 34, 0.5, "star", rot=10, shadow=False)
    b += carrow(150, 132, 122, 96, 152, 62, deep("purple"), 4, 10)
    b += carrow(274, 62, 304, 98, 274, 134, deep("purple"), 4, 10)
    b += circle(46, 108, 30, bg("blue"), INK, 2.5) + ic_person(46, 110, 0.8)
    return b


# ───────────────────────── 第 7 关 · 下地跑 ─────────────────────────
def d_power(c):
    Y, D = mid("yellow"), deep("yellow")
    b = ""
    for d in ("M 62 54 H 98 V 20 H 226", "M 62 54 H 98 V 88 H 226"):
        b += path(d, "none", INK, 11) + path(d, "none", Y, 6)
    b += ic_battery(34, 54, 0.92) + _lab(160, 20, "7.4 V 直接给", D) + _lab(160, 88, "降到 5 V 再给", D)
    b += ic_motor(256, 20, 0.78) + ic_chip(256, 88, 0.66)
    b += T(308, 25, "电机", 14, 800, INK, "middle") + T(308, 93, "主控", 14, 800, INK, "middle")
    return b


def s_drive(c):
    b = rect(0, 132, 298, 14, 7, "#EAD9C8")
    b += mascot(120, 20, 0.5, "joy", shadow=False)
    for x1, x2, y in ((98, 116, 62), (90, 114, 84), (100, 116, 106)):
        b += line(x1, y, x2, y, FAINT, 4)
    b += g(P.p_usb(), "translate(42 114) scale(0.66)", 'opacity="0.6"') + T(42, 86, "USB 拔掉了", 13, 700, SUB, "middle")
    b += ic_battery(264, 44, 0.72) + T(264, 80, "靠电池", 13, 700, SUB, "middle")
    return b


# ───────────────────────── 第 8 关 · 像宠物 ─────────────────────────
def d_menu(c):
    rows = ((("唤醒词", "pink"), ("走得直", "purple"), ("边说边回", "blue"), ("难题模式", "yellow")),
            (("记得聊过啥", "green"), ("会发呆", "gray"), ("摸头有反应", "orange")),
            (("更多动画", "blue"), ("手机配网", "green"), ("自己的 PCB", "purple")))
    b = ""
    fs = 12 if kit.LANG == "en" else 14
    mw = 200 if kit.LANG == "en" else None
    if kit.LANG == "en":                     # 英文词长短不一，按 328 宽重新排成三行
        items, rows, cur, cw = [it for row in rows for it in row], [], [], 0
        for it in items:
            w = tw(it[0], fs, 700, maxw=mw) + 20
            if cur and cw + w > 370:          # 估宽偏保守，实际比估的窄
                rows.append(cur); cur, cw = [], 0
            cur.append(it); cw += w + 6
        rows.append(cur)
    for r, row in enumerate(rows):
        x = 0
        for text, cc in row:
            w = tw(text, fs, 700, maxw=mw) + (20 if kit.LANG == "en" else 24)
            b += rect(x, r * 37, w, 29, 14.5, WHITE, deep(cc), 2) + T(x + w / 2, r * 37 + 20, text, fs, 700, deep(cc), "middle", maxw=mw)
            x += w + (6 if kit.LANG == "en" else 8)
    return b


def s_pet(c):
    b = mascot(6, 40, 0.44, "sleepy", shadow=False)
    b += T(92, 42, "z", 20, 800, FAINT) + T(106, 28, "z", 15, 800, FAINT)
    b += arrow(122, 96, 172, 96, INK, 4, 10) + _lab(147, 70, "喊它名字", deep("pink"))
    b += mascot(184, 40, 0.44, "love", shadow=False)
    b += heart(284, 40, 8) + heart(270, 22, 5)
    return b


# ───────────────────────── 每一关用哪些零件、学什么、看到什么 ─────────────────────────
CARDS = {
    "1": (([(P.p_mcu, "主控板"), (P.p_usb, "USB 数据线")], "只要一块板子和一根线"),
          ("GPIO", "一根引脚 = 一个开关", "能往外送高低电平，也能读进来", d_gpio),
          (s_light, "按一下按键，灯换颜色", "电脑上能看到它打印的字")),
    "checkout": (([(P.p_mic, "麦克风"), (P.p_amp, "功放"), (P.p_screen, "屏幕"), (_speaker, "喇叭")], "焊好排针，插上面包板"),
                 ("不写代码", "", "借别人做好的固件，只看元件好不好", d_checkout, "这一站不学新东西"),
                 (s_checkout, "三样都对，元件就没坏", "以后出问题，先不用怀疑它们")),
    "2": (([(P.p_screen, "屏幕"), (P.p_mcu, "主控板")], "屏幕还按验货时那样接着"),
          ("SPI", "给屏幕送画面的几根线", "跟着节拍，一位一位把画面送过去", d_spi),
          (s_face, "屏幕上有一张脸", "会换表情，会眨眼")),
    "3": (([(P.p_driver, "电机驱动"), (P.p_motor, "电机 ×2"), (P.p_meter, "万用表")], "轮子还没买，电机先空转"),
          ("PWM", "很快地开开关关", "开的时间越长，电机转得越快", d_pwm),
          (s_motion, "一条命令，电机就转", "两个电机怎么配合，决定往哪走")),
    "4": (([(P.p_mic, "麦克风"), (P.p_amp, "功放"), (_speaker, "喇叭")], "还按验货时那样接着"),
          ("I2S", "传声音用的几根线", "声音 = 一长串数字，按节拍一个个传", d_i2s),
          (s_voice, "按住按键说话，松开", "它把你的声音原样播出来")),
    "5": (([(lambda: ic_wifi(0, -6, 1.25), "板上的 Wi-Fi"), (lambda: ic_laptop(0, -2, 1.2), "你的电脑"),
            (lambda: ic_ai(0, -2, 1.15), "大模型 API")], "不用买新东西"),
          ("Wi-Fi", "+ WebSocket", "小车和电脑之间一条不挂断的线", d_wifi),
          (s_chat, "按住按键说一句话", "它用声音回答你")),
    "6": (([(lambda: ic_screen(0, 0, 1.4), "脸"), (lambda: ic_motor(0, 0, 1.3), "电机"), (lambda: ic_mic(0, -2, 1.3), "耳朵"),
            (lambda: ic_ai(0, 0, 1.3), "大脑")], "不加新零件，把前五关串起来"),
          ("FreeRTOS", "多任务", "几件事同时做：边听、边想、边动", d_rtos),
          (s_command, "说「转个圈」，它就转", "说话的时候，表情跟着变")),
    "7": (([(P.p_battery, "电池"), (P.p_buck, "5 V 降压"), (P.p_wheel, "轮子"), (P.p_chassis, "底盘")], "第二批元件，这一关才用上"),
          ("供电", "", "电池一路直接给电机，一路降压给主控", d_power),
          (s_drive, "拔掉 USB，在桌上自己跑", "不重启；断网自己停")),
    "8": (([(P.p_imu, "陀螺仪"), (P.p_tof, "测距"), (P.p_touch, "触摸")], "可选：想做哪条，再买哪个"),
          ("挑着学", "", "没有必做题，喜欢哪条做哪条", d_menu, "每条各学一样"),
          (s_pet, "喊名字就醒，摸头有反应", "没人理它，会自己发呆")),
}


def level_card(lv):
    parts, concept, scene = CARDS[lv["key"]]
    return _card(lv, parts, concept, scene)


def build(root):
    d = f"{root}/plan/img"
    out = [save(f"{d}/stairs.svg", stairs())]
    for lv in LEVELS:
        out.append(save(f"{d}/level-{lv['key']}.svg", level_card(lv)))
    return out
