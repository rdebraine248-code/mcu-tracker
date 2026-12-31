# the second half of the characters: python3 places_b.py OUT [q] name...
import sys, os; sys.path.append(os.path.join(os.environ.get("SCRATCH", "/tmp/claude-0/s/012384828940/scratchpad"), "pysk")); import sat, places; from sat import *; from places import *
P = places.P; P.clear(); run = places.run; bez, arc, Rz, noise2 = places.bez, places.arc, places.Rz, sat.noise2

sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
def put(g, x, y, a=0, k=1.): return sa.translate(sa.rotate(sa.scale(g, k, k, origin=(0, 0)), a, origin=(0, 0)), x, y)
def Mz(x, y, z=0, a=0, k=1.): return Rz(a) * k, np.array([x, y, z], float)   # for side(): stand a cut-out somewhere, turned
class turned:   # whatever is built inside it is turned a degrees about its own foot and set down at (x, y, z)
    def __init__(s, sc, x, y, z=0, a=0, k=1.): s.s, s.M, s.t = sc, Rz(a) * k, np.array([x, y, z], float)
    def __enter__(s): s.n = {k: len(m.v) for k, m in s.s.m.items()}; s.l = len(s.s.lights)
    def __exit__(s, *a):
        for q in s.s.lights[s.l:]: q['position'] = [float(c) for c in s.M @ np.array(q['position'], float) + s.t]
        for k, m in s.s.m.items():
            for i in range(s.n.get(k, 0), len(m.v)): m.v[i] = (np.asarray(m.v[i], float) @ s.M.T + s.t).astype(np.float32)
def gable(s, k, x, y, z, w, d, h, over=.6, along='x', t=.35):   # a pitched roof, w by d, its ridge along x or y
    o = over
    if along == 'x': a, b = (w / 2 + o), (d / 2 + o); R = [(x - a, y), (x + a, y)]; E = [[(x - a, y + q * b), (x + a, y + q * b)] for q in (-1, 1)]
    else: a, b = (d / 2 + o), (w / 2 + o); R = [(x, y - a), (x, y + a)]; E = [[(x + q * b, y - a), (x + q * b, y + a)] for q in (-1, 1)]
    dz = h * o / (b - o) if b > o else 0
    for e in E: s.m[k].quad((*R[0], z + h), (*R[1], z + h), (*e[1], z - dz), (*e[0], z - dz)); s.m[k].quad((*R[0], z + h - t), (*R[1], z + h - t), (*e[1], z - dz - t), (*e[0], z - dz - t)); s.m[k].quad((*e[0], z - dz), (*e[1], z - dz), (*e[1], z - dz - t), (*e[0], z - dz - t)); [s.m[k].quad((*R[i], z + h), (*e[i], z - dz), (*e[i], z - dz - t), (*R[i], z + h - t)) for i in (0, 1)]
def gend(s, k, x, y, z, w, h, along='x', off=0.):   # the wall under a gable
    if along == 'x': s.m[k].add([(x + off, y - w / 2, z), (x + off, y + w / 2, z), (x + off, y, z + h)], [[0, 1, 2]])
    else: s.m[k].add([(x - w / 2, y + off, z), (x + w / 2, y + off, z), (x, y + off, z + h)], [[0, 1, 2]])
def lampost(s, x, y, z, h=4.5, p=60, k='neon'): s.tube('iron', [(x, y, z), (x, y, z + h)], .09, 6); s.m[k].add(I1[0] * .32 + (x, y, z + h + .2), I1[1]); (p and s.lamp(x, y, z + h + .8, p))

def UV(u, v): return (.9135 * u - .4067 * v, .4067 * u + .9135 * v)   # u: to the right in the picture, v: away into it
def ribbon(s, k, P, w, fn, lift=.4, step=3.):   # a road or path that lies on the land
    L = sg.LineString(P); n = max(2, int(L.length / step)); Q = np.array([L.interpolate(t, normalized=True).coords[0] for t in np.linspace(0, 1, n)])[:, :2]; T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; N = np.c_[-T[:, 1], T[:, 0]] * w / 2; A, B = Q + N, Q - N; z = np.maximum(fn(A[:, 0], A[:, 1]), fn(B[:, 0], B[:, 1])) + lift; i = np.arange(n - 1); s.m[k].add(np.r_[np.c_[A, z], np.c_[B, z]], np.r_[np.c_[i, i + n, i + n + 1], np.c_[i, i + n + 1, i + 1]])
def car(s, x, y, z, a, r, lights=False, k=1.):   # a parked car close enough to see its shape: bonnet, glass, roof, wheels
    c = 'carA' if r.random() < .72 else 'carB'; van = r.random() < .3; M = (Rz(a) * k, np.array([x, y, z], float)); put3 = lambda P: np.asarray(P, float) @ M[0].T + M[1]; h = 1.72 if van else 1.46; b0, b1, t0, t1 = (-2.2, 1.35, -2.0, .55) if van else (-1.75, 1.05, -1.2, .25)
    s.side(c, [(-2.28, .34), (2.2, .34), (2.32, .52), (2.26, .80), (1.25, .99), (-1.8, 1.02), (-2.28, .94)], -.9, .9, M); B = [(b0, -.83, 1.), (b1, -.83, 1.), (b1, .83, 1.), (b0, .83, 1.)]; T = [(t0, -.68, h), (t1, -.68, h), (t1, .68, h), (t0, .68, h)]; [s.m['pane'].quad(*put3([B[i], B[(i + 1) % 4], T[(i + 1) % 4], T[i]])) for i in range(4)]; s.m[c].quad(*put3([(q[0], q[1] * 1.02, h + .02) for q in T])); [s.tube(c, put3([(u, q * .83, 1.), (w, q * .69, h)]), .05 * k, 4, cap=False) for q in (-1, 1) for u, w in ((b0, t0), (b1, t1), ((b0 + b1) / 2, (t0 + t1) / 2))]
    [s.tube('iron', put3([(u, q * .78, .33), (u, q * .93, .33)]), .34 * k, 10) for u in (-1.42, 1.42) for q in (-1, 1)]
    if lights: [s.m['neon'].add(put3(I1[0] * (.07, .20, .10) + (2.29, q * .62, .68)), I1[1]) for q in (-1, 1)]
def leafy(s, k, x, y, z, R, h, r, n=150):   # a tree to be seen from close by: a lumpy crown made of many small sprays
    s.tube('trunk', [(x, y, z - .3), (x + r.uniform(-.2, .2), y, z + h * .35), (x, y, z + h * .62)], [R * .09, R * .07, R * .04], 7, cap=False); L = r.normal(0, 1, (6, 3)); L /= np.linalg.norm(L, axis=1)[:, None]
    for i in range(n): d = r.normal(0, 1, 3); d /= np.linalg.norm(d); g = (.74 + .30 * np.max(np.clip(L @ d, 0, 1) ** 5)) * r.uniform(.62, 1.) ; c = np.array([x, y, z + h * .64]) + d * (R, R, h * .40) * g; v = I1[0] * R * r.uniform(.11, .20) * (1, 1, .7); v = v * (1 + .5 * r.random((len(v), 1))); s.m[k].add(v + c, I1[1])
def pine(s, k, x, y, z, R, h, r):   # a fir: skirts of branches, ragged at the hem, narrowing to a point
    n = 6; s.tube('trunk', [(x, y, z - 1), (x, y, z + h * .3)], R * .09, 5, cap=False)
    for i in range(n): f = i / n; q = R * (1 - f) ** .85 * r.uniform(.88, 1.1); m = 15; a = np.linspace(0, 6.283, m, False) + r.uniform(0, 1); w = np.where(np.arange(m) % 2, 1, .60) * r.uniform(.8, 1.12, m) * q; zb = z + h * (.12 + .86 * f); s.m[k].add(np.r_[[(x, y, zb + h * .27)], np.c_[x + w * np.cos(a), y + w * np.sin(a), zb - w * .16]], [(0, 1 + j, 1 + (j + 1) % m) for j in range(m)])
def clouds(s, lit, z, seed, base=6., top=46., size=1., cover=.1, pale=.5, n=9, keep=None):   # broken cloud lying low over the sea, in heaps, whatever stands taller comes up through it
    o, at, d, fov, _, _, w, h = s.cam; f = -d; R = np.cross(f, [0, 0, 1.]); R /= np.linalg.norm(R); u = np.cross(R, f); k = (w / 2) / math.tan(math.radians(fov / 2)); X, Y = np.meshgrid(np.arange(w) + .5, np.arange(h) + .5); D = f + ((X - RING[0] / W * w) / k)[..., None] * R - ((Y - RING[1] / H * h) / k)[..., None] * u; D /= np.linalg.norm(D, axis=-1)[..., None]; zz = np.where(z > 0, z, 1e9); a1, a2, a3, a4 = (noise2(seed + i, 6) for i in range(4))
    def den(x, y): x, y = x / size, y / size; p = a4(x * .004, y * .004) * 26; return 1.0 * a1(x * .0085, y * .0105) + .62 * (1 - 2.4 * np.abs(a2((x + p) * .013, (y - p) * .015))) + .34 * (1 - 2.4 * np.abs(a3((x - p) * .034, y * .038))) + .15 * (1 - 2.4 * np.abs(a2(x * .085, y * .09)))
    for i in range(n):
        q = i / (n - 1); zc = base + (top - base) * q; t_ = (zc - o[2]) / D[..., 2]; P = o + D * t_[..., None]; x, y = P[..., 0], P[..., 1]; e = den(x, y) - cover - .95 * q ** 1.1; e = e - (keep(x, y) if keep else 0); lee = den(x - 13 * size, y - 13 * size) - cover - .95 * q ** 1.1; a = sm(0, .34, e) * (.16 + 2.2 / n) * (t_ < zz); lit = lit * (1 - a) + a * pale * np.clip(.20 + .85 * q - .42 * np.clip(lee, -.6, 1.4), .05, 1.25)
    return lit
def clean(a): m = cv2.medianBlur(a.astype(np.float32), 3); return np.where(a > m * 2.2 + .03, m, a)   # stray specks the renderer leaves
def smoke(s, lit, z, plumes, seed, L=260., n=44):   # smoke or mist that climbs and drifts: each plume is where it starts, how wide, how high, how far it leans, how thick, how pale, how much fire shows in its foot
    o, at, d, fov, _, _, w, h = s.cam; f = -d; R = np.cross(f, [0, 0, 1.]); R /= np.linalg.norm(R); u = np.cross(R, f); k = (w / 2) / math.tan(math.radians(fov / 2)); g = 2 if w > 700 else 1; X, Y = np.meshgrid((np.arange(w // g) + .5) * g, (np.arange(h // g) + .5) * g); D = f + ((X - RING[0] / W * w) / k)[..., None] * R - ((Y - RING[1] / H * h) / k)[..., None] * u; D /= np.linalg.norm(D, axis=-1)[..., None]; zz = cv2.resize(np.where(z > 0, z, 1e9).astype(np.float32), (w // g, h // g), interpolation=cv2.INTER_AREA); a1, a2, a3 = (noise2(seed + i, 5) for i in range(3)); tc = np.linalg.norm(at - o); T = np.ones(X.shape); C = np.zeros(X.shape)
    for t_ in np.linspace(tc - L, tc + L, n):
        P = o + D * t_; x, y, q = P[..., 0], P[..., 1], P[..., 2]; e = np.zeros(X.shape); c = np.zeros(X.shape)
        for x0, y0, z0, r0, r1, hh, dx, dy, den, pale, glow in plumes:
            v = (q - z0) / hh; m = (v > -.12) & (v < 1)
            if not m.any(): continue
            v_ = np.clip(v, 0, 1); cx, cy = x0 + dx * v_ ** 1.35, y0 + dy * v_ ** 1.35; rr = r0 + (r1 - r0) * v_ ** .8; b = 1 - np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / rr; F_ = 1.5 / (r0 + r1); nz = .60 * a1((x + .5 * q) * F_, (y - .8 * q) * F_) + .42 * a2((x - .6 * q) * F_ * 2.7, (y + .7 * q) * F_ * 2.7) + .22 * a3((x + .7 * q) * F_ * 7, (y - .5 * q) * F_ * 7)
            a = sm(0, .42, b + .92 * nz - .20) * den * m * sm(-.12, .04, v) * sm(1, .45, v); up = np.clip(.60 + .95 * nz - .10 * (y - cy) / rr, .10, 1.8); e += a; c += a * (pale * up + glow * np.exp(-v_ * 5.) * np.clip(.7 + .5 * nz, .1, 2))
        a = 1 - np.exp(-e * 2 * L / n / 40.); a = a * np.clip((zz - t_) / (2 * L / n) + .5, 0, 1); C += T * a * c / (e + 1e-9); T *= 1 - a
    big = lambda m: cv2.resize(m.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); return lit * np.clip(big(T), 0, 1) + np.clip(big(C), 0, None)
# ---- things with no straight sides: solid shapes melted together, then skinned ----
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def cap(p, a, b, ra, rb):
    a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((p - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(p - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
def ell(p, c, r): q = (p - np.array(c, float)) / np.array(r, float); k = np.linalg.norm(q, axis=-1); return (k - 1) * min(r) * .5 + (k - 1) * .5 * k / (np.linalg.norm(q / np.array(r, float), axis=-1) + 1e-9)
def rbox(p, c, h, r=.1): q = np.abs(p - np.array(c, float)) - np.array(h, float) + r; return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
def skin(fn, lo, hi, n):
    from skimage.measure import marching_cubes; lo, hi = np.array(lo, float), np.array(hi, float); d = (hi - lo).max() / n; m = np.ceil((hi - lo) / d).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + d * np.arange(m[i]) for i in range(3)], indexing='ij'), -1); v, f, _, _ = marching_cubes(fn(g).astype(np.float32), 0); return v * d + lo, f[:, ::-1]
def lay(s, k, vf, x=0, y=0, z=0, a=0, K=1., M=None): s.m[k].add((vf[0] * K) @ (Rz(a) if M is None else M).T + (x, y, z), vf[1])

@place
def vault(q):
    # the O.X.E. vault at night: a flat-topped rock in a canyon, one road wound round it, and on top the wide low bunker with the floodlights on it
    s = Scene(); common(s); s.mat_('rock', .34, smooth=True); s.mat_('road', .66, smooth=True); s.mat_('conc', .80); s.mat_('conc2', .46); s.mat_('dark', .04); s.mat_('lit', .8, emit=2.6); s.mat_('hot', 1, emit=6); s.mat_('tent', .72); r = rnd(8); n1, n2, n3 = noise2(81), noise2(82, 6), noise2(83, 7); T = 170.
    edge = lambda a: 122 + 16 * np.sin(2 * a + .6) + 9 * np.sin(5 * a + 1) + 5 * np.sin(11 * a)
    def rock0(x, y):
        d, a = np.hypot(x, y), np.arctan2(y, x); e = d - edge(a) - 7 * n3(x * .035, y * .035); rib = 8 * np.abs(np.sin(a * 17 + 2 * n2(x * .02, y * .02))) + 4 * np.abs(np.sin(a * 43 + n1(x * .03, y * .03))); h = T - np.where(e > 0, (e + rib * np.clip(e / 25, 0, 1)) * 1.02, 0); f = h / 28.; st = (np.floor(f) + sm(.42, .80, f - np.floor(f))) * 28; h = np.where((e > 0) & (h > 3), .16 * h + .84 * st, h); return np.maximum(h, 5 * n1(x * .006, y * .006))
    turns = 2; ts = np.linspace(0, turns * 2 * math.pi, 900); a0 = -.5; zs = T - 3 - (T - 6) * (ts / ts[-1]) ** .92; rr = np.linspace(90, 380, 600); X = np.cos(a0 - ts)[:, None] * rr; Y = np.sin(a0 - ts)[:, None] * rr; rp = rr[np.argmax(rock0(X, Y) < zs[:, None], 1)]; ke = np.ones(41) / 41; rp = np.convolve(np.pad(rp, 20, mode='edge'), ke, 'valid') + 4; path = np.c_[rp * np.cos(a0 - ts), rp * np.sin(a0 - ts)]
    def rock(x, y):
        h = rock0(x, y); d, w = np.hypot(x, y), (a0 - np.arctan2(y, x)) % (2 * math.pi)
        for j in range(turns): t = w + 2 * math.pi * j; k = 1 - sm(7.5, 13, np.abs(d - np.interp(t, ts, rp))); h = h * (1 - k) + np.interp(t, ts, zs) * k
        u, v = .9135 * x + .4067 * y, -.4067 * x + .9135 * y; H = 0 * x
        for cu, cv, a, b, t in ((-330, 260, 95, 60, 62), (-190, 420, 80, 60, 74), (-470, 60, 90, 60, 50), (150, 470, 90, 50, 60)): e = np.hypot((u - cu) / a, (v - cv) / b) - 1 - .16 * n2(x * .02, y * .02); H = np.maximum(H, t * (1 - sm(-.05, .30, e)) * .55 + t * .45 * (1 - sm(-.35, .02, e)) - 9 * sm(-3, 0, -np.abs(u * .3 + v - 80 + 30 * np.sin(u * .012)) / 9))
        return np.maximum(h, H + 4 * n1(x * .006, y * .006) - 1) + 1.2 * n3(x * .10, y * .10) * (d > edge(np.arctan2(y, x)) + 4) * (h == rock0(x, y))
    s.ground('rock', rock, -900, 700, -420, 900, 1000, 860); ribbon(s, 'road', path, 12, rock, .5); L = sg.LineString(path); end = path[-1]
    ribbon(s, 'road', bez(tuple(end), tuple(end + (path[-1] - path[-8]) * 3), (end[0] - 120, end[1] - 160), (end[0] - 330, end[1] - 170), n=30), 12, rock, .6)
    for t in (.07, .24, .27, .52, .60, .78): x, y = L.interpolate(t, normalized=True).coords[0]; x2, y2 = L.interpolate(t - .004, normalized=True).coords[0]; z = float(rock(np.array(x), np.array(y))) + .8; rig(s, x, y, z, math.degrees(math.atan2(y2 - y, x2 - x)), 13, 1.4); s.box('hot', x2, y2, z + 1, 1.6, 3.4, 1.4, math.degrees(math.atan2(y2 - y, x2 - x))); s.lamp(x2, y2, z + 7, 1500)
    # the bunker: a long slab set into the back of the rock, its mouth open and lit
    s.box('conc', 8, 44, T - 2, 150, 62, 16); s.box('dark', 8, 12, T, 126, 6, 11.5); s.box('lit', 8, 14.6, T + .5, 122, .6, 10.4); s.box('conc', 8, 34, T + 14, 170, 88, 4.4); s.box('conc2', 8, 40, T + 18.4, 158, 70, .8)
    for x in np.arange(-54, 72, 15.5): s.box('conc', x, 11, T, 2.6, 4, 14)
    for x in (-52, -16, 22, 58): s.box('conc', x, 46, T + 19, 13, 9, 3.4); s.box('dark', x, 46, T + 22.4, 10, 6, .2)
    for x in (-40, 8, 56): s.lamp(x, 4, T + 8, 5200)
    for x, y in ((-88, 14), (-74, -30), (-24, -66), (48, -62), (88, -30)): s.tube('kit', [(x, y, T), (x, y, T + 26)], .8, 6); s.box('hot', x, y, T + 26, 6, 2.4, 2.2, r.uniform(0, 90)); s.lamp(x, y, T + 24, 9500)
    for i in range(24): x, y = r.uniform(-84, 86), r.uniform(-74, -4); (rig if i % 3 == 0 else car)(s, x, y, T, r.choice([0, 90, 15, 75]) + r.uniform(-8, 8), *((12, 1.) if i % 3 == 0 else (r, True, 1.5)))
    for x, y in ((-54, -12), (-40, -12), (-26, -12), (30, -16), (44, -16)): s.box('tent', x, y, T, 11, 8, 3.2); gable(s, 'tent', x, y, T + 3.2, 11, 8, 3)
    s.poly('conc2', put(sg.Point(0, 0).buffer(11, 48), -58, -46), T, T + .5); s.poly('hot', put(sg.Point(0, 0).buffer(9.6, 48).difference(sg.Point(0, 0).buffer(8.8, 48)), -58, -46), T + .5, T + .7)
    lit, hot, z = s.shoot((8, 10, T + 6), 1780, spp=24 if q else 200, sun=(-.62, -.62, .50), key=5.6, sky=.24, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.55, .85, (2000, 420), .02)))


@place
def giza(q):
    # Giza as it's laid out and to size: the Great Pyramid, Khafre's with the smooth stone still on its tip, Menkaure's, the queens' small ones, the rows of tombs
    s = Scene(); common(s); s.mat_('stone', .80); s.mat_('cap', 1.); s.mat_('sand', .15, smooth=True); s.mat_('tomb', .46); s.mat_('hot', 1, emit=5); s.mat_('road', .34); s.mat_('town', .30); r = rnd(4); n1, n2, n3 = noise2(91), noise2(92, 6), noise2(93, 7); A = -42.; M = Rz(A)[:2, :2]; at = lambda x, y: tuple(M @ np.array([x, y], float))
    sandf = lambda x, y: 6 * n1(x * .003, y * .003) + 1.8 * n2(x * .012, y * .012) + .8 * n3(x * .05, y * .03)
    s.ground('sand', sandf, -2600, 1700, -1100, 3200, 900, 900)
    def pyr(x, y, b, h, n, cap=0., seed=1):   # courses of stone, each a little ragged
        R = rnd(seed); cx, cy = at(x, y)
        for i in range(n):
            t = i / n; w = b * (1 - t) - b / n * .0; k = 'cap' if t > 1 - cap else 'stone'; w *= 1.10 if k == 'cap' else 1; e = 0 if k == 'cap' else R.uniform(-.5, .5) * b / 230 * 1.6; s.box(k, cx, cy, h * t - 2 * (i == 0), w + e, w + e, h / n + .02 + 2 * (i == 0), A)
    pyr(0, 0, 230, 139, 62, 0, 1); pyr(-328, -344, 215, 136, 60, .20, 2); pyr(-569, -743, 103, 65, 34, 0, 3)
    for x, y, b, h in ((152, -62, 46, 24), (152, -4, 47, 27), (152, 54, 45, 29), (-560, -850, 38, 26), (-606, -850, 36, 22), (-514, -850, 40, 26)): pyr(x, y, b, h, 14, 0, int(x + 900))
    for gx, gy, nx, ny in ((-330, -90, 9, 8), (215, -70, 5, 7), (-470, -330, 3, 7)):
        for i in range(nx):
            for j in range(ny):
                if r.random() < .16: continue
                x, y = at(gx + i * 21 + r.uniform(-2, 2), gy + j * 26 + r.uniform(-2, 2)); s.box('tomb', x, y, -2, r.uniform(10, 15), r.uniform(16, 22), r.uniform(6, 9), A)
    for P in ([(120, 40), (260, 20), (520, -120), (800, -200)], [(-210, -330), (-60, -345), (180, -400), (330, -430)]): ribbon(s, 'road', [at(*p) for p in P], 11, sandf, .9)
    for i in range(420):   # the edge of the town, right up against the sand
        x, y = r.uniform(520, 1100), r.uniform(-420, 700)
        if x < 560 + 40 * math.sin(y * .012): continue
        X, Y = at(x, y); h = r.uniform(9, 24); s.box('town', X, Y, -6, r.uniform(12, 24), r.uniform(12, 24), h + 6, A + r.choice([0, 8, -12])); r.random() < .5 and s.box('hot', X + r.uniform(-9, 9), Y - 13, r.uniform(3, h - 2), 1.6, 1.2, 1.6, 0)
    # a wash of light on the face toward us
    N = np.array([math.sin(math.radians(24)), -math.cos(math.radians(24))]); f = min(((0, -1), (1, 0), (-1, 0), (0, 1)), key=lambda f: -np.dot(M @ np.array(f, float), N)); u = np.array([-f[1], f[0]], float)
    z = 17.; e = 111.; c = M @ (np.array(f, float) * (e + 1) + u * 7); s.lamp(*(c + (M @ np.array(f, float)) * 26), z + 6, 26000)
    lit, hot, z = s.shoot((0, 0, 62), 2350, spp=24 if q else 160, sun=(-.66, -.66, .56), key=6.6, sky=.24, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.45, .8, (2900, 1500), .03)))

