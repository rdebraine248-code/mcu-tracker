# HYDRA's other screens: everyone it keeps an eye on, each by the thing you'd know them by, on the same black glass as the chapters (screens.py). python people.py OUTDIR id...
import json
from screens import *
import screens
cr = lambda a, b: a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]
TAU = 2 * math.pi; CX, CY = W * .73, H * .44
def tube(s, P, Q, n=28, k=.5, kl=.4, longs=8, back=.05, every=1, rim=1.2):   # a pipe along a curve: its rings, its long lines, brightest where it turns away
    P = np.asarray(P, float); Q = np.broadcast_to(np.asarray(Q, float), (len(P),)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; u = np.cross(T[0], (0, 0, 1.)); u = u if np.linalg.norm(u) > .1 else np.cross(T[0], (0, 1., 0)); U = []
    for t in T: u = u - t * (u @ t); u /= np.linalg.norm(u); U.append(u)
    U = np.array(U); V = np.cross(T, U); a = np.linspace(0, TAU, n + 1); N = np.cos(a)[None, :, None] * U[:, None] + np.sin(a)[None, :, None] * V[:, None]; G = P[:, None] + Q[:, None, None] * N; f = (N @ s.M.T)[..., 2]; w = np.where(f > -.02, .16 + rim * (1 - np.clip(f, 0, 1)) ** 2.2, back)
    for i in range(0, len(P), every): s.path(G[i], k * w[i])
    for j in np.linspace(0, n, longs, endpoint=False).astype(int): s.path(G[:, j], kl * w[:, j])
    return G, f
def turn(s, D, n=240, k=.5, ys=90, back=.03, ups=0, ku=.4):   # something round, turned on a wheel: D = [(radius, height)...]
    D = np.array(D, float); y = np.linspace(D[0, 1], D[-1, 1], ys); q = np.interp(y, D[:, 1] + np.arange(len(D)) * 1e-6, D[:, 0]); a = np.linspace(0, TAU, n)
    def one(r0, h, kk): P = np.stack([r0 * np.cos(a), np.full(n, h), r0 * np.sin(a)], 1); f = (P @ s.M.T)[:, 2] - (np.array([0, h, 0]) @ s.M.T)[2]; f = f / max(r0, .01); s.path(P, kk * np.where(f > -.03, .18 + 1.1 * (1 - np.clip(f, 0, 1)) ** 2.4, back))
    for h, r0 in zip(y, q): one(r0, h, k)
    for r0, h in D: one(r0, h, k * 2.4)
    for i in range(ups): t = i * TAU / ups; P = np.stack([q * math.cos(t), y, q * math.sin(t)], 1); f = (np.array([math.cos(t), 0, math.sin(t)]) @ s.M.T)[2]; s.path(P, ku * (1 if f > -.03 else back))
def slab(s, P, up, k=1., n=0, fill=0, sh=.2, axis=1):   # a flat shape given some thickness
    P = np.array(P, float); d = np.zeros(3); d[axis] = up; s.path(P, k, 0, True); s.path(P + d, k * .55, 0, True); s.seg(P, P + d, k * .5)
def fine(s, A, B, fn, step=.05):   # lines lit by where they are
    A, B = np.atleast_2d(A).astype(float), np.atleast_2d(B).astype(float); L = np.linalg.norm(B - A, axis=1); n = np.maximum(1, np.ceil(L / step)).astype(int); i = np.repeat(np.arange(len(A)), n); j = np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n); t0, t1 = j / n[i], (j + 1) / n[i]; a, b = A[i] + (B - A)[i] * t0[:, None], A[i] + (B - A)[i] * t1[:, None]; s.seg(a, b, fn((a + b) / 2))
def star(r0, r1=None, n=5, a0=math.pi / 2): r1 = r1 or r0 * .382; return np.array([(math.cos(a0 + i * math.pi / n) * (r0 if i % 2 == 0 else r1), math.sin(a0 + i * math.pi / n) * (r0 if i % 2 == 0 else r1)) for i in range(2 * n)])
def smooth(P, n=200):   # a smooth line through a few points
    from scipy.interpolate import splprep, splev
    P = np.asarray(P, float); tck, _ = splprep(P.T, s=0, k=min(3, len(P) - 1)); return np.array(splev(np.linspace(0, 1, n), tck)).T
def bolt(s, a, b, k=2., j=.16, ch=0, d=6, fork=.0):   # lightning
    P = [np.array(a, float), np.array(b, float)]
    for i in range(d): P = [q for u, v in zip(P, P[1:]) for q in (u, (u + v) / 2 + s.r.normal(0, 1, len(u)) * j * np.linalg.norm(v - u) * .55)] + [P[-1]]
    P = np.array(P); (s.path if P.shape[1] == 3 else lambda P, k, ch: s.seg2(P[:-1], P[1:], k, ch))(P, k, ch)
    if fork: [bolt(s, P[i], P[i] + (P[-1] - P[0]) * s.r.uniform(.12, .30) + s.r.normal(0, .22, 3) * (1, .3, 1), k * .45, j, ch, 5) for i in s.r.integers(8, len(P) - 12, fork)]
    return P
def ridges(s, X, Zs, h, k=.6, floor=None):   # land, a line at a time, what's in front hiding what's behind
    low = np.full(W + 2, -1e9); low[:] = 1e9
    for z in Zs:
        y = h(X, z); P, d = s.pr(np.stack([X, y, np.full(len(X), z)], 1)); yy = np.interp(np.arange(W + 2), P[:, 0], P[:, 1], left=1e9, right=1e9); v = np.interp(P[:, 0], np.arange(W + 2), (yy < low - .2).astype(float)); low = np.minimum(low, yy); kk = np.where(v > .5, k if np.isscalar(k) else k(X, z, y), 0) * s.fw(d); s.seg2(P[:-1], P[1:], kk[:-1])
    return low

def avengers(s):   # their jet, from above
    s.cam(38, 34, -7, (-.02, .10, 6), 960, (CX, CY)); Zs = np.array([1.62, 1.55, 1.40, 1.18, .86, .45, 0, -.45, -.86, -1.12]); w = np.array([.05, .15, .23, .30, .36, .40, .42, .40, .34, .26]); h = np.array([.03, .09, .15, .20, .25, .27, .27, .24, .18, .12]); a = np.linspace(0, TAU, 60); z = np.linspace(1.62, -1.12, 46); ww, hh = np.interp(-z, -Zs, w), np.interp(-z, -Zs, h); se = lambda c, p: np.sign(c) * np.abs(c) ** p
    ring = lambda i: np.stack([ww[i] * se(np.cos(a), .75), hh[i] * se(np.sin(a), .8) + .04, np.full(60, z[i])], 1)
    def wing(g):
        top = [(.36, .10, .72), (.95, .10, .30), (1.62, .06, -.34), (1.78, -.10, -.62), (1.72, -.12, -1.02), (1.30, .06, -.92), (.80, .10, -.72), (.34, .10, -.80)]; P = np.array(top) * (g, 1, 1); s.shut(P, .0); s.path(P, 1.5, 0, True); s.path(P + (0, -.09, 0), .45, 0, True)
        c = np.array((.92 * g, .10, -.24)); t = np.linspace(0, TAU, 90)
        for q, k in ((.36, 1.3), (.32, .6), (.07, 1.1)): s.path(np.stack([c[0] + q * np.cos(t), np.full(90, .10), c[2] + q * np.sin(t)], 1), k)
        for i in range(14): u = i * TAU / 14; s.seg([c + (.07 * math.cos(u), 0, .07 * math.sin(u))], [c + (.32 * math.cos(u + .35), 0, .32 * math.sin(u + .35))], .8)
        for u, v in (((1.30, .09, -.04), (1.34, .06, -.92)), ((1.62, .06, -.34), (1.52, .02, -.98)), ((.50, .10, .62), (.50, .10, -.76)), ((.36, .10, .30), (.70, .10, .30))): s.seg([np.array(u) * (g, 1, 1)], [np.array(v) * (g, 1, 1)], .6)
        F = np.array([(.24, .22, -.62), (.40, .66, -1.16), (.42, .66, -1.36), (.26, .20, -1.12)]) * (g, 1, 1); return F
    F = [wing(1), wing(-1)]; hull = s.pr(np.vstack([ring(i) for i in range(len(z))]))[0]; s.shut(cv2.convexHull(hull.astype(np.float32))[:, 0], .0, True)
    for i in range(len(z)):
        P = ring(i); n = np.stack([np.cos(a) / .4, np.sin(a) / .25, 0 * a + .4 * (z[i] > .9)], 1); n /= np.linalg.norm(n, axis=1)[:, None]; f = (n @ s.M.T)[:, 2]; s.path(P, np.where(f > -.05, .24 + .8 * (1 - np.clip(f, 0, 1)) ** 2.5, 0))
    for t in np.radians((18, 40, 64, 90, 116, 140, 162)): c, d = se(np.cos(t), .75), se(np.sin(t), .8); s.path(np.stack([ww * c, hh * d + .045, z], 1), .75)
    G = np.array([(-.13, .235, 1.12), (.13, .235, 1.12), (.20, .275, .84), (.0, .32, .80), (-.20, .275, .84)]); s.path(G, 1.9, 0, True); s.seg([G[3]], [(0, .245, 1.12)], 1.3)
    for P in F: s.shut(P, .0); s.path(P, 1.5, 0, True); s.seg([P[0] * .5 + P[3] * .5], [P[1] * .5 + P[2] * .5], .6)
    for g in (-.17, .17): t = np.linspace(0, TAU, 40); s.path(np.stack([g + .09 * np.cos(t), .05 + .08 * np.sin(t), np.full(40, -1.14)], 1), 1.4)
    for i in range(26): y0 = s.r.uniform(-1.1, 1.1); x0 = s.r.uniform(-1.9, 1.9); L = s.r.uniform(.4, 1.6); s.seg([(x0, y0, -1.4)], [(x0, y0, -1.4 - L)], .28)
def ironman(s):   # what he keeps in his chest, taken apart along its own axis: the case, the coils, the core, each one whole and clear of the next (owner, 31 December 2026: "If the components are going to be separated, they need to be separated cleanly")
    s.cam(-61, 8, 0, (.10, -.02, 9.4), 1140, (CX - 62, H * .47)); n = 220; a = np.linspace(0, TAU, n); C = lambda q, z: np.stack([q * np.cos(a), q * np.sin(a), np.full(n, z)], 1); P = lambda q, t, z: np.stack([q * np.cos(t), q * np.sin(t), np.full(np.shape(t), z)], -1); Z0, Z1, Z2 = -2.52, -.13, 1.50
    def drum(q, z0, z1, k, lines, kl):   # a short wall: solid, so what's behind it is hidden, its two rims bright
        for z in np.linspace(z0, z1, 7): s.shut(C(q, z), .0)
        s.path(C(q, z0), k * .5); s.seg(*(P(q, np.arange(lines) * TAU / lines, z) for z in (z0, z1)), kl); s.shut(C(q, z1), .0); s.path(C(q, z1), k)
    axis = lambda a0, b0: s.seg([(0, 0, a0)], [(0, 0, b0)], .9, 0, (9, 7))
    # the case
    drum(1.24, Z0 - .20, Z0, 1.7, 90, .34); [s.path(C(q, Z0), k) for q, k in ((1.17, .6), (.98, 1.1), (.94, .5), (.34, 1.), (.30, .5))]; s.seg(P(.34, np.arange(10) * TAU / 10, Z0), P(.94, np.arange(10) * TAU / 10, Z0), .9)
    for i in range(10): c = P(1.075, (i + .5) * TAU / 10, Z0); s.path(np.stack([c[0] + .042 * np.cos(a), c[1] + .042 * np.sin(a), np.full(n, Z0)], 1), .7)
    axis(Z0, Z1 - .16)
    # the coils, wound round their ring
    for q in (1.02, .74):
        for z in (Z1 - .10, Z1 + .10): s.path(C(q, z), .55)
    for i in range(10):
        t0, t1 = i * TAU / 10 + .085, (i + 1) * TAU / 10 - .085; L = np.linspace(t0, t1, 16); E = [np.stack([P(q, np.array(u), z) for q, z in ((.66, Z1 - .17), (1.12, Z1 - .17), (1.12, Z1 + .17), (.66, Z1 + .17))]) for u in L]
        s.shut(np.vstack([P(1.12, L, Z1 - .17), P(1.12, L[::-1], Z1 + .17)]), .0); s.shut(np.vstack([P(.66, L, Z1 + .17), P(1.12, L[::-1], Z1 + .17)]), .0)
        for e in E: s.path(e[1:], .85)
        for q in (.66, 1.12): s.path(P(q, L, Z1 + .17), 1.7)
        for e in (E[0], E[-1]): s.path(e[1:], 1.5)
        s.path(P(1.12, L, Z1 - .17), .7)
    axis(Z1 + .02, Z2 - .10)
    # the core
    drum(.86, Z2 - .10, Z2, 2.0, 60, .40); [s.path(C(q, Z2), k) for q, k in ((.80, .7), (.74, 1.2))]; T = [np.radians(-90 + i * 120) for i in range(4)]; tri = lambda q, z: P(q, np.array(T), z)
    for q, k in ((.70, 1.9), (.60, .8), (.36, 1.4)): s.path(tri(q, Z2), k)
    s.seg(tri(.36, Z2)[:3], tri(.60, Z2)[:3], .9)
    u = np.sort(s.r.random((9000, 2)), 1); w = np.stack([u[:, 0], u[:, 1] - u[:, 0], 1 - u[:, 1]], 1); s.pts(w @ tri(.36, Z2)[:3], .75); axis(Z2 + .02, Z2 + .52)
def cap(s):   # where the shield went, wall to wall, and where it is now
    s.cam(-18, 9, 0, (.1, -.2, 6), 900, (CX, CY), (3.5, 13)); V = [(-2.6, .9, -5.6), (1.9, 1.35, -4.4), (-1.75, -.55, -2.6), (2.05, .55, -1.2), (.05, .06, 1.35)]
    for x in (-3.2, 2.2): [s.seg([(x, -1.5, z)], [(x, 2.2, z)], .5) for z in np.arange(-7, 1.6, .8)]; [s.seg([(x, y, -7)], [(x, y, 1.6)], .42) for y in np.arange(-1.5, 2.3, .74)]
    [s.seg([(x, -1.5, -7)], [(x, -1.5, 1.6)], .28) for x in np.arange(-3.2, 2.3, .54)]; [s.seg([(-3.2, -1.5, z)], [(2.2, -1.5, z)], .28) for z in np.arange(-7, 1.6, .8)]
    V = np.array(V); [[s.path(np.linspace(a, b, 60) + (0, e, 0), np.linspace(.5, 1.2, 60) * (.5 + i * .3), 0, False, (10, 7)) for e in (-.008, .008)] for i, (a, b) in enumerate(zip(V, V[1:]))]
    def disc(c, r0, n, k):
        n = np.array(n, float); n /= np.linalg.norm(n); u = np.cross((0, 1, 0), n); u /= np.linalg.norm(u); v = np.cross(n, u); a = np.linspace(0, TAU, 200); at = lambda q, t, o=0: np.array(c) + q * r0 * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * v) + n * (o + .16 * r0 * (1 - q * q)); 
        s.shut(at(1., a), .0)
        for q, kk in ((1., 1.7), (.97, .6), (.78, 1.3), (.76, .5), (.56, 1.3), (.54, .5), (.35, 1.4)): s.path(at(q, a), k * kk)
        for q in np.r_[np.arange(.79, .97, .02), np.arange(.37, .54, .02)]: s.path(at(q, a), k * .24)
        S = star(.33); P = np.array(c) + r0 * (S[:, :1] * u + S[:, 1:] * v) + n * .15 * r0; s.path(P, k * 1.9, 0, True); [s.seg([np.array(c) + n * .17 * r0], [p], k * .7) for p in P]
    for p, q, k in ((V[0] * .5 + V[1] * .5, .34, .35), (V[1] * .35 + V[2] * .65, .40, .5), (V[2] * .4 + V[3] * .6, .46, .6)): disc(p, q, (.4, .5, .9), k)
    for p in V[1:4]: c = s.pr([p])[0][0]; s.splat(c + s.r.normal(0, 1, (90, 2)) * 5, 1.4); s.ring(c, 13, .8, 1, dash=(26, 12)); [bolt(s, c, c + s.r.normal(0, 24, 2), .9, .1, 0, 3) for _ in range(5)]
    disc(V[-1], .86, (.52, .30, .86), 1.15)
