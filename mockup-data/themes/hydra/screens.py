# HYDRA's screens: every chapter is a different surveillance picture on the same black glass, drawn only in light: wires and points in true perspective, added together so what's near or crossed burns hotter, then given a little bloom.
# Look taken from HYDRA's own boardroom map in The Winter Soldier (black, hairlines, one red) and the villains' tablet in Black Widow (red point scans). python screens.py OUTDIR id...
import sys, math, os, re, numpy as np, cv2
W, H, Z = 1176, 450, 2; R = math.radians
class Screen:
    def __init__(s, seed=1): s.B = np.zeros((3, H * Z, W * Z), np.float32); s.r = np.random.default_rng(seed); s.M = np.eye(3); s.o = np.zeros(3); s.f = 1000; s.c = (W * .72, H * .5); s.near = .05; s.fade = None; s.Zb = None; s.xr = .05
    def cam(s, yaw=0, pitch=0, roll=0, at=(0, 0, 6), f=1000, c=None, fade=None):   # x right, y up, z toward us; the thing is turned, then set back by at[2]
        cy, sy, cp, sp, cr, sr = math.cos(R(yaw)), math.sin(R(yaw)), math.cos(R(pitch)), math.sin(R(pitch)), math.cos(R(roll)), math.sin(R(roll)); s.M = np.array([[cr, -sr, 0], [sr, cr, 0], [0, 0, 1]]) @ np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]); s.o = np.array(at, float); s.f = f; s.fade = fade
        if c: s.c = c
        return s
    def pr(s, P): Q = np.asarray(P, float) @ s.M.T; d = s.o[2] - Q[:, 2]; d2 = np.maximum(d, 1e-3); return np.stack([s.c[0] + (Q[:, 0] + s.o[0]) * s.f / d2, s.c[1] - (Q[:, 1] + s.o[1]) * s.f / d2], 1), d
    def splat(s, xy, w, ch=0):
        x, y = xy[:, 0] * Z - .5, xy[:, 1] * Z - .5; ok = (x > 0) & (y > 0) & (x < W * Z - 2) & (y < H * Z - 2) & np.isfinite(x); x, y, w = x[ok], y[ok], np.broadcast_to(w, ok.shape)[ok]; i, j = x.astype(np.int64), y.astype(np.int64); a, b = x - i, y - j; n = H * W * Z * Z
        for dj, di, q in ((0, 0, (1 - a) * (1 - b)), (0, 1, a * (1 - b)), (1, 0, (1 - a) * b), (1, 1, a * b)): s.B[ch] += np.bincount((j + dj) * W * Z + i + di, weights=w * q, minlength=n).reshape(H * Z, W * Z).astype(np.float32)
    def fw(s, d):
        if s.fade is None: return np.ones_like(d)
        a, b = s.fade; return np.clip((b - d) / (b - a), 0, 1) ** 1.5
    def front(s, A, own=.75):   # the solid blocks, far to near, as a depth picture; lines behind a block all but go out
        A = np.asarray(A, float); s.Zb = np.full((H, W), 1e9, np.float32); c = np.stack([A[:, 0], A[:, 4] / 2, A[:, 1]], 1); _, d = s.pr(c); s.own = own
        for i in np.argsort(-d):
            x, z, w, dd, h = A[i]; q, e = s.pr([(x + a * w / 2, y, z + b * dd / 2) for a in (-1, 1) for b in (-1, 1) for y in (0, h)])
            if e.min() > s.near: cv2.fillConvexPoly(s.Zb, cv2.convexHull(np.round(q).astype(np.int32)), float(d[i]))
    def shut(s, P, k=.04, flat=False):   # something solid put down over what's already drawn
        q = np.asarray(P, float) if flat else s.pr(P)[0]; m = np.zeros((H * Z, W * Z), np.uint8); cv2.fillPoly(m, [np.round(q * Z * 16).astype(np.int32)], 1, cv2.LINE_8, 4); s.B[:, m > 0] *= k
    def vis(s, xy, d):
        if s.Zb is None: return 1.
        i, j = np.clip(xy[:, 0], 0, W - 1).astype(int), np.clip(xy[:, 1], 0, H - 1).astype(int); return np.where(d < s.Zb[j, i] + s.own, 1., s.xr)
    def seg2(s, A, B, k=1., ch=0, dash=None, D=None):   # flat lines, in the picture's own pixels
        A, B = np.atleast_2d(np.asarray(A, float)), np.atleast_2d(np.asarray(B, float)); L = np.hypot(*(B - A).T); L = np.minimum(L, 6000); n = np.maximum(2, np.ceil(L * Z / .8)).astype(int); idx = np.repeat(np.arange(len(A)), n); t = (np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n) + .5) / n[idx]; w = np.broadcast_to(k, (len(A),))[idx] * (L[idx] * Z / n[idx])
        if dash: u = t * L[idx]; w = w * ((u % sum(dash)) < dash[0])
        X = A[idx] + (B - A)[idx] * t[:, None]; s.splat(X, w * s.vis(X, D[0][idx] * (1 - t) + D[1][idx] * t) if D is not None else w, ch)
    def seg(s, A, B, k=1., ch=0, dash=None):   # lines in space
        A, B = np.atleast_2d(np.asarray(A, float)), np.atleast_2d(np.asarray(B, float)); a, da = s.pr(A); b, db = s.pr(B); ok = (da > s.near) & (db > s.near); w = np.broadcast_to(k, (len(A),)) * s.fw((da + db) / 2)
        if ok.any(): s.seg2(a[ok], b[ok], w[ok], ch, dash, (da[ok], db[ok]))
    def path(s, P, k=1., ch=0, shut=False, dash=None): P = np.asarray(P, float); Q = np.vstack([P, P[:1]]) if shut else P; kk = np.asarray(k) if np.ndim(k) else k; s.seg(Q[:-1], Q[1:], kk[:len(Q) - 1] if np.ndim(k) else kk, ch, dash)
    def pts(s, P, k=1., ch=0, size=0.):
        a, d = s.pr(P); ok = d > s.near; w = (np.broadcast_to(k, d.shape) * s.fw(d) * s.vis(np.nan_to_num(a), d))[ok]; a = a[ok]
        if size:
            for q in range(6): t = q * math.pi / 3; s.splat(a + np.array([math.cos(t), math.sin(t)]) * size, w * .5, ch)
        s.splat(a, w, ch)
    def ring(s, c, r, k=1., ch=0, a0=0, a1=360, n=200, dash=None): t = np.radians(np.linspace(a0, a1, n)); P = np.stack([c[0] + r * np.cos(t), c[1] - r * np.sin(t)], 1); s.seg2(P[:-1], P[1:], k, ch) if not dash else [s.ring(c, r, k, ch, q, q + dash[0], 14) for q in np.arange(a0, a1, sum(dash))]
    def ticks(s, c, r0, r1, n, k=1., ch=0, a0=0, a1=360): t = np.radians(np.linspace(a0, a1, n, endpoint=False)); u = np.stack([np.cos(t), -np.sin(t)], 1); s.seg2(np.array(c) + u * r0, np.array(c) + u * r1, k, ch)
    def lock(s, c, r, k=1., ch=1):   # a target taken: four corners, a cross that stops short
        c = np.array(c, float); q = r * .42
        for sx in (1, -1):
            for sy in (1, -1): p = c + (sx * r, sy * r); s.seg2([p, p], [p - (sx * q, 0), p - (0, sy * q)], k, ch)
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)): d = np.array(d, float); s.seg2([c + d * r * 1.25], [c + d * r * .62], k * .8, ch)
    def out(s, path, gain=3.1, bloom=1., tint=((1., .055, .035), (1., .80, .72), None), floor=(5, 3, 4), veil=None):
        # channel 0 is HYDRA's red, heating to near white; 1 is the pale line used for marks; 2 is free (tint[2], or an H x W x 3 picture handed in already coloured)
        I = np.zeros((H, W, 3), np.float32)
        for ch in range(3):
            if tint[ch] is None: continue
            L = cv2.resize(s.B[ch], (W, H), interpolation=cv2.INTER_AREA) * gain; g = L + bloom * (.30 * cv2.GaussianBlur(L, (0, 0), 1.6) + .34 * cv2.GaussianBlur(L, (0, 0), 6) + .42 * cv2.GaussianBlur(L, (0, 0), 20)); c = np.array(tint[ch], np.float32); v = 1 - np.exp(-g * 1.25); hot = np.clip(1 - np.exp(-np.maximum(g - .75, 0) * .55), 0, 1)[..., None]; col = c * v[..., None]; I += col * (1 - hot) + (np.array([1., .74, .64], np.float32) if ch == 0 else np.minimum(1, c + .4)) * hot
        if veil is not None: I = I + veil
        g = 1 + np.random.default_rng(3).normal(0, .035, (H, W, 1)); I = np.clip(I, 0, 1) * g * 255 + np.array(floor, np.float32); cv2.imwrite(path, np.clip(I, 0, 255).astype(np.uint8)[..., ::-1])