@place
def baxter(q):
    # the Baxter Building as First Steps builds it: a pale shell sweeping out to the ground, the glass set into it and rounded off at its foot, the four's mark at the top, a pool and a statue on the axis in front, trees round the plaza, the car on the roof, the launch tower on its island behind
    s = Scene(); common(s); lat, lon = 40.7500, -73.9668; clear = sg.Point(0, -40).buffer(160).union(sg.box(-105, -420, 215, 0)).union(sg.box(-400, 60, 400, 900)); city(s, 'midtown', lat, lon, 141, ('1090825',), 900, lit=1.0, clear=clear); s.mat_('conc', .86, smooth=False); s.mat_('conc2', .50); R, E = windows(5, .55, .78, .06, .10, .20, .4, (.2, .9)); s.mat_('front', tex=R, etex=E); s.mat_('sea', .06, spec=.10); s.mat_('beam', .9, emit=2.2); s.mat_('ship', .92, emit=.20); s.mat_('hot', 1, emit=5); s.mat_('blue', .35, spec=.2); s.mat_('plaza', .20); s.mat_('pool', .5, emit=.42); s.mat_('petal', .34, smooth=True); s.mat_('grassb', .13)
    s.m['street'].quad((-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)); sh = sg.Polygon([(-2600, 128), (-300, 134), (-130, 150), (-20, 182), (60, 200), (120, 188), (210, 150), (420, 128), (2600, 140), (2600, 3000), (-2600, 3000)]); s.poly('sea', sh, 0, .5); s.poly('conc2', sh.exterior.buffer(5).intersection(sg.box(-1500, 0, 1500, 260)), 0, 2.4); [s.box('hot', *p, 2.4, 2, 2, 1.8) for p in (sh.exterior.interpolate(t).coords[0] for t in np.arange(1200, 3600, 26)) if p[1] < 215]
    s.mat_('hall', .10, spec=.12, smooth=True); s.mat_('rib', .9, emit=.55); TA = -21.
    with turned(s, 0, 0, 0, TA):
        # its back: the shell runs on down behind the tower in one long sweep to a round hall under a glass roof, where the causeway starts
        ob = np.array(bez((60, 0), (47, 8), (36, 40), (31, 110), n=30) + bez((31, 110), (26, 180), (26, 226), (29.5, 268), n=20)[1:]); wd = lambda z_: np.interp(z_, ob[:, 1], ob[:, 0]); R_ = []
        for y, h_ in bez((12, 268), (24, 118), (36, 30), (128, 15), n=70):
            k_ = np.clip(1 - (y - 14) / 90, .10, 1); zz = h_ * np.linspace(0, 1, 16) ** 1.4; xo = np.minimum(31 + (wd(zz) - 31) * k_, 60); xt = xo[-1]; tr = 9 * np.clip((y - 20) / 26, 0, 1) * min(1, h_ / 26); R_.append([(a_, y, c_) for a_, c_ in [*zip(xo, zz), (xt - 5, h_), (xt - 8, h_ - tr), (-xt + 8, h_ - tr), (-xt + 5, h_), *zip(-xo[::-1], zz[::-1])]])
        loft(s, 'conc', R_[::-1]); hy = 160.; s.lathe('conc', [(47, 0), (45.5, 9), (43, 15), (40.5, 16.5), (37.5, 16), (37, 12)], 0, hy, 0, 72); s.lathe('hall', [(37.4, 13), (33, 17.6), (24, 21.6), (12, 24), (0, 24.6)], 0, hy, 0, 60)
        for a_ in np.linspace(0, 2 * np.pi, 22, endpoint=False): s.tube('rib', [(r_ * math.cos(a_), hy + r_ * math.sin(a_), z_) for r_, z_ in ((37.2, 13.4), (33, 18), (24, 22), (12, 24.4), (5, 24.9))], .34, 4)
        for r_, z_ in ((32, 18.3), (20, 22.9), (7, 24.9)): s.tube('rib', [(r_ * math.cos(a_), hy + r_ * math.sin(a_), z_) for a_ in np.linspace(0, 2 * np.pi, 49)], .32, 4)
        for a_ in np.linspace(0, 2 * np.pi, 20, endpoint=False): s.m['hot'].add(I1[0] * .9 + (44 * math.cos(a_), hy + 44 * math.sin(a_), 15.6), I1[1])
        for m in (-1, 1): s.lamp(m * 60, 34, 14, 7000)
        o = bez((60, 0), (47, 8), (36, 40), (31, 110), n=26) + bez((31, 110), (26, 180), (26, 226), (29.5, 268), n=14)[1:]; IN = [(18, 262), (18, 58)] + [(18 * math.cos(a), 58 - 30 * math.sin(a)) for a in np.linspace(0, math.pi / 2, 14)[1:]] + [(0, 11)] + [(26 * math.sin(a), 11 * math.cos(a)) for a in np.linspace(0, math.pi / 2, 10)[1:]]   # the shell: outside, then down the glass, round its foot, and over the low arch at the door
        for m in (-1, 1): P_ = [(m * x, z) for x, z in o + IN]; s.side('conc', P_, -17, -9); s.side('conc', [(m * x, z) for x, z in o] + [(m * 18, 262), (m * 18, 30), (m * 30, 0)], -9, 17); [s.side('conc2', [(m * (x + w), z) for x, z in o[4:-2]] + [(m * (x + w - .6), z) for x, z in o[4:-2][::-1]], y - .2, y + .2) for w in (-3,) for y in (-17.05,)]
        s.side('conc2', [(-24, 0), (24, 0), (16, 9), (0, 11.4), (-16, 9)], -10, -8.8); s.side('hot', [(-15, .4), (15, .4), (10, 6), (0, 7.4), (-10, 6)], -10.3, -10)
        s.prism('front', 'conc2', sg.box(-18, -14, 18, 14).exterior.coords, 26, 238, uv=(3.2, 3.6)); s.box('conc', 0, 0, 238, 36, 30, 2); s.side('conc', [(-18, 186), (18, 186), (18, 191), (10, 189.6), (-10, 189.6), (-18, 191)], -16.4, -14)
        D = sg.Point(0, 0).buffer(1, 64); C = lambda x, y, z: (x, -14.6, z)
        G = sa.scale(mark('four1'), 27, 27, origin=(0, 0))
        s.side('iron', [(-17.4, 196), (17.4, 196), (17.4, 233), (-17.4, 233)], -14.5, -14.1)
        for g in getattr(G, 'geoms', [G]): rr = [np.array(o.coords)[:-1] for o in [g.exterior, *g.interiors]]; e = np.cumsum([len(o) for o in rr]).astype(np.uint32); p = np.concatenate(rr).astype(np.float64); t = ec.triangulate_float64(p, e).reshape(-1, 3); s.m['hot'].add(np.c_[p[:, 0], np.full(len(p), -14.7), 214.5 + p[:, 1]], np.vstack([t, t[:, ::-1]]))
        s.poly('conc', D.buffer(10.4), 238, 238.8); s.poly('beam', sg.Point(0, 0).buffer(11).difference(sg.Point(0, 0).buffer(10.2)), 238.8, 239.1)
        car4 = lambda k, P, a, b: s.poly(k, put(sg.Polygon(P), 0, 0, 28, 1.5), a, b); car4('blue', [(-5.4, -1.5), (3.6, -1.5), (5.2, -.7), (5.2, .7), (3.6, 1.5), (-5.4, 1.5)], 240.2, 241.8); car4('conc', [(-1.8, -1.1), (1.6, -1.1), (1.6, 1.1), (-1.8, 1.1)], 241.8, 242.0); [car4('blue', [(-6.2, m * 1.0), (-2.6, m * 1.3), (-2.6, m * 1.6), (-6.2, m * 2.0)], 241.4, 243.0) for m in (-1, 1)]; [s.lathe('beam', [(1.6, 239.4), (1.6, 239.9), (0, 239.9)], *put(sg.Point(x, y), 0, 0, 28, 1.5).coords[0], 0, 14) for x in (-3.6, 3.2) for y in (-1.9, 1.9)]
        for m in (-1, 1): s.lathe('hot', [(1.2, 268), (0, 269.6)], m * 29, 0, 0, 10); [s.lamp(m * 60, y, 6, 15000) for y in (-44,)]
        s.lamp(0, -52, 22, 13000)
        # the plaza: a pale oval, the long pool with its statue, trees thick to either side
        ov = sa.translate(sa.scale(sg.Point(0, 0).buffer(1, 90), 92, 62), 0, -44); s.poly('plaza', ov, 0, .5); s.poly('conc', ov.difference(ov.buffer(-2.4)), .5, 1.3); s.poly('conc', ov.buffer(-14).difference(ov.buffer(-15)), .5, .7); pool = sg.Polygon([(-7, -36), (7, -36), (10, -94), (-10, -94)]); s.poly('conc', pool.buffer(2.4).difference(pool), .5, 1.7); s.poly('pool', pool, .5, .9); s.lathe('beam', [(3.4, .9), (3.4, 2.2), (1.1, 2.6), (.9, 6), (1.9, 7.5), (1.5, 11), (.9, 12.4), (0, 13.6)], 0, -48, 0, 14); [s.m['hot'].add(I1[0] * .8 + (o * (8.8 + 3 * f), -36 - 58 * f, 2.4), I1[1]) for o in (-1, 1) for f in np.linspace(.04, .98, 7)]; s.lamp(0, -80, 16, 4000)
        R3 = rnd(12); L_ = 0
        while L_ < 210:
            x, y = R3.uniform(-150, 150), R3.uniform(-150, 40); p = sg.Point(x, y); L_ += 1
            if ov.buffer(6).contains(p) or (abs(x) < 72 and y > -30): continue
            tree(s, R3.choice(['leaf2', 'leaf']), x, y, 0, R3.uniform(5, 7.4), R3.uniform(11, 16), R3)
    s.poly('grassb', sg.Point(0, -40).buffer(156), 0, .3)
    # the launch pad in the river: a round deck between three great shells, open towards it and drawn down to a point at the water; the rocket's spire on four splayed legs, a slim booster at each foot, the gantry behind it; a straight causeway from the shore
    X, Y = UV(214, 236); s.mat_('shell', .46, smooth=True); s.mat_('deck', .34); s.mat_('gl2', .9, emit=1.5); r = rnd(31); HC = 160 * np.array([-math.sin(math.radians(TA)), math.cos(math.radians(TA))]); T0 = math.atan2(HC[1] - Y, HC[0] - X); DL = math.hypot(HC[1] - Y, HC[0] - X) - 44
    s.lathe('deck', [(43, -2), (43, 8.4), (41.5, 9), (38, 9), (38, 8), (22, 8), (22, 6.4), (0, 6.4)], X, Y, 0, 72); s.lathe('gl2', [(21.6, 6.8), (17, 6.8)], X, Y, 0, 60); s.lathe('gl2', [(37.4, 8.3), (36.4, 8.3)], X, Y, 0, 72)
    for a0 in (212, 332, 92):
        n, m = 26, 34; V = []; ca, sa_ = math.cos(math.radians(a0)), math.sin(math.radians(a0))
        for t_ in (0., 1.8):   # the outer skin, then the inner one
            for i in range(n):
                f = i / (n - 1); w_ = (37 - t_) * (1 - f ** 2.1) ** .72 + .2; h_ = (31 - t_) * (1 - f ** 1.6) ** .85 + .2; ro = 42 + 58 * f
                for j in range(m): b = math.pi * j / (m - 1); lean = -5 * math.sin(b) * (1 - f) ** 2; p, g = ro + lean, w_ * math.cos(b); V.append((X + ca * p - sa_ * g, Y + sa_ * p + ca * g, h_ * math.sin(b) ** .92 - 1))
        F_ = [(a, b_, c) for q0 in (0, n * m) for i in range(n - 1) for j in range(m - 1) for a, b_, c in ((q0 + i * m + j, q0 + i * m + j + 1, q0 + i * m + m + j + 1), (q0 + i * m + j, q0 + i * m + m + j + 1, q0 + i * m + m + j))]; s.m['shell'].add(np.array(V), F_); s.tube('conc', [V[j] for j in range(m)], 1.5, 6)
        for _ in range(26): i, j = int(r.integers(2, n - 6)), int(r.integers(5, m - 5)); c_ = np.array(V[i * m + j]); s.m['hot'].add(I1[0] * .48 + c_ + (0, 0, .4), I1[1])
    s.lathe('ship', [(6.2, 38), (6.8, 50), (5.9, 72), (4.5, 98), (2.9, 120), (1.3, 134), (0, 142)], X, Y, 0, 24); s.lathe('gl2', [(15.6, 21), (16.4, 21), (16.4, 24), (15.6, 24)], X, Y, 0, 48)
    for k_ in range(4):
        a = math.radians(27 + 90 * k_ + 24); e = np.array([math.cos(a), math.sin(a), 0]); O = np.array([X, Y, 0.]); s.tube('ship', bez(*(O + e * d + (0, 0, h) for d, h in ((25, 8), (15, 18), (7.5, 34), (6.0, 66))), n=16) + [O + e * 4.0 + (0, 0, 100), O + e * 2.0 + (0, 0, 126)], [*np.linspace(3.0, 2.9, 16), 1.8, .8], 8); s.lathe('ship', [(1.9, 7), (3.7, 10), (4.0, 22), (3.0, 34), (1.2, 44), (0, 50)], *(O + e * 27)[:2], 0, 14)
        s.lamp(*(O + e * 19)[:2], 15, 6000); s.lamp(*(O + np.array([-e[1], e[0], 0]) * 31)[:2], 20, 6000)
    gx, gy = X + UV(5, 9)[0], Y + UV(5, 9)[1]; [s.tube('conc2', [(gx + a, gy + b, 8), (gx + a, gy + b, 131)], .45, 4) for a in (-2, 2) for b in (-2, 2)]; [s.tube('conc2', [(gx - 2, gy + b, z_), (gx + 2, gy + b, z_ + 6)], .3, 4) for z_ in np.arange(8, 125, 6) for b in (-2, 2)]; s.box('hot', gx, gy, 131, 2.4, 2.4, 2.2)
    c0, c1 = np.array([X, Y]) + 41 * np.array([math.cos(T0), math.sin(T0)]), np.array([X, Y]) + DL * np.array([math.cos(T0), math.sin(T0)]); cw = sg.LineString([c0, c1]); s.poly('deck', cw.buffer(6.5, cap_style=2), 3.6, 6.4); s.poly('conc', cw.buffer(6.5, cap_style=2).difference(cw.buffer(5.5, cap_style=2, join_style=2)), 6.4, 7.6); [s.box('hot', *o.interpolate(f, normalized=True).coords[0], 7.6, 1.5, 1.5, 1.5) for o in (cw.parallel_offset(6, 'left'), cw.parallel_offset(6, 'right')) for f in np.linspace(.03, .97, 9)]; [s.box('deck', *cw.interpolate(f, normalized=True).coords[0], -2, 9, 3, 5.8, math.degrees(T0) - 90) for f in np.linspace(.1, .75, 5)]
    lit, hot, z = s.shoot((-5, -14, 206), 2080, spp=24 if q else 160, key=3.8, sky=.42, scale=.5 if q else 1); return ring(finish(grade(clean(lit), hot, z, 1.4, .8, (2750, 1300), .02)))