def thor(s):   # the hammer, and what comes when it's called
    s.cam(-32, 8, 13, (0, -.06, 6), 900, (CX, CY)); a, b, c = .86, .42, .42; e = .13
    for i in range(4): bolt(s, (s.r.uniform(-1.6, 1.8), 2.2, s.r.uniform(-1.2, .2)), (s.r.uniform(-.5, .5), .72, .05), (3.6, 2.6, 2.0, 1.4)[i], .30, 0, 6, 4)
    y0 = .30; B = np.array([(x, y0 + y * b, z * c) for x in (-a, a) for y, z in ((-1, -1), (1, -1), (1, 1), (-1, 1))]); O = lambda x, k: np.array([(x, y0 + y * b * k, z * c * k) for y, z in ((-1, -1 + .42), (-1 + .42, -1), (1 - .42, -1), (1, -1 + .42), (1, 1 - .42), (1 - .42, 1), (-1 + .42, 1), (-1, 1 - .42))])
    S = [O(-a - e, .70), O(-a, 1), O(-a + .12, 1.), O(a - .12, 1.), O(a, 1), O(a + e, .70)]; q = s.pr(np.vstack(S))[0]; s.shut(cv2.convexHull(q.astype(np.float32))[:, 0], .0, True); H2 = [(-.055, y0 - b), (.055, y0 - b)]
    def face(P, k, hatch=None):
        P = np.array(P); n = np.cross(P[1] - P[0], P[2] - P[0]); m = P.mean(0) - (0, y0, 0); n = n * np.sign(n @ m); v = (n @ s.M.T)[2] / np.linalg.norm(n)
        if v > 0: s.path(P, k, 0, True); return v
    for A, C2 in zip(S, S[1:]): [face((A[i], A[(i + 1) % 8], C2[(i + 1) % 8], C2[i]), 1.) for i in range(8)]
    for x, P in ((-a - e, S[0]), (a + e, S[-1])): face(P, 1.6)
    for x in np.linspace(-a + .12, a - .12, 60): P = O(x, 1.); [s.seg([P[i]], [P[(i + 1) % 8]], .13) for i in (3, 4, 5, 0) if ((np.cross(P[(i + 1) % 8] - P[i], (1, 0, 0))) @ s.M.T)[2] * np.sign(np.cross(P[(i + 1) % 8] - P[i], (1, 0, 0)) @ (P[i] + P[(i + 1) % 8] - (0, 2 * y0, 0) - 2 * np.array((x, 0, 0)))) > 0]
    f = lambda x, y: (x, y0 + y * b, c + .003); K = np.array([f(*p) for p in [(.0, .50), (.27, -.10), (-.27, -.10)]]); 
    for r0 in (.52, .46): t = np.linspace(0, TAU, 80); s.path(np.stack([.30 * r0 / .52 * np.cos(t) * 1.3, y0 + r0 * b * np.sin(t), np.full(80, c + .003)], 1), 1.2)
    for i in range(3): t = np.linspace(0, TAU, 60); g = i * TAU / 3 + math.pi / 2; s.path(np.stack([.10 * math.cos(g) + .15 * np.cos(t), y0 + .08 * math.sin(g) + .12 * np.sin(t), np.full(60, c + .003)], 1), 1.)
    y = np.linspace(y0 - b, y0 - b - 1.02, 50); tube(s, np.stack([0 * y, y, 0 * y], 1), .072 + .006 * np.sin(np.arange(50) * 1.6), 20, .8, .5, 6, .0); 
    yb = y0 - b - 1.02; tube(s, [(0, yb, 0), (0, yb - .05, 0), (0, yb - .10, 0)], (.10, .12, .08), 20, 1.2, .8, 6); T = smooth([(0, yb - .10, 0), (.10, yb - .28, .05), (.02, yb - .46, .12), (-.12, yb - .30, .06), (-.02, yb - .11, 0)], 60); s.path(T, 1.2); s.path(T + (.02, .01, 0), .8)
    c0 = s.pr([(0, y0 + b, 0)])[0][0]; s.splat(c0 + s.r.normal(0, 1, (700, 2)) * (46, 5), 1.0)
    for i in range(12): p = np.array((s.r.uniform(-a, a), y0 + s.r.uniform(-1, 1) * b, c)); bolt(s, p, p + s.r.normal(0, .22, 3) * (1.6, 1, .1), .8, .3, 0, 4)
def widow(s):   # her hourglass, strung in wire
    s.cam(20, 15, -9, (0, -.02, 6), 900, (CX, CY)); n = 96; t = np.arange(n) * TAU / n; q, h, tw = .82, 1.08, np.radians(158); A = np.stack([q * np.cos(t), np.full(n, h), q * np.sin(t)], 1); B = np.stack([q * np.cos(t + tw), np.full(n, -h), q * np.sin(t + tw)], 1); B2 = np.stack([q * np.cos(t - tw), np.full(n, -h), q * np.sin(t - tw)], 1); s.seg(A, B, .30); s.seg(A[::3], B2[::3], .16)
    a = np.linspace(0, TAU, 200)
    for y in (h, -h):
        for r0, k, d in ((q, 1.5, 0), (q + .10, 1.6, 0), (q + .10, .9, .07 * np.sign(y)), (q + .10, .5, .035 * np.sign(y))): s.path(np.stack([r0 * np.cos(a), np.full(200, y + d), r0 * np.sin(a)], 1), k)
        for i in range(40): u = i * TAU / 40; s.seg([(.92 * math.cos(u), y, .92 * math.sin(u))], [(.92 * math.cos(u), y + .07 * np.sign(y), .92 * math.sin(u))], .7)
    for i in range(3): u = i * TAU / 3 + .5; s.seg([(.92 * math.cos(u), h, .92 * math.sin(u))], [(.92 * math.cos(u), -h, .92 * math.sin(u))], 1.6); s.seg([(.95 * math.cos(u), h, .95 * math.sin(u))], [(.95 * math.cos(u), -h, .95 * math.sin(u))], .7)
    w = lambda y: q * np.sqrt(np.cos(tw / 2) ** 2 + (1 - np.cos(tw / 2) ** 2) * (y / h) ** 2); m = 16000; y = -h + (.62 * s.r.random(m) ** 1.6); r0 = np.sqrt(s.r.random(m)) * w(y) * (1 - .45 * ((y + h) / .62)); u = s.r.random(m) * TAU; s.pts(np.stack([r0 * np.cos(u), y, r0 * np.sin(u)], 1), .55)   # what's run through
    m = 9000; y = .22 + .42 * s.r.random(m); r0 = np.sqrt(s.r.random(m)) * w(y) * .95; s.pts(np.stack([r0 * np.cos(m * y), y, r0 * np.sin(m * y)], 1), .45); y = np.linspace(-.60, .24, 900); s.pts(np.stack([s.r.normal(0, .006, 900), y, s.r.normal(0, .006, 900)], 1), 1.6)
def hawkeye(s):   # one arrow, on its way
    s.cam(-47, 9, 13, (.18, .0, 6), 1000, (CX + 10, CY + 6)); X = np.linspace(-2.7, .92, 60); tube(s, np.stack([0 * X, 0 * X, X], 1), .034, 14, .7, .9, 6, .1)
    for g in range(3):   # the feathers
        u = np.radians(90 + g * 120); d = np.array((math.cos(u), math.sin(u), 0)); P = np.array([(0, 0, -2.62), (0, 0, -1.70), (0, 0, -1.92), (0, 0, -2.60), (0, 0, -2.70)]) + d * np.array([.034, .034, .22, .27, .10])[:, None]; s.path(P, 1.2, 0, True)
        for v in np.linspace(0, 1, 16): a = np.array((0, 0, -2.62 + .92 * v)) + d * .034; b = np.array((0, 0, -2.66 + .74 * v)) + d * (.27 - .05 * v); s.seg([a], [b], .4)
    def at(r0, t, z): return np.stack([r0 * np.cos(t), r0 * np.sin(t), np.full(np.shape(t), z)], -1)
    a = np.linspace(0, TAU, 80)
    for z, r0, k in ((.92, .05, 1.2), (.98, .13, 1.6), (1.02, .13, .8), (1.10, .13, .8), (1.14, .13, 1.6), (1.18, .09, 1.), (1.30, .09, 1.2)): s.path(at(r0, a, z), k)
    for i in range(12): t = i * TAU / 12; s.seg([at(.13, t, .98), at(.09, t, 1.18)], [at(.13, t, 1.14), at(.09, t, 1.30)], .6)
    for i in range(4):   # the head: four blades
        t = i * TAU / 4 + .4; d = np.array((math.cos(t), math.sin(t), 0)); P = np.array([(0, 0, 1.30), (0, 0, 1.36), (0, 0, 1.52), (0, 0, 2.06), (0, 0, 1.42)]) + d * np.array([.05, .30, .27, .0, .05])[:, None]; s.path(P, 1.9, 0, True)
        for v in np.linspace(.1, .9, 9): s.seg([np.array((0, 0, 1.34 + .66 * v)) + d * .05 * (1 - v)], [np.array((0, 0, 1.40 + .60 * v)) + d * .28 * (1 - v)], .42)
    for i in range(70): t = s.r.uniform(0, TAU); r0 = s.r.uniform(.16, .95); z0 = s.r.uniform(-2.8, 1.4); s.seg([at(r0, t, z0)], [at(r0, t, z0 - s.r.uniform(.3, 1.3))], .24)
    for q, k in ((.42, .9), (.62, .5), (.86, .3)): s.path(at(q, np.linspace(0, TAU, 120), 1.95), k)
    c = s.pr([(0, 0, 2.06)])[0][0]; s.lock(c, 24, 1.)
SEG7 = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}
def digits(s, x, y, t, h, k=1., ch=1):
    for c in t:
        w = h * .52; g = h * .05; L = {'a': ((g, 0), (w - g, 0)), 'b': ((w, g), (w, h / 2 - g)), 'c': ((w, h / 2 + g), (w, h - g)), 'd': ((g, h), (w - g, h)), 'e': ((0, h / 2 + g), (0, h - g)), 'f': ((0, g), (0, h / 2 - g)), 'g': ((g, h / 2), (w - g, h / 2))}
        for q in SEG7.get(c, ''): a, b = np.array(L[q], float) + (x, y); [s.seg2([a + (e, e2)], [b + (e, e2)], k, ch) for e in (-1.2, 0, 1.2) for e2 in (-1.2, 0, 1.2)]
        x += w + h * .22
def hulk(s):   # his heart rate, and where it's going
    x = np.linspace(0, W, 6000); y = np.zeros(6000); b = W * .10; i = 0
    while b < W + 40: u = np.clip((b - W * .30) / (W * .66), 0, 1); k = .24 + 2.3 * u ** 1.7; gap = 104 - 66 * u; [y.__iadd__(h * k * np.exp(-((x - b - d * (.5 + .5 * gap / 104)) / (q * (.55 + .45 * gap / 104))) ** 2)) for d, h, q in ((-26, 10, 8), (-8, -14, 3.2), (0, 96, 3.8), (9, -44, 3.6), (31, 16, 11))]; b += gap; i += 1
    yb = H * .60; P = np.stack([x, yb - y], 1); u = np.clip((x - W * .2) / (W * .8), 0, 1); k = .25 + 1.5 * u ** 1.3; [s.seg2(P[:-1] + (0, g), P[1:] + (0, g), k[:-1]) for g in (-1.1, -.5, 0, .5, 1.1)]
    for j, g in enumerate((5, 11, 19, 30)): s.seg2(P[:-1] + (g * .5, g), P[1:] + (g * .5, g), k[:-1] * (.34, .22, .13, .07)[j])
    for yy in range(18, H, 24): s.seg2([(0, yy)], [(W, yy)], .11)
    for xx in range(0, W, 24): s.seg2([(xx, 0)], [(xx, H)], .11)
    s.shut([(W * .60, 26), (W * .60 + 196, 26), (W * .60 + 196, 118), (W * .60, 118)], .0, True); s.seg2([(W * .60, 26), (W * .60 + 196, 26), (W * .60 + 196, 118), (W * .60, 118)], [(W * .60 + 196, 26), (W * .60 + 196, 118), (W * .60, 118), (W * .60, 26)], .7); digits(s, W * .60 + 24, 45, '200', 54, .8)
    c = np.array((W * .60 + 164, 72)); t = np.linspace(0, TAU, 80); h = np.stack([16 * np.sin(t) ** 3, -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))], 1) * 1.05 + c; s.seg2(h[:-1], h[1:], 1.5)
def fury(s):   # the eye that opens every door
    c = np.array((CX, CY + 10)); Rr = 180; r = s.r; O = c + (62, -6); mac = c + (-58, 8)
    for q, k in ((Rr, 1.5), (Rr + 6, .5), (Rr + 24, .3)): s.ring(c, q, k)
    s.ticks(c, Rr + 10, Rr + 18, 120, .5); s.ring(c, Rr + 24, 1.5, 0, 150, 215); s.ring(c, Rr + 24, 1.5, 0, -30, 35)
    def ves(p, a, w, L, side, d):
        P = [p]; 
        while L > 0:
            p = P[-1]; to = math.atan2(-(mac[1] - p[1]), mac[0] - p[0]); dm = np.hypot(*(p - mac)); a += r.normal(0, .10) + side * .017; 
            if dm < 74: a += (.16 if math.sin(a - to) > 0 else -.16)
            p = p + np.array((math.cos(a), -math.sin(a))) * 4.; L -= 4.; 
            if np.hypot(*(p - c)) > Rr - 4: break
            P.append(p)
            if d < 5 and r.random() < .075 and len(P) > 4: g = r.choice((-1, 1)); ves(p, a + g * r.uniform(.45, .85), w * .62, L * r.uniform(.45, .85), -g * .4, d + 1)
        P = np.array(P); k = np.linspace(1, .45, max(1, len(P) - 1)) * (.35 + w * .55)
        if len(P) > 1: [s.seg2(P[:-1] + (0, g), P[1:] + (0, g), k) for g in np.linspace(-w, w, max(1, int(w * 4)))]
    for a, sd in ((112, 1), (74, -.6), (-108, -1), (-72, .6), (150, .9), (-150, -.9), (30, .3), (-28, -.3)): ves(O + np.array((math.cos(R(a)), -math.sin(R(a)))) * 8, R(a), 1.5 if abs(a) > 60 and abs(a) < 120 else .9, 330, sd, 0)
    n = 5000; q = np.sqrt(r.random(n)) * 25; t = r.random(n) * TAU; s.splat(O + np.stack([q * np.cos(t), q * np.sin(t)], 1), .30); s.ring(O, 26, 1.2); n = 9000; q = np.sqrt(r.random(n)) * Rr; t = r.random(n) * TAU; P = c + np.stack([q * np.cos(t), q * np.sin(t)], 1); s.splat(P, .20 * np.clip(np.hypot(*(P - mac).T) / 90, .1, 1)); s.ring(mac, 15, .7, 1, dash=(24, 21))
    for e in range(26): s.seg2([(c[0] - Rr - 40, c[1] + 52 - e * 2.2)], [(c[0] + Rr + 40, c[1] + 52 - e * 2.2)], .32 * (1 - e / 26) ** 2)
    [s.seg2([(c[0] - Rr - 44, c[1] + 53 + g)], [(c[0] + Rr + 44, c[1] + 53 + g)], 1.5) for g in (0, .7)]
