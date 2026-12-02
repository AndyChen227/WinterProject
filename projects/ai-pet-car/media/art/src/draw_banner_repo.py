#!/usr/bin/env python3
"""首页横幅生成脚本：输出 banner-repo.svg（1200x340 矢量图）。

横幅右边的角色是《某科学的超电磁炮》的御坂美琴，正常比例的半身像，同人绘制：
全部用代码画出来，没有使用任何官方图片。角色版权归原作者和版权方所有。

角色画在 600 x 700 的局部坐标里（中心 x = 300），再整体缩放放进横幅。

运行：python3 draw_banner_repo.py
"""
import os

LINE = "#4A2618"
SKIN = "#FFE9DC"
SKIN_SH = "#F2C2AC"
HAIR_SH = "#A46436"
HAIR_HI = "#F4CC98"
VEST = "#E8D2A6"
VEST_SH = "#CDAF7C"
SHIRT_SH = "#D5DDEE"
WHITE = "#FFFFFF"

def mx(d, cx=300):
    out, toks = [], d.replace(",", " , ").split()
    expect_x = True
    for t in toks:
        try:
            v = float(t)
        except ValueError:
            out.append(t)
            if t != ",":
                expect_x = True
            continue
        out.append(f"{2*cx - v:g}" if expect_x else f"{v:g}")
        expect_x = not expect_x
    return " ".join(out).replace(" , ", ", ")

def P(d, fill, sw=2.4, extra="", stroke=LINE):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'

def F(d, fill, op=1.0, extra=""):
    return f'<path d="{d}" fill="{fill}" opacity="{op}" {extra}/>'

def both(d, fill, sw=2.4, extra=""):
    return P(d, fill, sw, extra) + P(mx(d), fill, sw, extra)

def line(d, color, w, op=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}" {extra}/>'

CHAR_DEFS = """
  <linearGradient id="hairG" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#C27C44"/><stop offset="0.55" stop-color="#CF8D52"/><stop offset="1" stop-color="#DDA369"/>
  </linearGradient>
  <linearGradient id="backG" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#B9753F"/><stop offset="0.6" stop-color="#AD6A37"/><stop offset="1" stop-color="#98592C"/>
  </linearGradient>
  <linearGradient id="irisG" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#3B1909"/><stop offset="0.5" stop-color="#8F4A1F"/><stop offset="1" stop-color="#DE9A58"/>
  </linearGradient>
  <radialGradient id="blushG">
    <stop offset="0" stop-color="#FF9A96" stop-opacity="0.55"/><stop offset="1" stop-color="#FF9A96" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="coinG" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFF3B0"/><stop offset="0.5" stop-color="#FFD24A"/><stop offset="1" stop-color="#E89B1C"/>
  </linearGradient>
  <filter id="soft" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="4"/></filter>
  <filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="6"/></filter>
  <filter id="glowS" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="3"/></filter>
"""

FACE = ("M 206 200 C 200 258, 204 298, 224 328 C 244 356, 282 376, 300 378 "
        "C 318 376, 356 356, 376 328 C 396 298, 400 258, 394 200 Z")

TOP = "C 164 144, 222 94, 300 94 C 378 94, 436 144, 442 226 "

BACK = ("M 158 226 " + TOP +
        "C 446 290, 440 350, 452 396 C 458 416, 470 432, 486 440 C 464 452, 438 450, 420 436 "
        "C 418 448, 410 458, 398 464 C 396 452, 390 444, 380 438 L 220 438 "
        "C 210 444, 204 452, 202 464 C 190 458, 182 448, 180 436 C 162 450, 136 452, 114 440 "
        "C 130 432, 142 416, 148 396 C 160 350, 154 290, 158 226 Z")

def back_hair():
    s = P(BACK, "url(#backG)", 2.6)
    s += f'<clipPath id="backClip"><path d="{BACK}"/></clipPath>'
    s += F("M 200 240 L 400 240 L 404 398 C 408 420, 400 434, 390 440 L 210 440 C 200 434, 192 420, 196 398 Z",
           "#7A4420", 0.55, 'clip-path="url(#backClip)"')
    # a few strand lines on the outer back hair
    for dd in ["M 166 300 C 162 350, 164 390, 150 424", "M 176 410 C 172 424, 164 434, 152 440"]:
        s += line(dd, "#8E5428", 1.8, 0.7) + line(mx(dd), "#8E5428", 1.8, 0.7)
    return s