@place
def church(q):
    # Clinton Church as Daredevil shows it: a broad gabled front of rough stone, four tall pointed windows stepped up to the middle, a red door in an arch and a round window either side; behind it the square buttressed tower with its flat top; street trees and an iron fence, real blocks round it
    s = Scene(); common(s); lat, lon = 40.7629, -73.9890; city(s, 'kitchen', lat, lon, 29 + 14, (), 420, lit=.8, detail=1, clear=sg.box(-32, -66, 34, 62)); s.m['street'].quad((-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)); s.mat_('stone', .72); s.mat_('stonb', .56); s.mat_('stonc', .88); s.mat_('stone2', .46); s.mat_('slate', .50); s.mat_('gl', .9, emit=2.0); s.mat_('door', .5, emit=.9); s.mat_('hot', 1, emit=5); s.mat_('cross', 1, emit=3.4); s.mat_('walk', .24); s.mat_('grass', .12); r = rnd(3)
    s.box('walk', 0, 10, 0, 66, 96, .3); s.box('grass', -24, 14, .3, 14, 76, .2); s.box('grass', 25, 14, .3, 12, 76, .2); F0 = -8.; L = 50.; W1, W2, H1, AP = 8.4, 13., 9.6, 19.   # the front stands at F0; nave half-width, half-width over the aisles, eaves, peak
    roofz = lambda x: AP - (AP - H1) * abs(x) / W1 if abs(x) <= W1 else 7.8 - (abs(x) - W1) / (W2 - W1) * 2.5
    ARC = lambda w, h: [(-w / 2, 0), (w / 2, 0), *[(w * (-.5 + math.cos(a)), h - w * .866 + w * math.sin(a)) for a in np.linspace(0, math.radians(60), 7)], *[(w * (.5 - math.cos(a)), h - w * .866 + w * math.sin(a)) for a in np.linspace(math.radians(60), 0, 7)][1:]]
    def pointed(k, x, z, w, h, y, M=None, frame=.34):   # a pointed opening in a stone frame
        M = (np.eye(3), np.array([x, y, z])) if M is None else M; s.side('stone2', [(p[0] * (1 + 2 * frame / w), p[1] * (1 + frame / h) - (.18 if p[1] < .1 else 0)) for p in ARC(w, h)], -.16, .3, M); s.side(k, ARC(w, h), -.24, -.1, M); k == 'gl' and [s.side('stone2', [(a - .05, .1), (a + .05, .1), (a + .05, h * .8), (a - .05, h * .8)], -.3, -.2, M) for a in (0,)]
    def rubble(P, y, M=None, n=1.):   # rough stones standing a little out of the wall
        g = sg.Polygon(P); x0, z0, x1, z1 = g.bounds; z = z0
        while z < z1:
            hh = r.uniform(.42, .72); x = x0 - r.uniform(0, 1)
            while x < x1:
                ww = r.uniform(.6, 1.6); b = sg.box(x + .04, z + .04, x + ww - .04, z + hh - .04); x += ww
                if g.contains(b): s.side(r.choice(['stone', 'stone', 'stonb', 'stonc']), list(b.exterior.coords)[:-1], y - r.uniform(.03, .12), y + .1, M)
            z += hh
    # nave, aisles, roofs
    s.box('stone', 0, F0 + L / 2, 0, 2 * W1, L, H1); gable(s, 'slate', 0, F0 + L / 2 + .5, H1, 2 * W1, L - 1.6, AP - H1, .5, 'y'); gend(s, 'stone', 0, F0 + L / 2, H1, 2 * W1, AP - H1, 'y', L / 2)
    for o in (-1, 1): s.box('stone', o * (W1 + W2) / 2, F0 + L / 2 - 2, 0, W2 - W1, L - 4, 5.2); s.m['slate'].quad((o * W1, F0 + .6, 7.8), (o * W1, F0 + L - 4, 7.8), (o * (W2 + .5), F0 + L - 4, 5.1), (o * (W2 + .5), F0 + .6, 5.1))
    for y in np.arange(F0 + 4.6, F0 + L - 8, 6.4): pointed('gl', 0, 0, 1.5, 3.0, 0, (Rz(90), np.array([W2 + .05, y, 1.5]))); s.box('stone', W2 + .6, y - 3.2, 0, 1.5, 1.2, 4.6); pointed('gl', 0, 0, .9, 1.4, 0, (Rz(90), np.array([W1 + .05, y, 8.0])), .2) if False else None
    # the front: one broad gable with its shoulders
    FP = [(-W2 - .3, 0), (W2 + .3, 0), (W2 + .3, 5.6), (W1 + .6, 8.2), (W1 + .6, 9.6), (0, AP + 1.0), (-W1 - .6, 9.6), (-W1 - .6, 8.2), (-W2 - .3, 5.6)]; s.side('stone', FP, F0 - .5, F0 + .9); rubble(FP, F0 - .5)
    for a, b in zip(FP[2:-1], FP[3:]): s.tube('stone2', [(a[0], F0 + .1, a[1] + .1), (b[0], F0 + .1, b[1] + .1)], .42, 4)
    for x, w, h in ((-3.1, 1.15, 5.6), (-1.05, 1.15, 7.2), (1.05, 1.15, 7.2), (3.1, 1.15, 5.6)): pointed('gl', x, 5.9, w, h, F0 - .62)
    s.box('stone2', 0, F0 - .7, 5.3, 10.2, .5, .4); [(s.box('stone', o * 5.6, F0 - 1.1, 0, 1.3, 1.6, 8.2), s.box('stone2', o * 5.6, F0 - 1.0, 8.2, 1.5, 1.6, .4), s.box('stone', o * 5.6, F0 - .8, 8.4, 1.1, 1.0, 2.6), s.box('stone', o * 13.2, F0 - .9, 0, 1.5, 1.8, 4.6), s.box('stone2', o * 13.2, F0 - .9, 4.6, 1.7, 2.0, .4)) for o in (-1, 1)]
    for o in (-1, 1): pointed('door', o * 9.3, .3, 2.5, 4.4, F0 - .62, None, .55); s.box('stone2', o * 9.3, F0 - .9, .3, .12, .1, 3.4); c = np.linspace(0, 6.283, 24, False); s.m['gl'].add(np.r_[[(o * 9.3, F0 - .72, 6.3)], np.c_[o * 9.3 + .72 * np.cos(c), np.full(24, F0 - .72), 6.3 + .72 * np.sin(c)]], [f for i in range(24) for f in ((0, 1 + i, 1 + (i + 1) % 24), (0, 1 + (i + 1) % 24, 1 + i))]); s.tube('stone2', [(o * 9.3 + .86 * math.cos(t), F0 - .7, 6.3 + .86 * math.sin(t)) for t in np.linspace(0, 6.283, 24)], .2, 6); s.lamp(o * 9.3, F0 - 4.4, 4.4, 60); s.box('stone2', o * 9.3, F0 - 1.6, 0, 3.6, 2.2, .3)
    s.box('cross', 0, F0 + .1, AP + .9, .62, .62, 6.6); s.box('cross', 0, F0 + .1, AP + 4.6, 3.8, .62, .62); s.box('stone2', 0, F0 + .1, AP + .3, 1.5, 1.5, .8)   # the cross on the peak
    # the tower, square and heavy, its corners buttressed, no spire
    X, Y, Q, T_ = -11.4, F0 + 17, 9.2, 25.5; s.box('stone', X, Y, 0, Q, Q, T_)
    for a in (-1, 1):
        for b in (-1, 1): s.box('stone', X + a * Q / 2, Y + b * Q / 2, 0, 2.3, 2.3, T_ + .6); s.lathe('stone2', [(1.7, T_ + .6), (0, T_ + 2.6)], X + a * Q / 2, Y + b * Q / 2, 0, 4)
    for a in (-1.7, 1.7): s.box('stonb', X + a, Y - Q / 2 - .3, 0, .9, .9, T_ - 1.6); s.box('stonb', X + Q / 2 + .3, Y + a, 0, .9, .9, T_ - 1.6)
    s.poly('stone2', sg.box(X - Q / 2 - .7, Y - Q / 2 - .7, X + Q / 2 + .7, Y + Q / 2 + .7).difference(sg.box(X - Q / 2 + .5, Y - Q / 2 + .5, X + Q / 2 - .5, Y + Q / 2 - .5)), T_ - 1.4, T_ + .5)
    for o in (-3.2, 0, 3.2): pointed('gl', X + o, 17.5, 1.1, 6, Y - Q / 2 - .2, None, .2); pointed('gl', 0, 0, 1.1, 6, 0, (Rz(90), np.array([X + Q / 2 + .2, Y + o, 17.5])), .2)
    [s.box('iron', -32 + i * 1, -15.6, .3, .09, .09, 1.9) for i in range(66) if abs(abs(i - 32) - 9.3) > 1.6]; [s.box('iron', x, -15.6, 1.8, w, .1, .12) for x, w in ((-21.6, 20.8), (0, 15.4), (21.6, 20.8))]; [leafy(s, 'leaf2', x, y, .4, R, h, r) for x, y, R, h in ((-19, -20, 3.6, 12), (19.5, -20, 3.4, 11), (-26, 2, 3, 10), (26, 6, 2.8, 9), (27, 24, 3, 10), (24, 40, 3, 10))]
    for x in (-27, 8): lampost(s, x, -24, 0, 6, 200)
    for i in range(16): car(s, -110 + i * 13 + r.uniform(-3, 3), -33.5 - 9 * (i % 2), 0, 180 * (i % 2), r, True)
    s.lamp(0, F0 - 9, 7, 700); s.lamp(40, 4, 14, 900); s.lamp(X + 9, Y - 12, 20, 500)
    s.lamp(26, F0 + 22, 30, 1500); lit, hot, z = s.shoot((0, F0, 14.4), 318, spp=24 if q else 160, key=3.4, sky=.26, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (360, 300), .02)))
def crane(s, k, x, y, z0, h, a, L, back=13., w=1.9):   # a tower crane: mast, jib, tail with its weight, ties
    c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); at = lambda u, v, z: (x + u * c - v * q, y + u * q + v * c, z); t = .24
    for i in (-1, 1):
        for j in (-1, 1): s.tube(k, [at(i * w / 2, j * w / 2, z0), at(i * w / 2, j * w / 2, z0 + h)], t, 4, cap=False)
    for n in range(int(h / w / 1.4)): z = z0 + n * w * 1.4; e = 1 if n % 2 else -1; s.tube(k, [at(e * w / 2, -w / 2, z), at(-e * w / 2, -w / 2, z + w * 1.4)], t * .6, 4, cap=False); s.tube(k, [at(w / 2, e * w / 2, z), at(w / 2, -e * w / 2, z + w * 1.4)], t * .6, 4, cap=False)
    H = z0 + h
    for v in (-.8, .8): s.tube(k, [at(-back, v, H), at(L, v, H)], t, 4)
    s.tube(k, [at(-2, 0, H + 1.8), at(L, 0, H + 1.4)], t, 4)
    for n in range(int((L + back) / 2.2)): u = -back + n * 2.2; e = 1 if n % 2 else -1; s.tube(k, [at(u, e * .8, H), at(u + 2.2, -e * .8, H)], t * .6, 4, cap=False); (u > -2) and s.tube(k, [at(u, .8 * e, H), at(u + 1.1, 0, H + 1.6)], t * .6, 4, cap=False)
    s.box(k, *at(-back + 1.5, 0, H - 3), 3, 2, 3.4, a); s.box(k, *at(1.6, 1.5, H - 1.6), 2, 1.6, 2, a); s.tube(k, [at(-.4, 0, H), at(0, 0, H + 8)], t * 1.4, 4); s.tube(k, [at(0, 0, H + 8), at(L * .66, 0, H + 1.6)], t * .7, 4); s.tube(k, [at(0, 0, H + 8), at(-back + 1, 0, H + .3)], t * .7, 4); s.tube('iron', [at(L * .72, 0, H), at(L * .72, 0, H - 16)], .14, 4)

@place
def watchtower(q):
    # the same tower with Valentina's name on it: the A is gone, the deck faces the other way, two dark frames go up behind the fin, cranes all round it
    s = Scene(); common(s); turn = 53; city(s, 'midtown', 40.7534, -73.9767, turn, MET, 1000, lit=1.1); s.m['street'].quad((-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)); g = sg.Polygon([(-52, -20), (-26, -30), (26, -30), (52, -20), (52, 20), (26, 30), (-26, 30), (-52, 20)]); s.poly('roof', sa.rotate(g, turn - 29, origin=(0, 0)), 0, 62, wall='wall0'); D = 226; tower(s, (0, 0), D); s.m['neon'] = sat.Mesh(); s.mat_('hot', 1, emit=5); s.mat_('crane', .85); s.mat_('beamk', .40); s.mat_('room', .9, emit=1.5)
    with turned(s, 0, 0, 0, D):
        s.box('room', 10, 0, 199.6, 29, 28.2, 1.6); s.box('room', 10, 0, 207, 30, 28.2, 1.4)
        for sy in (-1, 1):   # the frames going up either side of the fin
            for (w, y0, x0, z1) in ((13, 24, -26, 292 if sy < 0 else 268),):
                for i in (-1, 1):
                    for j in (-1, 1): s.box('beamk', x0 + i * w / 2, sy * y0 + j * w / 2, 60, 1.7, 1.7, z1 - 60)
                for z in np.arange(66, z1 + 1, 7.4):
                    for i in (-1, 1): s.box('beamk', x0 + i * w / 2, sy * y0, z, 1, w, 1); s.box('beamk', x0, sy * y0 + i * w / 2, z, w, 1, 1)
                    for i in (-1, 1): s.tube('beamk', [(x0 + w / 2, sy * y0 - i * w / 2, z), (x0 + w / 2, sy * y0 + i * w / 2, z + 7.4 if z + 7.4 < z1 else z)], .35, 4, cap=False); s.tube('beamk', [(x0 - i * w / 2, sy * y0 + sy * w / 2, z), (x0 + i * w / 2, sy * y0 + sy * w / 2, z + 7.4 if z + 7.4 < z1 else z)], .35, 4, cap=False)
                for z in np.arange(66, 210, 7.4): s.box('beamk', x0, sy * y0, z, w - 1, w - 1, .5)
        for x, y in ((14, -8), (22, 6), (30, -10)): s.box('kit', x, y, 219, 3, 3, 1.2)
        [s.box('hot', 44 + 13.6 * math.cos(t), 13.6 * math.sin(t), 196.9, .9, .9, .5) for t in np.arange(0, 6.28, .524)]; s.lamp(40, 0, 206, 900); [s.lamp(-14, o, 226, 1500) for o in (-17, 17)]
    quinjet(s, *UV(-38, -28), 197, 226, 1.15) if False else None
    for u, v, h, a, L in ((44, 20, 196, 190, 46), (-22, 50, 214, 200, 58), (58, -34, 128, 160, 44)): x, y = UV(u, v); crane(s, 'crane', x, y, 0 if v < 0 else 40, h - (0 if v < 0 else 40), a, L); s.box('hot', x, y, h + 8, 1, 1, 1)
    lit, hot, z = s.shoot((1, -4, 218), 730, spp=24 if q else 160, key=4.6, sky=.34, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.4, .8, (780, 900), .02)))

@place
def midland(q):
    # Midland Circle on its last night, as The Defenders shows it: the real tower on West 42nd Street, a tall slab in two parts on a white base, white ledges in pairs at its corners; fire in the lobby and breaking out under the top ledges, smoke rolling off it
    s = Scene(); common(s); B = -18.; lat, lon = 40.76161, -73.99942; clear = put(sg.box(-62, -26, 46, 20), 0, 0, B); C = city(s, 'w42', lat, lon, 29 + B, ('1087539', '1085962', '1085803'), 640, lit=.75, clear=clear)
    s.m['street'].quad((-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)); r = rnd(6)
    R, E = windows(23, .13, .84, .08, .34, .34, .40, (.10, .5)); s.mat_('grid', tex=R, etex=E); R, E = windows(21, .15, .86, .10, .05, .22, .26, (.10, .45)); s.mat_('glass', tex=R, etex=E); R, E = windows(29, .5, .8, .12, .08, .10, .6, (.2, .6)); s.mat_('low', tex=R, etex=E)
    s.mat_('white', .95, emit=.10); s.mat_('road', .17); s.mat_('sea', .05, spec=.10); s.mat_('conc', .62); s.mat_('conc2', .40); s.mat_('dark', .05); s.mat_('f1', 1, emit=2.4); s.mat_('f2', 1, emit=1.0); s.mat_('f3', .8, emit=.42); s.mat_('walk', .24); s.mat_('leaf', .20)
    s.poly('walk', put(sg.box(-66, -24, 44, 19), 0, 0, B), 0, .4)
    U_ = so.unary_union([g for g, _, _ in C]).buffer(3); W4 = lambda *b: put(sg.box(*b), 0, 0, B)   # 42nd and 43rd Street, the highway along the Hudson with its lamps, the river
    for b in ((-190, -45, 420, -27), (-190, 46, 420, 58), (112, -500, 138, 700), (-196, -500, -158, 800), (-190, -128, 420, -116), (-190, 128, 420, 140)): s.poly('road', W4(*b).difference(U_), 0, .2)
    s.poly('sea', W4(-1400, -900, -214, 1400), 0, .5); s.poly('walk', W4(-214, -900, -200, 1400), 0, 1.4)
    for y in np.arange(-240, 620, 25): [(s.tube('conc2', [(*p, 0), (*p, 9)], .35, 4), s.box('f1', *p, 9, 1.6, 1.6, 1.1)) for p in (put(sg.Point(x, y), 0, 0, B).coords[0] for x in (-199, -156))]
    for x in np.arange(-140, 111, 25): [(s.tube('conc2', [(*p, 0), (*p, 9)], .35, 4), s.box('f1', *p, 9, 1.5, 1.5, 1.1)) for p in (put(sg.Point(x, y), 0, 0, B).coords[0] for y in (-46.5,))]
    with turned(s, 0, 0, 0, B):
        # the base: a tall glass lobby, a white band, a strip of windows, a deep white parapet, lower to the west
        for x0, x1, h in ((-62, -36, 13.), (-36, 34, 18.)):
            s.prism('low', 'conc2', sg.box(x0 + 1, -17, x1 - 1, 16).exterior.coords, 0, 6.6, uv=(3.4, 6.6)); s.box('white', (x0 + x1) / 2, -.5, 6.6, x1 - x0, 35, 1.7)
            s.prism('low', 'conc2', sg.box(x0 + .6, -17.6, x1 - .6, 16.6).exterior.coords, 8.3, 11.6, uv=(2.2, 3.3)); P_ = sg.box(x0, -18, x1, 17); s.poly('white', P_.difference(P_.buffer(-.8)), 11.6, h); s.poly('conc2', P_.buffer(-.7), h - 1.6, h - 1.)
        s.box('white', 8, -20.4, 5.2, 13, 6, .7)   # the canopy at the door
        # the slab: the long part in a pale grid with three dark slots across it, the corner in glass, a little prouder and taller
        g_ = sg.box(-31, -12.4, 9.4, 12.4); s.prism('grid', 'conc2', g_.exterior.coords, 16, 149, uv=(2.9, 3.05)); s.poly('white', g_.difference(g_.buffer(-.7)), 149, 150.6); s.prism('glass', 'conc2', sg.box(-32.4, -10, -31, 10).exterior.coords, 16, 144, uv=(2.6, 3.05))
        for z, a, b in ((58, -29, -8), (92, -22, 3), (124, -29, -10)): s.box('dark', (a + b) / 2, -12.45, z, b - a, .5, 2.2)
        s.box('dark', 10.2, -11, 16, 2.2, 3, 136); k_ = sg.box(11.2, -14.2, 31, 13.4); s.prism('glass', 'conc2', k_.exterior.coords, 16, 156, uv=(2.5, 3.05)); s.poly('white', k_.difference(k_.buffer(-.7)), 156, 157.4); s.poly('conc', sg.box(15, -9, 27, 8), 156, 160.5); s.poly('conc', sg.box(-22, -6, 2, 7), 149, 154)
        for z in np.arange(19.05, 156, 3.05): s.box('conc2', 21.1, -.4, z - .2, 20.3, 28.1, .42)   # the floor lines that wrap the glass
        L1 = lambda x0, y0, x1, y1, a, b, o=2.7: None
        near = sg.box(10.6, -17.2, 34, -14).union(sg.box(30.8, -17.2, 34, -2.5)); far = sg.box(30.8, 4.5, 34, 16.4).union(sg.box(23, 13.2, 34, 16.4)); west = sg.box(-34.6, -15.2, -30.8, -3).union(sg.box(-34.6, -15.2, -23, -12.2))
        for g, zz in ((near, (138.6, 132.5, 96, 89.9)), (far, (126.4, 120.3, 83.8, 77.7)), (west, (83.8, 77.7, 41, 35))): [s.poly('white', g, z, z + 1.5) for z in zz]
        # the fire: whole windows gone to flame under the top ledges, thinning out up and down, a few more lower; the lobby full of it
        for face, a0, a1 in (('s', 11.8, 30.4), ('e', -13.4, 12.6), ('g', -29, 8.6)):
            for a in np.arange(a0, a1 - 2, 2.5):
                for z in np.arange(16 + 3.05 * 6, 153, 3.05):
                    c_ = {'s': 26, 'e': -6, 'g': 6}[face]; p = 1.0 * math.exp(-((z - 126. + .25 * abs(a - c_)) / 5.6) ** 2 - ((a - c_) / 12.) ** 2) + .26 * math.exp(-((z - 108) / 15.) ** 2 - ((a - c_ * .6) / 13.) ** 2) + .22 * math.exp(-((z - 64) / 7.) ** 2 - ((a - c_ * .4 - 4) / 8.) ** 2)
                    if r.random() > p: continue
                    m = ('f1' if r.random() < .30 else 'f2') if p > .5 and r.random() < .7 else ('f2' if r.random() < .3 else 'f3'); w, h = 2.2, 2.35
                    s.box(m, *((a + 1.2, -14.35) if face == 's' else (31.15, a + 1.2) if face == 'e' else (a + 1.2, -12.55)), z + .42, *((w, .3) if face != 'e' else (.3, w)), h)
        for a in np.arange(-10, 32, 3.35): s.box('f1' if 0 < a < 20 else 'f2', a + 1.5, -17.2, .5, 2.9, .4, r.uniform(4.2, 5.8))
        for a in np.arange(-15, 14, 3.35): s.box('f2' if a < 0 else 'f3', 33.2, a + 1.5, .5, .4, 2.9, r.uniform(3.4, 5.6))
        s.lamp(24, -30, 121, 620); s.lamp(47, -8, 122, 560); s.lamp(8, -30, 7, 900); s.lamp(42, -22, 8, 700); s.lamp(-20, -44, 24, 1500); s.lamp(-50, -40, 16, 700); s.lamp(30, -60, 60, 3600)
        FX = [np.array([*(Rz(B) @ np.array([x, y, 0]))[:2], z]) for x, y, z in ((22, -17, 118), (33, -4, 118), (5, -14, 122), (10, -19, 5))]
    for i in range(46): u, v = r.uniform(-20, 110), r.uniform(-112, -58); x, y = UV(u, v); any(g.distance(sg.Point(x, y)) < 5 for g, _, _ in C) or tree(s, 'leaf', x, y, 0, r.uniform(3.6, 5), r.uniform(8, 11), r)
    lit, hot, z = s.shoot((*UV(4, 0), 95), 995, spp=24 if q else 170, key=2.6, sky=.26, scale=.5 if q else 1); W_ = UV(74, 6)
    lit = smoke(s, lit, z, [(*FX[0][:2], FX[0][2] + 6, 9, 34, 84, W_[0], W_[1], 2.4, .60, 1.3), (*FX[1][:2], FX[1][2] + 4, 8, 32, 88, W_[0] * 1.15, W_[1] * 1.15, 2.4, .54, 1.3), (*FX[2][:2], FX[2][2] + 6, 7, 26, 76, W_[0], W_[1], 2.0, .58, .9), (*FX[3][:2], 5, 10, 30, 52, 40, -6, .7, .34, .6)], 83, 150, 26 if q else 60)
    return ring(finish(grade(clean(lit), hot, z, 1.45, .8, (1090, 620), .02)))
