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
    # the way in, on the face toward us, with the light on inside
    N = np.array([math.sin(math.radians(24)), -math.cos(math.radians(24))]); f = min(((0, -1), (1, 0), (-1, 0), (0, 1)), key=lambda f: -np.dot(M @ np.array(f, float), N)); u = np.array([-f[1], f[0]], float)
    z = 17.; e = 115 * (1 - z / 139); c = M @ (np.array(f, float) * (e + 1) + u * 7); s.box('hot', *c, z - 5, 9, 9, 10, A); s.lamp(*(c + (M @ np.array(f, float)) * 26), z + 6, 26000)
    lit, hot, z = s.shoot((0, 0, 62), 2350, spp=24 if q else 160, sun=(-.66, -.66, .56), key=6.6, sky=.24, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.45, .8, (2900, 1500), .03)))

@place
def baxter(q):
    # the Baxter Building of 1964: two pale piers flaring to the ground, glass between them with the four's mark at the top, the car on the roof, and their rocket lit on its island behind
    s = Scene(); common(s); lat, lon = 40.7500, -73.9668; clear = sg.Point(0, 0).buffer(118).union(sg.box(-400, 60, 400, 900)); city(s, 'midtown', lat, lon, 141, ('1090825',), 900, lit=1.0, clear=clear); s.mat_('conc', .86, smooth=False); s.mat_('conc2', .50); R, E = windows(5, .55, .78, .06, .10, .20, .4, (.2, .9)); s.mat_('front', tex=R, etex=E); s.mat_('sea', .06, spec=.10); s.mat_('beam', .9, emit=2.2); s.mat_('ship', .85, emit=.22); s.mat_('hot', 1, emit=5); s.mat_('blue', .35, spec=.2); s.mat_('plaza', .30)
    s.m['street'].quad((-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)); sh = sg.Polygon([(-2600, 96), (-300, 104), (-130, 128), (-40, 146), (70, 142), (190, 112), (420, 100), (2600, 120), (2600, 3000), (-2600, 3000)]); s.poly('sea', sh, 0, .5); s.poly('conc2', sh.exterior.buffer(5).intersection(sg.box(-1500, 0, 1500, 260)), 0, 2.4); [s.box('hot', *p, 2.4, 2, 2, 1.8) for p in (sh.exterior.interpolate(t).coords[0] for t in np.arange(1200, 3600, 26)) if p[1] < 200]
    with turned(s, 0, 0, 0, 10):
        o, i_ = bez((92, 0), (46, 14), (34, 62), (28, 130), n=26) + bez((28, 130), (25, 180), (25.5, 224), (29, 262), n=14)[1:], [(17.5, 262), (17.5, 52)] + bez((17.5, 52), (20, 26), (32, 9), (52, 0), n=16)[1:]
        for m in (-1, 1): s.side('conc', [(m * x, z) for x, z in o + i_], -17, 17); [s.side('conc2', [(m * (x + u), z) for x, z in o[4:-2]] + [(m * (x + u - .7), z) for x, z in o[4:-2][::-1]], y - .2, y + .2) for u in (-3, -6.4) for y in (-17.05, 17.05)]
        s.prism('front', 'conc2', sg.box(-18, -14, 18, 14).exterior.coords, 40, 236, uv=(3.2, 3.6)); s.box('conc', 0, 0, 36, 36, 30, 5); s.box('conc', 0, 0, 236, 36, 30, 2)
        for z in range(58, 236, 22): s.box('conc', 0, 0, z, 36, 28.6, .8)
        D = sg.Point(0, 0).buffer(1, 64); C = lambda x, y, z: (x, -14.6, z)
        G = sa.scale(mark('four1'), 27, 27, origin=(0, 0))
        s.side('iron', [(-17.4, 196), (17.4, 196), (17.4, 233), (-17.4, 233)], -14.5, -14.1)
        for g in getattr(G, 'geoms', [G]): rr = [np.array(o.coords)[:-1] for o in [g.exterior, *g.interiors]]; e = np.cumsum([len(o) for o in rr]).astype(np.uint32); p = np.concatenate(rr).astype(np.float64); t = ec.triangulate_float64(p, e).reshape(-1, 3); s.m['hot'].add(np.c_[p[:, 0], np.full(len(p), -14.7), 214.5 + p[:, 1]], np.vstack([t, t[:, ::-1]]))
        s.poly('conc', D.buffer(10.4), 238, 238.8); s.poly('beam', sg.Point(0, 0).buffer(11).difference(sg.Point(0, 0).buffer(10.2)), 238.8, 239.1)
        car4 = lambda k, P, a, b: s.poly(k, put(sg.Polygon(P), 0, 0, 28, 1.5), a, b); car4('blue', [(-5.4, -1.5), (3.6, -1.5), (5.2, -.7), (5.2, .7), (3.6, 1.5), (-5.4, 1.5)], 240.2, 241.8); car4('conc', [(-1.8, -1.1), (1.6, -1.1), (1.6, 1.1), (-1.8, 1.1)], 241.8, 242.0); [car4('blue', [(-6.2, m * 1.0), (-2.6, m * 1.3), (-2.6, m * 1.6), (-6.2, m * 2.0)], 241.4, 243.0) for m in (-1, 1)]; [s.lathe('beam', [(1.6, 239.4), (1.6, 239.9), (0, 239.9)], *put(sg.Point(x, y), 0, 0, 28, 1.5).coords[0], 0, 14) for x in (-3.6, 3.2) for y in (-1.9, 1.9)]
        for m in (-1, 1): s.lathe('hot', [(1.2, 262), (0, 263.6)], m * 23, 0, 0, 10); [s.lamp(m * 66, y, 6, 15000) for y in (-34,)]
        s.lamp(0, -46, 12, 21000)
    for a, b in ((74, 69), (108, 104)): s.poly('conc' if a == 74 else 'conc2', sa.scale(sg.Point(0, 0).buffer(1, 90), a, a * .82).difference(sa.scale(sg.Point(0, 0).buffer(1, 90), b, b * .82)), 0, 1.2)
    s.poly('plaza', sg.Point(0, 0).buffer(116), 0, .4); [tree(s, 'leaf2', 88 * math.cos(a), 74 * math.sin(a), .4, 3.6, 8, rnd(int(a * 99))) for a in np.arange(0, 6.28, .21) if abs(math.sin(a)) > .15]
    X, Y = UV(-205, 262); s.poly('conc2', sa.translate(sa.scale(sg.Point(0, 0).buffer(1, 48), 60, 50), X, Y), 0, 5)   # the launch island
    s.lathe('ship', [(9, 5), (8, 30), (6.4, 62), (3, 92), (0, 118)], X, Y, 0, 20); [s.tube('ship', bez((X + 46 * math.cos(a), Y + 46 * math.sin(a), 4), (X + 22 * math.cos(a), Y + 22 * math.sin(a), 14), (X + 11 * math.cos(a), Y + 11 * math.sin(a), 40), (X + 6 * math.cos(a), Y + 6 * math.sin(a), 78), n=12), np.linspace(1.8, .6, 12), 6) for a in np.arange(0, 6.28, .524)]; [s.lamp(X + 74 * math.cos(t), Y + 74 * math.sin(t), 22, 5200) for t in np.arange(0, 6.28, 1.05)]; [s.box('hot', X + 56 * math.cos(t), Y + 46 * math.sin(t), 5, 2.4, 2.4, 1.6) for t in np.arange(0, 6.28, .35)]; s.box('hot', X, Y, 117, 2.2, 2.2, 3)
    lit, hot, z = s.shoot((2, -14, 208), 1880, spp=24 if q else 160, key=3.8, sky=.42, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.4, .8, (2150, 1100), .02)))