def body():
    s = ""
    # arms below the sleeves
    arm = "M 130 590 L 124 720 L 184 720 L 186 606 Z"
    s += both(arm, SKIN, 2.4)
    # short sleeves
    sleeve = "M 206 440 C 174 446, 152 466, 146 500 L 128 590 L 188 606 L 190 490 Z"
    s += both(sleeve, WHITE, 2.4)
    sh = "M 136 552 L 129 589 L 187 604 L 189 570 Z"
    s += F(sh, SHIRT_SH, 0.8) + F(mx(sh), SHIRT_SH, 0.8)
    # neck
    s += P("M 272 348 L 268 416 C 280 427, 320 427, 332 416 L 328 348 Z", SKIN, 2.2)
    s += F("M 273 352 L 327 352 L 329 384 Q 300 404 271 384 Z", SKIN_SH, 0.95)
    # vest
    vest = ("M 180 720 L 188 600 C 188 560, 182 520, 180 488 C 180 462, 214 440, 262 422 L 338 422 "
            "C 386 440, 420 462, 420 488 C 418 520, 412 560, 412 600 L 420 720 Z")
    s += P(vest, VEST, 2.6)
    shade = "M 180 488 C 182 520, 188 560, 188 600 L 180 720 L 202 720 L 206 600 C 204 560, 196 520, 194 472 Z"
    s += F(shade, VEST_SH, 0.5) + F(mx(shade), VEST_SH, 0.5)
    # shirt inside the V
    s += P("M 256 424 L 300 536 L 344 424 Z", WHITE, 2.2)
    s += F("M 262 426 L 300 524 L 300 440 Z", SHIRT_SH, 0.7)
    s += line("M 300 446 L 300 530", "#B9C3DA", 1.8)
    s += f'<circle cx="300" cy="482" r="3.2" fill="#FFFFFF" stroke="#9AA6C4" stroke-width="1.4"/>'
    # V trim
    s += P("M 246 426 L 300 558 L 354 426 L 342 422 L 300 530 L 258 422 Z", VEST_SH, 2.2)
    # collar wings
    wing = "M 270 400 C 258 407, 248 418, 243 430 L 268 472 L 300 436 C 289 427, 279 414, 270 400 Z"
    s += both(wing, WHITE, 2.4)
    ws = "M 252 430 L 268 466 L 290 440 Z"
    s += F(ws, SHIRT_SH, 0.6) + F(mx(ws), SHIRT_SH, 0.6)
    # emblem on her left chest (viewer's right)
    s += P("M 352 512 L 378 512 L 378 528 C 378 538, 370 545, 365 548 C 360 545, 352 538, 352 528 Z", "#7B2D3B", 1.8)
    s += line("M 358 521 L 365 528 L 372 521", "#F3D58A", 2.2)
    s += '<circle cx="365" cy="536" r="1.8" fill="#F3D58A"/>'
    return s

SCLERA = "M -25 7 C -24 -10, -10 -24, 6 -24 C 18 -24, 27 -14, 27 -2 C 26 12, 15 23, 1 24 C -12 24, -24 18, -25 7 Z"
LASH = ("M -28 8 C -27 -12, -13 -29, 6 -29 C 17 -29, 25 -23, 29 -14 L 37 -19 L 33 -8 L 28 -3 "
        "C 23 -15, 15 -21, 5 -21 C -8 -21, -19 -10, -23 8 Z")

