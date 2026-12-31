# A head that's really modelled, not drawn on: solids melted into one another, met by a ray for every point of the glass, so its light, its edges and the slices through it are the ones a real thing would have (owner, 31 December 2026, of the Watcher's: "like a 3d was forced in 2d").
import numpy as np, cv2, math
from bench import INF, LIGHT, R
from screens import W, H, Z
ln = lambda *v: np.sqrt(sum(a * a for a in v))
def mn(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)   # two solids melted together over k
def mx(a, b, k): return -mn(-a, -b, k)
def ell(x, y, z, c, r): x, y, z = (x - c[0]) / r[0], (y - c[1]) / r[1], (z - c[2]) / r[2]; a = ln(x, y, z); g = ln(x / r[0], y / r[1], z / r[2]); return a * (a - 1) / (g + 1e-6)
def cap(x, y, z, a, b, r0, r1): d = np.subtract(b, a); t = np.clip(((x - a[0]) * d[0] + (y - a[1]) * d[1] + (z - a[2]) * d[2]) / (d @ d), 0, 1); return ln(x - a[0] - t * d[0], y - a[1] - t * d[1], z - a[2] - t * d[2]) - (r0 + (r1 - r0) * t)
def face(x, y, z):   # crown to chin is two; nose toward +z
    a = np.sqrt(x * x + .0009)
    d = ell(x, y, z, (0, .52, -.13), (.655, .84, .80)); d = mn(d, ell(x, y, z, (0, -.22, .10), (.50, .66, .55)), .22)   # the great skull, and the face hung from it
    d = mn(d, cap(a, y, z, (.42, -.42, -.02), (.12, -.84, .40), .15, .14), .16); d = mn(d, ell(x, y, z, (0, -.84, .46), (.17, .13, .13)), .12)   # the jaw, the chin
    d = mx(d, -ell(a, y, z, (.235, -.055, .70), (.160, .085, .19)), .06)   # where the eyes sit
    d = mn(d, cap(a, y, z, (.08, .045, .665), (.40, .135, .455), .070, .050), .09); d = mn(d, ell(a, y, z, (.345, -.235, .43), (.155, .085, .14)), .12)   # the brow, drawn down; the cheekbones
    d = mx(d, -ell(a, y, z, (.40, -.50, .47), (.11, .20, .13)), .14)   # hollow under them
    d = mn(d, cap(x, y, z, (0, .04, .63), (0, -.29, .815), .052, .075), .06); d = mn(d, ell(a, y, z, (.082, -.315, .715), (.062, .05, .075)), .04)   # the nose
    m = -.545 - .9 * a * a; d = mn(d, ell(x, y - (m + .035) * 1., z, (0, 0, .56), (.215, .045, .11)), .05); d = mn(d, ell(x, y - (m - .055), z, (0, 0, .555), (.165, .05, .11)), .05); d = mx(d, -(np.maximum(ln((y - m) * 1.0, np.maximum(np.abs(z - .66) - .10, 0)) - .012, a - .215)), .025)   # a mouth that has never once smiled
    d = mn(d, ell(a, y, z, (.655, -.05, -.10), (.055, .20, .13)), .05)   # ears
    d = mx(d, -ell(a, y, z, (.715, -.03, -.05), (.05, .12, .07)), .03)
    return mn(d, cap(x, y, z, (0, -.70, -.16), (0, -1.50, -.26), .36, .42), .12)
def eyes(x, y, z):   # what's lit is only the slit the lids leave
    a = np.abs(x); u = (a - .225) / .125; hi = -.030 + .030 * u - .040 * u * u; lo = -.082 + .012 * u + .045 * u * u; return np.maximum(np.maximum(y - hi, lo - y), np.maximum(np.abs(a - .225) - .125, .40 - z))
def robe(x, y, z):   # the weight of the cloak on his shoulders: it falls from the neck, and is drawn across twice under the chin
    zz = z + .24; d = ell(x, y, z, (0, -2.10, -.26), (1.52, .92, .74)); d = mn(d, cap(x, y, z, (-.62, -1.62, -.26), (.62, -1.62, -.26), .30, .30), .30); f = np.arctan2(x, zz); q = np.sqrt(x ** 2 + (zz / .84) ** 2)
    for yy, rr, th, dip in ((-1.16, .54, .085, .20), (-1.26, .76, .075, .40), (-1.40, .98, .060, .52)): d = mn(d, (ln((q - rr) * .8, (y - yy + dip * np.clip(np.cos(f), -.15, 1)) * .95) - th) * .8, .06)
    d = d + .016 * np.sin(f * 15 + 1.2 * np.sin(q * 4)) * np.clip((q - 1.0) / .3, 0, 1); return np.maximum(d * .85, -2.08 - y)
def collar(x, y, z):   # one sheet stood up behind him, drawn to a point at each side and a lower one in front of it
    zz = z + .22; f = np.abs(np.arctan2(x, -zz)); q = ln(x / 1.08, zz / .92); top = np.interp(f, np.radians((0, 22, 50, 66, 78, 97, 112, 128)), (.06, .10, .50, 1.12, .22, .40, -.62, -1.24)); r = .60 + .74 * np.clip((y + 1.35) / 2.3, 0, 1.2) ** 1.05
    return np.maximum(np.maximum(np.abs(q - r) - .026, (y - top) * .40), np.maximum(-1.5 - y, (f - math.radians(128)) * .6)) * .75