def house(s, x, y, a, w=8., d=13., h=6.2, g=3.4, wall='clap', seed=0, lit=(), porch=True, chim=True, bay=False):   # a two-storey frame house, its gable to the street
    r = rnd(seed); Z = .6
    with turned(s, x, y, 0, a):
        s.box('base', 0, 0, 0, w + .1, d + .1, Z); s.box(wall, 0, 0, Z, w, d, h); [s.box('trim', 0, 0, Z + i * .34, w + .05, d + .05, .035) for i in range(1, int(h / .34))]; [s.box('trim', i * w / 2, j * d / 2, Z, .28, .28, h) for i in (-1, 1) for j in (-1, 1)]
        gend(s, wall, 0, 0, Z + h, w, g, 'y', -d / 2 - .01); gend(s, wall, 0, 0, Z + h, w, g, 'y', d / 2 + .01); gable(s, 'shing', 0, 0, Z + h, w, d, g, .55, 'y', .22); [s.tube('trim', [(i * (w / 2 + .55), -d / 2 - .56, Z + h - .5), (0, -d / 2 - .56, Z + h + g)], .13, 5) for i in (-1, 1)]
        def win(px, pz, on, ww=1.05, hh=1.65, side=0):
            k = 'warm' if on else 'pane'
            if side == 0: s.box('trim', px, -d / 2 - .06, pz - .16, ww + .34, .14, hh + .34); s.box(k, px, -d / 2 - .14, pz, ww, .05, hh); s.box('trim', px, -d / 2 - .18, pz + hh * .48, ww, .05, .09)
            else: s.box('trim', side * (w / 2 + .06), px, pz - .16, .14, ww + .34, hh + .34); s.box(k, side * (w / 2 + .14), px, pz, .05, ww, hh); s.box('trim', side * (w / 2 + .18), px, pz + hh * .48, .05, ww, .09)
        for i, px in enumerate((-w * .26, w * .26)): win(px, Z + 3.7, i in lit)
        win(0, Z + h + .7, 2 in lit, .8, 1.2)
        for i, py in enumerate(np.linspace(-d * .34, d * .34, 4)): win(py, Z + 3.7, r.random() < .10, side=1); win(py, Z + .9, r.random() < .3, side=1)
        win(-w * .24, Z + .8, 3 in lit, 1.7, 1.7); s.box('trim', w * .24, -d / 2 - .06, Z, 1.3, .14, 2.5); s.box('door', w * .24, -d / 2 - .14, Z, 1.0, .06, 2.2)
        if porch:
            q_ = 2.3; s.box('trim', 0, -d / 2 - q_ / 2, .3, w + .4, q_, .3); [s.box('trim', px, -d / 2 - q_ + .15, Z, .2, .2, 2.5) for px in np.linspace(-w / 2 + .1, w / 2 - .1, 5)]; s.m['shing'].quad((-w / 2 - .4, -d / 2 - q_ - .35, Z + 2.5), (w / 2 + .4, -d / 2 - q_ - .35, Z + 2.5), (w / 2 + .4, -d / 2, Z + 3.4), (-w / 2 - .4, -d / 2, Z + 3.4)); s.box('trim', 0, -d / 2 - q_ + .12, Z + 2.35, w + .5, .2, .3); [s.box('trim', px, -d / 2 - q_ + .15, Z, .06, .06, .9) for px in np.arange(-w / 2 + .3, w * .10, .3)]; s.box('trim', -w * .20, -d / 2 - q_ + .15, Z + .85, w * .6, .1, .1); [s.box('base', w * .24, -d / 2 - q_ - .25 - i * .32, 0, 1.6, .34, .5 - i * .16) for i in range(3)]
        if chim: s.box('brick', w * .22, d * .16, Z + h, .8, .8, g + 1.1); s.box('trim', w * .22, d * .16, Z + h + g + 1.1, 1, 1, .15)
@place
def kamala(q):
    # Kamala's street in Jersey City, late: frame houses shoulder to shoulder, everyone asleep but her
    s = Scene(); common(s); s.mat_('carB', .46, spec=.25); s.mat_('clap', .62); s.mat_('clap2', .40); s.mat_('clap3', .28); s.mat_('trim', .80); s.mat_('shing', .20); s.mat_('base', .42); s.mat_('brick', .24); s.mat_('door', .14); s.mat_('warm', 1, emit=1.0); s.mat_('hers', 1, emit=1.7); s.mat_('street', .15); s.mat_('walk', .27); s.mat_('grass', .13); s.mat_('line', .55); s.mat_('crown', .30); s.mat_('dash', .5); r = rnd(17)
    s.ground('grass', lambda x, y: .06 * np.sin(x * .8) * np.sin(y * .7), -200, 160, -120, 220, 300); s.box('street', -20, -21, .1, 420, 10, .06); [s.box('walk', -20, y, .1, 420, 2., .2) for y in (-14.2, -27.8)]; [s.box('dash', x, -21, .17, 3, .16, .02) for x in np.arange(-180, 120, 9)]
    s.box('street', 40, 0, .1, 9, 400, .06); s.box('grass', 40, -21, .02, 1, 1, .01)
    W_ = [('clap2', 7.4, 6.0), ('clap', 7.8, 6.4), ('clap3', 7.2, 6.2), ('clap2', 8, 6.6), ('clap', 7.6, 6.0)]
    s.mat_('clapk', .9); house(s, 0, 0, 0, 8.6, 13.5, 6.4, 3.8, 'clapk', 1, (3,)); s.box('hers', 8.6 * .26, -6.75 - .2, .6 + 3.7, 1.15, .1, 1.75); s.box('trim', 8.6 * .26, -6.75 - .27, .6 + 3.7 + .82, 1.2, .08, .12); s.box('trim', 8.6 * .26, -6.75 - .27, .6 + 3.7, .09, .08, 1.75); s.lamp(8.6 * .26, -10.4, 6.4, 34); s.lamp(2.2, -11.5, 9.4, 40)
    for i, x in enumerate((-10.6, -20.6, -30.8, -41.0, -51.4, -62, -73, -84)): k, w, h = W_[i % 5]; house(s, x, r.uniform(-.4, .8), 0, w, r.uniform(11.5, 14), h, r.uniform(2.9, 3.8), k, 10 + i, ((3,) if i in (3,) else ()))
    for i, x in enumerate((10.8, 21.2, 31)): k, w, h = W_[(i + 2) % 5]; house(s, x, r.uniform(-.4, .8), 0, w, 12.6, h, 3.3, k, 30 + i, ((3,) if i == 1 else ()))
    for i in range(14): x = -96 + i * 10.4; (abs(x - 40) > 9) and house(s, x, 37 + r.uniform(-1, 1), 180, 7.6, 12.6, 6.2, r.uniform(2.9, 3.7), W_[(i * 3) % 5][0], 50 + i, (), True)
    for i in range(14): x = -96 + i * 10.4; (abs(x - 40) > 9) and house(s, x, -40.5 + r.uniform(-1, 1), 180, 7.6, 12.6, 6.0, r.uniform(2.9, 3.7), W_[(i * 2 + 1) % 5][0], 80 + i, (), True)
    for x in np.arange(-90, 36, 10.4): s.box('trim', x + 5.2, 17, 0, .1, 18, 1.7); s.box('trim', x + 5.2, 19, 0, 10.4, .1, 1.7)
    for x, y in ((-8, 13), (-26, 15), (3, 15), (-46, 14), (16, 14), (-14, 23), (-60, 22), (26, 22), (-36, 24)): leafy(s, 'crown' if r.random() < .6 else 'leaf', x, y, 0, r.uniform(2.2, 3.4), r.uniform(6, 9), r)
    for x in (-4.6 - 1, -25.4, -46, -66, 15.6): leafy(s, 'crown', x, -12.8, .2, r.uniform(1.7, 2.3), r.uniform(6, 7.6), r)
    for x, y, a in ((6, -17.6, 180), (-6.2, -17.6, 180), (-14, -17.6, 180), (-27, -17.6, 180), (-38, -17.6, 180), (13, -24.4, 0), (-2, -24.4, 0), (-19, -24.4, 0), (-33, -24.4, 0), (22, -17.6, 180), (-52, -24.4, 0), (-60, -17.6, 180)): car(s, x, y, .16, a + r.uniform(-1, 1), r)
    P = [(-76, -13.4), (-44, -13.4), (-12, -13.4), (20, -13.4), (52, -13.4)]   # the poles and their wires
    for x, y in P: s.tube('trunk', [(x, y, 0), (x, y, 10)], .16, 7); s.box('trunk', x, y, 9.2, .18, 2.2, .18); s.lathe('kit', [(.32, 7.4), (.32, 8.6), (0, 8.7)], x + .4, y, 0, 10)
    for (x, y), (x2, y2) in zip(P, P[1:]): [s.tube('line', [(x + (x2 - x) * t, y + o, 9.35 - 1.3 * 4 * t * (1 - t)) for t in np.linspace(0, 1, 12)], .035, 4, cap=False) for o in (-1, 0, 1)]
    for x in (-28, 34): lampost(s, x, -27.4, 0, 7, 110)
    lit, hot, z = s.shoot((2.24, -6.8, 5.2), 176, spp=24 if q else 160, key=3.0, sky=.27, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.4, .8, (200, 190), .02)))

def curved(s, k, x, y, z, w, d, h, a=0, lift=1.2, hip=.55, n=(150, 90), rib=.10, p=1.55):   # a Chinese roof: steep at the ridge, easing out to eaves that turn up at the corners
    U, V = np.meshgrid(np.linspace(-1, 1, n[0]), np.linspace(-1, 1, n[1])); X, Y = U * w / 2, V * d / 2; e = np.minimum(1 - np.abs(V), np.maximum((1 - np.abs(U)) * w / d / hip, 0)); e = np.clip(e, 0, 1); Z = h * (e ** p * .62 + e * .38) + lift * (np.abs(U) ** 7 * np.abs(V) ** 7) + rib * np.abs(np.sin(np.where(1 - np.abs(V) <= (1 - np.abs(U)) * w / d / hip, X, Y) * 5.2)); i = (np.arange(n[1] - 1)[:, None] * n[0] + np.arange(n[0] - 1)).reshape(-1); M = Rz(a); g = np.stack([X, Y, Z], 2).reshape(-1, 3); s.m[k].add(g @ M.T + (x, y, z), np.r_[np.c_[i, i + 1, i + n[0] + 1], np.c_[i, i + n[0] + 1, i + n[0]]])
    L = w / 2 - d / 2 * hip; s.tube('ridge', (np.array([(-L - 1, 0, h + .9), (-L, 0, h + .35), (0, 0, h + .2), (L, 0, h + .35), (L + 1, 0, h + .9)]) @ M.T) + (x, y, z), .30, 6)
    for i in (-1, 1):
        for j in (-1, 1): t = np.linspace(0, 1, 16); e = 1 - t; Q = np.c_[i * (L + (w / 2 - L) * t), j * d / 2 * t, h * (e ** p * .62 + e * .38) + lift * ((L + (w / 2 - L) * t) / (w / 2)) ** 7 * t ** 7 + .2]; s.tube('ridge', Q @ M.T + (x, y, z), .22, 6)
def hallroof(s, k, x, y, z, w, d, h, lift=2., g=.70, m=.40, p=1.9, n=(260, 120), rib=.13):   # hip and gable: one long roof easing out to deep eaves, a shorter skirt round the ends with the gable standing over it
    U, V = np.meshgrid(np.linspace(-1, 1, n[0]), np.linspace(-1, 1, n[1])); X, Y = U * w / 2, V * d / 2; ev = 1 - np.abs(V); A = np.abs(U); es = np.where(A <= g, 9., np.clip((1 - A) / (1 - g), 0, 1) * m); e = np.minimum(ev, es); end = es < ev; zf = lambda e: h * (e ** p * .60 + e * .40); Z = zf(e) + lift * (A ** 9 * np.abs(V) ** 9) + .5 * lift * A ** 14 + rib * np.abs(np.sin(np.where(end, Y, X) * 4.2)); i = (np.arange(n[1] - 1)[:, None] * n[0] + np.arange(n[0] - 1)).reshape(-1); s.m[k].add(np.stack([X, Y, Z], 2).reshape(-1, 3) + (x, y, z), np.r_[np.c_[i, i + 1, i + n[0] + 1], np.c_[i, i + n[0] + 1, i + n[0]]])
    G = g * w / 2; s.tube('ridge', np.array([(-G - .9, 0, h + 1.7), (-G - .2, 0, h + .7), (-G + 2, 0, h + .35), (0, 0, h + .25), (G - 2, 0, h + .35), (G + .2, 0, h + .7), (G + .9, 0, h + 1.7)]) + (x, y, z), [.2, .42, .44, .44, .44, .42, .2], 7)
    for i in (-1, 1):
        for j in (-1, 1): e = np.linspace(1, m, 12); s.tube('ridge', np.c_[np.full(12, i * G), j * (1 - e) * d / 2, zf(e) + .25] + (x, y, z), .30, 6); e = np.linspace(m, 0, 14); u_ = 1 - e / m * (1 - g); v_ = 1 - e; s.tube('ridge', np.c_[i * u_ * w / 2, j * v_ * d / 2, zf(e) + lift * u_ ** 9 * v_ ** 9 + .5 * lift * u_ ** 14 + .25] + (x, y, z), .30, 6)
def thatch(s, k, x, y, z, w, d, h, a=0, r=None):   # a straw roof: plain, thick, hipped, soft at every edge
    r = r or rnd(int(w * 99)); n1 = noise2(int(w * 7), 5); m, n = 90, 70; U, V = np.meshgrid(np.linspace(-1, 1, m), np.linspace(-1, 1, n)); e = np.minimum(1 - np.abs(V), (1 - np.abs(U)) * w / d / .8); X, Y = U * w / 2, V * d / 2; Z = h * np.clip(e, 0, 1) ** .92; Z = Z - .5 * h * .3 * np.exp(-((e - 1) / .12) ** 2); st = np.where(1 - np.abs(V) <= (1 - np.abs(U)) * w / d / .8, X, Y); Z = Z + .16 * n1(st * 3.2, e * 1.4) + .10 * np.sin(e * 22) * (e > .03) + .06 * r.normal(0, 1, X.shape); M = Rz(a); i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).reshape(-1); g = np.stack([X, Y, Z], 2).reshape(-1, 3); s.m[k].add(g @ M.T + (x, y, z), np.r_[np.c_[i, i + 1, i + m + 1], np.c_[i, i + m + 1, i + m]])
    E = np.r_[np.c_[np.linspace(-1, 1, 60), np.full(60, -1)], np.c_[np.full(40, 1), np.linspace(-1, 1, 40)], np.c_[np.linspace(1, -1, 60), np.full(60, 1)], np.c_[np.full(40, -1), np.linspace(1, -1, 40)]] * (w / 2, d / 2); j = np.arange(len(E) - 1); lo = r.uniform(-.62, -.38, len(E)); s.m[k].add(np.r_[np.c_[E, np.full(len(E), .05)], np.c_[E * .985, lo]] @ M.T + (x, y, z), np.r_[np.c_[j, j + len(E), j + len(E) + 1], np.c_[j, j + len(E) + 1, j + 1]])
