# -*- coding: utf-8 -*-
"""采购清单的图：把要买的元件画成四层货架。输出到 bom/img/parts.svg。"""
from kit import *
import kit
from icons import *

PCB = "#3B3F58"
GOLD = "#F0C25B"
STEEL = "#D9D9E3"


def _pins(x0, y, n, step=9.0, fill="#FFC94D"):
    return "".join(rect(x0 + i * step - 2, y - 2.5, 4, 5, 1, fill) for i in range(n))


# ── 元件小画：每个都画在以 (0, 0) 为中心、约 100×70 的格子里 ──
def p_mcu():
    return (_pins(-42, -26, 10) + _pins(-42, 26, 10) + rect(-48, -23, 96, 46, 6, PCB, INK, 3)
            + rect(-43, -15, 32, 30, 3, STEEL, INK, 2.5) + rect(40, -8, 10, 16, 2, "#C9C9D6", INK, 2.5)
            + rect(20, -15, 9, 9, 2, WHITE, INK, 2) + rect(20, 6, 9, 9, 2, WHITE, INK, 2) + circle(6, 0, 3.5, "#7FD6A8"))


def p_mic():
    return (path("M -36 -9 q -6 9 0 18 M -44 -14 q -9 14 0 28", "none", mid("pink"), 3.5)
            + rect(-26, -24, 52, 48, 6, "#5B8DEF", INK, 3) + rect(-11, -14, 22, 16, 3, STEEL, INK, 2.5) + circle(0, -6, 2.6, INK)
            + _pins(-18, 15, 5))


def p_amp():
    return (rect(-30, -24, 60, 48, 6, "#5B8DEF", INK, 3) + rect(-12, -6, 20, 16, 3, PCB, INK, 2.5)
            + rect(-22, -32, 30, 16, 3, "#7FD6A8", INK, 2.5) + circle(-14, -24, 3, WHITE, INK, 1.8) + circle(0, -24, 3, WHITE, INK, 1.8)
            + _pins(-22, 17, 6, 8.5))


def p_speaker():
    return (path("M 32 -8 q 16 -4 18 -20 M 32 8 q 16 4 18 20", "none", "#E8546B", 3)
            + rect(-38, -24, 72, 48, 12, WHEEL, INK, 3) + circle(-2, 0, 17, "#6B6B7E", INK, 2.5) + circle(-2, 0, 7, PCB, INK, 2))


def p_screen():
    return (rect(-44, -30, 88, 60, 6, PCB, INK, 3) + rect(-36, -23, 62, 46, 4, SCREEN, "#8FD0FF", 2)
            + ellipse(-14, -3, 5, 7, "#8FD8FF") + ellipse(6, -3, 5, 7, "#8FD8FF") + path("M -9 9 q 2.5 3 5 0 q 2.5 3 5 0", "none", WHITE, 2)
            + "".join(circle(35, -21 + i * 7, 1.9, "#FFC94D") for i in range(7)))


def p_driver():
    return (_pins(-26, -22, 8, 7.5) + _pins(-26, 22, 8, 7.5) + rect(-32, -19, 64, 38, 5, "#E56B6F", INK, 3)
            + rect(-13, -10, 26, 20, 3, PCB, INK, 2.5) + circle(22, -10, 2.4, WHITE))


def _motor(dx=0, dy=0):
    return g(rect(-40, -3, 14, 6, 2, "#C9C9D6", INK, 2.5) + rect(-28, -13, 24, 26, 4, GOLD, INK, 3)
             + path("M -20 -13 v 26 M -12 -13 v 26", "none", INK, 1.8) + rect(-4, -11, 26, 22, 4, STEEL, INK, 3)
             + rect(22, -14, 7, 28, 2, "#2F7D5B", INK, 2.5), f"translate({dx} {dy})")


def p_motor(): return _motor(6, -12) + _motor(-4, 12)


def p_cable():
    o = ""
    for i, c in enumerate(("#E8546B", INK, "#FFC94D", "#7FD6A8", "#5B8DEF", "#FFFFFF")):
        y = -15 + i * 6
        o += path(f"M -26 {y} C 0 {y - 22}, 10 {y + 26}, 44 {y + 4}", "none", INK, 5.2) if c == "#FFFFFF" else ""
        o += path(f"M -26 {y} C 0 {y - 22}, 10 {y + 26}, 44 {y + 4}", "none", c, 3.6)
    return o + rect(-46, -22, 22, 44, 4, WHITE, INK, 3) + path("M -40 -12 v 24", "none", INK, 2)


def p_bracket():
    def one(dx):
        return g(path("M -22 16 h 10 v -16 a 12 12 0 0 1 24 0 v 16 h 10 v 9 h -44 Z", "#4A4A5A", INK, 3)
                 + circle(-16, 20, 2.2, STEEL) + circle(16, 20, 2.2, STEEL), f"translate({dx} 0)")
    return one(-22) + one(24)


