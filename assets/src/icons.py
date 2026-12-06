# -*- coding: utf-8 -*-
"""小图标：每个图标都画在以 (0, 0) 为中心、大约 64×64 的格子里，用 at() 摆到图上。"""
from kit import *


def at(cx, cy, s, body):
    return f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s})">{body}</g>'


def ic_book(cx, cy, s=1.0, c1="#8FD0FF", c2="#FF9EBB"):
    b = (path("M -30 -16 q 15 -9 30 0 v 36 q -15 -9 -30 0 Z", WHITE, INK, 3)
         + path("M 0 -16 q 15 -9 30 0 v 36 q -15 -9 -30 0 Z", WHITE, INK, 3)
         + path("M -23 -8 q 9 -4 17 0 M -23 2 q 9 -4 17 0", "none", c1, 3)
         + path("M 6 -8 q 9 -4 17 0 M 6 2 q 9 -4 17 0", "none", c2, 3))
    return at(cx, cy, s, b)


def ic_puzzle(cx, cy, s=1.0, fill="#BBA2F2"):
    b = (circle(0, -20, 9, fill, INK, 3) + circle(22, 2, 9, fill, INK, 3)
         + rect(-24, -20, 44, 44, 9, fill, INK, 3)
         + rect(-7, -22, 14, 8, 0, fill) + rect(14, -5, 8, 14, 0, fill))
    return at(cx, cy, s, b)


def ic_calendar(cx, cy, s=1.0):
    b = (rect(-27, -22, 54, 48, 9, WHITE, INK, 3) + path("M -27 -8 h 54 v -5 a 9 9 0 0 0 -9 -9 h -36 a 9 9 0 0 0 -9 9 Z", "#FF9EBB", INK, 3)
         + line(-13, -29, -13, -17, INK, 4) + line(13, -29, 13, -17, INK, 4)
         + path("M -12 9 l 8 8 l 16 -17", "none", "#1E7B50", 5))
    return at(cx, cy, s, b)


def ic_palette(cx, cy, s=1.0):
    b = (path("M 0 -26 a 28 26 0 1 0 6 51 q 8 -2 3 -10 q -4 -8 6 -9 h 8 q 9 -2 8 -11 a 28 24 0 0 0 -31 -21 Z", "#FFF4CF", INK, 3)
         + circle(-13, -9, 5, "#FF9EBB", INK, 2) + circle(2, -15, 5, "#8FD0FF", INK, 2) + circle(-17, 7, 5, "#7FD6A8", INK, 2)
         + circle(16, -6, 5, "#BBA2F2", INK, 2))
    return at(cx, cy, s, b)


def ic_folder(cx, cy, s=1.0, fill="#FFC94D"):
    b = (path("M -28 -20 h 20 l 7 8 h 29 v 32 a 5 5 0 0 1 -5 5 h -46 a 5 5 0 0 1 -5 -5 Z", fill, INK, 3)
         + path("M -28 -6 h 56", "none", INK, 3))
    return at(cx, cy, s, b)


def ic_doc(cx, cy, s=1.0, tint="#8FD0FF", label=None):
    b = (path("M -20 -28 h 28 l 12 12 v 44 h -40 Z", WHITE, INK, 3) + path("M 8 -28 v 12 h 12", "none", INK, 3))
    if label:
        b += Tm(0, 14, label, 15, 800, deep("blue"), "middle")
    else:
        b += path("M -12 -6 h 24 M -12 5 h 24 M -12 16 h 14", "none", tint, 3)
    return at(cx, cy, s, b)


def ic_mic(cx, cy, s=1.0):
    b = (rect(-10, -28, 20, 36, 10, "#FF9EBB", INK, 3) + path("M -18 -2 a 18 18 0 0 0 36 0", "none", INK, 3)
         + line(0, 16, 0, 26, INK, 3) + line(-10, 27, 10, 27, INK, 3.5)
         + path("M -4 -18 h 8 M -4 -10 h 8", "none", WHITE, 2.5))
    return at(cx, cy, s, b)