@place
def talo(q):
    # Ta Lo from over its lake: the great hall with its one sweeping tiled roof on white stone terraces, the broad stairs, long straw-roofed houses either side of the green, rocks along the shore, the crooked jetty, bamboo behind
    s = Scene(); common(s); s.mat_('tile', .78, smooth=True); s.mat_('ridge', 1.); s.mat_('thatch', .50, smooth=True); s.mat_('wood', .20); s.mat_('stone', .90); s.mat_('land', .22, smooth=True); s.mat_('rock', .50, smooth=True); s.mat_('sea', .07, spec=.16, smooth=True); s.mat_('lit', .9, emit=1.6); s.mat_('hot', 1, emit=5); s.mat_('path', .44); s.mat_('bam', .27); r = rnd(23); n1, n2, n3 = noise2(61), noise2(62, 6), noise2(63, 7)
    uv = lambda x, y: (.9135 * x + .4067 * y, -.4067 * x + .9135 * y); shore = lambda u, v: .42 * (u + 0) + .907 * (v + 0) + 37 - 9 * n1(u * .02, v * .02) + 4 * n2(u * .06, v * .06) + 26 * sm(-40, -80, u)
    def land(x, y): u, v = uv(x, y); d = shore(u, v); return -5 + 7.4 * sm(-9, 9, d) + 1.2 * sm(10, 60, d) + 1.1 * n2(x * .03, y * .03) * sm(4, 40, d) * sm(24, 60, np.hypot(x, y)) + .5 * n3(x * .3, y * .3) * (d < 9)
    s.ground('land', land, -260, 320, -260, 340, 700); s.ground('sea', lambda x, y: .10 * n2(x * .14, y * .22) + .05 * n3(x * .5, y * .6), -700, 500, -500, 700, 700); L0 = 3.2
    T = 12   # how the hall is turned
    with turned(s, 0, 0, L0, T):
        s.box('stone', 0, 0, -2, 40, 27, 3.4); s.box('stone', 0, 0, 1.4, 35, 22, 1.3); [s.box('stone', 0, -11.4 - i * .8, -2, 8.4, .84, 4.4 - i * .42) for i in range(11)]; [s.side('stone', [(-20.4, -2), (-10.6, -2), (-10.6, 3.6), (-11.6, 3.6), (-20.4, -.2)], o - .3, o + .3, (np.array([[0, 1., 0], [1, 0, 0], [0, 0, 1.]]), np.zeros(3))) for o in (-4.5, 4.5)]
        for w_, d_, z_ in ((39.4, 26.4, 1.4), (34.6, 21.6, 2.7)): [s.box('stone', x, j * d_ / 2, z_, .34, .34, 1.1) for x in np.arange(-w_ / 2, w_ / 2 + .1, 2.) for j in (-1, 1) if not (j < 0 and abs(x) < 4.4)]; [s.box('stone', i * w_ / 2, y, z_, .34, .34, 1.1) for y in np.arange(-d_ / 2, d_ / 2 + .1, 2.) for i in (-1, 1)]; [s.box('stone', 0, d_ / 2, z_ + .8, w_, .2, .2), *[s.box('stone', i * w_ / 2, 0, z_ + .8, .2, d_, .2) for i in (-1, 1)], *[s.box('stone', i * (w_ / 4 + 2.2), -d_ / 2, z_ + .8, w_ / 2 - 4.4, .2, .2) for i in (-1, 1)]]
        s.box('wood', 0, 0, 2.7, 25, 13, 5.4); s.box('lit', 0, -6.6, 3.2, 21, .1, 3.8); [s.box('wood', x, -6.7, 2.7, .5, .3, 5) for x in np.arange(-10.5, 11, 2.1)]; [s.box('wood', x, j * 9.2, 2.7, .7, .7, 5) for x in np.arange(-15, 15.1, 5) for j in (-1, 1)]
        hallroof(s, 'tile', 0, 0, 6.6, 43, 28, 12.8); s.lamp(27, 2, 15, 420); s.lamp(27, -10, 12, 160)
        [s.lathe('hot', [(.1, 5.2), (.55, 5.6), (.55, 6.3), (.1, 6.7)], x, -9.6, 0, 10) for x in np.arange(-12.5, 13, 5)]; s.lamp(0, -16, 6, 170); s.lamp(-13, -15, 5, 110); s.lamp(13, -15, 5, 110)
    H = [(-34, -4, 17, 8.4, 34), (-46, 13, 14, 8, 24), (-29, 25, 13, 7.6, 14), (32, -13, 16, 8.8, 0), (52, -15, 13, 8.4, -10), (44, 6, 15, 8, 10), (35, 27, 14, 7.6, 18), (56, 23, 11, 7.4, 2), (-52, 31, 13, 7.6, 30), (-62, 0, 13, 7.6, 40)]
    for i, (u, v, w, d, a) in enumerate(H):   # long low houses, open-fronted, under plain straw
        x, y = UV(u, v); z = float(land(np.array(x), np.array(y)))
        with turned(s, x, y, z - .3, a + 24): s.box('stone', 0, 0, 0, w + .6, d + .6, .7); s.box('wood', 0, .6, .7, w - 1.6, d - 2.6, 3.); s.box('lit' if i % 3 != 1 else 'wood', -w * .12, -d / 2 + 1.84, 1.2, w * .42, .08, 1.7); [s.tube('wood', [(px, -d / 2 + .5, .7), (px, -d / 2 + .5, 3.7)], .14, 5) for px in np.linspace(-w / 2 + .7, w / 2 - .7, 6)]; thatch(s, 'thatch', 0, 0, 3.6, w + 2.2, d + 2.2, 4.0)
        if i % 3 != 1: s.lamp(*UV(u - .4, v - d * .75), z + 2.6, 52)
    J = [UV(-24, -22), UV(-28, -36), UV(-42, -37), UV(-44, -47), UV(-60, -48)]; g = sg.LineString(J).buffer(1.3, cap_style=2, join_style=2); s.poly('stone', g, 1.5, 1.9); [s.tube('wood', [(*p, -3), (*p, 2.7)], .17, 5) for t in np.linspace(0, 1, 18) for p in (sg.LineString(J).parallel_offset(1.2, o).interpolate(t, normalized=True).coords[0] for o in ('left', 'right'))]; s.lamp(*UV(-59, -47), 3.8, 60); s.m['hot'].add(I1[0] * .4 + (*UV(-59.6, -47.6), 3.2), I1[1])
    ribbon(s, 'path', bez(tuple(UV(-24, -23)), tuple(UV(-20, -18)), tuple(UV(-15, -23)), tuple(UV(-8, -25)), n=24), 2.6, land, .12, 1.5); ribbon(s, 'path', bez(tuple(UV(-8, -25)), tuple(UV(10, -26)), tuple(UV(24, -22)), tuple(UV(80, -30)), n=24), 2.4, land, .12, 1.5)
    for i in range(2600):   # rocks along the shore
        v = r.uniform(-120, 90); u = r.uniform(-130, 110); x, y = UV(u, v); d = float(shore(np.array(u), np.array(v)))
        if abs(d + .5) < 4.5: K = r.uniform(.5, 1.9); m = I1[0] * K * (1, 1, .7) * (1 + .4 * r.random((len(I1[0]), 1))); s.m['rock'].add(m + (x, y, .5), I1[1])
    for u, v, a in ((-63, -53, 40), (-52, -42, 10)):   # boats at the jetty
        with turned(s, *UV(u, v), .1, a): s.poly('thatch', sg.Polygon([(-4, -.7), (2.4, -.9), (4.4, 0), (2.4, .9), (-4, .7)]), -.2, .6); s.poly('wood', sg.Polygon([(-3.6, -.5), (2.2, -.6), (3.6, 0), (2.2, .6), (-3.6, .5)]), .55, .64); s.lathe('thatch', [(1.0, .6), (.9, 1.6), (0, 2.)], -.8, 0, 0, 10)
    hs = so.unary_union([sg.Point(*UV(u, v)).buffer(11) for u, v, *_ in H] + [sg.Point(0, 0).buffer(27)])
    for i in range(1700):
        u, v = r.uniform(-150, 100), r.uniform(-60, 110); x, y = UV(u, v); p = sg.Point(x, y); d = float(shore(np.array(u), np.array(v)))
        if d < 7 or hs.distance(p) < .5 or (hs.distance(p) < 11 and r.random() < .72) or (v < 4 and u > -70) or (v < 14 and r.random() < .7): continue
        z = float(land(np.array(x), np.array(y))); tree(s, r.choice(['bam', 'leaf', 'leaf', 'leaf2']), x, y, z, r.uniform(2.6, 4.4), r.uniform(7, 12), r)
    lit, hot, z = s.shoot((0, -2, L0 + 11), 440, spp=24 if q else 160, key=3.3, sky=.26, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (490, 260), .03)))

HORSE = None
def horse():   # one carved horse, mid-leap, a metre and a half long
    global HORSE
    if HORSE is None:
        def f(p):
            q = p * (1, 1, 1); d = ell(q, (0, 0, 1.22), (.60, .21, .27)); d = smin(d, ell(q, (.42, 0, 1.28), (.26, .20, .27)), .12); d = smin(d, ell(q, (-.44, 0, 1.28), (.27, .21, .27)), .12); d = smin(d, cap(q, (.52, 0, 1.38), (.84, 0, 1.93), .17, .10), .10); d = smin(d, cap(q, (.84, 0, 1.95), (1.16, 0, 1.68), .105, .06), .05); d = smin(d, cap(q, (.80, 0, 2.0), (.78, 0, 2.16), .035, .01), .02); m = np.abs(q * (1, 1, 1) - (0, 0, 0)); a = np.stack([q[..., 0], np.abs(q[..., 1]), q[..., 2]], -1)
            for P in ([(.46, .12, 1.12), (.82, .13, .92), (.74, .13, .56)], [(-.50, .12, 1.12), (-.70, .13, .80), (-1.02, .13, .52)]): d = smin(d, cap(a, P[0], P[1], .10, .055), .06); d = smin(d, cap(a, P[1], P[2], .052, .035), .03)
            d = smin(d, cap(q, (-.66, 0, 1.40), (-1.02, 0, 1.12), .07, .04), .04); return smin(d, cap(q, (.46, 0, 1.62), (.74, 0, 2.06), .05, .05), .03)
        HORSE = skin(f, (-1.3, -.4, .3), (1.4, .4, 2.3), 96)
    return HORSE
@place
def carousel(q):
    # the carousel in Central Park as The Punisher shows it: a pale canvas roof with grey stripes coming to a point, carved crests round the eaves over a deep band, posts, the bulbs and the horses inside, a rail round it, one bench facing it
    s = Scene(); common(s); s.mat_('grass', .13, smooth=True); s.mat_('path', .36); s.mat_('stone', .62); s.mat_('roofa', .90); s.mat_('roofb', .54); s.mat_('band', .30, spec=.2); s.mat_('post', .80); s.mat_('wood', .5); s.mat_('horse', .95, smooth=True); s.mat_('brass', .95, emit=.5); s.mat_('bulb', 1, emit=9); s.mat_('floor', .17); s.mat_('mirror', .9, emit=.55); s.mat_('kitk', .5); r = rnd(31); n1 = noise2(71)
    s.ground('grass', lambda x, y: .10 * n1(x * .09, y * .09) - .12 + 0 * x, -110, 90, -80, 110, 420); N = 16; R_ = 9.4; pt = lambda R, i, z: (R * math.cos((i + .5) * 2 * math.pi / N), R * math.sin((i + .5) * 2 * math.pi / N), z)
    s.poly('path', sg.Point(0, 0).buffer(15.5, 48), 0, .10); s.poly('path', sg.LineString(bez((-12, -8), (-28, -14), (-36, 4), (-90, -6), n=30)).buffer(2.6), 0, .09); s.poly('path', sg.LineString(bez((9, -11), (20, -26), (34, -22), (70, -46), n=30)).buffer(2.6), 0, .085); s.poly('path', sg.LineString(bez((6, 13), (16, 26), (8, 40), (30, 80), n=30)).buffer(2.4), 0, .08)
    s.lathe('stone', [(R_ + 1.2, 0), (R_ + 1.2, .35), (R_ + .5, .35), (R_ + .5, .7), (0, .7)], 0, 0, .1, 64); s.lathe('floor', [(9.1, .8), (9.1, 1.05), (3, 1.05)], 0, 0, 0, 64)
    e0 = 5.3
    for i in range(N):
        k = 'roofa' if i % 2 else 'roofb'; a, b = pt(R_ + .25, i, e0), pt(R_ + .25, i + 1, e0); c, d = pt(2.1, i, 8.3), pt(2.1, i + 1, 8.3); s.m[k].quad(a, b, d, c); s.m['wood'].quad(*[(p[0], p[1], p[2] - .12) for p in (a, b, d, c)]); f, g = pt(R_ + .30, i, e0 - .42), pt(R_ + .30, i + 1, e0 - .42); s.m['roofa'].quad(f, g, (b[0], b[1], e0 + .15), (a[0], a[1], e0 + .15)); s.tube('roofb', [pt(R_ + .27, i, e0 + .06), pt(2.1, i, 8.33)], .05, 5); h0, h1 = np.array(pt(R_ + .46, i, 0)), np.array(pt(R_ + .46, i + 1, 0)); s.m['band'].quad(h0 + (0, 0, e0 - .95), h1 + (0, 0, e0 - .95), h1 + (0, 0, e0 - .05), h0 + (0, 0, e0 - .05)); [s.m['brass'].add([h0 + (h1 - h0) * f0 + (0, 0, e0 - .05), h0 + (h1 - h0) * f1 + (0, 0, e0 - .05), *[h0 + (h1 - h0) * (f0 + (f1 - f0) * (.5 + .5 * math.cos(w_))) + (0, 0, e0 + hh * math.sin(w_)) for w_ in np.linspace(.1, math.pi - .1, 9)]], [(0, 1, 2)] + [(0, 2 + j, 3 + j) for j in range(8)]) for f0, f1, hh in ((.02, .20, .34), (.20, .38, .40), (.36, .64, .86), (.62, .80, .40), (.80, .98, .34))]
        p0, p1 = np.array(pt(R_ + .40, i, e0 - .05)), np.array(pt(R_ + .40, i + 1, e0 - .05)); [s.m['bulb'].add(I1[0] * .085 + (p0 + (p1 - p0) * t) * (.985, .985, 1) + (0, 0, -1.06), I1[1]) for t in np.linspace(0, 1, 8, False)]
        x, y, _ = pt(R_ - .1, i, 0); s.tube('post', [(x, y, .8), (x, y, e0 - .5)], .19, 8)
        p, w = pt(1.9, i, 8.3), pt(1.9, i + 1, 8.3); s.m['mirror'].quad(p, w, (w[0], w[1], 9.4), (p[0], p[1], 9.4)) if False else None; a, b = pt(2.15, i, 8.32), pt(2.15, i + 1, 8.32); s.m[k].add([a, b, (0, 0, 9.7)], [[0, 1, 2]])
    s.lathe('stone', [(2.0, .8), (2.0, 4.9)], 0, 0, 0, 16); [s.m['mirror'].quad(*[(2.06 * math.cos(t), 2.06 * math.sin(t), z) for t, z in ((a, 1.6), (a + .3, 1.6), (a + .3, 4.2), (a, 4.2))]) for a in np.arange(0, 6.28, .3927)]
    s.lathe('roofb', [(.55, 9.25), (.42, 9.9), (.16, 10.3), (.12, 11.1), (0, 11.5)], 0, 0, 0, 12)
    for R1, n, o in ((8.0, 15, .1), (6.0, 11, .2), (4.1, 7, 0)):
        for i in range(n): t = o + i * 2 * math.pi / n; x, y = R1 * math.cos(t), R1 * math.sin(t); h = 1.0 + .34 * math.sin(i * 2.4); lay(s, 'horse', horse(), x, y, h - .28, math.degrees(t) + 90, 1.0); s.tube('brass', [(x, y, 1.05), (x, y, 5.6)], .035, 5)
    [s.lamp(6.6 * math.cos(t), 6.6 * math.sin(t), 4.3, 11) for t in np.arange(.2, 6.28, .785)]; [s.lamp(12.2 * math.cos(t), 12.2 * math.sin(t), 2.4, 13) for t in np.arange(-2.7, .3, .42)]
    for t in np.arange(0, 6.28, .035):   # the low rail round it, with its gate left open
        if abs((t - 5.05 + math.pi) % (2 * math.pi) - math.pi) > .16: s.tube('iron', [(13 * math.cos(t), 13 * math.sin(t), .1), (13 * math.cos(t), 13 * math.sin(t), 1.15)], .028, 4, cap=False)
    s.tube('iron', [(13 * math.cos(t), 13 * math.sin(t), 1.12) for t in np.linspace(5.21, 5.05 - .16 + 2 * math.pi, 90)], .045, 5)
    x, y = UV(-6.5, -18.2); a = math.degrees(math.atan2(-y, -x)) - 90
    with turned(s, x, y, .1, a + 180): [s.box('wood', 0, -.32 + i * .16, .44, 2.6, .12, .05) for i in range(4)]; [s.box('wood', 0, .32 + i * .03, .62 + i * .17, 2.6, .05, .12) for i in range(3)]; [s.box('iron', o, 0, 0, .08, .7, .44) for o in (-1.2, 0, 1.2)]
    for u, v in ((-20, -10), (17, -17), (-13, 19)): x, y = UV(u, v); lampost(s, x, y, 0, 4.2, 34, 'bulb')
    for i in range(150):
        u, v = r.uniform(-75, 34), r.uniform(-32, 56); x, y = UV(u, v); d = math.hypot(x, y)
        if d < 19 or (v < -4 and u > -32 and r.random() < .92) or (u < -12 and v < 2 and r.random() < .6) or sg.LineString(bez((-12, -8), (-28, -14), (-36, 4), (-90, -6), n=12)).distance(sg.Point(x, y)) < 5: continue
        leafy(s, r.choice(['leaf', 'leaf2', 'leaf']), x, y, 0, r.uniform(2.6, 4.4), r.uniform(7, 11), r)
    [s.lamp(*UV(u_, v_), 17, 210) for u_, v_ in ((-13, -9), (11, -12), (-3, -17))]; lit, hot, z = s.shoot((0, 0, 5.2), 142, spp=24 if q else 180, key=2.6, sky=.22, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (155, 90), .02)))

