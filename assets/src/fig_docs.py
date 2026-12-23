# -*- coding: utf-8 -*-
"""图解用的图：一次对话、身体里有什么、程序怎么分工、九个模块、难题怎么答、供电、验货接线。
输出到 docs/img/ 和 hardware/。"""
from kit import *
from icons import *


def step(cx, cy, n, text, color="yellow"):
    w = tw(text, 18, 700) + 62
    return (rect(cx - w / 2, cy - 19, w, 38, 19, WHITE, INK, 2.5) + circle(cx - w / 2 + 20, cy, 13, mid(color), INK, 2.5)
            + T(cx - w / 2 + 20, cy + 6, n, 16, 800, INK, "middle") + T(cx - w / 2 + 42, cy + 6, text, 18, 700, INK))


def row(x, y, icon, name, sub, w=330):
    return (circle(x + 34, y, 30, WHITE, INK, 3) + icon(x + 34, y) + T(x + 78, y - 4, name, 22, 800, INK)
            + T(x + 78, y + 22, sub, 16, 500, SUB))


# ───────────────────────── ① 一次对话 ─────────────────────────
def how_it_talks():
    b = ""
    # 你
    b += bubble(46, 118, 178, 54, "转个圈吧！", 23, tail="bl")
    b += circle(130, 262, 56, WHITE, INK, 3) + ic_person(130, 262, 1.3) + T(130, 350, "你", 22, 800, INK, "middle")
    # 小车
    b += ellipse(474, 352, 96, 8, INK, extra='opacity="0.10"') + mascot(360, 130, 0.95, "happy", shadow=False)
    b += T(474, 392, "小车", 22, 800, INK, "middle")
    # 电脑
    b += card(760, 84, 390, 330, "blue")
    b += ic_laptop(806, 128, 0.8) + T(848, 136, "电脑上的 AI 服务", 23, 800, INK)
    b += row(790, 204, lambda x, y: ic_ear(x, y, 0.72), "语音识别", "把声音变成文字")
    b += row(790, 284, lambda x, y: ic_ai(x, y, 0.72), "大模型", "想好怎么回答、要不要动")
    b += row(790, 364, lambda x, y: ic_tts(x, y, 0.72), "语音合成", "把文字变成声音")
    b += arrow(824, 238, 824, 250, FAINT, 3.5, 8) + arrow(824, 318, 824, 330, FAINT, 3.5, 8)
    # 箭头
    b += arrow(196, 262, 356, 262, INK, 4.5, 13) + step(276, 228, "1", "你说话")
    b += arrow(596, 196, 750, 196, INK, 4.5, 13) + step(672, 150, "2", "录音发过去")
    b += circle(672, 106, 20, PAPER, mid("green"), 2.5) + ic_wifi(672, 101, 0.5)
    b += arrow(750, 318, 596, 318, INK, 4.5, 13) + step(672, 352, "3", "回答 + 指令")
    # 小车回应
    b += arrow(474, 406, 474, 436, INK, 4.5, 13) + step(600, 424, "4", "小车回应", "pink")
    outs = [(158, "yellow", lambda x, y: ic_speaker(x, y, 0.72), "开口回答"),
            (374, "blue", lambda x, y: ic_screen(x, y, 0.72), "换个表情"),
            (590, "purple", lambda x, y: ic_wheel(x, y, 0.72), "原地转一圈")]
    for x, c, icon, label in outs:
        b += card(x, 454, 200, 78, c, rx=20)
        b += circle(x + 46, 493, 28, WHITE, INK, 3) + icon(x + 46, 493) + T(x + 86, 501, label, 21, 800, INK)
    # 延迟
    b += rect(830, 452, 320, 82, 20, PAPER, FAINT, 2.5, extra='stroke-dasharray="7 7"')
    b += T(852, 486, "从你说完到它开口的这段时间", 17, 500, SUB, maxw=282) + T(852, 514, "叫「端到端延迟」，越短越自然", 17, 700, INK, maxw=282)
    return frame(1200, 566, b, back="paper", title="一次对话：你说话 → 小车录音发给电脑 → 电脑识别、思考、合成 → 小车开口、换表情、动起来")