def boxes(A): # x, z, w, d, h -> the twelve edges of each
    x, z, w, d, h = np.asarray(A, float).T; o = np.zeros_like(x); c = [(x - w / 2, z - d / 2), (x + w / 2, z - d / 2), (x + w / 2, z + d / 2), (x - w / 2, z + d / 2)]; P, Q = [], []
    for i in range(4):
        a, b = c[i], c[(i + 1) % 4]; P += [np.stack([a[0], o, a[1]], 1), np.stack([a[0], h, a[1]], 1), np.stack([a[0], o, a[1]], 1)]; Q += [np.stack([b[0], o, b[1]], 1), np.stack([b[0], h, b[1]], 1), np.stack([a[0], h, a[1]], 1)]
    return np.vstack(P), np.vstack(Q)
def city(s, r, X, Z, keep=lambda x, z: True, tall=1.):   # blocks of a city on its own grid of streets
    A = []
    for i in range(*X):
        for j in range(*Z):
            if not keep(i, j): continue
            for q in range(2): w, d = r.uniform(.40, .70), r.uniform(.24, .34); A.append((i * .95 + r.uniform(-.06, .06), j * .84 + (q - .5) * .38, w, d, min((r.gamma(2.4, .30) + .18) * tall, 2.2)))
    return np.array(A)
def lit(s, A, r, k=.5):   # its windows
    P = []
    for x, z, w, d, h in A:
        n = int(46 * h) + 4; u = r.random((n, 3)); side = r.integers(0, 2, n); X = np.where(side, u[:, 0] - .5, np.where(u[:, 2] < .5, -.5, .5)); D = np.where(side, .5, u[:, 1] - .5); P.append(np.stack([x + X * w, np.floor(u[:, 1] * h / .08) * .08 + .04, z + D * d], 1))
    s.pts(np.vstack(P), k)
def ch1(s):   # The Avengers Initiative: New York as they scanned it, the tower, and the hole over it
    r = s.r; s.cam(-31, 13, 0, (-.05, -1.75, 11.6), 960, (W * .72, H * .58), (8, 26)); A = city(s, r, (-12, 13), (-15, 8), lambda i, j: not (abs(i) < 1 and abs(j) < 1) and not (abs(i) < 2 and 0 < j < 4)); T = 2.7; s.front(np.vstack([A, [(0, 0, .8, .6, T)]])); a, b = boxes(A); s.seg(a, b, .62); lit(s, A, r)
    t = np.linspace(0, 1, 26); wv = lambda y: .50 - .19 * y ** 1.5; s.own = 1.4
    for y in np.linspace(0, 1, 34): w = wv(y); th = np.linspace(-1, 1, 14); P = np.stack([th * w, np.full(14, y * T), .34 * (1 - th ** 2) * (1 - .4 * y) + .12], 1); s.path(P, .7 + .8 * y)
    for q in np.linspace(-1, 1, 7): s.path(np.stack([q * wv(t), t * T, .34 * (1 - q ** 2) * (1 - .4 * t) + .12], 1), .9)
    a = np.radians(np.linspace(0, 360, 60)); s.path(np.stack([.44 + .30 * np.cos(a), np.full(60, T * .82), .20 + .24 * np.sin(a)], 1), 1.6); s.Zb = None
    s.seg([[0, T, .1]] * 7, np.stack([np.linspace(-.015, .015, 7), np.full(7, 3.86), np.full(7, .1)], 1), 1.1)   # the beam, and what it opened
    for i in range(34): q = .07 + i * .085; a = np.linspace(0, 2 * math.pi, 220); wob = 1 + .05 * np.sin(a * 3 + i * .45) + .025 * np.sin(a * 7 - i); s.path(np.stack([q * wob * np.cos(a), 3.86 + .02 * np.sin(a * 5 + i), .1 + q * wob * np.sin(a)], 1), 1.0 * math.exp(-i / 13))
    c, _ = s.pr([[0, T * .55, .3]]); s.lock(c[0], 40, .7)