@place
def tiamut(q):
    # Tiamut stopped halfway out of the Indian Ocean and turned to stone, as the film leaves him: the head lying back with its round eyes, the two great horns standing out of the sea either side and leaning in to it, cloud round their feet
    s = Scene(); common(s); s.mat_('marble', .90, smooth=True); s.mat_('sea', .05, spec=.10, smooth=True); s.mat_('foam', .44, smooth=True); s.mat_('hull', .5); s.mat_('hot', 1, emit=6); r = rnd(2); m1, m2, m3, m4 = noise2(51, 5), noise2(52, 5), noise2(53, 6), noise2(54, 5)
    def rough(p, k=1.):   # worn rock: slabs, cracks, pits
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; a, b = x + .6 * y, z - .35 * y + .2 * x; w = m1(a * .012, b * .012) * 14; c1 = np.abs(m2((a + w) * .016, (b - w) * .024)); c2 = np.abs(m3((b + w) * .034 + 9, (a - y * 1.3) * .030)); return k * (1.5 * m4(a * .03, b * .03) + 1.0 * m3(a * .08, b * .07) + 2.6 * np.exp(-(c1 / .035) ** 2) + 1.7 * np.exp(-(c2 / .035) ** 2))
    def skull(p):   # looks down -y and up: a great dome, flattened in front, a broad ribbed band over the crown and down between the eyes
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; X = np.abs(x); d = ell(p, (0, 22, 34), (98, 118, 122)); pl = (y * -.80 + z * .60) - 97; d = -smin(-d, -pl, 34); return d
    EY = []
    for dx, dy, dz, R in ((.50, -.62, .50, 25), (.46, -.90, .05, 22)):   # where each eye sits on that dome, and which way it faces there
        v = np.array([dx, dy, dz]); v /= np.linalg.norm(v); T_ = np.linspace(20, 160, 600); P_ = np.array([0, 10, 44.]) + T_[:, None] * v; c = P_[np.argmax(skull(P_) > 0)]; g = np.array([skull((c + e)[None])[0] - skull((c - e)[None])[0] for e in np.eye(3) * 2]); EY.append((c, g / np.linalg.norm(g), R))
    def face(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; X = np.abs(x); a = np.stack([X, y, z], -1); d = skull(p); e = 25 + .05 * np.clip(z, 0, 200); d = d - 7.5 * sm(3.5, -3.5, X - e); d = d + 3.6 * (np.exp(-((X - 8.5) / 2.4) ** 2) + np.exp(-((X - 18) / 2.4) ** 2)); d = d + 4.4 * np.exp(-((X - 86 - .10 * (y + 40)) / 3.4) ** 2)
        for c, n, R in EY: v = a - c; h_ = v @ n; q_ = np.linalg.norm(v - h_[..., None] * n, axis=-1); d = d - 5.5 * np.exp(-((q_ - R * 1.14) / (R * .13)) ** 2) * (np.abs(h_) < 40); d = -smin(-d, np.maximum(q_ - R * (.98 + .006 * h_), -h_ - R * 2.3), 5)
        return d + rough(p)
    H_ = skin(face, (-108, -128, -24), (108, 150, 172), 190 if q else 260); A = 17; lay(s, 'marble', H_, 0, 0, 0, a=A)
    def horn(p):   # a thick curved blade, broad where it leaves the water, drawn out to a point, grooved along its length
        a = p * (1, 2.1, 1); d = smin(cap(a, (-48, 0, -36), (14, 0, 36), 37, 23), cap(a, (14, 0, 36), (76, 0, 116), 23, 1.4), 14); e = p[..., 2] * .64 - p[..., 0] * .77; return (d + 2.4 * np.exp(-((e - 9) / 2.6) ** 2) + 2.0 * np.exp(-((e + 8) / 2.2) ** 2)) * .72 + rough(p, .8)
    HV, HF = skin(horn, (-90, -30, -22), (90, 30, 126), 100 if q else 170); at = Rz(A) @ np.array([-186., 22, 0]); lay(s, 'marble', (HV, HF), *at, A + 16); a2 = Rz(A) @ np.array([186., 22, 0]); lay(s, 'marble', (HV * (-1, 1, 1), HF[:, ::-1]), *a2, A - 16)
    n2, n3, n4 = noise2(41, 6), noise2(42, 6), noise2(43, 7); fn = lambda X, Y: 2.6 * n2(X * .010, Y * .021) + 1.5 * n3(X * .030, Y * .07) + .5 * n4(X * .1, Y * .2); s.ground('sea', fn, -2600, 1500, -1100, 2600, 1100)
    c, w = math.cos(math.radians(A)), math.sin(math.radians(A)); loc = lambda X, Y, x, y, c, w: np.stack([c * (X - x) + w * (Y - y), -w * (X - x) + c * (Y - y), 0 * X], -1)
    def near(X, Y): o = loc(X, Y, 0, 0, c, w); b = np.stack([np.abs(o[..., 0]), o[..., 1], o[..., 2]], -1); return np.minimum(ell(o, (0, 22, 34), (92, 118, 122)), (np.hypot((b[..., 0] - 192) / 2.1, b[..., 1] - 22) - 21) * 1.2)
    def fo(X, Y): d = near(X, Y); k = np.exp(-np.maximum(d, 0) / 15.); return fn(X, Y) + np.where(k * 1.5 + .55 * n4(X * .05, Y * .06) + .3 * n3(X * .10, Y * .12) + .25 * n4(X * .2 + 3, Y * .25) - .03 * np.maximum(d - 14, 0) > .84, .9, -3)
    s.ground('foam', fo, -330, 520, -330, 380, 900)
    for u, v, a, k in ((-150, -118, 20, .8), (128, -138, 160, .7)):
        with turned(s, *UV(u, v), 0, a, k): s.poly('hull', sg.Polygon([(-22, -4), (14, -4.4), (26, 0), (14, 4.4), (-22, 4)]), -2, 5); s.box('hull', -12, 0, 5, 12, 6.4, 7); s.box('hull', -10, 0, 12, 5, 4, 5); s.box('hot', -4, 0, 12.4, 1.6, 4.6, 1.6); s.box('hot', 20, 0, 5.2, 2, 2, 2); s.poly('foam', sg.Polygon([(24, 0), (-22, -5.4), (-96, -13), (-70, 0), (-96, 13), (-22, 5.4)]), -2, 1.6)
    lit, hot, z = s.shoot((UV(14, -20)[0], UV(14, -20)[1], 98), 1900, spp=24 if q else 180, sun=(-.38, -.79, .47), key=5.3, sky=.22, scale=.5 if q else 1)
    def keep(X, Y): d = near(X, Y); v = -.4067 * X + .9135 * Y; return 1.5 * np.exp(-np.maximum(d, 0) / 46.) * (v > -160) + .5 * sm(60, -160, v) * 0
    lit = clouds(s, lit, z, 61, 4, 40, 1.15, .46, .80, 14 if q else 26, keep); return ring(finish(grade(lit, hot, z, 1.35, .8, (2450, 900), .02)))
@place
def manor(q):
    # Bloodstone's house on the night of the hunt, as the film shows it: a round stone hall under a great ribbed glass dome, lit from the foot of its walls, in black firs with mist between them, steps with lanterns going down from its door
    s = Scene(); common(s); s.mat_('stone', .54); s.mat_('stone2', .68); s.mat_('roof', .27); s.mat_('rib', .09); s.mat_('g1', .9, emit=.80); s.mat_('g2', .9, emit=.40); s.mat_('g3', .7, emit=.15); s.mat_('gl', .9, emit=2.2); s.mat_('hot', 1, emit=7); s.mat_('grass', .10, smooth=True); s.mat_('path', .66); s.mat_('fir', .30); s.mat_('fir2', .42); r = rnd(9); n1, n2 = noise2(33), noise2(34, 6); uv = lambda x, y: (.9135 * x + .4067 * y, -.4067 * x + .9135 * y)
    def land(x, y): u, v = uv(x, y); return -13 * sm(8, 74, -.80 * v - .30 * u - 6) + 7 * sm(30, 130, v) + 2.2 * n1(x * .018, y * .018) * sm(30, 90, np.hypot(x, y)) + .5 * n2(x * .07, y * .07)
    s.ground('grass', land, -360, 260, -220, 300, 460)
    R0, z0 = 22., 17.; N = 24
    s.lathe('stone', [(R0 + 1.2, -14), (R0 + 1.2, -.4), (R0, .4), (R0, z0 - 1.4)], 0, 0, 0, 96); s.lathe('stone2', [(R0, z0 - 1.6), (R0 + 1.5, z0 - 1.1), (R0 + 1.7, z0 + .5), (R0 + 1.2, z0 + .8), (R0 + .4, z0 + .8), (R0 + .4, z0 + .2), (18.6, z0 + .2)], 0, 0, 0, 96); s.lathe('roof', [(18.8, z0 + .1), (18.8, z0 + 2.0), (17.4, z0 + 2.3), (17.0, z0 + 2.3)], 0, 0, 0, 96)
    for i in range(N):   # the piers, a lamp at the foot of the wall between them
        a = (i + .5) * 2 * math.pi / N; c_, s_ = math.cos(a), math.sin(a); s.box('stone', (R0 + .5) * c_, (R0 + .5) * s_, -14, 1.9, 1.5, z0 + 12.9, math.degrees(a)); b = i * 2 * math.pi / N; cb, sb = math.cos(b), math.sin(b)
        if sb < .45: s.lamp((R0 + 1.9) * cb, (R0 + 1.9) * sb, float(land(np.array((R0 + 2.7) * cb), np.array((R0 + 2.7) * sb))) + 1.4, 88)
    zd, rd, hd = z0 + 2.3, 17.0, 10.4; dome = lambda e, a, k=1.: (rd * k * math.cos(e) * math.cos(a), rd * k * math.cos(e) * math.sin(a), zd + hd * k * math.sin(e)); E = np.linspace(0, math.radians(76), 8)
    for j in range(7):
        for i in range(48): a, b = i * 2 * math.pi / 48, (i + 1) * 2 * math.pi / 48; s.m[('g1' if r.random() < .6 else 'g2') if j < 2 else ('g2' if r.random() < .5 else 'g3') if j < 5 else 'g3'].quad(dome(E[j], a), dome(E[j], b), dome(E[j + 1], b), dome(E[j + 1], a))
    for i in range(48): a = i * 2 * math.pi / 48; s.tube('rib', [dome(e, a, 1.006) for e in np.linspace(0, E[-1], 14)], .34 if i % 4 == 0 else .11, 5)
    for j, e in enumerate(E): s.tube('rib', [dome(e, a, 1.006) for a in np.linspace(0, 6.283, 73)], .30 if j in (0, 7) else .12, 5)
    s.lathe('roof', [(rd * math.cos(E[-1]) + .2, zd + hd * math.sin(E[-1]) - .1), (rd * math.cos(E[-1]) + .2, zd + hd * math.sin(E[-1]) + .7), (2.2, zd + hd + 1.0), (0, zd + hd + 1.5)], 0, 0, 0, 32)
    # the way in: a tall plain block standing against the wall on the downhill side, and stone terraces with lanterns stepping down from it through the trees
    A = 24 + 217; ca, sa_ = math.cos(math.radians(A)), math.sin(math.radians(A)); at = lambda f, g: (ca * f - sa_ * g, sa_ * f + ca * g)
    s.box('stone', *at(R0 + 1.5, 0), -14, 8, 10.5, 30.2, A); s.box('stone2', *at(R0 + 1.5, 0), 16.2, 9, 11.5, .9, A); s.box('stone', *at(R0 + 1.5, 0), 17.1, 7, 9.5, 1.4, A); [s.box('stone', *at(R0 + 5.7, g), -10, .9, 1.7, 26, A) for g in (-4.2, 4.2)]; s.box('gl', *at(R0 + 5.45, 0), -1.6, .3, 2.6, 5.4, A); s.box('stone2', *at(R0 + 5.9, 0), 4.2, 1.6, 4.4, .7, A)
    for i in range(5):   # each terrace lower than the last, three steps between
        f0 = R0 + 5.5 + i * 10.2; z = -1.8 - i * 2.9; s.box('path', *at(f0 + 3.6, 0), z - 12, 7.4, 8.4, 12, A); [s.box('path', *at(f0 + 7.6 + e * .9, 0), z - 12, 1., 8.4, 11.3 - e * .75, A) for e in range(3)]
        for g in (-4.6, 4.6): s.box('stone2', *at(f0 + 3.6, g), z - 12, 7.6, .9, 13.3, A); s.box('stone2', *at(f0 + 8.6, g), z - 12, 3., .9, 11.6, A); s.box('stone', *at(f0 + 7.2, g), z - 6, 1.3, 1.3, 8.2, A); s.box('hot', *at(f0 + 7.2, g), z + 2.2, .75, .75, 1.1, A); s.lamp(*at(f0 + 6.4, g * .72), z + 3.6, 260)
    stairs = sg.LineString([at(R0, 0), at(R0 + 56, 0)]).buffer(6); hs = sg.Point(0, 0).buffer(R0 + 5).union(stairs)
    see = [(*uv(*at(R0 + 5 + f, 0)), -1.8 - f * .285 + .4) for f in np.arange(0, 46, 3)]   # nothing may stand in front of the steps, or hide more than the foot of the wall
    for i in range(3200):
        u, v = r.uniform(-185, 95), r.uniform(-72, 190); x, y = UV(u, v); d = hs.distance(sg.Point(x, y))
        if d < 3.5: continue
        z = float(land(np.array(x), np.array(y))); h = r.uniform(11, 19); R = h * r.uniform(.26, .34); front = v < 0 and -34 < u < 40
        if front: h = min(h, (( -math.sqrt(max(24. ** 2 - u * u, 0)) * .59 + 3.2) - v * .59) / .81 - z); R = h * .32
        if h < 5 or any(abs(u - a) < R + 3.5 and v < b and v * .59 + (z + h) * .81 > b * .59 + c * .81 for a, b, c in see): continue
        pine(s, 'fir' if r.random() < .7 else 'fir2', x, y, z, R, h, r)
    lit, hot, z = s.shoot((0, 0, 17), 452, spp=24 if q else 180, key=3.2, sky=.30, scale=.5 if q else 1)
    lit = smoke(s, lit, z, [(*UV(u, v), zz, 26, 46, 30, *UV(-14, 4), .9, .26, 0) for u, v, zz in ((-62, 34, 0), (-20, 66, 5), (34, 58, 4), (-96, 70, 4), (70, 86, 8))], 71, 190, 30)
    return ring(finish(grade(lit, hot, z, 1.35, .8, (470, 230), .02)))
@place
def train(q):
    # the train Spider-Man stopped: nose out past the broken end of the line where it stops above a crossing, webs back to the buildings on both sides, the city going on beyond
    s = Scene(); common(s); s.mat_('street', .13); s.mat_('sea', .05, spec=.10, smooth=True); s.mat_('steel', .40); s.mat_('car', .86, spec=.25); s.mat_('band', .30); s.mat_('gl', .9, emit=2.2); s.mat_('hot', 1, emit=3); s.mat_('web', 1, emit=.85); s.mat_('conc', .46); s.mat_('tie', .30); s.mat_('rail', .9, spec=.2); r = rnd(14); A = 187.
    W0 = [windows(300 + i, .20, .5, .07, .34, .40, t, (.3, 1.)) for i, t in enumerate((.34, .50, .62, .26))]; [s.mat_(f'b{i}', tex=a, etex=b) for i, (a, b) in enumerate(W0)]; s.mat_('roof', .30); s.mat_('roofl', .46); s.mat_('suit', .55, smooth=True); s.mat_('dash', .5)
    n2, n3 = noise2(51, 6), noise2(52, 6)
    with turned(s, 0, 0, 0, A):   # x runs back along the line, away from the crossing
        s.box('street', 0, 0, -.5, 900, 900, .5); s.mat_('walk', .26); s.mat_('line', .62)
        for xa, xb in ((1.5, 260), (-200, -26.5)): [s.poly('walk', sg.box(xa, *sorted((o * 6.9, o * 33)), xb, max(o * 6.9, o * 33)) if False else sg.box(xa, min(o * 6.9, o * 33), xb, max(o * 6.9, o * 33)), 0, .22) for o in (-1, 1)]; [s.poly('walk', sg.box(xa, min(o * a, o * b), xb, max(o * a, o * b)), 0, .22) for o in (-1, 1) for a, b in ((36.5, 67), (71, 101), (105, 135))]
        for y in np.arange(-140, 140, 6.5): abs(y) > 11 and [s.box('line', x, y, .02, .22, 3, .03) for x in (-6.9, -18.3)]
        for y in (-140, 0): pass
        [s.box('line', -12.6, y0_ + 60, .02, .3, 120 - 22, .03) for y0_ in (-131, 11)]
        for o in (-1, 1): [s.box('line', x, o * 9.2, .02, .62, 3.2, .03) for x in np.arange(-24.4, 0, 1.5)]
        for xx in (-.4, -24.8): [s.box('line', xx, y, .02, 3., .62, .03) for y in np.arange(-6.2, 6.3, 1.5)]
        [s.box('line', x, 0, .02, 3, .22, .03) for x in np.arange(-190, -30, 7)]
        Z = 8.6; L = 260; x0 = -5.   # the line: two girders, ties, rails, on bents; it stops at a tall trestle, everything past that torn off
        for y in (-3.6, 3.6): s.box('steel', x0 + L / 2, y, Z - 1.7, L, .5, 1.7); s.box('steel', x0 + L / 2, y, Z - .1, L, .8, .15)
        for x in np.arange(x0 + .4, L, .85): s.box('tie', x, 0, Z - .3, .34, 7.4, .28)
        for y in (-1.6, 1.6): s.box('steel', x0 + L / 2 - 1, y, Z, L, .14, .2)
        for x in np.arange(10, L, 15): [s.box('steel', x, y, 0, .7, .7, Z - 1.7) for y in (-3.6, 3.6)]; s.box('steel', x, 0, Z - 2.3, .6, 8.6, .9); [s.tube('steel', [(x, o * 3.6, Z - 5), (x, o * 1.2, Z - 1.8)], .2, 5) for o in (-1, 1)]
        for x in (-3.4, 1.2): [s.box('steel', x, y, 0, .62, .62, Z - 1.7) for y in (-3.6, 0, 3.6)]; s.box('steel', x, 0, Z - 2.4, .7, 8.8, .9); s.box('steel', x, 0, Z * .42, .4, 7.6, .4)   # the trestle: posts, beams, crossed braces
        for z0, z1 in ((.3, Z * .42), (Z * .42 + .4, Z - 2.4)): [s.tube('steel', [(-3.4, a, z0), (-3.4, b, z1)], .14, 5) for a, b in ((-3.6, 0), (0, -3.6), (0, 3.6), (3.6, 0))]; [s.tube('steel', [(a, y, z0), (b, y, z1)], .14, 5) for y in (-3.6, 3.6) for a, b in ((-3.4, 1.2), (1.2, -3.4))]
        for y, g0, g1 in ((-3.6, 3.8, 2.6), (3.6, 6.2, 4.6)):   # the girders past it: one snapped short, one bent down over the street
            Q_ = bez((x0 + .2, y, Z - .9), (x0 - g0 * .5, y, Z - .9), (x0 - g0 * .9, y * 1.02, Z - 1.4), (x0 - g0, y * 1.06, Z - .9 - g1), n=9); [s.m['steel'].quad(*[(Q_[a][0], Q_[a][1] + dy, Q_[a][2] + dz) for a, dy, dz in ((i, e, -.85), (i + 1, e, -.85), (i + 1, e, .85), (i, e, .85))]) for i in range(8) for e in (-.22, .22)]; [s.tube('steel', [(p[0], p[1], p[2] + o) for p in Q_], .26, 4) for o in (-.85, .85)]
        H_ = [bez((x0 + .4, 0, Z), (x0 - 5.2, 0, Z + .2), (x0 - 9.6, .5, Z - 1.2), (x0 - 11.6, 1.5, Z - 7.4), n=22)[i] for i in range(22)]; H_ = np.array(H_); Td = np.gradient(H_, axis=0); Td /= np.linalg.norm(Td, axis=1)[:, None]; Sd = np.array([[.10 * f, 1, .22 * f] for f in np.linspace(0, 1, 22)]); Sd /= np.linalg.norm(Sd, axis=1)[:, None]   # the end of the track itself, torn off and hanging over the street, its ties still on it
        for o, e in ((-1.6, 22), (1.6, 19)): s.tube('rail', H_[:e] + Sd[:e] * o, .17, 6)
        for i in range(1, 21):
            if i in (9, 14, 17): continue
            a_, b_ = (r.uniform(2.5, 3.4), r.uniform(2.5, 3.4)) if i > 6 else (3.6, 3.6); n_ = np.cross(Td[i], Sd[i]); c_ = H_[i] - n_ * .32 * (1 if n_[2] > 0 or i > 16 else -1); s.tube('tie', [c_ - Sd[i] * a_, c_ + Sd[i] * b_], .24, 4)
        for y, l, dz, dy in ((-3.3, 5.5, 3.2, -1.6), (3.3, 7.5, 5.6, 1.8)): s.tube('rail', bez((x0 + .4, y, Z + .1), (x0 - l * .5, y, Z + .2), (x0 - l * .9, y + dy * .4, Z - dz * .3), (x0 - l, y + dy, Z - dz), n=12), .13, 6)
        for i in range(26): s.box('tie' if i % 2 else 'steel', r.uniform(-15, -5), r.uniform(-6, 6), .02, r.uniform(.3, 1.9), r.uniform(.2, .4), r.uniform(.12, .4), r.uniform(0, 180))   # what fell
        n0 = -11.2; cl = 17.6   # the cars
        for k in range(8):
            x = n0 + .35 + cl / 2 + k * (cl + .7); prof = [(-1.5, .55), (1.5, .55), (1.56, 2.6), (1.42, 3.4), (.95, 3.85), (0, 4.0), (-.95, 3.85), (-1.42, 3.4), (-1.56, 2.6)]; M = (np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1.]]), np.array([x, 0, Z])); s.side('car', prof, -cl / 2, cl / 2, M)
            for o in (-1, 1):
                s.box('gl', x, o * 1.57, Z + 1.75, cl - 1.6, .06, 1.0); [s.box('car', x + u, o * 1.6, Z + 1.7, .34, .1, 1.1) for u in np.arange(-cl / 2 + .8, cl / 2, 1.55)]; s.box('band', x, o * 1.57, Z + .7, cl, .06, .55); [s.box('gl', x + u, o * 1.58, Z + 1.1, 1.1, .1, 1.9) for u in (-5.2, 0, 5.2)]
            [s.box('kit', x + u, 0, Z + 3.9, 2.6, 1.3, .4) for u in (-4.5, 4.5)]; k and s.box('iron', x - cl / 2 - .35, 0, Z + .8, .8, 2.2, 2.6)
        s.box('gl', n0 + .30, 0, Z + 1.9, .12, .9, 1.2); [s.box('gl', n0 + .30, o * 1.0, Z + 1.9, .12, .62, 1.0) for o in (-1, 1)]; [s.box('hot', n0 + .24, o * .95, Z + .95, .16, .42, .36) for o in (-1, 1)]; s.lamp(n0 - 9, 0, Z + 2, 150)
        def man(p): a = np.stack([p[..., 0], np.abs(p[..., 1]), p[..., 2]], -1); d = ell(p, (0, 0, 1.12), (.17, .22, .34)); d = smin(d, ell(p, (-.05, 0, 1.68), (.12, .11, .15)), .05); d = smin(d, cap(a, (0, .19, 1.36), (-.10, .62, 1.42), .075, .05), .06); d = smin(d, cap(a, (-.1, .62, 1.42), (.05, 1.02, 1.5), .05, .04), .03); d = smin(d, cap(a, (0, .11, .9), (-.28, .24, .5), .10, .07), .06); return smin(d, cap(a, (-.28, .24, .5), (.02, .30, .04), .07, .045), .03)
        lay(s, 'suit', skin(man, (-.6, -1.2, -.1), (.5, 1.2, 2.), 90), n0 - .15, 0, Z + .35, 0, 1.25)
        B = []   # the blocks on both sides, low enough to see over
        for side in (-1, 1):
            x = 4.
            while x < 250:
                w = r.uniform(11, 20); d = r.uniform(14, 22); h = r.uniform(6.6, 8.6) if side > 0 else r.uniform(9, 15); y = side * (9.5 + d / 2); i = int(r.integers(4)); P = sg.box(x, y - d / 2, x + w - .6, y + d / 2); s.prism(f'b{i}', 'roof' if r.random() < .6 else 'roofl', P.exterior.coords, 0, h, uv=(2.6, 3.4)); s.poly('conc', P.difference(P.buffer(-.4)), h, h + .8); B.append((side, x, w, h)); [s.box('kit', x + r.uniform(3, w - 3), y + r.uniform(-4, 4), h, r.uniform(1.5, 3), r.uniform(1.5, 3), 1.5) for _ in range(2)]; r.random() < .35 and tank(s, x + w * .6, y + side * 2, h, .8); x += w + r.choice([0, 0, 0, 3])
            for k in range(3):
                x = 2.
                while x < 250: w = r.uniform(12, 24); d = 20; h = r.uniform(6.6, 9) if side > 0 else r.uniform(10, 20); y = side * (48 + k * 34); P = sg.box(x, y - d / 2, x + w - .6, y + d / 2); s.prism(f'b{int(r.integers(4))}', 'roof' if r.random() < .6 else 'roofl', P.exterior.coords, 0, h, uv=(2.6, 3.4)); s.poly('conc', P.difference(P.buffer(-.4)), h, h + .8); x += w + r.choice([0, 0, 4])
            # and on past the crossing: the same street, the same kind of blocks, taller away from us
            for y0_, d in ((9.5, 22), (38, 27), (72, 27), (106, 27)):
                x = -28.
                while x > -190: w = r.uniform(12, 22); h = (r.uniform(6.6, 9.5) if y0_ < 20 else r.uniform(7, 12)) if side > 0 else r.uniform(11, 21) + (y0_ > 30) * r.uniform(0, 14); P = sg.box(x - w + .6, min(side * y0_, side * (y0_ + d)), x, max(side * y0_, side * (y0_ + d))); s.prism(f'b{int(r.integers(4))}', 'roof' if r.random() < .6 else 'roofl', P.exterior.coords, 0, h, uv=(2.6, 3.4), off=(int(r.integers(32)), int(r.integers(32)))); s.poly('conc', P.difference(P.buffer(-.4)), h, h + .8); [s.box('kit', x - r.uniform(3, w - 3), side * (y0_ + r.uniform(4, d - 4)), h, r.uniform(1.5, 3), r.uniform(1.5, 3), 1.5) for _ in range(2)]; r.random() < .3 and tank(s, x - w * .5, side * (y0_ + d * .6), h, .8); x -= w + r.choice([0, 0, 0, 3])
        s.lamp(x0 - 9, 7, Z + 3, 420); s.lamp(x0 - 12, -5, 4, 200)
        # the webs: from his hands and the nose, back to the walls, pulled tight, crossed where they meet
        N = [np.array([n0 - .1, o * 1.2, Z + 2.2]) for o in (-1, 1)]
        for side, nn in ((-1, N[0]), (1, N[1])):
            E = []; bl = [b for b in B if b[0] == side and b[1] < 62]
            for k, (x, z) in enumerate(((6, 5.6), (12, 8.2), (19, 5.0), (27, 8.4), (36, 6.4), (45, 8.8))): e = np.array([x, side * 9.4, min(z, 12)]); E.append(e); s.tube('web', [nn, e], [.10, .16], 5); [s.tube('web', [e - (e - nn) / np.linalg.norm(e - nn) * 1.6, e + (r.uniform(-1.3, 1.3), 0, r.uniform(-1.4, 1.2))], .07, 4) for _ in range(5)]
            for a, b in zip(E, E[1:]): [s.tube('web', [nn + (a - nn) * t, nn + ((a - nn) * t + (b - nn) * t) / 2 * .97, nn + (b - nn) * t], .06, 4, cap=False) for t in (.45, .62, .80)]
        for x, y in ((10, -7.4), (34, 7.4), (58, -7.4), (1.8, 8.4), (-27.4, -8.2), (-27.4, 8.2), (1.8, -34), (-27.4, -35), (-27.4, 36), (-66, -7.6), (-96, 7.6)): lampost(s, x, y, 0, 6.5, 150)
        for x, y, a in ((-4.2, 24, 90), (-9.8, 33, 90), (-4.2, 47, 90), (-9.6, 58, 90), (-15.6, 16, -90), (-21.4, 25, -90), (-15.6, 39, -90), (-21.4, 52, -90), (-4.2, -20, 90), (-9.8, -29, 90), (-4.4, -46, 90), (-9.6, -64, 90), (-15.4, -17, -90), (-21.2, -31, -90), (-15.6, -45, -90), (-21.4, -58, -90), (-38, 2.6, 180), (-49, 2.6, 180), (-44, -2.6, 0), (-66, -2.4, 0), (-80, 2.4, 180)): car(s, x, y, 0, a, r, True)
        for i in range(12): car(s, 2 + i * 9 + r.uniform(-2, 2), -6.6 if i % 2 else 6.6, 0, 0, r, True)
    lit, hot, z = s.shoot((*(Rz(A) @ np.array([-10.4, 0, 0]))[:2], 8.6), 290, spp=24 if q else 180, key=2.9, sky=.24, scale=.5 if q else 1); return ring(finish(grade(clean(lit), hot, z, 1.35, .8, (300, 220), .02)))

