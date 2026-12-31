# the places themselves: python3 places.py OUT [q] name... (q: quick and small)
import sys, time; from sat import *
P = {}; place = lambda f: P.setdefault(f.__name__, f)
def Rz(a): c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); return np.array([[c, -q, 0], [q, c, 0], [0, 0, 1.]])
arc = lambda cx, cy, r, a, b, n=24: [(cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t))) for t in np.linspace(a, b, n)]
def bez(*p, n=20): p = np.array(p, float); t = np.linspace(0, 1, n)[:, None]; return ((1 - t) ** 3 * p[0] + 3 * t * (1 - t) ** 2 * p[1] + 3 * t * t * (1 - t) * p[2] + t ** 3 * p[3]).tolist()
def loft(s, k, R, cap=True):   # closed outlines joined one to the next (each the same number of points)
    R = np.asarray(R, float); m, n = R.shape[:2]; i = (np.arange(m - 1)[:, None] * n + np.arange(n)); j = np.roll(np.arange(m * n).reshape(m, n), -1, 1)[:-1]; s.m[k].add(R.reshape(-1, 3), np.concatenate([np.stack([i, j, j + n], 2).reshape(-1, 3), np.stack([i, j + n, i + n], 2).reshape(-1, 3)]))
    if cap: [s.m[k].add(np.vstack([R[e], R[e].mean(0)]), [[a, (a + 1) % n, n] for a in range(n)]) for e in (0, -1)]

MET = {'1090825'}   # not built yet when this was filmed
def tower(s, at=(0, 0), turn=0, k=1.):
    # Avengers Tower as the films have it: a tall fin, a glass house against it, a deck that sweeps out to a round pad, and the windowed body under its curve
    M = (Rz(turn) * k, np.array([at[0], at[1], 0.])); s.mat_('steel', .62, spec=.3); s.mat_('dark', .20, spec=.2); R, E = windows(77, .30, .5, .07, .20, .40, .60, (.25, .9)); s.mat_('body', tex=R, etex=E); s.mat_('glass', .10, spec=.08, emit=.42); s.mat_('neon', .9, emit=3.2); s.mat_('pad', .75)
    under = bez((44, 189), (18, 187), (4, 172), (-2, 128)) + bez((-2, 128), (-6, 90), (-8, 40), (-9, 0))[1:]
    s.side('steel', [(-34, 0), (-30, 120), (-25, 196), (44, 196)] + under, -19, 19, M)   # the shell and its deck
    for i in range(13): y = -18 + i * 3; s.side('dark', [(-34.5, 0), (-30.5, 120), (-25.6, 194), (-24.8, 194), (-29.7, 120), (-33.7, 0)], y - .5, y + .5, M)
    for y0 in (-19.5, 19.1): [s.side('dark', [(x - .5, 4), (x + 1.2, 184), (x + 2.2, 184), (x + .5, 4)], y0, y0 + .4, M) for x in np.arange(-31, -9, 3.1)]
    s.side('steel', [(-27, 190), (-22, 258), (-12, 262), (-7, 236), (-3, 222), (-3, 190)], -13, 13, M)   # the fin
    s.side('glass', [(-6, 197), (25, 197), (27, 213), (-6, 216)], -14, 14, M); s.side('steel', [(-6, 213), (27.5, 212), (29, 216), (6, 219), (-1, 224), (-8, 240), (-10, 240), (-8, 219)], -15, 15, M); s.side('dark', [(-7.2, 239), (-.2, 224.8), (6.5, 220), (5, 219), (-1.5, 223.6), (-8.6, 238)], -11, 11, M)
    for i in range(6): y = -10 + i * 4; s.side('steel', [(-7, 240), (0, 225.3), (6.8, 220.5), (6.6, 219.9), (-.4, 224.6), (-7.6, 239)], y - .35, y + .35, M)
    for i in range(10): x = -4 + i * 3.2; s.side('steel', [(x, 197), (x + .5, 197), (x + .5, 213), (x, 213)], -14.4, -13.9, M)
    V = lambda v: np.asarray(v, float) @ M[0].T + M[1]
    a = np.linspace(-90, 90, 40); r = 19.; c = [(44 + r * math.cos(math.radians(t)) * 1.05, r * math.sin(math.radians(t))) for t in a]; g = sg.Polygon([(-20, -19)] + c + [(-20, 19)]); tmp = lambda key, G, z0, z1: s.poly(key, sa.translate(sa.rotate(sa.scale(G, k, k, origin=(0, 0)), turn, origin=(0, 0)), *at), z0 * k, z1 * k)
    tmp('steel', g, 189, 196.4); tmp('dark', g.buffer(-1.2).difference(sg.box(-30, -30, 26, 30)), 196.4, 196.6); C = sg.Point(44, 0); tmp('pad', C.buffer(14.5, 48).difference(C.buffer(12.6, 48)), 196.6, 196.9); tmp('pad', C.buffer(8, 48).difference(C.buffer(6.8, 48)), 196.6, 196.9); [tmp('pad', sa.rotate(sg.box(52.4, -.8, 56, .8), q, origin=(44, 0)), 196.6, 196.9) for q in (0, 90, 180, 270)]
    tmp('neon', g.buffer(.5).difference(g.buffer(.02)).difference(sg.box(-40, -40, -4, 40)), 190.2, 191.2)
    tmp('body', sg.box(-9, -16, 40, 16), 0, 1); B = [(-9, 0), (-3, 125), (5, 160), (10, 172), (15, 160), (39, 0)]   # the body: windows on its slope
    for sy in (-16.5, 16.5): n = len(B); p = np.array(B, float); i = ec.triangulate_float64(p, np.array([n], np.uint32)).reshape(-1, 3); s.m['body'].add(V(np.c_[p[:, 0], np.full(n, sy), p[:, 1]]), i, np.c_[p[:, 0] / 2.1, p[:, 1] / 3.5] / 32.)
    for (x0, z0), (x1, z1) in (((15, 160), (39, 0)),): s.m['body'].quad(*V([(x0, -16.5, z0), (x0, 16.5, z0), (x1, 16.5, z1), (x1, -16.5, z1)]), np.array([(0, 0), (15, 0), (15, 46), (0, 46)]) / 32.)
    s.tube('steel', V([(14, 0, 186), (19, 0, 150), (42, 0, 0)]), 5.2 * k, 16)   # the glass lift up the slope
    for z in range(8, 180, 8): x = np.interp(z, [0, 150, 186], [42, 19, 14]); s.tube('dark', V([(x + .1, 0, z), (x - .1, 0, z + .9)]), 5.5 * k, 16)
    # the A in its ring, on the fin's face
    G = sa.scale(mark('avengers0'), 19, 19, origin=(0, 0))
    for y, w in ((-13.7, 1), (13.7, -1)):
        for q in getattr(G, 'geoms', [G]): rr = [np.array(o.coords)[:-1] for o in [q.exterior, *q.interiors]]; e = np.cumsum([len(o) for o in rr]).astype(np.uint32); p = np.concatenate(rr).astype(np.float64); i = ec.triangulate_float64(p, e).reshape(-1, 3); s.m['neon'].add(V(np.c_[-16.5 + w * p[:, 0], np.full(len(p), y), 226 + p[:, 1]]), np.vstack([i, i[:, ::-1]]))
    return V

@place
def avengers(q):
    s = Scene(); turn = 29 + 24   # it stands where the MetLife building does
    city(s, 'midtown', 40.7534, -73.9767, turn, MET, 1150, lit=1.2); s.m['street'].quad((-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)); g = sg.Polygon([(-52, -20), (-26, -30), (26, -30), (52, -20), (52, 20), (26, 30), (-26, 30), (-52, 20)]); s.poly('roof', sa.rotate(g, turn - 29, origin=(0, 0)), 0, 62, wall='wall0'); tower(s, (0, 0), -14)
    lit, hot, z = s.shoot((6, -14, 204), 860, spp=24 if q else 128, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.5, .8, (900, 1100), .02)))