def ch2(s):   # A Space Odyssey: a world, everything they have going round it, and the thing they didn't put there
    r = s.r; s.cam(24, 20, 0, (0, 0, 6), 960, (W * .755, H * .46), (4.6, 7.4)); a = np.linspace(0, 2 * math.pi, 220)
    def n3(P): return sum(np.sin(P @ np.array(k) + p) * w for k, p, w in (((2.1, 1.3, -.7), 1.1, 1.), ((-1.2, 2.6, 1.9), .4, .8), ((3.7, -2.2, 2.9), 2.2, .55), ((-5.1, 4.3, 3.1), .7, .38), ((8.2, 6.1, -7.3), 1.9, .22), ((-13., 9., 11.), .2, .12)))
    n = 90000; g = np.arange(n) + .5; ph = np.arccos(1 - 2 * g / n); th = math.pi * (1 + 5 ** .5) * g; P = np.stack([np.cos(th) * np.sin(ph), np.cos(ph), np.sin(th) * np.sin(ph)], 1); q = n3(P * 1.25); fr = (P @ s.M.T)[:, 2]; land = q > .25; edge = np.abs(q - .25) < .045; k = np.where(fr > 0, 1., .12); s.pts(P[land], (.42 * k)[land]); s.pts(P[edge], (1.7 * k)[edge])
    for la in range(-75, 90, 15): y, c = math.sin(R(la)), math.cos(R(la)); Q = np.stack([c * np.cos(a), np.full(220, y), c * np.sin(a)], 1); f = (Q @ s.M.T)[:, 2]; s.path(Q, np.where(f > 0, .30, .05))
    for lo in range(0, 180, 15): Q = np.stack([np.cos(a) * math.cos(R(lo)), np.sin(a), np.cos(a) * math.sin(R(lo))], 1); f = (Q @ s.M.T)[:, 2]; s.path(Q, np.where(f > 0, .30, .05))
    for i, (rr, inc, tw, k) in enumerate(((1.32, 18, 10, .55), (1.58, 64, 40, .34), (1.86, -28, 80, .30), (2.35, 8, 120, .46), (2.9, -12, 30, .26))):
        Q = np.stack([rr * np.cos(a), np.zeros(220), rr * np.sin(a)], 1); ci, si, ct, st = math.cos(R(inc)), math.sin(R(inc)), math.cos(R(tw)), math.sin(R(tw)); Q = Q @ np.array([[1, 0, 0], [0, ci, si], [0, -si, ci]]) @ np.array([[ct, 0, st], [0, 1, 0], [-st, 0, ct]]); f = Q @ s.M.T; hid = (np.hypot(f[:, 0], f[:, 1]) < 1.) & (f[:, 2] < 0); s.path(Q, np.where(hid, .03, k * 1.6))
        for b in range(3): p, _ = s.pr(Q[[(37 + b * 73 + i * 19) % 219]]); s.ring(p[0], 3.4, 1.3, 1, n=20); s.splat(p, 9., 1)
    x0 = np.array([W * .985, H * .10]); hit, _ = s.pr([[.42, .52, .74]]); s.seg2([x0], [hit[0]], .9, 0, (7, 5)); s.lock(hit[0], 19, 1.1); s.ring(hit[0], 34, .55, 1, dash=(16, 14))
    P = np.stack([r.uniform(0, W, 420), r.uniform(0, H, 420)], 1); s.splat(P, r.gamma(1.1, .7, 420))