@place
def church(q):
    # Clinton Church on its corner in Hell's Kitchen: brownstone Gothic, the steeple with its cross, the windows lit from inside, real blocks all round it
    s = Scene(); common(s); lat, lon = 40.7629, -73.9890; city(s, 'kitchen', lat, lon, 29 + 14, (), 420, lit=.8, detail=1, clear=sg.box(-32, -38, 34, 62)); s.m['street'].quad((-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)); s.mat_('stone', .80); s.mat_('stone2', .50); s.mat_('slate', .34, spec=.4); s.mat_('gl', .9, emit=2.0); s.mat_('hot', 1, emit=5); s.mat_('walk', .24); s.mat_('grass', .12); r = rnd(3)
    s.box('walk', 0, 10, 0, 66, 96, .3); s.box('grass', -22, 14, .3, 16, 76, .2); s.box('grass', 25, 14, .3, 12, 76, .2); L, w, H, P = 52., 17., 14., 9.5
    def lancet(x, y, z, ww, h, face):   # a pointed window, lit
        P_ = [(-ww / 2, 0), (ww / 2, 0), (ww / 2, h * .62), (ww * .32, h * .84), (0, h), (-ww * .32, h * .84), (-ww / 2, h * .62)]; M = {'f': (np.eye(3), np.array([x, y, z])), 'r': (Rz(90), np.array([x, y, z])), 'l': (Rz(-90), np.array([x, y, z]))}[face]; s.side('gl', P_, -.12, .12, M); s.side('stone2', [(p[0] * 1.32, p[1] * 1.10 - .3) for p in P_], .02, .10, M)
    s.box('stone', 0, 20, 0, w, L, H); gable(s, 'slate', 0, 20, H, w, L, P, .9, 'y'); gend(s, 'stone', 0, 20, H, w, P, 'y', -L / 2 - .2); gend(s, 'stone', 0, 20, H, w, P, 'y', L / 2)
    for q_ in (-1, 1): s.box('stone', q_ * 12.6, 20, 0, 8.4, L - 6, 6.4); [s.m['slate'].quad((q_ * 8.4, y0, 10.2), (q_ * 8.4, y1, 10.2), (q_ * 17.4, y1, 6.2), (q_ * 17.4, y0, 6.2)) for y0, y1 in ((-3.6, 43.6),)]
    for y in np.arange(1, 44, 7.2): [(s.box('stone', q_ * 17.3, y - 3.6, 0, 1.6, 1.3, 7.2), s.box('stone', q_ * 8.9, y - 3.6, 6, 1.4, 1.2, 9)) for q_ in (-1, 1)]; lancet(17.0, y, 1.6, 1.7, 3.6, 'r'); lancet(8.62, y, 10.4, 1.7, 3.0, 'r')
    s.box('stone', 0, 40, 0, 40, 13, H - 1); gable(s, 'slate', 0, 40, H - 1, 40, 13, 8.4, .8, 'x'); gend(s, 'stone', 0, 40, H - 1, 13, 8.4, 'x', 20.1); gend(s, 'stone', 0, 40, H - 1, 13, 8.4, 'x', -20.1); lancet(20.3, 40, 4, 3.4, 11, 'r')
    y = -6.35; s.poly('stone2', sg.box(-3.2, y - 1.6, 3.2, y), 0, 7); gend(s, 'stone', 0, y - 1.7, 7, 6.4, 3.4, 'y'); gable(s, 'slate', 0, y - .8, 7, 6.4, 1.8, 3.4, .3, 'y'); s.side('hot', [(-1.5, .3), (1.5, .3), (1.5, 3.8), (0, 5.8), (-1.5, 3.8)], y - 1.82, y - 1.7)
    c = np.linspace(0, 6.283, 40, False); [s.m['gl'].add(np.r_[[(0, y - .25, 14.4)], np.c_[2.7 * np.cos(c), np.full(40, y - .25), 14.4 + 2.7 * np.sin(c)]], [f for i in range(40) for f in ((0, 1 + i, 1 + (i + 1) % 40), (0, 1 + (i + 1) % 40, 1 + i))])]; s.tube('stone2', [(2.9 * math.cos(t), y - .3, 14.4 + 2.9 * math.sin(t)) for t in np.linspace(0, 6.283, 40)], .34, 6); [s.tube('stone2', [(0, y - .35, 14.4), (2.8 * math.cos(t), y - .35, 14.4 + 2.8 * math.sin(t))], .13, 5) for t in np.arange(0, 6.28, .785)]; [lancet(x, y - .2, 8.2, 1.5, 3.6, 'f') for x in (-5.8, 5.8)]
    X, Yy = -11.6, -3.4; s.box('stone', X, Yy, 0, 8.6, 8.6, 27); [s.box('stone', X + a * 4.2, Yy + b * 4.2, 0, 1.9, 1.9, 29) for a in (-1, 1) for b in (-1, 1)]; [s.lathe('stone', [(1.1, 29), (0, 33)], X + a * 4.2, Yy + b * 4.2, 0, 4) for a in (-1, 1) for b in (-1, 1)]; [lancet(X + o, Yy - 4.45, 18.5, 1.8, 6.4, 'f') for o in (-1.6, 1.6)]; [lancet(X + 4.45, Yy + o, 18.5, 1.8, 6.4, 'r') for o in (-1.6, 1.6)]; s.box('stone', X, Yy, 16.6, 9.4, 9.4, .7); s.box('stone', X, Yy, 26.6, 9.6, 9.6, .8)
    s.lathe('slate', [(5.2, 27.4), (3.2, 36), (0, 47)], X, Yy, 0, 8); s.box('hot', X, Yy, 46.5, .7, .7, 7.4); s.box('hot', X, Yy, 51, 4.2, .7, .7)
    [s.box('iron', -32 + i * 2, -25.6, .3, .12, .12, 1.7) for i in range(33)]; s.box('iron', 0, -25.6, 1.7, 64, .1, .14); [tree(s, 'leaf2', x, y, .4, r.uniform(2.4, 3.4), r.uniform(8, 11), r) for x, y in ((-24, -16), (-27, 2), (-26, 22), (26, -14), (28, 6), (27, 24))]
    for x in (-26, 14): lampost(s, x, -30, 0, 6, 240)
    for i in range(16): car(s, -110 + i * 13 + r.uniform(-3, 3), -33.5 - 9 * (i % 2), 0, 180 * (i % 2), r, True)
    s.lamp(4, -27, 9, 900); s.lamp(40, 4, 14, 1100)
    lit, hot, z = s.shoot((-11.6, -4.5, 25.5), 380, spp=24 if q else 160, key=3.4, sky=.26, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (440, 330), .02)))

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
    # Midland Circle at night: the glass tower, and in front of it the hole the Hand dug, going down past the lights
    s = Scene(); common(s); clear = sg.box(-112, -72, 46, 34); city(s, 'kitchen', 40.7622, -73.9912, 29 + 24, (), 560, lit=.7, clear=clear); big = sg.box(-3000, -3000, 3000, 3000); pit = sg.box(-31, -58, 31, 2).buffer(-6).buffer(6, 8); s.poly('street', big.difference(pit), -.5, 0, wall='street')
    R, E = windows(21, .34, .8, .07, .09, .16, .50, (.12, .55)); s.mat_('front', tex=R, etex=E); s.mat_('conc', .74); s.mat_('conc2', .46); s.mat_('rock', .20); s.mat_('hot', 1, emit=5); s.mat_('lit', .9, emit=1.7); s.mat_('deep', .9, emit=6); s.mat_('crane', .80); r = rnd(6)
    s.poly('conc2', sg.box(-108, -68, 42, 30).difference(pit.buffer(1.4)), 0, .5); s.poly('conc', pit.buffer(2.0).difference(pit), -1, 2.2)
    s.mat_('ledge', .80)
    for i in range(6):   # the hole: a pale ledge, a dark wall, a ledge, each smaller, a few lamps on each
        a, b = pit.buffer(-i * 3.6, join_style=2), pit.buffer(-(i + 1) * 3.6, join_style=2); z0, z1 = -i * 9., -(i + 1) * 9.; s.poly('ledge', a.difference(b), z1 - 1, z1, wall='rock'); s.prism('rock', 'rock', a.exterior.coords, z1, z0, cap=False)
        [s.box('hot', *a.buffer(-.9).exterior.interpolate(t, normalized=True).coords[0], z1 + 2.2, .9, .9, .8) for t in np.arange(.06, 1, .125)]; [s.lamp(x, -28 + y, z1 + 6, (110, 170, 260, 420, 640, 700)[i]) for x, y in ((-10, -8), (10, -8), (0, 9))]
    c = pit.buffer(-6 * 3.6, join_style=2); s.prism('rock', 'rock', c.exterior.coords, -80, -54, cap=False); s.poly('deep', c, -61, -60)
    x0 = -20; [s.tube('crane', [(x0 + a, -10 + b, -60), (x0 + a, -10 + b, 7)], .35, 5) for a in (0, 5) for b in (0, 5)]; [s.box('crane', x0 + 2.5, -7.5, z, 6, 6, .7) for z in np.arange(-52, 8, 7)]; s.box('lit', x0 + 2.5, -7.5, -24, 4.6, 4.6, 5)   # the lift down
    W_, D_ = 50., 26.; MV = lambda g: sa.translate(g, -74, -72); body = MV(sg.box(-25, 20, 25, 46).difference(so.unary_union([sg.Point(x, y).buffer(.1).envelope.buffer(3.4, join_style=2) for x in (-25, 25) for y in (20, 46)])))
    s.poly('conc', MV(sg.box(-28, 17, 28, 50)), 0, 7); s.poly('lit', MV(sg.box(-26, 18.6, 26, 48)).buffer(1.7, join_style=2), 1, 5.6); s.prism('front', 'conc2', body.exterior.coords, 7, 86, uv=(2.9, 3.5))
    for z in np.arange(7, 86, 3.5 * 4): s.poly('conc', body.buffer(.3, join_style=2).difference(body.buffer(-.5)), z, z + .7)
    for x in np.arange(-21.6, 22, 7.2): s.box('conc', x - 74, 19.8 - 72, 7, .7, .7, 79)
    s.poly('conc', body.buffer(.5, join_style=2).difference(body.buffer(-1.1, join_style=2)), 84, 88); s.prism('front', 'conc2', MV(sg.box(-15, 26, 15, 41)).exterior.coords, 86, 91, uv=(2.9, 3.5)); [s.box('kit', x - 74, y - 72, 86.4, 5, 4, 3) for x, y in ((-19, 30), (19, 36), (0, 23))]; s.poly('hot', MV(sg.box(-15, 26, 15, 41)).buffer(.4).difference(MV(sg.box(-15, 26, 15, 41))), 90.4, 91.2)
    for x, y, a in ((-38, 14, 4), (36.5, -46, 94), (-10, 16, 4), (12, 20, 2)): rig(s, x, y, .5, a, 13)
    for x, y in ((-36, -63), (37, -63), (-36, 8), (37, 8)): s.tube('kit', [(x, y, 0), (x, y, 15)], .35, 6); s.box('hot', x, y, 15, 3.4, 1.4, 1.4, 45); s.lamp(x * .95, y, 14, 2600)
    crane(s, 'crane', 30, 18, 0, 44, 232, 40)
    lit, hot, z = s.shoot((0, -28, 0), 1230, spp=24 if q else 160, key=3.2, sky=.28, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.45, .8, (1350, 900), .02)))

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
    s = Scene(); common(s); s.mat_('clap', .62); s.mat_('clap2', .40); s.mat_('clap3', .28); s.mat_('trim', .80); s.mat_('shing', .20); s.mat_('base', .42); s.mat_('brick', .24); s.mat_('door', .14); s.mat_('warm', 1, emit=1.0); s.mat_('hers', 1, emit=8); s.mat_('street', .15); s.mat_('walk', .27); s.mat_('grass', .13); s.mat_('line', .55); s.mat_('crown', .30); s.mat_('dash', .5); r = rnd(17)
    s.ground('grass', lambda x, y: .06 * np.sin(x * .8) * np.sin(y * .7), -200, 160, -120, 220, 300); s.box('street', -20, -21, .1, 420, 10, .06); [s.box('walk', -20, y, .1, 420, 2., .2) for y in (-14.2, -27.8)]; [s.box('dash', x, -21, .17, 3, .16, .02) for x in np.arange(-180, 120, 9)]
    s.box('street', 40, 0, .1, 9, 400, .06); s.box('grass', 40, -21, .02, 1, 1, .01)
    W_ = [('clap2', 7.4, 6.0), ('clap', 7.8, 6.4), ('clap3', 7.2, 6.2), ('clap2', 8, 6.6), ('clap', 7.6, 6.0)]
    s.mat_('clapk', .9); house(s, 0, 0, 0, 8.6, 13.5, 6.4, 3.8, 'clapk', 1, (3,)); s.box('hers', -8.6 * .26, -6.75 - .2, .6 + 3.7, 1.25, .1, 1.8); s.lamp(-8.6 * .26, -10.4, 6.4, 34); s.lamp(-2.2, -11.5, 9.4, 40)
    for i, x in enumerate((-10.6, -20.6, -30.8, -41.0, -51.4, -62, -73, -84)): k, w, h = W_[i % 5]; house(s, x, r.uniform(-.4, .8), 0, w, r.uniform(11.5, 14), h, r.uniform(2.9, 3.8), k, 10 + i, ((3,) if i in (3,) else ()))
    for i, x in enumerate((10.8, 21.2, 31)): k, w, h = W_[(i + 2) % 5]; house(s, x, r.uniform(-.4, .8), 0, w, 12.6, h, 3.3, k, 30 + i, ((3,) if i == 1 else ()))
    for i in range(14): x = -96 + i * 10.4; (abs(x - 40) > 9) and house(s, x, 37 + r.uniform(-1, 1), 180, 7.6, 12.6, 6.2, r.uniform(2.9, 3.7), W_[(i * 3) % 5][0], 50 + i, (), True)
    for i in range(14): x = -96 + i * 10.4; (abs(x - 40) > 9) and house(s, x, -40.5 + r.uniform(-1, 1), 180, 7.6, 12.6, 6.0, r.uniform(2.9, 3.7), W_[(i * 2 + 1) % 5][0], 80 + i, (), True)
    for x in np.arange(-90, 36, 10.4): s.box('trim', x + 5.2, 17, 0, .1, 18, 1.7); s.box('trim', x + 5.2, 19, 0, 10.4, .1, 1.7)
    for x, y in ((-8, 13), (-26, 15), (3, 15), (-46, 14), (16, 14), (-14, 23), (-60, 22), (26, 22), (-36, 24)): tree(s, 'crown' if r.random() < .6 else 'leaf', x, y, 0, r.uniform(2.2, 3.4), r.uniform(6, 9), r)
    for x in (-4.6 - 1, -25.4, -46, -66, 15.6): tree(s, 'crown', x, -12.8, .2, r.uniform(1.7, 2.3), r.uniform(6, 7.6), r)
    for x, y, a in ((6, -17.6, 180), (-6.2, -17.6, 180), (-14, -17.6, 180), (-27, -17.6, 180), (-38, -17.6, 180), (13, -24.4, 0), (-2, -24.4, 0), (-19, -24.4, 0), (-33, -24.4, 0), (22, -17.6, 180), (-52, -24.4, 0), (-60, -17.6, 180)): car(s, x, y, .16, a + r.uniform(-1, 1), r)
    P = [(-76, -13.4), (-44, -13.4), (-12, -13.4), (20, -13.4), (52, -13.4)]   # the poles and their wires
    for x, y in P: s.tube('trunk', [(x, y, 0), (x, y, 10)], .16, 7); s.box('trunk', x, y, 9.2, .18, 2.2, .18); s.lathe('kit', [(.32, 7.4), (.32, 8.6), (0, 8.7)], x + .4, y, 0, 10)
    for (x, y), (x2, y2) in zip(P, P[1:]): [s.tube('line', [(x + (x2 - x) * t, y + o, 9.35 - 1.3 * 4 * t * (1 - t)) for t in np.linspace(0, 1, 12)], .035, 4, cap=False) for o in (-1, 0, 1)]
    for x in (-28, 34): lampost(s, x, -27.4, 0, 7, 110)
    lit, hot, z = s.shoot((-2.0, -6.8, 5.3), 176, spp=24 if q else 160, key=3.0, sky=.27, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.4, .8, (200, 190), .02)))

