# HYDRA's bench: a thing off someone they're afraid of, taken apart and laid out to be looked at (owner, 31 December 2026, of Iron Man's: "What I do like ... is the Iron Man core being taken apart as though Hydra is examining it ...
# Maybe it's all of the emblems are used and they're taken apart and examined"). No words. Everything here is a real solid with a real depth picture behind it, so what's in front hides what's behind and every piece comes away clean.
import math, numpy as np, cv2
from people import *
MK = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'marks.json')))
INF = 1e9; LIGHT = np.array((-.45, .62, .64)); LIGHT = LIGHT / np.linalg.norm(LIGHT)
def turnm(rx=0, ry=0, rz=0):
    a, b, c = R(rx), R(ry), R(rz); X = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]); Y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]]); Q = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]]); return Q @ Y @ X
def at(x=0, y=0, z=0, rx=0, ry=0, rz=0, q=1.): M = turnm(rx, ry, rz) * q; return lambda P: np.asarray(P, float) @ M.T + (x, y, z)
def mark(k, q, mid=(32, 32), which=None): return [(np.array(p, float) - mid) * (q, -q) for i, p in enumerate(MK[k]) if which is None or i in which]
def circ(r, n=160, c=(0, 0), a0=0, a1=360): t = np.radians(np.linspace(a0, a1, n, endpoint=abs(a1 - a0) < 360)); return np.stack([c[0] + r * np.cos(t), c[1] + r * np.sin(t)], 1)
def area(p): x, y = np.asarray(p).T; return .5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
def dense(p, d=.05, shut=True):   # more points along it, corners kept
    p = np.asarray(p, float); q = np.vstack([p, p[:1]]) if shut else p; o = []
    for a, b in zip(q, q[1:]): n = max(1, int(np.linalg.norm(b - a) / d)); o.append(a + (b - a) * np.arange(n)[:, None] / n)
    return np.vstack(o + ([] if shut else [q[-1:]]))
def grow(polys, e, res=220):   # the same outline drawn in (e<0) or out by e
    A = np.vstack(polys); lo, hi = A.min(0) - abs(e) - .05, A.max(0) + abs(e) + .05; m = np.zeros(np.ceil((hi - lo) * res).astype(int)[::-1] + 1, np.uint8); cv2.fillPoly(m, [np.round((p - lo) * res).astype(np.int32) for p in polys], 255); k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(abs(e) * res) * 2 + 1,) * 2); m = (cv2.erode if e < 0 else cv2.dilate)(m, k)
    return [cv2.approxPolyDP(c, 1.2, True)[:, 0] / res + lo for c in cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0] if len(c) > 12]
