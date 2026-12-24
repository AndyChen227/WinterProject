"""Bake the face textures: pick eyes and a mouth from the model's face atlas (1024x1024, cells 256x128:
12 eye sets in rows 0-3, 9 mouths in rows 4-7) and add brows, blush, tears, gaze.
usage: faces.py <face_atlas.png> <out_dir> <recipes/expressions.json | recipes/face-variants.json>
The atlas is the model's own face texture; it is not in this repository."""
import sys, json, os
from PIL import Image, ImageDraw, ImageChops, ImageOps, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]
A = Image.open(SRC).convert('RGB')
SK = (230, 195, 182)
def cell(c, r): return A.crop((c*256, r*128, c*256+256, r*128+128))
E = {1:(0,0),2:(1,0),3:(2,0),4:(3,0),5:(0,1),6:(1,1),7:(2,1),8:(3,1),9:(0,2),10:(1,2),11:(0,3),12:(1,3)}
M = {1:(0,4),2:(3,4),3:(0,5),4:(1,5),5:(2,5),6:(3,5),7:(0,6),8:(3,6),9:(0,7)}
def edit_eyes(src, tiny=None, gaze=None):
    """Repaint the irises at 4x so edges stay smooth: tiny = radius of a small drawn iris
    (shocked eyes); gaze = (dx, dy) moves the real irises sideways inside the eye opening."""
    import numpy as np
    S = 4; W, H = 256*S, 128*S
    up = src.resize((W, H), Image.BICUBIC); a = np.asarray(up).astype(int); af = a.astype(float)
    R, G, B = a[..., 0], a[..., 1], a[..., 2]; sm = R+G+B
    yy, xx = np.mgrid[0:H, 0:W]; yy = yy/S; xx = xx/S
    out = af.copy(); touched = np.zeros((H, W), bool)
    def L(m): return Image.fromarray((m*255).astype('uint8'))
    def close(m, px): k = 2*int(px*S)+1; return np.asarray(L(m).filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.MinFilter(k))) > 127
    def erode(m, px): return np.asarray(L(m).filter(ImageFilter.MinFilter(2*int(px*S)+1))) > 127
    def dilate(m, px): return np.asarray(L(m).filter(ImageFilter.MaxFilter(2*int(px*S)+1))) > 127
    def smooth(m, px=0.8): return np.asarray(L(m).filter(ImageFilter.GaussianBlur(px*S))) > 127
    def soft(m, px=0.35): return np.asarray(L(m).filter(ImageFilter.GaussianBlur(px*S))).astype(float)/255.0
    def ell(x0, y0, rx, ry): return ((xx-x0)/rx)**2+((yy-y0)/ry)**2 <= 1
    def component(m, x, y):
        im = L(m).copy(); sx, sy = int(x*S), int(y*S)
        if im.getpixel((sx, sy)) != 255: return m
        ImageDraw.floodfill(im, (sx, sy), 128); return np.asarray(im) == 128
    draw = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(draw); dbg = []
    cols = np.tile(np.array([244.0, 242.0, 248.0]), (H, 1))               # the clean eye white of this face texture
    brown0 = (R-B > 14) & (sm >= 90) & (sm < 580)
    sclera0 = (sm > 430) & (B >= R-10) & (B > 140)
    darkn = (sm < 200) & (R-B <= 20)
    for ei, cx in enumerate((71, 189)):
        loose = ell(cx, 72, 24, 29); tight = ell(cx, 74, 17, 20)
        # where the iris is: the columns that hold a tall run of brown
        cnt = (brown0 & loose & (yy >= 50) & (yy < 99)).sum(axis=0); cc = np.nonzero(cnt >= 14*S)[0]
        ic = (cc[0]+cc[-1])/2.0/S; rx = (cc[-1]-cc[0])/2.0/S
        # the lower edge of the upper lash, column by column: the first iris brown or eye white from the top.
        # Columns that run down the iris outline give no clean value; a median over 7 px bridges them.
        lb = np.full(W, np.nan); r0 = 44*S; r1 = 80*S
        for x in range(int((cx-26)*S), int((cx+26)*S)):
            dk = darkn[r0:r1, x]; run = 0; start = -1
            for i in range(len(dk)):                                      # the lash: the first dark run at least 1.5 px tall
                run = run+1 if dk[i] else 0
                if run >= int(1.5*S): start = i; break
            if start < 0: continue
            ys = np.nonzero(brown0[r0+start:r1, x] | sclera0[r0+start:r1, x])[0]
            if len(ys): lb[x] = r0+start+ys[0]
        xi = np.nonzero(~np.isnan(lb))[0]; lbf = np.interp(np.arange(W), xi, lb[xi]); k = 7*S//2
        lbm = np.array([np.median(lbf[max(0, x-k):x+k+1]) for x in range(W)])
        below = np.arange(H)[:, None] >= lbm[None, :]                    # under the lash line
        core = ell(ic, 74, rx+4.5, 28) & below & (yy < 99.5)
        brown = loose & (R-B > 14) & (sm < 580) & ((sm >= 90) | core)
        thin = (sm < 420) & (R-B <= 14) & core                           # iris outline
        bright = loose & (sm > 600) & (B > 200)                          # highlights and clean eye white
        sclera = loose & sclera0                                         # eye white, shaded parts too
        op = erode(component(smooth(close(brown | sclera | thin | (tight & (yy >= 56)), 1.5)), cx, 76), 0.5)
        iris = component(smooth(close(brown | thin | (bright & ell(ic, 74, rx+3, 25)), 2.0)), ic, 76)
        vac = dilate(iris, 0.75) & dilate(op, 1.0)
        dbg.append(dict(op=op, iris=iris, lbm=lbm, ic=ic, rx=rx))
        if not gaze:
            # without the iris, a narrow nook it used to fill at the corner of the eye would stay as a white bump:
            # round the opening (drop what is narrower than about 5 px) and give that nook back to the skin
            rnd = dilate(erode(op, 2.5), 2.5); nook = vac & ~dilate(rnd, 0.75)
            an = soft(nook)[..., None]; out[:] = out*(1-an) + np.array(SK, float)*an; touched |= an[..., 0] > 0.01
            av = soft(vac & ~nook)[..., None]; out[:] = out*(1-av) + cols[:, None, :]*av; touched |= av[..., 0] > 0.01
        if gaze:
            g = gaze[ei] if isinstance(gaze[0], (list, tuple)) else gaze   # one (dx, dy) for both eyes, or one per eye
            dx, dy = int(g[0]*S), int(g[1]*S)
            # the part of the iris hidden under the lash does not exist in the texture: grow the sprite
            # upwards from just under the lash line, so that no gap opens when it moves
            spr = af.copy(); ext = iris.copy(); e = int(1.5*S); up = 12*S
            for x in np.nonzero(iris.any(axis=0))[0]:
                t = np.nonzero(iris[:, x])[0][0]
                if t > lbm[x] + 2*S: continue                             # this column starts lower (the highlight blob)
                spr[max(0, t-up):t+e, x] = af[t+e, x]; ext[max(0, t-up):t, x] = True
            clip = np.where(yy <= 90, soft(dilate(op, 1.25)), soft(op))   # reach a little under the lash, not over the skin below
            mext = np.roll(np.roll(ext, dx, axis=1), dy, axis=0)
            # eye white only where the moved iris will not sit, so that no white shows through at its rim
            av = soft(vac & ~dilate(mext, 1.0))[..., None]; out[:] = out*(1-av) + cols[:, None, :]*av; touched |= av[..., 0] > 0.01
            ai = (soft(mext) * clip)[..., None]
            moved = np.roll(np.roll(spr, dx, axis=1), dy, axis=0)
            out[:] = out*(1-ai) + moved*ai; touched |= ai[..., 0] > 0.01
        if tiny:
            r = tiny; ry = r*1.22; q = r/9.0; pc = cx-1 if cx < 128 else cx-3
            d.ellipse(((pc-r)*S, (73-ry)*S, (pc+r)*S, (73+ry)*S), fill=(112, 64, 48, 255), outline=(46, 24, 18, 255), width=int(1.5*S))
            d.ellipse(((pc-4*q)*S, (73-5*q)*S, (pc+4*q)*S, (73+5*q)*S), fill=(38, 20, 16, 255))
            d.ellipse(((pc+2*q)*S, (73-8*q)*S, (pc+6*q)*S, (73-4*q)*S), fill=(255, 255, 255, 255))
    big = Image.fromarray(out.round().clip(0, 255).astype('uint8')).convert('RGBA'); big.alpha_composite(draw)
    small = big.convert('RGB').resize((256, 128), Image.LANCZOS)
    tm = touched | (np.asarray(draw)[..., 3] > 0)
    region = L(tm).filter(ImageFilter.MaxFilter(2*S+1)).resize((256, 128), Image.LANCZOS).point(lambda v: 255 if v > 8 else 0)
    res = src.copy(); res.paste(small, (0, 0), region); edit_eyes.dbg = dbg; return res