PARTS = (face, robe, collar)
def bust(b, z0, q=.86, y0=.42, gap=.062, lit=1.):   # him, at z0 on the line
    s = b.s
    if b.dry is not None: b.dry.append(np.array([(x * q, (y + y0) * q, z * q + z0) for x, y, z in ((-1.4, -2.08, -.26), (1.4, -2.08, -.26), (0, -2.08, .5), (0, 1.36, -.13), (-1.2, 1.0, -.6), (1.2, 1.0, -.6), (-.62, 1.0, -.13), (0, -1.5, -.95))])); return
    C = np.array([(x * q, (y + y0) * q, z * q + z0) for x in (-1.6, 1.6) for y in (-2.1, 1.45) for z in (-1.2, .95)]); p, dd = s.pr(C); x0, y0_ = np.maximum(np.floor(p.min(0) * Z).astype(int), 0); x1, y1 = np.minimum(np.ceil(p.max(0) * Z).astype(int), (W * Z, H * Z)); K = 2
    u = ((np.arange((x1 - x0) * K) + .5) / K / Z + x0 / Z - s.c[0]) / s.f; v = (s.c[1] - (np.arange((y1 - y0_) * K) + .5) / K / Z - y0_ / Z) / s.f; U, V = np.meshgrid(u, v); sh = U.shape; U, V = U.ravel(), V.ravel(); dn = np.sqrt(U * U + V * V + 1)
    ro = np.array((-s.o[0], -s.o[1], s.o[2])) @ s.M; rd = np.stack([U, V, -np.ones_like(U)], 1) @ s.M; ro = (ro - (0, y0 * q, z0)) / q; rd = rd / q; t = np.full(len(U), dd.min()); far = dd.max(); live = np.arange(len(U)); hit = np.zeros(len(U), bool); F = lambda P: np.minimum.reduce([f(*P.T) for f in PARTS])
    for _ in range(90):
        P = ro + rd[live] * t[live, None]; d = F(P); t[live] += d * q * .85 / dn[live]; h = d < .0016; hit[live[h]] = True; live = live[~h & (t[live] < far)]
        if not len(live): break
    I = np.where(hit)[0]; P = ro + rd[I] * t[I, None]; e = .006; N = np.stack([F(P + np.eye(3)[k] * e) - F(P - np.eye(3)[k] * e) for k in range(3)], 1); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; vw = -(rd[I] / np.linalg.norm(rd[I], axis=1)[:, None]); nv = np.clip((N * vw).sum(1), 0, 1); w = np.argmin([f(*P.T) for f in PARTS], 0)
    L1 = np.array((-.62, .55, .56)); L1 /= np.linalg.norm(L1); L2 = np.array((.95, .15, -.35)); L2 /= np.linalg.norm(L2); oc = np.clip(np.min([F(P + N * r) / r for r in (.07, .16, .30)], 0) * .5 + .5, 0, 1) ** 1.5; g = (.05 + .95 * np.clip(N @ L1, 0, 1) ** 1.25 + .34 * np.clip(N @ L2, 0, 1) ** 2) * oc; g = np.where(w == 2, g * .55, g)
    im = lambda a, z=0.: (lambda M: (M.__setitem__(I, a), M.reshape(sh))[1])(np.full(len(U), z, np.float32)); T = im(t[I], 1e4); Y = im(P[:, 1], np.nan); G = im(g); E = im(nv, 1.); B_ = im(w, -1)
    gy = np.hypot(np.gradient(Y, axis=0), np.gradient(Y, axis=1)); fr = np.abs((Y / gap) % 1 - .5) * gap / (gy + 1e-9); sl = np.nan_to_num(np.clip(1.15 - fr, 0, 1) * np.clip(gap / (gy * 5), .0, 1))   # the slices they've taken through him
    dl = lambda a, n=3: cv2.dilate(a, np.ones((n, n), np.uint8)) - cv2.erode(a, np.ones((n, n), np.uint8)); T6 = np.minimum(T, far + .5).astype(np.float32); ed = (dl(T6) > .11 * q) | (dl(B_.astype(np.float32)) > 0); lap = np.abs(cv2.Laplacian(cv2.GaussianBlur(np.nan_to_num(im(N[:, 1]) ), (0, 0), 1.2), cv2.CV_32F, ksize=3)); rim = np.clip(1 - E / .30, 0, 1) ** 1.5 * (T < 9e3)
    k = lambda a: cv2.resize(a.astype(np.float32), (x1 - x0, y1 - y0_), interpolation=cv2.INTER_AREA); D = b.D[y0_:y1, x0:x1]; Tm = cv2.erode(T.astype(np.float32), np.ones((K, K), np.uint8))[::K, ::K]; ok = (k((T < 9e3) * 1.) > .3) & (Tm < D); D[ok] = Tm[ok]
    ey = np.zeros(len(I)); ed_ = eyes(*P.T); ey = np.clip(.5 - ed_ / .012, 0, 1) * (w == 0); EY = im(ey)
    b.pix = (slice(y0_, y1), slice(x0, x1), ok, k(G) * lit, k(sl * (.30 + 1.25 * G)), k(cv2.dilate(ed.astype(np.float32), np.ones((2, 2), np.uint8))), k(rim), k(EY), D.copy())
def glow(b, fill=.30, slices=1.15, edge=1.7, rim=.35):   # onto the glass, once the depth of everything else is known
    ys, xs, ok, G, sl, ed, rm, ey, D = b.pix; ok = ok & (b.D[ys, xs] >= D - 1e-4); b.s.B[0][ys, xs] += ok * (G * fill * (1 - .35 * np.clip(sl, 0, 1)) + sl * slices * .5 + ed * edge * .5 + rm * rim * .5); b.s.B[1][ys, xs] += ok * ey * 1.2
