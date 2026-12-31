# The pictures on the TemPad's screen: python3 -I shoot.py EMBLEMDIR OUTDIR [name,name]
# Every box is a recording, so each needs something to have been filmed. The app's own emblems are lit here as real things, metal, stone and glass seen close up from an angle, and set in a place; the chapters that have no
# emblem get a scene of their own. All of it is made from scratch: no photographs, no frames from the films. Saved in grey and small; the TemPad turns it into amber dots itself.
import sys, os, zlib, numpy as np
from PIL import Image, ImageFilter
ED, OD = sys.argv[1], sys.argv[2]; ONLY = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None; W, H = 640, 200; YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a + 1e-9), 0, 1)); blur = lambda a, r: np.asarray(Image.fromarray((np.clip(a, 0, 1) * 65535).astype(np.int32).astype(np.float32), 'F').filter(ImageFilter.GaussianBlur(r)) if False else gb(a, r), np.float32)
def gb(a, r):   # a real gaussian, in floats
    n = max(1, int(r * 3)); k = np.exp(-np.arange(-n, n + 1) ** 2 / (2. * r * r)); k = (k / k.sum()).astype(np.float32); p = np.pad(a, ((n, n), (0, 0)), 'edge'); o = sum(p[i:i + a.shape[0]] * k[i] for i in range(2 * n + 1)); p = np.pad(o, ((0, 0), (n, n)), 'edge'); return sum(p[:, i:i + a.shape[1]] * k[i] for i in range(2 * n + 1))
def rnd(s): return np.random.default_rng(zlib.crc32(str(s).encode()))
def noise(s, fx, fy, oct=4, w=W, h=H, ox=0.):
    r = rnd(s); o = np.zeros((h, w), np.float32); a = 1.; t = 0.
    for i in range(oct): g = r.random((int(fy * 2 ** i) + 3, int(fx * 2 ** i) + 3)).astype(np.float32); o += a * np.asarray(Image.fromarray(g, 'F').resize((w, h), Image.BICUBIC)); t += a; a *= .5
    return o / t
def samp(im, x, y):
    h, w = im.shape; x = np.clip(x, 0, w - 1.001); y = np.clip(y, 0, h - 1.001); i = x.astype(np.int32); j = y.astype(np.int32); u = x - i; v = y - j; return (im[j, i] * (1 - u) + im[j, i + 1] * u) * (1 - v) + (im[j + 1, i] * (1 - u) + im[j + 1, i + 1] * u) * v
gray = lambda p: np.asarray(Image.open(p).convert('RGB').resize((512, 512), Image.LANCZOS), np.float32).dot(np.float32([.36, .48, .16])) / 255
ST = {}
def stuff(k, line=False):   # an emblem as a thing: how high each part of it stands, how pale it is, and where it ends
    if (k, line) in ST: return ST[k, line]
    c = os.path.join(ED, k + '_c.png'); ln = gray(os.path.join(ED, k + '.png'))
    if line or not os.path.exists(c): # only a drawing: cut into a disc or a slab, the drawing left standing
        body = sm(.2, .6, gb(ln, 1.2)); a = np.ones((512, 512), np.float32); y, x = np.mgrid[0:512, 0:512] / 256. - 1; a = sm(1.0, .985, np.hypot(x, y)) if line == 'disc' else a; h = .05 * a + .055 * np.sqrt(np.clip(gb(body, 1.6), 0, 1)); al = .34 + .5 * body
    else:
        L = gray(c); rgb = np.asarray(Image.open(c).convert('RGB').resize((512, 512), Image.LANCZOS), np.float32) / 255; a = sm(.02, .10, rgb.max(2)); f = os.path.join(ED, k + '_f.png')
        if os.path.exists(f): a = np.maximum(a, sm(.4, .6, gray(f)))
        a = np.clip(gb(a, .7), 0, 1); bev = np.sqrt(np.clip(gb(a, 5) * 2 - 1, 0, 1)); gx = np.abs(rgb - np.stack([gb(rgb[..., i], 5) for i in range(3)], 2)).max(2); gro = sm(.05, .3, gx); h = .075 * bev + .04 * gb(L, 1.6) - .018 * gb(gro, 1.2); al = .16 + .70 * np.clip(L * 1.1, 0, 1) if k != 'watcher' else .05 + 1.25 * np.clip(L, 0, 1) ** 1.7
    ST[k, line] = (np.pad(h * a, 64), np.pad(a, 64), np.pad(al, 64, mode='edge')); return ST[k, line]