def eyes(eye, brow='n', dy=0, joy=False, tiny=False, gaze=None):
    src = cell(*E[eye])
    if gaze or tiny: src = edit_eyes(src, (9 if tiny is True else tiny) if tiny else None, gaze)
    if brow == 'own': return src.copy()
    im = Image.new('RGB', (256, 128), SK)
    if joy:
        j = cell(*E[9]); m = Image.new('L', (256, 128), 0); d = ImageDraw.Draw(m)
        P = [(24,92),(24,67),(64,66.5),(84,75),(100,92)]
        d.polygon(P, fill=255); d.polygon([(256-x, y) for x, y in P], fill=255)
        im.paste(j, (0, -1), m.transform((256,128), Image.AFFINE, (1,0,0,0,1,1)))
    else:
        im.paste(src.crop((0, 42, 256, 128)), (0, 42))
    b = cell(*E[3])
    for k, (x0, x1) in enumerate(((20, 112), (142, 234))):
        br = b.crop((x0, 14, x1, 41)); d2 = dy
        if brow == 'sad': br = ImageOps.mirror(br)
        if brow == 'quirk': d2 = (9, -1)[k]   # one brow low, the other left high
        box = (x0, 14+d2, x1, 41+d2); im.paste(ImageChops.darker(im.crop(box), br), box)
    return im