def eye(cx, cy, flip, uid):
    sgn = -1 if flip else 1
    g = [f'<g transform="translate({cx} {cy}) scale({sgn} 1)">']
    g.append(f'<clipPath id="e{uid}"><path d="{SCLERA}"/></clipPath>')
    g.append(f'<path d="{SCLERA}" fill="#FFFFFF"/>')
    g.append(f'<g clip-path="url(#e{uid})">')
    g.append('<ellipse cx="1" cy="1" rx="16" ry="22" fill="url(#irisG)" stroke="#3B1909" stroke-width="1.6"/>')
    g.append('<ellipse cx="1" cy="2" rx="6.5" ry="9.5" fill="#2A1006"/>')
    g.append('<path d="M -11 13 Q 1 25 13 13 Q 1 19 -11 13 Z" fill="#FFD9A0" opacity="0.9"/>')
    g.append('<path d="M -30 -34 L 34 -34 L 34 -9 Q 2 -18 -30 -4 Z" fill="#3B1909" opacity="0.42"/>')
    g.append('</g>')
    g.append(f'<path d="{LASH}" fill="#33150A"/>')
    g.append('<path d="M -11 25 Q 2 29 15 23" fill="none" stroke="#5A2E1C" stroke-width="1.6" stroke-linecap="round" opacity="0.75"/>')
    g.append('<path d="M -17 -30 Q 5 -39 25 -27" fill="none" stroke="#8A4E36" stroke-width="1.3" stroke-linecap="round" opacity="0.55"/>')
    g.append('</g>')
    g.append(f'<circle cx="{cx-6}" cy="{cy-9}" r="5.6" fill="#FFFFFF"/>')
    g.append(f'<circle cx="{cx+8}" cy="{cy+12}" r="2.5" fill="#FFFFFF" opacity="0.95"/>')
    return "".join(g)

def face():
    s = P(FACE, SKIN, 2.4)
    s += f'<clipPath id="faceClip"><path d="{FACE}"/></clipPath>'
    # soft shadow cast by the fringe
    s += F("M 190 190 L 410 190 L 410 262 Q 384 276 360 256 Q 332 262 306 292 Q 290 262 264 262 Q 244 268 226 270 Q 206 276 190 262 Z",
           SKIN_SH, 0.7, 'clip-path="url(#faceClip)" filter="url(#soft)"')
    s += '<ellipse cx="236" cy="312" rx="26" ry="14" fill="url(#blushG)"/><ellipse cx="364" cy="312" rx="26" ry="14" fill="url(#blushG)"/>'
    s += eye(254, 272, True, "L") + eye(346, 272, False, "R")
    # nose and mouth
    s += line("M 299 314 Q 297 320 301 322", "#D08E78", 1.8, 0.9)
    s += line("M 283 341 Q 299 352 320 338", "#8E3B32", 2.4)
    s += line("M 320 338 Q 323 336 324 333", "#8E3B32", 2.0)
    s += F("M 292 350 Q 301 354 310 349 Q 301 351 292 350 Z", "#E9A898", 0.8)
    return s

def strand(a, t, b, lean=0):
    """One bang: from notch a (right) down to tip t, back up to notch b (left)."""
    (ax, ay), (tx, ty), (bx, by) = a, t, b
    return (f"C {ax + 2} {ay + (ty - ay) * 0.5:.0f}, {tx + 10 + lean} {ty - 16}, {tx} {ty} "
            f"C {tx - 6 + lean} {ty - 22}, {bx + 2} {by + (ty - by) * 0.45:.0f}, {bx} {by} ")

NOTCH = [(392, 226), (360, 206), (328, 200), (292, 202), (254, 198), (220, 208)]
TIPS = [(384, 266, 6), (350, 254, 4), (305, 282, 0), (263, 256, -4), (229, 262, -6)]