def ic_speaker(cx, cy, s=1.0):
    b = (path("M -26 -9 h 11 l 15 -13 v 44 l -15 -13 h -11 Z", "#FFC94D", INK, 3)
         + path("M 9 -9 q 8 9 0 18 M 17 -17 q 15 17 0 34", "none", INK, 3))
    return at(cx, cy, s, b)


def ic_screen(cx, cy, s=1.0):
    b = (rect(-30, -22, 60, 44, 9, CREAM, INK, 3) + rect(-23, -15, 46, 30, 5, SCREEN)
         + ellipse(-9, -2, 4, 5.5, "#8FD8FF") + ellipse(9, -2, 4, 5.5, "#8FD8FF")
         + path("M -4 7 q 2 3 4 0 q 2 3 4 0", "none", WHITE, 1.8))
    return at(cx, cy, s, b)


def ic_chip(cx, cy, s=1.0, label="S3"):
    b = ""
    for i in (-14, 0, 14):
        b += line(i, -30, i, -20, INK, 3.5) + line(i, 20, i, 30, INK, 3.5) + line(-30, i, -20, i, INK, 3.5) + line(20, i, 30, i, INK, 3.5)
    b += rect(-21, -21, 42, 42, 8, "#7FD6A8", INK, 3) + rect(-12, -12, 24, 24, 4, WHITE, INK, 2.5)
    b += T(0, 6, label, 14, 800, INK, "middle")
    return at(cx, cy, s, b)


def ic_wheel(cx, cy, s=1.0):
    b = circle(0, 0, 26, WHEEL, INK, 3) + circle(0, 0, 15, "#E9E6F0", INK, 2.5) + circle(0, 0, 4.5, INK)
    for a in range(0, 360, 72):
        b += circle(9.5 * math.cos(math.radians(a)), 9.5 * math.sin(math.radians(a)), 2.4, "#B9B4C8")
    return at(cx, cy, s, b)


def bolt(x=0, y=0, s=1.0, fill="#FFC94D"):
    return g(path("M 4 -17 l -14 19 h 9 l -4 15 l 15 -20 h -9 Z", fill, INK, 2.5), f"translate({x} {y}) scale({s})")


def ic_battery(cx, cy, s=1.0):
    b = (rect(-28, -17, 52, 34, 8, "#8FD0FF", INK, 3) + rect(24, -7, 6, 14, 2, INK) + bolt(-2, 0, 0.85))
    return at(cx, cy, s, b)


def ic_laptop(cx, cy, s=1.0):
    b = (rect(-25, -22, 50, 34, 6, WHITE, INK, 3) + rect(-19, -16, 38, 22, 3, "#E4F3FF")
         + path("M -33 14 h 66 l -5 9 h -56 Z", "#E9E6F0", INK, 3) + sparkle(0, -5, 9, "#BBA2F2"))
    return at(cx, cy, s, b)


def ic_wifi(cx, cy, s=1.0, color=None):
    c = color or deep("green")
    b = (path("M -22 -6 q 22 -20 44 0", "none", c, 4.5) + path("M -14 4 q 14 -13 28 0", "none", c, 4.5)
         + path("M -6 13 q 6 -6 12 0", "none", c, 4.5) + circle(0, 21, 3.4, c))
    return at(cx, cy, s, b)


def ic_person(cx, cy, s=1.0):
    b = (path("M -24 28 q 0 -24 24 -24 q 24 0 24 24 Z", "#8FD0FF", INK, 3) + circle(0, -12, 15, "#FFE3CF", INK, 3)
         + path("M -15 -15 q 4 -14 16 -13 q 12 -1 14 12 q -8 -8 -16 -6 q -8 1 -14 7 Z", INK, None)
         + circle(-5, -9, 1.8, INK) + circle(6, -9, 1.8, INK) + path("M -3 -3 q 3.5 3 7 0", "none", INK, 2))
    return at(cx, cy, s, b)