def swap_eyes(im, other, which=(0, 1), protect=False):
    """Blink frames: take the eyes (lashes and what lies between them) out of the eye strip `im` and put in
    the ones of the eye strip `other`, leaving the brows of `im` alone. which: 0 = left half, 1 = right half."""
    import numpy as np
    S = 4; W, H = 256*S, 128*S
    yy, xx = np.mgrid[0:H, 0:W]; yy = yy/S; xx = xx/S
    def L(m): return Image.fromarray((m*255).astype('uint8'))
    def dil(m, px): return np.asarray(L(m).filter(ImageFilter.MaxFilter(2*int(px*S)+1))) > 127
    def clo(m, px): k = 2*int(px*S)+1; return np.asarray(L(m).filter(ImageFilter.MaxFilter(k)).filter(ImageFilter.MinFilter(k))) > 127
    def soft(m, px=0.4): return np.asarray(L(m).filter(ImageFilter.GaussianBlur(px*S))).astype(float)/255.0
    def ero(m, px): return np.asarray(L(m).filter(ImageFilter.MinFilter(2*int(px*S)+1))) > 127
    def eyemask(p, cx, thick=False):
        a = np.asarray(p.resize((W, H), Image.BICUBIC)).astype(int); R, G, B = a[..., 0], a[..., 1], a[..., 2]; sm = R+G+B
        box = (abs(xx-cx) <= 50) & (yy >= 40) & (yy <= 106)
        dark = (sm < 200) & (R-B <= 20)                                   # lashes, outlines
        scl = (sm > 430) & (B >= R-10) & (B > 140)                        # eye white
        iris = (R-B > 14) & (sm < 300) & (((xx-cx)/26)**2+((yy-74)/27)**2 <= 1)
        low = (sm < 520) & (yy >= 96) & (abs(xx-cx) <= 30)                # the small lower-lash marks
        dk = dil(ero(dark, 0.9), 0.9) if thick else dark                  # thick: drop thin dark lines (a brow line that touches the lash)
        m = clo((dk | scl | iris) & box, 1.0); im2 = L(m).copy()
        for sy in range(54*S, 98*S, 2*S):                                 # keep what touches the middle of the eye
            for sx in range(int((cx-16)*S), int((cx+16)*S), 2*S):
                if im2.getpixel((sx, sy)) == 255: ImageDraw.floodfill(im2, (sx, sy), 128)
        got = np.asarray(im2) == 128
        if thick: got = got | (dark & box & dil(got, 2.5))                # the fine lash ends that hang on it
        hole = L(~got).copy(); ImageDraw.floodfill(hole, (int(cx*S), 2), 128)   # what the outside cannot reach is inside the eye
        got = got | (np.asarray(hole) == 255) | (low & box)
        ring = dil(got, 5.0) & ~dil(got, 2.5) & (sm > 560)                # the skin around this eye
        skin = np.median(a[ring], axis=0) if ring.sum() > 50 else np.array(SK, float)
        brow = (R-B > 46) & (sm < 560) & ~got                             # brow colour: never rubbed out
        return got, a.astype(float), skin, brow
    base = np.asarray(im.resize((W, H), Image.BICUBIC)).astype(float); out = base.copy(); touched = np.zeros((H, W), bool)
    for k in which:
        cx = (71, 189)[k]
        mb, _, skin, brow = eyemask(im, cx, protect); mo, ao, _, _ = eyemask(other, cx)
        ae = soft((dil(mb, 2.0) | (dil(mb, 3.25) & ~dil(brow, 0.5))), 0.6)[..., None]; out = out*(1-ae) + skin*ae
        an = soft(dil(mo, 0.75))[..., None]; out = out*(1-an) + ao*an
        touched |= (ae[..., 0] > 0.01) | (an[..., 0] > 0.01)
    small = Image.fromarray(out.round().clip(0, 255).astype('uint8')).resize((256, 128), Image.LANCZOS)
    region = L(touched).filter(ImageFilter.MaxFilter(2*S+1)).resize((256, 128), Image.LANCZOS).point(lambda v: 255 if v > 8 else 0)
    res = im.copy(); res.paste(small, (0, 0), region); return res