class Bench:
    def __init__(b, s): b.s = s; b.D = np.full((H * Z, W * Z), INF, np.float32); b.S = np.zeros((H * Z, W * Z), np.float32); b.S1 = np.zeros((H * Z, W * Z), np.float32); b.L = []; b.eps = .012; b.dry = None
    def face(b, polys, shade=.10, n=None, pale=0.):   # a flat piece, holes and all, into the depth picture
        s = b.s
        if b.dry is not None: b.dry.append(np.vstack(polys)); return
        Q = [np.asarray(p, float) @ s.M.T + s.o * (1, 1, 0) for p in polys]; d = [s.o[2] - q[:, 2] for q in Q]
        if min(e.min() for e in d) < s.near: return
        p = [np.stack([s.c[0] + q[:, 0] * s.f / e, s.c[1] - q[:, 1] * s.f / e], 1) * Z - .5 for q, e in zip(Q, d)]; A = np.vstack(p); x0, y0 = np.maximum(np.floor(A.min(0)).astype(int) - 1, 0); x1, y1 = np.minimum(np.ceil(A.max(0)).astype(int) + 2, (W * Z, H * Z))
        if x1 <= x0 or y1 <= y0: return
        m = np.zeros((y1 - y0, x1 - x0), np.uint8); cv2.fillPoly(m, [np.round((q - (x0, y0)) * 16).astype(np.int32) for q in p], 1, cv2.LINE_8, 4); X = np.vstack([np.stack([q[:, 0], q[:, 1], -e], 1) for q, e in zip(Q[:1], d[:1])]); nn = np.zeros(3); Y = np.roll(X, -1, 0); nn[0] = np.sum((X[:, 1] - Y[:, 1]) * (X[:, 2] + Y[:, 2])); nn[1] = np.sum((X[:, 2] - Y[:, 2]) * (X[:, 0] + Y[:, 0])); nn[2] = np.sum((X[:, 0] - Y[:, 0]) * (X[:, 1] + Y[:, 1])); L = np.linalg.norm(nn)
        if L < 1e-12: return
        nn /= L; c = X.mean(0) @ nn; u = (np.arange(x0, x1) + .5) / Z - s.c[0]; v = s.c[1] - (np.arange(y0, y1) + .5) / Z; den = nn[0] * u[None] / s.f + nn[1] * v[:, None] / s.f - nn[2]
        with np.errstate(divide='ignore', invalid='ignore'): z = c / den
        lo, hi = min(e.min() for e in d), max(e.max() for e in d); z = np.clip(np.nan_to_num(z, nan=INF), lo, hi); D = b.D[y0:y1, x0:x1]; ok = (m > 0) & (z < D); D[ok] = z[ok]; f = nn if nn @ (X.mean(0)) < 0 else -nn; f = f * (1, 1, 1); g = shade * (.25 + .95 * max(0., float(f @ LIGHT))); b.S[y0:y1, x0:x1][ok] = g; b.S1[y0:y1, x0:x1][ok] = pale * g
    def line(b, A, B, k=1., ch=0, dash=None, wd=0.): A, B = np.atleast_2d(np.asarray(A, float)), np.atleast_2d(np.asarray(B, float)); b.L.append((A, B, np.broadcast_to(np.asarray(k, float), (len(A),)), ch, dash, wd))
    def path(b, P, k=1., ch=0, shut=False, dash=None, wd=0.): P = np.asarray(P, float); Q = np.vstack([P, P[:1]]) if shut else P; b.line(Q[:-1], Q[1:], np.asarray(k)[:len(Q) - 1] if np.ndim(k) else k, ch, dash, wd)
    def view(b, C): e = b.s.M.T @ np.array((-b.s.o[0], -b.s.o[1], b.s.o[2])); return e - C
    def slab(b, polys, z0, z1, T=at(), k=1.5, wd=.6, hatch=(.055, .32, 0), shade=.12, rule=.09, kr=.34, back=.75, curved=False, face=True, pale=0., ch=0):   # a flat shape with thickness: both faces, its walls, and every edge it really has
        F = lambda P, z: T(np.column_stack([P, np.full(len(P), z)])); polys = [np.asarray(p, float) for p in polys]
        polys = [p[np.r_[True, np.linalg.norm(np.diff(p, axis=0), axis=1) > 1e-6]] for p in polys]; polys = [p[:-1] if np.linalg.norm(p[0] - p[-1]) < 1e-6 else p for p in polys]
        b.face([F(p, z1) for p in polys], shade, pale=pale); b.face([F(p, z0) for p in polys], shade, pale=pale)
        for p in polys:
            A0, A1 = F(p, z0), F(p, z1); n = len(p); nx = (np.arange(n) + 1) % n; [b.face([np.array((A0[i], A0[nx[i]], A1[nx[i]], A1[i]))], shade * .9, pale=pale) for i in range(n)]
            b.path(A1, k, ch, True, None, wd); b.path(A0, k * back, ch, True, None, wd * .5); e = p[nx] - p; e /= np.linalg.norm(e, axis=1)[:, None] + 1e-12; pr = (np.arange(n) - 1) % n; tn = np.abs(np.arctan2(e[pr, 0] * e[:, 1] - e[pr, 1] * e[:, 0], np.sum(e[pr] * e, 1)))
            wn = np.cross(A0[nx] - A0, A1 - A0); fc = np.sum(wn * b.view(A0), 1) > 0; sil = fc != fc[pr]; c = tn > .42; b.line(A0[c], A1[c], k * .9, ch, None, wd * .6); q = sil & ~c; b.line(A0[q], A1[q], k * .9, ch, None, wd * .4)
            if rule: r = dense(p, rule); b.line(F(r, z0), F(r, z1), kr, ch)
        if hatch and face:
            g, kh, an = hatch; a = R(an); M = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]); P = [p @ M.T for p in polys]; ys = np.vstack(P)[:, 1]; U, V = [], []
            for y in np.arange(ys.min() + g / 2, ys.max(), g):
                x = []
                for p in P: q = np.roll(p, -1, 0); h = (p[:, 1] > y) != (q[:, 1] > y); x += list(p[h, 0] + (y - p[h, 1]) * (q[h, 0] - p[h, 0]) / (q[h, 1] - p[h, 1]))
                x = sorted(x)
                for i in range(0, len(x) - 1, 2): U.append((x[i], y)); V.append((x[i + 1], y))
            if U: U, V = np.array(U) @ M, np.array(V) @ M; b.line(F(U, z1 + .002), F(V, z1 + .002), kh, ch)
    def mesh(b, G, shade=.12, wrap=False, pale=0.):   # a curved skin, from a grid of points
        G = np.asarray(G, float); n, m = G.shape[:2]
        for i in range(n - 1):
            for j in range(m if wrap else m - 1): p, q, r, t = G[i, j], G[i, (j + 1) % m], G[i + 1, (j + 1) % m], G[i + 1, j]; b.face([np.array((p, q, r))], shade, pale=pale); b.face([np.array((p, r, t))], shade, pale=pale)
    def lathe(b, D, T=at(), k=1.4, wd=.5, rings=(), kr=.3, longs=0, kl=.3, n=84, shade=.12, rims=None, pale=0., ch=0, sil=True):   # turned on a wheel round z: D = [(radius, z)...]; every one of those is an edge unless told
        D = np.array(D, float); a = np.linspace(0, TAU, n, endpoint=False); C = np.stack([np.cos(a), np.sin(a)], 1); O = lambda q, z: T(np.column_stack([C * q, np.full(n, z)])); G = np.array([O(q, z) for q, z in D]); b.mesh(G, shade, True, pale)
        for i, (q, z) in enumerate(D):
            if q > 1e-4 and (rims is None or i in rims): b.path(O(q, z), k, ch, True, None, wd)
        for q, z in rings: b.path(O(q, z), kr, ch, True)
        for i in range(len(D) - 1 if sil else 0):   # where it turns away from us
            p, q = G[i], G[i + 1]; j = (np.arange(n) + 1) % n; N = np.cross(p[j] - p + q[j] - q, q - p); f = np.sum(N * b.view((p + q) / 2), 1) > 0; w = f != np.roll(f, 1); b.line(p[w], q[w], k, ch, None, wd * .6)
        if longs: j = np.linspace(0, n, longs, endpoint=False).astype(int); [b.line(G[i][j], G[i + 1][j], kl, ch) for i in range(len(D) - 1)]
    def limb(b, r, z, k=1.8, wd=.6, half=False):   # the edge of a ball, exactly, or of the far half of one
        e = b.view(np.array((0, 0, z), float)); d = np.linalg.norm(e); n = e / d; u = np.cross(n, (0, 1., 0)); u /= np.linalg.norm(u); v = np.cross(n, u); a = np.linspace(0, TAU, 361); q = r * math.sqrt(1 - (r / d) ** 2); P = np.array((0, 0, z)) + n * r * r / d + q * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * v); b.path(P, np.where(P[:, 2] < z + 1e-6, k, 0) if half else k, 0, False, None, wd)
    def tube(b, P, r, k=1.2, n=16, wd=.4, every=0, kr=.4, shade=.12, twist=0, kt=.6, ch=0, caps=True):   # a round thing along a line
        P = np.asarray(P, float); r = np.broadcast_to(np.asarray(r, float), (len(P),)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; u = np.cross(T[0], (0, 0, 1.)); u = u if np.linalg.norm(u) > .1 else np.cross(T[0], (0, 1., 0)); U = []
        for t in T: u = u - t * (u @ t); u /= np.linalg.norm(u); U.append(u)
        U = np.array(U); V = np.cross(T, U); a = np.linspace(0, TAU, n, endpoint=False); Nn = np.cos(a)[None, :, None] * U[:, None] + np.sin(a)[None, :, None] * V[:, None]; G = P[:, None] + r[:, None, None] * Nn; b.mesh(G, shade, True); f = np.array([np.sum(Nn[:, j] * b.view(G[:, j]), 1) for j in range(n)]).T
        for i in range(len(P) - 1):
            for j in range(n):
                if (f[i, j] > 0) != (f[i, (j + 1) % n] > 0): z = f[i, j] / (f[i, j] - f[i, (j + 1) % n]); y = f[i + 1, j] / (f[i + 1, j] - f[i + 1, (j + 1) % n]) if (f[i + 1, j] > 0) != (f[i + 1, (j + 1) % n] > 0) else z; b.line(G[i, j] * (1 - z) + G[i, (j + 1) % n] * z, G[i + 1, j] * (1 - y) + G[i + 1, (j + 1) % n] * y, k, ch, None, wd)
        if every: [b.path(G[i], kr, ch, True) for i in range(0, len(P), every)]
        if twist: L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; [b.path(P + r[:, None] * 1.004 * (np.cos(L * twist + q)[:, None] * U + np.sin(L * twist + q)[:, None] * V), kt, ch) for q in np.arange(0, TAU, TAU / 3)]
        if caps: [b.face([G[i]], shade) or b.path(G[i], k, ch, True, None, wd * .6) for i in (0, -1)]
    def shell(b, polys, zf, t, T=at(), k=1.6, wd=.6, g=.10, kg=.34, shade=.14, step=.05, grid='xy', pale=0.):   # a skin of any outline laid over a curve
        from scipy.spatial import Delaunay
        P = [dense(p, step) for p in polys]; A = np.vstack(P); m = lambda q: np.logical_xor.reduce([np.array([cv2.pointPolygonTest(p.astype(np.float32), (float(x), float(y)), False) > 0 for x, y in q]) for p in polys]); lo, hi = A.min(0), A.max(0); X = np.stack(np.meshgrid(np.arange(lo[0], hi[0], step * 1.6), np.arange(lo[1], hi[1], step * 1.6)), -1).reshape(-1, 2); X = X[m(X)]; X = X[np.array([min(abs(cv2.pointPolygonTest(p.astype(np.float32), (float(x), float(y)), True)) for p in polys) > step * .5 for x, y in X])]; Q = np.vstack([A, X]); tr = Delaunay(Q).simplices; tr = tr[m(Q[tr].mean(1))]
        F = lambda q, d=0.: T(np.column_stack([q, zf(q[:, 0], q[:, 1]) + d])); f0, f1 = F(Q), F(Q, -t); [b.face([f0[i]], shade, pale=pale) or b.face([f1[i]], shade, pale=pale) for i in tr]
        for p in P: a0, a1 = F(p), F(p, -t); n = len(p); [b.face([np.array((a0[i], a0[(i + 1) % n], a1[(i + 1) % n], a1[i]))], shade, pale=pale) for i in range(n)]; b.path(a0, k, 0, True, None, wd); b.path(a1, k * .7, 0, True, None, wd * .5); b.line(a0[::2], a1[::2], .34)
        if g:
            for ax in ((0, 1) if grid == 'xy' else (1,) if grid == 'x' else (0,)):
                for v in np.arange(lo[ax] + g / 2, hi[ax], g): w = np.arange(lo[1 - ax], hi[1 - ax], .02); q = np.zeros((len(w), 2)); q[:, ax] = v; q[:, 1 - ax] = w; o = m(q); e = F(q, .003); b.line(e[:-1], e[1:], np.where(o[:-1] & o[1:], kg, 0))
        return F
    def axis(b, a, c, k=1., dash=(9, 7), wd=0.): b.line([a], [c], k, 0, dash, wd)
    def done(b, fill=.30, keep=1.):   # the depth picture's done: put down what can be seen
        s = b.s; m = b.D < INF / 2; s.B[:, m] *= 1 - keep; s.B[0] += b.S * fill; s.B[1] += b.S1; far = cv2.dilate(np.minimum(b.D, 1e4), np.ones((3, 3), np.uint8))
        for A, B, k, ch, dash, wd in b.L:
            p, da = s.pr(A); q, db = s.pr(B); ok = (da > s.near) & (db > s.near) & (k > 0); p, q, da, db, k2 = p[ok], q[ok], da[ok], db[ok], k[ok]
            if not len(p): continue
            v = q - p; L = np.hypot(*v.T); N = np.stack([-v[:, 1], v[:, 0]], 1) / (L[:, None] + 1e-9); n = np.maximum(2, np.ceil(L * Z / .8)).astype(int); i = np.repeat(np.arange(len(p)), n); t = (np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n) + .5) / n[i]; w = k2[i] * (L[i] * Z / n[i]); X = p[i] + v[i] * t[:, None]; d = 1 / ((1 - t) / da[i] + t / db[i])
            if dash: u = np.repeat(np.cumsum(L) - L, n) + t * L[i]; w = w * ((u % sum(dash)) < dash[0])
            x, y = np.clip((X[:, 0] * Z).astype(int), 0, W * Z - 1), np.clip((X[:, 1] * Z).astype(int), 0, H * Z - 1); w = w * (d < far[y, x] + b.eps); O = np.linspace(-wd, wd, max(1, int(wd * 3) + 1)); [s.splat(X + N[i] * o, w / (1 + .45 * (len(O) - 1)), ch) for o in O]

