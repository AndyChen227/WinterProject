"""Composite backgrounds + symbols onto the transparent Unity renders and build a contact sheet.
usage: compose.py <renders_dir> <recipes/expressions.json> <out_dir> [recipes/symbols-still.json]"""
import sys, json, os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
SRC, SPEC, OUT = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
OV = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else {}
W, H, K = 480, 640, 4          # tile size (2x the 240x320 screen), supersample for symbols
FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FZ = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
BLUE, RED, YEL, GRN = (66,133,244), (234,67,53), (251,188,4), (52,168,83)
def hexc(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def grad(c0, c1):
    a, b = hexc(c0), hexc(c1); g = Image.new('RGB', (1, H))
    for y in range(H):
        t = y/(H-1); g.putpixel((0, y), tuple(round(a[i]+(b[i]-a[i])*t) for i in range(3)))
    return g.resize((W, H))
def outline(layer, px, col=(255,255,255,255)):
    a = layer.split()[3]; d = a.filter(ImageFilter.GaussianBlur(px*.75)).point(lambda v: 255 if v > 18 else 0).filter(ImageFilter.GaussianBlur(1.2))
    o = Image.new('RGBA', layer.size, col); o.putalpha(d); return Image.alpha_composite(o, layer)
def star4(d, cx, cy, r, col):
    pts = []
    for i in range(8):
        ang = math.pi/4*i - math.pi/2; rr = r if i % 2 == 0 else r*.32
        pts.append((cx+rr*math.cos(ang), cy+rr*math.sin(ang)))
    d.polygon(pts, fill=col)
def star5(d, cx, cy, r, col):
    pts = []
    for i in range(10):
        ang = math.pi/5*i - math.pi/2; rr = r if i % 2 == 0 else r*.45
        pts.append((cx+rr*math.cos(ang), cy+rr*math.sin(ang)))
    d.polygon(pts, fill=col)
def heart(d, cx, cy, s, col):
    d.ellipse((cx-s, cy-s*.9, cx, cy+s*.1), fill=col); d.ellipse((cx, cy-s*.9, cx+s, cy+s*.1), fill=col)
    d.polygon([(cx-s*.96, cy-s*.18), (cx+s*.96, cy-s*.18), (cx, cy+s*1.0)], fill=col)
def dropshape(d, cx, cy, s, col):
    d.polygon([(cx, cy-s*1.25), (cx-s*.62, cy+s*.05), (cx+s*.62, cy+s*.05)], fill=col)
    d.ellipse((cx-s*.7, cy-s*.45, cx+s*.7, cy+s*.95), fill=col)
def bolt(d, x, y, s, col, flip=1):
    p = [(0,-1.3),(.55,-1.3),(.15,-.25),(.7,-.25),(-.35,1.3),(-.05,.2),(-.6,.2)]
    d.polygon([(x+flip*a*s, y+b*s) for a, b in p], fill=col)
def text(layer, s, x, y, size, col, ang=0):
    f = ImageFont.truetype(FB, size); t = Image.new('RGBA', (size*2, size*2), (0,0,0,0))
    ImageDraw.Draw(t).text((size, size), s, font=f, fill=col, anchor='mm')
    if ang: t = t.rotate(ang, resample=Image.BICUBIC)
    layer.alpha_composite(t, (int(x-size), int(y-size)))
def symbol(kind, x, y, u):
    """x,y centre and u unit size, all in supersampled px. returns RGBA layer"""
    C = int(u*5); ox, oy = int(x-C/2), int(y-C/2); x, y = C/2, C/2
    L = Image.new('RGBA', (C, C), (0,0,0,0)); d = ImageDraw.Draw(L); ol = int(u*.09)
    def fin(L):
        F = Image.new('RGBA', (W*K, H*K), (0,0,0,0)); F.alpha_composite(L, (max(ox,0), max(oy,0)), (max(-ox,0), max(-oy,0))); return F
    if kind == 'bars':
        for i, hh in enumerate((.55, 1.0, .7, .9)):
            bx = x + (i-1.5)*u*.42; d.rounded_rectangle((bx-u*.13, y+u*.5-hh*u, bx+u*.13, y+u*.5), u*.13, fill=GRN+(255,))
    elif kind == 'dots':
        for i, c in enumerate((BLUE, RED, YEL, GRN)):
            bx = x + (i-1.5)*u*.46; by = y - (u*.22 if i in (1,) else 0) - (u*.1 if i == 2 else 0)
            d.ellipse((bx-u*.17, by-u*.17, bx+u*.17, by+u*.17), fill=c+(255,))
    elif kind == 'sparkle':
        star4(d, x, y, u*.62, YEL+(255,)); star4(d, x+u*.62, y-u*.55, u*.3, YEL+(255,)); star4(d, x-u*.5, y+u*.6, u*.24, YEL+(255,))
    elif kind == 'star':
        star5(d, x, y, u*.6, YEL+(255,))
    elif kind == 'zzz':
        text(L, 'Z', x+u*.45, y-u*.4, int(u*.95), (103,88,196,255), -8); text(L, 'z', x-u*.1, y+u*.15, int(u*.7), (103,88,196,255), -8); text(L, 'z', x-u*.5, y+u*.55, int(u*.5), (103,88,196,255), -8)
    elif kind == 'anger':
        w = int(u*.2)
        for sx, sy in ((-1,-1),(1,-1),(-1,1),(1,1)):
            cx, cy = x+sx*u*.52, y+sy*u*.52
            d.arc((cx-u*.36, cy-u*.36, cx+u*.36, cy+u*.36), {(-1,-1):0,(1,-1):90,(1,1):180,(-1,1):270}[(sx,sy)], {(-1,-1):0,(1,-1):90,(1,1):180,(-1,1):270}[(sx,sy)]+90, fill=RED+(255,), width=w)
    elif kind == 'bang':
        text(L, '!', x, y, int(u*1.7), (234,67,53,255), -10)
    elif kind == 'shock':
        text(L, '!', x-u*.22, y, int(u*1.5), (66,133,244,255), 8); text(L, '?', x+u*.38, y-u*.05, int(u*1.5), (66,133,244,255), -10)
    elif kind == 'question':
        text(L, '?', x, y, int(u*1.7), (103,88,196,255), -10)
    elif kind == 'sweat':
        dropshape(d, x, y, u*.5, (143,196,245,255)); d.ellipse((x-u*.24, y+u*.02, x-u*.04, y+u*.3), fill=(255,255,255,255))
    elif kind == 'puff':
        for dx, dy, r in ((0,0,.38),(.42,-.12,.3),(.8,-.02,.24),(.35,.2,.26)):
            d.ellipse((x+(dx-r)*u, y+(dy-r)*u, x+(dx+r)*u, y+(dy+r)*u), fill=(255,255,255,255))
        L = outline(L, int(u*.07), (188,120,120,255)); return fin(L)
    elif kind == 'heart':
        heart(d, x, y, u*.48, (240,98,146,255)); heart(d, x+u*.75, y-u*.6, u*.27, (240,98,146,255))
    elif kind == 'spark':
        bolt(d, x, y, u*.6, (255,235,120,255)); bolt(d, x-u*1.1, y+u*.9, u*.36, (255,235,120,255), -1)
        L = outline(L, int(u*.08), (66,133,244,255)); return fin(outline(L, int(u*.06)))
    return fin(outline(L, ol))
DEF = dict({'x': .82, 'y': .13, 'u': .17}, **OV.get('_default', {}))
os.makedirs(OUT, exist_ok=True); tiles = []
for s in SPEC:
    name = f"{s['n']:02d}_{s['id']}"; p = f"{SRC}/{name}.png"
    tile = grad(*s['bg']).convert('RGBA')
    if os.path.exists(p):
        r = Image.open(p).convert('RGBA'); r = r.resize((W, H), Image.LANCZOS); tile.alpha_composite(r)
    o = dict(DEF, **OV.get(s['id'], {}))
    for kind in ([s['sym']] if s.get('sym') else []) + o.get('extra', []):
        pass
    if s.get('sym'):
        L = symbol(s['sym'], o['x']*W*K, o['y']*H*K, o['u']*W*K).resize((W, H), Image.LANCZOS); tile.alpha_composite(L)
        for e in o.get('more', []):
            L = symbol(s['sym'], e['x']*W*K, e['y']*H*K, e['u']*W*K).resize((W, H), Image.LANCZOS); tile.alpha_composite(L)
    tile = tile.convert('RGB'); tile.save(f"{OUT}/{name}.png"); tile.resize((240, 320), Image.LANCZOS).save(f"{OUT}/{name}_240.png"); tiles.append((s, tile))
# contact sheet
G, P, LBL, TS = 20, 40, 46, 300
tw, th = TS, TS*4//3
sheet = Image.new('RGB', (P*2+6*tw+5*G, P+70+4*(th+LBL)+3*G+P), '#FFFFFF'); d = ImageDraw.Draw(sheet)
d.text((P, P-6), OV.get('_title', '24 个表情 · 静态版'), font=ImageFont.truetype(FZ, 40), fill=(32,33,36))
f = ImageFont.truetype(FZ, 26)
for k, (s, t) in enumerate(tiles):
    x = P+(k % 6)*(tw+G); y = P+70+(k//6)*(th+LBL+G)
    m = Image.new('L', (tw, th), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, tw-1, th-1), 22, fill=255)
    sheet.paste(t.resize((tw, th), Image.LANCZOS), (x, y), m); d.text((x+4, y+th+8), f"{s['n']}  {s['zh']}", font=f, fill=(32,33,36))
sheet.save(f"{OUT}/contact_sheet_24.png"); print(sheet.size)