def curved(s, k, x, y, z, w, d, h, a=0, lift=1.2, hip=.55, n=(150, 90), rib=.10, p=1.55):   # a Chinese roof: steep at the ridge, easing out to eaves that turn up at the corners
    U, V = np.meshgrid(np.linspace(-1, 1, n[0]), np.linspace(-1, 1, n[1])); X, Y = U * w / 2, V * d / 2; e = np.minimum(1 - np.abs(V), np.maximum((1 - np.abs(U)) * w / d / hip, 0)); e = np.clip(e, 0, 1); Z = h * (e ** p * .62 + e * .38) + lift * (np.abs(U) ** 7 * np.abs(V) ** 7) + rib * np.abs(np.sin(np.where(1 - np.abs(V) <= (1 - np.abs(U)) * w / d / hip, X, Y) * 5.2)); i = (np.arange(n[1] - 1)[:, None] * n[0] + np.arange(n[0] - 1)).reshape(-1); M = Rz(a); g = np.stack([X, Y, Z], 2).reshape(-1, 3); s.m[k].add(g @ M.T + (x, y, z), np.r_[np.c_[i, i + 1, i + n[0] + 1], np.c_[i, i + n[0] + 1, i + n[0]]])
    L = w / 2 - d / 2 * hip; s.tube('ridge', (np.array([(-L - 1, 0, h + .9), (-L, 0, h + .35), (0, 0, h + .2), (L, 0, h + .35), (L + 1, 0, h + .9)]) @ M.T) + (x, y, z), .30, 6)
    for i in (-1, 1):
        for j in (-1, 1): t = np.linspace(0, 1, 16); e = 1 - t; Q = np.c_[i * (L + (w / 2 - L) * t), j * d / 2 * t, h * (e ** p * .62 + e * .38) + lift * ((L + (w / 2 - L) * t) / (w / 2)) ** 7 * t ** 7 + .2]; s.tube('ridge', Q @ M.T + (x, y, z), .22, 6)