def ic_ai(cx, cy, s=1.0):
    b = (path("M -26 -20 h 52 a 6 6 0 0 1 6 6 v 26 a 6 6 0 0 1 -6 6 h -30 l -12 11 v -11 h -10 a 6 6 0 0 1 -6 -6 v -26 a 6 6 0 0 1 6 -6 Z",
              "#F0E8FF", INK, 3)
         + sparkle(-4, -1, 13, "#BBA2F2") + sparkle(15, -9, 6, "#FFC94D"))
    return at(cx, cy, s, b)


def ic_ear(cx, cy, s=1.0):
    """声音 → 文字。"""
    b = (rect(-28, -20, 56, 40, 9, WHITE, INK, 3)
         + path("M -18 0 v -6 M -11 0 v -12 M -4 0 v -4 M -18 0 v 6 M -11 0 v 12 M -4 0 v 4", "none", "#FF9EBB", 3.5)
         + path("M 4 0 h 6", "none", INK, 2.5) + T(18, 7, "文", 17, 800, deep("blue"), "middle"))
    return at(cx, cy, s, b)


def ic_tts(cx, cy, s=1.0):
    """文字 → 声音。"""
    b = (rect(-28, -20, 56, 40, 9, WHITE, INK, 3) + T(-15, 7, "文", 17, 800, deep("blue"), "middle")
         + path("M -4 0 h 6", "none", INK, 2.5)
         + path("M 9 0 v -5 M 15 0 v -11 M 21 0 v -4 M 9 0 v 5 M 15 0 v 11 M 21 0 v 4", "none", "#FFC94D", 3.5))
    return at(cx, cy, s, b)


def ic_cloud_up(cx, cy, s=1.0):
    b = (path("M -18 18 a 13 13 0 0 1 -3 -25 a 18 18 0 0 1 35 -6 a 14 14 0 0 1 6 31 Z", WHITE, INK, 3)
         + path("M 0 12 v -20 M -8 -1 l 8 -9 l 8 9", "none", deep("pink"), 4.5))
    return at(cx, cy, s, b)


def ic_pencil_note(cx, cy, s=1.0):
    b = rect(-24, -24, 40, 50, 6, WHITE, INK, 3)
    b += path("M -15 -10 h 22 M -15 1 h 22 M -15 12 h 12", "none", "#8FD0FF", 3)
    b += g(rect(-5, -22, 10, 30, 2, "#FFC94D", INK, 2.5) + path("M -5 8 L 0 18 L 5 8 Z", "#FFE9D2", INK, 2.5)
           + rect(-5, -28, 10, 8, 3, "#FF9EBB", INK, 2.5), "translate(18 4) rotate(28)")
    return at(cx, cy, s, b)


def ic_cart(cx, cy, s=1.0):
    b = (path("M -30 -18 h 9 l 8 26 h 28 l 7 -19 h -39", "none", INK, 3.5)
         + path("M -17 -11 h 39 l -7 19 h -28 Z", "#FF9EBB", INK, 3)
         + circle(-9, 19, 5, WHITE, INK, 3) + circle(13, 19, 5, WHITE, INK, 3))
    return at(cx, cy, s, b)


def ic_wrench(cx, cy, s=1.0):
    b = g(path("M -5 -6 v 30 a 5 5 0 0 0 10 0 v -30 a 13 13 0 0 0 6 -19 l -8 8 l -6 -2 l -2 -6 l 8 -8 a 13 13 0 0 0 -8 27 Z",
               "#CFC6BF", INK, 3), "rotate(40)")
    return at(cx, cy, s, b)


def ic_camera(cx, cy, s=1.0):
    b = (path("M -28 -12 h 12 l 5 -8 h 22 l 5 8 h 12 v 32 h -56 Z", "#FFF4CF", INK, 3) + circle(0, 4, 11, WHITE, INK, 3)
         + circle(0, 4, 5, "#8FD0FF") + circle(19, -4, 2.5, INK))
    return at(cx, cy, s, b)