def rot(yaw, pitch, roll): cy, sy, cp, sp, cr, sr = [f(np.radians(v)) for v in (yaw, pitch, roll) for f in (np.cos, np.sin)]; return np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])
def thing(im, k, cx=.70, cy=.5, size=1.25, yaw=-28, pitch=8, roll=-6, key=(-.65, -.55, .52), rim=(.8, .35, .25), amb=.10, spec=.9, gain=1., line=False, shadow=.65, tall=1., grain=.05):
    h, a, al = stuff(k, line); N = h.shape[0]; S = N / 2. * 512 / 640 * 640 / 512; R = rot(yaw, pitch, roll); d = 2.5; s = size * H / 2; sx = (XX - cx * W) / s; sy = (YY - cy * H) / s; o = R.T @ np.array([0, 0, d]); D = np.stack([sx, sy, np.full_like(sx, -d)], 2) @ R; hh = h * tall * 2.2
    px = lambda p: (p * 256 + 320); z = np.full_like(sx, .12 * tall); X = Y = None
    for i in range(7): t = (z - o[2]) / D[..., 2]; X = o[0] + t * D[..., 0]; Y = o[1] + t * D[..., 1]; z = .5 * z + .5 * samp(hh, px(X), px(Y))
    A = samp(a, px(X), px(Y)); A = np.where((np.abs(X) < 1.2) & (np.abs(Y) < 1.2), A, 0); e = 1 / 256.; gx = (samp(hh, px(X) + 1, px(Y)) - samp(hh, px(X) - 1, px(Y))) / (2 * e); gy = (samp(hh, px(X), px(Y) + 1) - samp(hh, px(X), px(Y) - 1)) / (2 * e); n = np.stack([-gx, -gy, np.ones_like(gx)], 2); g = (noise(k, 60, 60, 3, 640, 640) - .5) * grain * 6; n[..., 0] += samp(g, px(X), px(Y)); n /= np.linalg.norm(n, axis=2, keepdims=True); nw = n @ R.T
    def lam(L): L = np.array(L) / np.linalg.norm(L); return np.clip(nw @ L, 0, 1), L
    kd, K = lam(key); rd, _ = lam(rim); Lo = R.T @ K; sh = np.ones_like(sx)
    for i in range(1, 11): u = i * .02; sh = np.minimum(sh, 1 - sm(0, .02, samp(hh, px(X + Lo[0] / max(.2, Lo[2]) * u), px(Y + Lo[1] / max(.2, Lo[2]) * u)) - (z + u)))
    V = -D @ R.T; V /= np.linalg.norm(V, axis=2, keepdims=True); rf = 2 * (nw * V).sum(2, keepdims=True) * nw - V; env = .9 * np.exp(-((rf[..., 0] + .55) ** 2 + (rf[..., 1] + .5) ** 2) / .16) + .28 * sm(.1, -.5, rf[..., 1]) + .5 * np.exp(-((rf[..., 0] - .8) ** 2 + (rf[..., 1] - .1) ** 2) / .05); alb = samp(al, px(X), px(Y))
    c = gain * (alb * (amb + 1.05 * kd * (.25 + .75 * sh) + .42 * rd) + spec * env * (.25 + .75 * alb) * (.35 + .65 * sh)); c = c * (.40 + .95 * np.exp(-((sx - .42 * key[0]) ** 2 + (sy - .55 * key[1]) ** 2) / .85)); c = 1.12 * (1 - np.exp(-1.18 * c)); im = im * (1 - shadow * gb(np.roll(np.roll(A, 7, 1), 7, 0), 7)); return im * (1 - A) + np.clip(c, 0, 1.25) * A