# ───────────────────────── ② 身体里有什么 ─────────────────────────
def _part(x, y, color, icon, name, sub, dash=None, w=290, h=92):
    o = card(x, y, w, h, color, dash=dash)
    o += circle(x + 50, y + h / 2, 31, WHITE, INK, 3) + icon(x + 50, y + h / 2)
    o += T(x + 94, y + h / 2 - 5, name, 21, 800, INK, maxw=w - 106) + T(x + 94, y + h / 2 + 22, sub, 16, 500, SUB, maxw=w - 106)
    return o


def _bus(x1, y1, x2, y2, label, color, dash=None):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    w = tw(label, 16, 800) + 22
    return (arrow(x1, y1, x2, y2, deep(color), 4.5, 12, dash=dash)
            + rect(mx - w / 2, my - 15, w, 30, 15, bg(color), deep(color), 2) + T(mx, my + 6, label, 16, 800, deep(color), "middle"))


def hardware():
    b = ""
    # 电源线先画，压在下面
    b += path("M 600 548 V 420", "none", mid("yellow"), 9) + path("M 730 592 H 1010 V 574", "none", mid("yellow"), 9)
    # 中间：主控
    b += card(450, 250, 300, 164, "green")
    b += circle(508, 318, 38, WHITE, INK, 3) + ic_chip(508, 318, 0.95)
    b += T(560, 306, "ESP32-S3", 25, 800, INK) + T(560, 336, "主控板", 20, 700, deep("green"))
    b += T(600, 388, "32 MB Flash · 带 PSRAM", 16, 500, SUB, "middle")
    # 上：电脑
    b += _part(455, 50, "gray", lambda x, y: ic_laptop(x, y, 0.78), "电脑", "跑 AI 服务")
    b += arrow(600, 150, 600, 242, deep("green"), 4.5, 12, dash="3 9", both=True)
    b += rect(520, 181, 160, 30, 15, bg("green"), deep("green"), 2) + T(600, 202, "Wi-Fi · WebSocket", 15, 800, deep("green"), "middle")
    # 左：输入
    b += _part(50, 70, "pink", lambda x, y: ic_mic(x, y, 0.78), "麦克风", "ICS-43434")
    b += _part(50, 286, "gray", lambda x, y: ic_button(x, y, 0.78), "按键", "按住说话")
    b += _part(50, 472, "white", lambda x, y: ic_sensor(x, y, 0.78), "可选传感器", "陀螺仪 · 测距 · 触摸", dash="8 7")
    b += _bus(344, 130, 444, 280, "I2S", "blue") + _bus(344, 332, 444, 332, "GPIO", "gray")
    b += _bus(344, 504, 444, 388, "I2C", "gray", dash="3 9")
    # 右：输出
    b += _part(860, 70, "yellow", lambda x, y: ic_speaker(x, y, 0.78), "功放 + 喇叭", "MAX98357A · 3 W")
    b += _part(860, 286, "blue", lambda x, y: ic_screen(x, y, 0.78), "屏幕 2.0 寸", "ST7789 · 320×240")
    b += _part(860, 472, "purple", lambda x, y: ic_motor(x, y, 0.78), "电机驱动 + 电机 ×2", "TB6612 · 带编码器")
    b += _bus(756, 280, 854, 130, "I2S", "blue") + _bus(756, 332, 854, 332, "SPI", "purple") + _bus(756, 388, 854, 504, "PWM", "pink")
    # 下：电池
    b += _part(470, 548, "orange", lambda x, y: ic_battery(x, y, 0.78), "电池", "6 节 AA · 7.2 V", w=260, h=88)
    b += rect(528, 462, 144, 34, 17, bg("yellow"), deep("yellow"), 2) + T(600, 485, "降压到 5 V", 16, 800, deep("yellow"), "middle")
    b += rect(782, 575, 176, 34, 17, bg("yellow"), deep("yellow"), 2) + T(870, 598, "7.2 V 直接给电机", 16, 800, deep("yellow"), "middle")
    # 图例
    for i, (label, c) in enumerate((("I2S 音频", "blue"), ("SPI 屏幕", "purple"), ("PWM 电机", "pink"), ("电源", "yellow"))):
        lx, ly = 56 + (i % 2) * 150, 600 + (i // 2) * 28
        col = mid("yellow") if c == "yellow" else deep(c)
        b += line(lx, ly, lx + 30, ly, col, 6) + T(lx + 40, ly + 6, label, 15, 600, SUB)
    return frame(1200, 660, b, back="paper", title="身体里有什么：ESP32-S3 主控连着麦克风、功放和喇叭、屏幕、电机，用 Wi-Fi 连电脑，电池供电")


# ───────────────────────── ③ 程序怎么分工 ─────────────────────────
def software():
    b = ""
    # 左：小车上
    b += rect(40, 44, 690, 566, 26, "#FFF7FA", mid("pink"), 2.5, extra='stroke-dasharray="9 8"')
    b += mini_face(86, 92, 24, "happy") + T(124, 92, "小车上的程序", 25, 800, INK) + Tm(138 + tw("小车上的程序", 25, 800), 91, "firmware/", 18, 700, deep("pink"))
    b += T(124, 118, "C + FreeRTOS：四个任务同时跑", 16, 500, SUB)
    tasks = [(66, 142, "pink", lambda x, y: ic_mic(x, y, 0.75), "音频任务", "录音、播放"),
             (404, 142, "green", lambda x, y: ic_wifi(x, y - 2, 0.7), "网络任务", "连 Wi-Fi、收发消息"),
             (66, 300, "blue", lambda x, y: ic_screen(x, y, 0.75), "显示任务", "切表情、放动画"),
             (404, 300, "purple", lambda x, y: ic_wheel(x, y, 0.75), "电机任务", "执行动作，到时就停")]
    for x, y, c, icon, name, sub in tasks:
        b += _part(x, y, c, icon, name, sub, w=300, h=96)
    b += rect(256, 250, 258, 38, 19, bg("yellow"), INK, 2.5) + T(385, 276, "队列：任务之间传消息", 17, 800, deep("yellow"), "middle")
    for (x1, y1, x2, y2) in ((330, 250, 300, 240), (440, 250, 470, 240), (330, 288, 300, 298), (440, 288, 470, 298)):
        b += line(x1, y1, x2, y2, deep("yellow"), 3.5)
    # 状态机
    b += T(66, 434, "整机状态机", 19, 800, INK) + T(80 + tw("整机状态机", 19, 800), 434, "每个状态一个表情", 16, 500, SUB)
    states = [(132, "待机", "sleepy"), (300, "听", "happy"), (468, "想", "think"), (636, "说 / 动", "joy")]
    for i, (x, name, face) in enumerate(states):
        b += circle(x, 512, 40, WHITE, INK, 3) + mini_face(x, 518, 27, face) + T(x, 580, name, 18, 800, INK, "middle")
        if i < 3:
            b += arrow(x + 50, 512, x + 116, 512, INK, 4, 11)
    b += carrow(636, 468, 384, 430, 132, 468, FAINT, 3.5, 10, dash="3 8")
    # 右：电脑上
    b += rect(870, 44, 290, 566, 26, "#F5FAFF", mid("blue"), 2.5, extra='stroke-dasharray="9 8"')
    b += ic_laptop(908, 90, 0.62) + T(942, 92, "电脑上的服务", 23, 800, INK)
    b += Tm(942, 118, "server/", 17, 700, deep("blue")) + T(1016, 118, "Python", 16, 500, SUB)
    for y, icon, name in ((178, lambda x, y: ic_ear(x, y, 0.66), "语音识别"), (270, lambda x, y: ic_ai(x, y, 0.66), "大模型"),
                          (474, lambda x, y: ic_tts(x, y, 0.66), "语音合成")):
        b += card(892, y - 34, 246, 68, "white", rx=18, shadow=5)
        b += icon(932, y) + T(972, y + 8, name, 21, 800, INK)
    b += arrow(1015, 220, 1015, 230, FAINT, 3.5, 8) + arrow(1015, 424, 1015, 434, FAINT, 3.5, 8)
    b += T(1015, 332, "它能调用的工具", 15, 500, SUB, "middle")
    for i, tool in enumerate(("move()", "spin()", "set_emotion()")):
        w = tw(tool, 15, 700, mono=True) + 22
        x = (906, 1004, 906)[i]
        yy = (348, 348, 384)[i]
        b += rect(x, yy, w, 28, 9, bg("purple"), deep("purple"), 1.8) + Tm(x + w / 2, yy + 20, tool, 15, 700, deep("purple"), "middle")
    # 中间：WebSocket
    b += arrow(742, 190, 858, 190, deep("green"), 5, 13, both=True)
    b += T(800, 166, "WebSocket", 17, 800, deep("green"), "middle")
    for i, t in enumerate(("音频", "指令", "心跳")):
        b += T(800, 222 + i * 24, t, 16, 600, SUB, "middle")
    b += T(800, 590, "计划中的结构", 15, 600, FAINT, "middle") + T(800, 610, "第 6 关落地", 15, 600, FAINT, "middle")
    return frame(1200, 640, b, back="paper", title="程序怎么分工：小车上四个 FreeRTOS 任务用队列传消息，电脑上语音识别、大模型、语音合成，中间走 WebSocket")


# ───────────────────────── ④ 九个模块 ─────────────────────────
MODULES = [  # 编号, 名字, 主要在第几关做, 颜色, 列, 行
    ("1", "环境与验收", "第 1 关", "green", 0, 1), ("2", "表情显示", "第 2 关", "yellow", 1, 0), ("3", "运动控制", "第 3 关", "yellow", 1, 1),
    ("4", "音频", "第 4 关", "blue", 1, 2), ("5", "网络通信", "第 5–6 关", "blue", 2, 2), ("6", "AI 大脑", "第 5–6 关", "blue", 3, 2),
    ("7", "系统集成", "第 6 关", "pink", 3, 0), ("8", "电源与车身", "第 7 关", "pink", 2, 1), ("9", "文档展示", "全程", "purple", 4, 1),
]


def modules():
    cx = [40, 272, 504, 736, 968]
    cy = [70, 204, 338]
    W, H = 192, 102
    b = ""
    A = lambda *a, **k: arrow(*a, color=SUB, sw=4, head=11, **k)
    b += carrow(232, 236, 250, 150, 266, 124, SUB, 4, 11) + A(232, 255, 266, 255) + carrow(232, 274, 250, 360, 266, 386, SUB, 4, 11)
    b += A(464, 389, 498, 389) + A(696, 389, 730, 389) + A(464, 110, 730, 110) + A(464, 255, 498, 255)
    b += carrow(424, 204, 470, 150, 730, 142, SUB, 4, 11) + A(832, 338, 832, 180)
    b += A(696, 255, 962, 255) + carrow(928, 121, 990, 130, 1030, 198, SUB, 4, 11)
    for n, name, stage, c, col, r in MODULES:
        x, y = cx[col], cy[r]
        b += card(x, y, W, H, c)
        b += circle(x + 34, y + 36, 21, mid(c), INK, 3) + T(x + 34, y + 45, n, 24, 800, INK, "middle")
        b += T(x + 64, y + 44, name, 21, 800, INK, maxw=W - 74)
        b += pill(x + W - 16 - (tw(stage, 15, 700) + 24) / 2, y + 76, stage, "white", 15, 12, h=26)
    lx = 40
    b += T(lx, 492, "颜色 = 主要在第几关做：", 16, 600, SUB)
    lx += 190
    for label, c in (("1", "green"), ("2–3", "yellow"), ("4–5", "blue"), ("6–7", "pink"), ("全程", "purple")):
        b += rect(lx, 476, 22, 22, 7, mid(c), INK, 2.5) + T(lx + 30, 493, label, 16, 600, SUB)
        lx += 44 + tw(label, 16) + 22
    b += T(1160, 492, "箭头：先做完左边，才能做右边", 16, 500, FAINT, "end")
    return frame(1200, 520, b, back="paper", title="九个模块和它们的先后关系")


# ───────────────────────── 难题怎么答（第 8 关的计划） ─────────────────────────
def _ask(x, y, w, text, up=False):
    """问题气泡。up=True 时尾巴朝左上（说话的人在它左上方）。"""
    if not up:
        return bubble(x, y, w, 56, text, 21, tail="bl")
    return (path(f"M {x + 26} {y + 6} L {x + 6} {y - 18} L {x + 52} {y + 4} Z", WHITE, INK, 3)
            + rect(x, y, w, 56, 28, WHITE, INK, 3) + rect(x + 16, y + 2, 40, 7, 0, WHITE)
            + T(x + w / 2, y + 36, text, 21, 700, INK, "middle"))


def smart_answers():
    b = ""
    b += circle(74, 190, 40, bg("blue"), INK, 3) + ic_person(74, 192, 1.0) + T(74, 256, "你", 19, 800, INK, "middle")
    rows = [  # 中心 y, 颜色, 问题, 哪一类, 用哪个模型, 模型特点, 怎么答, 补一句, 表情
        (112, "green", "今天开心吗？", "闲聊", "快的模型", "反应快，也便宜", "回答短", "一两句，马上开口", "happy", "开心"),
        (268, "purple", "为什么天是蓝的？", "难题", "强的模型", "想得深，慢一点", "可以多说几句", "先说一句「让我想想」", "think", "思考"),
    ]
    for cy, c, q, kind, model, m_sub, how, h_sub, face, f_name in rows:
        b += _ask(136, cy - 28, 250, q, up=cy > 190)
        b += arrow(398, cy, 420, cy, INK, 4, 10)
        b += rect(432, cy - 24, 84, 48, 24, mid(c), INK, 3) + T(474, cy + 8, kind, 21, 800, WHITE, "middle", maxw=74)
        b += arrow(528, cy, 550, cy, INK, 4, 10)
        b += card(562, cy - 44, 226, 88, c, rx=20)
        b += circle(606, cy, 27, WHITE, INK, 3) + ic_ai(606, cy + 1, 0.62)
        b += T(644, cy - 4, model, 21, 800, INK, maxw=136) + T(644, cy + 22, m_sub, 15, 500, SUB, maxw=136)
        b += arrow(800, cy, 822, cy, INK, 4, 10)
        b += card(834, cy - 44, 236, 88, "white", rx=20)
        b += T(856, cy - 4, how, 21, 800, deep(c), maxw=200) + T(856, cy + 22, h_sub, 15, 500, SUB, maxw=200)
        b += mini_face(1122, cy - 6, 30, face) + T(1122, cy + 46, f_name, 15, 700, SUB, "middle")
    b += rect(136, 340, 934, 44, 22, PAPER, FAINT, 2.5, extra='stroke-dasharray="7 7"')
    b += T(603, 368, "谁来判断难不难、具体用哪两个模型：做到第 8 关再定，按当时的速度和价格挑", 16, 600, SUB, "middle")
    b += T(1164, 40, "计划 · 第 8 关", 16, 700, FAINT, "end")
    return frame(1200, 410, b, back="paper", title="难题怎么答：闲聊用快的模型、回答短；难题换强的模型、可以多说几句，并且先说一句让我想想")


# ───────────────────────── 供电 ─────────────────────────
def power():
    b = ""
    Y = mid("yellow")
    b += path("M 330 190 H 420 V 104 H 512", "none", Y, 10) + path("M 330 190 H 420 V 276 H 512", "none", Y, 10)
    b += path("M 792 104 H 872", "none", Y, 10) + path("M 792 276 H 872", "none", Y, 10)
    b += _part(50, 144, "orange", lambda x, y: ic_battery(x, y, 0.8), "电池", "6 节 AA · 7.2 V", w=280)
    b += _part(512, 58, "purple", lambda x, y: ic_gear(x, y, 0.7, "#BBA2F2"), "电机驱动", "TB6612 的 VM 脚", w=280)
    b += _part(872, 58, "purple", lambda x, y: ic_motor(x, y, 0.8), "电机 ×2", "6 V 电机，限占空比", w=280)
    b += _part(512, 230, "yellow", lambda x, y: at(x, y, 1.0, bolt(0, 0, 1.3)), "降压模块", "Pololu D24V50F5", w=280)
    b += _part(872, 230, "green", lambda x, y: ic_chip(x, y, 0.8), "主控 + 功放", "稳稳的 5 V", w=280)
    b += pill(420, 60, "7.2 V 直供", "yellow", 16, 12) + pill(420, 320, "先降到 5 V", "yellow", 16, 12)
    b += rect(50, 284, 280, 62, 18, PAPER, FAINT, 2.5, extra='stroke-dasharray="7 7"')
    b += T(190, 310, "桌面调试时", 16, 700, INK, "middle") + T(190, 333, "主控用 USB 供电就行", 16, 500, SUB, "middle")
    return frame(1200, 380, b, back="paper", title="供电：电池直接给电机驱动，另一路降压到 5 V 给主控和功放")


# ───────────────────────── 验货时的面包板接线 ─────────────────────────
RED, GND_C = "#E8546B", "#5B4A42"

# 模块引脚 → 开发板引脚。GPIO 号来自小智固件 main/boards/bread-compact-wifi-lcd/config.h；MOSI 原是 GPIO47，WROOM-2 上只有 1.8 V，改到 GPIO39
WIRES_MIC = [("3V", "3V3", RED), ("GND", "GND", GND_C), ("BCLK", "GPIO5", "blue"), ("DOUT", "GPIO6", "blue"),
             ("LRCL", "GPIO4", "blue"), ("SEL", "GND", GND_C)]
WIRES_AMP = [("Vin", "5V", RED), ("GND", "GND", GND_C), ("DIN", "GPIO7", "orange"), ("BCLK", "GPIO15", "orange"),
             ("LRC", "GPIO16", "orange")]
WIRES_LCD = [("Vin", "3V3", RED), ("GND", "GND", GND_C), ("SCK", "GPIO21", "purple"), ("MOSI", "GPIO39", "purple"),
             ("CS", "GPIO41", "purple"), ("RST", "GPIO45", "purple"), ("D/C", "GPIO40", "purple"), ("BL", "GPIO42", "purple")]


def _wire(x1, x2, y, color):
    c = deep(color) if color in PAL else color
    return (line(x1, y, x2, y, WHITE, 8) + line(x1, y, x2, y, c, 4.5) + circle(x1, y, 5.5, c, WHITE, 2)
            + circle(x2, y, 5.5, c, WHITE, 2))


def _pcolor(color):
    return deep(color) if color in PAL else (RED if color == RED else INK)


def wiring_checkout():
    b = ""
    BX1, BX2 = 470, 730
    b += card(BX1, 36, BX2 - BX1, 560, "green", rx=22)
    b += T(600, 76, "ESP32-S3", 25, 800, INK, "middle") + T(600, 102, "DevKitC-1 · WROOM-2", 16, 600, deep("green"), "middle")
    b += T(600, 136, "所有 GND 接在一起", 15, 600, SUB, "middle")
    b += rect(572, 566, 56, 40, 6, "#C9C9D6", INK, 3) + T(600, 554, "USB 供电", 15, 600, SUB, "middle")
    # 麦克风
    b += card(50, 96, 280, 252, "pink")
    b += circle(96, 142, 28, WHITE, INK, 3) + ic_mic(96, 142, 0.7) + T(134, 138, "麦克风", 22, 800, INK) + T(134, 162, "ICS-43434", 15, 500, SUB)
    for i, (a, bpin, c) in enumerate(WIRES_MIC):
        y = 150 + i * 34
        b += _wire(330, BX1, y, c) + Tm(316, y + 6, a, 16, 700, INK, "end") + Tm(BX1 + 16, y + 6, bpin, 16, 700, _pcolor(c))
    b += rect(66, 228, 150, 34, 17, WHITE, RED, 2.5) + T(141, 251, "只能接 3V3", 16, 800, RED, "middle")
    b += T(66, 296, "SEL 接地 = 左声道", 15, 500, SUB)
    # 功放
    b += card(50, 372, 280, 224, "yellow")
    b += circle(96, 418, 28, WHITE, INK, 3) + ic_speaker(96, 418, 0.7) + T(134, 414, "功放", 22, 800, INK) + T(134, 438, "MAX98357A", 15, 500, SUB)
    for i, (a, bpin, c) in enumerate(WIRES_AMP):
        y = 432 + i * 34
        b += _wire(330, BX1, y, c) + Tm(316, y + 6, a, 16, 700, INK, "end") + Tm(BX1 + 16, y + 6, bpin, 16, 700, _pcolor(c))
    b += T(66, 520, "喇叭拧进螺丝端子", 15, 600, SUB) + T(66, 544, "GAIN、SD 不用接", 15, 500, SUB)
    # 屏幕
    b += card(870, 96, 280, 400, "blue")
    b += circle(1104, 142, 28, WHITE, INK, 3) + ic_screen(1104, 142, 0.7)
    b += T(1066, 138, "屏幕 2.0 寸", 22, 800, INK, "end") + T(1066, 162, "ST7789 · #4311", 15, 500, SUB, "end")
    for i, (a, bpin, c) in enumerate(WIRES_LCD):
        y = 200 + i * 34
        b += _wire(BX2, 870, y, c) + Tm(884, y + 6, a, 16, 700, INK) + Tm(BX2 - 16, y + 6, bpin, 16, 700, _pcolor(c), "end")
    b += T(1134, 472, "MISO、SDCS、3Vo 不用接", 15, 500, SUB, "end")
    # 说明
    b += rect(870, 520, 280, 76, 18, PAPER, FAINT, 2.5, extra='stroke-dasharray="7 7"')
    b += T(1010, 550, "来自小智固件，MOSI 改过", 16, 700, INK, "middle") + Tm(1010, 576, "bread-compact-wifi-lcd", 15, 700, deep("green"), "middle")
    for i, (label, c) in enumerate((("电源", RED), ("地", GND_C))):
        b += line(636, 484 + i * 26, 662, 484 + i * 26, c, 5) + T(672, 490 + i * 26, label, 15, 600, SUB)
    return frame(1200, 632, b, back="paper", title="验货时的面包板接线：麦克风、功放、屏幕接到 ESP32-S3-DevKitC-1 的哪些引脚")


def build(root):
    d = f"{root}/docs/img"
    return [save(f"{d}/how-it-talks.svg", how_it_talks()), save(f"{d}/hardware.svg", hardware()),
            save(f"{d}/software.svg", software()), save(f"{d}/modules.svg", modules()),
            save(f"{d}/smart-answers.svg", smart_answers()),
            save(f"{root}/hardware/img/power.svg", power()),
            save(f"{root}/hardware/wiring/img/checkout-breadboard.svg", wiring_checkout())]