def p_wheel(): return ic_wheel(-18, -4, 1.05) + ic_wheel(22, 8, 1.05)


def p_caster():
    return (path("M -30 -22 h 60 v 12 h -12 l -6 16 h -24 l -6 -16 h -12 Z", "#4A4A5A", INK, 3)
            + circle(0, 12, 15, STEEL, INK, 3) + path("M -7 5 q 5 -6 11 -3", "none", WHITE, 3))


def p_battery():
    return (path("M 38 -8 h 12 M 38 8 h 12", "none", "#E8546B", 3.5) + rect(46, -14, 12, 28, 3, "#FFC94D", INK, 2.5)
            + rect(-46, -22, 84, 44, 8, "#5B8DEF", INK, 3) + rect(-34, -13, 46, 26, 4, "#FFE07A", INK, 2.5) + bolt(-11, 0, 0.72, "#F6A06F"))


def p_charger():
    return (rect(-42, -26, 84, 52, 9, "#3B3F58", INK, 3) + rect(-33, -17, 44, 30, 4, "#8FD0FF", INK, 2.5)
            + path("M -26 6 v -8 M -17 6 v -15 M -8 6 v -11 M 1 6 v -5", "none", WHITE, 3.5) + circle(27, -5, 8, STEEL, INK, 2.5)
            + circle(27, 14, 3, "#7FD6A8"))


def p_bag():
    return (path("M -38 -18 h 76 l -5 44 h -66 Z", STEEL, INK, 3) + path("M -40 -18 h 80 l -10 14 h -60 Z", "#C3C3D0", INK, 3)
            + path("M 0 22 c -14 0 -15 -13 -7 -21 c 1 6 4 6 5 2 c 0 -8 3 -11 6 -13 c 1 9 10 13 9 21 c 0 7 -6 11 -13 11 Z", "#F6A06F", INK, 2.5))


def p_buck():
    return (rect(-32, -22, 64, 44, 5, "#2F9C6A", INK, 3) + rect(-22, -13, 26, 26, 5, "#8A8A99", INK, 2.5)
            + rect(10, -12, 14, 10, 2, PCB, INK, 2) + T(17, 14, "5V", 13, 800, WHITE, "middle") + _pins(-22, 26, 5, 11))


def p_misc():
    cap = (path("M -36 14 v 14 M -26 14 v 14", "none", "#C9C9D6", 3) + rect(-42, -24, 22, 40, 5, "#34508C", INK, 3)
           + rect(-42, -24, 6, 40, 2, STEEL))
    sw = rect(-12, -14, 30, 28, 5, PCB, INK, 3) + rect(-7, -9, 20, 18, 3, "#E8546B", INK, 2) + T(3, 5, "I", 13, 800, WHITE, "middle")
    xt = rect(26, -10, 24, 26, 4, "#FFC94D", INK, 3) + circle(33, 3, 3, PCB) + circle(43, 3, 3, PCB)
    return cap + sw + xt


def p_chassis():
    o = rect(-46, -24, 92, 48, 12, "#DDF3FF", INK, 3, extra='fill-opacity="0.85"')
    for x, y in ((-34, -13), (34, -13), (-34, 13), (34, 13)):
        o += circle(x, y, 5, GOLD, INK, 2.5)
    return o + rect(-12, -8, 24, 16, 8, PAPER, INK, 2.5)


def _sensor(body=""):
    return rect(-24, -20, 48, 40, 6, "#5B8DEF", INK, 3) + rect(-9, -9, 18, 14, 3, PCB, INK, 2) + _pins(-14, 14, 4, 9.5) + body


def p_imu():
    return g(_sensor(), "translate(-12 6)") + arrow(14, -4, 40, -4, deep("pink"), 3.5, 8) + arrow(14, -4, 14, -30, deep("green"), 3.5, 8) \
        + arrow(14, -4, 32, -22, deep("blue"), 3.5, 8)


def p_tof():
    return (g(_sensor(), "translate(-22 0)") + path("M 6 -6 h 26 M 6 0 h 26 M 6 6 h 26", "none", "#E8546B", 3, extra='stroke-dasharray="3 5"')
            + rect(36, -22, 8, 44, 3, "#CFC6BF", INK, 2.5))


def p_touch():
    return (rect(-30, -22, 60, 44, 6, "#5B8DEF", INK, 3) + circle(0, 0, 13, GOLD, INK, 2.5)
            + path("M 20 -22 q 12 22 0 44 M 30 -28 q 16 28 0 56", "none", mid("purple"), 3.5))


def p_breadboard():
    o = rect(-46, -26, 92, 52, 6, "#FFFDF8", INK, 3) + line(-40, 0, 40, 0, "#E3D8CE", 4)
    for y in (-17, -9, 9, 17):
        o += "".join(circle(-38 + i * 8.4, y, 1.8, "#C9BDB3") for i in range(10))
    return o