def blush(im, a):
    if not a: return im
    L = Image.new('L', (256*4, 128*4), 0); d = ImageDraw.Draw(L)
    for x in (42, 214): d.ellipse(((x-25)*4, (110-12)*4, (x+25)*4, (110+12)*4), fill=int(255*a))
    L = L.filter(ImageFilter.GaussianBlur(22)).resize((256, 128), Image.LANCZOS)
    return Image.composite(Image.new('RGB', (256,128), (238,112,112)), im, L)
def lines(im):  # embarrassed hatch lines on the cheeks
    S = 4; o = Image.new('RGBA', (256*S, 128*S), (0,0,0,0)); d = ImageDraw.Draw(o)
    for cx in (42, 214):
        for k in (-9, -3, 3, 9): d.line(((cx+k+2)*S, 104*S, (cx+k-2)*S, 114*S), fill=(214,84,92,255), width=S+2)
    o = o.resize((256,128), Image.LANCZOS); im = im.convert('RGBA'); im.alpha_composite(o); return im.convert('RGB')
def drop(d, S, x, y, w, h):
    d.polygon([(x*S, (y-h*.62)*S), ((x-w/2)*S, (y+h*.1)*S), ((x+w/2)*S, (y+h*.1)*S)], fill=(214,238,255,255), outline=None)
    d.ellipse(((x-w/2)*S, (y-h*.2)*S, (x+w/2)*S, (y+h*.42)*S), fill=(214,238,255,255))