def sanctum(s, W0=25., D0=17., H0=15.5):
    # 177A Bleecker Street: brick with stone corners, columns and bands, a green mansard roof with arched dormers, and the great round window leaning back with the roof. Its front looks down the picture (-y)
    s.mat_('brick', .24); s.mat_('stone', .66); s.mat_('slate', .34, spec=.35); s.mat_('pane', .05, spec=.08); s.mat_('gold', .95, emit=1.5); s.mat_('lit', .5, emit=.75); s.mat_('iron', .05); w, d = W0 / 2, D0 / 2
    s.box('brick', 0, 0, 0, W0, D0, H0); [s.box('stone', 0, 0, z, W0 + e, D0 + e, t) for z, t, e in ((0, .9, .7), (4.9, .5, .7), (5.4, .25, 1.1), (9.9, .4, .6), (H0 - .9, .5, .8), (H0 - .4, .6, 1.8))]
    for sx in (-1, 1):
        for sy in (-1, 1): s.box('stone', sx * (w - .5), sy * (d - .5), 0, 1.7, 1.7, H0)
    for x in (-7.2, -2.7, 2.7, 7.2): s.box('stone', x, -d - .15, 5.4, .75, .7, H0 - 6)
    for j, z in enumerate((1.2, 6.2, 10.6)):
        for i, x in enumerate((-9.6, -5, 0, 5, 9.6)):
            if j == 0 and i == 2: s.box('stone', x, -d - .5, 0, 3.6, 1.4, 4.7); s.box('lit', x, -d - 1.21, .9, 1.7, .06, 3.); s.box('stone', x, -d - 1.6, 0, 3.4, 2.4, .8); continue
            hh = 3. if j < 2 else 3.2; s.box('stone', x, -d - .12, z - .3, 2.2, .5, hh + .8); s.box('lit' if (i + j * 2) % 3 == 1 else 'pane', x, -d - .39, z, 1.35, .06, hh); s.box('stone', x, -d - .42, z + hh * .55, 1.35, .08, .1); s.box('stone', x, -d - .42, z, .1, .08, hh); s.box('stone', x, -d - .45, z + hh + .3, 2.6, .7, .3)
        for y in (-5, 0, 5):
            for sx in (-1, 1): s.box('stone', sx * (w + .1), y, z - .3, .5, 2.1, 3.7); s.box('lit' if (y == 0 and j) else 'pane', sx * (w + .37), y, z, .06, 1.3, 3.)
    T = 7.4; k = 2.9; a, b = [(-w, -d), (w, -d), (w, d), (-w, d)], [(-w + k, -d + k), (w - k, -d + k), (w - k, d - k), (-w + k, d - k)]; z0, z1 = H0 + .2, H0 + .2 + T   # the mansard
    for i in range(4): p, q = a[i], a[(i + 1) % 4]; r, t = b[(i + 1) % 4], b[i]; s.m['slate'].quad((*p, z0), (*q, z0), (*r, z1), (*t, z1)); [s.tube('slate', [(p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f, z0), (t[0] + (r[0] - t[0]) * f, t[1] + (r[1] - t[1]) * f, z1)], .10, 5) for f in np.linspace(0, 1, 15 if i % 2 == 0 else 10)]
    s.box('roof', 0, 0, z1 - .1, W0 - 2 * k, D0 - 2 * k, .3); g = sg.box(-w + k, -d + k, w - k, d - k); s.poly('stone', g.buffer(.25).difference(g.buffer(-.35)), z1, z1 + .7)
    for x in np.arange(-w + k, w - k + .1, .8): s.box('iron', x, -d + k, z1 + .7, .10, .10, .75)
    s.box('kit', -4, 2, z1 + .2, 3.4, 3, 2.6); s.box('roof2', 4.5, 1.5, z1 + .2, 5, 4, .9)
    for sx in (-1, 1): s.box('brick', sx * (w - 1.2), -1, H0, 1.9, 3.4, T + 4); s.box('stone', sx * (w - 1.2), -1, H0 + T + 4, 2.4, 3.9, .5); [s.tube('kit', [(sx * (w - 1.2), -1 + o, H0 + T + 4.4), (sx * (w - 1.2), -1 + o, H0 + T + 5.6)], .33, 10) for o in (-1, 0, 1)]
    for x in (-9.3, -5.9, 5.9, 9.3):   # the dormers
        y = -d + .55; s.side('stone', [(x - 1.25, z0 + .3), (x + 1.25, z0 + .3), (x + 1.25, z0 + 3.4)] + [(x + 1.25 * math.cos(t), z0 + 3.4 + .85 * math.sin(t)) for t in np.linspace(.2, math.pi - .2, 10)] + [(x - 1.25, z0 + 3.4)], y, y + 3.2); s.side('slate', [(x + 1.6 * math.cos(t), z0 + 3.45 + 1.15 * math.sin(t)) for t in np.linspace(0, math.pi, 12)] + [(x + 1.25 * math.cos(t), z0 + 3.45 + .8 * math.sin(t)) for t in np.linspace(math.pi, 0, 12)], y - .4, y + 3.); s.box('lit' if abs(x) < 7 else 'pane', x, y - .03, z0 + .6, 1.5, .06, 2.7); s.box('stone', x, y - .07, z0 + .6, .12, .1, 2.7); s.box('stone', x, y - .07, z0 + 2., 1.5, .1, .1)
        for o in np.arange(-1.3, 1.31, .26): s.box('iron', x + o, -d + .12, z0, .06, .06, 1.1)
        s.box('iron', x, -d + .12, z0 + 1.1, 2.7, .1, .08)
    # the window: it lies on the slope, a deep round frame and the seal's own lines, light behind them
    th = math.atan2(T, k); R = 3.35; up = np.array([0, math.cos(th), math.sin(th)]); out = np.array([0, -math.sin(th), math.cos(th)]); C = np.array([0, -d + k * .5, z0 + T * .53]) + out * .25; A = np.stack([[1, 0, 0], up, out], 1); put = lambda v: np.asarray(v, float) @ A.T + C
    def slab(key, G, h0, h1):
        for q in getattr(G, 'geoms', [G]):
            if q.geom_type != 'Polygon' or q.area < .002: continue
            n0 = len(s.m[key].v); s.poly(key, q, h0, h1); s.m[key].v[n0:] = [put(v).astype(np.float32) for v in s.m[key].v[n0:]]
    O = sg.Point(0, 0); slab('stone', O.buffer(R + .75, 64).difference(O.buffer(R + .02, 64)), -.6, .85); slab('stone', O.buffer(R + 1.0, 64).difference(O.buffer(R + .5, 64)), -.6, .45); slab('gold', O.buffer(R + .1, 64), 0, .1)
    slab('stone', sa.scale(mark('agamotto2'), 2 * R + .2, 2 * R + .2, origin=(0, 0)).buffer(.02), .1, .55)
    return C, A, z1

@place
def strange(q):
    s = Scene(); W0, D0 = 25., 17.; city(s, 'village', 40.7289 + 13.8 / 110950, -74.0009 + 31.2 / 84350, 31.2, (), 330, lit=.7, detail=1, seed=3, floor=(3.2, 3.3), clear=sg.box(-W0 / 2 - .4, -D0 / 2 - 1, W0 / 2 + 3, D0 / 2 + 8)); s.m['street'].quad((-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)); C, A, z1 = sanctum(s, W0, D0); common(s); r = rnd(5)
    for i in range(26): x = -120 + i * 9.4 + r.uniform(-1, 1); car(s, x, -D0 / 2 - (5.2 if i % 2 else 15.4), 0, 0, r); (i % 2 or abs(x) < 16) or tree(s, 'leaf', x + 4, -D0 / 2 - 2.6, 0, 2.6, 8, r)
    for i in range(9): x = -110 + i * 27; s.tube('iron', [(x, -D0 / 2 - 3.4, 0), (x, -D0 / 2 - 3.4, 6)], .09, 5); s.m['neon'].add(I1[0] * .28 + (x, -D0 / 2 - 3.4, 6.1), I1[1]); s.lamp(x, -D0 / 2 - 4.2, 5.8, 60)
    lit, hot, z = s.shoot(C, 225, spp=24 if q else 160, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.3, .7, (260, 260), .02)))