def ic_gear(cx, cy, s=1.0, fill="#FFC94D"):
    b = ""
    for a in range(0, 360, 45):
        b += g(rect(-5, -27, 10, 12, 3, fill, INK, 3), f"rotate({a})")
    b += circle(0, 0, 19, fill, INK, 3) + circle(0, 0, 7, PAPER, INK, 3)
    return at(cx, cy, s, b)


def ic_flag(cx, cy, s=1.0, fill="#FF9EBB"):
    b = line(-12, 28, -12, -26, INK, 4) + path("M -12 -24 L 22 -12 L -12 2 Z", fill, INK, 3) + circle(-12, -28, 4, "#FFC94D", INK, 2.5)
    return at(cx, cy, s, b)


def ic_finish(cx, cy, s=1.0):
    b = line(-14, 30, -14, -26, INK, 4) + rect(-14, -26, 36, 26, 3, WHITE, INK, 3)
    for i in range(3):
        for j in range(2):
            if (i + j) % 2 == 0:
                b += rect(-14 + i * 12, -26 + j * 13, 12, 13, 0, INK)
    return at(cx, cy, s, b)


def ic_button(cx, cy, s=1.0):
    b = (rect(-22, -4, 44, 24, 6, "#CFC6BF", INK, 3) + rect(-13, -18, 26, 16, 6, "#FF7B7B", INK, 3)
         + path("M -30 -22 l 6 6 M 30 -22 l -6 6 M 0 -32 v 8", "none", "#FFC94D", 3.5))
    return at(cx, cy, s, b)


def ic_sensor(cx, cy, s=1.0):
    b = (rect(-22, -18, 44, 36, 7, "#8FD0FF", INK, 3) + rect(-9, -8, 18, 16, 3, INK)
         + circle(-15, 11, 2.6, "#FFC94D") + circle(-5, 11, 2.6, "#FFC94D") + circle(5, 11, 2.6, "#FFC94D") + circle(15, 11, 2.6, "#FFC94D"))
    return at(cx, cy, s, b)


def ic_led(cx, cy, s=1.0, fill="#FF9EBB", on=True):
    """一颗灯。on=True 时带光芒。"""
    b = ""
    if on:
        b += path("M -25 -12 l -8 -4 M 25 -12 l 8 -4 M 0 -29 v -9 M -15 -24 l -5 -8 M 15 -24 l 5 -8", "none", "#FFC94D", 3.5)
    b += (line(-6, 14, -6, 29, INK, 3) + line(6, 14, 6, 24, INK, 3)
          + path("M -13 9 v -13 a 13 13 0 0 1 26 0 v 13 Z", fill, INK, 3) + rect(-16, 8, 32, 7, 3, "#E9E6F0", INK, 3)
          + path("M -6 -8 q 2 -6 8 -7", "none", WHITE, 3))
    return at(cx, cy, s, b)


def ic_motor(cx, cy, s=1.0):
    b = (rect(-34, -4, 14, 8, 2, "#CFC6BF", INK, 2.5) + rect(-22, -15, 22, 30, 5, "#F0C25B", INK, 3)
         + rect(0, -13, 24, 26, 5, "#D9D9E3", INK, 3) + rect(24, -15, 6, 30, 2, "#3B3F58", INK, 2.5)
         + path("M -15 -15 v 30 M -8 -15 v 30", "none", INK, 2))
    return at(cx, cy, s, b)


def ic_check(cx, cy, r=14, fill="#7FD6A8"):
    return (circle(cx, cy, r, fill, INK, 3)
            + path(f"M {cx - r * .45:.1f} {cy + r * .04:.1f} l {r * .32:.1f} {r * .34:.1f} l {r * .6:.1f} {-r * .66:.1f}",
                   "none", WHITE, max(3, r * .24)))