# ---- places ----
grad = lambda a, b, p=1.: a + (b - a) * (YY / H) ** p
def stars(im, s, n=130, br=1.): r = rnd(s); x = r.random(n) * W; y = r.random(n) * H; v = r.random(n) ** 3; q = np.zeros_like(im); [np.maximum.at(q, (np.clip(int(b), 0, H - 1), np.clip(int(a), 0, W - 1)), .35 + .65 * c) for a, b, c in zip(x, y, v)]; big = sum(c * np.exp(-((XX - a) ** 2 + (YY - b) ** 2) / 3.) for a, b, c in zip(x[:26], y[:26], r.random(26))); return np.clip(im + br * (np.clip(gb(q, .7) * 2.4, 0, 1) + big), 0, 1.3)
def ball(im, cx, cy, r, lit=(-.7, -.5, .45), tex=None, amb=.02, glow=.25, gain=1.): x = (XX - cx * W) / r; y = (YY - cy * H) / r; q = x * x + y * y; z = np.sqrt(np.clip(1 - q, 0, 1)); L = np.array(lit) / np.linalg.norm(lit); d = np.clip(x * L[0] + y * L[1] + z * L[2], 0, 1); t = 1. if tex is None else tex(x, y, z); a = sm(1.012, .985, np.sqrt(q)); im = im + glow * np.exp(-np.clip(np.sqrt(q) - 1, 0, 9) * 9) * np.clip(.15 + x * L[0] + y * L[1], 0, 1) * (1 - a); return im * (1 - a) + a * gain * (amb + d ** .8 * t + .25 * np.clip(d, 0, 1) * (1 - z) ** 2)
def earth(s): n = noise(s, 5, 5, 6, 700, 700); c = noise(s + 'c', 7, 5, 6, 700, 700); return lambda x, y, z: (lambda u, v: .30 + .42 * sm(.50, .54, samp(n, u, v)) * (.6 + .8 * samp(n, v, u)) + .62 * sm(.54, .72, samp(c, u, v)))(np.clip(350 + 330 * np.arctan2(x, z + .15) / 1.5, 0, 698), np.clip(350 + 330 * y, 0, 698))
def bands(s, k=7.): n = noise(s, 3, 26, 5, 300, 700); return lambda x, y, z: .45 + .75 * samp(n, np.clip(150 + 90 * x, 0, 298), np.clip(350 + 330 * (y + .10 * x), 0, 698))
def city(im, s, base=1., lo=.2, hi=.7, wmin=10, wmax=34, dark=.03, win=.5, x0=0, x1=W, edge=.12):
    r = rnd(s); x = x0
    while x < x1:
        w = int(r.integers(wmin, wmax)); h = (lo + (hi - lo) * r.random() ** 1.6) * H; t = int(base * H - h); im[max(0, t):, x:x + w] = dark; im[max(0, t):max(0, t) + 1, x:x + w] = edge
        if r.random() < .35: im[max(0, t - int(6 + r.random() * 16)):max(0, t), x + w // 2:x + w // 2 + 1] = dark
        for yy in range(max(0, t) + 5, H, 5):
            for xx in range(x + 2, x + w - 2, 4):
                if r.random() < win * .33: im[yy:yy + 2, xx:xx + 2] = .35 + .6 * r.random()
        x += w + int(r.integers(0, 3))
    return im
def fog(im, s, y=.7, a=.5, v=.45, k=.22): n = noise(s, 5, 3, 5); f = np.clip(a * np.exp(-((YY / H - y) / k) ** 2) * (.35 + 1.3 * (n - .25)), 0, 1); return im * (1 - f) + v * f
def beams(im, cx, cy, n, s, a=.35, w=.05, r0=0): r = rnd(s); t = np.arctan2(YY - cy * H, XX - cx * W); d = np.hypot(YY - cy * H, XX - cx * W); o = sum((.4 + .6 * r.random()) * np.exp(-(np.angle(np.exp(1j * (t - q))) / (w * (.5 + r.random()))) ** 2) for q in r.random(n) * 6.2832); return im + a * np.clip(o, 0, 1.4) * np.exp(-d / (W * .42)) * sm(r0, r0 + 14, d)
def spot(im, cx, cy, r, v): return im + v * np.exp(-(((XX - cx * W) / (r * H)) ** 2 + ((YY - cy * H) / (r * H)) ** 2))
def poly(im, P, v): from_ = Image.new('L', (W * 2, H * 2), 0); from PIL import ImageDraw; ImageDraw.Draw(from_).polygon([(x * 2, y * 2) for x, y in P], fill=255); m = np.asarray(from_.resize((W, H), Image.LANCZOS), np.float32) / 255; return im * (1 - m) + v * m
def cells(k, s, cx, cy, size, lo=.12, hi=1.):   # a drawing filled in like cut glass: every face of it catching the light differently
    ln = gray(os.path.join(ED, k + '.png')); wall = ln > .35; lab = np.zeros(ln.shape, np.int32); r = rnd(s); from collections import deque; v = np.zeros(ln.shape, np.float32); n = 0
    for sy in range(4, 512, 9):
        for sx in range(4, 512, 9):
            if wall[sy, sx] or lab[sy, sx]: continue
            n += 1; q = deque([(sy, sx)]); lab[sy, sx] = n; P = [(sy, sx)]
            while q:
                y, x = q.popleft()
                for yy, xx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if 0 <= yy < 512 and 0 <= xx < 512 and not wall[yy, xx] and not lab[yy, xx]: lab[yy, xx] = n; q.append((yy, xx)); P.append((yy, xx))
            Pa = np.array(P); out = (Pa.min() == 0); c = 0 if out else lo + (hi - lo) * r.random() ** 1.3; v[Pa[:, 0], Pa[:, 1]] = 0 if out else np.clip(c * (1.15 - .5 * (Pa[:, 0] - Pa[:, 0].min()) / (np.ptp(Pa[:, 0]) + 1)), 0, 1)
    m = np.maximum(gb(v, .8), .85 * gb(ln, .8)); a = sm(.05, .2, gb((v > 0) | wall, 1.)); s = size * H / 512; return np.where((abs(XX - cx * W) < 256 * s) & (abs(YY - cy * H) < 256 * s), samp(m, (XX - cx * W) / s + 256, (YY - cy * H) / s + 256), 0), np.where((abs(XX - cx * W) < 256 * s) & (abs(YY - cy * H) < 256 * s), samp(a, (XX - cx * W) / s + 256, (YY - cy * H) / s + 256), 0)
Z = lambda v=.03: np.full((H, W), v, np.float32)
def S_ch1():
    im = grad(.10, .50, 1.6); im = spot(im, .74, .9, 1.1, .45); im = fog(im, 'a', .45, .5, .42, .3); im = gb(city(im, 'nyc-far', 1., .18, .52, 9, 24, .20, .25, edge=.3), 1.1); im = city(im, 'nyc', 1.08, .12, .45, 12, 34, .05, .6); return thing(im, 'avengers', .725, .50, 1.36, -30, 6, -5, key=(-.6, -.62, .5), gain=1.05)
def S_ch2():
    im = stars(Z(.02), 'ody', 210); im = im + .22 * sm(.42, .8, noise('neb', 4, 3, 5)) * sm(0, .6, XX / W); cx, cy, r = .735, .56, 74; x = (XX - cx * W); y = (YY - cy * H); u = x * .955 + y * .296; v = -x * .296 + y * .955; q = np.hypot(u, v / .24); ring = sm(96, 100, q) * sm(168, 162, q) * (.35 + .65 * noise('ring', 40, 1, 2, 400, 4)[0][np.clip(((q - 96) / 72 * 399), 0, 399).astype(int)]) * (1 - .8 * (sm(131, 133, q) * sm(138, 136, q))); sh = 1 - .85 * sm(1.02, .92, np.abs(v + 16) / 64.) * (u > 20); back = ring * sh * (v < 0); im = im * (1 - .8 * back) + .8 * back; im = ball(im, cx, cy, r, (-.75, -.45, .4), bands('gas'), glow=.35); fr = ring * (v >= 0); im = im * (1 - fr * .9) + .95 * fr; return ball(im, .52, .26, 9, (-.75, -.45, .4), None)
def S_ch3():
    im = .16 + .14 * noise('wall', 18, 9, 5); im = im * (1 - .5 * sm(.3, 1., np.abs(XX / W - .72) * 2)); return np.clip(thing(im, 'hydra', .715, .5, 1.12, -20, 0, 0, key=(-.35, .75, .55), rim=(.9, -.3, .3), amb=.16, spec=.35, gain=1.25, line='disc', tall=.8, grain=.06), 0, 1.2)
def S_ch4():
    im = grad(.34, .05, .8); im = fog(im, 'smoke', .5, .75, .5, .5); im = beams(im, .72, .5, 9, 'bang', .5, .05); m, a = cells('rift', 'rift', .72, .5, 1.42, .30, .95); im = im * (1 - .8 * gb(np.roll(a, 6, 1), 6)); im = im * (1 - a) + a * m * (.35 + .85 * noise('rust', 30, 20, 4)); r = rnd('shard')
    for i in range(34): t = r.random() * 6.28; d = 40 + 170 * r.random(); x = .72 * W + d * np.cos(t); y = .5 * H + d * .62 * np.sin(t); s = 2 + 7 * r.random(); im = poly(im, [(x + s * np.cos(t + q) * (.5 + r.random()), y + s * np.sin(t + q) * (.5 + r.random())) for q in (0, 2.1, 4.2)], .12 + .85 * r.random())
    return im
def S_ch5a():
    im = grad(.10, .34, 1.4); im = ball(im, .865, .27, 38, (-.2, -.2, 1), lambda x, y, z: .75 + .5 * (samp(noise('moon', 5, 5, 5, 300, 300), np.clip(150 + 140 * x, 0, 298), np.clip(150 + 140 * y, 0, 298)) - .5), glow=0); im = spot(im, .865, .27, .62, .30); im = fog(im, 'hk', .55, .5, .3, .3); im = gb(city(im, 'hk1', 1., .25, .55, 14, 40, .13, .3, edge=.24), .8); im = city(im, 'hk2', 1.05, .16, .40, 26, 70, .03, .45, edge=.16)
    for x, y, s in ((.565, .62, 1.), (.91, .60, 1.25)): X, Y = x * W, y * H; im = poly(im, [(X - 15 * s, Y - 26 * s), (X, Y - 40 * s), (X + 15 * s, Y - 26 * s)], .05); im = poly(im, [(X - 13 * s, Y - 26 * s), (X + 13 * s, Y - 26 * s), (X + 12 * s, Y), (X - 12 * s, Y)], .07); im[int(Y - 26 * s):int(Y), int(X - 12 * s):int(X - 10 * s)] = .34; [im.__setitem__((slice(int(Y), H), slice(int(X + q * s), int(X + q * s) + 2)), .04) for q in (-10, -1, 9)]
    r = rnd('rain'); q = np.zeros_like(im); [q.__setitem__((np.clip(int(y0) + j, 0, H - 1), np.clip(int(x0 - j * .22), 0, W - 1)), .55) for x0, y0 in zip(r.random(190) * W * 1.05, r.random(190) * H) for j in range(13)]; return im + .55 * gb(q, .55)
def S_ch5(): return thing(S_ch5a(), 'defenders', .715, .52, 1.12, -24, 6, -5, gain=1.35, key=(-.65, -.5, .52), rim=(.7, -.6, .2))
def S_ch6():
    im = grad(.05, .22, 2.); im = stars(im, 'titan', 120, .8); im = ball(im, .93, .12, 60, (-.8, .3, .3), None, glow=.2, gain=.55); im = im + .3 * sm(.66, .9, YY / H + .10 * noise('tt', 9, 2, 4)) * noise('dust', 9, 6, 5); m, a = cells('stones', 'gem6', .71, .5, 1.10, .22, 1.); im = im + .55 * gb(a * m, 11); return im * (1 - a) + a * np.clip(m * 1.12, 0, 1.2)
def S_ch7():
    im = grad(.16, .04); im = fog(im, 'fall', .5, .5, .26, .5); X = XX / W; o = np.zeros_like(im); y0 = .52
    def ln(f, w, v): nonlocal o; d = np.abs(YY - f * H); o += v * (np.exp(-(d / w) ** 2) + .32 * np.exp(-(d / (w * 6)) ** 2))
    j = .016 * np.sin(X * 31) + .010 * np.sin(X * 83 + 1); base = y0 + j * .7; k = np.where(X < .50, 1, 0)
    for i, (dy, st) in enumerate(((-.40, .47), (-.27, .52), (-.12, .58), (0, 0), (.14, .55), (.27, .50), (.40, .46))): ln(base + dy * sm(st, st + .26, X), 1.5 if dy else 2.2, np.where(X > st - .01, 1., 0) * (1. if not dy else .8))
    im = im + o * .95; r = rnd('ash'); return np.clip(im + sum((.3 + .7 * c) * np.exp(-((XX - a) ** 2 + (YY - b) ** 2) / (1.5 + 5 * c * c)) for a, b, c in zip((.4 + .6 * r.random(70)) * W, r.random(70) * H, r.random(70))) * .7, 0, 1.2)
def temple():   # the hall's front: columns, a gable with a star in it, steps, and the dark behind
    y, x = np.mgrid[0:640, 0:640].astype(np.float32); x = (x - 320) / 256; y = (y - 320) / 256; h = np.zeros((640, 640), np.float32); al = np.full_like(h, .05); a = np.zeros_like(h)
    def put(m, hh, v): h[m] = np.broadcast_to(hh, h.shape)[m]; al[m] = np.broadcast_to(v, h.shape)[m]; a[m] = 1
    put((np.abs(x) < .84) & (y > -.42) & (y < .62), .0, .04)
    for c in (-.72, -.43, -.144, .144, .43, .72): q = (x - c) / .088; put((np.abs(q) < 1) & (y > -.36) & (y < .60), .085 * np.sqrt(np.clip(1 - q * q, 0, 1)) + .004 * np.cos(q * 20), .62); put((np.abs(q) < 1.35) & (y > -.42) & (y < -.33), .10, .74); put((np.abs(q) < 1.35) & (y > .555) & (y < .63), .10, .74)
    put((np.abs(x) < .92) & (y > -.555) & (y < -.42), .11, .66); put((np.abs(x) < .92) & (y > -.505) & (y < -.485), .09, .3); g = (y + 1.0) / .445; put((np.abs(x) < 1.0 * g) & (y > -1.0) & (y < -.555), .135, .72); put((np.abs(x) < 1.0 * g - .20) & (y > -.90) & (y < -.60), .07, .34); r = np.hypot(x, y + .70); t = np.arctan2(y + .70, x); put(r < .028 + .075 * np.abs(np.cos(2 * t)) ** 5, .12, .95)
    for i, w in enumerate((.90, .97, 1.05)): put((np.abs(x) < w) & (y > .63 + i * .085) & (y < .715 + i * .085), .12 + .05 * i, .70)
    ST['temple', False] = (gb(h, .9), gb(a, .8), al)
def S_ch8():
    temple(); im = grad(.24, .50, 1.); im = beams(im, .60, -.45, 8, 'gods', .5, .045); im = fog(im, 'cloud', .80, .9, .72, .24); im = thing(im, 'temple', .72, .51, 1.08, -27, -7, 0, key=(-.62, -.55, .55), gain=1.4, spec=.25, tall=1.2, grain=.03); return fog(im, 'c2', 1.0, .9, .80, .15)
def S_ch9():
    im = grad(.06, .46, 1.4); cx, cy = .72, .62; X = XX - cx * W; Y = YY - cy * H; d = np.hypot(X, Y); t = np.degrees(np.arctan2(-Y, X)); im = im + .85 * np.exp(-np.clip(d - 44, 0, 999) / 46.) ; sky = YY < cy * H
    for i in range(13): g = i * 15.; lo, hi = (70, 118) if i % 2 == 0 else (70, 96); w = np.abs(np.angle(np.exp(1j * np.radians(t - g)))) * d; im = im + sky * (1.0 * np.exp(-(w / 2.1) ** 2) * sm(lo - 3, lo + 3, d) * sm(hi + 26, hi - 4, d) + .16 * np.exp(-(w / (d * .055 + 1)) ** 2) * sm(50, 90, d))
    im = np.where(sky & (d < 58) & (d > 53), .22, im); im = np.where(sky & (d < 53), 1.12 - .16 * sm(30, 53, d), im); n = noise('sea', 9, 60, 4, W, H); u = (YY - cy * H) / (H * (1 - cy)); im = np.where(~sky, .10 + .16 * (1 - u) + 1.25 * np.exp(-(X / (54 + 34 * u)) ** 2) * sm(.50 + .10 * u, .60 + .06 * u, n) * (1 - .35 * u) + .30 * np.exp(-(X / 190) ** 2) * sm(.52, .64, n), im); return np.where(np.abs(Y) < 1.1, .10, im)
def S_ch10():
    im = stars(Z(.03), 'dark', 90, .7); cx, cy, r = .735, .42, 50; x = XX - cx * W; y = YY - cy * H; d = np.hypot(x, y); t = np.arctan2(y, x); n = noise('cor', 70, 3, 4, 1024, 32); f = samp(n, (t / 6.2832 + .5) * 1022, np.clip((d - r) * .2, 0, 30)); im = im + 1.5 * np.exp(-(d - r) / (13 + 62 * sm(.34, .75, f))) * (d > r - 1) * (.30 + 1.1 * f) + .9 * np.exp(-((d - r) / 2.2) ** 2); im = np.where(d < r - 1, .02, im); im = im + 1.2 * np.exp(-((x - r * .72) ** 2 + (y + r * .72) ** 2) / 50.); im = fog(im, 'dr', .85, .5, .35, .2); return city(im, 'reign', 1.04, .08, .30, 12, 36, .03, .35, edge=.3)
def S_ch11():
    im = stars(Z(.02), 'sw', 150); im = ball(im, .575, .72, 88, (-.15, -.75, .65), earth('e1'), glow=.3, gain=.95); im = ball(im, .885, .22, 88, (-.75, .35, .55), earth('e2'), glow=.3, gain=.95); im = beams(im, .73, .47, 7, 'hit', .30, .022); im = spot(im, .73, .47, .13, 1.1); return np.clip(spot(im, .73, .47, .55, .10), 0, 1.25)
def S_beyond():
    im = Z(.05) + .05 * noise('pr', 5, 4, 4); cx, cy = .70 * W, .52 * H; A = np.array([[cx, cy - 74], [cx + 82, cy + 58], [cx - 82, cy + 58]]); t = XX / W; im = im + 1.0 * np.exp(-((YY - (cy + 34 - (cx - XX) * -.20 - 40)) / 2.0) ** 2) * (XX < cx - 30); r = rnd('ray')
    for i in range(7): a = -.12 + i * .085; yy = cy - 6 + (XX - cx - 26) * np.tan(a); im = im + (.95 - .09 * i) * np.exp(-((YY - yy) / (1.6 + .020 * (XX - cx))) ** 2) * (XX > cx + 26)
    im = poly(im, A, .24); im = poly(im, [A[0], A[1], (cx + 14, cy + 20)], .46); im = poly(im, [A[0], A[2], (cx + 14, cy + 20)], .20); im = poly(im, [A[1], A[2], (cx + 14, cy + 20)], .10)
    from PIL import ImageDraw; e = Image.new('L', (W * 2, H * 2)); d = ImageDraw.Draw(e); d.line([tuple(p * 2) for p in (*A, A[0])], fill=255, width=5, joint='curve'); [d.line([tuple(p * 2), (2 * cx + 28, 2 * cy + 40)], fill=150, width=2) for p in A]; return stars(np.maximum(im, np.asarray(e.resize((W, H), Image.LANCZOS), np.float32) / 255), 'by', 70, .7)
def web(im, cx, cy, s, a=.5, n=17): r = rnd(s); T = np.sort(np.arange(n) / n * 6.2832 + r.random(n) * .16); x = XX - cx * W; y = YY - cy * H; d = np.hypot(x, y); t = np.arctan2(y, x) % 6.2832; o = sum(np.exp(-(d * np.sin(np.clip(np.abs(np.angle(np.exp(1j * (t - q)))), 0, 1.57)) / 1.0) ** 2) * (np.abs(np.angle(np.exp(1j * (t - q)))) < 1.5) for q in T); i = np.searchsorted(T, t) % n; lo = T[i - 1]; w = (T[i] - lo) % 6.2832; f = ((t - lo) % 6.2832) / w; sag = d * (1 + .16 * (4 * f * (1 - f))); k = sag / (11 + .05 * sag); o = np.maximum(o, .8 * np.exp(-((k - np.round(k)) * (11 + .05 * sag) / .95) ** 2)); return im + a * np.clip(o, 0, 1.)
def S_spider():
    im = grad(.12, .34); im = spot(im, .72, .5, .9, .34); im = web(im, .72, .48, 'web', .62, 19); return thing(im, 'verse', .72, .5, 1.36, -22, 6, -4, gain=1.35, spec=1., amb=.18)
def S_fox():
    im = .10 + .10 * noise('steel', 60, 3, 4); x = np.abs(XX / W - .72); im = im + .55 * np.exp(-((x - .245) / .010) ** 2) + .30 * np.exp(-((x - .275) / .022) ** 2); im = beams(im, .72, .5, 7, 'cer', .3, .06); return thing(im, 'xmen', .72, .5, 1.30, -24, 5, -4, key=(-.3, -.75, .5), gain=1.2, tall=1.8)
def S_pruned():
    im = grad(.42, .16); im = im + .16 * (np.cos(XX * .098) * np.cos(YY * .16) > .3); im = fog(im, 'pp', .5, .4, .2, .5); im = thing(im, 'tva', .70, .5, 1.30, -26, 6, -4, gain=1.1, tall=1.6); e = sm(.40, .60, noise('eat', 18, 7, 4) + .85 * (XX / W - .815) * 2.2); glow = np.exp(-((e - .5) / .24) ** 2); im = im * (1 - e) + .02 * e + glow * .85; r = rnd('emb'); return np.clip(im + sum(c * np.exp(-((XX - a) ** 2 + (YY - b) ** 2) / (1.2 + 3 * c)) for a, b, c in zip((.68 + .32 * r.random(60)) * W, r.random(60) * H, r.random(60))), 0, 1.2)
def S_inc():
    im = stars(Z(.02), 'inc', 120); im = ball(im, .70, .22, 62, (-.5, .1, .8), earth('i1'), glow=.3, gain=.9); im = ball(im, .585, .82, 62, (-.3, -.5, .7), earth('i2'), glow=.3, gain=.9); im = ball(im, .845, .80, 62, (-.5, -.5, .6), earth('i3'), glow=.3, gain=.9); im = spot(im, .71, .60, .10, .9); return beams(im, .71, .60, 6, 'i', .22, .022)
# ---- people: each one's own emblem, in light of its own ----
def P(k, bg='wall', **o):
    def f():
        s = k + bg
        im = {'wall': lambda: (.13 + .13 * noise(s, 14, 7, 5)) * (1.25 - .9 * np.abs(XX / W - .72)), 'night': lambda: city(gb(city(fog(grad(.10, .38, 1.4), s, .55, .5, .34, .3), s, 1., .2, .55, 10, 28, .15, .3, edge=.25), 1.2), s + '2', 1.06, .1, .32, 14, 40, .04, .5), 'space': lambda: stars(Z(.02) + .20 * sm(.42, .8, noise(s, 4, 3, 5)), s, 180), 'lab': lambda: .08 + .30 * np.exp(-((np.abs(XX / W - .72) - .27) / .012) ** 2) + .24 * (np.abs(YY / H - .5) > .44) + .05 * noise(s, 30, 4, 3), 'storm': lambda: fog(fog(grad(.12, .3), s, .3, .9, .42, .35), s + 'b', .75, .7, .30, .3), 'glow': lambda: beams(spot(grad(.08, .16), .72, .5, .95, .42), .72, .5, 12, s, .3, .05), 'forest': lambda: fog(np.minimum(grad(.45, .16), 1 - .93 * np.clip(sum(np.exp(-((XX - x + .05 * (YY - H)) / w) ** 4) for x, w in zip(rnd(s).random(17) * W, 3 + 9 * rnd(s + 'w').random(17))), 0, 1)), s, .72, .8, .4, .3), 'snow': lambda: np.clip(fog(grad(.28, .5), s, .6, .7, .62, .4) + sum((.4 + .6 * c) * np.exp(-((XX - a) ** 2 + (YY - b) ** 2) / (1.5 + 7 * c * c)) for a, b, c in zip(rnd(s).random(80) * W, rnd(s + 'y').random(80) * H, rnd(s + 'z').random(80))) * .6, 0, 1)}[bg]()
        return thing(im, k, **{**dict(cx=.715, size=1.32), **o})
    return f
def bolt(im, s, x, a=1.):   # one stroke of lightning, and the sky it lights
    r = rnd(s); y = 0.; q = np.zeros_like(im); X = x * W
    while y < H: q[int(y), int(np.clip(X, 0, W - 1))] = 1; y += 1; X += r.normal(0, 2.1) + .25
    return np.clip(im + a * (np.clip(gb(q, .9) * 3.2, 0, 1.1) + 7 * gb(q, 16)), 0, 1.3)
def S_thor(): im = P('mjolnir', 'storm', size=1.0, yaw=0)() * 0; im = fog(fog(grad(.12, .3), 'th', .3, .9, .42, .35), 'thb', .75, .7, .30, .3); im = bolt(bolt(im, 'b1', .56), 'b2', .90, .8); return thing(im, 'mjolnir', .735, .60, 1.16, -24, 4, 26, gain=1.15, tall=2.2, key=(-.75, -.45, .45))
SH = {'ch-1': S_ch1, 'ch-2': S_ch2, 'ch-3': S_ch3, 'ch-4': S_ch4, 'ch-5': S_ch5, 'ch-6': S_ch6, 'ch-7': S_ch7, 'ch-8': S_ch8, 'ch-9': S_ch9, 'ch-10': S_ch10, 'ch-11': S_ch11, 'ch-beyond-the-mcu': S_beyond, 'ch-the-spider-verse': S_spider, 'ch-the-fox-men': S_fox, 'ch-pruned-timelines': S_pruned, 'ch-incursions': S_inc,
 'cx-the-avengers': P('avengers', 'night', yaw=-22, roll=-6, key=(-.7, -.5, .5)), 'cx-iron-man': P('arc', 'lab', cx=.756, yaw=-24, tall=1.9, gain=.78), 'cx-captain-america': P('shield', 'snow', yaw=-32, roll=-8, size=1.36, gain=1.1), 'cx-thor': S_thor, 'cx-black-widow': P('hourglass', 'wall', yaw=-26, gain=1.5, key=(-.6, -.6, .5)), 'cx-hawkeye': P('hawkeye', 'night', yaw=-26, gain=1.05), 'cx-hulk': P('gamma', 'glow', yaw=-22, tall=2., gain=1.05), 'cx-nick-fury': P('fury', 'wall', yaw=-30, gain=1.9, spec=1.2), 'cx-s-h-i-e-l-d': P('eagle', 'lab', yaw=-28, gain=1.1, tall=1.5), 'cx-captain-marvel': P('hala', 'space', yaw=-24, gain=1.25, tall=1.6), 'cx-ant-man-the-wasp': P('antman', 'lab', yaw=-18, size=1.2, gain=1.25, tall=1.8), 'cx-guardians-of-the-galaxy': P('starlord', 'space', yaw=-24, size=1.4, gain=1.2, tall=1.8), 'cx-spider-man': P('spider', 'night', yaw=-22, size=1.12, gain=1.6), 'cx-black-panther-wakanda': P('claws', 'forest', yaw=-20, size=1.24, tall=1.7, gain=1.15), 'cx-doctor-strange-wong': P('agamotto', 'glow', yaw=-24, tall=1.7, gain=1.15), 'cx-wanda-vision': P('mind', 'glow', yaw=-18, size=1.6, gain=1.4), 'cx-falcon-winter-soldier': P('redstar', 'snow', yaw=-28, gain=1.35), 'cx-loki-the-tva': P('loki', 'wall', yaw=-18, size=1.10, gain=1.7, tall=1.1), 'cx-the-thunderbolts': P('bolt', 'storm', yaw=-28, gain=1.05, key=(-.6, -.6, .5)), 'cx-the-fantastic-four': P('four', 'space', yaw=-24, gain=1.), 'cx-daredevil': P('dd', 'night', yaw=-20, size=1.7, gain=1.7), 'cx-shang-chi-the-ten-rings': P('rings', 'forest', yaw=-18, size=1.16, tall=.9, gain=1.7), 'cx-the-champions': P('kamala', 'glow', yaw=-22, size=1.12, tall=1.4, gain=1.3), 'cx-the-defenders': P('defenders', 'night', yaw=-20, size=1.34, gain=1.3), 'cx-the-punisher': P('skull', 'wall', yaw=-24, size=1.7, tall=2.2, gain=1.05), 'cx-eternals': P('eternals', 'space', yaw=-22, size=1.2, gain=1.3, tall=1.), 'cx-moon-knight': P('moon', 'storm', yaw=-26, tall=1.6, gain=1.05), 'cx-werewolf-by-night': P('bloodstone', 'forest', yaw=-20, roll=-4, size=1.14, gain=1.6, tall=.6), 'cx-the-watcher': P('watcher', 'space', cx=.738, cy=.555, yaw=-14, pitch=4, roll=-3, size=1.08, gain=1.5, spec=.16, amb=.5, tall=.8), 'cx-the-sony-spider-men': P('verse', 'night', yaw=-24, roll=-8, size=1.36, gain=1.3), 'cx-the-fox-men': P('xmen', 'snow', yaw=-28, tall=1.7, gain=1.2), 'cx-pruned-characters': P('tva', 'wall', yaw=-26, tall=1.6, gain=1.25), 'cx-incursions': P('incursion', 'space', yaw=-18, pitch=4, size=1.6, gain=1.8)}
# ---- the four archives ----
def card(w, h, draw, lift=.02):   # something flat, drawn face on and laid down by thing(): draw(x, y, put) paints it, in the same units the emblems use
    y, x = np.mgrid[0:640, 0:640].astype(np.float32); x = (x - 320) / 256; y = (y - 320) / 256; h_ = np.zeros((640, 640), np.float32); al = np.full_like(h_, .05); a = np.zeros_like(h_)
    def put(m, hh, v): h_[m] = np.broadcast_to(hh, h_.shape)[m]; al[m] = np.broadcast_to(v, h_.shape)[m]; a[m] = 1
    draw(x, y, put); return gb(h_, .8), gb(a, .8), gb(al, .5)
def A_rep():   # a case file, open: a photograph clipped to the page, typed lines, a stamp across it
    def d(x, y, put):
        put((np.abs(x) < 1.02) & (y > -.74) & (y < .78), .02, .34); put((x > -.98) & (x < -.46) & (y > -.86) & (y < -.70), .02, .34); put((np.abs(x) < .93) & (y > -.66) & (y < .74), .035, .95); put((np.abs(x + .01) < .012) & (y > -.66) & (y < .74), .02, .30)
        put((x > -.84) & (x < -.18) & (y > -.52) & (y < .26), .06, .98); u = (x + .51) / .27; v = (y + .15) / .31; put((np.abs(u) < 1) & (np.abs(v) < 1), .06, .22); put((np.abs(u) < 1) & (np.abs(v) < 1) & (v > .18 + .95 * np.abs(u) ** 2.4), .06, .62); put((u ** 2 / .13 + (v + .18) ** 2 / .20 < 1), .06, .70)
        put((np.abs(x + .30) < .035) & (y > -.66) & (y < -.40), .10, .55); put((np.abs(x + .30) < .014) & (y > -.63) & (y < -.43), .06, .98); r = rnd('typed')
        for i in range(12): w = .30 + .42 * r.random(); yy = -.50 + i * .095; put((x > .12) & (x < .12 + w) & (np.abs(y - yy) < .018) & (np.sin(x * 120 + i * 3) > -.72), .035, .12)
        for i in range(4): w = .35 + .3 * r.random(); yy = .38 + i * .09; put((x > -.84) & (x < -.84 + w) & (np.abs(y - yy) < .018) & (np.sin(x * 120 + i * 5) > -.72), .035, .12)
        c, q = np.cos(-.22), np.sin(-.22); X = (x - .46) * c - (y - .34) * q; Y = (x - .46) * q + (y - .34) * c; b = (np.abs(X) < .40) & (np.abs(Y) < .13); put(b & ~((np.abs(X) < .36) & (np.abs(Y) < .09)), .035, .25); put((np.abs(X) < .31) & (np.abs(Y) < .055) & ((X * 9) % 1 < .72), .035, .25)
    ST['case', False] = card(1, 1, d); im = .07 + .05 * noise('desk', 5, 40, 4); im = spot(im, .70, .45, .85, .30); return thing(im, 'case', .715, .50, 1.13, -20, 24, -9, key=(-.45, -.5, .75), gain=1.0, spec=.12, tall=.7, grain=.01, amb=.14, shadow=.8)
def A_cp():   # the Compound: a long low building lit from inside, its A on the wall, trees and a lawn
    im = grad(.10, .42, 1.2); im = stars(im, 'cp', 50, .5); n = noise('tree', 70, 1, 4, W, 4)[0]; im = np.where(YY > (.46 + .14 * n) * H, .07, im); im = np.where(YY > .80 * H, .16 + .10 * noise('lawn', 60, 8, 3), im)
    q = lambda x: (x - .40) / .62; top = lambda x: (.50 - .17 * q(x)) * H; bot = lambda x: (.80 + .05 * q(x)) * H; X = XX / W; m = (X > .40) & (YY > top(X)) & (YY < bot(X)); v = (YY - top(X)) / (bot(X) - top(X)); lit = (np.abs(v - .30) < .115) | (np.abs(v - .68) < .16); pane = np.abs((np.clip(q(X) * 1.15, 0, 9) ** 1.12 * 26) % 1 - .5) < .43; im = np.where(m, np.where(lit & pane, .50 + .45 * noise('win', 40, 5, 2), .30 - .12 * v), im); im = np.where(m & (v < .05), .75, im); w = (X > .72) & (X < .885) & (YY > .19 * H) & (YY < bot(X)); im = np.where(w, .20 + .12 * (1 - YY / H), im); im = np.where(w & (X > .879), .5, im); return thing(im, 'avengers', .803, .46, .40, -20, 3, 0, gain=1.5, shadow=.2)
def A_raft():   # the Raft: one great iron drum of a prison come up out of a rough sea, its roof shut like an iris, lamps round the wall
    im = grad(.08, .30, 1.2); im = fog(im, 'rs', .30, .85, .40, .32); im = bolt(im, 'rb2', .485, .7); cx = .73 * W; cy = .30 * H; R = 118.; ry = .27; bot = .80 * H; X = (XX - cx) / R; Y = (YY - cy) / (R * ry); s_ = np.sqrt(np.clip(1 - X * X, 0, 1)); wall = (np.abs(X) < 1) & (YY > cy) & (YY < bot + R * ry * s_ * .5); a = np.arcsin(np.clip(X, -1, 1)); rib = np.abs((a * 7.0) % 1 - .5); c = (.10 + .60 * np.clip(np.cos(a + .85), 0, 1) ** 1.3 + .25 * np.clip(np.sin(a) - .8, 0, 1) * 4) * (.62 + .38 * sm(.06, .13, rib)); v = (YY - cy - R * ry * s_) / (bot - cy); c = c * (.75 + .25 * sm(.0, .012, np.abs(v - .30) - .006)) ; lamp = (np.abs(v - .30) < .020) & (rib > .40); im = np.where(wall, c, im); im = np.where(wall & lamp, 1.1, im)
    rr = np.hypot(X, Y); t = np.arctan2(Y, X); roof = rr < 1; seg = (t / 6.2832 * 12 + .55 * rr) % 1; c = .36 + .26 * np.floor((t / 6.2832 * 12 + .55 * rr) % 12) % 2 * .5 + .18 * np.clip(-X * .8 - Y * .3, -1, 1); c = np.where(np.minimum(seg, 1 - seg) * rr < .035, .10, c); c = np.where((rr > .90), .74 - .22 * X, c); c = np.where((rr > .885) & (rr < .91), .10, c); c = np.where(rr < .16, .62, c); c = np.where((rr > .15) & (rr < .185), .08, c); im = np.where(roof, c, im)
    sea = YY > bot + R * ry * .5 * s_ * (np.abs(X) < 1); u = np.clip((YY - .74 * H) / (.26 * H), 0, 1); low = (YY > .74 * H) & (np.abs(X) >= 1) | sea; wv = samp(noise('rw3', 26, 60, 5, W, H), np.clip(XX, 0, W - 2), YY); im = np.where(low, .07 + .10 * (1 - u) + .75 * sm(.56, .70, wv) * (.30 + .70 * np.exp(-((XX - cx) / 150) ** 2)), im); f = np.exp(-((YY - bot - R * ry * .5 * s_) / 5.) ** 2) * (np.abs(X) < 1.06); r = rnd('rain2'); q = np.zeros_like(im)
    for x0, y0 in zip(r.random(150) * W * 1.05, r.random(150) * H): q[np.clip((y0 + np.arange(12)).astype(int), 0, H - 1), np.clip((x0 - np.arange(12) * .3).astype(int), 0, W - 1)] = .5
    return np.clip(im + f * sm(.35, .6, noise('foam', 80, 20, 3)) * .9 + .42 * gb(q, .55), 0, 1.2)
def A_coll():   # the Collection: glass cases, floor to roof, each lit from inside, something standing in every one
    im = Z(.03); vx, vy = .60 * W, .50 * H; r = rnd('coll')
    for d in range(9, 0, -1):
        for row in (-1, 0, 1):
            z = .62 + d * .42; w = 56 / z; h = 74 / z; x = vx + (46 + 150 * 1.0) / z * 1.0; y = vy + row * 92 / z; x0, x1, y0, y1 = x, x + w * 1.0, y - h / 2, y + h / 2
            for side in (1, -1): a, b = (x0, x1) if side > 0 else (2 * vx - x1, 2 * vx - x0); m = (XX > a) & (XX < b) & (YY > y0) & (YY < y1); u = (XX - a) / (b - a + 1e-6); v = (YY - y0) / (y1 - y0); lit = (.30 + .65 * r.random()) * (.55 + .45 * np.exp(-((v - .1) / .5) ** 2)); hw = .10 + .12 * r.random(); body = (np.abs(u - .5) < hw * (1 + .8 * (v > .55))) & (v > .30 + .1 * r.random()); head = np.hypot((u - .5) * w, (v - .27) * h) < .10 * w; im = np.where(m, np.where(body | head, .06, lit), im); ed = m & ((XX - a < 1.2) | (b - XX < 1.2) | (YY - y0 < 1.2) | (y1 - YY < 1.2)); im = np.where(ed, np.minimum(1, lit + .35), im)
    return spot(fog(im, 'cf', .9, .35, .3, .3), .60, .5, .20, .5)
SH.update({'a-rep': A_rep, 'a-cp': A_cp, 'a-raft': A_raft, 'a-coll': A_coll})
def grade(im):   # the lens: darker at its edges and away to the left, where the words go; a little light spilling from whatever's brightest
    im = im + .32 * gb(np.clip(im - .62, 0, 1), 7); v = 1 - .42 * sm(.55, 1.25, np.hypot((XX / W - .62) * 1.25, (YY / H - .5) * 1.1)); l = .10 + .90 * sm(.24, .56, XX / W); return np.clip(im * v * l, 0, 1)
if __name__ == '__main__':
    os.makedirs(OD, exist_ok=True)
    for k, f in SH.items():
        if ONLY and k not in ONLY: continue
        try: im = grade(f().astype(np.float32)); Image.fromarray((im * 255 + .5).astype(np.uint8), 'L').save(os.path.join(OD, k + '.webp'), quality=62, method=6)
        except Exception as e: import traceback; print(k, repr(e)[:200]); traceback.print_exc(limit=-2)