def amoeba(*c, r=6): g = so.unary_union([sg.Point(x, y).buffer(a, 48) for x, y, a in c]); return g.buffer(r, 24).buffer(-2 * r, 24).buffer(r, 24)
@place
def ironman(q):
    # the house at Malibu: round roofs stacked on the edge of a cliff, a drive that curls up to them, the pad, the pool, the sea
    s = Scene(); common(s); s.mat_('conc', .74, smooth=False); s.mat_('conc2', .58); s.mat_('land', .30, smooth=True); s.mat_('rock', .30); s.mat_('sea', .17, spec=.22, smooth=True); s.mat_('lit', .5, emit=1.15); s.mat_('pool', .3, emit=.45); s.mat_('drive', .40); r = rnd(8); n1, n2, n3 = noise2(3), noise2(9), noise2(12, 6)
    edge = lambda x, y: 41 - .055 * (y + 12) ** 2 / (1 + abs(y + 12) * .02) + 7 * n1(x * .03, y * .05) + 2.2 * n2(x * .1, y * .13); fr = lambda x: -46 - 6 * n1(x * .04 + 3, 1)
    def land(x, y): d = np.minimum(edge(x, y) - x, (y - fr(x)) * 1.15); t = np.clip(d / 34, -1, 1); top = .8 * n1(x * .05, y * .05) + 4 * np.clip((y - 40) / 60, 0, 1) - 1.6; cl = -52 * np.clip(-d / 30, 0, 1.4) ** .8 + (3.4 * n2(x * .10, y * .10) + 2.6 * n3(x * .16, y * .19)) * np.clip(-d / 9, 0, 1); return np.where(d > 0, top - 2.2 * np.exp(-d / 3.) , -3.8 + cl + top * np.exp(np.minimum(d, 0) / 4)) - 9 * np.exp(-((x + 2) / 19) ** 4 - ((y + 31) / 10) ** 4)
    s.ground('land', land, -260, 150, -170, 260, 760, 800); s.ground('sea', lambda x, y: -44 + .50 * n2(x * .16, y * .22) + .24 * n3(x * .5, y * .6), -300, 900, -400, 1300, 700, 900)
    s.mat_('foam', .9); s.ground('foam', lambda x, y: np.where(np.abs(land(x, y) + 44.2) < 1.5 + 1.3 * n3(x * .3, y * .3), -43.0, -70), 0, 130, -140, 200, 620, 900)
    hole = lambda g, *c: g.difference(so.unary_union([sg.Point(x, y).buffer(a, 40) for x, y, a in c]))
    def roof(g, z, t=1.1, lip=.35): s.poly('conc', g, z, z + t); s.poly('conc2', g.buffer(-.2).difference(g.buffer(-.8)), z + t, z + t + lip)
    def glass(g, z, h): s.poly('lit', g, z, z + h, wall='lit'); [s.box('conc2', x, y, z, .3, .3, h) for x, y in (g.exterior.interpolate(t, normalized=True).coords[0] for t in np.linspace(0, 1, int(g.length / 3.2), False))]
    A = amoeba((-19, -2, 12), (-4, 0, 11), (12, 6, 12), (22, 8, 8)); roof(hole(A, (-17, -4, 3.4), (18, 8, 2.2)), 8.2); glass(A.buffer(-3.2), 4.6, 3.6); s.poly('conc', A.buffer(-1.4), 3.4, 4.6); s.poly('conc2', A.buffer(-2.8), -4, 3.4)
    T = sg.Point(1, 14).buffer(15, 64); roof(hole(T, (1, 14, 2.9)), 13.2, 1.2); glass(T.buffer(-4), 9.3, 3.9); [s.box('conc', 1 + 1.45 * u, 14, 14.4, .35, 5.8, .25, 0) for u in (-1, 0, 1)]
    B = amoeba((8, -11, 12), (-4, -10, 8)); roof(hole(B, (6, -9, 3.2)), 5.0); glass(B.buffer(-2.6), 1.6, 3.4); s.poly('conc', B.buffer(-.8), .4, 1.6)
    cx, cy = 31, -9; s.lathe('conc', [(0, 4.4), (11.2, 4.4), (15.2, 5.3), (15.4, 5.9), (12, 7.0), (5, 8.2), (2.6, 8.5), (2.6, 9.0), (0, 9.1)], cx, cy, 0, 72); [s.tube('conc2', [(cx + 2.8 * math.cos(a), cy + 2.8 * math.sin(a), 8.52), (cx + 15 * math.cos(a), cy + 15 * math.sin(a), 6.0)], .10, 4) for a in np.linspace(0, 6.283, 18, False)]; glass(sg.Point(cx, cy).buffer(10.8, 48), .8, 3.6); s.lathe('conc', [(0, -.6), (11.5, -.6), (13.2, .1), (13.2, .8), (0, .8)], cx, cy, 0, 72)
    for a in (-100, -70, -40, -10, 20): c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); s.tube('conc2', [(cx + 10 * c, cy + 10 * w, -.4), (cx + 5 * c, cy + 5 * w, -26)], .85, 8)
    D = amoeba((-14, -30, 8), (0, -31, 9), (12, -27, 6)); s.poly('conc2', D, -9, -1.6); s.poly('conc', D.difference(D.buffer(-.5)), -1.6, -.5); PL = amoeba((-6, -33, 4.6), (4, -32, 5.2), r=2); s.poly('pool', PL, -1.6, -1.45); s.poly('conc', PL.buffer(.6).difference(PL), -1.6, -1.2); [s.box('conc', -17 + i * 2.6, -26.5, -1.6, .8, 2.1, .45, 8) for i in range(5)]
    pad = (-78, 20); rd = bez((-22, 8), (-44, 20), (-46, -14), (-62, -8), n=30) + bez((-62, -8), (-84, 0), (-60, 24), (-66, 26), n=20)[1:]; L = sg.LineString(rd); s.poly('drive', L.buffer(3.4), -1, .6); s.poly('conc', L.buffer(3.9, cap_style=2).difference(L.buffer(3.4, cap_style=2)), -1, 1.9); s.poly('drive', sg.LineString([(-60, -8), (-110, -16), (-200, -10)]).buffer(3.2), -2, .3)
    C = sg.Point(*pad); s.poly('conc', C.buffer(14, 48).difference(C.buffer(12.9, 48)), -1, 5.4); s.poly('drive', C.buffer(12.9, 48), -1, 3.4); s.poly('conc', C.buffer(9.4, 48).difference(C.buffer(8.8, 48)), 3.4, 3.46); [s.box('conc', pad[0] + x, pad[1] + y, 3.4, w, d, .07) for x, y, w, d in ((-2.6, 0, .9, 7), (2.6, 0, .9, 7), (0, 0, 5, .9))]
    hs = so.unary_union([A, T, B, D, sg.Point(cx, cy).buffer(17), L.buffer(6), C.buffer(17)])
    for i in range(330):
        x, y = r.uniform(-190, 34), r.uniform(-60, 130)
        if hs.distance(sg.Point(x, y)) < 1.5 or edge(x, y) - x < 6 or y - fr(x) < 5 or (y < 12 and r.random() < .4): continue
        z = float(land(np.array(x), np.array(y))); palm(s, 'leaf2', x, y, z, r.uniform(8, 12), r) if r.random() < .25 else tree(s, 'leaf' if r.random() < .7 else 'leaf2', x, y, z, r.uniform(2, 4.6), r.uniform(6, 13), r)
    for i in range(1500):
        x, y = r.uniform(-150, 70), r.uniform(-110, 60)
        if hs.distance(sg.Point(x, y)) < 1.2: continue
        z = float(land(np.array(x), np.array(y)))
        if z > -40: v = I1[0] * r.uniform(.35, 1.25) * (1, 1, .7); s.m['leaf'].add(v * (1 + .35 * r.random((len(v), 1))) + (x, y, z), I1[1])
    for x, y in ((-31, -14), (-26, -20), (17, -22), (22, 24), (-8, -22), (-36, 18)): palm(s, 'leaf2', x, y, 0, 9.5, r)
    lit, hot, z = s.shoot((12, -4, 8), 440, spp=24 if q else 160, sun=(.50, -.66, .56), scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.25, .8, (520, 700), .03)))