def emblem():
    D = re.search(r'HYDRA_D = "([^"]+)"', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../wakanda/cloth.js')).read()).group(1); return [np.array([[float(v) for v in q.split(' ')] for q in t.strip('Z').split('L')]) for t in D.split('M') if t]
def ch3(s):   # Secret Empire: what was on S.H.I.E.L.D.'s screens the whole time
    m = np.zeros((H * 2, W * 2), np.uint8); k, cx, cy = 11.6, W * 2 * .745, H * 2 * .42; cv2.fillPoly(m, [np.round(((p - 32) * k + (cx, cy)) * 16).astype(np.int32) for p in emblem()], 255, cv2.LINE_AA, 4); m = m.astype(np.float32) / 255; soft = cv2.GaussianBlur(m, (0, 0), 3); inn = cv2.GaussianBlur(m, (0, 0), 16); g = 5.0
    ys, xs = np.mgrid[g / 2:H:g, g / 2:W:g]; ys, xs = ys.ravel(), xs.ravel(); v = soft[(ys * 2).astype(int), (xs * 2).astype(int)]; e = inn[(ys * 2).astype(int), (xs * 2).astype(int)]; rad = np.hypot(xs - cx / 2, ys - cy / 2); lit = v * (.55 + .75 * (1 - e)) * (1.15 - rad / 560); bg = .06 + .12 * np.exp(-(rad / 380) ** 2)
    for dx in np.linspace(-1.2, 1.2, 5):
        for dy in np.linspace(-1.2, 1.2, 5):
            if dx * dx + dy * dy < 1.9: s.splat(np.stack([xs + dx, ys + dy], 1), np.maximum(lit * 1.25, bg))
    ed = cv2.Canny((m * 255).astype(np.uint8), 60, 160); yy, xx = np.nonzero(ed); s.splat(np.stack([xx / 2, yy / 2], 1), .40)
    c = (cx / 2, cy / 2)
    for r0, k0 in ((202, .55), (211, .25)): s.ring(c, r0, k0)
    s.ticks(c, 215, 222, 180, .34); s.ticks(c, 215, 230, 12, .8); s.ring(c, 238, .9, 0, 200, 262); s.ring(c, 238, .9, 0, 20, 82)
def ch4(s):   # Avengers Disassembled: the shield, taken apart
    r = s.r; s.cam(-26, 14, -8, (0, 0, 6), 950, (W * .745, H * .47), (4, 8.4)); Rr = 1.24; dome = lambda x, y: .42 - .27 * (x * x + y * y); crack = lambda y: .10 * np.sin(y * 5.2) + .05 * np.sin(y * 13 + 1) + .03 * np.sin(y * 29) + .10 * y
    def place(x, y): x, y = np.asarray(x, float), np.asarray(y, float); sd = np.where(x > crack(y), 1., -1.); return np.stack([x + sd * .16 + .0 * y, y + sd * (-.07), dome(x, y) + sd * .12 * (1 - np.abs(x)) + np.where(sd > 0, .10, -.04)], 1), sd
    def line(x, y, k, ch=0): P, sd = place(x, y); w = np.where((sd[1:] == sd[:-1]), k, 0); s.seg(P[:-1], P[1:], w, ch)
    a = np.linspace(0, 2 * math.pi, 900)
    for q, k in ((1.24, 1.25), (1.215, .5), (.96, .95), (.935, .35), (.68, .95), (.655, .35), (.42, 1.1)): line(q * np.cos(a), q * np.sin(a), k)
    for q in np.arange(.45, 1.22, .03): line(q * np.cos(a), q * np.sin(a), .10 if not (.68 < q < .96) else .035)
    for i in range(48): t = i * math.pi / 24; u = np.linspace(.42, 1.24, 60); line(u * math.cos(t), u * math.sin(t), .10)
    st = [(math.sin(i * math.pi / 5) * (.40 if i % 2 == 0 else .40 * .382), math.cos(i * math.pi / 5) * (.40 if i % 2 == 0 else .40 * .382)) for i in range(11)]
    for p, q in zip(st, st[1:]): u = np.linspace(0, 1, 40); line(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, 1.5)
    for i in range(10): p = st[i]; u = np.linspace(0, 1, 30); line(p[0] * u, p[1] * u, .5)
    y = np.linspace(-1.2, 1.2, 500); y = y[np.hypot(crack(y), y) < 1.235]
    for e in (.004, -.004): P, _ = place(crack(y) + e, y); s.path(P, 1.9)
    for i in range(170):   # what came off along the break
        y0 = r.uniform(-1.15, 1.15); x0 = crack(y0); d = r.gamma(1.6, .16); a0 = r.uniform(0, 6.28); c = np.array([x0 + math.cos(a0) * d * .8, y0 + math.sin(a0) * d * .8 + .03, dome(x0, y0) + .15 + r.gamma(1.6, .32)]); z = r.uniform(.012, .06) * (1.2 - min(1, d)); n = r.integers(3, 6); t = np.sort(r.uniform(0, 6.28, n)); u, v = np.linalg.qr(r.normal(size=(3, 2)))[0].T; Q = c + z * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * v); s.path(Q, .75, 0, True); s.seg([c], [c - np.array([0, 0, .10 + z])], .12)
    p, _ = s.pr([[-.92, .55, .2]]); q, _ = s.pr([[1.05, -.62, .3]])
    for c, e in ((p[0], (-70, -46)), (q[0], (74, 40))): c = np.array(c); s.ring(c, 6, 1.1, 1, n=24); s.seg2([c + np.array(e) * .10, c + np.array(e)], [c + np.array(e), c + np.array(e) + (np.sign(e[0]) * 46, 0)], .8, 1)
def ch5(s):   # The Defenders: Hell's Kitchen from above, four of them tracked to one door
    r = s.r; s.cam(-29, 52, 0, (0, 0, 7.2), 1150, (W * .70, H * .50), (5.4, 12)); A = []; av, st = 1.10, .46
    for i in range(-6, 7):
        for j in range(-9, 10):
            if i * .9 + 5.2 < 0: continue
            n = r.integers(2, 5); e = np.sort(np.r_[-.5, .5, r.uniform(-.4, .4, n - 1)])
            for p, q in zip(e, e[1:]):
                if q - p > .07: A.append((i * av + (p + q) / 2 * .90, j * st, (q - p) * .90 - .03, .30 + r.uniform(-.03, .02), r.gamma(2, .06) + .05))
    A = np.array(A); s.front(A, .14); a, b = boxes(A); m = len(A); k = np.full(len(a), .30); s.seg(a, b, .42); s.Zb = None
    shore = np.stack([np.full(40, -6 * av - .1) + .10 * np.sin(np.linspace(0, 9, 40)), np.zeros(40), np.linspace(-6, 6, 40)], 1); s.path(shore, 1.)
    X = lambda i: (i + .5) * av; Y = lambda j: (j + .5) * st; end = (X(0), Y(0)); walks = [[(X(-4), Y(-7)), (X(-4), Y(-3)), (X(-2), Y(-3)), (X(-2), Y(0)), end], [(X(3), Y(-8)), (X(3), Y(-4)), (X(1), Y(-4)), (X(1), Y(-1)), (X(0), Y(-1)), end], [(X(-3), Y(6)), (X(-3), Y(3)), (X(-1), Y(3)), (X(-1), Y(0)), end], [(X(4), Y(5)), (X(2), Y(5)), (X(2), Y(1)), (X(0), Y(1)), end]]
    for w in walks:
        P = np.array([(x, .16, z) for x, z in w]); 
        for g in (-.012, .012): s.path(P + (g, 0, g), 1.7)
        q, _ = s.pr(P); s.ring(q[0], 5, 1.3, 1, n=30); s.splat(q[:1], 14., 1); [s.splat(q[[i]], 5.) for i in range(1, len(q) - 1)]
    c = s.pr([(end[0], .16, end[1])])[0][0]; s.lock(c, 24, 1.2); [s.ring(c, q, k) for q, k in ((40, .8), (58, .4))]; s.splat(np.array([c]), 40.)
