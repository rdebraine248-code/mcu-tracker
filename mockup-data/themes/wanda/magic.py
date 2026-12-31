# Her sky and her power, as pictures. The sky: the clouds she calls up over Westview, plum and violet, her light coming through them. The power: sheets of it, folded, bright where they fold, the way it streams off her hands.
# python3 magic.py OUT sky|wisps
import sys, os, numpy as np, cv2
from math import tau
rnd = np.random.default_rng
def fbm(h, w, cell, o=7, seed=1, p=.5, sx=1., sy=1.):   # soft noise, 0 to 1, features cell pixels across
    r = rnd(seed); a = np.zeros((h, w), np.float32); t = 0; k = 1.
    for i in range(o):
        c = cell / 2 ** i
        if c < 1.2: break
        g = r.random((int(h / c / sy) + 4, int(w / c / sx) + 4)).astype(np.float32); H, W = int(g.shape[0] * c * sy), int(g.shape[1] * c * sx); b = cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC); y, x = r.integers(0, max(1, H - h)), r.integers(0, max(1, W - w)); a += k * b[y:y + h, x:x + w]; t += k; k *= p
    a /= t; return (a - a.min()) / np.ptp(a)
def warp(f, dx, dy): h, w = f.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); return cv2.remap(f, (x + dx).astype(np.float32), (y + dy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
S = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def density(h, w, cell, seed):   # billows: rounded tops piled on rounded tops
    n = 0; k = 1.; t = 0
    for i in range(7):
        c = cell / 2.03 ** i
        if c < 2: break
        q = np.abs(fbm(h, w, c, 1, seed + i * 7) * 2 - 1); n = n + k * (1 - q) ** 1.15; t += k; k *= .54
    n = n / t; a, b = fbm(h, w, cell * .6, 5, seed + 90, .55) - .5, fbm(h, w, cell * .6, 5, seed + 91, .55) - .5; n = warp(n, a * cell * .5, b * cell * .35); m = fbm(h, w, cell * 1.3, 3, seed + 55); n = n * .75 + m * .45; n = (n - n.mean()) / n.std(); return n
def lit(d, L, reach, k, n=22):   # how much of a light at L gets to each spot through what's between them
    h, w = d.shape; y, x = np.mgrid[0:h, 0:w].astype(np.float32); vx, vy = L[0] - x, L[1] - y; r = np.hypot(vx, vy) + 1; s = np.minimum(reach, r) / r; T = np.zeros_like(d); dd = cv2.GaussianBlur(d, (0, 0), 1.2)
    for i in range(1, n + 1): f = (i / n) ** 1.5; T += cv2.remap(dd, x + vx * s * f, y + vy * s * f, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return np.exp(-T / n * k), r
def sky(out, W=412, H=1000, D=2):
    h, w = H * D, W * D; hh, ww = h // 2, w // 2; n = density(hh, ww, 210, 23); d = S(-.55, 1.5, n); C = lambda *c: np.array(c, np.float32); y, x = np.mgrid[0:hh, 0:ww].astype(np.float32)
    amb = S(-1.0, 1.7, n)[..., None]; col = C(17, 10, 27) * (1 - amb) + C(66, 44, 104) * amb
    up, _ = lit(d, (ww * .2, -hh * .6), 46, 3.4); col = col * (.35 + 1.0 * up[..., None]) + C(82, 60, 128) * (up * d)[..., None] * .55   # what's left of the daylight, from above
    for (lx, ly), R, k, c in (((1.02, .055), .52, .98, (236, 30, 84)), ((-.05, .52), .42, .74, (170, 30, 120)), ((1.05, .84), .46, .72, (214, 26, 78))):   # her light, behind and between them
        T, r = lit(d, (lx * ww, ly * hh), 70, 3.6); f = np.exp(-(r / (R * ww)) ** 1.35); thin = 1 - S(-.9, .9, n); e = (f * k)[..., None]; col = col + e * (T * (.20 + .95 * d))[..., None] * C(*c) * .95 + e * (thin * .55)[..., None] * C(*c) * .62; hot = np.clip(f * k * T * (.4 + d) - .62, 0, 1)[..., None]; col = col + hot ** 1.3 * C(120, 170, 170)
    col = cv2.resize(np.clip(col, 0, 255).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); col += (rnd(4).normal(0, 1.4, (h, w, 1))).astype(np.float32); col = np.clip(col, 0, 255); cv2.imwrite(out + '/sky.png', col[..., ::-1]); cv2.imwrite(out + '/sky.webp', col[..., ::-1], [cv2.IMWRITE_WEBP_QUALITY, 74]); print('sky', os.path.getsize(out + '/sky.webp') // 1024, 'KB')
RAMP = np.array([[0, 60, 2, 20], [.12, 128, 6, 34], [.32, 200, 14, 50], [.60, 244, 34, 74], [.84, 255, 110, 134], [1, 255, 236, 234]], float)
def paint(d, k=1., a=1.):   # how much of it there is, as light: deep crimson where it's thin, scarlet, then near white where it folds
    v = 1 - np.exp(-d * k); c = np.stack([np.interp(v, RAMP[:, 0], RAMP[:, i]) for i in (3, 2, 1)], 2); return np.dstack([c, np.clip(v ** .82 * a, 0, 1) * 255]).astype(np.uint8)
def curls(h, w, cell, seed, o=3): f = sum(fbm(h, w, cell / 2 ** i, 1, seed + i) * cell / 2 ** i * .8 ** i for i in range(o)); f = cv2.GaussianBlur(f.astype(np.float32), (0, 0), max(1.5, cell / 2 ** o * .25)); vy, vx = np.gradient(f); m = np.hypot(vx, vy).std() * 1.6; return vy / m, -vx / m
def stream(w, h, pts, wide, seed, go=1.0, steps=70, cell=230, strands=16):   # a thin sheet of it let go in moving air: carried, stretched and folded, never blurred
    from math import comb
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); F = [curls(h, w, cell / 2.1 ** i, seed + i * 11, 2) for i in range(3)]; px, py = x.copy(), y.copy()
    for t in range(steps):
        for (fx, fy), k in zip(F, (1.0, .55, .30)): ux = cv2.remap(fx.astype(np.float32), px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); uy = cv2.remap(fy.astype(np.float32), px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); px -= ux * k * go * 1.25; py -= uy * k * go * 1.25
    p = np.array(pts, float) * w; t = np.linspace(0, 1, 3000)[:, None]; k = len(p) - 1; c = sum(comb(k, i) * t ** i * (1 - t) ** (k - i) * p[i] for i in range(k + 1)); from scipy.spatial import cKDTree
    dist, i = cKDTree(c).query(np.c_[px.ravel(), py.ravel()], workers=-1); tg = np.gradient(c, axis=0); tg /= np.linalg.norm(tg, axis=1, keepdims=True); e = np.c_[px.ravel(), py.ravel()] - c[i]; sd = (e * np.c_[-tg[i, 1], tg[i, 0]]).sum(1); al = (i / 2999.).reshape(h, w); u = (sd / (wide * w)).reshape(h, w)
    r = rnd(seed + 5); G = lambda a, b: cv2.resize(r.random((a, b)).astype(np.float32), (2048, 1024), interpolation=cv2.INTER_CUBIC); at = lambda g: cv2.remap(g, ((u * .5 + .5) * 2047).astype(np.float32), (al * 1023).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    th = lambda g, k: np.clip(1 - np.abs(at(g) - .5) / k, 0, 1) ** 1.6   # threads: where slow noise crosses its middle, so each is one line that runs on, never a stripe
    ends = S(0, .22, al) * (1 - S(.62, 1, al)); body = np.exp(-(u / .5) ** 2) * ends; q = at(G(7, 5)); return body * (th(G(9, 14), .035) * 1.5 + th(G(7, 9), .05) * 1.0 + th(G(16, 30), .06) * .55) * (.35 + 1.1 * q) + body * (.10 + .20 * at(G(8, 12)) ** 2)
def wisps(out):
    w, h = 1100, 560
    for k, p, s, seed, go in (('w1', ((.04, .40), (.30, .06), (.62, .48), (.96, .12)), .20, 3, .46), ('w2', ((.04, .12), (.36, .46), (.62, .04), (.96, .36)), .16, 41, .5), ('w3', ((.06, .44), (.30, .42), (.70, .28), (.95, .06)), .24, 77, .42)):
        d = stream(w, h, p, s, seed, go, cell=430); d = d * 1.15 + cv2.GaussianBlur(d, (0, 0), 4) * .5 + cv2.GaussianBlur(d, (0, 0), 20) * .45; cv2.imwrite(f'{out}/{k}.png', paint(d.astype(float), 1.0)); print(k, flush=True)
def day(out):   # the air each thing hangs in: its own place's sky, at its own time of day
    h, w = 142 * 3, 372 * 3; C = lambda *c: np.array(c, np.float32); y, x = np.mgrid[0:h, 0:w].astype(np.float32); v = (y / h)[..., None]
    def air(top, low, cloud, shade, seed, cover=.0, cell=330, sun=(.9, -.6), k=2.6):
        n = density(h, w, cell, seed); d = S(cover, cover + 1.25, n); T, _ = lit(d, (sun[0] * w, sun[1] * h), 80, k); c = top * (1 - v) + low * v; return c * (1 - d[..., None]) + (shade * (1 - T[..., None]) + cloud * T[..., None]) * d[..., None]
    L = {'ch-1': air(C(92, 142, 192), C(178, 206, 224), C(250, 248, 244), C(150, 164, 186), 5, .1), 'ch-3': air(C(150, 146, 140), C(206, 190, 164), C(232, 218, 194), C(132, 122, 116), 9, -.4, 420), 'ch-4': air(C(168, 186, 204), C(214, 222, 228), C(246, 247, 248), C(176, 186, 198), 14, -.5, 380), 'ch-5': air(C(38, 46, 84), C(226, 132, 88), C(246, 160, 118), C(64, 50, 88), 33, .25, 300, (.95, 1.3)), 'ch-6': air(C(120, 62, 44), C(206, 128, 72), C(236, 168, 108), C(104, 54, 44), 27, -.2, 420), 'ch-7': air(C(112, 166, 214), C(196, 220, 230), C(252, 250, 246), C(178, 192, 210), 41, .55, 300)}
    n = density(h, w, 420, 61); a = S(-.2, 1.8, n)[..., None]; b = S(.3, 2.0, density(h, w, 300, 77))[..., None]; c = C(8, 10, 26) * (1 - a) + C(66, 52, 128) * a; c = c + b * C(196, 104, 60) * .75 * S(0, 1, x / w)[..., None]; r = rnd(5); q = np.zeros((h, w), np.float32)
    for _ in range(420): q[r.integers(0, h), r.integers(0, w)] = r.random() ** 6 * 2.2 + .25
    c = c + (q + cv2.GaussianBlur(q, (0, 0), 1.3) * 3.2 + cv2.GaussianBlur(q, (0, 0), 4) * 6)[..., None] * C(235, 238, 255); L['ch-2'] = c
    for k, c in L.items(): cv2.imwrite(f'{out}/s-{k}.png', np.clip(c + rnd(1).normal(0, 1.2, (h, w, 1)), 0, 255)[..., ::-1].astype(np.uint8)); print(k, flush=True)
if __name__ == '__main__':
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    for k in sys.argv[2:]: {'sky': sky, 'wisps': wisps, 'day': day}[k](o)