@place
def thor(q):
    # the hammer's crater in New Mexico, the way S.H.I.E.L.D. fenced it in: white tunnels winding to an open box around it, cranes with lights, trailers, a fence
    s = Scene(); common(s); s.mat_('land', .22, smooth=True); s.mat_('dirt', .36, smooth=True); s.mat_('skin', .8, emit=.30); s.mat_('rib', .5, emit=.06); s.mat_('stone', .66); s.mat_('hot', 1, emit=6); s.mat_('lit', .5, emit=.9); r = rnd(2); n1, n2 = noise2(21), noise2(22, 6); PADP = [(-74, -34), (-46, 40), (12, 58), (74, 36), (70, -40), (8, -56)]; PD = sg.Polygon(PADP)
    dist = lambda x, y: np.hypot(x / 78, (y - 0) / 60); land = lambda x, y: (lambda d: np.where(d < 1, 0, 1) * np.clip(d - 1, 0, 1.6) ** 1.3 * (5 + 9 * n1(x * .012, y * .012)) + .5 * n2(x * .09, y * .09) * np.clip(d * 1.4 - .6, .12, 1))(dist(x, y)); s.ground('land', land, -520, 520, -360, 900, 620, 760)
    s.ground('dirt', lambda x, y: .32 + .16 * n2(x * .2, y * .2) + 1.5 * np.exp(-((np.hypot(x, y) - 17) / 3.4) ** 2) - 1.2 * np.exp(-(np.hypot(x, y) / 13) ** 2) - np.where(dist(x, y) > .97, 3, 0), -80, 80, -62, 62, 420, 330)
    def tunnel(P, R=2.4):
        P = np.array(P, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]; t = np.linspace(0, L[-1], int(L[-1] / .7)); Q = np.c_[np.interp(t, L, P[:, 0]), np.interp(t, L, P[:, 1]), np.full(len(t), 1.7)]; s.tube('skin', Q, R, 18); [s.tube('rib', Q[i:i + 2], R + .12, 18, cap=False) for i in range(0, len(Q) - 1, 3)]
    c = 7.6; tunnel([(-52, -14)] + bez((-50, -16), (-38, -26), (-24, -20), (-24, -8), n=26) + bez((-24, -8), (-24, 6), (-16, 12), (-c, 5), n=22)[1:]); tunnel([(c, 5), (44, 11)]); tunnel([(c, -5)] + bez((c, -5), (14, -5), (14, -18), (24, -17), n=16)[1:] + bez((24, -17), (33, -16), (34, -4), (24, -1), n=20)[1:]); s.box('carB', 48, 11.4, 0, 8, 5, 4.4, 8); s.box('carB', -55, -12.5, 0, 9, 6, 4.4, -30)
    for i, z in enumerate((0, 3.4, 6.8, 10.2)):   # the box round it: poles, sheeting, open to the sky
        for a in (-c, c): s.tube('kit', [(-c, a, z), (c, a, z)], .16, 6); s.tube('kit', [(a, -c, z), (a, c, z)], .16, 6)
    for x in np.linspace(-c, c, 6):
        for a in (-c, c): s.tube('kit', [(x, a, 0), (x, a, 10.6)], .15, 6); s.tube('kit', [(a, x, 0), (a, x, 10.6)], .15, 6)
    for a in (-c, c): s.box('skin', 0, a, .3, c * 2, .08, 9.6); s.box('skin', a, 0, .3, .08, c * 2, 9.6)
    s.poly('kit', sg.box(-c - 1.3, -c - 1.3, c + 1.3, c + 1.3).difference(sg.box(-c, -c, c, c)), 10.2, 10.45); s.lathe('stone', [(3.6, .1), (2.2, .8), (.8, 1.5), (0, 1.6)], 0, 0, 0, 14)
    K = 2.1; HM = (Rz(-30) * K, np.array([0, 0, 1.2])); s.side('carA', [(-1.15, .25), (-.95, 0), (.95, 0), (1.15, .25), (1.15, 1.05), (.95, 1.3), (-.95, 1.3), (-1.15, 1.05)], -.62, .62, HM); s.tube('hot', [(0, 0, 1.2 + K * 1.3), (0, 0, 1.2 + K * 3.1)], .26 * K, 10)   # and the hammer
    s.lamp(0, 0, 9, 150)
    for x, y, tx, ty, h in ((-34, -30, -20, -14, 30), (-40, 14, -26, 6, 33), (-14, 36, -8, 20, 34), (30, 34, 22, 20, 33), (46, -22, 34, -12, 32), (8, -40, 6, -24, 28)):   # cranes
        s.box('carB', x, y, 0, 6, 2.8, 2.2, math.degrees(math.atan2(ty - y, tx - x))); a, b = np.array([x, y, 2.2]), np.array([tx, ty, h]); s.tube('iron', [a, a * .45 + b * .55 + (0, 0, 1.2)], .34, 6); s.tube('iron', [a * .45 + b * .55 + (0, 0, 1.2), b], .22, 6); s.box('kit', tx, ty, h - .4, 2.6, 1., .9, 20); s.m['hot'].add(I1[0] * .55 + (tx, ty, h - .7), I1[1]); s.spot((tx, ty, h - 1.6), (tx * .4, ty * .4, 0), 1500, 52)
    F = sg.Polygon(PADP).buffer(3); n = 64
    for i in range(n): a, b = [F.exterior.interpolate((i + o) / n, normalized=True).coords[0] for o in (0, 1)]; s.tube('kit', [(*a, 0), (*a, 3.4)], .12, 5); s.tube('kit', [(*a, 3.3), (*b, 3.3)], .07, 4); s.tube('kit', [(*a, 1.8), (*b, 1.8)], .05, 4); (i % 4) or (s.m['hot'].add(I1[0] * .34 + (*a, 3.9), I1[1]), s.lamp(a[0] * .97, a[1] * .97, 4.6, 90))
    for i in range(9): rig(s, -98 - (i % 3) * 5 + i * 2.2, -40 + (i // 3) * 13 - (i % 3) * 4.2, float(land(np.array(-98.), np.array(-36.))), 14, 11)
    for x, y, a in ((-40, -2, 80), (-36, 2, 84), (-44, 3, 78), (-34, 26, 40), (24, 24, 12), (30, 27, 12), (40, 24, 70), (56, -14, 95), (18, -34, 170), (-22, -38, 15), (-26, 40, 10)): rig(s, x, y, .3, a, 7.5)
    for i in range(70): a, d = r.uniform(0, 6.28), r.uniform(14, 50); x, y = d * math.cos(a) * 1.2, d * math.sin(a) * .9; s.box('carB', x, y, .3, .55, .4, 1.35, r.uniform(0, 90)); s.m['carB'].add(I1[0] * .16 + (x, y, 1.85), I1[1])
    for x, y, a in ((-20, 28, 20), (-6, 44, 190), (20, 44, 160), (52, 26, 70), (58, 4, 95), (54, -28, 120), (28, -40, 10), (-10, -44, 175), (-30, -40, 30), (-58, -26, 60), (-52, 6, 80)): car(s, x, y, .4, a, r, True)
    lit, hot, z = s.shoot((0, 0, 5), 450, spp=24 if q else 200, key=1.7, sky=.20, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.5, .75, (560, 520), .02)))

def flatmark(s, k, name, size, z, at, turn, up=.12): s.poly(k, sa.translate(sa.rotate(sa.scale(mark(name), size, size, origin=(0, 0)), turn, origin=(0, 0)), *at), z, z + up)
def storm(s, seed, z=0., amp=1., n=1000, x=(-700, 700), y=(-420, 1000), foam=.62, sc=1.):   # a rough sea, white on its crests
    n2, n3, n4 = noise2(seed, 6), noise2(seed + 1, 6), noise2(seed + 2, 7); f = lambda X, Y: z + amp * (4.2 * n2(X * .016 / sc, Y * .034 / sc) + 2.2 * n3(X * .045 / sc, Y * .11 / sc) + .6 * n4(X * .15 / sc, Y * .3 / sc)); s.ground('sea', f, *x, *y, n, n); s.ground('foam', lambda X, Y: f(X, Y) + .5 * amp * np.tanh(5 * ((f(X, Y) - z) / (5.2 * amp) + .50 * n4(X * .06 / sc, Y * .30 / sc) - .18 * np.abs(n3(X * .5 / sc, Y * 1.1 / sc)) - foam)), *x, *y, n, n); return f
def at3(o, d, v): d = np.array(d, float); d /= np.linalg.norm(d); return o + d * v