def ch6(s):   # Infinity War: all six, found
    r = s.r; C = [(.16, .42, 1.), (1., .80, .10), (1., .14, .16), (.70, .22, 1.), (.16, .92, .38), (1., .48, .08)]; V = np.zeros((H, W, 3), np.float32); ctr = np.array((W * .73, H * .39)); pos = [ctr + np.array((math.cos(R(a)) * 246, -math.sin(R(a)) * 116)) for a in (150, 90, 30, -30, -90, -150)]; pos[1] = ctr + (0, -108); pos[4] = ctr + (0, 108)
    for i, (p, c) in enumerate(zip(pos, C)):
        q = Screen(i); n = 16; a = np.linspace(0, 2 * math.pi, n, endpoint=False) + math.pi / 16; g = lambda rr, z: np.stack([rr * .74 * np.cos(a), rr * np.sin(a), np.full(n, z)], 1); q.cam((-26, 16, 28, -20, 24, -30)[i], (12, 20, -8, -16, -18, 14)[i], (-14, 8, 20, 12, -10, -16)[i], (0, 0, 6), 250, tuple(p)); L3 = [g(1., 0), g(.95, .16), g(.74, .34), g(.48, .44)]
        for z, k in zip(L3, (1.5, .8, .9, 1.2)): q.path(z, k, 0, True)
        for u, v in zip(L3, L3[1:]): q.seg(u, v, .75)
        q.path(g(.70, -.30), .3, 0, True); q.seg(L3[0], g(.70, -.30), .25); d = q.r.normal(0, .28, (900, 2)); d = d[np.hypot(d[:, 0] / .74, d[:, 1]) < .9]; q.pts(np.c_[d, np.full(len(d), .1)], .55)
        L = cv2.resize(q.B[0], (W, H), interpolation=cv2.INTER_AREA) * 2.6; e = L + .4 * cv2.GaussianBlur(L, (0, 0), 1.6) + .5 * cv2.GaussianBlur(L, (0, 0), 7) + 1.1 * cv2.GaussianBlur(L, (0, 0), 24); v = 1 - np.exp(-e * 1.2); hot = np.clip(1 - np.exp(-np.maximum(e - 1.6, 0) * .5), 0, 1); c = np.array(c, np.float32); V += c * (v * (1 - hot))[..., None] + (c * .4 + .6) * hot[..., None]; s.lock(p, 50, .6)
    for i in range(6): a, b = pos[i], pos[(i + 1) % 6]; d = (b - a) / np.hypot(*(b - a)); s.seg2([a + d * 72], [b - d * 72], .8); 
    for i in range(3): a, b = pos[i], pos[i + 3]; d = (b - a) / np.hypot(*(b - a)); s.seg2([a + d * 72], [b - d * 72], .35, 0, (3, 7))
    s.ring(ctr, 26, 1.0); s.ring(ctr, 34, .5, 0, dash=(20, 10)); s.ticks(ctr, 38, 44, 36, .7); return dict(veil=V)
def ch7(s):   # Fallout: one line, until it isn't
    r = s.r; n = 700; x = np.linspace(0, 1, n); X0 = W * .40
    for i in range(130):
        sp = r.normal(0, 1); st = X0 + abs(r.normal(0, 60)) + 12 * abs(sp); X = x * W * 1.02; u = np.clip((X - st) / (W - st), 0, 1); f = r.uniform(3, 9); y = H * .5 + sp * 152 * u ** 1.35 + np.sin(u * f + r.uniform(0, 6)) * 26 * u * abs(sp) ** .5 + np.sin(u * f * 3.1 + i) * 7 * u; k = .30 * np.ones(n); cut = r.uniform(.45, 1.35); k = np.where(u > cut, 0, k) * (1 + 1.4 * np.exp(-((u - cut) * 26) ** 2)); P = np.stack([X, y], 1); s.seg2(P[:-1], P[1:], k[:-1])
        if cut < 1: j = int(np.argmax(u > cut)); s.splat(P[[j]], r.uniform(6, 26)); q = P[j] + r.normal(0, 1, (12, 2)) * (12, 7) + (12, 0); s.splat(q, r.gamma(1, 1.6, 12))
    P = np.stack([x * X0 * 1.04, np.full(n, H * .5) + r.normal(0, .5, n)], 1); [s.seg2(P[:-1] + (0, g), P[1:] + (0, g), .8) for g in (-.6, 0, .6)]; s.ring((X0 + 6, H * .5), 17, 1.1, 1); s.ticks((X0 + 6, H * .5), 21, 28, 4, 1.1, 1, 45)
    for i in range(23): q = X0 + 6 + i * 32; s.seg2([(q, H - 20)], [(q, H - (30 if i % 5 else 38))], .6)
    s.seg2([(X0 + 6, H - 20)], [(W, H - 20)], .5)
def ch8(s):   # Hall of the Gods: swept by laser from the door, never entered
    r = s.r; s.cam(-5, 3, 0, (-.05, -1.25, 6.2), 640, (W * .70, H * .50), (4.4, 27)); P, K = [], []
    def col(x, z):
        n = 15000 if z > -3 else 5200; y = r.random(n) * 2.55; a = r.random(n) * 2 * math.pi; fl = np.abs(np.sin(a * 10)); rad = (.235 - .035 * (y / 2.55)) * (1 - .06 * (1 - fl)); q = np.stack([x + rad * np.cos(a), y + .14, z + rad * np.sin(a)], 1); nx = np.stack([np.cos(a), np.zeros(n), np.sin(a)], 1) @ s.M.T; vw = np.clip(nx[:, 2] + .12, 0, 1); inn = np.clip(-np.sign(x) * nx[:, 0], 0, 1); P.append(q); K.append(vw * (.22 + 1.0 * inn ** 1.3) * np.where(fl < .30, 1.9, .55))
        for y0, w in ((.0, .32), (.08, .28), (2.70, .27), (2.78, .34), (2.88, .36)): t = np.linspace(-w, w, 60); [s.path(np.stack([x + a, np.full(60, y0), z + b], 1), .55) for a, b in ((t, np.full(60, w)), (np.full(60, -np.sign(x) * w), t))]
    for i in range(13): z = 1.6 - i * 1.55; col(-1.55, z); col(1.55, z)
    s.pts(np.vstack(P), np.concatenate(K) * 1.15); n = 26000; z = 3.4 - r.random(n) ** 1.0 * 23; x = r.uniform(-1.3, 1.3, n); s.pts(np.stack([x, np.zeros(n), np.round(z / .22) * .22], 1), .62)
    for sx in (-1, 1):
        for y, k in ((2.94, .9), (3.16, .7), (3.30, .9)): s.seg([[sx * 1.22, y, 3]], [[sx * 1.22, y, -18]], k)
        s.seg([[sx * 1.22, 0, 3]], [[sx * 1.22, 0, -18]], .7)
    for i in range(16): z = 2.4 - i * 1.55; s.seg([[-1.22, 3.30, z]], [[1.22, 3.30, z]], .35)
    q, _ = s.pr([[0, 1.2, -18]]); q = q[0]; [s.splat(q + r.normal(0, 1, (900, 2)) * (w, w * 1.6), k) for w, k in ((5, 1.2), (16, .7), (40, .25))]; s.seg([[-.5, 0, -17.6], [.5, 0, -17.6], [-.5, 2.2, -17.6]], [[-.5, 2.2, -17.6], [.5, 2.2, -17.6], [.5, 2.2, -17.6]], 1.3)