def carrier(s):   # what S.H.I.E.L.D. built, and who it was for
    s.cam(-52, 27, 0, (.05, -.05, 6), 930, (CX, CY + 6)); r = s.r
    def poly(P, y, k=1., th=0, shut=True, kk=.5):
        P = np.array([(x, y, z) for x, z in P], float)
        if shut: s.shut(P, .0); 
        if th: Q = P - (0, th, 0); hull = cv2.convexHull(s.pr(np.vstack([P, Q]))[0].astype(np.float32))[:, 0]; s.shut(hull, .0, True) if shut else 0; s.path(Q, k * kk, 0, True); s.seg(P, Q, k * kk)
        s.path(P, k, 0, True); return P
    def rotor(x, z, y=-.10):
        t = np.linspace(0, TAU, 120); q = np.stack([np.cos(t), 0 * t, np.sin(t)], 1); s.shut((x, y, z) + q * .46, .0)
        for r0, k, dy in ((.46, 1.5, 0), (.46, .7, -.12), (.41, .7, 0), (.08, 1.2, 0)): s.path(np.array((x, y + dy, z)) + q * r0, k)
        for i in range(30): u = i * TAU / 30; s.seg([(x + .46 * math.cos(u), y, z + .46 * math.sin(u))], [(x + .46 * math.cos(u), y - .12, z + .46 * math.sin(u))], .4)
        for i in range(7): u = i * TAU / 7; [s.seg([(x + .08 * math.cos(u + e), y, z + .08 * math.sin(u + e))], [(x + .41 * math.cos(u + .28 + e), y, z + .41 * math.sin(u + .28 + e))], .8) for e in (0, .18)]
    hull = [(-.34, 1.95), (.34, 1.95), (.52, 1.3), (.52, -1.5), (.30, -1.95), (-.30, -1.95), (-.52, -1.5), (-.52, 1.3)]; far, near = (1, -1) if s.M[2, 0] < 0 else (-1, 1)
    for g in (far,): [rotor(g * 1.02, z) for z in (-1.12, 1.02)]
    low = [(x * .5, z * .80) for x, z in hull]; L = poly(low, -.52, .7, 0, True); U = poly(hull, -.16, .9, 0, False); s.seg(L, U, .6)
    for v in np.linspace(.12, .9, 8): s.path(L + (U - L) * v, .26, 0, True)
    for g in (near,): [rotor(g * 1.02, z) for z in (-1.12, 1.02)]
    deck = [(-.52, 2.0), (.30, 2.0), (.58, 1.55), (.58, -1.75), (.42, -2.0), (-.46, -2.0), (-.60, -1.5), (-.76, -.2), (-.60, 1.6)]; poly(deck, .02, 1.5, .12)
    for x0, z0, x1, z1 in ((-.28, 1.95, -.28, -1.95), (.0, 1.95, .0, -1.95)): s.seg([(x0, .022, z0)], [(x1, .022, z1)], .8, 0, (9, 6))
    for x in (-.42, -.14, .14): s.seg([(x, .022, 1.95)], [(x, .022, -1.9)], .5)
    up = [(-.30, .9), (.40, .9), (.50, .6), (.50, -1.9), (-.10, -1.9), (-.36, -1.2)]; poly(up, .16, 1.2, .13)
    for x in (-.12, .10): s.seg([(x, .162, .88)], [(x, .162, -1.85)], .7, 0, (9, 6))
    def box(x, z, w, d, y0, y1, k=1.1): P = [(x - w / 2, z - d / 2), (x + w / 2, z - d / 2), (x + w / 2, z + d / 2), (x - w / 2, z + d / 2)]; poly(P, y1, k, y1 - y0, True, .9)
    box(.40, -.55, .20, .70, .16, .30); box(.40, -.50, .16, .44, .30, .46); box(.40, -.46, .11, .22, .46, .60); s.seg([(.40, .60, -.5), (.43, .60, -.4)], [(.40, .92, -.5), (.43, .80, -.4)], 1.1)
    for z in np.arange(-1.7, -.9, .19): J = np.array([(.0, .165, .09), (.05, .165, -.02), (.02, .165, -.06), (-.02, .165, -.06), (-.05, .165, -.02)]) + (.26, 0, z); s.path(J, .9, 0, True)
    for i in range(34): y = r.uniform(-1.5, -.62); x = r.uniform(-3.2, 3.2); z = r.uniform(-2.4, 2.4); s.seg([(x, y, z)], [(x + .25, y, z + r.uniform(.5, 1.6))], .22)
    c = s.pr([(0, -.5, .2)])[0][0]; s.seg2([c + (0, 26)], [c + (0, 96)], .7, 1, (6, 5))
def carol(s):   # the pager he left on
    s.cam(-30, 15, 9, (0, .0, 6), 1060, (CX, CY)); w, h, d = 1.02, .66, .22
    def rr(w, h, z, q=.12, n=8): return np.array([(sx * (w - q) + q * math.cos(t), sy * (h - q) + q * math.sin(t), z) for sx, sy, t0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for t in np.radians(np.linspace(t0, t0 + 90, n))])
    A, B = rr(w, h, d), rr(w, h, -d); hull = cv2.convexHull(s.pr(np.vstack([A, B]))[0].astype(np.float32))[:, 0]; s.path(A, 1.7, 0, True); s.path(B, .4, 0, True); s.seg(A[::4], B[::4], .5); s.path(rr(w * .97, h * .95, d), .5, 0, True)
    for v in np.linspace(-.8, .8, 5): s.path(rr(w, h, d * v), .22, 0, True)
    sw, sh, sy = .80, .40, .13; S = rr(sw, sh, d, .05) + (0, sy, 0); s.path(S, 1.4, 0, True); s.path(rr(sw * .96, sh * .93, d, .04) + (0, sy, 0), .5, 0, True)
    g = .052; xs, ys = np.meshgrid(np.arange(-14, 15) * g, np.arange(-7, 8) * g * .98); q = np.hypot(xs, ys); a = np.arctan2(ys, xs) - math.pi / 2; m = np.zeros(xs.shape, bool); st = star(.33, .15, 8); st = np.array([p * (1.0 if i % 4 == 0 else .62 if i % 2 == 0 else 1) for i, p in enumerate(st)]); im = cv2.pointPolygonTest; m = np.array([[im(st.astype(np.float32), (float(x), float(y)), False) >= 0 for x, y in zip(X, Y)] for X, Y in zip(xs, ys)]); bar = (np.abs(np.abs(ys) - .11) < .03) & (np.abs(xs) > .22) & (np.abs(xs) < .66); on = m | bar
    for ex in (-.013, 0, .013):
        for ey in (-.013, 0, .013): s.pts(np.stack([xs + ex, ys + ey + sy, np.full(xs.shape, d + .002)], -1).reshape(-1, 3), np.where(on, 13., .22).ravel())
    for i, x in enumerate((-.62, -.30, .02)): t = np.linspace(0, TAU, 40); s.path(np.stack([x + .11 * np.cos(t), -.46 + .075 * np.sin(t), np.full(40, d)], 1), 1.1); s.path(np.stack([x + .08 * np.cos(t), -.46 + .05 * np.sin(t), np.full(40, d + .03)], 1), .7)
    for y in np.linspace(-.54, -.38, 6): s.seg([(.34, y, d)], [(.80, y, d)], .6)
    tube(s, [(.78, h, -.05), (.78, h + .12, -.05), (.78, h + .34, -.05)], .055, 16, .9, .6, 6); s.path([(.78, h + .34, -.05), (.80, h + .62, -.05)], 1.4)
    c = s.pr([(.80, h + .62, -.05)])[0][0]; [s.ring(c, q0, k, 0, a0, a0 + 70) for q0, k in ((22, 1.2), (38, .9), (56, .6), (76, .4)) for a0 in (55,)]
def antman(s):   # the way down, ring after ring
    s.cam(-7, -4, 0, (0, .0, 2.2), 560, (CX, CY - 4), (2.0, 24)); n = 8; r = s.r
    bend = lambda z: np.array((.018 * z * z * .5, .010 * z * z * .35, 0)) * np.array((1, 1, 0))
    for i in range(26):
        z = .4 - i * .78; o = bend(z) + (0, 0, z); tw = i * .05
        for q, k in ((1.30, 1.3), (1.18, .7), (1.02, .9)): t = np.arange(n) * TAU / n + tw + math.pi / 8; P = o + np.stack([q * np.cos(t), q * np.sin(t), 0 * t], 1); s.path(P, k, 0, True)
        t = np.arange(n) * TAU / n + tw + math.pi / 8; A, B = np.stack([1.30 * np.cos(t), 1.30 * np.sin(t), 0 * t], 1) + o, np.stack([1.02 * np.cos(t), 1.02 * np.sin(t), 0 * t], 1) + o; s.seg(A, B, .8); mid = (A + np.roll(A, -1, 0)) / 2; md = (B + np.roll(B, -1, 0)) / 2; s.seg(A * .8 + np.roll(A, -1, 0) * .2, B * .8 + np.roll(B, -1, 0) * .2, .4); s.seg(A * .2 + np.roll(A, -1, 0) * .8, B * .2 + np.roll(B, -1, 0) * .8, .4)
        if i < 25: z2 = z - .78; o2 = bend(z2) + (0, 0, z2); t2 = t + .05; C = np.stack([1.02 * np.cos(t2), 1.02 * np.sin(t2), 0 * t2], 1) + o2; s.seg(B, C, .35)
    m = 12000; z = .2 - 20 * r.random(m) ** 1.3; a = r.random(m) * 8 * .785 + z * .9; a = np.round(a / .785) * .785 + r.normal(0, .16, m) + z * .5; q = .25 + .72 * r.random(m) ** .7; b = np.stack([.009 * z * z, .0035 * z * z, 0 * z], 1); s.pts(np.stack([q * np.cos(a), q * np.sin(a), z], 1) + b, .9)
    e = s.pr([bend(-18.5) + (0, 0, -18.5)])[0][0]; s.splat(e + r.normal(0, 1, (900, 2)) * 5, 1.); s.lock(e, 20, 1.)
def guardians(s):   # the tape
    s.cam(-27, 15, 9, (0, .05, 6), 1000, (CX - 4, CY - 6)); w, h, d = 1.22, .78, .11
    def rr(w, h, z, q=.07, n=7, o=(0, 0)): return np.array([(o[0] + sx * (w - q) + q * math.cos(t), o[1] + sy * (h - q) + q * math.sin(t), z) for sx, sy, t0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for t in np.radians(np.linspace(t0, t0 + 90, n))])
    a = np.linspace(0, TAU, 90); C = lambda x, y, q, z: np.stack([x + q * np.cos(a), y + q * np.sin(a), np.full(90, z)], 1)
    P = [(-.62, -.74, .08), (-.86, -1.05, .10), (-.50, -1.28, .40), (.05, -1.02, .62), (.62, -.98, .30), (1.05, -1.24, -.02), (1.55, -1.10, .05), (2.0, -1.4, .2)]; T = smooth(P, 260); wv = np.sin(np.linspace(0, 9, 260)); side = np.stack([.03 * wv, .03 * np.cos(np.linspace(0, 7, 260)), np.full(260, .075)], 1)
    for v, k in ((-1, 1.3), (1, 1.3), (-.5, .35), (0, .35), (.5, .35)): s.path(T + side * v, k)
    [s.seg([T[i] - side[i]], [T[i] + side[i]], .16) for i in range(0, 260, 3)]
    F, B = rr(w, h, d), rr(w, h, -d); hull = cv2.convexHull(s.pr(np.vstack([F, B]))[0].astype(np.float32))[:, 0]; s.shut(hull, .0, True); s.path(F, 1.8, 0, True); s.seg(F[::3], B[::3], .5); s.path(B[14:28], .8); s.path(B[:8], .8); s.path(rr(w - .05, h - .05, d), .4, 0, True)
    s.path(rr(1.04, .52, d, .06, 7, (0, .14)), 1.2, 0, True)
    for y in (.52, .42): s.seg([(-.92, y, d)], [(.92, y, d)], .6)
    for y in np.linspace(-.30, -.12, 5): s.seg([(-1.0, y, d)], [(1.0, y, d)], .55)
    s.path(rr(.74, .20, d, .19, 9, (0, .12)), 1.4, 0, True); s.path(rr(.26, .13, d, .02, 3, (0, .12)), .9, 0, True)
    for i, x in enumerate((-.50, .50)):
        s.path(C(x, .12, .155, d), 1.6); s.path(C(x, .12, .10, d + .0), 1.)
        for j in range(6): t = j * TAU / 6 + i * .4; s.seg([(x + .10 * math.cos(t), .12 + .10 * math.sin(t), d)], [(x + .065 * math.cos(t), .12 + .065 * math.sin(t), d)], 1.6)
    for q in np.linspace(.17, .42, 9): t = np.linspace(-.42, .42, 20); m = np.abs(q * np.sin(t)) < .12; P = np.stack([-.50 + q * np.cos(t), .12 + q * np.sin(t), np.full(20, d)], 1); P = P[(m) & (P[:, 0] < .24) & (P[:, 0] > -.25)]; s.path(P, .7) if len(P) > 1 else 0
    s.path(np.array([(-.66, -.78, d), (-.58, -.44, d), (.58, -.44, d), (.66, -.78, d)]), 1.4); [s.path(C(x, y, .04, d), 1.) for x, y in ((-1.12, .68), (1.12, .68), (-1.12, -.68), (1.12, -.68), (0, -.62))]; [s.path(C(x, -.62, .065, d), 1.) for x in (-.36, .36)]
    P = np.array([(-.88 + i * .031, .56 + .05 * math.sin(i * 1.7) * math.cos(i * .53), d) for i in range(38)]); s.path(P, 1.3)
def spiderman(s):   # down the avenue, one swing after another
    s.cam(-9, -7, 0, (-.25, -1.55, 5.2), 640, (CX - 20, CY + 30), (3, 24)); r = s.r; A = []
    for g in (-1, 1):
        for i in range(17): x = g * (1.75 + .9 * 1); A.append((x + g * r.uniform(-.05, .12), 2.4 - i * 1.32, 1.7, 1.12, r.uniform(2.2, 5.2)))
    A = np.array(A); s.front(A, .8); s.xr = .0; a, b = boxes(A); s.seg(a, b, .9); P = []
    for x, z, w, d, h in A:
        g = np.sign(x); xx = x - g * w / 2; ys = np.arange(.22, h - .08, .17); zs = np.arange(z - d / 2 + .10, z + d / 2 - .05, .16); [P.append((xx, y, q)) for y in ys for q in zs]; 
    P = np.array(P); [s.seg(P + (0, -.035, 0), P + (0, .035, 0), np.where(r.random(len(P)) < .30, 1.3, .30)) for _ in (0,)]; s.Zb = None
    s.seg([(-1.7, 0, 3), (1.7, 0, 3)], [(-1.7, 0, -20), (1.7, 0, -20)], .9); s.seg([(0, 0, 3)], [(0, 0, -20)], .6, 0, (12, 9)); N = [(-1.6, 3.7, -13.5), (1.6, 3.4, -10.6), (-1.6, 3.5, -7.9), (1.6, 3.6, -5.2), (-1.6, 3.7, -2.4)]; Q = [np.array((.3, 2.2, -15.5))]
    path = smooth([(-1.0, 3.0, -14), (0, 1.5, -12.6), (1.05, 2.9, -11), (0, 1.35, -9.4), (-1.05, 2.75, -7.8), (0, 1.15, -6.1), (1.05, 2.6, -4.5), (0, .95, -2.7), (-.98, 2.35, -1.1), (-.55, 1.35, .1), (.18, 1.02, .95)], 700); k = np.linspace(1.2, 3.4, 700); [s.path(path + (0, e, 0), k * .55) for e in (-.014, -.005, .005, .014)]
    for p, j in zip([(-1.6, 4.6, -10.4), (1.6, 4.4, -7.4), (-1.6, 4.2, -4.0), (1.6, 4.0, -.4)], (210, 350, 490, 690)): [s.seg([p], [path[max(0, min(699, j + e))]], .9 if e == 0 else .30) for e in (-40, 0, 40)]
    c = s.pr([path[-1]])[0][0]; s.splat(np.repeat([c], 1, 0), 60.); s.lock(c, 34, 1.2)
