# Wakanda's emblems: every box's own emblem cut in black vibranium, its edge polished to silver and the drawing inside it lit purple (owner's picture for this theme: a black mask, white-silver edges, fine purple lines).
# python3 -I relief.py EMBLEMDIR OUTDIR [name,name]      Turned a little so it faces into the box, as every theme's do. All of it from the app's own line emblems
import sys, os, importlib.util, numpy as np
from PIL import Image
from multiprocessing import Pool
ED, OD = sys.argv[1], sys.argv[2]; ONLY = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../tva/shoot.py'); sys.argv = ['shoot', ED, OD]; sp = importlib.util.spec_from_file_location('shoot', P); S = importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
gb, sm, samp, gray, rot = S.gb, S.sm, S.samp, S.gray, S.rot
BOX = dict(zip('ch-1 ch-2 ch-3 ch-4 ch-5 ch-6 ch-7 ch-8 ch-9 ch-10 ch-11 ch-beyond-the-mcu ch-the-spider-verse ch-the-fox-men ch-pruned-timelines ch-incursions'.split(), 'avengers planet hydra rift defenders stones branch hall dawn eclipse prism worlds verse xmen tva incursion'.split()))
BOX.update(x.split('=') for x in 'cx-the-avengers=avengers cx-iron-man=arc cx-captain-america=shield cx-thor=mjolnir cx-black-widow=hourglass cx-hawkeye=hawkeye cx-hulk=gamma cx-nick-fury=fury cx-s-h-i-e-l-d=eagle cx-captain-marvel=hala cx-ant-man-the-wasp=antman cx-guardians-of-the-galaxy=starlord cx-spider-man=spider cx-black-panther-wakanda=claws cx-doctor-strange-wong=agamotto cx-wanda-vision=mind cx-falcon-winter-soldier=redstar cx-loki-the-tva=loki cx-the-thunderbolts=bolt cx-the-fantastic-four=four cx-daredevil=dd cx-shang-chi-the-ten-rings=rings cx-the-champions=kamala cx-the-defenders=defenders cx-the-punisher=skull cx-eternals=eternals cx-moon-knight=moon cx-werewolf-by-night=bloodstone cx-the-watcher=watcher cx-the-sony-spider-men=verse cx-the-fox-men=xmen cx-pruned-characters=tva cx-incursions=incursion'.split())
def outside(wall):   # what a flood from the border reaches: everything else is inside the emblem
    h, w = wall.shape; out = np.zeros_like(wall); out[0], out[-1], out[:, 0], out[:, -1] = True, True, True, True; out &= ~wall
    while True:
        n = out.copy()
        for ax in (0, 1):
            for d in (1, -1): n |= np.roll(n, d, ax)
        for _ in range(12):
            for ax in (0, 1):
                for d in (1, -1): n |= np.roll(n, d, ax) & ~wall
            n &= ~wall
        n &= ~wall
        if (n == out).all(): return out
        out = n
def weave():   # the habit's own weave: small triangles, one inside the other, cut very finely
    y, x = np.mgrid[0:512, 0:512].astype(np.float32); p = 26.; u = (x / p) % 1; v = y / (p * .866); row = np.floor(v); v = v % 1; u = (x / p + .5 * (row % 2)) % 1; q = np.abs(u - .5) * 2; tri = np.minimum(np.abs(q - v), 9.) * .45 * p; o = np.exp(-(tri / 1.1) ** 2) + .8 * np.exp(-((v * p) / 1.2) ** 2) + .6 * np.exp(-((v * .866 * p - p * .3) / 1.) ** 2) * (q < v * .9); return np.clip(o, 0, 1)
WV = weave()
def parts(k):
    ln = gray(os.path.join(ED, k + '.png')); wall = ln > .3; a = (~outside(wall)).astype(np.float32); a = np.clip(gb(a, .9), 0, 1); inn = gb(a, 2.6); edge = np.clip(sm(.985, .90, gb(a, 4.6)) * sm(.25, .6, a), 0, 1); body = np.sqrt(np.clip(gb(a, 6) * 2 - 1, 0, 1)); inner = sm(.42, .92, gb(ln, 1.3)) * (1 - edge); inner = inner * (1 - .92 * sm(.62, .9, gb(inner, 5)))
    h = .080 * body * a - .014 * gb(inner, 1.2) + .010 * gb(edge, .8); return [np.pad(v.astype(np.float32), 64) for v in (h, a, edge, inner, WV * a * sm(.97, 1., gb(a, 5)) * (1 - np.clip(gb(inner, 4) * 3, 0, 1)))]