def ch9(s):   # Generations: what runs in the blood, read off one rung at a time
    r = s.r; s.cam(0, 13, 13, (.0, 0, 6), 640, (W * .80, H * .40), (4.4, 8.6)); L = 5.6; n = 1500; t = np.linspace(-L / 2, L / 2, n); w = 2.35; h = .98
    for ph in (0, 2.35):
        a = t * w + ph; C = np.stack([t, h * np.cos(a), h * np.sin(a)], 1); f = (C @ s.M.T)[:, 2]
        for g in np.linspace(-.085, .085, 9): s.path(C + np.stack([g * np.ones(n), g * .25 * np.sin(a), 0 * a], 1), (np.clip(.62 + .55 * f / h, .10, 1.3) * (.42 if abs(g) < .08 else 1.1)))
        for k in range(9): th = r.uniform(0, 6.28, 900); u = r.uniform(-L / 2, L / 2, 900); q = u * w + ph; s.pts(np.stack([u + .10 * np.cos(th), (h + .06 * np.sin(th)) * np.cos(q), (h + .06 * np.sin(th)) * np.sin(q)], 1), .3)
    for i, u in enumerate(np.arange(-L / 2, L / 2, .135)):
        a, b = u * w, u * w + 2.35; A, B = np.array([u, h * math.cos(a), h * math.sin(a)]), np.array([u, h * math.cos(b), h * math.sin(b)]); m = A + (B - A) * r.uniform(.40, .60); hot = i in (18, 19, 25); f = float(np.clip(.7 + .4 * ((A + B) / 2 @ s.M.T)[2], .2, 1.2))
        for g in (-.014, .0, .014): s.seg([A + (g, 0, 0)], [m + (g, 0, 0)], (2.2 if hot else .85) * f); s.seg([m + (B - A) * .03 + (g, 0, 0)], [B + (g, 0, 0)], (2.2 if hot else .42) * f)
        if hot: p = s.pr([m])[0][0]; s.ring(p, 8, 1., 1, n=30)
    p = s.pr([[-L / 2 + 18.5 * .135, 0, 0]])[0][0]; s.lock(p, 58, .8)
def ch10(s):   # Dark Reign: the dome over Washington, and the shadow already across half of it
    r = s.r; s.cam(-24, 4, 0, (0, -1.18, 9), 860, (W * .745, H * .47), None); a = np.linspace(0, 2 * math.pi, 400)
    dome = [(1.30, .0), (1.30, .16), (1.18, .18), (1.18, .92), (1.27, .95), (1.27, 1.04), (1.02, 1.06), (1.02, 1.50), (1.10, 1.53), (1.10, 1.60)] + [(1.0 * math.cos(q) ** .92 + .02, 1.62 + 1.12 * math.sin(q)) for q in np.linspace(0, 1.36, 22)] + [(.23, 2.74), (.23, 3.02), (.27, 3.04), (.16, 3.10), (.05, 3.24)]; D = np.array(dome); sh = lambda P: np.clip(1.02 - 1.05 / (1 + np.exp(-((P @ s.M.T)[:, 0] + .10 * np.sin(P[:, 1] * 9)) * 5.5)), .05, 1)
    ys = np.linspace(0, 3.24, 250); rs = np.interp(ys, D[:, 1] + np.arange(len(D)) * 1e-6, D[:, 0])
    for y, q in zip(ys, rs): P = np.stack([q * np.cos(a), np.full(400, y), q * np.sin(a)], 1); f = (P @ s.M.T)[:, 2] / max(q, .01); s.path(P, np.where(f > -.02, .16 + .30 * (1 - np.clip(f, 0, 1)) ** 2, 0) * sh(P))
    for q, y in D: P = np.stack([q * np.cos(a), np.full(400, y), q * np.sin(a)], 1); f = (P @ s.M.T)[:, 2]; s.path(P, np.where(f > -.02, .8, .0) * sh(P))
    def up(n, lo, hi, k, off=0):
        for i in range(n):
            t = (i + off) * 2 * math.pi / n; y = np.linspace(lo, hi, 40); q = np.interp(y, D[:, 1] + np.arange(len(D)) * 1e-6, D[:, 0]) + .012; P = np.stack([q * math.cos(t), y, q * math.sin(t)], 1)
            if (P @ s.M.T)[0, 2] > -.02: s.path(P, k * sh(P))
    up(72, .19, .91, .85); up(72, .19, .91, .6, .22); up(36, 1.07, 1.49, 1.0); up(36, 1.07, 1.49, .5, .4); up(36, 1.62, 2.72, .75); up(12, 2.75, 3.01, 1.1)
    A = np.array([(0, -.1, 5.4, 1.5, .0), (0, .55, 1.6, 1.2, 0)]); 
    for x0, x1, z0, dz in ((-6.4, 6.4, 1.1, 0), (-1.7, 1.7, 1.75, 0)):   # the wings and their columns
        s.shut([(x0, -1, z0), (x1, -1, z0), (x1, 0, z0), (x0, 0, z0)], .0)
        if x1 < 2: s.shut([(-1.7, 0, z0), (1.7, 0, z0), (0, .42, z0)], .0)
        for y, k in ((-1.0, 1.), (-.86, .6), (-.22, .7), (-.12, 1.), (0, .9)): P = np.stack([np.linspace(x0, x1, 200), np.full(200, y), np.full(200, z0)], 1); s.path(P, k * sh(P))
        for x in np.arange(x0, x1 + .01, .17): P = np.stack([np.full(12, x), np.linspace(-.86, -.22, 12), np.full(12, z0)], 1); s.path(P, .7 * sh(P)); s.path(P + (.035, 0, 0), .4 * sh(P))
    P = np.array([(-1.7, 0, 1.75), (0, .42, 1.75), (1.7, 0, 1.75)]); u = np.linspace(0, 1, 60)[:, None]; [s.path(p + (q - p) * u, 1. * sh(p + (q - p) * u)) for p, q in zip(P, P[1:])]
    n = 5200; x = W * .745 + 26 + np.abs(r.normal(0, 1, n)) ** 1.2 * 150; y = r.uniform(0, H, n); s.splat(np.stack([x, y], 1), .30 * np.exp(-(x - W * .745) / 260))
