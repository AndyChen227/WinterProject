"""Composes all expression animations and an overview.
usage: compose_all.py <sheets_dir> <recipes/animations.json> <recipes/expressions.json> <recipes/symbols-anim.json> <out_dir> [only_id ...]
  sheets_dir holds NN_id_sheet.png (transparent frames, 8 per row, 480x640 each), as rendered in Unity.
  Per expression (via compose_anim.py): NN_id.gif (480x640), NN_id_240.gif, NN_id.webp, NN_id_240/fNNN.png.
  Overview: overview.gif (6x4 tiles, 36-frame loop; the 48-frame idle is resampled to 36) and
  overview.mp4 (bigger tiles, every loop at its real speed)."""
import sys, os, json, subprocess, glob, shutil, tempfile
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
SHEETS, ANIM, SPEC, OV, OUT = sys.argv[1:6]; ONLY = set(sys.argv[6:])
A = json.load(open(ANIM)); os.makedirs(OUT, exist_ok=True)
FZ = '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'
done = []
for it in A['items']:
    name = f"{it['n']:02d}_{it['id']}"; sheet = f"{SHEETS}/{name}_sheet.png"
    if not os.path.exists(sheet): print('MISSING', sheet); continue
    if not ONLY or it['id'] in ONLY:
        subprocess.run([sys.executable, f'{HERE}/compose_anim.py', sheet, str(it['frames']), SPEC, it['id'], OUT, OV], check=True)
    done.append(it)

def frames_of(it, tw, th):
    fs = sorted(glob.glob(f"{OUT}/{it['n']:02d}_{it['id']}_240/f*.png"))
    return [Image.open(p).convert('RGB').resize((tw, th), Image.LANCZOS) if (tw, th) != (240, 320) else Image.open(p).convert('RGB') for p in fs]

def overview(tw, th, n_frames, resample, cols=6, pad=10, lab=30, title=44, fs=20):
    rows = (len(A['items']) + cols - 1) // cols
    W = pad + cols*(tw+pad); H = title + rows*(th+lab+pad) + pad; W += W % 2; H += H % 2
    base = Image.new('RGB', (W, H), (255, 255, 255)); d = ImageDraw.Draw(base)
    d.text((pad, 8), '24 个表情 · 动画版（每秒 12 帧）', font=ImageFont.truetype(FZ, 24), fill=(32, 33, 36))
    f = ImageFont.truetype(FZ, fs); cells = []
    for k, it in enumerate(A['items']):
        x = pad + (k % cols)*(tw+pad); y = title + (k // cols)*(th+lab+pad)
        d.text((x+2, y+th+4), f"{it['n']}  {it['zh']}", font=f, fill=(32, 33, 36))
        if it in done: cells.append((x, y, frames_of(it, tw, th)))
        else: d.rectangle([x, y, x+tw-1, y+th-1], fill=(232, 234, 237))
    out = []
    for i in range(n_frames):
        im = base.copy()
        for x, y, fr in cells:
            j = round(i*len(fr)/n_frames) % len(fr) if resample else i % len(fr)
            im.paste(fr[j], (x, y))
        out.append(im)
    return out

# GIF: one 36-frame loop
fr = overview(160, 213, 36, True)
w, h = fr[0].size; pick = fr[::6]; mont = Image.new('RGB', (w*len(pick), h))
for j, f in enumerate(pick): mont.paste(f, (j*w, 0))
# palette: 24 tiles share 255 colours, so keep some entries for the few saturated ones (symbols, bow), which median cut would wash out
import numpy as np
px = np.asarray(mont).reshape(-1, 3); sat = px.max(1).astype(int) - px.min(1)
NS = 28; sp = px[sat > 110]
base = mont.quantize(255-NS, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).getpalette()[:(255-NS)*3]
extra = Image.fromarray(sp.reshape(1, -1, 3)).quantize(NS, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).getpalette()[:NS*3] if len(sp) > NS else []
pal = Image.new('P', (1, 1)); pal.putpalette((base + extra + [0]*768)[:768])
q = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in fr]
q[0].save(f'{OUT}/overview.gif', save_all=True, append_images=q[1:], duration=80, loop=0, optimize=True, disposal=1)
# MP4: least common multiple of the loop lengths, played twice
import math
n = 1
for it in done: n = n*it['frames']//math.gcd(n, it['frames'])
fr = overview(240, 320, n, False, fs=24, lab=36)
tmp = tempfile.mkdtemp()
for i, f in enumerate(fr): f.save(f'{tmp}/f{i:04d}.png', compress_level=1)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-stream_loop', '1', '-framerate', '12', '-i', f'{tmp}/f%04d.png',
                '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', f'{OUT}/overview.mp4'], check=True)
shutil.rmtree(tmp)
print('composed', len(done), 'of', len(A['items']), '| overview.gif', os.path.getsize(f'{OUT}/overview.gif'), fr[0].size, '| overview.mp4', os.path.getsize(f'{OUT}/overview.mp4'), n, 'frames x2')