@place
def raft(q):
    # the Raft, just up out of the storm: a great drum, water pouring from its ports, the doors in its roof standing open
    s = Scene(); common(s); s.mat_('hull', .30, spec=.30, smooth=False); s.mat_('deck', .22, spec=.35); s.mat_('groove', .05); s.mat_('stone', .85); s.mat_('sea', .20, spec=.22, smooth=True); s.mat_('foam', .70, smooth=True); s.mat_('jet', .8, emit=.42); s.mat_('port', 1, emit=3.4); s.mat_('hot', 1, emit=5); r = rnd(6); R = 96.; storm(s, 41, -2, 1.15)
    s.lathe('hull', [(R - 1, -30), (R, 6), (R + .6, 7), (R + .6, 20), (R, 21), (R + .8, 34), (R - .4, 42), (R - 3.4, 47.4), (R - 7.6, 49.2), (R - 10, 48.4), (R - 10.6, 44)], n=180); s.lathe('deck', [(R - 10.6, 44), (26, 45.5)][::-1][::-1], n=180); s.lathe('hull', [(26, 45.5), (26, 46.6), (24, 46.6), (24, 12)], n=96); s.lathe('groove', [(24, 12), (0, 12)], n=48)
    for a in np.arange(0, 360, 20.): c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); s.tube('groove', [(c * (R + .7), w * (R + .7), 8), (c * (R + .9), w * (R + .9), 34), (c * (R - 3.2), w * (R - 3.2), 47.6), (c * (R - 7.6), w * (R - 7.6), 49.3)], .30, 5)
    ringat = lambda a0, a1, r0, r1, z, k, h=.2: s.poly(k, sg.Polygon([(r1 * math.cos(math.radians(t)), r1 * math.sin(math.radians(t))) for t in np.linspace(a0, a1, 30)] + [(r0 * math.cos(math.radians(t)), r0 * math.sin(math.radians(t))) for t in np.linspace(a1, a0, 30)]), z, z + h)
    for rr in (38, 54, 70): [ringat(a + 3, a + 57, rr, rr + .7, 45.7, 'groove') for a in range(0, 360, 60)]
    for a in range(15, 375, 30): c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); s.box('groove', c * 57, w * 57, 45.4, 52, .8, .5, a); s.box('hull', c * (44 + a % 4 * 6), w * (44 + a % 4 * 6), 45.2, 9, 5, 1.5, a); s.box('kit', c * 64, w * 64, 45.2, 4, 7, 1.2, a + 20)
    for i in range(110): a, d = r.uniform(0, 6.283), r.uniform(30, 82); s.box('hull' if r.random() < .6 else 'kit', d * math.cos(a), d * math.sin(a), 45, r.uniform(.8, 3), r.uniform(.8, 3), r.uniform(.4, 1.6), math.degrees(a)); (i % 5) or s.m['port'].add(I1[0] * .34 + (d * math.cos(a), d * math.sin(a), 46.6), I1[1])
    for i in range(10): a = i * 36 + 12; c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); s.lathe('hot', [(1.5, 0), (1.3, .7), (0, .9)], c * (R - 14), w * (R - 14), 44.8, 14); s.lamp(c * (R - 17), w * (R - 17), 51, 420)
    for sg_ in (-1, 1):   # the two doors, ribbed, leaning back off the shaft
        M = (Rz(0) @ np.array([[math.cos(math.radians(62)) * sg_, 0, math.sin(math.radians(62)) * -sg_ * -1], [0, 1, 0], [math.sin(math.radians(62)), 0, -math.cos(math.radians(62)) * -1]]), np.array([sg_ * 25., 0, 46.]))
        L = 31.; U = np.array([sg_ * math.cos(math.radians(58)), 0, math.sin(math.radians(58))]); N = np.array([-sg_ * math.sin(math.radians(58)), 0, math.cos(math.radians(58))]) * 1.; o = np.array([sg_ * 24., 0, 46.4]); pt = lambda u, y, n: o + U * u + np.array([0, 1., 0]) * y + N * n; hw = lambda u: 22 - 9 * (u / L) ** 1.6
        us = np.linspace(0, L, 12); V0 = [pt(u, -hw(u), 0) for u in us] + [pt(u, hw(u), 0) for u in us]; V1 = [pt(u, -hw(u), 2.4) for u in us] + [pt(u, hw(u), 2.4) for u in us]; n = len(us); F = [(i, i + 1, i + n + 1) for i in range(n - 1)] + [(i, i + n + 1, i + n) for i in range(n - 1)]; s.m['kit'].add(V0 + V1, F + [tuple(2 * n + q for q in f) for f in F] + [t for i in range(n - 1) for t in ((i, i + 1, 2 * n + i + 1), (i, 2 * n + i + 1, 2 * n + i), (n + i, n + i + 1, 3 * n + i + 1), (n + i, 3 * n + i + 1, 3 * n + i))] + [(n - 1, 2 * n - 1, 4 * n - 1), (n - 1, 4 * n - 1, 3 * n - 1)])
        for y in np.arange(-15, 15.1, 5): s.tube('stone', [pt(.4, y, -.5), pt(L - .6 - (abs(y) > 12) * 4, y, -.5)], .75, 6); s.tube('stone', [pt(.4, y, 3), pt(L - .6 - (abs(y) > 12) * 4, y, 3)], .9, 6)
    s.lamp(0, 0, 30, 5200); [s.box('port', x, y, 12.2, 2.4, 1.2, .3) for x in (-12, 0, 12) for y in (-10, 10)]; s.box('kit', 0, 2, 12, 11, 16, 5)
    n3 = noise2(77, 6)
    for i in range(18):   # the ports and what pours from them
        a = i * 20 + 10; c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); s.box('port', c * (R + .9), w * (R + .9), 18, 1, 6, 2.4, a); s.box('hull', c * (R + 1.4), w * (R + 1.4), 20.6, 2.4, 7.4, .8, a)
        for o in (-1.6, 1.6, 0): t = np.linspace(0, 1, 7); s.tube('jet', np.c_[(R + 1.3 + 5 * t) * c - (o + r.normal(0, .3)) * w, (R + 1.3 + 5 * t) * w + (o + r.normal(0, .3)) * c, 18.6 - 19 * t ** 1.7], np.linspace(.5, 1.5, 7), 6, cap=False)
    s.ground('foam', lambda x, y: (lambda d: -5.5 + 8.5 * np.exp(-((d - R - 3) / 8) ** 2) * (.80 + .22 * n3(x * .22, y * .22) + .25 * n3(x * .7, y * .7)) + np.where(d < R - 6, -30, 0))(np.hypot(x, y)), -150, 150, -150, 150, 700)
    for a in (198, 292, 8): c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); g = sa.rotate(sg.Polygon([(R - 4, -11), (R + 34, -7), (R + 44, -1), (R + 44, 2), (R + 30, 6), (R - 4, 9)]), a, origin=(0, 0)); s.poly('hull', g, -1, 3.2); s.poly('deck', g.buffer(-1.6), 3.2, 3.8)
    lit, hot, z = s.shoot((0, 0, 50), 1130, spp=24 if q else 200, key=3.4, sky=.34, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.5, .8, (1300, 1100), .03)))

def quinjet(s, x, y, z, a, k=1.):
    P = lambda L: sa.translate(sa.rotate(sa.scale(sg.Polygon(L), k, k, origin=(0, 0)), a, origin=(0, 0)), x, y); s.poly('carB', P([(-9, -1.8), (5, -1.8), (9.5, -.7), (9.5, .7), (5, 1.8), (-9, 1.8)]), z + 1.2, z + 3.6); s.poly('pane', P([(4.6, -1.3), (8, -.6), (8, .6), (4.6, 1.3)]), z + 3.5, z + 3.8); s.poly('carB', P([(-6, -1.6), (3, -1.6), (-1, -7), (-3, -12.5), (-7, -13.2), (-7.4, -8)]), z + 2.4, z + 2.9); s.poly('carB', P([(-6, 1.6), (3, 1.6), (-1, 7), (-3, 12.5), (-7, 13.2), (-7.4, 8)]), z + 2.4, z + 2.9); [s.poly('kit', P([(-11, o - .4), (-7, o - .4), (-7, o + .4), (-11, o + .4)]), z + 2.6, z + 5) for o in (-2.4, 2.4)]; [s.poly('iron', sa.translate(sa.rotate(sg.Point(-3 * k, o * k).buffer(2.2 * k), a, origin=(0, 0)), x, y), z + 2.9, z + 3.1) for o in (-6.4, 6.4)]
