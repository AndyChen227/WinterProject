#!/usr/bin/env python3
"""首页横幅生成脚本：输出 banner-repo.svg（1200x340 矢量图）。

横幅只有标题、学习路线和右边的硬币、电光装饰，全部用代码画出来。
首页的御坂美琴同人图是单独的一张图，放在 fanart/ 里，不在这张横幅上。

运行：python3 draw_banner_repo.py
"""
import os

LINE = "#4A2618"

def line(d, color, w, op=1.0, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}" {extra}/>'

FX_DEFS = """
  <linearGradient id="coinG" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFF3B0"/><stop offset="0.5" stop-color="#FFD24A"/><stop offset="1" stop-color="#E89B1C"/>
  </linearGradient>
  <linearGradient id="shot" gradientUnits="userSpaceOnUse" x1="860" y1="0" x2="1200" y2="0">
    <stop offset="0" stop-color="#FFB347" stop-opacity="0"/><stop offset="0.45" stop-color="#FFC25E" stop-opacity="0.85"/><stop offset="1" stop-color="#FFF6DA"/>
  </linearGradient>
  <filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9"/></filter>
  <filter id="glowS" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="3"/></filter>
"""

def coin(cx, cy, r):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r * 1.5}" fill="#FFE27A" opacity="0.45" filter="url(#glow)"/>'
    s += f'<g transform="translate({cx} {cy}) rotate(-16)">'
    s += f'<ellipse cx="0" cy="{r * 0.12:.1f}" rx="{r}" ry="{r * 0.72:.1f}" fill="#B8770F" stroke="{LINE}" stroke-width="3"/>'
    s += f'<ellipse cx="0" cy="0" rx="{r}" ry="{r * 0.72:.1f}" fill="url(#coinG)" stroke="{LINE}" stroke-width="3"/>'
    s += f'<ellipse cx="0" cy="0" rx="{r * 0.68:.1f}" ry="{r * 0.47:.1f}" fill="none" stroke="#C98A1A" stroke-width="3"/>'
    s += f'<path d="M {-r*0.55:.1f} {-r*0.24:.1f} Q {-r*0.15:.1f} {-r*0.5:.1f} {r*0.3:.1f} {-r*0.46:.1f}" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity="0.9"/>'
    s += '</g>'
    return s

def bolt(pts, w=4, op=1.0, col="#8FE6FF"):
    d = "M " + " L ".join(f"{x} {y}" for x, y in pts)
    return (line(d, col, w * 2.6, op * 0.55, 'filter="url(#glowS)"') +
            line(d, "#DFF8FF", w, op) + line(d, "#FFFFFF", max(1.2, w * 0.4), op))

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
         '<!-- 由 src/draw_banner_repo.py 生成。 -->']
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
    o.append(FX_DEFS)
    o.append('</defs>')
    o.append('<g clip-path="url(#card)">')
    o.append('<!-- 背景：夜空渐变 + 电路板走线 -->')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    o.append(traces())
    o.append('<!-- 右边的装饰：一枚弹起的硬币、电光和一道炮击的光 -->')
    o.append('<ellipse cx="1030" cy="170" rx="300" ry="230" fill="url(#aura)"/>')
    o.append('<rect x="860" y="166" width="340" height="8" rx="4" fill="url(#shot)" opacity="0.9"/>')
    o.append('<rect x="900" y="150" width="300" height="40" fill="url(#shot)" opacity="0.18" filter="url(#glow)"/>')
    o.append(bolt([(1010, 96), (984, 70), (1000, 60), (966, 30)], 3, 0.9))
    o.append(bolt([(1066, 104), (1094, 82), (1082, 70), (1118, 42)], 3, 0.9))
    o.append(bolt([(966, 204), (934, 222), (946, 236), (906, 262)], 3, 0.9))
    o.append(bolt([(1078, 230), (1104, 252), (1090, 264), (1126, 296)], 3, 0.9))
    o.append(bolt([(912, 112), (872, 90), (884, 78), (832, 54), (844, 44), (800, 26)], 2.4, 0.5))
    o.append(bolt([(1140, 250), (1168, 262), (1158, 276), (1192, 296)], 2.4, 0.5))
    o.append(coin(1030, 170, 46))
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
    o.append('</g></svg>')
    return "\n".join(o)

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    open(os.path.join(here, "..", "banner-repo.svg"), "w", encoding="utf-8").write(banner() + "\n")
    print("ok")