@place
def talo(q):
    # Ta Lo: the great hall on its stone steps, the thatched houses round it, the lake with the dark gate beyond, bamboo to the edges
    s = Scene(); common(s); s.mat_('tile', .78, smooth=True); s.mat_('ridge', 1.); s.mat_('thatch', .36, smooth=True); s.mat_('wood', .20); s.mat_('stone', .72); s.mat_('land', .22, smooth=True); s.mat_('rock', .34, smooth=True); s.mat_('sea', .07, spec=.16, smooth=True); s.mat_('lit', .9, emit=1.6); s.mat_('hot', 1, emit=5); s.mat_('path', .44); s.mat_('bam', .27); r = rnd(23); n1, n2, n3 = noise2(61), noise2(62, 6), noise2(63, 7)
    uv = lambda x, y: (.9135 * x + .4067 * y, -.4067 * x + .9135 * y); shore = lambda u, v: u + 62 - 16 * n1(v * .022, u * .01) - .0016 * (v + 40) ** 2 * (v < -40) * 9 + 7 * n2(v * .06, u * .03) + sm(40, 100, v) * 40
    def land(x, y): u, v = uv(x, y); d = shore(u, v); return -5 + 7.4 * sm(-9, 9, d) + 1.2 * sm(10, 60, d) + 1.1 * n2(x * .03, y * .03) * sm(4, 40, d) * sm(24, 60, np.hypot(x, y)) + .5 * n3(x * .3, y * .3) * (d < 9)
    s.ground('land', land, -260, 320, -260, 340, 700); s.ground('sea', lambda x, y: .10 * n2(x * .14, y * .22) + .05 * n3(x * .5, y * .6), -700, 500, -500, 700, 700); L0 = 3.2
    T = 12   # how the hall is turned
    with turned(s, 0, 0, L0, T):
        s.box('stone', 0, 0, -2, 40, 27, 3.4); s.box('stone', 0, 0, 1.4, 35, 22, 1.3); [s.box('stone', 0, -14 - i * .7, -2, 9, .8, 3.2 - i * .5) for i in range(7)]
        for w_, d_, z_ in ((39.4, 26.4, 1.4), (34.6, 21.6, 2.7)): [s.box('stone', x, j * d_ / 2, z_, .34, .34, 1.1) for x in np.arange(-w_ / 2, w_ / 2 + .1, 2.) for j in (-1, 1) if not (j < 0 and abs(x) < 4.4)]; [s.box('stone', i * w_ / 2, y, z_, .34, .34, 1.1) for y in np.arange(-d_ / 2, d_ / 2 + .1, 2.) for i in (-1, 1)]; [s.box('stone', 0, d_ / 2, z_ + .8, w_, .2, .2), *[s.box('stone', i * w_ / 2, 0, z_ + .8, .2, d_, .2) for i in (-1, 1)], *[s.box('stone', i * (w_ / 4 + 2.2), -d_ / 2, z_ + .8, w_ / 2 - 4.4, .2, .2) for i in (-1, 1)]]
        s.box('wood', 0, 0, 2.7, 25, 13, 5.4); s.box('lit', 0, -6.6, 3.2, 21, .1, 3.8); [s.box('wood', x, -6.7, 2.7, .5, .3, 5) for x in np.arange(-10.5, 11, 2.1)]; [s.box('wood', x, j * 9.2, 2.7, .7, .7, 5) for x in np.arange(-15, 15.1, 5) for j in (-1, 1)]
        curved(s, 'tile', 0, 0, 7.2, 39, 26, 5.4, 0, 2.6, .8); s.box('wood', 0, 0, 9.6, 20, 9, 4.2); curved(s, 'tile', 0, 0, 13., 28, 17, 6.6, 0, 2.2, .40)
        [s.lathe('hot', [(.1, 5.2), (.55, 5.6), (.55, 6.3), (.1, 6.7)], x, -9.6, 0, 10) for x in np.arange(-12.5, 13, 5)]; s.lamp(0, -16, 6, 170); s.lamp(-13, -15, 5, 110); s.lamp(13, -15, 5, 110)
    H = [(-37, 8, 11, 8, 20), (-40, -14, 10, 7.4, -40), (-33, 27, 9, 7, 10), (31, -20, 11, 8, -20), (42, -3, 10, 7.6, 14), (38, 20, 11, 8, -30), (52, -26, 9, 7, 30), (-14, 34, 10, 7, -8), (12, 36, 9.6, 7, 16), (57, 8, 9, 7, 0), (30, 42, 9, 7, -14), (60, 32, 9.4, 7, 22), (19, -40, 9.4, 7, 8)]
    for i, (u, v, w, d, a) in enumerate(H):
        x, y = UV(u, v); z = float(land(np.array(x), np.array(y)))
        with turned(s, x, y, z - .3, a + 24 + T): s.box('stone', 0, 0, 0, w + 1, d + 1, .8); s.box('wood', 0, 0, .8, w - 1.4, d - 1.4, 3.); s.box('lit' if i % 3 != 1 else 'wood', -w * .16, -d / 2 + .66, 1.3, w * .26, .08, 1.7); curved(s, 'thatch', 0, 0, 3.3, w + 1.8, d + 1.8, 3.5, 0, .35, .75, (70, 50), .14, 1.1)
        if i % 3 != 1: s.lamp(*UV(u - .4, v - d * .75), z + 2.6, 46)
    J = [UV(-50, -20), UV(-66, -26), UV(-69, -36), UV(-86, -42), UV(-90, -53)]; g = sg.LineString(J).buffer(1.3, cap_style=2, join_style=2); s.poly('stone', g, 1.5, 1.9); [s.tube('wood', [(*p, -3), (*p, 2.7)], .17, 5) for t in np.linspace(0, 1, 18) for p in (sg.LineString(J).parallel_offset(1.2, o).interpolate(t, normalized=True).coords[0] for o in ('left', 'right'))]; s.lamp(*UV(-88, -52), 3.6, 40); s.m['hot'].add(I1[0] * .4 + (*UV(-88.6, -52.6), 3.2), I1[1])
    ribbon(s, 'path', bez(tuple(UV(-50, -20)), tuple(UV(-34, -20)), tuple(UV(-20, -34)), tuple(UV(-7, -21)), n=24), 2.4, land, .12, 1.5); ribbon(s, 'path', bez(tuple(UV(-7, -21)), tuple(UV(10, -34)), tuple(UV(30, -34)), tuple(UV(80, -36)), n=24), 2.4, land, .12, 1.5)
    for i in range(520):   # rocks along the shore
        v = r.uniform(-120, 120); u = r.uniform(-110, 10); x, y = UV(u, v); d = float(shore(np.array(u), np.array(v)))
        if abs(d - 1) < 5: K = r.uniform(.5, 2.1); m = I1[0] * K * (1, 1, .7) * (1 + .4 * r.random((len(I1[0]), 1))); s.m['rock'].add(m + (x, y, .4), I1[1])
    for u, v, a in ((-93, -44, 60), (-84, -30, 20)):   # boats at the jetty
        with turned(s, *UV(u, v), .1, a): s.poly('thatch', sg.Polygon([(-4, -.7), (2.4, -.9), (4.4, 0), (2.4, .9), (-4, .7)]), -.2, .6); s.poly('wood', sg.Polygon([(-3.6, -.5), (2.2, -.6), (3.6, 0), (2.2, .6), (-3.6, .5)]), .55, .64); s.lathe('thatch', [(1.0, .6), (.9, 1.6), (0, 2.)], -.8, 0, 0, 10)
    hs = so.unary_union([sg.Point(*UV(u, v)).buffer(8.6) for u, v, *_ in H] + [sg.Point(0, 0).buffer(27), sg.Point(*UV(-8, -30)).buffer(18), sg.Point(*UV(20, -26)).buffer(12)])
    for i in range(900):
        u, v = r.uniform(-60, 120), r.uniform(-90, 120); x, y = UV(u, v); p = sg.Point(x, y); d = float(shore(np.array(u), np.array(v)))
        if d < 7 or hs.distance(p) < .5 or (hs.distance(p) < 11 and r.random() < .72) or (v < -30 and u < 60 and r.random() < .7 - .01 * (-30 - v)): continue
        z = float(land(np.array(x), np.array(y))); tree(s, r.choice(['bam', 'leaf', 'leaf', 'leaf2']), x, y, z, r.uniform(2.6, 4.4), r.uniform(7, 12), r)
    lit, hot, z = s.shoot((0, -2, L0 + 10), 455, spp=24 if q else 160, key=3.3, sky=.26, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (490, 260), .03)))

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
    # the carousel in Central Park after dark: sixteen sides, bulbs along every edge, the horses still going round under the roof, one bench facing it
    s = Scene(); common(s); s.mat_('grass', .13, smooth=True); s.mat_('path', .36); s.mat_('stone', .62); s.mat_('roofa', .82); s.mat_('roofb', .36); s.mat_('wood', .5); s.mat_('horse', .95, smooth=True); s.mat_('brass', .95, emit=.5); s.mat_('bulb', 1, emit=9); s.mat_('floor', .55); s.mat_('mirror', .9, emit=.55); s.mat_('kitk', .5); r = rnd(31); n1 = noise2(71)
    s.ground('grass', lambda x, y: .12 * n1(x * .09, y * .09) - .06 + 1.6 * sm(26, 60, np.hypot(x, y)) * (.4 + .5 * n1(x * .03 + 1, y * .03)), -110, 90, -80, 110, 420); N = 16; R_ = 9.4; pt = lambda R, i, z: (R * math.cos((i + .5) * 2 * math.pi / N), R * math.sin((i + .5) * 2 * math.pi / N), z)
    s.poly('path', sg.Point(0, 0).buffer(15.5, 48), 0, .10); s.poly('path', sg.LineString(bez((-12, -8), (-28, -14), (-36, 4), (-90, -6), n=30)).buffer(2.6), 0, .09); s.poly('path', sg.LineString(bez((9, -11), (20, -26), (34, -22), (70, -46), n=30)).buffer(2.6), 0, .085); s.poly('path', sg.LineString(bez((6, 13), (16, 26), (8, 40), (30, 80), n=30)).buffer(2.4), 0, .08)
    s.lathe('stone', [(R_ + 1.2, 0), (R_ + 1.2, .35), (R_ + .5, .35), (R_ + .5, .7), (0, .7)], 0, 0, .1, 64); s.lathe('floor', [(8.4, .8), (8.4, 1.05), (3, 1.05)], 0, 0, 0, 64)
    e0, e1, ap = 5.0, 5.0, 9.6
    for i in range(N):
        k = 'roofa' if i % 2 else 'roofb'; a, b = pt(R_ + 1.1, i, e0), pt(R_ + 1.1, i + 1, e0); c, d = pt(2.1, i, 8.3), pt(2.1, i + 1, 8.3); s.m[k].quad(a, b, d, c); s.m['wood'].quad(*[(p[0], p[1], p[2] - .12) for p in (a, b, d, c)]); f, g = pt(R_ + 1.15, i, e0 - .75), pt(R_ + 1.15, i + 1, e0 - .75); s.m['roofa'].quad(f, g, (b[0], b[1], e0 + .15), (a[0], a[1], e0 + .15)); s.tube('brass', [pt(R_ + 1.12, i, e0 + .1), pt(2.1, i, 8.4)], .07, 5)
        p0, p1 = np.array(pt(R_ + 1.25, i, e0 - .05)), np.array(pt(R_ + 1.25, i + 1, e0 - .05)); [s.m['bulb'].add(I1[0] * .10 + p0 + (p1 - p0) * t, I1[1]) for t in np.linspace(0, 1, 9, False)]
        u, v = np.array(pt(R_ + 1.1, i, e0 + .22)), np.array(pt(2.1, i, 8.55)); [s.m['bulb'].add(I1[0] * .075 + u + (v - u) * t, I1[1]) for t in np.linspace(.08, .95, 11)]
        x, y, _ = pt(R_ + .3, i, 0); s.tube('stone', [(x, y, .8), (x, y, e0 - .5)], .15, 8)
        p, w = pt(1.9, i, 8.3), pt(1.9, i + 1, 8.3); s.m['mirror'].quad(p, w, (w[0], w[1], 9.4), (p[0], p[1], 9.4)); a, b = pt(2.5, i, 9.35), pt(2.5, i + 1, 9.35); s.m[k].add([a, b, (0, 0, 11.4)], [[0, 1, 2]])
    s.lathe('stone', [(2.0, .8), (2.0, 4.9)], 0, 0, 0, 16); [s.m['mirror'].quad(*[(2.06 * math.cos(t), 2.06 * math.sin(t), z) for t, z in ((a, 1.6), (a + .3, 1.6), (a + .3, 4.2), (a, 4.2))]) for a in np.arange(0, 6.28, .3927)]
    s.tube('kitk', [(0, 0, 11.3), (0, 0, 13.4)], .06, 6); s.m['bulb'].add(I1[0] * .26 + (0, 0, 11.6), I1[1])
    for R1, n, o in ((7.4, 14, 0), (5.4, 10, .2)):
        for i in range(n): t = o + i * 2 * math.pi / n; x, y = R1 * math.cos(t), R1 * math.sin(t); h = 1.0 + .34 * math.sin(i * 2.4); lay(s, 'horse', horse(), x, y, h - .28, math.degrees(t) + 90, 1.0); s.tube('brass', [(x, y, 1.05), (x, y, 5.6)], .035, 5)
    [s.lamp(6.6 * math.cos(t), 6.6 * math.sin(t), 4.3, 11) for t in np.arange(.2, 6.28, .785)]; [s.lamp(12.4 * math.cos(t), 12.4 * math.sin(t), 5.4, 8) for t in np.arange(-2.6, .2, .55)]
    for t in np.arange(0, 6.28, .035):   # the low rail round it, with its gate left open
        if abs((t - 5.05 + math.pi) % (2 * math.pi) - math.pi) > .16: s.tube('iron', [(13 * math.cos(t), 13 * math.sin(t), .1), (13 * math.cos(t), 13 * math.sin(t), 1.15)], .028, 4, cap=False)
    s.tube('iron', [(13 * math.cos(t), 13 * math.sin(t), 1.12) for t in np.linspace(5.21, 5.05 - .16 + 2 * math.pi, 90)], .045, 5)
    x, y = UV(-6.5, -18.2); a = math.degrees(math.atan2(-y, -x)) - 90
    with turned(s, x, y, .1, a + 180): [s.box('wood', 0, -.32 + i * .16, .44, 2.6, .12, .05) for i in range(4)]; [s.box('wood', 0, .32 + i * .03, .62 + i * .17, 2.6, .05, .12) for i in range(3)]; [s.box('iron', o, 0, 0, .08, .7, .44) for o in (-1.2, 0, 1.2)]
    for u, v in ((-20, -10), (17, -17), (-13, 19)): x, y = UV(u, v); lampost(s, x, y, 0, 4.2, 34, 'bulb')
    for i in range(150):
        u, v = r.uniform(-75, 34), r.uniform(-32, 56); x, y = UV(u, v); d = math.hypot(x, y)
        if d < 19 or (v < -4 and u > -32 and r.random() < .92) or (u < -12 and v < 2 and r.random() < .6) or sg.LineString(bez((-12, -8), (-28, -14), (-36, 4), (-90, -6), n=12)).distance(sg.Point(x, y)) < 5: continue
        tree(s, r.choice(['leaf', 'leaf2', 'leaf']), x, y, 0, r.uniform(2.6, 4.4), r.uniform(7, 11), r)
    lit, hot, z = s.shoot((0, 0, 5.2), 142, spp=24 if q else 180, key=2.2, sky=.20, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (155, 90), .02)))