def tears(im, kind, pos):
    S = 4; o = Image.new('RGBA', (256*S, 128*S), (0,0,0,0)); d = ImageDraw.Draw(o)
    if kind == 'drop':
        for x, y in pos: drop(d, S, x, y, 9, 13)
    if kind == 'stream':
        for x, y in pos:
            d.rounded_rectangle(((x-7)*S, y*S, (x+7)*S, 132*S), 7*S, fill=(176,220,255,255))
    # outline: dilate alpha
    a = o.split()[3]; edge = ImageChops.subtract(a.filter(ImageFilter.MaxFilter(2*S+1)), a)
    ol = Image.new('RGBA', o.size, (84,146,214,255)); ol.putalpha(edge)
    full = Image.alpha_composite(ol, o)
    hl = Image.new('RGBA', o.size, (0,0,0,0)); dh = ImageDraw.Draw(hl)
    if kind == 'drop':
        for x, y in pos: dh.ellipse(((x-2.6)*S, (y-.5)*S, (x-.4)*S, (y+2.6)*S), fill=(255,255,255,255))
    else:
        for x, y in pos: dh.rounded_rectangle(((x-3.6)*S, (y+4)*S, (x-.6)*S, 132*S), S, fill=(255,255,255,255))
    full = Image.alpha_composite(full, hl).resize((256,128), Image.LANCZOS)
    im = im.convert('RGBA'); im.alpha_composite(full); return im.convert('RGB')
def mouth(m, rot=0, dx=0, dy=0, sc=1.0):
    c = cell(*M[m])
    if sc != 1.0:   # shrink the mouth about its centre, feathered into the skin colour
        w, h = round(256*sc), round(128*sc); small = c.resize((w, h), Image.LANCZOS)
        mk = Image.new('L', (w, h), 0); ImageDraw.Draw(mk).rectangle((6, 6, w-7, h-7), fill=255); mk = mk.filter(ImageFilter.GaussianBlur(3))
        base = Image.new('RGB', (256, 128), c.getpixel((4, 4))); base.paste(small, (round(128-128*sc), round(58-58*sc)), mk); c = base
    if rot or dx or dy: c = c.rotate(rot, resample=Image.BICUBIC, center=(128, 58), translate=(dx, dy), fillcolor=c.getpixel((4, 4)))
    return c
SPEC = json.load(open(sys.argv[3]))
os.makedirs(OUT, exist_ok=True)
for s in SPEC:
    f = s['face']; T = A.copy()
    e = eyes(f['eye'], f.get('brow', 'n'), f.get('dy', 0), f.get('joy', False), f.get('tiny', False), f.get('gaze'))
    if f.get('lids'):   # blink frame: the eyes of another eye set, e.g. {"lids": 3} closed, {"lids": [2, [1]]} right eye only
        lv = f['lids']; e = swap_eyes(e, cell(*E[lv[0] if isinstance(lv, list) else lv]), tuple(lv[1]) if isinstance(lv, list) else (0, 1), f.get('lids_thick', False))
    e = blush(e, f.get('blush', 0))
    if f.get('lines'): e = lines(e)
    if f.get('tears'): e = tears(e, f['tears'][0], f['tears'][1])
    if f.get('tears2'): e = tears(e, f['tears2'][0], f['tears2'][1])
    T.paste(e.crop((0, 0, 256, 127)), (0, 0))
    T.paste(mouth(f['mouth'], f.get('rot', 0), f.get('mdx', 0), f.get('mdy', 0), f.get('ms', 1.0)), (0, 512))
    dst = f"{OUT}/{s.get('file') or '%02d_%s' % (s['n'], s['id'])}.png"; os.makedirs(os.path.dirname(dst), exist_ok=True); T.save(dst)
print(len(SPEC), 'faces')