def front_hair():
    d = "M 206 398 C 184 372, 166 330, 160 286 C 156 262, 157 240, 158 226 " + TOP
    d += "C 443 240, 444 262, 440 286 C 434 330, 416 372, 394 398 C 398 362, 398 322, 400 292 C 402 276, 403 262, 402 246 "
    d += f"C 400 238, 396 232, {NOTCH[0][0]} {NOTCH[0][1]} "
    for i, (tx, ty, lean) in enumerate(TIPS):
        d += strand(NOTCH[i], (tx, ty), NOTCH[i + 1], lean)
    d += "C 214 220, 208 244, 205 266 C 202 252, 200 248, 198 246 "
    d += "C 197 262, 198 276, 200 292 C 202 322, 202 362, 206 398 Z"
    s = P(d, "url(#hairG)", 2.6)
    s += f'<clipPath id="frontClip"><path d="{d}"/></clipPath>'
    # strand lines fanning from the crown
    crown = (308, 108)
    for (nx, ny) in NOTCH:
        mxp = nx + (crown[0] - nx) * 0.35
        myp = ny + (crown[1] - ny) * 0.62
        s += line(f"M {nx} {ny} Q {nx + (crown[0]-nx)*0.08:.0f} {ny - 34} {mxp:.0f} {myp:.0f}", HAIR_SH, 1.8, 0.75)
    # side-lock inner lines
    s += line("M 186 300 C 184 330, 190 360, 200 384", HAIR_SH, 1.8, 0.7)
    s += line(mx("M 186 300 C 184 330, 190 360, 200 384"), HAIR_SH, 1.8, 0.7)
    # shadow band under the crown and lighter tips, clipped to the hair
    s += F("M 150 250 Q 300 300 450 250 L 450 420 L 150 420 Z", "#E9B57C", 0.35, 'clip-path="url(#frontClip)" filter="url(#soft)"')
    # glossy highlights
    for dd in ["M 208 176 Q 226 152 252 140", "M 270 134 Q 298 128 326 133", "M 344 138 Q 370 148 388 172"]:
        s += line(dd, HAIR_HI, 6.5, 0.8)
    return s

def flower(cx, cy, r, rot=0):
    s = f'<g transform="translate({cx} {cy}) rotate({rot})">'
    for i in range(5):
        s += (f'<ellipse cx="0" cy="{-r*0.62:.1f}" rx="{r*0.42:.1f}" ry="{r*0.6:.1f}" fill="#FFFFFF" stroke="{LINE}" '
              f'stroke-width="1.8" transform="rotate({i*72})"/>')
    for i in range(5):
        s += (f'<ellipse cx="0" cy="{-r*0.55:.1f}" rx="{r*0.3:.1f}" ry="{r*0.46:.1f}" fill="#FFFFFF" transform="rotate({i*72})"/>')
    s += f'<circle cx="0" cy="0" r="{r*0.3:.1f}" fill="#FFD76A" stroke="{LINE}" stroke-width="1.5"/></g>'
    return s

def brows_and_pin():
    s = line("M 232 238 Q 256 229 280 239", "#7A4424", 3, 0.85)
    s += line("M 368 238 Q 344 229 320 239", "#7A4424", 3, 0.85)
    s += flower(398, 214, 15, -10)
    return s

def hand():
    s = ""
    dx = 14
    g = f'<g transform="translate({dx} 0)">'
    # forearm
    g += P("M 100 538 L 96 720 L 150 720 L 146 538 Z", SKIN, 2.4)
    g += F("M 132 540 L 138 720 L 150 720 L 146 540 Z", SKIN_SH, 0.6)
    # fist
    g += P("M 92 496 C 90 476, 104 466, 122 466 C 140 466, 152 476, 152 496 L 150 528 C 148 540, 136 546, 122 546 C 106 546, 94 540, 92 528 Z", SKIN, 2.4)
    for y in (484, 500, 516):
        g += line(f"M 151 {y} Q 140 {y - 3} 133 {y + 2}", "#D9A38E", 1.8)
    # thumb on top, ready to flick
    g += P("M 98 480 C 94 460, 102 444, 114 442 C 124 442, 130 454, 128 470 C 127 478, 122 484, 116 486 Z", SKIN, 2.4)
    g += line("M 106 450 Q 113 446 120 451", "#D9A38E", 1.6)
    return g + '</g>'

def coin(cx, cy):
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="30" ry="30" fill="#FFE27A" opacity="0.55" filter="url(#glow)"/>'
    s += f'<g transform="translate({cx} {cy}) rotate(-18)">'
    s += f'<ellipse cx="0" cy="3" rx="17" ry="11" fill="#B8770F" stroke="{LINE}" stroke-width="2"/>'
    s += f'<ellipse cx="0" cy="0" rx="17" ry="11" fill="url(#coinG)" stroke="{LINE}" stroke-width="2"/>'
    s += '<ellipse cx="0" cy="0" rx="11" ry="6.8" fill="none" stroke="#C98A1A" stroke-width="1.8"/>'
    s += '<path d="M -10 -4 Q -3 -8 5 -7.5" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" opacity="0.9"/>'
    s += '</g>'
    return s