@place
def tiamut(q):
    # Tiamut, turned to marble in the Indian Ocean: the head to the brow plates and one hand, the sea breaking round them, ships beside it to show how big
    s = Scene(); common(s); s.mat_('marble', .92, smooth=True); s.mat_('sea', .055, spec=.10, smooth=True); s.mat_('foam', .50, smooth=True); s.mat_('hull', .5); s.mat_('hot', 1, emit=6); s.mat_('rock', .20, smooth=True); r = rnd(2)
    def face(p):   # looks down -y; a tall helm grooved front to back, a hard brow, three eyes a side, a long plated jaw
        x, y, z = p[..., 0], p[..., 1], p[..., 2]; X = np.abs(x); a = np.stack([X, y, z], -1); d = ell(p, (0, 14, 74), (84, 98, 118)); d = smin(d, ell(p, (0, -14, 14), (70, 86, 104)), 30)
        top = sm(108, 126, z - .20 * (y + 80)); d = d - top * (5.5 * np.exp(-((X - 27) / 5.) ** 2) + 5 * np.exp(-((X - 52) / 4.4) ** 2))   # the ridges over the skull
        d = smin(d, cap(a, (0, -106, 116), (0, 30, 200), 9, 6), 6); d = smin(d, cap(a, (0, -112, 100), (48, -90, 116), 12, 10), 6); d = smin(d, cap(a, (48, -90, 116), (78, -38, 104), 10, 6), 10)
        d = smin(d, cap(a, (60, -62, 40), (78, -16, 70), 12, 10), 16)   # cheeks
        for X0, Y0, Z0, R in ((29, -100, 80, 18), (57, -80, 88, 13), (77, -50, 92, 10)): d = -smin(-d, ell(a, (X0, Y0, Z0), (R, 30, R * .60)), 2)
        d = smin(d, cap(p, (0, -104, 98), (0, -118, 44), 8, 12), 6); m = sm(-6, 6, 34 - z); sl = np.abs(np.sin(X * math.pi / 15.)); d = d + m * np.where((X < 44) & (y < 0), 5.5 * (1 - sl) ** 2, 0); d = np.maximum(d, -(np.maximum(np.abs(z - 36) - 2.2, X - 46) + 999 * (y > 0))); return d
    def finger(p, B): d = 1e9; return d
    H = skin(face, (-120, -150, -30), (120, 130, 225), 210); A = 10   # which way it looks
    ti = math.radians(-16); Tm = np.array([[1, 0, 0], [0, math.cos(ti), -math.sin(ti)], [0, math.sin(ti), math.cos(ti)]]); lay(s, 'marble', H, 0, 0, 0, M=Rz(A) @ Tm)
    F = [((0, -54), (6, 6), 176, 19), ((4, -18), (2, 2), 206, 20), ((4, 19), (0, -2), 196, 19.5), ((-2, 54), (-4, -8), 158, 17)]
    def hand(p):
        d = rbox(p, (0, 0, 8), (26, 74, 52), 24); d = smin(d, cap(p, (-14, -72, 0), (-30, -106, 58), 21, 17), 14); d = smin(d, cap(p, (-30, -106, 58), (-20, -112, 104), 16, 11), 5)
        for (x, y), (lx, ly), h, R in F: z = [40, 40 + (h - 40) * .42, 40 + (h - 40) * .74, h]; X = [x, x - 5, x - 20 - lx, x - 46 - lx]; Y = [y, y + ly * .5, y + ly, y + ly * 1.3]; [None for _ in ()]; d = smin(d, cap(p, (X[0], Y[0], z[0]), (X[1], Y[1], z[1]), R, R * .93), 7); d = smin(d, cap(p, (X[1], Y[1], z[1]), (X[2], Y[2], z[2]), R * .92, R * .82), 3); d = smin(d, cap(p, (X[2], Y[2], z[2]), (X[3], Y[3], z[3]), R * .80, R * .58), 3); [d := np.maximum(d, -(np.abs(np.linalg.norm((p - (X[j], Y[j], z[j])) * (1, 1, 1), axis=-1) - R * .98) - 1.3)) for j in ()]
        return d
    hu, hv = 196, 24; hx, hy = UV(hu, hv); lay(s, 'marble', skin(hand, (-120, -140, -30), (60, 90, 236), 170), hx, hy, 0, 84, 1.0)
    n2, n3, n4 = noise2(41, 6), noise2(42, 6), noise2(43, 7); fn = lambda X, Y: 2.6 * n2(X * .010, Y * .021) + 1.5 * n3(X * .030, Y * .07) + .5 * n4(X * .1, Y * .2); s.ground('sea', fn, -2600, 1500, -1100, 2600, 1100)
    c, w = math.cos(math.radians(A)), math.sin(math.radians(A)); c2, w2 = math.cos(math.radians(84)), math.sin(math.radians(84))
    def near(X, Y): p = np.stack([c * X + w * Y, -w * X + c * Y, 0 * X], -1); o = np.stack([c2 * (X - hx) + w2 * (Y - hy), -w2 * (X - hx) + c2 * (Y - hy), 0 * X], -1); return np.minimum(ell(p, (0, -16, 30), (98, 118, 120)), rbox(o, (0, -8, 8), (32, 90, 52), 24))
    def fo(X, Y): d = near(X, Y); k = np.exp(-np.maximum(d, 0) / 26.); return fn(X, Y) + np.where(k * 1.5 + .55 * n4(X * .05, Y * .06) + .3 * n3(X * .10, Y * .12) + .25 * n4(X * .2 + 3, Y * .25) > .80, .9, -3)
    s.ground('foam', fo, -330, 520, -330, 380, 900)
    for u, v, a, k in ((-150, -118, 20, 1.), (-196, 40, -14, 1.2), (120, -176, 160, .9)):
        with turned(s, *UV(u, v), 0, a, k): s.poly('hull', sg.Polygon([(-22, -4), (14, -4.4), (26, 0), (14, 4.4), (-22, 4)]), -2, 5); s.box('hull', -12, 0, 5, 12, 6.4, 7); s.box('hull', -10, 0, 12, 5, 4, 5); s.box('hot', -4, 0, 12.4, 1.6, 4.6, 1.6); s.box('hot', 20, 0, 5.2, 2, 2, 2); s.poly('foam', sg.Polygon([(24, 0), (-22, -5.4), (-96, -13), (-70, 0), (-96, 13), (-22, 5.4)]), -2, 1.6)
    lit, hot, z = s.shoot((8, -20, 122), 2020, spp=24 if q else 180, sun=(-.80, -.42, .50), key=5.4, sky=.20, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (2300, 900), .02)))