@place
def compound(q):
    # the Avengers' own ground upstate: the white building with the A, the long hangar behind it, the jets, the lake, the woods
    s = Scene(); common(s); s.mat_('conc', .78); s.mat_('conc2', .52); s.mat_('grass', .19, smooth=True); s.mat_('road', .34); s.mat_('sea', .08, spec=.10, smooth=True); s.mat_('dark', .07, spec=.15); R, E = windows(9, .55, .8, .06, .10, .10, .6, (.15, .8)); s.mat_('band', tex=R, etex=E); s.mat_('lit', .5, emit=.9); r = rnd(12); n1, n2 = noise2(51), noise2(52, 6)
    shore = lambda y: 112 - .006 * (y + 6) ** 2 * np.where(y > -6, .25, 1) + 9 * n1(y * .03, 1) + 2 * n2(y * .11, 2); s.ground('grass', lambda x, y: np.where(x < shore(y), .5 * n1(x * .02, y * .02) + 5 * np.clip((y - 120) / 200, 0, 2) * (1 + n1(x * .012, y * .012)), -9), -330, 330, -190, 760, 620, 700); wv = noise2(5, 6); s.ground('sea', lambda x, y: -3.4 + .10 * wv(x * .13, y * .30), 0, 900, -260, 1300, 500, 700)
    Z = lambda x, y: float(.5 * n1(np.array(x * .02), np.array(y * .02)))
    O = sg.Polygon([(-36, -19), (4, -23), (40, -7), (42, 15), (22, 24), (-4, 15), (-36, 20)]); K = sg.Polygon([(-11, -7), (8, -9.5), (27, 0), (24, 9), (-3, 5)]); B = O.difference(K); core = O.buffer(-7).difference(K.buffer(2)); s.poly('dark', core, -1, 7); s.poly('conc2', K, -.5, .6); [tree(s, 'leaf', x, y, .4, 1.8, 5, r) for x, y in ((-4, -1), (4, -3), (13, 1), (20, 4))]
    for z0, z1, k in ((7, 9.4, 'conc'), (9.4, 13.4, 'band'), (13.4, 15, 'conc'), (15, 19, 'band'), (19, 21.2, 'conc')):
        G = B if k == 'conc' else B.buffer(-.7)
        if k == 'conc': s.poly('conc', G, z0, z1)
        else:
            for rr in [G.exterior, *G.interiors]: s.prism('band', 'conc', np.array(rr.coords), z0, z1, uv=(2.6, 4), cap=False)
    W = [(-36.3, -19.4), (-14, -21.7), (-14, -17), (-31, -15), (-31, 18), (-36.3, 20.4)]; s.poly('conc', sg.Polygon(W), 5.4, 22.4)   # the blind white end wall and its A
    G = sa.scale(mark('avengers0'), 11.6, 11.6, origin=(0, 0)); d = np.array([22.3, -2.3]) / 22.42; nrm = np.array([d[1], -d[0]])
    for g in getattr(G, 'geoms', [G]): rr = [np.array(o.coords)[:-1] for o in [g.exterior, *g.interiors]]; e = np.cumsum([len(o) for o in rr]).astype(np.uint32); p = np.concatenate(rr).astype(np.float64); i = ec.triangulate_float64(p, e).reshape(-1, 3); c = np.array([-25.2, -20.55]) + nrm * .25; s.m['neon'].add(np.c_[c + p[:, :1] * d, 14 + p[:, 1]], np.vstack([i, i[:, ::-1]]))
    s.poly('conc2', B.buffer(-1.4).difference(B.buffer(-2.2)), 21.2, 21.6); [s.box('kit', x, y, 21.2, w, d_, h, a) for x, y, w, d_, h, a in ((-26, 6, 8, 5, 2.4, 0), (-24, -8, 5, 7, 1.6, 0), (32, 8, 6, 5, 2, 20), (6, 13, 9, 3, 1.4, 12), (-15, 12, 5, 4, 2, 0), (20, -13, 9, 3, 1.2, 25))]
    for i in range(9): x = -30 + i * 7.6; s.tube('conc2', [(x, -15 + i * .4, 0), (x, -15 + i * .4, 7)], .6, 10)
    # the hangar: a long white roof, dark strips of glass, and the A large on its near end
    def hangar(cx, cy, w, d_, h, a):
        T = lambda x, y: (cx + x * math.cos(math.radians(a)) - y * math.sin(math.radians(a)), cy + x * math.sin(math.radians(a)) + y * math.cos(math.radians(a))); s.box('conc', cx, cy, h, w + 3, d_ + 3, 1.6, a); s.box('conc2', cx, cy, 0, w - 3, d_ - 3, h, a); s.prism('band', 'conc', [T(-w / 2 + .5, -d_ / 2 + .5), T(w / 2 - .5, -d_ / 2 + .5), T(w / 2 - .5, d_ / 2 - .5), T(-w / 2 + .5, d_ / 2 - .5)], 1, h, uv=(3.2, 4.5), cap=False); [s.box('dark', *T(x, y), h + 1.6, 9, 2.4, .25, a) for x in np.arange(-w / 2 + 44, w / 2 - 6, 12) for y in (-d_ * .3, -d_ * .1, d_ * .1, d_ * .3)]; flatmark(s, 'dark', 'avengers0', d_ * .82, h + 1.62, T(-w / 2 + 20, 0), a); return T
    T = hangar(-46, 70, 128, 40, 13, -7); s.box('conc2', *T(-88, 0), .1, 44, 40, .3, -7); [quinjet(s, *T(-88 + i * 3, -11 + i * 22), .5, 160, 1.15) for i in (0, 1)]; s.box('conc', -4, 38, 8, 5, 30, 3, -7)
    for x, y, w, d_, h, a in ((74, -4, 30, 17, 9, 4), (72, 24, 34, 13, 8, 4), (55, 6, 9, 26, 5, 4), (-120, -4, 22, 12, 6, 12), (-136, 16, 26, 12, 6, 12), (-112, 24, 14, 20, 5, 12), (-150, -10, 18, 26, 5, 12)): s.box('conc2', x, y, -3, w, d_, h + 3, a); s.box('conc', x, y, h, w + 3.4, d_ + 3.4, .9, a); s.box('lit' if x > 0 else 'dark', x, y, h - 3.2, w + .5, d_ + .5, 2.1, a); s.box('kit', x + 3, y, h + .9, 6, 4, 1.3, a)
    s.box('conc2', 96, -4, -6, 18, 21, 6.4, 4)
    for rr in (13, 10, 6.4, 2.6): C = sg.Point(-4, -47); s.poly('conc' if rr in (13, 6.4) else 'conc2', C.buffer(rr, 48).difference(C.buffer(rr - 1.3 if rr > 3 else .01, 48)), 0, .9)
    path = lambda P, w: s.poly('road', sg.LineString(P).buffer(w), -.4, .62); path(bez((-190, -30), (-120, -46), (-80, -34), (-48, -32), n=30) + bez((-48, -32), (-28, -28), (-22, -40), (-18, -48), n=14)[1:] + bez((-18, -48), (-14, -68), (12, -68), (14, -46), n=20)[1:] + bez((14, -46), (18, -32), (40, -30), (62, -22), n=20)[1:], 3.1); path(bez((-48, -32), (-66, -10), (-64, 20), (-46, 40), n=26), 2.4); path(bez((-190, 26), (-150, 40), (-120, 52), (-112, 66), n=20), 2.6)
    busy = so.unary_union([O.buffer(9), sg.LineString([(-190, -30), (-120, -40), (-48, -32), (14, -50), (62, -22)]).buffer(7), sg.Point(-4, -47).buffer(20), sg.box(50, -20, 112, 36), sg.Polygon([T(-116, -26), T(68, -26), T(68, 26), T(-116, 26)]), sg.box(-172, -30, -98, 40), sg.Polygon([(-66, -26), (-40, -26), (-34, 50), (-66, 50)])]); m = 0
    for i in range(5200):
        x, y = r.uniform(-300, 200), r.uniform(-150, 520)
        if x > shore(y) - 3 or busy.distance(sg.Point(x, y)) < 1 or (n1(x * .022 + 4, y * .022) < (.10 if -80 < y < 110 and x > -190 else -1.4)): continue
        d = math.hypot(x, y); 
        if d > 330 and r.random() < .4: continue
        tree(s, 'leaf' if r.random() < .75 else 'leaf2', x, y, 5 * max(0, (y - 120) / 200) * (1 + float(n1(np.array(x * .012), np.array(y * .012)))), r.uniform(3.0, 5.2), r.uniform(9, 15), r); m += 1
    for x, y, a in ((-30, -31, 4), (22, -36, 20), (-70, -36, 10), (48, -26, 15), (-60, 4, 85)): car(s, x, y, .6, a, r, True)
    print(m, 'trees'); lit, hot, z = s.shoot((4, -6, 12), 470, spp=24 if q else 160, key=4.6, sky=.34, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.2, .8, (560, 620), .03)))