def panther(s):   # the city, and what nobody was meant to see it under
    s.cam(-14, 13, 0, (0, -.62, 6.4), 860, (CX, H * .56), (3.6, 13)); r = s.r; fz = [(r.uniform(.5, 2.2), r.uniform(.5, 2.2), r.uniform(0, 6), r.uniform(.2, 1)) for _ in range(9)]
    def land(X, z): d = np.hypot(X, z); n = sum(w * np.abs(np.sin(a * X + b * z + p)) for a, b, p, w in fz) / 5; pk = sum(np.exp(-((X * 3.1 - k * 1.7 + z) % 5.3 - 2.6) ** 2 / .5) for k in (0,)) * .4; m = np.clip((d - 1.55) / 1.6, 0, 1); return m * (n * 1.15 + pk) * (1.1 if z < 0 else .42)
    X = np.linspace(-7, 5, 700); ridges(s, X, np.arange(3.0, -6.4, -.16), land, .72)
    q = 1.46; n = 230; i = np.arange(n) + .5; ph = np.arccos(1 - i / n); th = math.pi * (1 + 5 ** .5) * i; P = np.stack([np.cos(th) * np.sin(ph), np.cos(ph), np.sin(th) * np.sin(ph)], 1)
    from scipy.spatial import ConvexHull
    h = ConvexHull(np.vstack([P, P * (1, -1, 1)])); C = h.points[h.simplices].mean(1); C /= np.linalg.norm(C, axis=1)[:, None]; E = {}
    for j, t in enumerate(h.simplices): [E.setdefault(tuple(sorted((t[a], t[b]))), []).append(j) for a, b in ((0, 1), (1, 2), (0, 2))]
    J = np.array([v for v in E.values() if len(v) == 2]); A, B = C[J[:, 0]], C[J[:, 1]]; ok = (A[:, 1] > -.01) & (B[:, 1] > -.01); A, B = A[ok] * q, B[ok] * q; f = ((A + B) @ s.M.T)[:, 2] / 2 / q; s.seg(A, B, np.where(f > 0, .30 + 1.5 * (1 - np.clip(f, 0, 1)) ** 2.2, .10)); t = np.linspace(0, TAU, 200); [s.path(np.stack([q * g * np.cos(t), 0 * t, q * g * np.sin(t)], 1), k) for g, k in ((1, 1.8), (1.03, .8), (1.09, .4))]
    for x, z, w, hh, sh in [(0, -.05, .17, 1.12, 0), (-.34, .1, .13, .80, 1), (.32, .0, .13, .86, 1), (.60, .25, .12, .52, 0), (-.62, .30, .12, .58, 0), (-.12, .42, .13, .54, 1), (.24, .48, .11, .40, 0), (-.40, .66, .10, .30, 0), (.80, -.2, .10, .42, 0), (-.86, -.1, .10, .38, 0), (.50, .72, .10, .26, 0)]:
        D = [(w, 0), (w * .92, hh * .55), (w * .70, hh * .72), (w * .78, hh * .76), (w * .4, hh * .90), (.01, hh)]; y = np.linspace(0, hh, 16); qq = np.interp(y, [d[1] for d in D], [d[0] for d in D]); a = np.linspace(0, TAU, 30); [s.path(np.stack([x + e * np.cos(a), np.full(30, v), z + e * np.sin(a)], 1), .55) for v, e in zip(y, qq)]; [s.path(np.stack([x + qq * math.cos(u), y, z + qq * math.sin(u)], 1), .8) for u in np.arange(0, TAU, TAU / 6)]
VISHANTI = ((((-.959, .228), (-.889, .111), (-.754, -.008), (-.599, -.113), (-.406, -.202), (-.228, -.258), (-.044, -.268), (.143, -.244), (.334, -.184), (.528, -.090), (.726, .040), (1.002, .202)),
     ((-1.021, .082), (-.934, .037), (-.764, -.101), (-.593, -.227), (-.416, -.295), (-.235, -.333), (-.053, -.349), (.132, -.348), (.319, -.323), (.509, -.270), (.701, -.192), (1.000, -.073))),
    (((-.924, -.396), (-.796, -.402), (-.616, -.447), (-.436, -.480), (-.293, -.530), (-.190, -.596), (-.053, -.692), (.085, -.789), (.257, -.903), (.336, -.938)),
     ((-.878, -.482), (-.805, -.483), (-.624, -.517), (-.446, -.573), (-.302, -.611), (-.181, -.687), (-.079, -.764), (.002, -.868), (.065, -.974))),
    (((-.766, .653), (-.701, .491), (-.633, .260), (-.602, .035), (-.593, -.192), (-.607, -.446), (-.619, -.676), (-.635, -.792)),
     ((-.604, .789), (-.576, .587), (-.551, .339), (-.538, .112), (-.535, -.116), (-.537, -.391), (-.547, -.575), (-.571, -.795))),
    (((.535, .837), (.407, .672), (.215, .429), (.041, .189), (-.093, -.035), (-.202, -.278), (-.270, -.515), (-.317, -.750), (-.346, -.983)),
     ((.670, .718), (.504, .547), (.336, .354), (.165, .137), (.012, -.089), (-.123, -.313), (-.201, -.529), (-.242, -.740), (-.264, -.983))))   # the four bars, both edges of each, on a window of radius 1: measured off the film's own artwork of the room
def strange(s):   # the round window of the New York Sanctum, from inside: four bowed bars over panes that fan out from the middle, and what falls through it (owner, 31 December 2026, of the first one: "That is absolutely not the window of the Sanctum Sanctorum")
    s.cam(25, -4, 0, (.0, .0, 6), 985, (W * .735, H * .475)); a = np.linspace(0, TAU, 300); r = s.r; gz = -.16
    C = lambda q, z=0., t=a: np.stack([q * np.cos(t), q * np.sin(t), np.full(len(t), z)], 1)
    def edge(E):   # an edge, carried on until it meets the frame
        P = smooth(E, 120); g = lambda p, d: p + d * np.linspace(0, .16, 30)[:, None]; u, v = P[0] - P[4], P[-1] - P[-5]; P = np.vstack([g(P[0], u / np.linalg.norm(u))[:0:-1], P, g(P[-1], v / np.linalg.norm(v))[1:]]); P = P[np.hypot(P[:, 0], P[:, 1]) < 1.]; d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; t = np.linspace(0, d[-1], 120); return np.stack([np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1])], 1)
    Bz = [(edge(u), edge(v)) for u, v in VISHANTI]
    lit = lambda A, B: fine(s, A, B, lambda P: .19 * np.exp(-((np.hypot(P[:, 0], P[:, 1]) - 1.1) / .95) ** 2))   # the wall it's in, going out with the light
    for x in np.arange(-3.4, 3.5, .20): lit([(x, -1.8, -.02)], [(x, 1.8, -.02)]); lit([(-3.4, x * .5, -.02)], [(3.4, x * .5, -.02)])
    s.shut(C(1.20), .0)
    n = 60000; t = r.random(n) * TAU; q = np.sqrt(r.random(n)) * .97; s.pts(np.stack([q * np.cos(t), q * np.sin(t), np.full(n, gz)], 1), .16 + .42 * np.exp(-(q / .5) ** 2))   # the panes, lit from behind
    for q, k in ((.17, 1.3), (.195, .6), (.44, .7), (.56, 1.1), (.585, .5), (.88, .7), (.97, 1.)): s.path(C(q, gz), k)
    for i in range(24): u = i * TAU / 24 + .03; c = np.array((math.cos(u), math.sin(u))); s.seg([(*(c * .195), gz)], [(*(c * (.56 if i % 2 else .97)), gz)], .75); v = u + TAU / 48; c = np.array((math.cos(v), math.sin(v))); s.seg([(*(c * .585), gz)], [(*(c * .97), gz)], .45)
    for z in np.linspace(gz, .0, 7): s.path(C(1., z), .26)   # how deep it's set
    for i in range(72): u = i * TAU / 72; c = np.array((math.cos(u), math.sin(u))); s.seg([(*c, gz)], [(*c, 0)], .30)
    for q, z, k in ((1., .0, 2.0), (1.045, .02, 1.), (1.10, .02, .6), (1.17, .02, 1.5), (1.20, .0, .6)): s.path(C(q, z), k)
    for i in range(96): u = i * TAU / 96; c = np.array((math.cos(u), math.sin(u))); s.seg([(*(c * 1.10), .02)], [(*(c * 1.17), .02)], .35)
    for (u, v), z in zip(Bz, (.02, .035, .05, .065)):   # the bars: dark, thick, bright along both edges
        p3 = lambda P, z: np.c_[P, np.full(len(P), z)]; body = np.vstack([p3(u, z), p3(v[::-1], z)]); s.shut(np.vstack([p3(u, z - .07), p3(v[::-1], z - .07)]), .0); s.path(p3(u, z - .07), .7); s.path(p3(v, z - .07), .7); s.shut(body, .0)
        for e in (u, v): s.path(p3(e, z), 2.3)
        for i in range(0, 120, 4): s.seg([(*u[i], z)], [(*v[i], z)], .16)
def wanda(s):   # Westview, and the wall round it
    s.cam(-24, 34, 0, (0, -.10, 6.4), 900, (CX, CY)); r = s.r; q = 1.72; h = .74; c = np.radians(np.arange(6) * 60 + 30); V = np.stack([q * np.cos(c), q * np.sin(c)], 1); inside = lambda x, z, g=.9: all(cr(V[(i + 1) % 6] * g - V[i] * g, np.array((x, z)) - V[i] * g) > 0 for i in range(6))
    F = [((V[i] + V[(i + 1) % 6]) / 2, i) for i in range(6)]; depth = lambda i: (np.array((F[i][0][0], 0, F[i][0][1])) @ s.M.T)[2]
    def wall(i, k): A, B = V[i], V[(i + 1) % 6]; [s.seg([(A[0], y, A[1])], [(B[0], y, B[1])], k * (1.9 if y in (0, h) else r.choice((.16, .34, .62), p=(.5, .34, .16)))) for y in np.r_[0, np.arange(.022, h, .022), h]]; s.seg([(A[0], 0, A[1])], [(A[0], h, A[1])], k * 1.6)
    [wall(i, .8) for i in range(6) if depth(i) <= 0]
    for g in np.arange(-1.6, 1.7, .40):
        for ax in (0, 1): P = np.array([(g, t) if ax == 0 else (t, g) for t in np.linspace(-1.7, 1.7, 120)]); m = np.array([inside(*p) for p in P]); [s.seg([(a[0], 0, a[1])], [(b[0], 0, b[1])], .55) for a, b, u, v in zip(P, P[1:], m, m[1:]) if u and v]
    for x in np.arange(-1.6, 1.6, .20):
        for z in np.arange(-1.6, 1.6, .20):
            xx, zz = x + .10, z + .10
            if not inside(xx, zz, .84) or r.random() < .16: continue
            w, d, y = .062, .05, r.uniform(.05, .08); B = [(xx - w, zz - d), (xx + w, zz - d), (xx + w, zz + d), (xx - w, zz + d)]; [s.seg([(a[0], 0, a[1]), (a[0], y, a[1]), (a[0], 0, a[1])], [(a[0], y, a[1]), (b[0], y, b[1]), (b[0], 0, b[1])], .62) for a, b in zip(B, B[1:] + B[:1])]; R0, R1 = (xx - w, y + .055, zz), (xx + w, y + .055, zz); s.seg([R0, R0, R0, R1, R1], [R1, (xx - w, y, zz - d), (xx - w, y, zz + d), (xx + w, y, zz - d), (xx + w, y, zz + d)], .8)
    [wall(i, .62) for i in range(6) if depth(i) > 0]
    for i in range(12): t = r.uniform(0, TAU); d = r.uniform(1.95, 2.5); p = (d * math.cos(t), 0, d * math.sin(t)); c0 = s.pr([p])[0][0]; s.splat(c0 + r.normal(0, 1, (30, 2)), 1.); 
    t = np.linspace(0, TAU, 200); [s.path(np.stack([g * np.cos(t), 0 * t, g * np.sin(t)], 1), k, 0, False, (8, 8)) for g, k in ((2.1, .5), (2.5, .35))]