def maze(nx, ny, seed, open_=()):   # which walls stand, one way through everywhere
    r = rnd(seed); V = np.ones((nx + 1, ny), bool); H = np.ones((nx, ny + 1), bool); seen = np.zeros((nx, ny), bool); st = [(0, 0)]; seen[0, 0] = 1
    while st:
        i, j = st[-1]; n = [(a, b) for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)) if 0 <= a < nx and 0 <= b < ny and not seen[a, b]]
        if not n: st.pop(); continue
        a, b = n[r.integers(len(n))]; seen[a, b] = 1; st.append((a, b))
        if a != i: V[max(a, i), j] = 0
        else: H[i, max(b, j)] = 0
    return V, H
@place
def manor(q):
    # Bloodstone Manor on the night of the hunt: the old stone house, and behind its lawns the walled maze with torches at the turns and the tomb at its middle
    s = Scene(); common(s); s.mat_('wallm', .62); s.mat_('topm', .80); s.mat_('ivy', .16); s.mat_('stone', .58); s.mat_('stone2', .80); s.mat_('slate', .26, spec=.4); s.mat_('gl', .9, emit=2.4); s.mat_('hot', 1, emit=7); s.mat_('grass', .11, smooth=True); s.mat_('path', .34); s.mat_('earth', .20); r = rnd(9); n1 = noise2(33)
    s.ground('grass', lambda x, y: .8 * n1(x * .02, y * .02) * sm(60, 120, np.hypot(x, y)) - .1, -330, 240, -200, 260, 400); T = -10
    with turned(s, 0, 0, 0, T):
        nx, ny, c = 17, 11, 6.; V, H = maze(nx, ny, 5); X0, Y0 = -nx * c / 2, -ny * c / 2; mi_, mj = nx // 2, ny // 2; s.box('earth', 0, 0, -.2, nx * c + 2, ny * c + 2, .3); cl = lambda i, j: abs(i - mi_) <= 1 and abs(j - mj) <= 1; h = 3.6; t = 1.0
        def wall(x, y, w, d): s.box('wallm', x, y, 0, w, d, h); s.box('topm', x, y, h, w + .16, d + .16, .28)
        for i in range(nx + 1):
            for j in range(ny):
                if V[i, j] and not (cl(i, j) and cl(i - 1, j)): wall(X0 + i * c, Y0 + (j + .5) * c, t, c + t)
        for i in range(nx):
            for j in range(ny + 1):
                if H[i, j] and not (cl(i, j) and cl(i, j - 1)) and not (i in (mi_,) and j in (0, ny)): wall(X0 + (i + .5) * c, Y0 + j * c, c + t, t)
        for _ in range(26):
            i, j = r.integers(nx), r.integers(ny)
            if cl(i, j): continue
            x, y = X0 + (i + .5) * c + r.choice([-2.2, 2.2]), Y0 + (j + .5) * c + r.choice([-2.2, 2.2]); s.tube('iron', [(x, y, 0), (x, y, 2.6)], .09, 5); s.m['hot'].add(I1[0] * (.32, .32, .5) + (x, y, 3.0), I1[1]); s.lamp(x, y, 3.9, 20)
        s.box('path', 0, 0, .1, 17, 17, .1); s.box('stone2', 0, 0, .2, 8.4, 6.8, .5); s.box('stone2', 0, 0, .7, 6.6, 5, 3.4); gable(s, 'topm', 0, 0, 4.1, 5, 6.6, 1.9, .5, 'y'); gend(s, 'stone2', 0, 0, 4.1, 5, 1.9, 'y', -2.6); s.box('hot', 0, -2.56, .8, 1.5, .12, 2.6); [s.tube('stone2', [(o, -3.1, .7), (o, -3.1, 4.1)], .22, 8) for o in (-2.4, -1.2, 1.2, 2.4)]
        for a in (-1, 1): [(s.tube('iron', [(a * 6.6, b * 6.6, 0), (a * 6.6, b * 6.6, 2.4)], .14, 6), s.lathe('stone', [(.2, 2.2), (.7, 2.8), (.7, 3.0), (0, 3.0)], a * 6.6, b * 6.6, 0, 10), s.m['hot'].add(I1[0] * (.6, .6, .9) + (a * 6.6, b * 6.6, 3.5), I1[1]), s.lamp(a * 5.8, b * 5.8, 5.2, 90)) for b in (-1, 1)]
        # the house
        def wing(x, y, w, d, z, g, al='x', n=4):
            s.box('stone', x, y, 0, w, d, z); gable(s, 'slate', x, y, z, w, d, g, .5, al); [gend(s, 'stone', x, y, z, d if al == 'x' else w, g, al, o * ((w if al == 'x' else d) / 2 + .02)) for o in (-1, 1)]; s.box('stone2', x, y, z - .5, w + .5, d + .5, .4)
            for fl in np.arange(1.4, z - 2, 4.2):
                for u in np.linspace(-w / 2 + 2, w / 2 - 2, max(1, int(w / 3.6))): s.box('gl' if r.random() < .5 else 'pane', x + u, y - d / 2 - .04, fl, 1.2, .1, 2.5); s.box('stone2', x + u, y - d / 2 - .06, fl - .3, 1.7, .22, .25); s.box('stone2', x + u, y - d / 2 - .1, fl, .14, .1, 2.5)
        Y = Y0 + ny * c + 22; wing(0, Y + 2, 62, 12, 10.5, 6.6); [wing(x, Y - 2, 11, 19, 10.5, 6.4, 'y') for x in (-26, 26)]; wing(-6, Y - 1.4, 10, 15, 12, 6.8, 'y')
        for x, y, R, z in ((8, Y - 5.4, 4.2, 20), (-33.6, Y - 11, 3.0, 15), (33.6, Y - 11, 3.0, 15)): s.lathe('stone', [(R, 0), (R, z), (R + .5, z + .3), (R + .5, z + 1)], x, y, 0, 20); s.lathe('slate', [(R + .8, z + 1), (R * .45, z + 1 + R * 1.5), (0, z + 1 + R * 2.9)], x, y, 0, 20); [s.box('gl', x + math.sin(o) * (R + .02), y - math.cos(o) * (R + .02), zz, .9, .16, 2.2, math.degrees(o)) for zz in np.arange(3, z - 2, 5) for o in (-.5, .7)]; s.tube('iron', [(x, y, z + 1 + R * 2.9), (x, y, z + 3.4 + R * 2.9)], .10, 4)
        for x in (-16, -1, 16, 21): s.box('stone', x, Y + 3, 13, 1.8, 1.8, 7); [s.lathe('stone2', [(.32, 20), (.32, 21.2), (0, 21.2)], x + o, Y + 3, 0, 8) for o in (-.45, .45)]
        s.box('path', 0, Y - 14.5, .02, 70, 5, .1); s.box('path', 0, Y - 18, .02, 5, 9, .1); [s.lamp(x, Y - 16, 4, 170) for x in (-22, 0, 22)]
    hs = put(sg.box(-54, -36, 54, 72), 0, 0, T)
    for i in range(620):
        u, v = r.uniform(-190, 100), r.uniform(-80, 120); x, y = UV(u, v); d = hs.distance(sg.Point(x, y))
        if d < 7 or (d < 22 and r.random() < .6): continue
        tree(s, r.choice(['leaf', 'leaf', 'leaf2']), x, y, 0, r.uniform(2.6, 4.6), r.uniform(8, 14), r)
    lit, hot, z = s.shoot((0, 0, 2.5), 668, spp=24 if q else 180, key=3.0, sky=.24, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (740, 330), .02)))