def bolt(pts, w=4, op=1.0, col="#8FE6FF"):
    d = "M " + " L ".join(f"{x} {y}" for x, y in pts)
    return (line(d, col, w * 2.6, op * 0.55, 'filter="url(#glowS)"') +
            line(d, "#DFF8FF", w, op) + line(d, "#FFFFFF", max(1.2, w * 0.4), op))

TILT = 'transform="rotate(-3 300 400)"'

def character():
    return (f'<g {TILT}>' + back_hair() + '</g>' + body() +
            f'<g {TILT}>' + face() + front_hair() + brows_and_pin() + '</g>' + hand())

def character_fx():
    s = line("M 126 434 Q 110 404 110 372", "#FFE9A8", 2.6, 0.85, 'stroke-dasharray="2 8"')
    s += coin(112, 344)
    s += bolt([(40, 380), (58, 396), (48, 408), (70, 424)], 3)
    s += bolt([(140, 268), (152, 248), (144, 240), (162, 220)], 2.8)
    s += bolt([(470, 150), (488, 134), (480, 124), (504, 104)], 3.2)
    s += bolt([(500, 318), (516, 338), (506, 350), (530, 374)], 3)
    s += bolt([(60, 620), (42, 602), (54, 590), (32, 570)], 2.8)
    return s

def star(x, y, r, fill, op=1.0):
    k = r * 0.2
    d = (f"M {x} {y-r} Q {x+k} {y-k} {x+r} {y} Q {x+k} {y+k} {x} {y+r} "
         f"Q {x-k} {y+k} {x-r} {y} Q {x-k} {y-k} {x} {y-r} Z")
    return f'<path d="{d}" fill="{fill}" opacity="{op}"/>'

FONT = "'PingFang SC','Hiragino Sans GB','Microsoft YaHei','Noto Sans CJK SC','Noto Sans SC',sans-serif"

def chip(x, y, w, label, color):
    return (f'<g transform="translate({x} {y})">'
            f'<rect width="{w}" height="62" rx="18" fill="#FFFFFF" fill-opacity="0.07" stroke="{color}" stroke-opacity="0.9" stroke-width="2.5"/>'
            f'<text x="{w/2}" y="41" text-anchor="middle" font-size="27" fill="{color}">{label}</text></g>')

def arrow(x, y):
    return (f'<path d="M {x} {y} h 26" stroke="#9FB4F5" stroke-width="3.5" stroke-linecap="round" opacity="0.9"/>'
            f'<path d="M {x+22} {y-9} l 10 9 l -10 9" fill="none" stroke="#9FB4F5" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.9"/>')

def traces():
    """Faint PCB traces in the background."""
    s = '<g fill="none" stroke="#6FD6FF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity="0.16">'
    paths = [
        "M 0 44 H 180 l 22 -22 H 420",
        "M 0 300 H 120 l 18 -18 H 300 l 16 16 H 520",
        "M 520 24 H 700 l 20 20 H 860",
        "M 600 316 H 780 l 22 -22 H 900",
        "M 1200 60 H 1120 l -20 20",
        "M 1200 300 H 1150",
    ]
    for p in paths:
        s += f'<path d="{p}"/>'
    s += '</g><g fill="#6FD6FF" opacity="0.22">'
    for (x, y) in [(420, 22), (520, 298), (860, 44), (900, 294), (1100, 80), (520, 24), (600, 316)]:
        s += f'<circle cx="{x}" cy="{y}" r="4.5"/>'
    s += '</g>'
    return s

