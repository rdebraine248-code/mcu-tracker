# the places themselves: python3 places.py OUT [q] name... (q: quick and small)
import sys, time; from sat import *
P = {}; place = lambda f: P.setdefault(f.__name__, f)
def Rz(a): c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); return np.array([[c, -q, 0], [q, c, 0], [0, 0, 1.]])
arc = lambda cx, cy, r, a, b, n=24: [(cx + r * math.cos(math.radians(t)), cy + r * math.sin(math.radians(t))) for t in np.linspace(a, b, n)]
def bez(*p, n=20): p = np.array(p, float); t = np.linspace(0, 1, n)[:, None]; return ((1 - t) ** 3 * p[0] + 3 * t * (1 - t) ** 2 * p[1] + 3 * t * t * (1 - t) * p[2] + t ** 3 * p[3]).tolist()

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

if __name__ == '__main__':
    A = sys.argv[1:]; O = A.pop(0); q = 'q' in A; A = [a for a in A if a != 'q'] or list(P); os.makedirs(O, exist_ok=True)
    for a in A: t = time.time(); save(P[a](q), f'{O}/{a}.png'); print(a, round(time.time() - t, 1), 's', flush=True)