@place
def train(q):
    # the train Spider-Man stopped: nose out past the last pillar, webs back to the buildings on both sides, the river below
    s = Scene(); common(s); s.mat_('street', .13); s.mat_('sea', .05, spec=.10, smooth=True); s.mat_('steel', .40); s.mat_('car', .86, spec=.25); s.mat_('band', .30); s.mat_('gl', .9, emit=2.2); s.mat_('hot', 1, emit=3); s.mat_('web', 1, emit=.85); s.mat_('conc', .46); s.mat_('tie', .22); r = rnd(14); A = 187.
    W0 = [windows(300 + i, .20, .5, .07, .34, .40, t, (.3, 1.)) for i, t in enumerate((.34, .50, .62, .26))]; [s.mat_(f'b{i}', tex=a, etex=b) for i, (a, b) in enumerate(W0)]; s.mat_('roof', .30); s.mat_('roofl', .46); s.mat_('suit', .55, smooth=True); s.mat_('dash', .5)
    n2, n3 = noise2(51, 6), noise2(52, 6)
    with turned(s, 0, 0, 0, A):   # x runs back along the line, away from the river
        sh = -9.; s.box('street', 200 + sh, 0, -.5, 400, 500, .5); s.box('conc', sh, 0, -7, 3, 500, 7.6); s.ground('sea', lambda x, y: -5 + .22 * n2(x * .10, y * .16) + .12 * n3(x * .35, y * .5), -260, sh, -240, 240, 700); [s.tube('conc', [(sh - 4, y, -8), (sh - 4, y, -2)], .5, 7) for y in np.arange(-120, 121, 7)]; [s.box('dash', x, 0, 0, 3, .2, .03) for x in np.arange(0, 1, 9)]
        Z = 8.6; L = 260; x0 = -17.   # the line: two girders, ties, rails, on bents that stop at the bank
        for y in (-3.6, 3.6): s.box('steel', x0 + L / 2, y, Z - 1.7, L, .5, 1.7); s.box('steel', x0 + L / 2, y, Z - .1, L, .8, .15)
        for x in np.arange(x0 + .4, L, .85): s.box('tie', x, 0, Z - .3, .34, 7.4, .28)
        for y in (-1.6, 1.6): s.box('steel', x0 + L / 2 - 1, y, Z, L, .14, .2)
        for x in np.arange(-13, L, 15): [s.box('steel', x, y, -6 if x < sh else 0, .7, .7, Z - 1.7 + (6 if x < sh else 0)) for y in (-3.6, 3.6)]; s.box('steel', x, 0, Z - 2.3, .6, 8.6, .9); [s.tube('steel', [(x, o * 3.6, Z - 5), (x, o * 1.2, Z - 1.8)], .2, 5) for o in (-1, 1)]
        [s.tube('steel', [(x0 + .3 + r.uniform(-1.4, 0), y, Z - .1), (x0 - 1.8 + r.uniform(-.5, .5), y + r.uniform(-.3, .3), Z - r.uniform(.6, 1.6))], .07, 5) for y in (-1.6, 1.6)]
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
        # the webs: from his hands and the nose, back to the walls, pulled tight, crossed where they meet
        N = [np.array([n0 - .1, o * 1.2, Z + 2.2]) for o in (-1, 1)]
        for side, nn in ((-1, N[0]), (1, N[1])):
            E = []; bl = [b for b in B if b[0] == side and b[1] < 62]
            for k, (x, z) in enumerate(((6, 5.6), (12, 8.2), (19, 5.0), (27, 8.4), (36, 6.4), (45, 8.8))): e = np.array([x, side * 9.4, min(z, 12)]); E.append(e); s.tube('web', [nn, e], [.10, .16], 5); [s.tube('web', [e - (e - nn) / np.linalg.norm(e - nn) * 1.6, e + (r.uniform(-1.3, 1.3), 0, r.uniform(-1.4, 1.2))], .07, 4) for _ in range(5)]
            for a, b in zip(E, E[1:]): [s.tube('web', [nn + (a - nn) * t, nn + ((a - nn) * t + (b - nn) * t) / 2 * .97, nn + (b - nn) * t], .06, 4, cap=False) for t in (.45, .62, .80)]
        for x, y in ((10, -7.4), (34, 7.4), (58, -7.4)): lampost(s, x, y, 0, 6.5, 120)
        for i in range(12): car(s, 2 + i * 9 + r.uniform(-2, 2), -6.6 if i % 2 else 6.6, 0, 0, r, True)
    lit, hot, z = s.shoot((*(Rz(A) @ np.array([-10.5, 0, 0]))[:2], 10.2), 268, spp=24 if q else 180, key=2.9, sky=.24, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (300, 220), .02)))