def p_jumper():
    o = ""
    for i, c in enumerate(("#E8546B", "#FFC94D", "#7FD6A8", "#5B8DEF")):
        y = -18 + i * 12
        o += path(f"M -34 {y} C -10 {y - 16}, 10 {y + 16}, 34 {y}", "none", c, 4.2)
        o += rect(-44, y - 3.5, 12, 7, 2, PCB) + rect(32, y - 3.5, 12, 7, 2, PCB)
    return o


def p_usb():
    return (path("M -18 0 C 0 -30, 14 30, 30 4", "none", INK, 5) + rect(-46, -11, 30, 22, 4, PCB, INK, 3)
            + rect(-52, -7, 8, 14, 2, STEEL, INK, 2) + rect(28, -5, 18, 16, 3, STEEL, INK, 2.5))


def p_meter():
    return (path("M -8 26 q -22 10 -30 -6 M 8 26 q 22 10 30 -6", "none", "#E8546B", 3)
            + rect(-22, -32, 44, 62, 8, "#FFC94D", INK, 3) + rect(-15, -25, 30, 16, 3, "#DDF3E6", INK, 2)
            + T(0, -13, "8.4", 11, 800, INK, "middle") + circle(0, 9, 11, PCB, INK, 2.5) + line(0, 9, 6, 2, WHITE, 2.5))


def _plier(jaw):
    return (path("M -6 -2 C -22 14, -30 26, -34 32 M 6 -2 C 22 14, 30 26, 34 32", "none", "#E8546B", 8)
            + path("M -6 -2 C -22 14, -30 26, -34 32 M 6 -2 C 22 14, 30 26, 34 32", "none", "#FF9EBB", 3) + jaw + circle(0, -2, 5, STEEL, INK, 2.5))


def p_cutter(): return _plier(path("M -8 -4 L -3 -30 L 0 -8 L 3 -30 L 8 -4 Z", STEEL, INK, 2.5))


def p_stripper():
    return _plier(path("M -10 -4 L -8 -30 h 16 L 10 -4 Z", STEEL, INK, 2.5) + circle(0, -14, 2.4, INK) + circle(0, -22, 1.8, INK))


SHELVES = [
    ("第一批 · 桌面阶段", "第 1–6 关在面包板上用", "blue", 50, 1100, 58,
     [(p_mcu, "主控板"), (p_mic, "麦克风"), (p_amp, "功放"), (p_speaker, "喇叭"), (p_screen, "屏幕"), (p_driver, "电机驱动"),
      (p_motor, "电机 ×2"), (p_cable, "编码器线 ×2"), (p_bracket, "电机支架")]),
    ("第二批 · 装车阶段", "第 7 关装成一台车时用", "pink", 50, 1100, 276,
     [(p_wheel, "轮子"), (p_caster, "万向球"), (p_battery, "电池"), (p_charger, "充电器"), (p_bag, "防爆袋"), (p_buck, "5 V 降压"),
      (p_misc, "电容开关接头"), (p_chassis, "底盘")]),
    ("可选", "让它更像宠物", "purple", 50, 380, 494, [(p_imu, "陀螺仪"), (p_tof, "测距"), (p_touch, "触摸")]),
    ("基础工具", "天天用得上", "yellow", 450, 700, 494,
     [(p_breadboard, "面包板"), (p_jumper, "跳线"), (p_usb, "USB 线"), (p_meter, "万用表"), (p_cutter, "斜口钳"), (p_stripper, "剥线钳")]),
]


def parts():
    b = ""
    for title, sub, c, x, w, y, items in SHELVES:
        b += card(x, y, w, 190, c, rx=24)
        tw_ = tw(title, 19, 800) + 34
        b += rect(x + 22, y - 18, tw_, 36, 18, mid(c), INK, 3) + T(x + 22 + tw_ / 2, y + 7, title, 19, 800, INK, "middle")
        b += T(x + 34 + tw_, y - 8, sub, 16, 500, SUB)
        cell = (w - 30) / len(items)
        b += rect(x + 18, y + 128, w - 36, 9, 4.5, WHITE, INK, 2.5)
        for i, (fn, name) in enumerate(items):
            cx = x + 15 + cell * (i + 0.5)
            b += g(fn(), f"translate({cx:.1f} {y + 82})")
            names = wrap(name, 15, 700, cell - 10)          # 英文名字太长就拆两行
            sz = 15 if kit.LANG == "en" else 17
            for j, nm in enumerate(names):
                b += T(cx, y + 166 - 9 * (len(names) - 1) + j * 18, nm, sz, 700, INK, "middle", maxw=cell - 8)
    return frame(1200, 714, b, back="paper", title="要买的东西：第一批桌面阶段，第二批装车阶段，可选传感器，基础工具")


def build(root):
    return [save(f"{root}/bom/img/parts.svg", parts())]