@place
def school(q):
    # Xavier's school: the grey stone house with its square tower, the round garden, and the basketball court pulled apart in two halves with the jet coming up through it
    s = Scene(); common(s); s.mat_('stone', .66); s.mat_('stone2', .86); s.mat_('slate', .28, spec=.4); s.mat_('gl', .9, emit=1.8); s.mat_('hot', 1, emit=6); s.mat_('grass', .14, smooth=True); s.mat_('path', .40); s.mat_('hedge', .10); s.mat_('court', .40); s.mat_('line', .95); s.mat_('conc', .60); s.mat_('jet', .95, emit=.20); s.mat_('jet2', .16, spec=.12); s.mat_('shaft', .16); s.mat_('deep', .5, emit=.30); r = rnd(19); n1 = noise2(35)
    cu, cv = 0, 0; TC = 24 - 12; hole = sg.box(-14.5, -10.5, 14.5, 10.5); HO = put(hole, 0, 0, TC, .84); big = sg.box(-260, -200, 200, 260); s.poly('grass', big.difference(HO), -.4, 0)
    def ngon(k, g, z0, z1, **o): s.poly(k, g, z0, z1, **o)
    with turned(s, 0, 0, 0, TC, .84):   # the court: two halves slid out sideways, the shaft, the lift under the jet
        for o in (-1, 1):
            hx = o * (14.5 + 7.4); s.box('court', hx, 0, .15, 14.8, 21, .7); g = sg.box(-14.2, -7.6, 14.2, 7.6); L = g.difference(g.buffer(-.28)).union(sg.Point(-14.2 + 1.6, 0).buffer(6.75).difference(sg.Point(-14.2 + 1.6, 0).buffer(6.47)).intersection(g)).union(sg.box(-14.2, -2.45, -8.4, 2.45).difference(sg.box(-14.0, -2.2, -8.65, 2.2))).union(sg.Point(0, 0).buffer(1.8).difference(sg.Point(0, 0).buffer(1.55))).union(sg.box(-.13, -7.6, .13, 7.6)); half = L.intersection(sg.box(-14.6, -9, 0.13, 9)); half = sa.translate(half, -14.6, 0) if o < 0 else sa.translate(sa.scale(half, -1, 1, origin=(0, 0)), 14.6, 0); s.poly('line', half, .85, .93)
            x = o * (14.6 + 13.4); s.tube('kit', [(x + o * 1.4, 0, 0), (x + o * 1.4, 0, 3.0), (x + o * .2, 0, 3.7)], .14, 6); s.box('stone2', x, 0, 3.2, .12, 1.8, 1.2); s.tube('line', [(x - o * (.45 + .23 * math.cos(t)), .23 * math.sin(t), 3.35) for t in np.linspace(0, 6.283, 14)], .04, 4)
        for z in range(0, 6): [s.box('shaft' if z % 2 else 'conc', x, y, -(z + 1) * 3.4, w, d, 3.4) for x, y, w, d in ((0, 11, 30, 1), (0, -11, 30, 1), (15, 0, 1, 22), (-15, 0, 1, 22))]
        s.box('deep', 0, 0, -21, 29, 21, .4); ed = hole.buffer(.5, join_style=2).difference(hole); s.poly('hot', ed, .05, .3)
        for x, y in ((-9, -6), (9, -6), (-9, 6), (9, 6), (0, 0)): s.lamp(x, y, -9, 45)
        z = 12.4   # the jet, nose to the left of the picture
        with turned(s, 0, 0, z, 196, 1.12):
            H = [(13.4, 0), (10.6, .55), (7.2, 1.15), (3, 1.75), (-1.2, 2.5), (-6.6, 8.6), (-8.4, 8.9), (-8.0, 4.8), (-9.2, 3.0), (-9.6, 1.0)]; fl = H + [(x, -y) for x, y in H[::-1] if y]
            s.poly('jet', sg.Polygon(fl), -.25, .12); s.tube('jet', [(13.2, 0, .1), (11, 0, .16), (8, 0, .35), (4, 0, .5), (-2, 0, .45), (-9.4, 0, .3)], [.05, .42, .78, .95, .95, .6], 14); s.tube('jet2', [(9.6, 0, .75), (8.3, 0, 1.12), (6.4, 0, 1.22), (4.6, 0, 1.0)], [.1, .42, .46, .12], 10)
            for o in (-1, 1): s.tube('jet', [(1.6, o * 3.5, .15), (-1, o * 3.6, .2), (-6, o * 3.6, .2), (-9.4, o * 3.5, .2)], [.3, .82, .86, .62], 14); s.side('jet2', [(-4.6, .8), (-8.6, .8), (-9.8, 4.0), (-7.8, 4.0)], o * 3.6 - .12, o * 3.6 + .12, (np.array([[1, 0, 0], [0, 1, o * -.28], [0, 0, 1.]]), np.array([0, o * .4, 0]))); s.lathe('hot', [(.5, 0), (0, 0)], -9.5, o * 3.5, .2, 10); s.m['hot'].add(I1[0] * .5 + (-9.5, o * 3.5, .2), I1[1]); s.poly('line', sg.Polygon([(-1.0, o * 2.7), (-6.4, o * 8.2), (-6.9, o * 8.2), (-1.6, o * 2.7)]), .12, .18)
            for x, y in ((3, 1.6), (3, -1.6), (-6, 6), (-6, -6)): s.lathe('hot', [(0, -.5), (.45, -.5), (.45, -.3)], x, y, 0, 10)
    s.lamp(*UV(-15, -16), 24, 1500)
    TH = 24 - 14; hx, hy = UV(-6, 35.5)
    with turned(s, hx, hy, 0, TH):   # the house
        def win(x, y, z, w=1.5, h=2.3): on = r.random() < .5; s.box('stone2', x, y - .05, z - .25, w + .5, .2, h + .55); s.box('gl' if on else 'pane', x, y - .14, z, w, .1, h); [s.box('stone2', x + o, y - .2, z, .12, .1, h) for o in (-w / 6, w / 6)]; s.box('stone2', x, y - .2, z + h * .6, w, .1, .12)
        def cren(x, y, w, d, z): P = sg.box(x - w / 2, y - d / 2, x + w / 2, y + d / 2); s.poly('stone2', P.buffer(.25, join_style=2).difference(P.buffer(-.4)), z - .3, z + .5); e = P.buffer(-.08).exterior; n = int(e.length / 1.5); [s.box('stone2', *e.interpolate((i + .5) / n, normalized=True).coords[0], z + .5, .8, .8, .8) for i in range(n)]
        def block(x, y, w, d, z, g, al='x', wins=True):
            s.box('stone', x, y, 0, w, d, z); gable(s, 'slate', x, y, z, w, d, g, .3, al, .25); s.box('stone2', x, y, z - .35, w + .3, d + .3, .3); s.box('stone2', x, y, 4.3, w + .25, d + .25, .25)
            for o in (-1, 1):   # stone gable ends standing a little proud of the slates
                if al == 'x': s.m['stone'].add([(x + o * (w / 2 + .35), y - d / 2 - .3, z - .2), (x + o * (w / 2 + .35), y + d / 2 + .3, z - .2), (x + o * (w / 2 + .35), y, z + g + .7)], [[0, 1, 2]]); [s.tube('stone2', [(x + o * (w / 2 + .3), y + a * (d / 2 + .3), z - .1), (x + o * (w / 2 + .3), y, z + g + .6)], .28, 5) for a in (-1, 1)]
                else: s.m['stone'].add([(x - w / 2 - .3, y + o * (d / 2 + .35), z - .2), (x + w / 2 + .3, y + o * (d / 2 + .35), z - .2), (x, y + o * (d / 2 + .35), z + g + .7)], [[0, 1, 2]]); [s.tube('stone2', [(x + a * (w / 2 + .3), y + o * (d / 2 + .3), z - .1), (x, y + o * (d / 2 + .3), z + g + .6)], .28, 5) for a in (-1, 1)]
            if wins: [win(x + u, y - d / 2 - (.36 if al == 'y' else 0), zz) for zz in (1.3, 5.2) for u in np.linspace(-w / 2 + 2.2, w / 2 - 2.2, max(1, int(w / 3.7)))]
            if al == 'y': win(x, y - d / 2 - .36, z + .5, 1.3, 1.9)
        block(-18, 2, 28, 11, 8.6, 5.6); block(17, 2, 24, 11, 8.6, 5.6); block(-28, -1.5, 8.6, 18, 8.6, 5.4, 'y'); block(24.6, -1.5, 8.6, 18, 8.6, 5.4, 'y'); block(-13.4, -1.6, 7.4, 13, 8.6, 4.8, 'y'); block(12, -1.6, 7, 13, 8.6, 4.6, 'y'); block(-20, 15, 9, 20, 7.6, 5, 'y', False); block(19, 15, 9, 20, 7.6, 5, 'y', False)
        s.box('stone', 0, -1.2, 0, 10.4, 11, 19.5); cren(0, -1.2, 10.4, 11, 19.5); [(s.box('stone', x, y, 0, 2.5, 2.5, 21.2), cren(x, y, 2.5, 2.5, 21.2)) for x in (-5, 5) for y in (-6.4, 4)]; [win(x, -6.8, z, 1.7, 2.8) for x in (-2, 2) for z in (6.2, 11.0, 15.2)]; s.box('stone2', 0, -8.6, 0, 6, 4.2, 5.0); cren(0, -8.6, 6, 4.2, 5.0); s.box('gl', 0, -10.76, .2, 2.4, .1, 3.4)
        for x, y in ((-24, 3), (-20.5, 1), (-9, 3), (8, 3), (15.6, 2), (21, 3), (28, 2)): s.box('stone', x, y, 11, 2.2, 1.3, 6); s.box('stone2', x, y, 17, 2.5, 1.6, .35); [s.lathe('stone', [(.3, 17.3), (.24, 18.4), (0, 18.4)], x + o, y, 0, 8) for o in (-.62, 0, .62)]
        [s.lamp(x, -14, 3.6, 70) for x in (-22, -8, 8, 22)]
    g1 = lambda *c: tuple(UV(*c)); G = g1(-40, 9); O = sg.Point(*G)   # the round garden and the drive
    s.poly('path', O.buffer(11.4, 48).difference(O.buffer(9.6, 48)), 0, .06); s.poly('path', O.buffer(3.4), 0, .06); [s.poly('path', put(sg.box(-10, -.7, 10, .7), *G, a), 0, .05) for a in (10, 55, 100, 145)]
    for a in range(8): t = math.radians(10 + 45 * a + 22.5); s.poly('hedge', sg.Point(*G).buffer(8.8, 32).difference(sg.Point(*G).buffer(4.4, 32)).intersection(put(sg.Polygon([(0, 0), (12, -3.6), (12, 3.6)]), *G, math.degrees(t))), 0, 1.0); x, y = G[0] + 6.6 * math.cos(t), G[1] + 6.6 * math.sin(t); s.lathe('leaf2', [(1.0, 1.0), (.5, 2.6), (0, 3.4)], x, y, 0, 10)
    s.lathe('stone2', [(2.2, 0), (2.2, .8), (.4, .9), (.3, 2.2), (1.1, 2.6), (0, 2.6)], *G, 0, 20)
    s.poly('path', sg.LineString(bez(g1(-9, 26), g1(-14, 19), g1(-22, 13), g1(-29, 11), n=20)).buffer(1.6), 0, .055); s.poly('path', sg.LineString(bez(g1(-51, 7), g1(-70, 2), g1(-90, -20), g1(-150, -24), n=30)).buffer(2), 0, .055)
    hs = so.unary_union([put(sg.box(-34, -14, 34, 28), hx, hy, TH), put(sg.box(-36, -13, 36, 13), 0, 0, TC), O.buffer(13), sg.LineString([g1(-9, 26), g1(-29, 11)]).buffer(4), sg.LineString([g1(-51, 7), g1(-90, -16), g1(-150, -24)]).buffer(6)])
    for i in range(330):
        u, v = r.uniform(-150, 70), r.uniform(-60, 96); x, y = UV(u, v); d = hs.distance(sg.Point(x, y))
        if d < 4.5 or (v < 26 and u > -66 and v > -30 and r.random() < .80): continue
        tree(s, r.choice(['leaf', 'leaf', 'leaf2']), x, y, 0, r.uniform(2.8, 5.2), r.uniform(8, 13), r)
    lit, hot, z = s.shoot((0, 0, 8.6), 448, spp=24 if q else 180, key=3.4, sky=.26, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (500, 260), .02)))