@place
def school(q):
    # Xavier's school: the grey stone house with its square tower, the round garden, and the basketball court pulled apart in two halves with the jet coming up through it
    s = Scene(); common(s); s.mat_('stone', .66); s.mat_('stone2', .86); s.mat_('slate', .28, spec=.4); s.mat_('gl', .9, emit=1.8); s.mat_('hot', 1, emit=6); s.mat_('grass', .14, smooth=True); s.mat_('path', .40); s.mat_('hedge', .10); s.mat_('court', .40); s.mat_('line', .95); s.mat_('conc', .60); s.mat_('jet', .95, spec=.35); s.mat_('jet2', .16, spec=.12); s.mat_('shaft', .30); s.mat_('deep', .6, emit=.55); r = rnd(19); n1 = noise2(35)
    cu, cv = 0, 0; TC = 24 - 12; hole = sg.box(-14.5, -10.5, 14.5, 10.5); HO = put(hole, 0, 0, TC, .84); big = sg.box(-260, -200, 200, 260); s.poly('grass', big.difference(HO), -.4, 0)
    def ngon(k, g, z0, z1, **o): s.poly(k, g, z0, z1, **o)
    with turned(s, 0, 0, 0, TC, .84):   # the court: two halves slid out sideways, the shaft, the lift under the jet
        for o in (-1, 1):
            hx = o * (14.5 + 7.4); s.box('court', hx, 0, .15, 14.8, 21, .7); g = sg.box(-14.2, -7.6, 14.2, 7.6); L = g.difference(g.buffer(-.28)).union(sg.Point(-14.2 + 1.6, 0).buffer(6.75).difference(sg.Point(-14.2 + 1.6, 0).buffer(6.47)).intersection(g)).union(sg.box(-14.2, -2.45, -8.4, 2.45).difference(sg.box(-14.0, -2.2, -8.65, 2.2))).union(sg.Point(0, 0).buffer(1.8).difference(sg.Point(0, 0).buffer(1.55))).union(sg.box(-.13, -7.6, .13, 7.6)); half = L.intersection(sg.box(-14.6, -9, 0.13, 9)); half = sa.translate(half, -14.6, 0) if o < 0 else sa.translate(sa.scale(half, -1, 1, origin=(0, 0)), 14.6, 0); s.poly('line', half, .85, .93)
            x = o * (14.6 + 13.4); s.tube('kit', [(x + o * 1.4, 0, 0), (x + o * 1.4, 0, 3.0), (x + o * .2, 0, 3.7)], .14, 6); s.box('stone2', x, 0, 3.2, .12, 1.8, 1.2); s.tube('line', [(x - o * (.45 + .23 * math.cos(t)), .23 * math.sin(t), 3.35) for t in np.linspace(0, 6.283, 14)], .04, 4)
        for z in range(0, 6): [s.box('shaft' if z % 2 else 'conc', x, y, -(z + 1) * 3.4, w, d, 3.4) for x, y, w, d in ((0, 11, 30, 1), (0, -11, 30, 1), (15, 0, 1, 22), (-15, 0, 1, 22))]
        s.box('deep', 0, 0, -21, 29, 21, .4); ed = hole.buffer(.5, join_style=2).difference(hole); s.poly('hot', ed, .05, .3)
        for x, y in ((-9, -6), (9, -6), (-9, 6), (9, 6), (0, 0)): s.lamp(x, y, -9, 90)
        z = 10.6   # the jet, nose to the left of the picture
        with turned(s, 0, 0, z, 196, 1.12):
            H = [(13.4, 0), (10.6, .55), (7.2, 1.15), (3, 1.75), (-1.2, 2.5), (-6.6, 8.6), (-8.4, 8.9), (-8.0, 4.8), (-9.2, 3.0), (-9.6, 1.0)]; fl = H + [(x, -y) for x, y in H[::-1] if y]
            s.poly('jet', sg.Polygon(fl), -.25, .12); s.tube('jet', [(13.2, 0, .1), (11, 0, .16), (8, 0, .35), (4, 0, .5), (-2, 0, .45), (-9.4, 0, .3)], [.05, .42, .78, .95, .95, .6], 14); s.tube('jet2', [(9.6, 0, .75), (8.3, 0, 1.12), (6.4, 0, 1.22), (4.6, 0, 1.0)], [.1, .42, .46, .12], 10)
            for o in (-1, 1): s.tube('jet', [(1.6, o * 3.5, .15), (-1, o * 3.6, .2), (-6, o * 3.6, .2), (-9.4, o * 3.5, .2)], [.3, .82, .86, .62], 14); s.side('jet2', [(-4.6, .8), (-8.6, .8), (-9.8, 4.0), (-7.8, 4.0)], o * 3.6 - .12, o * 3.6 + .12, (np.array([[1, 0, 0], [0, 1, o * -.28], [0, 0, 1.]]), np.array([0, o * .4, 0]))); s.lathe('hot', [(.5, 0), (0, 0)], -9.5, o * 3.5, .2, 10); s.m['hot'].add(I1[0] * .5 + (-9.5, o * 3.5, .2), I1[1]); s.poly('line', sg.Polygon([(-1.0, o * 2.7), (-6.4, o * 8.2), (-6.9, o * 8.2), (-1.6, o * 2.7)]), .12, .18)
            for x, y in ((3, 1.6), (3, -1.6), (-6, 6), (-6, -6)): s.lathe('hot', [(0, -.5), (.45, -.5), (.45, -.3)], x, y, 0, 10)
    s.lamp(*UV(-15, -16), 24, 1500)
    TH = 24 - 14; hx, hy = UV(-6, 40)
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
        d = smin(d, cap(p, (0, 8, 9), (0, 20, 9), 8, 11), 5); d = smin(d, cap(p, (23, 15, 8), (38, 1, 5.5), 7.4, 6), 4); d = smin(d, cap(p, (38, 1, 5.5), (17, -15, 5), 6.2, 4.6), 3); d = smin(d, cap(p, (-23, 15, 8), (-41, 6, 5), 7.4, 5.8), 4); d = smin(d, cap(p, (-41, 6, 5), (-48, -20, 3.6), 5.8, 4.2), 3)
        d = smin(d, ell(p, (-49, -26, 2.6), (5, 6, 2.6)), 2.5)
        for i, (hx, hy) in enumerate(((-55, -31), (-53, -37), (-50, -39), (-46.4, -37.5), (-43.5, -30))): m = ((-49 + hx) / 2 + (0 if 0 < i < 4 else (.6 if i else -.6)), (-27 + hy) / 2, 4.4); d = smin(d, cap(p, (-49 + (i - 2) * 1.6, -28, 3), m, 1.5, 1.35), 1); d = smin(d, cap(p, m, (hx, hy, 1.6), 1.35, 1.0), .6)
        d = smin(d, ell(p, (13, -17, 4), (6, 4.6, 3.6)), 2.5); d = smin(d, cap(a, (9, 70, 5), (13, 100, 6.5), 8.6, 6.4), 5); d = smin(d, cap(a, (13, 100, 6.5), (16, 128, -3.5), 6.2, 4.4), 3); return d + .5 * np.abs(np.sin(y * .55 + .3 * np.sin(x * .3))) * (y > 34) * (y < 62)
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
        lay(s, 'suit', B); lay(s, 'plate', skin(plates, (-32, -6, 5), (32, 112, 22), 260)); lay(s, 'helm', skin(helm, (-17, -18, 0), (17, 19, 28), 190)); lay(s, 'bone', skin(skull, (-10, -14, 0), (10, 11, 25), 170))
        [s.box('deep', o * 3.7, -5.6 + C[1], C[2] - 1.2, 4.6, .3, 3.6) for o in (-1, 1)]; s.lamp(0, -30, 13, 900); s.lamp(-24, -24, 10, 420)
        for i in range(8): s.box('scrap', 0, -15 - i * .9, 0, 4.4, .95, 3.2 - i * .4)   # the steps up to the mouth
        for x0, y0, a, n in ((30, -12, 40, 5), (-26, 34, 80, 6), (30, 30, 96, 6), (-34, -2, 24, 4)):   # scaffolds and sheds built against him
            with turned(s, x0, y0, 0, a):
                [s.tube('scrap', [(i * 3.4, j * 3, 0), (i * 3.4, j * 3, 10)], .16, 5) for i in range(n) for j in (0, 1)]; [s.box('scrap', (n - 1) * 1.7, 1.5, z, (n - 1) * 3.4, 3, .25) for z in (3.2, 6.4, 9.6)]; [s.tube('scrap', [(i * 3.4, 0, z), (i * 3.4 + 3.4, 0, z + 3.2)], .11, 4) for i in range(n - 1) for z in (0, 3.2, 6.4) if r.random() < .6]; [s.box('lit' if r.random() < .5 else 'cloth', i * 3.4 + 1.7, 1.5, z + .25, 2.5, 2, 2) for i in range(n - 1) for z in (0, 3.2, 6.4) if r.random() < .45]
    def spot(u, v): x, y = UV(u, v); return x, y, float(land(np.array(x), np.array(y)))
    for u, v in ((-14, -30), (14, -34), (44, -26), (-36, -6), (58, -4), (34, -48)): x, y, z = spot(u, v); s.m['hot'].add(I1[0] * (.8, .8, 1.3) + (x, y, z + .8), I1[1]); [s.box('scrap', x + 1.6 * math.cos(t), y + 1.6 * math.sin(t), z, .7, .7, .6) for t in np.arange(0, 6.28, 1.05)]; s.lamp(x, y, z + 3.4, 210)
    for i, (u, v) in enumerate(((-6, -44), (8, -52), (24, -44), (-22, -42), (52, -36), (62, -18), (-40, -22), (70, 6), (46, -52), (-30, 12))):
        x, y, z = spot(u, v); a = r.uniform(0, 180)
        if i % 3 == 0: rig(s, x, y, z, a, 9, 1.1); s.box('scrap', x + 6.6 * math.cos(math.radians(a)), y + 6.6 * math.sin(math.radians(a)), z + .6, 3, 2.8, 2.8, a)
        elif i % 3 == 1: car(s, x, y, z + .3, a, r, True, 1.5)
        else:
            with turned(s, x, y, z, a): s.box('cloth', 0, 0, 0, 7, 5, 1.8); gable(s, 'cloth', 0, 0, 1.8, 7, 5, 2.4, .7); [s.tube('scrap', [(o * 3.9, 0, 0), (o * 3.9, 0, 5)], .12, 5) for o in (-1, 1)]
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