def ch11(s):   # Secret Wars: the seat at the end of everything
    r = s.r; s.cam(-27, 6, 0, (0, -2.02, 9), 830, (W * .735, H * .50), None); c = s.pr([(0, 2.55, -.8)])[0][0]
    for i in range(620): a = r.uniform(0, 2 * math.pi); q0 = 128 + abs(r.normal(0, 40)); q1 = q0 + r.gamma(1.4, 70); u = np.array((math.cos(a), math.sin(a))); s.seg2([c + u * q0], [c + u * q1], .50 * math.exp(-(q0 - 128) / 60))
    for q, k in ((128, 1.6), (121, .6), (150, .35)): s.ring(c, q, k)
    def slab(P, k=1., lines=0, sh=.16):
        P = np.array(P, float); s.shut(P); s.path(P, k, 0, True)
        for v in np.linspace(0, 1, lines + 2)[1:-1]: s.seg([P[0] + (P[3] - P[0]) * v], [P[1] + (P[2] - P[1]) * v], sh)
    def block(x, y, z, w, h, d, k=1., n=0): x0, x1, z0, z1 = x - w / 2, x + w / 2, z - d / 2, z + d / 2; slab([(x0, y + h, z0), (x1, y + h, z0), (x1, y + h, z1), (x0, y + h, z1)], k); slab([(x0, y, z0), (x0, y, z1), (x0, y + h, z1), (x0, y + h, z0)], k * .8, n, .30) if (s.M @ (-1, 0, 0))[2] > 0 else slab([(x1, y, z0), (x1, y, z1), (x1, y + h, z1), (x1, y + h, z0)], k * .8, n, .30); slab([(x0, y, z1), (x1, y, z1), (x1, y + h, z1), (x0, y + h, z1)], k, n, .14)
    arch = lambda w, y0, y1, z, n=26: np.array([(-w, y0, z)] + [(-w * math.cos(q) ** .8, y1 - (1 - math.sin(q)) * (y1 - y0) * .46, z) for q in np.linspace(0, math.pi / 2, n)] + [(w * math.cos(q) ** .8, y1 - (1 - math.sin(q)) * (y1 - y0) * .46, z) for q in np.linspace(math.pi / 2, 0, n)] + [(w, y0, z)])
    for sx in (-1, 1): block(sx * 1.02, .65, -.42, .30, 2.55, .30, .8, 30); P = np.array([(sx * 1.02 - .15, 3.2, -.27), (sx * 1.02 + .15, 3.2, -.27), (sx * 1.02, 3.85, -.42)]); s.shut(P); s.path(P, 1., 0, True)
    A, B = arch(.80, .65, 4.15, -.25), arch(.80, .65, 4.15, -.55); s.shut(B); s.path(B, .7); s.seg(A[::3], B[::3], .5); s.shut(A); s.path(A, 1.7)
    for q, k in ((.68, .8), (.62, .4)): s.path(arch(q, .65, .65 + 3.5 * (q / .80) ** .55, -.25), k)
    for y in np.arange(.75, 3.75, .05): w = .60 * (1 if y < 2.3 else max(0, 1 - ((y - 2.3) / 1.35) ** 1.7)); s.seg([(-w, y, -.25)], [(w, y, -.25)], .24)
    for x in (-.36, 0, .36): s.seg([(x, 1.2, -.25)], [(x, 3.55 if x == 0 else 2.75, -.25)], 1.1)
    for i in range(5): block(0, -.65 + i * .26, .55 - i * .02, 5.2 - i * .72, .26, 3.9 - i * .52, .85, 5)
    block(.60, .65, .28, .22, .80, 1.02, 1., 12); block(.60, 1.45, .30, .30, .09, 1.14, 1.2); block(0, .65, .30, .98, .50, .96, 1., 8); block(-.60, .65, .28, .22, .80, 1.02, 1., 12); block(-.60, 1.45, .30, .30, .09, 1.14, 1.2)
def beyond(s):   # Beyond the MCU: a signal from outside, line under line
    r = s.r; x = np.linspace(0, 1, 420); top = np.full(W + 2, 1e9); rows = 38; ctr = .70
    for i in reversed(range(rows)):
        yb = 62 + i * 10.1; e = np.exp(-((x - ctr) / .115) ** 2); g = sum(np.exp(-((x - ctr - r.normal(0, .085)) / r.uniform(.008, .03)) ** 2) * r.gamma(1.5, .5) for _ in range(11)); y = yb - e * np.tanh(g * .55) * (34 + 92 * (i / rows) ** .8) - np.convolve(r.normal(0, 1, 420), np.ones(5) / 5, 'same') * 2.; X = x * W; yy = np.interp(np.arange(W + 2), X, y); vis = yy < top - .3; top = np.minimum(top, yy); hgt = np.clip((yb - y) / 90, 0, 1.6); k = np.where(np.interp(X, np.arange(W + 2), vis.astype(float)) > .5, .55 + 1.7 * hgt, 0); P = np.stack([X, y], 1); fade = np.clip(1.25 - np.abs(x - ctr) / .34, .16, 1); s.seg2(P[:-1], P[1:], (k * fade)[:-1])
def spider(s):   # The Spider-Verse: caught, and out of register
    r = s.r; c0 = np.array((W * .74, H * .46)); n = 15; an = np.radians(np.arange(n) * 24 + r.normal(0, 4, n)); 
    for ch, off, k in ((0, (0, 0), 1.0), (1, (5, -3), .16)):
        c = c0 + off
        for a in an: s.seg2([c], [c + np.array((math.cos(a), math.sin(a))) * 1100], 1.05 * k, ch)
        for i in range(17):
            q = 13 * 1.235 ** i + 5; t = np.linspace(0, 1, 16)
            for j in range(n):
                a, b = an[j], an[(j + 1) % n] + (2 * math.pi if j == n - 1 else 0); jit = 1 + .05 * math.sin(i * 2.3 + j * 1.7); A, B = np.array((math.cos(a), math.sin(a))) * q * jit, np.array((math.cos(b), math.sin(b))) * q * (1 + .05 * math.sin(i * 2.3 + (j + 1) % n * 1.7)); M = (A + B) / 2 * .80; P = c + ((1 - t)[:, None] ** 2 * A + 2 * ((1 - t) * t)[:, None] * M + t[:, None] ** 2 * B); s.seg2(P[:-1], P[1:], .85 * k, ch)
                if ch == 0: s.splat(np.array([c + A]), 3.)
    for y in (96, 208, 300): w = int(r.integers(10, 24)); d = int(r.integers(14, 34)); s.B[:, y * Z:(y + w) * Z] = np.roll(s.B[:, y * Z:(y + w) * Z], d, 2)
