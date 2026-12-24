"""Put the gradient background and the moving symbol on the transparent animation frames, write previews.
usage: compose_anim.py <sheet.png> <frames> <recipes/expressions.json> <id> <out_dir> [recipes/symbols-anim.json] [columns=8]
The sheet holds the frames row by row, each cell 480x640 RGBA. Writes <NN_id>.gif (480x640, 12 fps),
<NN_id>_240.gif, <NN_id>.webp and the single frames at 240x320 under <NN_id>_240/."""
import sys, json, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import symbols as S
SHEET, N, SPEC, ID, OUT = sys.argv[1], int(sys.argv[2]), json.load(open(sys.argv[3])), sys.argv[4], sys.argv[5]
OV = json.load(open(sys.argv[6])) if len(sys.argv) > 6 else {}
COLS = int(sys.argv[7]) if len(sys.argv) > 7 else 8
W, H, K, FPS = S.W, S.H, S.K, 12
s = next(e for e in SPEC if e['id'] == ID); name = '%02d_%s' % (s['n'], s['id'])
o = dict(dict({'x': .82, 'y': .13, 'u': .17}, **OV.get('_default', {})), **OV.get(ID, {}))
X, Y, U = o['x']*W*K, o['y']*H*K, o['u']*W*K
TAU = 2*math.pi
def clamp(v, a=0.0, b=1.0): return max(a, min(b, v))
def ease(t): t = clamp(t); return t*t*(3-2*t)
def place(layer, sc=1.0, rot=0.0, dx=0.0, dy=0.0, alpha=1.0):
    """A full-size supersampled symbol layer, scaled and turned about its own middle, moved (dx, dy in
    final pixels), faded; returns a W x H layer."""
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bb = layer.getbbox()
    if not bb or alpha <= 0.01 or sc <= 0.02: return out
    m = int(U*.8); x0, y0, x1, y1 = max(bb[0]-m, 0), max(bb[1]-m, 0), min(bb[2]+m, W*K), min(bb[3]+m, H*K)
    x0 -= x0 % K; y0 -= y0 % K; x1 += -x1 % K; y1 += -y1 % K
    c = layer.crop((x0, y0, x1, y1)); cx, cy = (bb[0]+bb[2])/2-x0, (bb[1]+bb[3])/2-y0
    if sc != 1.0 or rot or dx or dy:
        a = math.radians(rot); co, si = math.cos(a)/sc, math.sin(a)/sc; tx, ty = cx+dx*K, cy+dy*K
        # output pixel -> source pixel: undo the move, then turn and scale about the middle
        c = c.transform(c.size, Image.AFFINE, (co, si, cx-co*tx-si*ty, -si, co, cy+si*tx-co*ty), resample=Image.BICUBIC)
    c = c.resize((c.width//K, c.height//K), Image.LANCZOS)
    if alpha < 1: c.putalpha(c.split()[3].point(lambda v: int(v*alpha)))
    out.alpha_composite(c, (x0//K, y0//K)); return out
def part(draw):
    """A symbol made of loose parts: draw(d, L) paints on a full-size layer; outlined like the stills."""
    L = Image.new('RGBA', (W*K, H*K), (0, 0, 0, 0)); draw(ImageDraw.Draw(L), L); return S.outline(L, int(U*.09))
def blank(): return Image.new('RGBA', (W, H), (0, 0, 0, 0))
def sym_frames(kind):
    if not kind: return [None]*N
    base = S.symbol(kind, X, Y, U); F = []
    if kind == 'bars':       # the four bars rise and fall, each in its own time
        for t in range(N):
            def dr(d, L, t=t):
                for i, hh in enumerate((.55, 1.0, .7, .9)):
                    h = hh*(.45+.55*(.5+.5*math.sin(TAU*(2*t/N+i*.23)))); bx = X+(i-1.5)*U*.42
                    d.rounded_rectangle((bx-U*.13, Y+U*.5-h*U, bx+U*.13, Y+U*.5), U*.13, fill=S.GRN+(255,))
            F.append(place(part(dr)))
    elif kind == 'dots':     # the four dots hop one after another
        for t in range(N):
            def dr(d, L, t=t):
                for i, c in enumerate((S.BLUE, S.RED, S.YEL, S.GRN)):
                    ph = (3*t/N - i*.14) % 1.0; hop = math.sin(math.pi*ph/.5) if ph < .5 else 0
                    bx = X+(i-1.5)*U*.46; by = Y-U*.06-hop*U*.3
                    d.ellipse((bx-U*.17, by-U*.17, bx+U*.17, by+U*.17), fill=c+(255,))
            F.append(place(part(dr)))
    elif kind == 'zzz':      # the letters come one by one, drift up and fade
        col = (103, 88, 196, 255); spec = (('z', -U*.5, U*.55, .5), ('z', -U*.1, U*.15, .7), ('Z', U*.45, -U*.4, .95))
        parts = [part(lambda d, L, a=a: S.text(L, a[0], X+a[1], Y+a[2], int(U*a[3]), col, -8)) for a in spec]
        for t in range(N):
            ph = t/N; f = blank(); out = 1-ease((ph-.8)/.18)
            for k, p in enumerate(parts):
                f.alpha_composite(place(p, dx=U/K*.10*ph, dy=-U/K*.16*ph, alpha=ease((ph-.08-k*.17)/.12)*out))
            F.append(f)
    elif kind == 'spark':    # flicker; with "env" in the overrides ([[frame, scale, alpha], ...]) it swells and dims with the action
        A = (1, 1, .5, 1, .2, 1); SC = (1, 1.1, .95, 1.08, .9, 1); R = (0, 6, -4, 3, -6, 0)
        env = o.get('env')
        def at(t):
            if not env: return 1.0, 1.0
            for (f0, s0, a0), (f1, s1, a1) in zip(env, env[1:]):
                if f0 <= t <= f1:
                    k = (t-f0)/(f1-f0) if f1 > f0 else 0; return s0+(s1-s0)*k, a0+(a1-a0)*k
            return env[-1][1], env[-1][2]
        for t in range(N):
            es, ea = at(t); fl = A[t % 6] if ea > .7 else (1, .8, 1, .7, 1, .85)[t % 6]   # dim sparks flicker less hard
            F.append(place(base, sc=SC[t % 6]*es, rot=R[t % 6], alpha=fl*ea))
    elif kind in ('bang', 'shock'):   # pops in with the start, shakes a little, leaves before the loop restarts
        t0 = 3 if kind == 'bang' else 2; pop = {0: .55, 1: 1.22, 2: 1.06}
        for t in range(N):
            if t < t0 or t >= N-2: F.append(blank()); continue
            dx = (2.2 if (t % 2) else -2.2)*clamp(1-(t-t0-3)/9) if (kind == 'shock' and t-t0 >= 3) else 0
            F.append(place(base, sc=pop.get(t-t0, 1.0), dx=dx, alpha=1-ease((t-(N-8))/5)))
    elif kind == 'question':  # sways
        F = [place(base, rot=8*math.sin(TAU*t/N), dy=-1.5*math.sin(TAU*t/N+1.2)) for t in range(N)]
    elif kind == 'sweat':     # a drop that forms, runs down and is gone
        for t in range(N):
            ph = (t-4)/22; a = ease(ph/.14)*(1-ease((ph-.82)/.18)) if 0 <= ph <= 1 else 0
            F.append(place(base, dy=U/K*.55*ease(ph), alpha=a))
    elif kind == 'heart':     # two beats, like a pulse
        def beat(t):
            ph = (2*t/N) % 1.0; return math.sin(math.pi*ph/.3)**2 if ph < .3 else 0
        F = [place(base, sc=1+.13*beat(t)) for t in range(N)]
    else:
        F = [place(base)]*N
    return F
bg = S.grad(*s['bg']).convert('RGBA'); WHITE = Image.new('RGBA', bg.size, (255, 255, 255, 255)); sheet = Image.open(SHEET).convert('RGBA'); SY = sym_frames(s.get('sym'))
frames = []
for i in range(N):
    c = sheet.crop(((i % COLS)*W, (i//COLS)*H, (i % COLS)*W+W, (i//COLS)*H+H))
    fl = float(o.get('flash', {}).get(str(i), 0))                       # "flash": {"11": 0.4}: the background pales for that frame
    f = Image.blend(bg, WHITE, fl) if fl else bg.copy(); f.alpha_composite(c)
    if SY[i] is not None: f.alpha_composite(SY[i])
    frames.append(f.convert('RGB'))
os.makedirs(f'{OUT}/{name}_240', exist_ok=True)
small = [f.resize((240, 320), Image.LANCZOS) for f in frames]
for i, f in enumerate(small): f.save(f'{OUT}/{name}_240/f{i:03d}.png')
def gif(fs, path):
    # one palette for the whole loop, no dithering, so that the still parts do not shimmer
    w, h = fs[0].size; pick = fs[::max(1, len(fs)//12)]; mont = Image.new('RGB', (w*len(pick), h))
    for j, f in enumerate(pick): mont.paste(f, (j*w, 0))
    pal = mont.quantize(255, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in fs]
    q[0].save(path, save_all=True, append_images=q[1:], duration=round(1000/FPS/10)*10, loop=0, optimize=True, disposal=1)   # optimize: unchanged pixels become transparent, half the size, same picture
gif(frames, f'{OUT}/{name}.gif'); gif(small, f'{OUT}/{name}_240.gif')
frames[0].save(f'{OUT}/{name}.webp', save_all=True, append_images=frames[1:], duration=round(1000/FPS), loop=0, quality=90, method=4)
print(name, N, 'frames', {p: os.path.getsize(f'{OUT}/{p}') for p in (name+'.gif', name+'_240.gif', name+'.webp')})