def bucky(s):   # the asset
    s.cam(-16, 8, 0, (.04, -.02, 6), 1190, (CX, CY)); A, B, D = np.array((-1.42, .60, -.05)), np.array((-.14, -.48, .0)), np.array((1.02, .06, .30)); lerp = lambda p, q, n: p + (q - p) * np.linspace(0, 1, n)[:, None]; an = np.linspace(0, TAU, 41)
    def limb(P, q, rings, k=1.):
        hull = [];  G, f = tube(s, P, q, 40, 0, 0, 1, 0); [s.shut(cv2.convexHull(s.pr(np.vstack([G[i], G[i + 1]]))[0].astype(np.float32))[:, 0], .0, True) for i in range(len(P) - 1)]; T = P[-1] - P[0]; T /= np.linalg.norm(T); m = len(P); shade = np.where(f > -.02, .20 + 1.25 * (1 - np.clip(f, 0, 1)) ** 2.2 + .30 * np.exp(-((f - .80) / .10) ** 2), 0)
        for i in range(m): s.path(G[i], .34 * k * shade[i])
        for i0, sl in rings:
            i = np.clip(np.round(i0 * (m - 1) + sl * np.cos(an + .6) * 3.4 + abs(sl) * 2.4 * np.cos(2 * an)).astype(int), 0, m - 1); Q = G[i, np.arange(41)]; v = f[i, np.arange(41)] > -.03; [s.path(Q + T * e, np.where(v, w, 0) * k) for e, w in ((0, 2.1), (.016, .8), (-.012, .5))]
        return G, f
    def seams(G, f, L): [s.path(G[int(a * (len(G) - 1)):int(b * (len(G) - 1)) + 1, j], 1.2) for a, b, j in L if f[int((a + b) / 2 * (len(G) - 1)), j] > .02]
    u = np.linspace(0, 1, 90); q = np.interp(u, [0, .06, .16, .30, .42, .60, .80, .92, 1], [.12, .27, .325, .315, .255, .245, .225, .200, .195]); P = lerp(A, B, 90); P[:, 1] += .05 * np.exp(-((u - .15) / .12) ** 2)
    G, f = limb(P, q, [(.10, .5), (.22, .8), (.36, 1.), (.48, .8), (.60, .8), (.72, .7), (.84, .6), (.94, .4)]); vis = [j for j in range(40) if f[50, j] > .25]; seams(G, f, [(.36, .48, vis[2]), (.48, .60, vis[len(vis) // 2]), (.60, .72, vis[3]), (.72, .84, vis[-3]), (.84, .94, vis[4]), (.36, .60, vis[-2])])
    P2 = lerp(B, D, 80); u = np.linspace(0, 1, 80); q2 = np.interp(u, [0, .10, .26, .42, .70, .90, 1], [.180, .215, .228, .212, .155, .125, .122]); G2, f2 = limb(P2, q2, [(.12, .4), (.26, .7), (.40, .7), (.53, .6), (.65, .5), (.77, .4), (.88, .3), (.97, .2)]); vis = [j for j in range(40) if f2[40, j] > .2]; seams(G2, f2, [(.12, .40, vis[len(vis) // 2]), (.26, .53, vis[2]), (.40, .65, vis[-3]), (.53, .77, vis[len(vis) // 2 - 1]), (.65, .88, vis[-2])])
    # the elbow's joint
    t = np.linspace(0, TAU, 60); c = B + np.array((.02, .02, .0)); vz = np.array((0, 0, 1.)) @ s.M; e1 = np.array((1, 0, 0.)); e1 -= vz * (e1 @ vz); e1 /= np.linalg.norm(e1); e2 = np.cross(vz, e1); C = lambda o, r0: o + r0 * (np.cos(t)[:, None] * e1 + np.sin(t)[:, None] * e2); o = c + vz * .20; s.shut(C(o, .125), .0); [s.path(C(o, r0), k) for r0, k in ((.125, 2.), (.105, .8), (.045, 1.5))]; [s.seg([o + .05 * (math.cos(g) * e1 + math.sin(g) * e2)], [o + .10 * (math.cos(g) * e1 + math.sin(g) * e2)], .8) for g in np.arange(0, TAU, TAU / 8)]
    # the fist
    T = (D - B) / np.linalg.norm(D - B); up = np.array((0, 1., 0)); up -= T * (up @ T); up /= np.linalg.norm(up); sd = np.cross(T, up); sd *= np.sign(sd @ vz); W0 = lambda x, y, z: D + T * x + up * y + sd * z
    palm = np.array([W0(.0, .115, .06), W0(.12, .165, .09), W0(.34, .20, .08), W0(.44, .17, .06), W0(.46, .0, .06), W0(.40, -.19, .07), W0(.18, -.17, .10), W0(.0, -.115, .06)]); s.shut(palm, .0); s.path(palm, 1.7, 0, True); s.path(palm * .5 + np.array([W0(.24, 0, .10)]) * .5, .4, 0, True)
    for i in range(4): y = .155 - i * .098; g = .078 - .006 * i; F = smooth([W0(.36 - .02 * i, y, .06), W0(.50 - .025 * i, y, .10), W0(.52 - .03 * i, y - .005, .22), W0(.40 - .02 * i, y - .01, .29), W0(.27 - .01 * i, y - .01, .27)], 26); limb(F, np.full(26, g * .66), [(.30, 0), (.62, 0)], .85)
    F = smooth([W0(.10, -.10, .16), W0(.20, -.15, .28), W0(.34, -.06, .36), W0(.42, .05, .34)], 24); limb(F, np.linspace(.066, .052, 24), [(.45, 0), (.75, 0)], .9)
    # its star
    i = 19; j = int(np.argmax(f[i] - .25 * np.abs(np.arange(41) - np.argmax(f[i])) * 0)); o = G[i, j]; ax = (B - A) / np.linalg.norm(B - A); nn = (o - P[i]); nn /= np.linalg.norm(nn); bx = np.cross(nn, ax); bx *= np.sign(bx[1]); ax2 = np.cross(bx, nn); ax2 *= np.sign(ax2[0]); S = star(.205, None, 5, math.pi / 2 - .0); wrap = lambda X: o + X[:, :1] * ax2 + X[:, 1:] * bx + nn * (.012 - (X[:, 1:] ** 2) * 1.4); E = np.vstack([a + (b - a) * np.linspace(0, 1, 9)[:-1, None] for a, b in zip(S, np.roll(S, -1, 0))]); s.shut(wrap(E), .0); s.path(wrap(E), 2.2, 0, True)
    for y in np.linspace(-.20, .20, 46):
        X = np.linspace(-.21, .21, 130); m = [cv2.pointPolygonTest((S * 1000).astype(np.float32), (float(x * 1000), float(y * 1000)), False) >= 0 for x in X]; Q = wrap(np.stack([X, np.full(130, y)], 1)); s.path(Q, np.where(m, 1.25, 0))
    p = s.pr([o + ax2 * .0 + bx * .23])[0][0]; s.seg2([p + (4, -4), p + (24, -30)], [p + (24, -30), p + (110, -30)], .8, 1); p = s.pr([c + vz * .2])[0][0]; s.ring(p, 27, .9, 1, dash=(30, 15))
def loki(s, C=None):   # what he left behind, and what's inside it
    s.cam(*(C or (-24, 5, -34, (.16, -.10, 6), 880, (CX, CY)))); O = smooth([(-.07, -.62), (-.10, -.34), (-.22, -.10), (-.27, .20), (-.16, .56), (.10, .92), (.50, 1.22), (.92, 1.36)], 80); I = smooth([(.92, 1.36), (.58, 1.10), (.34, .84), (.20, .56), (.16, .34)], 60); J = smooth([(.16, .34), (.28, .42), (.44, .60), (.56, .84), (.50, .52), (.38, .26), (.22, .04), (.12, -.20), (.09, -.40), (.07, -.62)], 90); P = np.vstack([O, I, J]); d = .055
    s.shut(np.c_[P, np.full(len(P), 0)], .0); [s.path(np.c_[P, np.full(len(P), z)], k, 0, True) for z, k in ((d, 1.9), (-d, .7))]; s.seg(np.c_[P[::6], np.full(len(P[::6]), d)], np.c_[P[::6], np.full(len(P[::6]), -d)], .6)
    for v in (.2, .4): Q = O * (1 - v) + np.vstack([J[::-1], I[::-1]])[np.linspace(0, 149, 80).astype(int)] * v; s.path(np.c_[Q, np.full(80, d + .02)], .7)
    y = np.linspace(-.62, -3.2, 90); tube(s, np.stack([0 * y, y, 0 * y], 1), np.where((np.arange(90) % 22) < 3, .085, .058), 18, .8, .7, 6, .0)
    c = np.array((-.02, .12, d + .03)); a = np.linspace(0, TAU, 60); s.B[2] *= 0; [s.path(c + np.stack([g * .105 * np.cos(a), g * .15 * np.sin(a), 0 * a + .03 * (1 - g)], 1), k, 2) for g, k in ((1, 2.6), (.72, 1.6), (.4, 1.6))]; n = 2600; t = s.r.random(n) * TAU; q = np.sqrt(s.r.random(n)); s.pts(c + np.stack([q * .10 * np.cos(t), q * .145 * np.sin(t), 0 * t], 1), 1.1, 2); [s.path(c + np.stack([g * np.cos(a), g * np.sin(a), 0 * a], 1), k) for g, k in ((.23, .9),)]
    c0 = s.pr([c])[0][0]; s.lock(c0, 52 if not C else 40, .9)
    for i in range(90): t = s.r.uniform(0, TAU); q0 = 34 + s.r.gamma(1.3, 14); q1 = q0 + s.r.gamma(1.4, 22); e = np.array((math.cos(t), math.sin(t))); s.seg2([c0 + e * q0], [c0 + e * q1], .5 * math.exp(-q0 / 70), 2)
    return dict(tint=((1., .055, .035), (1., .80, .72), (.12, .42, 1.)))
def tbolts(s):   # five of them, one vault, and only one way up
    s.cam(-33, 21, 0, (.05, .50, 6.4), 800, (CX, CY)); r = s.r; w = .36; X = np.linspace(-3.4, 3.0, 420); hgt = lambda x, z: .10 * np.sin(x * 1.7 + z) + .07 * np.sin(x * 3.9 - z * 2) + .05 * np.sin(x * 7 + z * 3) + .62
    for z in np.arange(-1.7, 1.75, .17):
        y = hgt(X, z); m = ~((np.abs(X) < w + .10) & (abs(z) < w + .10)); P = np.stack([X, y, np.full(420, z)], 1); [s.seg([a], [b], .55) for a, b, u, v in zip(P, P[1:], m, m[1:]) if u and v]
    sq = lambda y, w: np.array([(-w, y, -w), (w, y, -w), (w, y, w), (-w, y, w)])
    s.path(sq(.70, w + .10), 1.6, 0, True); s.path(sq(.70, w), 1.6, 0, True)
    for y in np.arange(.56, -1.26, -.13): s.path(sq(y, w), .8, 0, True)
    for i in range(4): s.seg([sq(.70, w)[i]], [sq(-1.3, w)[i]], 1.5)
    for g in (-.12, .12): s.seg([(g, .7, -w)], [(g, -1.3, -w)], .8)
    for y in np.arange(.66, -1.3, -.05): s.seg([(-.12, y, -w)], [(.12, y, -w)], .5)
    v, t0, b0 = 1.15, -1.30, -1.92
    for y, k in ((t0, 1.6), (b0, 1.6)): s.path(sq(y, v), k, 0, True)
    for i in range(4): s.seg([sq(t0, v)[i]], [sq(b0, v)[i]], 1.4)
    for g in np.arange(-v, v + .01, v / 6): s.seg([(g, b0, -v), (-v, b0, g)], [(g, b0, v), (v, b0, g)], .32)
    for g in np.arange(-v + .15, v, .2): s.path(np.array([(g, b0, -v), (g, b0 + .4, -v), (g + .13, b0 + .4, -v), (g + .13, b0, -v)]), .7)
    for i, (x, y, z) in enumerate(((.0, .20, .0), (.10, -.16, .08), (-.10, -.50, .0), (.06, -.86, -.05), (-.35, -1.66, .3), (.55, -1.7, .2))): c = s.pr([(x, y, z)])[0][0]; s.splat(np.array([c]), 46. if i != 4 else 14.); s.lock(c, 13, 1.1 if i != 4 else .5); 
    c = s.pr([(0, .20, 0)])[0][0]; s.seg2([c + (14, 0)], [c + (170, 0)], .7, 1, (5, 5)) 
def four(s):   # the ship that went up with four people in it
    s.cam(24, 10, -27, (.05, .0, 6), 900, (CX, CY)); D = [(.10, -1.02), (.20, -.98), (.29, -.80), (.40, -.40), (.44, -.02), (.42, .34), (.33, .74), (.20, 1.08), (.07, 1.30), (.0, 1.34)]; r = s.r
    for i in range(4): bolt
    for i in range(260): t = r.uniform(0, TAU); q0 = r.uniform(.02, .20); L = r.gamma(2.2, .42); s.seg([(q0 * math.cos(t), -1.04, q0 * math.sin(t))], [(q0 * (1 + L * .6) * math.cos(t), -1.04 - L, q0 * (1 + L * .6) * math.sin(t))], .55 * math.exp(-L * .5))
    def fin(t):
        d = np.array((math.cos(t), 0, math.sin(t))); P = [np.array((0, y, 0)) + d * q for q, y in ((.40, -.38), (.60, -.46), (.86, -.84), (.94, -1.24), (.88, -1.28), (.70, -1.00), (.30, -.84))]; P = np.array(P); Q = smooth(P[:4], 40); Q = np.vstack([Q, P[4], smooth(P[4:], 30)]); s.shut(Q, .0); s.path(Q, 1.5, 0, True); [s.seg([np.array((0, y, 0)) + d * (.42 + .05 * j)], [np.array((0, y - .30 - .03 * j, 0)) + d * (.42 + .10 * j)], .4) for j, y in enumerate(np.linspace(-.42, -.70, 5))]
    fs = [i * TAU / 4 + .5 for i in range(4)]; fz = lambda t: (np.array((math.cos(t), 0, math.sin(t))) @ s.M.T)[2]; [fin(t) for t in fs if fz(t) <= 0]
    a = np.linspace(0, TAU, 60); hull = s.pr(np.vstack([np.stack([q * np.cos(a), np.full(60, y), q * np.sin(a)], 1) for q, y in D]))[0]; s.shut(cv2.convexHull(hull.astype(np.float32))[:, 0], .0, True); turn(s, D, 200, .30, 70, .0, 16, .5); [fin(t) for t in fs if fz(t) > 0]
    for y, q, dd in ((.50, .13, .40), (.12, .10, .44)): o = np.array((0, y, 0)); d = s.M.T @ np.array((-.12, 0, 1)); d[1] = 0; d /= np.linalg.norm(d); uu = np.cross((0, 1, 0), d); P = o + d * dd + q * (np.cos(a)[:, None] * uu + np.sin(a)[:, None] * np.array((0, 1, 0))); s.shut(P, .0); s.path(P, 2.); s.path(o + d * dd + q * .75 * (np.cos(a)[:, None] * uu + np.sin(a)[:, None] * np.array((0, 1, 0))), .9)
    s.path([(0, 1.34, 0), (0, 1.60, 0)], 1.4)
    for i, (rr, inc, tw) in enumerate(((1.10, 62, 0), (1.10, -62, 0), (1.10, 90, 45), (1.10, 18, 70))): t = np.linspace(0, TAU, 200); Q = np.stack([rr * np.cos(t), 0 * t, rr * np.sin(t)], 1); ci, si, ct, st = math.cos(R(inc)), math.sin(R(inc)), math.cos(R(tw)), math.sin(R(tw)); Q = Q @ np.array([[1, 0, 0], [0, ci, si], [0, -si, ci]]) @ np.array([[ct, 0, st], [0, 1, 0], [-st, 0, ct]]); s.path(Q * 1.0, .34); p = s.pr(Q[[(40 + i * 47) % 200]])[0][0]; s.splat(np.array([p]), 26.); s.ring(p, 6, 1., 1, n=24)
    P = np.stack([r.uniform(W * .35, W, 260), r.uniform(0, H, 260)], 1); s.splat(P, r.gamma(1.1, .7, 260))
def daredevil(s):   # how he sees a roof: only where the sound has been
    s.cam(-24, 9, 0, (0, -1.28, 6.2), 830, (CX, H * .52), (4, 17)); r = s.r; src = np.array((-.9, .55, 1.9)); fn = lambda P: .10 + 3.6 * np.exp(-(((np.linalg.norm(P - src, axis=1)) % .74 - .37) / .075) ** 2) * np.exp(-np.linalg.norm(P - src, axis=1) / 6.5); A = []
    for i in range(-9, 10):
        for j in range(-13, -1): A.append((i * 1.12 + r.uniform(-.1, .1), j * 1.05, .9, .8, r.uniform(-.2, 1.3) if j > -5 else r.uniform(.2, 2.4)))
    A = np.array(A); A[:, 4] = np.maximum(A[:, 4], .08); s.front(A, .7); s.xr = .02; a, b = boxes(A); fine(s, a, b, fn); lit(s, A, r, .16); s.Zb = None
    for z in np.arange(-.5, 3.2, .16): fine(s, [(-3.6, 0, z)], [(3.2, 0, z)], fn)
    for x in np.arange(-3.6, 3.21, .16): fine(s, [(x, 0, -.5)], [(x, 0, 3.2)], fn)
    for y in (0, .26): fine(s, [(-3.6, y, -.5)], [(3.2, y, -.5)], lambda P: fn(P) + .35)
    o = np.array((.42, 0, .55)); T = [(o + (x, 0, z), o + (x * .86, .98, z * .86)) for x in (-.36, .36) for z in (-.36, .36)]; F2 = lambda P: fn(P) * 1.5 + .30; a = np.linspace(0, TAU, 90); C = lambda q, y: o + np.stack([q * np.cos(a), np.full(90, y), q * np.sin(a)], 1)
    for p, q in T: fine(s, [p], [q], F2)
    for y in (.33, .66): g = .36 * (1 - .14 * y / .98); V = [o + (x, y, z) for x, z in ((-g, -g), (g, -g), (g, g), (-g, g))]; fine(s, V, V[1:] + V[:1], F2)
    for (p, q), (p2, q2) in zip(T, T[1:] + T[:1]): fine(s, [p * .67 + q * .33], [p2 * .33 + q2 * .67], F2)
    hull = np.vstack([C(.44, .98), C(.44, 1.72), C(.02, 2.06)]); s.shut(cv2.convexHull(s.pr(hull)[0].astype(np.float32))[:, 0], .0, True); front = lambda P: ((P - o) * (1, 0, 1) @ s.M.T)[:, 2] > -.04
    for y in np.linspace(.98, 1.72, 9): P = C(.44, y); m = front(P); fine(s, P[:-1][m[1:]], P[1:][m[1:]], lambda P: fn(P) + (.5 if y in (.98, 1.72) else .1))
    for i in range(34): t = i * TAU / 34; p = o + (.44 * math.cos(t), .98, .44 * math.sin(t)); (fine(s, [p], [p + (0, .74, 0)], F2), fine(s, [p + (0, .74, 0)], [o + (0, 2.06, 0)], F2)) if front(np.array([p]))[0] else 0
    c = s.pr([src])[0][0]; [s.ring(c, q, k) for q, k in ((9, 1.4), (19, .9), (32, .5))]; s.splat(np.array([c]), 40.)
def shang(s):   # ten rings, one after another
    s.cam(-18, 10, 0, (-.28, .0, 6), 900, (CX, CY)); C = smooth([(3.3, .9, -3.6), (2.2, .62, -2.4), (1.1, .78, -1.5), (.05, .66, -.8), (-.72, .20, -.1), (-.45, -.42, .5), (.45, -.52, .9), (1.12, -.12, 1.4), (1.45, .20, 1.7)], 600); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; a = np.linspace(0, TAU, 72); r = s.r
    for g in range(5): o = r.normal(0, .035, 3); s.path(C + o + .02 * np.sin(np.linspace(0, 40, 600) + g)[:, None], np.linspace(.2, 1.3, 600) * (1.3 if g == 0 else .5))
    for i in range(10):
        j = int(np.interp((i + .62) / 10.4 * L[-1], L, np.arange(600))); t = C[min(599, j + 3)] - C[j - 3]; t /= np.linalg.norm(t); t = t + r.normal(0, .22, 3); t /= np.linalg.norm(t); u = np.cross(t, (0, 1, 0)); u /= np.linalg.norm(u); v = np.cross(t, u); q = .335; P = C[j] + q * (np.cos(a)[:, None] * u + np.sin(a)[:, None] * v); k = .75 + .07 * i
        G, f = tube(s, P, .062, 16, .42 * k, .62 * k, 8, .03, 2, 1.7)
        for e in (0,): s.path(P + .0, .5 * k)
    c = s.pr([C[-1]])[0][0]; s.splat(c + r.normal(0, 1, (200, 2)) * 6, .8)
def champions(s):   # the new ones, found one at a time
    P = {'star': (W * .735, H * .20), 'bolt': (W * .565, H * .40), 'bow': (W * .905, H * .36), 'heart': (W * .635, H * .72), 'wing': (W * .845, H * .70)}; P = {k: np.array(v) for k, v in P.items()}; K = list(P); r = s.r
    for i, a in enumerate(K):
        for b in K[i + 1:]: d = P[b] - P[a]; L = np.hypot(*d); d = d / L; s.seg2([P[a] + d * 48], [P[b] - d * 48], 1.0 if (a, b) in (('star', 'bolt'), ('star', 'bow'), ('bolt', 'heart'), ('bow', 'wing'), ('heart', 'wing')) else .32, 0, None if (a, b) in (('star', 'bolt'), ('star', 'bow'), ('bolt', 'heart'), ('bow', 'wing'), ('heart', 'wing')) else (4, 7))
    for k, c in P.items(): [s.ring(c, q, w) for q, w in ((34, 1.3), (39, .45))]; s.ticks(c, 42, 47, 40, .5); s.lock(c, 54, .7)
    def path(k, L, w=1.7): c = P[k]; [[s.seg2(c + np.array(l[:-1], float) + (0, e), c + np.array(l[1:], float) + (0, e), w) for e in (-.6, .6)] for l in L]
    st = star(22) * (1, -1); path('star', [np.vstack([st, st[:1]])]); path('star', [star(12) * (1, -1)], .5)
    path('bolt', [[(6, -23), (-13, 4), (-1, 4), (-7, 23), (14, -6), (2, -6), (6, -23)]]); t = np.linspace(-1.15, 1.15, 30); path('bow', [np.stack([-13 + 26 * np.cos(t) - 6, 22 * np.sin(t) / .91], 1), [(-8, -22), (-8, 22)], [(-20, 0), (20, 0)], [(12, -6), (20, 0), (12, 6)]])
    t = np.linspace(0, TAU, 60); path('heart', [np.stack([20 * np.sin(t) ** 3, -(16 * np.cos(t) - 6 * np.cos(2 * t) - 2.4 * np.cos(3 * t) - 1.2 * np.cos(4 * t))], 1)]); path('heart', [np.stack([8 * np.cos(t), 8 * np.sin(t) - 2], 1)], .8)
    path('wing', [[(0, 14), (-8, 0), (-24, -13), (-20, 2), (-9, 11), (0, 14), (9, 11), (20, 2), (24, -13), (8, 0), (0, 14)], [(0, 14), (0, -8)], [(-3, -16), (3, -16), (3, -10), (-3, -10), (-3, -16)]])
    for i in range(700): x, y = r.uniform(W * .42, W), r.uniform(0, H); s.splat(np.array([(x, y)]), r.gamma(1, .5))
def defenders(s):   # four cameras, four of them
    x0, y0, w, h, g = W * .525, 14, 268, 196, 12; B = [(x0 + i * (w + g), y0 + j * (h + g)) for j in (0, 1) for i in (0, 1)]; r = s.r; S = [Screen(3 + i) for i in range(4)]
    q = S[0]; c = np.array(B[0]) + (w * .40, h * .52); [q.ring(c, v, 1.5 * math.exp(-v / 130)) for v in range(8, 260, 17)]; [q.seg2([np.array(B[0]) + (x, h)], [np.array(B[0]) + (x, h * (.36 + .3 * abs(math.sin(x * 1.3))))], .5) for x in range(0, w, 9)]
    q = S[1]; c = np.array(B[1]) + (w * .5, h * .5); [q.ring(c, v, k) for v, k in ((84, 1.4), (76, .6), (58, 1.2), (52, .5), (24, 1.2))]; [q.seg2([c + 58 * np.array((math.cos(t), math.sin(t)))], [c + 40 * np.array((math.cos(t + 1.15), math.sin(t + 1.15)))], 1.1) for t in np.arange(0, TAU, TAU / 8)]; [q.seg2([c + 40 * np.array((math.cos(t + 1.15), math.sin(t + 1.15)))], [c + 40 * np.array((math.cos(t + 1.15 + TAU / 8), math.sin(t + 1.15 + TAU / 8)))], 1.1) for t in np.arange(0, TAU, TAU / 8)]; q.ticks(c, 88, 95, 60, .6)
    q = S[2]; b = np.array(B[2])   # what hit him, and what it looks like now
    for i in range(6):
        c = b + (54 + (i % 3) * 82 + (i // 3) * 34, 58 + (i // 3) * 80); t = np.linspace(0, TAU, 50); q.seg2(c + np.stack([25 * np.cos(t[:-1]) * (1 + .10 * np.sin(t[:-1] * 5 + i)), 22 * np.sin(t[:-1]) * (1 + .10 * np.sin(t[:-1] * 4 + i))], 1), c + np.stack([25 * np.cos(t[1:]) * (1 + .10 * np.sin(t[1:] * 5 + i)), 22 * np.sin(t[1:]) * (1 + .10 * np.sin(t[1:] * 4 + i))], 1), 1.4); [q.ring(c + (1, 1), v, .7) for v in (14, 7)]; [q.seg2([c + 9 * np.array((math.cos(u), math.sin(u)))], [c + (19 + 5 * math.sin(u * 5)) * np.array((math.cos(u), math.sin(u)))], .7) for u in np.arange(0, TAU, .52)]; [q.ring(c, v, .28, 0, 200, 340) for v in (34, 40)]
    q = S[3]; c = np.array(B[3]) + (w * .5, h * .52)   # the fist
    for i in range(420): t = r.uniform(0, TAU); v = 30 + r.gamma(1.6, 13); q.seg2([c + v * np.array((math.cos(t), .8 * math.sin(t)))], [c + (v + r.gamma(1.6, 16)) * np.array((math.cos(t), .8 * math.sin(t)))], .8 * math.exp(-(v - 30) / 40))
    F = [[(-27, -12), (-27, -20), (-22, -25), (-16, -25), (-13, -20), (-13, -4)], [(-13, -20), (-9, -27), (-2, -27), (1, -21), (1, -3)], [(1, -21), (5, -26), (12, -26), (15, -20), (15, -2)], [(15, -19), (19, -23), (25, -22), (27, -16), (27, 4)], [(-27, -12), (-30, -2), (-26, 12), (-17, 22), (-15, 32)], [(27, 4), (24, 16), (17, 23), (16, 32)], [(-27, -10), (-18, -5), (-2, -2), (6, 2), (8, 8), (3, 12), (-8, 10), (-18, 6)], [(8, 6), (15, 4), (27, 2)]]; q.shut([c + p for p in ((-30, -2), (-27, -22), (-14, -28), (14, -28), (27, -20), (27, 6), (16, 32), (-15, 32))], .0, True); [q.seg2(c + np.array(l[:-1], float) * 1.05 + (0, e), c + np.array(l[1:], float) * 1.05 + (0, e), 1.7) for l in F for e in (-.5, .5)]
    for q, (x, y) in zip(S, B): m = np.zeros((H * Z, W * Z), np.float32); m[int(y * Z):int((y + h) * Z), int(x * Z):int((x + w) * Z)] = 1; s.B += q.B * m; s.seg2([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], [(x + w, y), (x + w, y + h), (x, y + h), (x, y)], .8); [s.seg2([(x, v)], [(x + w, v)], .10) for v in np.arange(y + 3, y + h, 4)]; s.splat(np.array([(x + w - 14, y + 14)]) + r.normal(0, 1, (60, 2)) * 1.6, 1.6)
def punisher(s):   # his mark, off a scanner, a line at a time
    m = np.zeros((H * 2, W * 2), np.uint8); E = EMB['punisher']; k = 13.0; c = np.array((CX, CY + 6)) * 2; polys = [np.round(((np.array(p) - 32) * k + c) * 16).astype(np.int32) for p in E]; cv2.fillPoly(m, polys, 255, cv2.LINE_AA, 4); d = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 5); d = cv2.GaussianBlur(np.minimum(d, 90), (0, 0), 7); m2 = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.5); hgt = np.sqrt(np.maximum(d, 0)) * 2.9; x = np.arange(0, W, .5); X = np.minimum((x * 2).astype(int), W * 2 - 1); top = np.full(len(x), 1e9)
    for y in np.arange(H - 1, 4, -4.6): yi = min(int(y * 2), H * 2 - 1); z = hgt[yi, X]; v = m2[yi, X]; yy = y - z; vis = yy < top - .25; top = np.minimum(top, yy); P = np.stack([x, yy], 1); far = np.exp(-(np.abs(x - c[0] / 2) / 330) ** 2); kk = np.where(vis, .13 * far + v * (.75 + .55 * np.clip(z / 24, 0, 1)), 0); s.seg2(P[:-1], P[1:], kk[:-1]); s.seg2(P[:-1] + (0, .6), P[1:] + (0, .6), kk[:-1] * v[:-1] * .8)
def eternals(s):   # it had been there the whole time
    s.cam(-20, 23, 0, (0, -.30, 6.4), 940, (CX, H * .50), (4.4, 15)); r = s.r; X = np.linspace(-9, 7, 900); f = [(r.uniform(1.5, 9), r.uniform(0, 6), r.uniform(1, 4)) for _ in range(12)]; ridges(s, X, np.arange(3.0, -9, -.20), lambda x, z: -.62 + .020 * sum(np.sin(a * x + p + b * z) for a, p, b in f), .44)
    V = np.array([(-1.45, .66, -.72), (1.45, .66, -.72), (.0, .66, 1.50)]); h = .17; Lw = V * (.90, 1, .90) - (0, h, 0); lw2 = V * (.62, 1, .62) - (0, h + .12, 0)
    for P, Q in ((lw2, Lw), (Lw, V)): hull = cv2.convexHull(s.pr(np.vstack([P, Q]))[0].astype(np.float32))[:, 0]; s.shut(hull, .0, True); s.path(P, 1.3, 0, True); s.path(Q, 1.8, 0, True); s.seg(P, Q, 1.3); [s.path(P + (Q - P) * v, .4, 0, True) for v in np.linspace(.15, .85, 5)]
    ct = V.mean(0); a = np.linspace(0, TAU, 160); inn = lambda P: np.array([all(cr((V[(i + 1) % 3] - V[i])[[0, 2]], (p - V[i])[[0, 2]]) * sg > .05 for i in range(3)) for p in P]); sg = np.sign(cr((V[1] - V[0])[[0, 2]], (ct - V[0])[[0, 2]]))
    def on(P, k): m = inn(P); [s.seg([p], [q], k) for p, q, u, v in zip(P, P[1:], m, m[1:]) if u and v]
    for q, k in ((.12, 1.6), (.20, .9), (.34, 1.2), (.37, .5), (.56, .9), (.74, .6), (.95, .7)): on(ct + np.stack([q * np.cos(a), 0 * a + .003, q * np.sin(a)], 1), k)
    for i in range(12): t = i * TAU / 12; d = np.array((math.cos(t), 0, math.sin(t))); on(ct + d * np.linspace(.20 if i % 2 else .37, 1.2, 60)[:, None] + (0, .003, 0), .8)
    for i in range(6): t = i * TAU / 6 + .26; o = ct + .56 * np.array((math.cos(t), 0, math.sin(t))); on(o + np.stack([.09 * np.cos(a), 0 * a + .003, .09 * np.sin(a)], 1), .9)
    for i in range(240): b = r.dirichlet((1, 1, 1)); p = b @ lw2; L = r.gamma(2, .22); s.seg([p - (0, .02, 0)], [p - (0, min(L, 1.0), 0)], .20)
    x = np.linspace(-1.1, 1.1, 40)
def moon(s):   # the one he answers to
    c = np.array((CX + 4, CY - 6)); Rr = 178; r = s.r; n = 210000; P = r.normal(0, 1, (n, 3)); P /= np.linalg.norm(P, axis=1)[:, None]; P = P[P[:, 2] > 0]; L = np.array((-.86, .30, -.18)); L /= np.linalg.norm(L); N = P.copy()
    for i in range(170):
        q = r.normal(0, 1, 3); q /= np.linalg.norm(q); w = .016 + r.gamma(1.1, .030); d = np.arccos(np.clip(P @ q, -1, 1)) / w; g = (P * (P @ q)[:, None] - q) / np.maximum(np.sin(d * w), 1e-3)[:, None]; sl = np.where(d < 1, .95 * d, np.where(d < 1.6, -1.2 * (1.6 - d), 0)); N += g * sl[:, None] * -.62
    N /= np.linalg.norm(N, axis=1)[:, None]; lum = np.clip(N @ L, 0, 1); lim = np.clip(P @ L + .10, 0, 1); s.splat(c + P[:, :2] * (1, -1) * Rr, 1.25 * lum * np.clip(lim * 6, 0, 1) + .03); s.ring(c, Rr, .30); s.ring(c, Rr, 1.2, 0, 95, 232); s.ring(c, Rr + 16, .4, 0, dash=(3, 5)); s.ring(c, Rr + 16, 1.3, 0, 120, 200)
    for i in range(300): a = r.uniform(0, TAU); q = r.uniform(Rr + 24, 700); s.splat(np.array([c + q * np.array((math.cos(a), math.sin(a)))]), r.gamma(1, 1.1))
    A = [(W * .43, 60), (W * .475, 96), (W * .505, 82), (W * .53, 142), (W * .485, 172)]; s.seg2(A[:-1], A[1:], .55); [(s.splat(np.array([p]), 22.), s.ring(p, 5, .8, 1, n=20)) for p in A]
    q = Screen(1); q.cam(-28, 4, 0, (0, -.45, 7), 860, (CX - 20, H * .80), None)
    for x, z, w, h in ((-.2, -2.2, 1.55, 1.42), (1.65, -3.0, 1.45, 1.30), (-1.75, -1.2, .95, .86)):
        B = np.array([(x - w, 0, z - w), (x + w, 0, z - w), (x + w, 0, z + w), (x - w, 0, z + w)]) * (1, 1, 1); T = np.array((x, h, z)); al = s.B; qq = q.pr(np.vstack([B, [T]]))[0]; hh = cv2.convexHull(qq.astype(np.float32))[:, 0]; q.shut(hh, .0, True); s.shut(hh, .10, True)
        for i in range(4):
            a, b = B[i], B[(i + 1) % 4]; nn = np.cross(b - a, T - a); nn = nn * np.sign(nn @ ((a + b) / 2 - (x, 0, z)))
            if (nn @ q.M.T)[2] > 0: [q.seg([a + (T - a) * v], [b + (T - b) * v], .34 if v else .9) for v in np.linspace(0, .97, 30)]; q.seg([a, b], [T, T], 1.3)
    s.B += q.B
def werewolf(s):   # the last thing this camera saw
    r = s.r; n = 60000; y = np.round(r.uniform(0, H, n) / 3) * 3; x = r.uniform(0, W, n); s.splat(np.stack([x, y], 1), r.gamma(.7, .30, n)); [s.seg2([(0, v)], [(W, v)], .10) for v in range(0, H, 3)]
    c = np.array((W * .734, H * .43)); a = r.random(26000) * TAU; q = np.sqrt(r.random(26000)) * 150; P = c + np.stack([q * np.cos(a), q * np.sin(a)], 1); bl = np.sin(P[:, 0] * .035 + 1) * np.sin(P[:, 1] * .05) + .5 * np.sin(P[:, 0] * .09 + P[:, 1] * .07); s.splat(P, .62 + .40 * bl); s.ring(c, 150, .9)
    for i, (dx, L, w) in enumerate(((-150, .80, 15), (-60, 1.02, 22), (36, .98, 21), (128, .74, 14))):
        A = np.array((W * .80 + dx, H * .5 - 235 * L)); B = np.array((W * .665 + dx, H * .5 + 225 * L)); t = np.linspace(0, 1, 90); M = (A + B) / 2 + (26, 0); C = (1 - t)[:, None] ** 2 * A + 2 * ((1 - t) * t)[:, None] * M + t[:, None] ** 2 * B; d = np.gradient(C, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; nn = np.stack([-d[:, 1], d[:, 0]], 1); ww = w * np.sin(np.pi * np.clip(t, .0, 1)) ** .55 * (.75 + .25 * np.sin(t * 9 + i)); jr = np.repeat(r.normal(0, 1, 30), 3)[:90] * 2.6; E, F = C + nn * (ww + jr)[:, None], C - nn * (ww - jr[::-1])[:, None]; s.shut(np.vstack([E, F[::-1]]), .0, True)
        for P, k in ((E, 2.4), (F, 2.4)): [s.seg2(P[:-1] + (e, 0), P[1:] + (e, 0), k * .5) for e in (-.8, 0, .8)]
        for v in (.35, .7): s.seg2((E * v + F * (1 - v))[:-1], (E * v + F * (1 - v))[1:], .22)
        for j in range(46): u = r.integers(6, 84); g = r.choice((-1, 1)); p = (E if g > 0 else F)[u]; s.seg2([p], [p + nn[u] * g * r.gamma(1.4, 9) + (0, r.normal(0, 3))], .9)
def watcher(s):   # every world at once, and him looking
    r = s.r; c = np.array((W * .72, H * .47)); m = 17; an = np.sort(np.arange(m) * TAU / m + r.normal(0, .10, m)); from_ = lambda a, q: c + q * np.array((math.cos(a), .80 * math.sin(a))); K = [44, 118, 226, 470]; cell = []
    J = [[k * (1 + r.normal(0, .13)) for _ in range(m)] for k in K]
    for a in range(3):
        for i in range(m): j = (i + 1) % m; cell.append([from_(an[i], J[a][i]), from_(an[j], J[a][j]), from_(an[j], J[a + 1][j]), from_(an[i], J[a + 1][i])])
    for n, P in enumerate(cell):
        P = np.array(P); g = P.mean(0); P = g + (P - g) * .93; q = Screen(n); k = n % 6; bx = [P[:, 0].min(), P[:, 0].max(), P[:, 1].min(), P[:, 1].max()]
        if k == 0: [q.seg2([(bx[0] - 200, y)], [(bx[1] + 200, y + 60)], .7) for y in np.arange(bx[2] - 100, bx[3] + 60, 8)]
        elif k == 1: [q.ring(g + (20, 10), v, .8) for v in np.arange(6, 240, 11)]
        elif k == 2: [q.seg2([(x, bx[3] + 5)], [(x, bx[3] - r.uniform(.2, .8) * (bx[3] - bx[2]))], 1.) for x in np.arange(bx[0], bx[1], 5)]
        elif k == 3: q.splat(np.stack([r.uniform(bx[0], bx[1], 700), r.uniform(bx[2], bx[3], 700)], 1), r.gamma(1, .9, 700))
        elif k == 4: [q.seg2([(x, bx[2] - 60)], [(x + 130, bx[3] + 60)], .6) for x in np.arange(bx[0] - 200, bx[1] + 20, 12)]; [q.seg2([(x, bx[2] - 60)], [(x - 130, bx[3] + 60)], .6) for x in np.arange(bx[0], bx[1] + 220, 12)]
        else: [q.seg2([g], [g + 300 * np.array((math.cos(u), math.sin(u)))], .6) for u in np.arange(0, TAU, .16)]
        mk = np.zeros((H * Z, W * Z), np.uint8); cv2.fillPoly(mk, [np.round(P * Z).astype(np.int32)], 1); s.B += q.B * mk * (.52, .62, .8)[n // m]; s.seg2(P, np.roll(P, -1, 0), (1.5, 1.2, .9)[n // m])
    for q, k in ((34, 1.6), (29, .7), (12, 1.6)): s.ring(c, q, k)
    s.ticks(c, 14, 27, 40, .8); s.splat(c + r.normal(0, 1, (900, 2)) * 5, 1.3)
def sony(s):   # four arms, and nobody they belong to in the picture
    s.cam(-8, 5, 0, (0, .0, 6), 1000, (CX, CY)); B = np.array((.95, -1.9, -.9))
    for i, P in enumerate([[B, (-.2, -1.5, -.6), (-1.25, -1.0, -.2), (-1.72, -.20, .3), (-1.30, .30, 1.0)], [B, (.45, -.8, -1.), (-.10, .15, -.9), (-.55, .75, -.3), (-.42, .42, .6)], [B, (1.5, -1.0, -.8), (2.1, -.2, -.5), (1.85, .62, .1), (1.18, .52, .8)], [B, (.8, -1.2, -.1), (.42, -.75, .6), (.22, -.40, 1.1), (.40, -.18, 1.5)]]):
        C = smooth(P, 170); u = np.arange(170); q = .105 + .016 * (u % 6 < 3); q = q * np.interp(u, [0, 150, 169], [1.0, .86, .74]); hull = s.pr(C)[0]; 
        for j in range(0, 169, 3): w = q[j] * s.f / s.pr(C[j:j + 1])[1][0]; s.ring  # what's behind goes dark
        for a, b in zip(range(0, 164, 4), range(4, 170, 4)): p = s.pr(C[[a, b]])[0]; w = float(q[a] * s.f / s.pr(C[[a]])[1][0]); d = p[1] - p[0]; d = d / (np.hypot(*d) + 1e-6); nn = np.array((-d[1], d[0])) * w; s.shut([p[0] + nn, p[1] + nn, p[1] - nn, p[0] - nn], .0, True)
        tube(s, C, q, 22, .62, .34, 6, .0, 2, 1.5); e = C[-1]; t = C[-1] - C[-6]; t /= np.linalg.norm(t); t = t * .4 + np.array((-.15, .0, .9)) @ s.M; t /= np.linalg.norm(t); a1 = np.cross(t, (0, 1, 0)); a1 /= np.linalg.norm(a1); a2 = np.cross(t, a1); an = np.linspace(0, TAU, 40)
        for g in range(3):
            v = g * TAU / 3 + i * .7; d = math.cos(v) * a1 + math.sin(v) * a2; sd = np.cross(t, d); L = np.array([e + d * x + t * z for x, z in ((.06, .02), (.25, .10), (.33, .26), (.22, .44), (.27, .25), (.20, .15), (.06, .10))]); [s.path(L + sd * o, k, 0, True) for o, k in ((.045, 1.6), (-.045, 1.0))]; s.seg(L + sd * .045, L - sd * .045, .7)
        for q0, k in ((.085, 1.8), (.05, 1.4)): s.path(e + t * .07 + q0 * (np.cos(an)[:, None] * a1 + np.sin(an)[:, None] * a2), k)
        c = s.pr([e + t * .07])[0][0]; s.splat(c + s.r.normal(0, 1, (300, 2)) * 3.4, 1.5)
def foxmen(s):   # the room that finds them
    s.cam(-10, -6, 0, (0, .05, 3.3), 470, (CX, CY - 6), (1.6, 9)); q = 3.; r = s.r; a = np.linspace(0, TAU, 160); keep = lambda P: ((P @ s.M.T)[:, 2] < 1.2)
    for la in np.arange(-80, 81, 10): y, c = math.sin(R(la)) * q, math.cos(R(la)) * q; P = np.stack([c * np.cos(a), np.full(160, y), c * np.sin(a)], 1); s.path(P, np.where(keep(P), .85, 0))
    for lo in np.arange(0, 180, 9): P = np.stack([np.sin(a) * math.cos(R(lo)), np.cos(a), np.sin(a) * math.sin(R(lo))], 1) * q; s.path(P, np.where(keep(P) & (np.abs(P[:, 1]) < q * .97), .62, 0))
    for la in np.arange(-75, 76, 10):
        for lo in np.arange(4.5, 360, 9):
            if r.random() < .5: continue
            V = np.array([(math.cos(R(la + u)) * math.cos(R(lo + v)), math.sin(R(la + u)), math.cos(R(la + u)) * math.sin(R(lo + v))) for u, v in ((-3.6, -3), (3.6, -3), (3.6, 3), (-3.6, 3))]) * q * .985
            if keep(V).all(): s.path(V, .35, 0, True)
    n = 5200; P = r.normal(0, 1, (n, 3)); P /= np.linalg.norm(P, axis=1)[:, None]; th = np.arctan2(P[:, 2], P[:, 0]); land = np.sin(P[:, 1] * 5 + 1.2 * np.sin(th * 3)) + .8 * np.sin(th * 4 + P[:, 1] * 3) + .5 * np.sin(th * 9 - P[:, 1] * 7) > .55; P = P[land] * 1.95; s.pts(P, r.gamma(.8, 3.2, len(P)) * keep(P)); W0 = P[r.permutation(len(P))[:60]]; W0 = W0[keep(W0)]; [s.splat(np.array([p]), 26.) for p in s.pr(W0)[0]]
    y = -.62; w = .17; s.shut([(-w, y, 2.6), (w, y, 2.6), (w, y, -.0), (-w, y, -.0)], .0)
    for g in (-w, w): s.seg([(g, y, 2.6)], [(g, y, 0)], 1.8); s.seg([(g, y + .20, 2.6)], [(g, y + .20, 0)], 1.1); [s.seg([(g, y, z)], [(g, y + .20, z)], .9) for z in np.arange(0, 2.6, .26)]; s.seg([(g * .7, y - .16, 2.6)], [(g * .7, y - .16, 0)], .7)
    [s.seg([(-w, y, z)], [(w, y, z)], .5) for z in np.arange(0, 2.6, .087)]; P = np.stack([.42 * np.cos(a), np.full(160, y), .42 * np.sin(a) - .36], 1); s.shut(P, .0); [s.path(P + (0, o, 0), k) for o, k in ((0, 1.9), (-.05, .8), (.20, 1.1))]; [s.path((P - (0, y, -.36)) * g + (0, y, -.36), .6) for g in (.75, .5)]
    b = np.array((0, y, -.52)); s.path([b + (-.15, 0, 0), b + (-.12, .27, 0), b + (.12, .27, 0), b + (.15, 0, 0)], 1.5); t = np.linspace(0, math.pi, 30); s.path(np.stack([.11 * np.cos(t), y + .62 + .11 * np.sin(t), np.full(30, -.44)], 1), 1.8); s.path([(.11, y + .62, -.44), (.10, y + .70, -.60), (0, y + .74, -.7)], .8); s.path([(0, y + .27, -.52), (0, y + .73, -.44)], .8)
def prunedch(s):   # one file after another, struck off and gone
    r = s.r; w, h, g = 78, 92, 14; x0 = W * .40
    for j in range(4):
        for i in range(8):
            x, y = x0 + i * (w + g) + (j % 2) * 0, 12 + j * (h + g); u = np.clip((i + r.uniform(-.7, .7)) / 6.6 - (.10 * (j - 1.5)), 0, 1.25); q = Screen(i * 9 + j)
            E = [((0, 0), (w, 0)), ((w, 0), (w, h)), ((w, h), (0, h)), ((0, h), (0, 0))]; [q.seg2([np.array(a) + (x, y)], [np.array(b) + (x, y)], 1.2) for a, b in E]; c = np.array((x + w / 2, y + 32)); t = np.linspace(0, TAU, 40); q.ring(c, 13, 1.2, n=40); t = np.linspace(math.pi, TAU, 30); S = np.stack([x + w / 2 + 25 * np.cos(t), y + 66 + 17 * np.sin(t)], 1); q.seg2(S[:-1], S[1:], 1.2); q.seg2([S[0]], [S[-1]], 1.2); [q.seg2([(x + 12, y + v)], [(x + w - 12 - (v % 13) * 1.4, y + v)], .8) for v in (75, 82)]; [q.seg2([(x + 6, y + h - 8 + e)], [(x + w - 6, y + 8 + e)], 2.0) for e in (-.7, 0, .7)]
            sx = (np.arange(W * Z) / Z - x) / w; rng = np.random.default_rng(i * 31 + j); nz = cv2.resize(rng.random((H // 3, W // 3)).astype(np.float32), (W * Z, H * Z), interpolation=cv2.INTER_NEAREST); mk = (nz > np.clip((sx[None, :] - (1.15 - u * 1.5)) * 1.8, 0, 1)); s.B += q.B * mk * (1 - .35 * u)
            n = int(1500 * u); px = x + w * (1.05 - u * 1.2) + rng.gamma(1.4, 26 * u + 1, n); py = y + rng.random(n) * h - rng.gamma(1.2, 7, n) * u; s.splat(np.stack([px, py], 1), rng.gamma(1, .8, n) * (1 - .5 * min(u, 1)))
def twoearths(s):   # two of them, and nothing between
    r = s.r; a = np.linspace(0, TAU, 200); n3 = lambda P, o: sum(np.sin(P @ np.array(k) + p + o) * w for k, p, w in (((2.1, 1.3, -.7), 1.1, 1.), ((-1.2, 2.6, 1.9), .4, .8), ((3.7, -2.2, 2.9), 2.2, .55), ((-5.1, 4.3, 3.1), .7, .38), ((8.2, 6.1, -7.3), 1.9, .22)))
    c0 = np.array((W * .745, H * .46)); q = 1.0; A, B = c0 + (-122, 22), c0 + (122, -22); M = (A + B) / 2
    for i, c in enumerate((A, B)):
        s.cam((24, 70)[i], (20, -14)[i], (0, 24)[i], (0, 0, 6), 960, tuple(c)); n = 60000; g = np.arange(n) + .5; ph = np.arccos(1 - 2 * g / n); th = math.pi * (1 + 5 ** .5) * g; P = np.stack([np.cos(th) * np.sin(ph), np.cos(ph), np.sin(th) * np.sin(ph)], 1); v = n3(P * 1.25, i * .0); fr = (P @ s.M.T)[:, 2]; xy = s.pr(P)[0]; nr = np.exp(-(np.hypot(*(xy - M).T) / 95) ** 2); k = np.where(fr > 0, 1., .10) * (.45 + 2.2 * nr); s.pts(P[v > .25], (.42 * k)[v > .25]); e = np.abs(v - .25) < .05; s.pts(P[e], (1.5 * k)[e])
        for la in range(-75, 90, 15): y, cc = math.sin(R(la)), math.cos(R(la)); Q = np.stack([cc * np.cos(a), np.full(200, y), cc * np.sin(a)], 1); s.path(Q, np.where((Q @ s.M.T)[:, 2] > 0, .34, .05))
        for lo in range(0, 180, 15): Q = np.stack([np.cos(a) * math.cos(R(lo)), np.sin(a), np.cos(a) * math.sin(R(lo))], 1); s.path(Q, np.where((Q @ s.M.T)[:, 2] > 0, .34, .05))
        s.ring(c, 162, .8)
    d = (B - A) / np.hypot(*(B - A)); nn = np.array((-d[1], d[0]))
    for i in range(300): h = r.normal(0, 60); p = M + nn * h + d * r.normal(0, 4); s.seg2([p], [p + nn * np.sign(h) * r.gamma(1.6, 16) + d * r.normal(0, 14)], .8 * math.exp(-abs(h) / 60))
    s.splat(M + nn * r.normal(0, 46, (5000, 1)) + d * r.normal(0, 3.4, (5000, 1)), .8); s.lock(M, 58, .9); [s.seg2([p + nn * 176], [M + nn * 176 + g], .6, 1) for p, g in ((A, d * -12), (B, d * 12))]
EMB = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'emb.json')))
# ---- the four archives: the place or the thing itself ----
def arep(s):   # a street, afterwards
    s.cam(-34, 33, 0, (.0, -.28, 7.0), 930, (CX, CY), (4, 12)); r = s.r; A = []; hole = lambda x, z: np.hypot(x + .1, z - .2)
    for i in range(-7, 8):
        for j in range(-8, 5):
            for q in (-.21, .21): x, z = i * .98 + r.uniform(-.05, .05), j * .92 + q; d = hole(x, z); A.append((x, z, r.uniform(.46, .66), .29, (r.gamma(3, .20) + .24) * np.clip((d - .85) / 1.7, 0, 1) * (1 if z < .6 else .42) + .02))
    A = np.array(A); A = A[(hole(A[:, 0], A[:, 1]) > 1.12) & (A[:, 4] > .06)]; s.front(A, .5); s.xr = .02; near = hole(A[:, 0], A[:, 1]) < 2.3
    for (x, z, w, d, h), nr in zip(A, near):
        P = np.array([(x - w / 2, z - d / 2), (x + w / 2, z - d / 2), (x + w / 2, z + d / 2), (x - w / 2, z + d / 2)]); hh = h * np.array([1., 1, 1, 1]) if not nr else h * r.uniform(.35, 1.1, 4); lean = r.normal(0, .10, 2) * nr; B, T = np.c_[P[:, 0], np.zeros(4), P[:, 1]], np.c_[P[:, 0] + lean[0], hh, P[:, 1] + lean[1]]
        s.path(B, .3, 0, True); s.seg(B, T, .6); k = .8 if not nr else 1.6
        for a, b in zip(T, np.roll(T, -1, 0)):
            if nr: t = np.linspace(0, 1, 9)[:, None]; Q = a + (b - a) * t; Q[1:-1, 1] += r.normal(0, .055, 7); s.path(Q, k)
            else: s.seg([a], [b], k)
        for v in np.arange(.14, h * .9, .14): s.path(np.c_[P[:, 0] + lean[0] * v / max(h, .1), np.full(4, v), P[:, 1] + lean[1] * v / max(h, .1)], .16, 0, True)
    s.Zb = None; a = np.linspace(0, TAU, 160)
    for q, y, k in ((.96, .03, 1.5), (.84, -.10, .9), (.66, -.22, .8), (.44, -.31, .7), (.20, -.36, .7)): wob = 1 + .07 * np.sin(a * 5 + q * 9) + .04 * np.sin(a * 11 - q * 7); s.path(np.stack([-.1 + q * wob * np.cos(a), y + .02 * np.sin(a * 9), .2 + q * wob * np.sin(a)], 1), k)
    for i in range(30): t = r.uniform(0, TAU); s.path(np.array([(-.1 + q * math.cos(t + r.normal(0, .06)), .02, .2 + q * math.sin(t + r.normal(0, .06))) for q in np.linspace(.98, r.uniform(1.2, 2.2), 7)]), .8)
    n = 15000; y = r.gamma(1.9, .50, n); q = (.14 + .20 * y) * r.normal(0, 1, n); g = r.uniform(0, TAU, n); s.pts(np.stack([-.1 + q * np.cos(g) + .16 * y + .10 * np.sin(y * 3), y - .3, .2 + q * np.sin(g)], 1), .62 * np.exp(-y / 1.7)); c = s.pr([(-.1, -.2, .2)])[0][0]; s.lock(c, 104, .8)
def acp(s):   # the Compound, from the air
    s.cam(-38, 27, 0, (0, -.35, 6.6), 900, (CX, CY), (4, 13)); r = s.r
    def hall(x, z, w, d, h, arc=.0, n=22, k=1.):   # a long hall, flat or with a curved roof
        t = np.linspace(-1, 1, 25); prof = np.stack([t * w / 2, h + arc * (1 - t ** 2)], 1); hull = [(x + a, b, z + c) for c in (-d / 2, d / 2) for a, b in [*prof, (-w / 2, 0), (w / 2, 0)]]; s.shut(cv2.convexHull(s.pr(hull)[0].astype(np.float32))[:, 0], .0, True)
        for c in np.linspace(-d / 2, d / 2, n): s.path(np.c_[x + prof[:, 0], prof[:, 1], np.full(25, z + c)], k * (1.4 if abs(c) > d / 2 - .01 else .42))
        for a, b in prof[::4]: s.seg([(x + a, b, z - d / 2)], [(x + a, b, z + d / 2)], k * (1.4 if abs(a) > w / 2 - .01 else .5))
        for c in np.linspace(-d / 2, d / 2, n): s.seg([(x + w / 2, 0, z + c)], [(x + w / 2, h, z + c)], k * .7) if s.M[2, 0] > 0 else s.seg([(x - w / 2, 0, z + c)], [(x - w / 2, h, z + c)], k * .7)
        f = z + d / 2; P = np.array([(x - w / 2, 0, f), (x + w / 2, 0, f)]); s.seg([P[0]], [P[1]], k * 1.3); [s.seg([(x + a, 0, f)], [(x + a, h + arc * (1 - (2 * a / w) ** 2), f)], k * .6) for a in np.linspace(-w / 2, w / 2, 11)]; [s.seg([(x - w / 2, v, f)], [(x + w / 2, v, f)], k * .5) for v in np.arange(.09, h, .09)]; sx = w / 2 if s.M[2, 0] > 0 else -w / 2; [s.seg([(x + sx, v, z - d / 2)], [(x + sx, v, z + d / 2)], k * .45) for v in np.arange(.09, h, .09)]; s.seg([(x + sx, 0, z - d / 2)], [(x + sx, 0, z + d / 2)], k * 1.3)
    for g in np.arange(-3.6, 3.7, .3): s.seg([(g, 0, -3)], [(g, 0, 3)], .15); s.seg([(-3.6, 0, g)], [(3.6, 0, g)], .15)
    hall(-1.05, -1.1, 1.5, 1.2, .42, .30, 20); hall(.75, -1.0, 1.9, .8, .34); hall(.55, -.98, .9, .55, .62); hall(1.35, .35, .7, 1.7, .30); hall(1.35, .1, .5, .6, .46)
    a = np.linspace(0, TAU, 120); C = lambda x, z, q: np.stack([x + q * np.cos(a), np.full(120, .004), z + q * np.sin(a)], 1); [s.path(C(-.25, .75, q), k) for q, k in ((.62, 1.6), (.56, .7), (.30, .9))]; [s.seg([(-.25 + .30 * math.cos(t), .004, .75 + .30 * math.sin(t))], [(-.25 + .56 * math.cos(t), .004, .75 + .56 * math.sin(t))], .7) for t in np.arange(0, TAU, TAU / 12)]; [s.path(np.array([(x, .005, z) for x, z in P]), 1.5) for P in ([(-.40, .92), (-.25, .56), (-.10, .92)], [(-.36, .80), (-.12, .80)])]
    for P in ([(.40, .6), (1.0, .6)], [(-.25, .12), (-.25, -.5)], [(-1.6, 1.5), (3.2, 1.5)], [(-1.6, 1.62), (3.2, 1.62)]): s.path(np.array([(x, .003, z) for x, z in P]), .9)
    for i in range(210): t = r.uniform(0, TAU); q = r.uniform(2.2, 3.7); x, z = q * math.cos(t), q * math.sin(t); h = r.uniform(.12, .24); s.seg([(x - .05, .03, z), (x + .05, .03, z), (x, 0, z)], [(x, h, z), (x, h, z), (x, .04, z)], .5)
def araft(s):   # the prison, up for air
    s.cam(-24, 21, 0, (0, -.30, 6.4), 900, (CX, CY - 4), (4.2, 14)); r = s.r; X = np.linspace(-9, 7, 900); f = [(r.uniform(1.5, 10), r.uniform(0, 6), r.uniform(1, 5)) for _ in range(12)]; ridges(s, X, np.arange(3.2, -8, -.17), lambda x, z: .024 * sum(np.sin(a * x + p + b * z) for a, p, b in f) + .10 * np.exp(-((np.hypot(x, z) - 1.75) / .16) ** 2), .55); a = np.linspace(0, TAU, 200); C = lambda q, y: np.stack([q * np.cos(a), np.full(200, y), q * np.sin(a)], 1)
    T = [(1.52, 0., .26), (1.30, .26, .44), (1.06, .44, .56)]
    for q, y0, y1 in T:
        s.shut(cv2.convexHull(s.pr(np.vstack([C(q, y0), C(q, y1)]))[0].astype(np.float32))[:, 0], .0, True); s.path(C(q, y1), 1.7); s.path(C(q * .975, y1), .6); P = C(q, y0); fr = ((P / q) @ s.M.T)[:, 2] > -.05; s.path(P, np.where(fr, 1.2, 0)); n = 60
        for i in range(n):
            t = i * TAU / n; d = np.array((math.cos(t), 0, math.sin(t)))
            if (d @ s.M.T)[2] > -.05: s.seg([d * q + (0, y0, 0)], [d * q + (0, y1, 0)], .7); (s.path(np.array([(q * math.cos(t + u), y0 + (y1 - y0) * v, q * math.sin(t + u)) for u, v in ((.02, .25), (.08, .25), (.08, .7), (.02, .7))]), .8, 0, True) if i % 2 else 0)
    [s.path(C(q, .561), k) for q, k in ((.92, .5), (.72, 1.4), (.68, .6))]
    for i in range(12): t = i * TAU / 12; d = np.array((math.cos(t), 0, math.sin(t))); s.seg([d * .72 + (0, .561, 0)], [d * 1.04 + (0, .561, 0)], .8)
    s.shut(C(.68, .561), .0); [s.path(C(.68 - .02 * i, .56 - .11 * i), .8 - .07 * i) for i in range(9)]
    for g in (-1, 1):   # the doors over it, open
        H0 = [np.array((.68 * math.cos(t) * 1., .561, .68 * math.sin(t))) for t in np.linspace(-math.pi / 2, math.pi / 2, 30)]; P = np.array(H0) * (g, 1, 1); piv = P[:, 0] * 0; ang = math.radians(118); x = P[:, 0] * g; Q = np.stack([g * (.70 + .0 * x - (x) * math.cos(ang) * 1.0 * 0 + (.68 - x) * math.cos(ang) * -.0 + x * .42), .561 + (.68 - np.abs(P[:, 2]) * 0 - (.68 - x)) * .82, P[:, 2]], 1); s.shut(Q, .0); s.path(Q, 1.4, 0, True); [s.seg([Q[j]], [(Q[0] + (Q[-1] - Q[0]) * (j / 29))], .4) for j in range(3, 28, 3)]
    for x, z, h in ((1.2, -.35, .7), (-1.15, .30, .5)): s.seg([(x, .44, z)], [(x, .44 + h, z)], 1.4); [s.seg([(x - .06, .44 + v, z)], [(x + .06, .44 + v, z)], .8) for v in np.linspace(.1, h, 5)]
    c = s.pr([(1.2, 1.14, -.35)])[0][0]; s.splat(np.repeat([c], 1, 0), 60.); s.ring(c, 9, .9, 1, n=30)
def acoll(s):   # what was taken, in its case
    s.cam(-27, 11, 0, (.05, .06, 6), 950, (CX, CY), (4.6, 10.5)); r = s.r
    def case(x, z, k, hh=1.30):
        w = .52; y0, y1 = -.62, -.62 + hh; B = np.array([(x - w, z - w), (x + w, z - w), (x + w, z + w), (x - w, z + w)]); P = lambda y, g=1: np.c_[(B[:, 0] - x) * g + x, np.full(4, y), (B[:, 1] - z) * g + z]; s.shut(cv2.convexHull(s.pr(np.vstack([P(-1.6, 1.12), P(y0, 1.12)]))[0].astype(np.float32))[:, 0], .0, True)
        for y, g, kk in ((y0, 1.12, 1.6), (y0 - .09, 1.12, 1.), (-1.6, 1.0, .8)): s.path(P(y, g), k * kk, 0, True)
        s.seg(P(y0 - .09, 1.0), P(-1.6, 1.0), k * .9); [s.path(P(y, 1.), k * .3, 0, True) for y in np.arange(-1.55, y0 - .1, .10)]
        for g in (1., .965): s.path(P(y1, g), k * (1.6 if g == 1 else .6), 0, True); s.path(P(y0, g), k * .9, 0, True); s.seg(P(y0, g), P(y1, g), k * (1.4 if g == 1 else .5))
        a, b = B[3], B[2]; [s.seg([(x - w + u, y1 - .05 - v, z + w)], [(x - w + u + .30, y1 - .05 - v + .30, z + w)], k * .35) for u, v in ((.08, .5), (.14, .62), (.5, .9))]
        return y0
    for x, z in ((1.75, -2.4), (-1.75, -2.4), (0.0, -2.9), (2.4, -.4)): case(x, z, .42)
    y0 = case(0, 0, 1.); t = np.linspace(0, TAU, 80); [s.path(np.stack([q * np.cos(t), np.full(80, y0 + .02), q * np.sin(t)], 1), k) for q, k in ((.34, 1.1), (.28, .5))]
    c = np.array((0, y0 + .66, 0)); e = .20; g = math.radians(28); Rm = np.array([[math.cos(g), 0, math.sin(g)], [0, 1, 0], [-math.sin(g), 0, math.cos(g)]]); V = np.array([(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]) * e; E = [(i, j) for i in range(8) for j in range(i) if abs(V[i] - V[j]).sum() < e * 2.1]
    for sc, k in ((1., 2.4), (.62, .9)): Q = V * sc @ Rm.T + c; [s.seg([Q[i]], [Q[j]], k, 2) for i, j in E]
    p = r.uniform(-1, 1, (5200, 3)) * e @ Rm.T + c; s.pts(p, .75, 2); c0 = s.pr([c])[0][0]
    for i in range(110): t = r.uniform(0, TAU); q0 = 44 + r.gamma(1.3, 14); u = np.array((math.cos(t), math.sin(t))); s.seg2([c0 + u * q0], [c0 + u * (q0 + r.gamma(1.4, 20))], .42 * math.exp(-q0 / 90), 2)
    return dict(tint=((1., .055, .035), (1., .80, .72), (.12, .42, 1.)))
IDS = dict(arep='a-reports', acp='a-compound', araft='a-raft', acoll='a-coll', avengers='the-avengers', ironman='iron-man', cap='captain-america', thor='thor', widow='black-widow', hawkeye='hawkeye', hulk='hulk', fury='nick-fury', carrier='s-h-i-e-l-d', carol='captain-marvel', antman='ant-man-the-wasp', guardians='guardians-of-the-galaxy', spiderman='spider-man', panther='black-panther-wakanda', strange='doctor-strange-wong', wanda='wanda-vision', bucky='falcon-winter-soldier', loki='loki-the-tva', tbolts='the-thunderbolts', four='the-fantastic-four', daredevil='daredevil', shang='shang-chi-the-ten-rings', champions='the-champions', defenders='the-defenders', punisher='the-punisher', eternals='eternals', moon='moon-knight', werewolf='werewolf-by-night', watcher='the-watcher', sony='the-sony-spider-men', foxmen='the-fox-men', prunedch='pruned-characters', twoearths='incursions')
if __name__ == '__main__':
    import files, apart; globals().update({k: getattr(m, k) for m in (files, apart) for k in m.NEW})
    os.makedirs(sys.argv[1], exist_ok=True)
    for i in sys.argv[2:] or IDS: s = Screen(sum(map(ord, i)) % 97); kw = globals()[i](s) or {}; s.out(f'{sys.argv[1]}/{IDS[i] if IDS[i][:2] == "a-" else "cx-" + IDS[i]}.png', **kw); print(i, end=' ', flush=True)