@place
def void(q):
    # the Void: a giant Ant-Man dead on his front on the edge of the mesa, the skull showing in the helmet, and a town of scrap living in and around him
    s = Scene(); common(s); s.mat_('sand', .16, smooth=True); s.mat_('helm', .95, smooth=True, spec=.3); s.mat_('bone', .82, smooth=True); s.mat_('suit', .36, smooth=True); s.mat_('plate', .66, smooth=True); s.mat_('scrap', .50); s.mat_('hot', 1, emit=7); s.mat_('cloth', .72); s.mat_('lit', .9, emit=1.5); s.mat_('deep', .02); r = rnd(44); n1, n2, n3 = noise2(101), noise2(102, 6), noise2(103, 7); uv = lambda x, y: (.9135 * x + .4067 * y, -.4067 * x + .9135 * y)
    def land(x, y):
        u, v = uv(x, y); e = u + 62 - .30 * v + 16 * n1(v * .02, u * .004) + 4 * n3(v * .08, u * .05); drop = -46 * sm(0, 16, -e) - 34 * sm(20, 42, -e); return drop + 1.7 * n1(x * .02, y * .02) + .8 * n2(x * .06, y * .06) + .3 * n3(x * .25, y * .25) + 1.6 * np.abs(n3(x * .12, y * .12)) * (e < 2)
    s.ground('sand', land, -330, 230, -230, 280, 900); AZ = -24.   # his head points down the picture and to the left, his legs away and to the right
    def body(p):
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; a = np.stack([np.abs(x), y, z], -1); d = ell(p, (0, 27, 7), (22, 20, 11)); d = smin(d, ell(p, (0, 47, 6), (16, 20, 9)), 8); d = smin(d, ell(p, (0, 66, 5), (15, 13, 9)), 7); d = smin(d, ell(a, (22, 17, 9), (9, 9, 8.5)), 5)
        d = smin(d, cap(p, (0, 8, 9), (0, 20, 9), 8, 11), 5); d = smin(d, cap(p, (23, 15, 8), (41, 6, 5.5), 7.4, 6), 4); d = smin(d, cap(p, (41, 6, 5.5), (33, -20, 4), 6.0, 4.3), 3); d = smin(d, cap(p, (-23, 15, 8), (-41, 6, 5), 7.4, 5.8), 4); d = smin(d, cap(p, (-41, 6, 5), (-48, -20, 3.6), 5.8, 4.2), 3)
        d = smin(d, ell(p, (-49, -26, 2.6), (5, 6, 2.6)), 2.5)
        for i, (hx, hy) in enumerate(((-55, -31), (-53, -37), (-50, -39), (-46.4, -37.5), (-43.5, -30))): m = ((-49 + hx) / 2 + (0 if 0 < i < 4 else (.6 if i else -.6)), (-27 + hy) / 2, 4.4); d = smin(d, cap(p, (-49 + (i - 2) * 1.6, -28, 3), m, 1.5, 1.35), 1); d = smin(d, cap(p, m, (hx, hy, 1.6), 1.35, 1.0), .6)
        d = smin(d, ell(p, (32, -25, 3.4), (5, 5.6, 3.2)), 2.5); d = smin(d, cap(a, (9, 70, 5), (13, 100, 6.5), 8.6, 6.4), 5); d = smin(d, cap(a, (13, 100, 6.5), (16, 128, -3.5), 6.2, 4.4), 3); return d + .5 * np.abs(np.sin(y * .55 + .3 * np.sin(x * .3))) * (y > 34) * (y < 62)
    B = skin(body, (-62, -44, -3), (50, 142, 22), 300); C = (0, -2, 12.5)
    def plates(p):   # the pale panels of the suit: a shell of the same body, cut to its stripes
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; X = np.abs(x); b = body(p) - .55; st = np.minimum.reduce([np.abs(X - 7 - .10 * (y - 14)) - 1.6 + 99 * ((y < 14) | (y > 60)), np.abs(y - 63) - 2.2 + 99 * (X > 20), np.abs(X - 23) - 5 + 99 * ((y < 8) | (y > 22)), np.abs(np.hypot(X - 13, y - 100) - 0) - 6, np.abs(X - 11) - 1.4 + 99 * ((y < 74) | (y > 96))]); return np.maximum(np.maximum(b, -(body(p) + .3)), np.maximum(st, 6 - z))
    def helm(p):
        q_ = p - np.array(C); x, y, z = q_[..., 0], q_[..., 1], q_[..., 2]; X = np.abs(x); a = np.stack([X, y, z], -1); o = ell(q_, (0, 1.5, 1), (11.6, 13.4, 12.6)); i = ell(q_, (0, 1.5, 1), (10.4, 12.2, 11.4)); d = np.maximum(o, -i); op = np.maximum.reduce([X - 7.6, z - 4.2 + .02 * X ** 2, y + 1]); d = np.maximum(d, -op); d = smin(d, cap(a, (8.6, -6.4, 4), (7.8, -10.2, -6), 1.5, 1.2), 1.); d = smin(d, cap(a, (7.8, -10.2, -6), (3.6, -13.2, -8.4), 1.2, 1.0), .8)
        d = smin(d, cap(a, (0, -9.5, 7.6), (0, 13, 9.6), 1.8, 1.4), 1.2); d = smin(d, ell(a, (11.6, 2, 0), (2.2, 4.4, 4.4)), 1.); d = smin(d, cap(a, (12.4, 3, 2), (15.4, 9, 12), .7, .35), .5); return np.maximum(d, -(np.maximum(np.abs(X - 5.2) - .35, 6.4 - z)))
    def skull(p):
        q_ = p - np.array(C); x, y, z = q_[..., 0], q_[..., 1], q_[..., 2]; X = np.abs(x); a = np.stack([X, y, z], -1); d = ell(q_, (0, 0, 2.6), (8.4, 9.8, 8.4)); d = smin(d, ell(q_, (0, -6, -4), (5.4, 5.4, 6.2)), 2.4); d = smin(d, cap(a, (5.6, -6.6, -1.2), (7.6, -1, -1.4), 1.7, 1.3), 1.4); d = smin(d, cap(a, (1.6, -9.6, 2.7), (6.0, -7.4, 2.9), 1.2, 1.1), .9)
        d = -smin(-d, ell(a, (3.7, -9.2, .5), (2.5, 4.6, 2.1)), .5); d = -smin(-d, ell(a, (.7, -11.6, -3.0), (1.1, 3.6, 1.9)), .3); t = np.maximum(np.abs(z + 7.1) - 1.6, y + 6); d = np.where(t < 0, d + .28 * (np.abs(np.sin(x * 2.6)) < .28), d); return np.maximum(d, -np.maximum.reduce([np.abs(z + 8.9) - .28, y + 5]))
    M = AZ
    with turned(s, 0, 0, 0, M):
        lay(s, 'suit', B); lay(s, 'plate', skin(plates, (-32, -6, 5), (32, 112, 22), 260)); ti = math.radians(-24); HM = Rz(30) @ np.array([[1, 0, 0], [0, math.cos(ti), -math.sin(ti)], [0, math.sin(ti), math.cos(ti)]]); hd = lambda vf: ((vf[0] - C) @ HM.T + C, vf[1]); lay(s, 'helm', hd(skin(helm, (-17, -18, 0), (17, 19, 28), 190))); lay(s, 'bone', hd(skin(skull, (-10, -14, 0), (10, 11, 25), 170))); [s.m['deep'].add((np.array(I1[0]) * (2.3, 1.2, 1.9) + (o * 3.7, -5.4, .5)) @ HM.T + C, I1[1]) for o in (-1, 1)]; s.lamp(0, -30, 13, 900); s.lamp(-24, -24, 10, 420)
        for i in range(8): s.box('scrap', 6.5 + i * .5, -13.6 - i * .85, 0, 4.4, .95, 3.2 - i * .4, 30)   # the steps up to the mouth
        for x0, y0, a, n in ((44, -10, 80, 5), (-26, 34, 80, 6), (30, 30, 96, 6), (-34, -2, 24, 4)):   # scaffolds and sheds built against him
            with turned(s, x0, y0, 0, a):
                [s.tube('scrap', [(i * 3.4, j * 3, 0), (i * 3.4, j * 3, 10)], .16, 5) for i in range(n) for j in (0, 1)]; [s.box('scrap', (n - 1) * 1.7, 1.5, z, (n - 1) * 3.4, 3, .25) for z in (3.2, 6.4, 9.6)]; [s.tube('scrap', [(i * 3.4, 0, z), (i * 3.4 + 3.4, 0, z + 3.2)], .11, 4) for i in range(n - 1) for z in (0, 3.2, 6.4) if r.random() < .6]; [s.box('lit' if r.random() < .5 else 'cloth', i * 3.4 + 1.7, 1.5, z + .25, 2.5, 2, 2) for i in range(n - 1) for z in (0, 3.2, 6.4) if r.random() < .45]
    def spot(u, v): x, y = UV(u, v); return x, y, float(land(np.array(x), np.array(y)))
    for u, v in ((-14, -30), (14, -34), (44, -26), (-36, -6), (58, -4), (34, -48)): x, y, z = spot(u, v); s.m['hot'].add(I1[0] * (.8, .8, 1.3) + (x, y, z + .8), I1[1]); [s.box('scrap', x + 1.6 * math.cos(t), y + 1.6 * math.sin(t), z, .7, .7, .6) for t in np.arange(0, 6.28, 1.05)]; s.lamp(x, y, z + 3.4, 210)
    for i, (u, v) in enumerate(((-6, -44), (8, -52), (24, -44), (-22, -42), (52, -36), (62, -18), (78, -26), (70, 6), (46, -52), (-30, 12))):
        x, y, z = spot(u, v); a = r.uniform(0, 180)
        if i % 3 == 0: rig(s, x, y, z, a, 9, 1.1); s.box('scrap', x + 6.6 * math.cos(math.radians(a)), y + 6.6 * math.sin(math.radians(a)), z + .6, 3, 2.8, 2.8, a)
        elif i % 3 == 1: car(s, x, y, z + .3, a, r, True, 1.5)
        else:
            with turned(s, x, y, z, a): s.box('cloth', 0, 0, 0, 7, 5, 1.8); gable(s, 'cloth', 0, 0, 1.8, 7, 5, 2.4, .7); [s.tube('scrap', [(o * 3.9, 0, 0), (o * 3.9, 0, 5)], .12, 5) for o in (-1, 1)]
    for u, v, R in ((-31, -33, 5.4), (-43, -20, 4.6)):   # the round cages of poles they keep people in
        x, y, z = spot(u, v); vv, ff = I1; ed = {tuple(sorted((int(f[a]), int(f[(a + 1) % 3])))) for f in ff for a in range(3)}; P_ = np.asarray(vv) / np.linalg.norm(vv, axis=1)[:, None] * R + (x, y, z + R * .86); [s.tube('plate', [P_[a], P_[b]], .17, 4, cap=False) for a, b in ed]; [s.m['plate'].add(I1[0] * .34 + p, I1[1]) for p in P_]
    for u, v, h in ((-20, -20, 13), (20, -26, 14), (40, -14, 12)): x, y, z = spot(u, v); s.tube('scrap', [(x, y, z), (x, y, z + h)], .18, 5); P_ = [(x + .2 + t * 5.4 * .9, y + .3 * math.sin(t * 6), z + h - .5 - .5 * t) for t in np.linspace(0, 1, 9)]; [s.m['cloth'].quad((a[0], a[1], a[2] - 3), (b[0], b[1], b[2] - 3), b, a) for a, b in zip(P_, P_[1:])]
    for i in range(260): u, v = r.uniform(-60, 95), r.uniform(-62, 90); x, y, z = spot(u, v); K = r.uniform(.3, 1.3); s.m['sand'].add(I1[0] * K * (1, 1, .6) + (x, y, z), I1[1])
    lit, hot, z = s.shoot((*(Rz(M) @ np.array([0, -4, 0]))[:2], 13), 590, spp=24 if q else 180, sun=(-.60, -.64, .50), key=4.8, sky=.24, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (660, 420), .02)))

def dots(V, X, Y, B, R):   # stars: where, how bright, how wide
    h, w = V.shape; k = w / W
    for x, y, b, r_ in zip(X, Y, B, R):
        x, y, r_ = x * k, y * k, max(.55, r_ * k); n = int(r_ * 3) + 2; i, j = int(x), int(y)
        if not (n < i < w - n and n < j < h - n): continue
        yy, xx = np.mgrid[j - n:j + n + 1, i - n:i + n + 1]; V[j - n:j + n + 1, i - n:i + n + 1] += b * np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * (r_ * .55) ** 2))
@place
def watcher(q):
    # the satellite turned to look up: the stars themselves draw him, hood, collar and robe, and he's looking straight back down the lens
    w, h = (W // 2, H // 2) if q else (W, H); k = w / W; r = rnd(12); P_ = json.load(open(os.path.join(os.environ.get('SCRATCH', '/tmp/claude-0/s/012384828940/scratchpad'), 'sat', 'data', 'watcher.json'))); K = 6.5; at = lambda p: np.c_[RING[0] + (np.asarray(p)[:, 0] - 32) * K, RING[1] + (np.asarray(p)[:, 1] - 30.4) * K]
    V = np.zeros((h, w), np.float32); X, Y = np.meshgrid(np.arange(w) / k, np.arange(h) / k); n1, n2 = noise2(3, 6), noise2(4, 7); neb = np.clip(.5 + .5 * n1(X * .005, Y * .008), 0, 1) ** 2 * (.6 + .4 * n2(X * .02, Y * .02)); V += .05 * neb
    def fill(L, soft=0.): m = np.zeros((h * 2, w * 2), np.uint8); cv2.fillPoly(m, [np.round(at(p) * k * 2 * 16).astype(np.int32) for p in L], 255, cv2.LINE_AA, 4); m = cv2.resize(m, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; return blur(m, soft * k) if soft else m
    n = 2600; x, y = r.uniform(0, W, n), r.uniform(0, H, n); b = r.random(n) ** 6 * .9 + .10; robe = fill([P_[1][0]]); V *= 1 - .8 * robe; keep = np.array([robe[min(h - 1, int(j * k)), min(w - 1, int(i * k))] < .3 or r.random() < .25 for i, j in zip(x, y)]); dots(V, x[keep], y[keep], b[keep] * .75, .8 + 1.0 * b[keep])
    F = [fill(l) for l in P_]; glow = np.zeros((h, w), np.float32); g = .80 + .20 * n2(X * .05, Y * .05); mix = lambda V, m, c: V * (1 - m) + m * c * g
    V = mix(V, F[1], .085 + .05 * np.clip((Y - 300) / 120, 0, 1)); V = mix(V, F[2] * .6, .03); V = mix(V, F[4], .20 + .10 * np.clip((X - 760) / 120, 0, 1)); V = mix(V, F[3] * .85, .40); V = mix(V, F[6] * .92, .035); V = mix(V, F[7], .74); rim = np.clip(F[0] - F[1], 0, 1); V = mix(V, rim, .72); glow += rim * .8 + F[3] * .35 + F[7] * .5
    for l, bright, step in ((0, 1.0, 5.4), (3, .55, 6.4), (7, .8, 5.0)):   # and the stars strung along each line
        for p in P_[l]:
            Q = at(p); d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]
            if d[-1] < 10: continue
            t = np.arange(0, d[-1], step); t = t + r.uniform(-step * .35, step * .35, len(t)); xx, yy = np.interp(t, d, Q[:, 0]), np.interp(t, d, Q[:, 1]); bb = (.2 + .8 * r.random(len(t)) ** 2.6) * bright; dots(V, xx + r.normal(0, .5, len(t)), yy + r.normal(0, .5, len(t)), bb, .9 + 1.7 * bb ** 2)
    dots(V, *at([np.mean(p, 0) for p in P_[5] if len(p) > 3]).T, *(lambda m: (.4 + .6 * r.random(m), 1.2 + 1.2 * r.random(m)))(sum(len(p) > 3 for p in P_[5])))
    e = fill(P_[9]); hot = np.clip(e * 1.6, 0, 2) + .8 * np.clip(blur(e, 5 * k) * 2.4, 0, 1)
    V = V * .92 + .26 * blur(glow, 6 * k) + .16 * blur(glow, 24 * k); V = V + hot * .95 + .5 * blur(e, 16 * k) * 2.2 + .55 * blur(np.clip(V - .5, 0, 1), 2.4 * k)
    return ring(finish(V, scan=.05))

LANDS = None
def world(n=3600):   # the coastlines the app already draws, laid out flat
    global LANDS
    if LANDS is None:
        t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../index.html')).read(); i = t.index('const LAND = "') + 14; m = np.zeros((n // 2, n), np.uint8)
        for a in t[i:t.index('"', i)].split(';'):
            P_ = np.cumsum(np.array(a.split(','), int).reshape(-1, 2), 0) * n / 1800.; d = np.diff(P_[:, 0]); P_[1:, 0] -= np.cumsum(np.where(d > n / 2, n, np.where(d < -n / 2, -n, 0))); [cv2.fillPoly(m, [np.round(P_ + (o, 0)).astype(np.int32)], 255) for o in (-n, 0, n)]
        LANDS = cv2.GaussianBlur(m, (0, 0), 1.2).astype(np.float32) / 255
    return LANDS
@place
def earths(q):
    # an incursion: one Earth coming down on another, touching, and the ground going up where they meet
    k = 1 if not q else .5; w, h = int(W * k), int(H * k); ss = 2; X, Y = np.meshgrid((np.arange(w * ss) + .5) / ss / k, (np.arange(h * ss) + .5) / ss / k); L = world(); V = np.zeros(X.shape, np.float32); r = rnd(6); R_ = 178.; ax = np.array([math.cos(math.radians(-7)), math.sin(math.radians(-7))]); T = np.array(RING, float); hot = np.zeros(X.shape, np.float32)
    n = 1500; S_ = np.zeros((h * ss, w * ss), np.float32); dots(S_, r.uniform(0, W, n), r.uniform(0, H, n), r.random(n) ** 7 * .8 + .06, r.uniform(.8, 1.7, n)); V += S_
    n1, n2, n3, n4 = noise2(201, 6), noise2(202, 7), noise2(203, 7), noise2(204, 6); sun = np.array([-.42, -.62, .66]); sun /= np.linalg.norm(sun)
    for sgn, lon, lat, seed in ((1, -88, 18, 0), (-1, 22, 14, 5)):   # one shows the Americas, the other Africa and Europe
        c = T + ax * sgn * (R_ - 3); x, y = (X - c[0]) / R_, (Y - c[1]) / R_; d = np.hypot(x, y); zc = np.sqrt(np.clip(1 - d * d, 0, 1)); tl = math.radians(sgn * 10); xr, yr = x * math.cos(tl) + y * math.sin(tl), -(-x * math.sin(tl) + y * math.cos(tl)); a = math.radians(lat); yy = yr * math.cos(a) + zc * math.sin(a); zz = zc * math.cos(a) - yr * math.sin(a); la = np.arcsin(np.clip(yy, -1, 1)); lo = np.arctan2(xr, zz) + math.radians(lon)
        u = ((np.degrees(lo) + 180) % 360) / 360 * L.shape[1]; v = (90 - np.degrees(la)) / 180 * L.shape[0]; land = cv2.remap(L, u.astype(np.float32), v.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); px, py, pz = np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)
        tex = n2(px * 9 + pz * 4 + seed, py * 9 - pz * 6); ter = n3(px * 26 + pz * 9, py * 26 + pz * 14 + seed); cl = n1(px * 3.4 + pz * 1.4 + seed, pz * 7 + py * 2.2) + .55 * n2(px * 8 + 3 * pz, py * 8 + pz * 9 + seed * 2) + .35 * n3(px * 21, py * 19 + pz * 24 + seed); cl = sm(.12, 1.15, cl); alb = .055 + land * (.40 + .13 * tex + .09 * ter + .32 * sm(1.18, 1.32, np.abs(la))); alb = alb * (1 - cl * .85) + .82 * cl
        lam = np.clip(x * sun[0] + y * sun[1] + zc * sun[2], 0, 1); g = np.hypot(X - T[0], Y - T[1]); near = np.exp(-g / 62.); lit = alb * (1.18 * lam ** .9 + 2.6 * near) + .05 * alb; m = np.clip((1 - d) * R_ * ss * k + .5, 0, 1); rim = np.exp(-np.clip(1 - d, 0, 1) * 26) * (.10 + .42 * np.clip(x * sun[0] + y * sun[1] + .25, 0, 1)); V = V * (1 - m) + (lit + rim) * m; V += (1 - m) * .30 * np.exp(-np.clip(d - 1, 0, 9) * 26) * np.clip(x * sun[0] + y * sun[1] + .35, 0, 1)
        th = np.arctan2(Y - T[1], (X - T[0]) * sgn * 1.) ; ang = th * 9 + 1.7 * n4(X * .02, Y * .02 + seed) + g * .008; cr = np.abs(np.sin(ang + .8 * n2(X * .05, Y * .05))); wd = .13 * np.exp(-g / 50.) + .012; hot += m * np.clip(1 - cr / wd, 0, 1) * np.exp(-g / 46.) * 1.7   # the ground splitting, away from the seam
        hot += m * .9 * np.exp(-(g / 30.) ** 1.3) * (.75 + .25 * n2(X * .06, Y * .06))
    p = np.array([-ax[1], ax[0]]); s1, s2 = (X - T[0]) * p[0] + (Y - T[1]) * p[1], (X - T[0]) * ax[0] + (Y - T[1]) * ax[1]; hot += 1.5 * np.exp(-(s2 / 3.4) ** 2 - (s1 / 40) ** 2) + .55 * np.exp(-np.abs(s2) / 9. - np.abs(s1) / 44)   # where they touch
    D = np.zeros_like(V); m = 420; t = r.choice([-1, 1], m) * (24 + r.exponential(34, m)); o = r.normal(0, 1, m) * np.abs(t) * .24; dots(D, T[0] + p[0] * t + ax[0] * o, T[1] + p[1] * t + ax[1] * o, .9 * np.exp(-np.abs(t) / 80) + .1, r.uniform(.8, 2.4, m)); hot += D * .9
    f = lambda a: cv2.resize(a.astype(np.float32), (w, h), interpolation=cv2.INTER_AREA); V, hot = f(V), f(hot); v = 1 - np.exp(-1.7 * V); v = v * .82 + hot * .8 + .42 * blur(np.clip(hot, 0, 1), 5 * k) + .40 * blur(np.clip(hot, 0, 1), 18 * k) + .30 * blur(np.clip(hot, 0, 1), 48 * k); xx = np.arange(w) / k; v = v * (.22 + .78 * sm(330, 560, xx))[None]
    return ring(finish(v, dark=False, scan=.05))

if __name__ == '__main__': run()