SIZE, YAW = {'planet': 1.02, 'hall': 1.0, 'branch': 1.06, 'stones': 1.04, 'worlds': 1.05, 'xmen': 1.02}, {'mjolnir': -20}
def one(b):
    k = BOX[b]; h, a, ed, inn, wv = parts(k); W, H = 640, 640; YY, XX = np.mgrid[0:H, 0:W].astype(np.float32); R = rot(YAW.get(k, -27), 7, -4 if k != 'mjolnir' else -24); d = 2.7; s = .80 * H / 2 * SIZE.get(k, 1.); sx = (XX - .5 * W) / s; sy = (YY - .5 * H) / s; o = R.T @ np.array([0, 0, d]); D = np.stack([sx, sy, np.full_like(sx, -d)], 2) @ R; hh = h * 2.6; px = lambda p: p * 256 + 320; z = np.full_like(sx, .1)
    for i in range(8): t = (z - o[2]) / D[..., 2]; X = o[0] + t * D[..., 0]; Y = o[1] + t * D[..., 1]; z = .5 * z + .5 * samp(hh, px(X), px(Y))
    ins = (np.abs(X) < 1.22) & (np.abs(Y) < 1.22); g = lambda m: np.where(ins, samp(m, px(X), px(Y)), 0); A, E, L, WW = g(a), g(ed), g(inn), g(wv); e = 1 / 256.
    gx = (samp(hh, px(X) + 1.5, px(Y)) - samp(hh, px(X) - 1.5, px(Y))) / (3 * e); gy = (samp(hh, px(X), px(Y) + 1.5) - samp(hh, px(X), px(Y) - 1.5)) / (3 * e); n = np.stack([-gx, -gy, np.ones_like(gx)], 2); n /= np.linalg.norm(n, axis=2, keepdims=True); nw = n @ R.T; V = -D @ R.T; V /= np.linalg.norm(V, axis=2, keepdims=True); rf = 2 * (nw * V).sum(2, keepdims=True) * nw - V
    lam = lambda q: np.clip(nw @ (np.array(q) / np.linalg.norm(q)), 0, 1); key = lam((-.6, -.62, .5)); rim = lam((.85, .3, .2)); soft = np.exp(-((rf[..., 0] + .5) ** 2 + (rf[..., 1] + .5) ** 2) / .20); low = np.exp(-((rf[..., 0] - .7) ** 2 + (rf[..., 1] - .35) ** 2) / .16)
    # the slab's own thickness, seen on the side it's turned from
    dep = np.zeros_like(A)
    for i in range(1, 13): dep = np.maximum(dep, np.roll(np.roll(A, int(round(i * 1.25)), 1), int(round(i * .35)), 0) * (1 - .055 * i))
    side = np.clip(dep - A, 0, 1); ink = np.array([.030, .020, .042]); sil = np.array([.90, .89, .96]); vio = np.array([.66, .36, .92]); deep = np.array([.30, .10, .48])
    c = ink + (.075 * key + .46 * soft ** 1.3)[..., None] * np.array([.80, .74, .92]) + (.26 * low + .16 * rim)[..., None] * vio; c = c + (.20 * WW * (.5 + .9 * key))[..., None] * vio; c = c + E[..., None] * (sil * (.52 + 1.7 * key + .9 * soft)[..., None] + vio * (.30 * rim)[..., None]); glow = gb(L, 5) * A; c = c * (1 - .75 * L[..., None]) + L[..., None] * (vio * .98 + .14) + .50 * glow[..., None] * deep
    c = 1.06 * (1 - np.exp(-1.35 * c)); c = c * A[..., None] + side[..., None] * (.55 * deep + np.array([.02, .01, .03])) * (1 - A[..., None]); al = np.clip(np.maximum(A, sm(.0, .5, side)), 0, 1); u = np.divide(c, np.maximum(al, .02)[..., None]); im = Image.fromarray((np.clip(np.dstack([u, al]), 0, 1) * 255 + .5).astype(np.uint8), 'RGBA').resize((300, 300), Image.LANCZOS); p = os.path.join(OD, b + '.webp'); im.save(p, quality=60, alpha_quality=60, method=6); return b, os.path.getsize(p)
if __name__ == '__main__':
    os.makedirs(OD, exist_ok=True); L = [b for b in BOX if not ONLY or b in ONLY]
    with Pool(3) as p: T = 0; [T := T + r[1] for r in p.imap_unordered(one, L)]; print(len(L), T)