def lay(s, draw, box=(600, 14, 1150, 370), fill=.24, eps=.012, name=0, over=258):   # draw it once to see how big it is, then again so that it sits in its place on the glass: hard against the right, its top at the top, as big as it goes without running down behind the name
    b = Bench(s); b.dry = []; draw(b); A = np.vstack(b.dry); p, _ = s.pr(A); lo, hi = p.min(0), p.max(0); c = np.array(s.c, float); q = min((box[2] - box[0]) / (hi[0] - lo[0]), (box[3] - box[1]) / (hi[1] - lo[1])); at_ = lambda q: np.array((box[2] - (hi[0] - lo[0]) * q, box[1])) + (p - lo) * q
    while q > 5 / max(hi - lo) and (np.any((at_(q)[:, 0] < name) & (at_(q)[:, 1] > over)) or (name < 850 and np.any((at_(q)[:, 0] < 1176 - (320 - (name - 60) / 3) * 3.49) & (at_(q)[:, 1] > over * 1.163)))): q *= .985   # (and the same again for a phone 360 wide, where the picture's smaller and the name isn't)
    s.f *= q; s.c = tuple(np.array((box[2] - (hi[0] - lo[0]) * q, box[1])) + (c - lo) * q); b = Bench(s); b.eps = eps; draw(b); b.done(fill); return b
