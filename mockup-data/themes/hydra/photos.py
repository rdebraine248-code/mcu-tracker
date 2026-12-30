# HYDRA's surveillance photographs: the same subjects the TemPad records (../tva/shoot.py), shot again four times as sharp and printed as black and white photographs, framed on the subject.
# python3 -I photos.py EMBLEMDIR OUTDIR [name,name]     (grain, border and tilt are put on by the page)
import sys, os, zlib, importlib.util, numpy as np
from PIL import Image
from multiprocessing import Pool
ED, OD = sys.argv[1], sys.argv[2]; ONLY = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../tva/shoot.py'); sys.argv = ['shoot', ED, OD]; sp = importlib.util.spec_from_file_location('shoot', P); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
X0, Y0 = S.XX.copy(), S.YY.copy(); Q = 4; W, H = 480, 288
T0 = S.thing
def thing(im, k, cx=.70, cy=.5, size=1.25, *a, **o): return T0(im, k, cx, .5 + (cy - .5) * .8, size * .80, *a, **o)   # stood further back: the whole of it is in the picture
S.thing = thing
def one(k):
    big = np.zeros((S.H * Q, S.W * Q), np.float32)
    for j in range(Q):
        for i in range(Q): S.XX = X0 + i / Q; S.YY = Y0 + j / Q; im = S.SH[k]().astype(np.float32); big[j::Q, i::Q] = im + .32 * S.gb(np.clip(im - .62, 0, 1), 7)
    x0 = int((.715 * S.W - 172) * Q); x0 = min(x0, S.W * Q - int(S.H * Q * W / H)); c = big[:, x0:x0 + int(S.H * Q * W / H)]; c = np.asarray(Image.fromarray(np.clip(c, 0, 1.3), 'F').resize((W, H), Image.LANCZOS))
    y, x = np.mgrid[0:H, 0:W]; v = 1 - .38 * np.clip(np.hypot((x / W - .5) * 1.5, (y / H - .5) * 1.3) - .35, 0, 1) ** 1.2 * 1.6; c = np.clip(c * v, 0, 1.2); c = np.clip(.035 + .93 * c ** .92, 0, 1); c = c * c * (3 - 2 * c) * .45 + c * .55   # the print: deep blacks, hard light
    Image.fromarray((c * 255 + .5).astype(np.uint8), 'L').save(os.path.join(OD, k + '.webp'), quality=52, method=6); return k, os.path.getsize(os.path.join(OD, k + '.webp'))
if __name__ == '__main__':
    os.makedirs(OD, exist_ok=True); L = [k for k in S.SH if not ONLY or k in ONLY]
    with Pool(4) as p: T = 0; [T := T + r[1] for r in p.imap_unordered(one, L)]; print(len(L), T)