def fox(s):   # The FoX-Men: the round door, and who's behind it
    r = s.r; s.cam(-27, 7, 0, (0, 0, 6), 960, (W * .745, H * .45), (4, 9)); a = np.linspace(0, 2 * math.pi, 300)
    n = 5200; q = np.sqrt(r.random(n)) * .98; t = r.random(n) * 2 * math.pi; P = np.stack([q * np.cos(t), q * np.sin(t)], 1); d1, d2 = np.abs(P @ (.7071, .7071)), np.abs(P @ (.7071, -.7071)); P = P[(d1 > .15) & (d2 > .15)]; z = -r.random(len(P)) * 3.; s.pts(np.c_[P, z], r.gamma(1.2, 5., len(P)), 0, .7)
    m = np.zeros((H * Z, W * Z), np.uint8); cv2.fillPoly(m, [np.round(s.pr(np.c_[1.0 * np.cos(a), 1.0 * np.sin(a), np.full(300, .1)])[0] * Z).astype(np.int32)], 1); s.B *= m
    for g in (1, -1): u, v = np.array((.7071, .7071 * g)), np.array((-.7071 * g, .7071)); s.shut([(*(u * e + v * f), .18) for e, f in ((-1.02, -.15), (1.02, -.15), (1.02, .15), (-1.02, .15))], .0)
    for q, z, k in ((1.13, .18, 2.2), (1.02, .18, 1.8), (.99, .10, 1.), (1.13, -.22, .5), (1.24, -.22, .8), (1.24, .05, 1.5), (1.36, .05, .9)): s.path(np.stack([q * np.cos(a), q * np.sin(a), np.full(300, z)], 1), k)
    for t in np.radians(np.arange(0, 360, 6)): c, d = math.cos(t), math.sin(t); s.seg([(1.02 * c, 1.02 * d, .18), (1.13 * c, 1.13 * d, .18), (1.24 * c, 1.24 * d, .05)], [(1.13 * c, 1.13 * d, .18), (1.24 * c, 1.24 * d, -.22), (1.36 * c, 1.36 * d, .05)], .5)
    w = .15; X = []
    for z, k in ((.18, 1.7), (.02, .6)):
        for sg in (1, -1):
            u, v = np.array((math.cos(sg * math.pi / 4), math.sin(sg * math.pi / 4))), np.array((-math.sin(sg * math.pi / 4), math.cos(sg * math.pi / 4)))
            for e in (-w, w):
                for lo, hi in ((-1.01, -w), (w, 1.01)): A, B = u * lo + v * e, u * hi + v * e; s.seg([(*A, z)], [(*B, z)], k)
            if z == .18:
                for e in np.linspace(-w, w, 11)[1:-1]: s.seg([(*(u * -1.01 + v * e), z)], [(*(u * 1.01 + v * e), z)], .6)
    p = s.pr([(0, 0, .2)])[0][0]; s.ring(p, 13, 1.1, 1); s.lock(p, 34, .9)
def pruned(s):   # Pruned Timelines: there was a beat, and then there wasn't
    r = s.r
    for x in range(0, W + 1, 28): s.seg2([(x, 0)], [(x, H)], .10 if x % 140 else .22)
    for y in range(1, H + 1, 28): s.seg2([(0, y)], [(W, y)], .10 if (y - 1) % 140 else .22)
    x = np.linspace(0, W * .955, 4200); y = np.zeros_like(x); beats = [(W * .30, .7), (W * .435, .95), (W * .555, 1.25), (W * .655, 1.7)]
    for b, k in beats:
        for d, h, w in ((-34, 9, 9), (-9, -10, 3.4), (0, 128, 4.2), (9, -36, 3.8), (38, 17, 13)): y += h * k * .66 * np.exp(-((x - b - d) / w) ** 2)
    yb = H * .46; P = np.stack([x, yb - y + r.normal(0, .25, len(x))], 1); k = .30 + 1.3 * np.clip((x - W * .20) / (W * .75), 0, 1) ** 1.3; [s.seg2(P[:-1] + (0, g), P[1:] + (0, g), k[:-1]) for g in (-.7, 0, .7)]; e = P[-1]; s.splat(e + r.normal(0, 1, (500, 2)) * 2.4, 1.4); s.ring(e, 13, 1., 1)
def incursion(s):   # Incursions: the city, and the other one coming down on it
    r = s.r; hz = H * .50; vx = W * .70
    for up in (0, 1):
        q = Screen(5 + up * 4); q.cam(-24, 0, 0, (0, -2.15, 9.5), 720, (vx + 45, hz), (6.5, 34)); A = city(s, r, (-34, 24), (-30, 9), lambda i, j: abs(i) > 0, .80); A = A[(A @ np.array([math.sin(R(24)), math.cos(R(24)), 0, 0, 0])) < 4.6]; q.front(A); a, b = boxes(A); q.seg(a, b, .62); lit(q, A, r, .5); B = q.B[:, ::-1] if up else q.B
        s.B += B * (.85 if up else 1.)
    n = 16000; x = r.normal(0, 1, n) * 250; s.splat(np.stack([vx + x, hz + r.normal(0, 1, n) * (1.5 + 9 * np.exp(-np.abs(x) / 110))], 1), .85); s.ring((vx, hz), 64, 1., 1, dash=(22, 8))
    for i in range(60): x = vx + r.normal(0, 190); h = 26 * math.exp(-abs(x - vx) / 160) + 4; s.seg2([(x, hz - h * r.random() * 2)], [(x, hz + h * r.random() * 2)], .5)
ALL = {k: v for k, v in globals().items() if re.match(r'(ch\d+|beyond|spider|fox|pruned|incursion)$', k)}
SET = {}
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True)
    for i in sys.argv[2:] or ALL: s = Screen(sum(map(ord, i)) % 97); kw = ALL[i](s) or {}; s.out(f'{sys.argv[1]}/{i}.png', **kw); print(i, end=' ', flush=True)