@place
def asgard(q):
    # the palace: gold pipes stepping up to one spire, the city packed around its foot, the bridge running out over the water to the round gate at the edge
    s = Scene(); common(s); s.mat_('gold', .92, spec=.16, smooth=True); s.mat_('gold2', .60, spec=.25); s.mat_('town', .36, spec=.3); s.mat_('conc2', .25); s.mat_('land', .10, smooth=True); s.mat_('sea', .10, spec=.15, smooth=True); s.mat_('way', .9, emit=1.5); s.mat_('lit', .6, emit=1.6); s.mat_('hot', 1, emit=5); r = rnd(17); n1, n2, n3 = noise2(61), noise2(62, 6), noise2(63, 7)
    U, V = lambda x, y: .9135 * x + .4067 * y, lambda x, y: -.4067 * x + .9135 * y; W2 = lambda u, v: np.array([.9135 * u - .4067 * v, .4067 * u + .9135 * v])   # right and back, as the picture has them
    coast = lambda v: 172 + 20 * n1(v * .02, 3) + 7 * n2(v * .06, 1) + np.clip(-v - 30, 0, None) * 1.5
    def land(x, y):
        u, v = U(x, y), V(x, y); d = coast(v) - u; m = np.clip((-u - 330 + .3 * v) / 200, 0, 2) ** 1.15 * (90 + 120 * n2(x * .009, y * .009 + 4)); return np.where(d > 0, 4 + 3 * n1(x * .01, y * .01), -26 + 30 * np.exp(np.minimum(d, 0) / 6)) + np.clip(m, 0, 420) + np.clip(m / 60, 0, 1) * 13 * n3(x * .03, y * .03)
    s.ground('land', land, -1000, 700, -620, 900, 700, 640); wv = noise2(64, 6); s.ground('sea', lambda x, y: -3 + 1.0 * wv(x * .04, y * .07), -300, 1500, -700, 1900, 700, 800)
    TI = [(12, 292), (23, 250), (35, 206), (48, 166), (62, 130), (78, 98), (96, 72), (116, 50), (138, 32)]
    def pipe(x, y, r0, H, k='gold'): s.lathe(k, [(r0, -4), (r0, H - r0 * .9), (r0 * .8, H - r0 * .25), (r0 * .4, H), (0, H + .1)], x, y, 0, 12)
    for j, (d, H) in enumerate(TI):   # step on step of pipes, each a wall round the one inside it
        N = int(math.pi * 2 * d * .78 / 5.6); E = sa.scale(sg.Point(0, 0).buffer(1, 48), d - 2, (d - 2) * .56); s.poly('town', E, 0, H - 9)
        for i in range(N): a = 2 * math.pi * i / N; pipe(d * math.cos(a), d * .56 * math.sin(a), 3.0, H + (7 if i % 6 == 0 else 0) - (5 if i % 3 == 1 else 0))
    s.lathe('gold', [(9, 0), (8.6, 230), (7, 268), (4.4, 292), (2.6, 330), (0, 352)], 0, 0, 0, 24); s.lathe('lit', [(3.6, 296), (2.8, 326), (1, 344), (0, 350)], 0, 0, 0, 16)
    for a in range(-150, -20, 18): c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); s.tube('gold2', bez((c * 158, w * 94, -2), (c * 152, w * 90, 34), (c * 134, w * 78, 48), (c * 118, w * 68, 78), n=12), np.linspace(5.4, 1.2, 12), 8)   # the great ribs at its foot
    s.poly('conc2', sa.scale(sg.Point(0, 0).buffer(1, 64), 166, 108), -6, 6)
    for i in range(2500):   # the city
        x, y = r.normal(-20, 230), r.normal(-10, 210); e = math.hypot(x / 170, y / 112)
        if e < 1.04 or U(x, y) > coast(V(x, y)) - 7 or U(x, y) < -390 + .3 * V(x, y) or V(x, y) > 420 or (abs(x) < 13 and y < -90): continue
        z = float(land(np.array(x), np.array(y))); near = max(0, 1.7 - e); t = r.random(); w = r.uniform(4, 11); H = r.uniform(9, 30) + near * r.uniform(10, 58) * (r.random() < .5)
        if t < .34: s.lathe('town', [(w * .5, -3), (w * .5, H * .7), (w * .62, H * .72), (w * .62, H * .78), (w * .42, H * .80), (w * .40, H * .92), (w * .2, H * 1.04), (0, H * 1.10)], x, y, z, 12)
        elif t < .60: a = r.uniform(0, 90); s.box('conc2', x, y, z - 3, w * 1.5, w, H * .6, a); s.box('town', x, y, z + H * .6 - 3, w * 1.1, w * .7, H * .3, a)
        elif t < .78: s.lathe('conc2', [(w * .8, -3), (w * .8, H * .4), (w * .95, H * .42), (w * .7, H * .52), (w * .35, H * .62), (0, H * .66)], x, y, z, 14); pipe(x, y, .8, z + H * .95, 'town')
        else: a = r.uniform(0, 6.28); [s.tube('town', bez((x + q * w * .7 * math.cos(a), y + q * w * .7 * math.sin(a), z - 2), (x + q * w * 1.1 * math.cos(a), y + q * w * 1.1 * math.sin(a), z + H * .5), (x + q * w * .7 * math.cos(a), y + q * w * .7 * math.sin(a), z + H * .9), (x + q * w * .15 * math.cos(a), y + q * w * .15 * math.sin(a), z + H * 1.3), n=8), np.linspace(w * .22, .3, 8), 6) for q in (-1, 1)]
        (r.random() < .62) and s.m['lit'].add(I1[0] * r.uniform(.7, 1.5) + (x + w * .5, y - w * .75, z + r.uniform(3, 9)), I1[1])
    A, Bp = W2(112, 62), W2(296, 128); L = sg.LineString([A, Bp]); s.poly('gold2', L.buffer(6.4, cap_style=2), 9, 12); s.poly('way', L.buffer(4.2, cap_style=2), 12, 12.5); d = (Bp - A) / np.linalg.norm(Bp - A); nn = np.array([-d[1], d[0]])
    for t in np.linspace(.12, .80, 7): p = A + (Bp - A) * t; s.box('gold2', *p, -8, 5, 17, 17, math.degrees(math.atan2(d[1], d[0]))); [s.tube('gold2', bez((*(p + nn * q * 8.5), 6), (*(p + nn * q * 12), 18), (*(p + nn * q * 10), 27), (*(p + nn * q * 5), 38), n=8), np.linspace(2.2, .5, 8), 6) for q in (-1, 1)]
    s.lathe('gold', [(33, -10), (33, 12), (36, 14), (33, 25), (24, 38), (11, 46), (0, 48)], *Bp, 0, 40); [s.tube('gold2', [(Bp[0] + 36.4 * math.cos(a) * f, Bp[1] + 36.4 * math.sin(a) * f, z) for f, z in ((1, 14), (.93, 25), (.68, 38), (.32, 46.4))], 1.0, 5) for a in np.linspace(0, 6.283, 16, False)]; s.lathe('gold2', [(5, 44), (2.6, 66), (0, 86)], *Bp, 0, 12); s.lathe('land', [(56, -30), (46, 0), (38, 7), (0, 7)], *Bp, 0, 30); s.lathe('lit', [(33.4, 3), (33.4, 9)], *Bp, 0, 40)
    lit, hot, z = s.shoot((0, 0, 112), 2200, spp=24 if q else 160, key=5.2, sky=.34, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.25, .8, (2600, 2400), .04)))

class moved:   # whatever is built inside it is then turned by M and set down at t
    def __init__(s, sc, M, t): s.s, s.M, s.t = sc, np.asarray(M, float), np.asarray(t, float)
    def __enter__(s): s.n = {k: len(m.v) for k, m in s.s.m.items()}
    def __exit__(s, *a):
        for k, m in s.s.m.items():
            for i in range(s.n.get(k, 0), len(m.v)): m.v[i] = (m.v[i] @ s.M.T + s.t).astype(np.float32)