def banner():
    W, H = 1200, 340
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="从零学 C 到 AI 宠物小车">',
         '<!-- 由 src/draw_banner_repo.py 生成。角色：御坂美琴（《某科学的超电磁炮》），同人绘制，角色版权归原作者和版权方所有。 -->']
    o.append('<defs>')
    o.append("""
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#0D1230"/><stop offset="0.55" stop-color="#1A1F55"/><stop offset="1" stop-color="#2B2170"/>
  </linearGradient>
  <radialGradient id="aura" cx="0.5" cy="0.5" r="0.5">
    <stop offset="0" stop-color="#8FE6FF" stop-opacity="0.55"/><stop offset="0.55" stop-color="#5B8CFF" stop-opacity="0.22"/><stop offset="1" stop-color="#5B8CFF" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="beam" gradientUnits="userSpaceOnUse" x1="70" y1="0" x2="700" y2="0">
    <stop offset="0" stop-color="#FFB347" stop-opacity="0"/><stop offset="0.25" stop-color="#FFB347" stop-opacity="0.9"/>
    <stop offset="0.8" stop-color="#FFF1C4"/><stop offset="1" stop-color="#FFFFFF"/>
  </linearGradient>
  <linearGradient id="titleG" gradientUnits="userSpaceOnUse" x1="70" y1="60" x2="70" y2="116">
    <stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#CFE4FF"/>
  </linearGradient>
  <linearGradient id="accentG" gradientUnits="userSpaceOnUse" x1="380" y1="0" x2="720" y2="0">
    <stop offset="0" stop-color="#7FE3FF"/><stop offset="1" stop-color="#FFD27A"/>
  </linearGradient>
  <clipPath id="card"><rect width="1200" height="340" rx="28"/></clipPath>""")
    o.append(CHAR_DEFS)
    o.append('</defs>')
    o.append('<g clip-path="url(#card)">')
    o.append('<!-- 背景：夜空渐变 + 电路板走线 -->')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    o.append(traces())
    o.append('<!-- 角色身后的电光 -->')
    o.append('<ellipse cx="1046" cy="180" rx="330" ry="250" fill="url(#aura)"/>')
    # distant lightning toward the title
    o.append(bolt([(912, 112), (872, 90), (884, 78), (832, 54), (844, 44), (800, 26)], 2.4, 0.5))
    o.append(bolt([(1140, 250), (1168, 262), (1158, 276), (1192, 296)], 2.4, 0.5))
    for (x, y, r, c, op) in [(742, 96, 9, "#FFD27A", 0.9), (812, 176, 6, "#8FE6FF", 0.9), (1168, 40, 10, "#FFD27A", 0.9),
                             (1126, 96, 5, "#FFFFFF", 0.8), (486, 28, 5, "#8FE6FF", 0.7), (36, 180, 6, "#FFD27A", 0.6),
                             (840, 300, 5, "#FF9EBB", 0.8)]:
        o.append(star(x, y, r, c, op))
    o.append('<!-- 标题、副标题、学习路线 -->')
    o.append(f'<g font-family="{FONT}" font-weight="800">')
    o.append(f'<text x="70" y="108" font-size="56"><tspan fill="url(#titleG)">从零学 C 到 </tspan><tspan fill="url(#accentG)">AI 宠物小车</tspan></text>')
    o.append('</g>')
    # railgun streak under the title
    o.append('<rect x="70" y="126" width="630" height="5" rx="2.5" fill="url(#beam)"/>')
    o.append('<circle cx="700" cy="128.5" r="9" fill="#FFE9A8" opacity="0.9" filter="url(#glowS)"/><circle cx="700" cy="128.5" r="4" fill="#FFFFFF"/>')
    o.append(f'<text x="72" y="170" font-size="25" fill="#B4C2F0" font-family="{FONT}">嵌入式学习日记 · 课程笔记 · 刷题 · 项目</text>')
    # chips
    o.append(f'<g font-family="{FONT}" font-weight="800">')
    x = 70; y = 212
    for i, (label, w, col) in enumerate([("C 语言", 136, "#7DB8FF"), ("ESP32", 136, "#6BE3A6"), ("FreeRTOS", 160, "#FFCB5C"), ("AI 小车", 136, "#FF9EBB")]):
        o.append(chip(x, y, w, label, col))
        x += w
        if i < 3:
            o.append(arrow(x + 12, y + 31))
            x += 56
    o.append('</g>')
    o.append('<!-- 角色：御坂美琴（正常比例半身像，同人绘制） -->')
    o.append('<g transform="translate(860 -46) scale(0.62)">')
    o.append(character())
    o.append(character_fx())
    o.append('</g>')
    o.append('</g></svg>')
    return "\n".join(o)

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here, "..", "banner-repo.svg"), "w", encoding="utf-8").write(banner() + "\n")
    print("ok")