@place
def reactor(q):
    # the Collection: his reactor taken apart on its own axis, every part clear of the next. Lens, light, coils, back plate
    s = Scene(); s.mat_('steel', .62, spec=.18); s.mat_('dull', .30, spec=.30); s.mat_('dark', .07, spec=.2); s.mat_('wire', .50, spec=.22); s.mat_('core', 1, emit=2.3); s.mat_('warm', .9, emit=.75); s.mat_('glass', .16, spec=.05)
    d = np.array([.329, -.739, .588]); r = np.array([.9135, .4067, 0]); u = np.cross(r, -d); n = .56 * d - .81 * r + .13 * u; sun = tuple(.62 * u + .80 * d - .26 * r); n /= np.linalg.norm(n); a = np.cross([0, 0, 1.], n); a /= np.linalg.norm(a); b = np.cross(n, a); M = np.stack([a, b, n], 1); O = sg.Point(0, 0); cir = lambda R: O.buffer(R, 72); rg = lambda R, q_: cir(R).difference(cir(q_)); at = lambda k: moved(s, M, n * k); pol = lambda R, t: (R * math.cos(math.radians(t)), R * math.sin(math.radians(t)))
    with at(5.7):   # the guard and the lens
        s.lathe('steel', [(2.50, -.16), (2.50, .10), (2.42, .18), (2.18, .18), (2.10, .08), (2.10, -.16), (2.50, -.16)], n=120); T = [pol(1.86, t) for t in (90, 210, 330)]; tri = sg.Polygon(T).buffer(.10); s.poly('steel', tri.difference(tri.buffer(-.24)), -.10, .14); s.poly('core', tri.buffer(-.25), -.03, .02); s.poly('steel', so.unary_union([sg.LineString([pol(1.72, t), pol(2.2, t)]).buffer(.13, cap_style=2) for t in (90, 210, 330)]), -.10, .10)
        for i in range(24): s.box('dark', *pol(2.30, i * 15), .18, .16, .07, .03, i * 15)
    with at(1.9):   # the light itself
        s.lathe('steel', [(1.62, -.20), (1.62, .20), (1.50, .24), (1.42, .14), (1.42, -.20)], n=96); s.poly('warm', cir(1.42), -.04, .0); s.poly('core', cir(.62), .0, .30); s.poly('steel', rg(.82, .64), .0, .34); [s.poly('steel', sa.rotate(sg.box(.80, -.045, 1.44, .045), t, origin=(0, 0)), .0, .16) for t in range(0, 360, 30)]; s.poly('steel', rg(1.16, 1.08), 0, .12)
    with at(-2.0):   # ten coils wound round a ring
        for i in range(10):
            t = i * 36 + 18; s.poly('dull', sg.Polygon([pol(1.42, t + o) for o in np.linspace(-11.5, 11.5, 8)] + [pol(2.46, t + o) for o in np.linspace(11.5, -11.5, 8)]), -.36, .36)
            for o in np.linspace(-9.6, 9.6, 9): c0, c1 = pol(1.36, t + o * .96), pol(2.52, t + o); s.tube('wire', [(*c0, .40), (*c1, .40), (*c1, -.40), (*c0, -.40), (*c0, .40)], .052, 7, cap=False)
            for o in (-11.6, 11.6): s.poly('steel', sg.LineString([pol(1.34, t + o), pol(2.60, t + o)]).buffer(.055, cap_style=2), -.50, .50)
        s.lathe('steel', [(2.02, -.17), (2.02, .17), (1.88, .17), (1.88, -.17), (2.02, -.17)], n=120)
    with at(-7.0):   # the back plate
        s.lathe('steel', [(0, .02), (.62, .02), (.70, .16), (.86, .16), (.92, .02), (2.02, .02), (2.10, .22), (2.44, .22), (2.56, .12), (2.56, -.26), (0, -.26)][::-1], n=140); [s.poly('dull', sa.rotate(sg.Polygon([(1.02, -.17), (1.94, -.34), (1.94, .34), (1.02, .17)]), t, origin=(0, 0)).buffer(.03), .02, .10) for t in range(0, 360, 36)]; [s.lathe('dark', [(.10, .22), (.085, .33), (0, .33)], *pol(2.27, t), 0, 12) for t in range(0, 360, 36)]; s.poly('dark', cir(.5), .02, .06)
    s.tube('warm', [n * -6.9, n * 7.4], .016, 6)
    lit, hot, z = s.shoot(n * -.55 + u * .30, 47, spp=32 if q else 256, sun=sun, key=4.4, sky=.30, scale=.5 if q else 1); s.lights = []; lit = lit * np.where((z <= 0) | (z > 1e4), .30, 1)[..., None] if lit.ndim == 3 else lit * np.where((z <= 0) | (z > 1e4), .30, 1); return finish(grade(lit, hot, z, 1.35, .8), scan=.05)

def rings(im, P, r=8.):   # the same mark, small, once for everything it has found
    h, w = im.shape[:2]; q = 4; k = w / W; L = np.zeros((h * q, w * q), np.uint8); f = lambda v: int(round(v * k * q * 16)); t = lambda a: max(1, int(round(a * k * q)))
    for x, y, a in P:
        T = L; cv2.circle(T, (f(x), f(y)), f(r), int(255 * a), t(1.2), cv2.LINE_AA, 4)
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)): cv2.line(T, (f(x + d[0] * (r - 2.6)), f(y + d[1] * (r - 2.6))), (f(x + d[0] * (r + 3.4)), f(y + d[1] * (r + 3.4))), int(235 * a), t(1.), cv2.LINE_AA, 4)
        cv2.circle(T, (f(x), f(y)), f(1.5), int(255 * a), -1, cv2.LINE_AA, 4)
    m = cv2.resize(L, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255; g = np.clip(blur(m[..., 0], 3.5 * k) * 1.6, 0, 1)[..., None]; im = im * (1 - .5 * np.clip(blur(m[..., 0], 2 * k) * 2, 0, 1)[..., None]) + np.array([255, 40, 24]) * g * .5; return im * (1 - m) + np.array((255, 236, 228), float) * m
@place
def report(q):
    # Field Report: the satellite's widest look, the whole city, a ring on every one of them
    s = Scene(); lat, lon = 40.7440, -73.9860; city(s, 'wide', lat, lon, 29 + 24, (), 4300, lit=2.2); s.mat_('sea', .05, spec=.10); s.m['sea'].quad((-20000, -20000, -2), (30000, -20000, -2), (30000, 30000, -2), (-20000, 30000, -2)); s.m['street'].quad((-1, -1, -3), (1, -1, -3), (1, 1, -3), (-1, 1, -3))
    lit, hot, z = s.shoot((0, 0, 60), 7600, spp=24 if q else 128, key=5, sky=.4, scale=.5 if q else 1); im = finish(grade(lit, hot, z, 1.05, 1., (12000, 12000), .02)); r = rnd(23)
    J = json.load(open(f'{DATA}/wide.json')); c, w = math.cos(math.radians(53)), math.sin(math.radians(53)); C = []
    for e in J: a = np.array(e['the_geom']['coordinates'][0][0]).mean(0); X, Y = (a[0] - lon) * 111320 * math.cos(math.radians(lat)), (a[1] - lat) * 110950; C.append((X * c - Y * w, X * w + Y * c, float(e.get('height_roof') or 0) * .3048))
    P = []; dens = noise2(31)
    for i in r.permutation(len(C)):   # thick in some streets, thin in others, none under the big one
        x, y = s.px(C[i]); x, y = x * W / im.shape[1], y * W / im.shape[1]; k = float(np.clip(.5 + .9 * dens(np.array(x * .011), np.array(y * .017)), .03, 1)) ** 2
        if not (350 < x < W - 12 and 12 < y < H - 12) or r.random() > ((x - 350) / 500) * k * .5 or math.hypot(x - RING[0], y - RING[1]) < 88 or any((x - a) ** 2 + (y - b) ** 2 < 21 ** 2 for a, b, _ in P): continue
        P.append((x, y, float(np.clip((x - 300) / 330, .2, .8)))); 
        if len(P) == 130: break
    print(len(P), 'rings'); return ring(rings(im, P, 6.))

def run():
    A = sys.argv[1:]; O = A.pop(0); q = 'q' in A; A = [a for a in A if a != 'q'] or list(P); os.makedirs(O, exist_ok=True)
    for a in A: t = time.time(); save(P[a](q), f'{O}/{a}.png'); print(a, round(time.time() - t, 1), 's', flush=True)
if __name__ == '__main__': run()
