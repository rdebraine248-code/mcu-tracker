# the first half of the characters: python3 places_a.py OUT [q] name...
import sat, places; from sat import *; from places import *
P = places.P; P.clear(); run = places.run; bez, arc, Rz, noise2 = places.bez, places.arc, places.Rz, sat.noise2

def loft(s, k, R, cap=True):   # closed outlines joined one to the next (each the same number of points)
    R = np.asarray(R, float); m, n = R.shape[:2]; i = (np.arange(m - 1)[:, None] * n + np.arange(n)); j = np.roll(np.arange(m * n).reshape(m, n), -1, 1)[:-1]; s.m[k].add(R.reshape(-1, 3), np.concatenate([np.stack([i, j, j + n], 2).reshape(-1, 3), np.stack([i, j + n, i + n], 2).reshape(-1, 3)]))
    if cap: [s.m[k].add(np.vstack([R[e], R[e].mean(0)]), [[a, (a + 1) % n, n] for a in range(n)]) for e in (0, -1)]
def gable(s, w, d, h, rh, wall='wood', roof='tin', over=.6, t=.22):   # a house with its ridge along y
    s.side(wall, [(-w / 2, 0), (w / 2, 0), (w / 2, h), (0, h + rh), (-w / 2, h)], -d / 2, d / 2); k = rh / (w / 2)
    for q in (-1, 1): s.side(roof, [(0, h + rh + .02), (q * (w / 2 + over), h - over * k + .02), (q * (w / 2 + over), h - over * k + t), (0, h + rh + t)], -d / 2 - over, d / 2 + over)
def at(s, x, y, z=0, a=0, k=1.): return moved(s, Rz(a) * k, (x, y, z))
U_, V_ = np.array([.9135, .4067]), np.array([-.4067, .9135])   # right and back, as the picture has them
def uv(u, v): return tuple(U_ * u + V_ * v)
def bare(s, x, y, z, h, r, k='bark', n=5):   # a tree in winter
    def br(p, d, L, w, g):
        q = p + d * L; m = p + d * L * .5 + r.normal(0, .04 * L, 3); s.tube(k, [p, m, q], [w, w * .82, w * .62], 5, cap=False)
        if g: [br(q, (lambda v: v / np.linalg.norm(v))(d + r.normal(0, .55, 3) + [0, 0, .18]), L * r.uniform(.62, .82), w * .58, g - 1) for _ in range(3 if g > 1 else 4)]
    br(np.array([x, y, z - .3], float), np.array([0, 0, 1.]), h * .30, h * .026, n - 1)
def suv(s, k='carA', L=5.2, w=2.05): s.box(k, 0, 0, .42, L, w, .72); s.side('pane', [(-L * .47, 1.1), (L * .17, 1.1), (L * .09, 1.72), (-L * .45, 1.72)], -w * .46, w * .46); s.box(k, -L * .18, 0, 1.70, L * .54, w * .9, .10); [s.box(k, x, y, 1.1, .12, .06, .62) for x in (-L * .45, -L * .24, -L * .04) for y in (-w * .465, w * .465)]; [s.tube('iron', [(x, y - .14, .40), (x, y + .14, .40)], .40, 12) for x in (-L * .31, L * .31) for y in (-w * .46, w * .46)]

@place
def cap(q):
    # the ice where he went down: HYDRA's own flying wing, broken along its spine and half under the snow, and the searchers' lights
    s = Scene(); common(s); s.mat_('snow', .70, smooth=True); s.mat_('skin', .20, spec=.22, smooth=True); s.mat_('rib', .06, spec=.3); s.mat_('red', .9, emit=2.2); s.mat_('beam', .8, emit=.30); r = rnd(19); n1, n2, n3 = noise2(71), noise2(72, 6), noise2(73, 7)
    turn = 16.; tilt = np.radians(4.); R3 = Rz(turn) @ np.array([[math.cos(tilt), 0, math.sin(tilt)], [0, 1, 0], [-math.sin(tilt), 0, math.cos(tilt)]]); O = np.array([2., 4., 3.6]); w3 = lambda p: np.asarray(p, float) @ R3.T + O
    half = 62.; ch = lambda t: 34 * (1 - abs(t)) ** .82 + 7.5 + 13 * math.exp(-(t / .10) ** 2); le = lambda t: 20 - 62 * abs(t) ** 1.12   # nose forward, wings swept
    def sec(t, k=1., n=40): c, y0 = ch(t), le(t); a = np.linspace(0, 2 * np.pi, n, endpoint=False); u = (1 - np.cos(a)) / 2; th = (.20 * c * (np.sqrt(u) * 1.48 - .63 * u - 1.76 * u ** 2 + 1.42 * u ** 3 - .51 * u ** 4) * 1.05 + 1.9 * math.exp(-(t / .07) ** 2) * np.sin(np.pi * u)) * k; return np.c_[np.full(n, t * half), y0 - c * u, np.where(a < np.pi, th, -th * .7)]
    gap = [(-1, -.66), (-.50, 1)]   # whole pieces; between them only its bones
    for a, b in gap: loft(s, 'skin', w3([sec(t) for t in np.linspace(a, b, 14)]).reshape(14, -1, 3)); [loft(s, 'rib', w3([sec(t - .0016, 1.03), sec(t + .0016, 1.03)]).reshape(2, -1, 3)) for t in np.arange(a + .02, b - .01, .042)]
    for a, b in zip(gap, gap[1:]): [loft(s, 'rib', w3([sec(t - .0014, .94), sec(t + .0014, .94)]).reshape(2, -1, 3)) for t in np.linspace(a[1] + .012, b[0] - .012, 4)]; [s.tube('rib', w3([(t * half, le(t) - ch(t) * f, .06 * ch(t)) for t in np.linspace(a[1], b[0], 4)]), .35, 5) for f in (.12, .4, .7)]
    for t in (-.40, -.27, .16 + .02, .29): y1 = le(t) - ch(t); s.tube('rib', w3([(t * half, y1 + 13, 2.2), (t * half, y1 + 1, 1.7), (t * half, y1 - 5, 1.4)]), [1.9, 1.75, .7], 12); [s.tube('rib', w3([(t * half, y1 - 4.4, 1.4), (t * half + 5.4 * math.cos(g), y1 - 4.9, 1.4 + 5.4 * math.sin(g))]), [.55, .2], 4) for g in np.radians([20, 140, 262])]
    dome = lambda f, z: np.c_[3.5 * f * np.cos(np.linspace(0, 6.283, 24, False)), 13.5 + 7.5 * f * np.sin(np.linspace(0, 6.283, 24, False)), np.full(24, z)]; loft(s, 'rib', w3([dome(1, 3.2), dome(1, 5.0)]).reshape(2, -1, 3)); loft(s, 'pane', w3([dome(f, z) for f, z in ((.96, 5.0), (.88, 5.9), (.66, 6.8), (.34, 7.3), (.05, 7.45))]).reshape(5, -1, 3)); [s.tube('kit', w3([dome(f, z + .05)[g] for f, z in ((.97, 5.0), (.89, 5.9), (.67, 6.8), (.35, 7.3))]), .13, 4, cap=False) for g in range(0, 24, 3)]
    def land(x, y):
        X = (np.stack([x, y, np.zeros_like(x)], -1) - O) @ R3; t = np.clip(X[..., 0] / half, -1, 1); at_ = np.abs(t); c = 34 * (1 - at_) ** .82 + 7.5; y0 = 20 - 62 * at_ ** 1.12; d = np.maximum(np.maximum(X[..., 1] - y0, y0 - c - X[..., 1]), (np.abs(X[..., 0]) - half)); trough = -4.4 * np.exp(-np.clip(d, 0, None) / 9); bank = 3.0 * np.exp(-((d - 12) / 7) ** 2) * (.6 + .5 * n2(x * .06, y * .06))
        drift = 3.0 * np.clip(n2(x * .035 + 2, y * .06) + .10, 0, 1) * np.exp(-np.clip(np.abs(d), 0, None) / 20) + 10 * np.exp(-((X[..., 0] - 60) / 12) ** 2 - ((X[..., 1] + 34) / 16) ** 2)
        return 3.2 * n1(x * .018, y * .022) + 1.0 * n2(x * .05, y * .10) + .32 * n3(x * .22, y * .5) + trough + bank + drift
    s.ground('snow', land, -260, 260, -190, 420, 900, 900); Z = lambda x, y: float(land(np.array([x], float), np.array([y], float))[0])
    for (u, v), a in (((-62, -22), 24), ((-72, -10), 40)):   # two snow tractors, lamps on her
        x, y = uv(u, v); z = Z(x, y)
        with at(s, x, y, z, a): s.box('carA', 0, 0, .9, 6.4, 2.8, 1.9); s.box('pane', 1.8, 0, 2.2, 1.6, 2.5, .7); s.box('kit', 1.0, 0, 2.9, 3.6, 2.6, .25); [s.box('iron', 0, o, 0, 6.8, .7, 1.1) for o in (-1.6, 1.6)]; [s.box('neon', 3.25, o, 1.6, .12, .5, .4) for o in (-.8, .8)]
        for o in (-1.5, 1.5): s.tube('roof2', [(x - i * 4 * math.cos(math.radians(a)) + o * -math.sin(math.radians(a)), y - i * 4 * math.sin(math.radians(a)) + o * math.cos(math.radians(a)), Z(x - i * 4 * math.cos(math.radians(a)), y - i * 4 * math.sin(math.radians(a))) + .02) for i in range(1, 22)], .32, 5)
        s.spot((x + 4, y + 2, z + 4), (0, 2, 4), 9000, 16)
    for u, v in ((-20, -26), (0, -30), (26, -25), (44, -8), (-26, 14), (8, 36)): x, y = uv(u, v); z = Z(x, y); s.tube('iron', [(x, y, z), (x, y, z + 4)], .12, 5); s.m['red'].add(I1[0] * .55 + (x, y, z + 4.3), I1[1]); s.lamp(x, y, z + 5, 60)
    lit, hot, z = s.shoot((*uv(1, 0), 4), 500, spp=24 if q else 160, key=3.4, sky=.34, sun=(-.62, .20, .50), scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, .95, .9, (640, 420), .04)))

@place
def farm(q):
    # the farm nobody was told about: the white house, the two red barns, the oak with the target on it, the fence and the long drive
    s = Scene(); common(s); s.mat_('white', .86); s.mat_('wood', .40); s.mat_('wood2', .26); s.mat_('bark', .50); s.mat_('tin', .56, spec=.3); s.mat_('slate', .42); s.mat_('land', .15, smooth=True); s.mat_('dirt', .44); s.mat_('lit', .7, emit=1.5); s.mat_('ring1', .95); s.mat_('ring2', .06); r = rnd(27); n1, n2 = noise2(81), noise2(82, 6)
    land = lambda x, y: 1.6 * n1(x * .012, y * .012) + .25 * n2(x * .1, y * .1) + .10 * np.sin((x * .5 + y * .86) * 1.5) * (np.hypot(x - 78, y - 78) < 62) * 2; s.ground('land', land, -260, 260, -150, 460, 900, 900); Z = lambda x, y: float(land(np.array(x, float), np.array(y, float)))
    def path(P, w): L = [uv(*c) for c in P]; Q = np.array(L); T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]; [s.m['dirt'].quad(*[(*c, Z(*c) + .12) for c in (Q[i] - N[i] * w, Q[i + 1] - N[i + 1] * w, Q[i + 1] + N[i + 1] * w, Q[i] + N[i] * w)]) for i in range(len(Q) - 1)]
    path(bez((-190, -46), (-90, -34), (-60, -20), (-16, -22), n=60) + bez((-16, -22), (10, -23), (22, -16), (30, -4), n=30)[1:], 2.3); path(bez((-14, -22), (-8, -8), (4, 6), (24, 20), n=30), 1.9); s.m['dirt'].quad(*[(*uv(u, v), Z(*uv(u, v)) + .16) for u, v in ((16, -8), (48, -6), (44, 6), (18, 16))])
    x, y = uv(-2, 6)   # the house
    with at(s, x, y, Z(x, y) - .2, 12):
        gable(s, 9.4, 15, 6.4, 4.6, 'white', 'slate', .5, .28)
        with at(s, 0, 0, 0, 90): gable(s, 8.4, 14.6, 6.2, 4.0, 'white', 'slate', .5, .28)
        s.box('white', 0, -9.6, 0, 11.6, 4.6, .55); s.side('slate', [(-6.2, 3.3), (6.2, 3.3), (6.2, 3.55), (-6.2, 3.55)], -12.2, -7.2); [s.box('white', u, -11.7, .5, .30, .30, 2.9) for u in np.linspace(-5.6, 5.6, 6)]; s.box('wood2', 0, -7.62, .6, 1.3, .12, 2.3)
        for u, z in ((-3, 1.2), (3, 1.2), (-2.6, 4.1), (2.6, 4.1), (0, 7.6)): s.box('lit', u, -7.56, z, 1.1, .10, 1.5)
        for v in (-4.4, 0, 4.4): [s.box('lit', q_ * 4.75, v - .4, z, .10, 1.1, 1.5) for z in (1.2, 4.0) for q_ in (-1,)]
        [s.box('wood', u, v, 9, .95, .95, 3.6) for u, v in ((-3.2, 4.4), (4.2, 0))]
    for (u, v), a, k in (((25, 24), 14, .94),):   # the barns
        x, y = uv(u, v)
        with at(s, x, y, Z(x, y) - .2, a, k):
            gable(s, 9.4, 18, 5.6, 4.8, 'wood', 'tin', .7); s.side('wood', [(-9.6, 0), (-4.6, 0), (-4.6, 5.2), (-9.6, 3.2)], -9, 9); s.side('tin', [(-10.4, 2.95), (-4.4, 5.35), (-4.4, 5.6), (-10.4, 3.2)], -9.6, 9.6); s.box('iron', 0, -9.02, 0, 4.4, .14, 4.6); s.box('white', 0, -9.06, 4.6, 5.0, .16, .3); [s.box('white', q_ * 2.35, -9.06, 0, .3, .16, 4.8) for q_ in (-1, 1)]; s.box('iron', 0, -9.04, 7, 1.3, .12, 1.4); [s.box('roof2', q_ * 3.0 * 1.0, v_, 7.35, .1, .1, .1) for q_ in (-1, 1) for v_ in ()]
    x, y = uv(-23, 0); bare(s, x, y, Z(x, y), 21, r, n=6)   # the oak
    tz = Z(x, y); d = np.array([.33, -.94, 0]); c0 = np.array([x, y, tz + 3.2]) + d * .74; e1, e2 = np.array([.94, .33, 0]), np.array([0, 0, 1.])
    for i, rr in enumerate((1.9, 1.5, 1.1, .7, .32)): a = np.linspace(0, 6.283, 28, False); v = c0 + d * (.05 + i * .02) + rr * (np.cos(a)[:, None] * e1 + np.sin(a)[:, None] * e2); s.m['ring1' if i % 2 == 0 else 'ring2'].add(np.vstack([v, c0 + d * (.05 + i * .02)]), [[i_, (i_ + 1) % 28, 28] for i_ in range(28)] + [[(i_ + 1) % 28, i_, 28] for i_ in range(28)])
    for u, v, h in ((-48, 30, 17), (14, 30, 16), (24, 44, 18), (-22, 40, 17), (58, 26, 16), (-60, 6, 15), (54, -20, 13)): x, y = uv(u, v); bare(s, x, y, Z(x, y), h, r)
    def fence(P):
        L = sg.LineString([uv(*c) for c in P]); n = int(L.length / 3); C = [L.interpolate(i / n, normalized=True).coords[0] for i in range(n + 1)]
        for i, c in enumerate(C): z = Z(*c); s.box('white', *c, z - .3, .24, .24, 1.7); i and [s.tube('white', [(*C[i - 1], Z(*C[i - 1]) + h), (*c, z + h)], .07, 4, cap=False) for h in (.45, .9, 1.3)]
    fence([(-110, -28), (-60, -14), (-18, -15)]); fence([(-10, -27), (22, -27), (62, -20), (92, -26)]); fence([(60, 22), (80, 40), (120, 54)])
    for u, v, a in ((-8, -21, 20), (30, -1, 120)): x, y = uv(u, v); 
    x, y = uv(24, 1)
    with at(s, x, y, Z(x, y) + .1, 150): suv(s, 'carA')
    x, y = uv(-19, -20)
    with at(s, x, y, Z(x, y) + .15, 30): suv(s, 'carB')
    for i in range(900):   # the woods round the fields
        u, v = r.uniform(-190, 190), r.uniform(20, 330); f = n1(u * .02 + 3, v * .02)
        if (v < 62 + 26 * f) or (abs(u - 78) < 60 and v < 120): continue
        x, y = uv(u, v); tree(s, 'leaf' if r.random() < .7 else 'leaf2', x, y, Z(x, y), r.uniform(2.4, 4.4), r.uniform(9, 15), r)
    lit, hot, z = s.shoot((*uv(-1, 5), 5), 232, spp=24 if q else 160, key=4.4, sky=.32, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.2, .8, (330, 330), .03)))

@place
def widow(q):
    # the Red Room: a works that never comes down. Hub, ring, arms with an engine at each end, held over the clouds
    s = Scene(); common(s); s.mat_('hull', .60, spec=.25); s.mat_('hull2', .30, spec=.3); s.mat_('dark', .09, spec=.2); s.mat_('lit', .8, emit=1.7); s.mat_('jet', 1, emit=3.2); s.mat_('cloud', .30, smooth=True); r = rnd(33); n1, n2, n3 = noise2(91), noise2(92, 6), noise2(93, 7)
    s.ground('cloud', lambda x, y: -205 + 34 * n1(x * .006, y * .006) + 26 * np.abs(n2(x * .013, y * .014)) + 11 * np.abs(n3(x * .035, y * .04)), -1100, 1100, -700, 1900, 900, 900); cyl = lambda k, R0, z0, z1, n=48, x=0, y=0: s.lathe(k, [(R0, z0), (R0, z1), (0, z1)], x, y, 0, n)
    def ringy(k, R0, R1, z0, z1, n=12): a = np.radians(np.linspace(0, 360, n, False) + 180 / n); s.poly(k, sg.Polygon(np.c_[R1 * np.cos(a), R1 * np.sin(a)], [np.c_[R0 * np.cos(a), R0 * np.sin(a)]]), z0, z1)
    s.lathe('hull', [(0, -84), (6, -82), (9, -60), (20, -44), (30, -26), (34, -10), (34, 4), (30, 6), (30, 12), (26, 14), (26, 26), (19, 30), (19, 44), (12, 48), (12, 60), (0, 60)], n=12); s.lathe('dark', [(34.4, -7), (34.4, -3)], n=12); s.lathe('lit', [(26.2, 17), (26.2, 19.4)], n=12); s.lathe('lit', [(19.2, 34), (19.2, 36)], n=12); s.lathe('lit', [(12.2, 52), (12.2, 54.5)], n=12)
    for i in range(24): a = math.radians(i * 15); s.tube('hull2', [(20.5 * math.cos(a), 20.5 * math.sin(a), -44), (34.8 * math.cos(a), 34.8 * math.sin(a), -9)], .7, 5)
    [s.tube('hull', [(x, y, 58), (x, y, 58 + h)], [w, w * .3], 6) for x, y, w, h in ((0, 0, 1.5, 44), (4.5, 2, .7, 26), (-4, -3, .7, 20), (2, -5, .6, 30))]; s.box('hull2', 0, 0, 74, 13, .8, .8, 30); s.box('hull2', 0, 0, 84, 9, .8, .8, 30); s.m['jet'].add(I1[0] * 1.3 + (0, 0, 103), I1[1])
    ringy('hull', 78, 92, -8, 0, 24); ringy('hull2', 80, 90, 0, 2.2, 24); ringy('dark', 83.4, 86.6, 2.2, 2.5, 24)
    for i in range(48): a = i * 7.5; c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); s.box('hull' if i % 3 else 'hull2', c * 81.8, w * 81.8, 2.2, 2.4, 7, r.uniform(1.5, 5), a); (i % 2) and s.box('lit', c * 92.4, w * 92.4, -5, .4, 5, 1.6, a)
    for j in range(6):   # the arms
        a = 60 * j + 14; c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); P = lambda u, v=0: (u * c - v * w, u * w + v * c); L = 156 if j % 3 != 1 else 146
        for o in (-5, 5): s.tube('hull', [(*P(28, o), 0), (*P(L - 18, o), -3)], 1.5, 6); s.tube('hull', [(*P(30, o), -18), (*P(L - 18, o), -11)], 1.2, 6)
        us = np.linspace(32, L - 20, 12)
        for i, (u0, u1) in enumerate(zip(us, us[1:])): [s.tube('hull2', [(*P(u0, o), -1.0 if i % 2 else -15), (*P(u1, o), -15 if i % 2 else -1.0)], .55, 4) for o in (-5, 5)]; s.tube('hull2', [(*P(u0, -5), -1), (*P(u1, 5), -1)], .45, 4)
        s.box('hull2', *P((28 + L) / 2 - 6), 1.2, L - 58, 5.4, .8, a); [s.box('hull', *P(u), 2, 11, 9, r.uniform(4, 8), a) for u in ((52, 108) if j % 2 else (60, 116))]; [s.box('lit', *P(u, -4.7), 4, 7, .3, 1.1, a) for u in ((52, 108) if j % 2 else (60, 116))]
        x, y = P(L); s.lathe('hull', [(17, -14), (21, -8), (21, 5), (18.6, 8), (17, 5), (17, -14)], x, y, -2, 40); s.lathe('dark', [(17, -9), (0, -9)], x, y, -2, 40); s.lathe('hull2', [(4.6, -12), (4.6, 6), (0, 8)], x, y, -2, 20); s.lathe('jet', [(16.4, -7), (12.6, -7)], x, y, -2, 40)
        for b in range(7): g = math.radians(b * 360 / 7 + j * 11); s.m['hull2'].quad(*[(x + d * math.cos(g + o), y + d * math.sin(g + o), zz) for d, o, zz in ((4, -.1, 1), (16.6, -.06, 0), (16.6, .16, 3.6), (4, .3, 4))])
        [s.tube('hull2', [(x + 21 * math.cos(g), y + 21 * math.sin(g), -8), (x + 21.6 * math.cos(g), y + 21.6 * math.sin(g), 4)], .8, 5) for g in np.linspace(0, 6.283, 14, False)]; s.lamp(x, y, -20, 5200)
    x, y = uv(58, -36)   # a landing deck, and a jet on it
    s.lamp(0, 0, 130, 14000)
    lit, hot, z = s.shoot((*uv(4, 0), 0), 1240, spp=24 if q else 160, key=4.2, sky=.26, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.15, .9, (1250, 800), .05)))

@place
def fury(q):
    # Washington: his car on its roof in the middle of the crossing, the police cars that weren't police, the smoke, and the hole he cut in the road to get away
    s = Scene(); common(s); s.mat_('road', .13, spec=.4); s.mat_('walk', .36); s.mat_('line', .72); s.mat_('stone', .62); s.mat_('stone2', .40); s.mat_('roof', .30); s.mat_('hot', 1, emit=5.); s.mat_('warm', .9, emit=1.5); s.mat_('car', .80, spec=.2); s.mat_('rubble', .34); r = rnd(44); n2 = noise2(5, 6)
    for i, (l, f, p_, b, t) in enumerate(((.18, .5, .42, .40, .62), (.12, .5, .30, .30, .40), (.16, .5, .50, .44, .74))): R, E = windows(120 + i, l, f, .06, p_, b, t, (.2, .8)); s.mat_(f'wall{i}', tex=R, etex=E)
    s.m['road'].quad((-400, -400, 0), (400, -400, 0), (400, 600, 0), (-400, 600, 0)); A = 9.; a_ = 24 - 14
    T = lambda u, v: tuple(Rz(a_)[:2, :2] @ np.array([u, v], float)); bx = lambda k, u, v, z, w, d, h, a=0: s.box(k, *T(u, v), z, w, d, h, a_ + a)
    for su in (-1, 1):
        for sv in (-1, 1):
            G = sg.box(*sorted((su * 11, su * 300))[:1], *sorted((sv * 10, sv * 300))[:1], *sorted((su * 11, su * 300))[1:], *sorted((sv * 10, sv * 300))[1:]).buffer(-4).buffer(4, 12); s.poly('walk', sa.rotate(G, a_, origin=(0, 0)), 0, .22)
            for i, (u0, u1) in enumerate(((16, 46), (49, 84), (87, 120))):
                for j, (v0, v1) in enumerate(((16, 48), (51, 86), (90, 130))):
                    if su > 0 and sv < 0 and i + j == 0: h = 0
                    h = [22, 27, 31, 18][int(r.integers(0, 4))] * (1 if sv > 0 else .62); P = [T(su * u, sv * v) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]; k = int(r.integers(0, 3)); s.prism(f'wall{k}', 'roof', P, 0, h, uv=(3.4, 3.9)); g = sg.Polygon(P); s.poly('stone', g.buffer(.5).difference(g.buffer(-.5)), h, h + 1.1); s.poly('stone', g.buffer(.35).difference(g.buffer(-.1)), 4.6, 5.3); [bx('kit' if r.random() < .5 else 'roof2', su * r.uniform(u0 + 5, u1 - 5), sv * r.uniform(v0 + 5, v1 - 5), h, r.uniform(2, 6), r.uniform(2, 6), r.uniform(1, 3)) for _ in range(5)]
    for sg_ in (-1, 1):
        for i in range(8): bx('line', -8.4 + i * 2.4, sg_ * 13, .02, 1.1, 3.6, .04); bx('line', sg_ * 14, -7.6 + i * 2.2, .02, 3.6, 1.0, .04)
        [bx('line', 0, sg_ * (20 + i * 7), .02, .25, 3.6, .04) for i in range(20)]; [bx('line', sg_ * (22 + i * 7), 0, .02, 3.6, .25, .04) for i in range(20)]
    x, y = T(-1, -1)   # his car, wheels up, still burning underneath
    with moved(s, Rz(38) @ np.diag([1.15, -1.15, -1.15]) @ np.array([[1, 0, 0], [0, math.cos(.12), -math.sin(.12)], [0, math.sin(.12), math.cos(.12)]]), (x, y, 2.15)):
        s.box('car', 0, 0, .42, 5.4, 2.1, .78); s.side('pane', [(-2.5, 1.15), (.95, 1.15), (.45, 1.75), (-2.35, 1.75)], -.95, .95); s.box('car', -.95, 0, 1.72, 2.9, 1.9, .1); s.box('iron', 0, 0, .28, 4.4, 1.2, .2); s.tube('stone', [(-2.2, .3, .26), (1.6, .3, .26)], .1, 6); [(s.tube('iron', [(u, v - .16, .40), (u, v + .16, .40)], .44, 16), s.tube('stone', [(u, v - .18, .40), (u, v + .18, .40)], .24, 12)) for u in (-1.7, 1.7) for v in (-.98, .98)]
    s.lamp(x, y - 3, 3, 900); hx, hy = T(1.8, -5.6); s.poly('hot', sg.Point(hx, hy).buffer(.95, 20).difference(sg.Point(hx, hy).buffer(.72, 20)), .02, .10); s.poly('iron', sg.Point(hx, hy).buffer(.72, 20), .0, .06); s.lamp(hx, hy, 1.6, 160)
    for i in range(210): t = r.uniform(0, 6.283); d = abs(r.normal(0, 6.5)) + 1.5; s.box('rubble' if r.random() < .7 else 'pane', x + d * math.cos(t), y + d * math.sin(t), .0, r.uniform(.08, .5), r.uniform(.08, .4), r.uniform(.05, .3), r.uniform(0, 90))
    for o in (-.85, .85): P = bez(T(-46, -1.5 + o), T(-26, -3 + o), T(-12, 3 + o), T(-3, 0 + o), n=24); s.poly('iron', sg.LineString(P).buffer(.18), .01, .05)   # the marks it left
    for u, v, a in ((-15, 4.5, -28), (-17.5, -4.6, 24), (12.5, 5.4, 205), (15, -4.8, 158), (3.5, 16.5, 262), (-4.4, -17, 80)):   # the cars that boxed him in
        with moved(s, Rz(a_ + a), (*T(u, v), 0)): s.box('car' if u < 13 else 'carB', 0, 0, .35, 4.9, 1.95, .7); s.side('pane', [(-1.7, 1.02), (1.1, 1.02), (.55, 1.55), (-1.25, 1.55)], -.86, .86); s.box('carB', -.35, 0, 1.53, 1.8, 1.7, .08); s.box('hot', -.3, -.45, 1.62, .4, .55, .16); s.box('hot', -.3, .45, 1.62, .4, .55, .16); [s.box('warm', 2.46, o, .6, .06, .36, .2) for o in (-.65, .65)]
        s.lamp(*T(u, v), 2.6, 120)
    for u, v in ((-13.4, 13), (13.4, 13), (-13.4, -13), (13.4, -13)): X = T(u, v); s.tube('iron', [(*X, 0), (*X, 6.4)], .13, 6); s.tube('iron', [(*X, 6.3), (*T(u * .55, v), 6.5)], .10, 5); s.box('iron', *T(u * .55, v), 5.4, .5, .5, 1.1, a_); s.m['hot'].add(I1[0] * .3 + (*T(u * .55, v), 6.1), I1[1])
    for u, v in ((-15, 30), (-15, 44), (15, 28), (15, 42), (15, 58), (-28, -15), (-42, -15), (30, 15), (44, 15), (-30, 15)): tree(s, 'leaf2', *T(u, v), .2, 2.2, 6.4, r)
    lit, hot, z = s.shoot((x, y, 1.5), 118, spp=24 if q else 160, key=2.6, sky=.30, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.2, .9, (170, 150), .03)))

@place
def hulk(q):
    # the university lawn: the ring road and its trees, the guns drawn up all round him, the two sound cannons with him caught where they meet
    s = Scene(); common(s); s.mat_('land', .26, smooth=True); s.mat_('road', .34); s.mat_('walk', .56); s.mat_('stone', .56); s.mat_('slate', .30); s.mat_('beam', .9, emit=.62); s.mat_('hot', 1, emit=4.5); s.mat_('warm', 1, emit=1.6); s.mat_('truck', .66, spec=.3); s.mat_('rust', .46, spec=.3); s.mat_('lit', .6, emit=1.); r = rnd(52); n1, n2 = noise2(101), noise2(102, 6); cr = [(0, 0, 6.5, 1.5)] + [(*uv(u, v), a, d) for u, v, a, d in ((-15, 9, 3.4, .9), (13, 13, 3., .8), (-9, -13, 2.6, .7), (21, -3, 2.8, .8), (-26, -3, 2.4, .6), (7, 24, 3., .8))]
    def land(x, y):
        z = .5 * n1(x * .02, y * .02) + .06 * n2(x * .4, y * .4)
        for a, b, w, d in cr: t = np.hypot(x - a, y - b) / w; z = z - d * np.exp(-t ** 2 * 1.4) + d * .55 * np.exp(-((t - 1.35) / .35) ** 2) * (1 + .4 * n2(x * .7, y * .7))
        t = np.hypot(x, y); return z + .34 * np.sin(t * 1.35) * np.exp(-((t - 15) / 8) ** 2)   # the sound going through the ground
    s.ground('land', land, -150, 150, -110, 210, 1000, 1000); Z = lambda x, y: float(land(np.array(x, float), np.array(y, float))); E = lambda a, b: sa.rotate(sa.scale(sg.Point(0, 0).buffer(1, 64), a, b, origin=(0, 0)), 24, origin=(0, 0)); s.poly('road', E(66, 47).difference(E(58, 39.5)), -1, .55); s.poly('walk', E(58, 39.5).difference(E(56.6, 38.1)), -1, .62); s.poly('walk', E(68, 49).difference(E(66, 47)), -1, .62)
    for u, v, u2, v2 in ((58, 3, 170, 10), (-58, -3, -190, -12), (10, 38, 20, 150)): s.poly('road', sg.LineString([uv(u, v), uv(u2, v2)]).buffer(3.6), -1, .5)
    def cone(p, h, w0, w1): p, h = np.array(p, float), np.array(h, float); d = h - p; n = np.array([-d[1], d[0], 0]); n /= np.linalg.norm(n); up = np.array([0, 0, 1.]); ts = np.linspace(.06, .93, 15); u = d / np.linalg.norm(d); L = np.linalg.norm(d); g = np.radians(np.linspace(-13, 13, 11)); [s.tube('beam', [p + (u * math.cos(b) + n * math.sin(b)) * L * t - (0, 0, 0) for b in g], .13 + .16 * t, 5, cap=False) for t in np.linspace(.12, .90, 13)]
    def hum(u, v, a, gun=0):
        x, y = uv(u, v)
        with at(s, x, y, Z(x, y) + .05, a, 1.25):
            s.box('truck', 0, 0, .55, 4.8, 2.1, .75); s.box('truck', -.7, 0, 1.3, 2.4, 1.9, .75); s.box('pane', -.7, 0, 1.45, 2.44, 1.7, .4); [s.tube('iron', [(q_, o - .18, .5), (q_, o + .18, .5)], .5, 12) for q_ in (-1.55, 1.55) for o in (-1.05, 1.05)]
            if gun == 2: s.tube('kit', [(-.8, 0, 2.0), (-.8, 0, 3.2)], .22, 8); M = moved(s, np.array([[0, 0, 1.], [0, 1, 0], [-1, 0, 0]]), (-.8, 0, 3.5));
            if gun == 2:
                with M: s.lathe('truck', [(0, -.5), (.6, -.4), (1.6, .3), (1.75, .5), (1.5, .34), (.4, -.1), (0, -.1)], n=24)
            elif gun == 1: s.tube('iron', [(-.7, 0, 2.2), (1.1, 0, 2.35)], .09, 6); s.lathe('truck', [(.55, 0), (.5, .3), (0, .32)], -.7, 0, 2.05, 12)
    for u, v in ((-36, -9), (31, -15)): x, y = uv(u, v); a = math.degrees(math.atan2(-y, -x)); hum(u, v, a, 2); c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); cone((x + c * 2, y + w * 2, 4.4), (0, 0, 2.0), 1.4, 3.8)
    for u, v in ((-29, 14), (-19, 25), (22, 23), (34, 9), (-14, -24), (14, -25), (-44, 6), (43, -3)): hum(u, v, math.degrees(math.atan2(-uv(u, v)[1], -uv(u, v)[0])) + r.uniform(-12, 12), 1)
    hum(-2, 27, 205); x, y = uv(17, 10)
    with moved(s, Rz(70) @ np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]]), (x, y, Z(x, y) + 1.3)): s.box('truck', 0, 0, .3, 5.6, 2.5, .9); s.box('truck', -.8, 0, 1.2, 2.8, 2.3, .9); [s.tube('iron', [(q_, o - .2, .3), (q_, o + .2, .3)], .6, 12) for q_ in (-1.8, 1.8) for o in (-1.2, 1.2)]
    s.lamp(x, y, 4, 500); x, y = uv(-9, 7)   # the steel sculpture he tore in half to use as shields
    for a, b, z0 in ((20, 6.4, 0), (140, 5.2, 0)):
        c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); P = np.array([(x + c * 1.5, y + w * 1.5), (x + c * b * 1.4, y + w * b * 1.4)]); n = np.array([-w, c]) * .1; [s.m['rust'].add([(*(P[0] + n * o), .2), (*(P[1] + n * o), .6), (*((P[0] * .35 + P[1] * .65) + n * o * 9), b * .92)], [(0, 1, 2), (2, 1, 0)]) for o in (-1, 1)]
    s.lamp(0, 0, 3.0, 1500); a_ = np.linspace(0, 6.283, 9, False)
    for i in range(420): d, t = abs(r.normal(0, 9)) + 1.2, r.uniform(0, 6.283); x, y = d * math.cos(t), d * math.sin(t); s.box('stone' if r.random() < .5 else 'land', x, y, Z(x, y), r.uniform(.1, .6), r.uniform(.1, .5), r.uniform(.08, .4), r.uniform(0, 90))
    for i in range(700):
        u, v = r.uniform(-140, 140), r.uniform(-70, 170); e = math.hypot(u / 72, v / 52)
        if e < 1.02 or (abs(v - .05 * u) < 7 and abs(u) > 58) or r.random() > .75: continue
        x, y = uv(u, v); tree(s, 'leaf' if r.random() < .6 else 'leaf2', x, y, .2, r.uniform(3, 5.2), r.uniform(8, 14), r)
    x, y = uv(-6, 14)
    with moved(s, Rz(-20), (x, y, 24)):   # the gunship overhead
        loft(s, 'truck', [[(u, w_ * math.cos(t), 1.2 + h_ * math.sin(t)) for t in np.linspace(0, 6.283, 12, False)] for u, w_, h_ in ((3.6, .1, .1), (3, .6, .7), (1.6, .9, 1.1), (-.8, .9, 1.1), (-2.2, .4, .5), (-7, .16, .2))]); s.box('truck', 0, 0, .9, 1.2, 4.6, .2); s.box('truck', -7, 0, 1, .7, .14, 1.7); s.box('truck', -6.8, 0, 1.2, .7, 2.2, .1); [s.box('iron', 0, 0, 2.7, 13.4, .34, .06, a) for a in (20, 110)]; s.m['hot'].add(I1[0] * .22 + (-7, 0, 2.9), I1[1])
    lit, hot, z = s.shoot((0, 0, 1), 246, spp=24 if q else 160, key=3.6, sky=.30, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.25, .8, (400, 360), .03)))

def helicarrier(s, k=1.):   # bow along +x, 420 long
    s.mat_('hull', .80, spec=.2); s.mat_('deck', .44, spec=.3); s.mat_('dark', .07); s.mat_('line', .92); s.mat_('jet', 1, emit=1.6); s.mat_('lit', .8, emit=1.8); s.mat_('kitL', .7)
    up = [(210, 17), (214, 0), (210, -17), (150, -24), (120, -44), (-40, -52), (-96, -52), (-150, -40), (-206, -34), (-210, 0), (-206, 34), (-150, 42), (-60, 46), (40, 44), (96, 30), (150, 24)]; low = lambda f, dz: [(x * (.97 if x < 0 else .95) * f, y * .74 * f, dz) for x, y in up]
    loft(s, 'hull', [low(.42, -52), low(.80, -40), low(.98, -22), [(x, y, -7) for x, y in up], [(x, y, 0) for x, y in up]]); G = sg.Polygon(up); s.poly('deck', G.buffer(-1.6), 0, .5); s.poly('hull', G.difference(G.buffer(-1.6)), 0, 1.4)
    for i in range(38): x = -196 + i * 10.6; y = G.intersection(sg.LineString([(x, -80), (x, 80)])).bounds; s.box('dark', x, y[1] - .1, -16, 5, 1.4, 5); s.box('lit' if i % 3 == 0 else 'hull', x, y[1] + .1, -5.6, 4, 1.4, 1.1)
    L = lambda P, w=.8, c='line': s.poly(c, sg.LineString(P).buffer(w, cap_style=2), .5, .62)
    for o in (-15, 15): L([(-190, o - 7), (206, o * .8)], .9)
    [L([(-186 + i * 14, -7), (-178 + i * 14, -6.8)], .8) for i in range(27)]
    for o in (-10, 10): L([(-140, -42 + o * .3), (112, 28 + o)], .8)
    [L([(-124 + i * 16, -40 + i * 16 * .275), (-116 + i * 16, -37.8 + i * 16 * .275)], .7) for i in range(14)]; L([(-198, -30), (-150, -36), (-96, -47), (-40, -47), (118, -40)], .6); L([(-198, 30), (-150, 37), (-60, 41), (38, 40)], .6)
    C = (66, -20); s.poly('deck', sg.Point(*C).buffer(24, 64), .62, .8); s.poly('line', sg.Point(*C).buffer(24, 64).difference(sg.Point(*C).buffer(22, 64)), .8, .95); flatmark(s, 'line', 'eagle1', 40, .8, C, -90, .15)
    s.box('hull', -66, 34, .5, 78, 14, 9); s.box('hull', -62, 35, 9.5, 58, 11, 8); s.box('dark', -62, 29.3, 12, 54, .5, 2.6); s.box('hull', -58, 35.5, 17.5, 40, 9, 7); s.box('lit', -58, 30.8, 20, 37, .5, 2.0); s.box('hull', -54, 36, 24.5, 20, 7, 7); s.box('lit', -54, 32.3, 27, 18, .5, 1.6); s.tube('hull', [(-54, 36, 31), (-54, 36, 54)], [1.4, .4], 8); s.box('hull', -54, 36, 42, .8, 13, .8); s.box('hull', -54, 36, 47, .8, 8, .8); s.lathe('hull', [(4.4, 0), (4.6, 1.4), (0, 2)], -76, 36, 17.5, 20); s.lathe('hull', [(3.2, 0), (3, 3), (0, 4)], -40, 36, 24.5, 20); [s.box('dark', -92 + i * 7, 26.8, 2.4, 4, .5, 4) for i in range(10)]
    for x, y in ((112, 74), (112, -84), (-118, 88), (-118, -96)):   # the four great fans
        sg_ = 1 if y > 0 else -1; s.poly('hull', sg.Polygon([(x - 26, sg_ * 30), (x + 26, sg_ * (22 if x > 0 else 30)), (x + 13, y), (x - 13, y)]), -16, -7); s.lathe('hull', [(34, -20), (39, -14), (39, 1), (36, 4), (33, 1), (33, -20), (34, -20)], x, y, -4, 56); s.lathe('dark', [(33, -14), (0, -14)], x, y, -4, 48); s.lathe('jet', [(32, -13), (25, -13)], x, y, -4, 48); s.lathe('hull', [(6.5, -18), (6.5, 0), (3, 4), (0, 5)], x, y, -4, 24)
        for b in range(9): g = b * 6.283 / 9 + x; s.m['kitL'].quad(*[(x + d * math.cos(g + o), y + d * math.sin(g + o), zz - 4) for d, o, zz in ((6, -.16, -2), (32.6, -.06, -4), (32.6, .13, 0), (6, .3, 2))])
        [s.box('hull', x, y, -5.5, 66, 2.2, 1.6, g) for g in (20, 80, 140)]
    for i, (x, y, a) in enumerate(((-168, -22, 60), (-150, -26, 60), (-132, -30, 60), (-168, 22, -60), (-150, 26, -60), (-20, -40, 60), (0, -41, 60), (20, -40, 60), (150, 13, -70), (170, 11, -70), (10, 33, -60), (28, 32, -60), (-100, -8, 10))): quinjet(s, x, y, .5, a, .78)
    for i in range(26): r = i * 37 % 90; s.box('kitL', -190 + i * 12 + r % 5, -45 + (i * 53 % 7) if i % 2 else 38 - (i * 31 % 5), .5, 3 + i % 3, 2, 1.6)
@place
def carrier(q):
    # the Helicarrier, up out of the sea on its four fans, water still coming off it
    s = Scene(); common(s); s.mat_('sea', .13, spec=.16, smooth=True); s.mat_('foam', .74, smooth=True); r = rnd(61); storm(s, 141, -150, 1.6, x=(-900, 900), y=(-700, 1500), foam=1.55, sc=1.9)
    with moved(s, Rz(24 - 20), (0, 0, 0)): helicarrier(s)
    lit, hot, z = s.shoot((*(Rz(4) @ np.array([22., -2, 0]))[:2], 0), 1420, spp=24 if q else 160, key=4.3, sky=.30, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.3, .8, (2000, 1500), .03)))

@place
def carol(q):
    # the video shop she fell into: one long low roof at night, the hole she left in it with the light coming up, the empty car park
    s = Scene(); common(s); s.mat_('roof', .44); s.mat_('wall', .74); s.mat_('tar', .17, spec=.5); s.mat_('line', .66); s.mat_('walk', .46); s.mat_('lit', .9, emit=2.2); s.mat_('strip', 1, emit=3.6); s.mat_('hole', .9, emit=2.8); s.mat_('beam', .8, emit=.5); s.mat_('tile', .46); r = rnd(71); n2 = noise2(6, 6)
    with moved(s, Rz(20), (0, 0, 0)):
        s.m['tar'].quad((-300, -300, 0), (300, -300, 0), (300, 400, 0), (-300, 400, 0)); hole = sg.Polygon([(rr * math.cos(t), rr * math.sin(t)) for t, rr in ((i * 6.283 / 26, 2.7 + (1.3 if i % 2 else 0) * r.uniform(.4, 1.3)) for i in range(26))]); hx, hy = 0, 2; H = sa.translate(hole, hx, hy)
        A = sg.box(-17, -11, 17, 15); s.poly('roof', A.difference(H), 5.8, 6.1); s.poly('wall', A.difference(A.buffer(-.5)), 0, 7.1); s.poly('wall', H.buffer(.10).difference(H), 4.9, 6.1); s.box('hole', 0, 2, 1.0, 14, 11, .1)
        for x0, x1, h, d in ((-62, -17.2, 5.2, 13), (17.2, 40, 5.4, 13.4), (40.2, 72, 6.6, 15)): B = sg.box(x0, -11, x1, d); s.poly('roof', B, 0, h, wall='wall'); s.poly('wall', B.difference(B.buffer(-.5)), h, h + 1.0)
        for x0, x1 in ((-61, -18), (-16, 16), (18, 39.4), (41, 71)):   # canopy, glass, and the light along it
            s.box('wall' if x0 != -16 else 'tile', (x0 + x1) / 2, -12.6, 3.7, x1 - x0, 3.4, 1.1); s.box('strip', (x0 + x1) / 2, -14.36, 3.72, x1 - x0 - 1, .10, .34); n = int((x1 - x0) / 3.2)
            for i in range(n): x = x0 + (i + .5) * (x1 - x0) / n; s.box('lit' if (x0 == -16 or r.random() < .35) else 'pane', x, -11.06, .3, (x1 - x0) / n - .3, .12, 3.0)
        s.box('walk', 5, -14.4, 0, 134, 5.4, .18); s.side('strip', [(-4.9, 5.6), (-4.5, 6.3), (-4.9, 7.0), (-4.5, 7.7), (-4.9, 8.4), (-4.5, 9.1), (-4.8, 9.6), (4.6, 10.2), (4.9, 9.5), (4.5, 8.8), (4.9, 8.1), (4.5, 7.4), (4.9, 6.7), (4.6, 6.1)], -14.7, -14.3)   # the sign, its ticket shape, tilted
        for x in np.arange(-60, 74, 3.1): s.box('line', x, -24, .01, .14, 5.4, .03); s.box('line', x, -40, .01, .14, 10.8, .03)
        for x, y, a in ((-39, -24, 90), (-14, -24, 88), (11, -24, 92), (30, -38, 270), (-26, -37.5, 90), (45, -24, 90), (48, -38, 90)): car(s, x, y, 0, a, r)
        for x in (-34, 2, 40): s.tube('iron', [(x, -31, 0), (x, -31, 8)], .13, 6); s.box('strip', x, -31, 8, 1.6, .5, .16); s.lamp(x, -31, 7.4, 420)
        for i in range(34): x, y = r.uniform(-60, 70), r.uniform(-8, 12); h = 5.2 if x < -17 else 6.1 if x < 17 else 5.4 if x < 40 else 6.6; (H.distance(sg.Point(x, y)) < 2.5 or min(abs(x + 17), abs(x - 17), abs(x - 40)) < 2.5) or (s.box('kit' if r.random() < .6 else 'wall', x, y, h, r.uniform(1, 3), r.uniform(1, 2.6), r.uniform(.6, 1.7)))
        for i in range(90): t, d = r.uniform(0, 6.283), 3.6 + abs(r.normal(0, 2.4)); s.box('wall', hx + d * math.cos(t), hy + d * math.sin(t), 6.1, r.uniform(.1, .9), r.uniform(.1, .6), r.uniform(.06, .4), r.uniform(0, 90))
        [s.tube('kit', [(hx + 2.4 * math.cos(t), hy + 2.4 * math.sin(t), 5.9), (hx + 3.6 * math.cos(t + .2), hy + 3.6 * math.sin(t + .2), r.uniform(6.6, 7.8))], .09, 4) for t in np.linspace(0, 6.283, 11, False)]
        s.lamp(hx, hy, 3.4, 900); s.lamp(hx, hy, 9.5, 260); s.box('tar', 5, 30, 0, 160, 7, .05); [s.box('wall', x, 46, 0, w, 17, h) for x, w, h in ((-60, 30, 7), (-24, 26, 9), (12, 34, 6), (52, 30, 8))]; [s.box('roof', x, 46, h, w - 1, 16, .3) for x, w, h in ((-60, 30, 7), (-24, 26, 9), (12, 34, 6), (52, 30, 8))]
        for x, y in ((-46, -32), (-46, 21), (-20, 22), (20, 22), (50, 24), (58, -32), (24, -46)): palm(s, 'leaf2', x, y, 0, r.uniform(11, 14), r)
    lit, hot, z = s.shoot((*(Rz(20) @ np.array([0, 2., 0]))[:2], 6), 262, spp=24 if q else 200, key=2.5, sky=.30, sun=(-.50, -.62, .72), scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.35, .8, (330, 260), .02)))

@place
def antman(q):
    # Pym's lab, full size on an empty lot in San Francisco: the fins, the wheels it rolls on, and the suitcase handle standing out of its roof
    s = Scene(); common(s); s.mat_('street', .13); s.mat_('walk', .40); s.mat_('line', .66); s.mat_('conc', .80); s.mat_('fin', .92); s.mat_('dark', .07, spec=.12); s.mat_('steel', .80, spec=.16, smooth=True); s.mat_('roof', .36); s.mat_('lot', .24); r = rnd(82)
    for i, (l, f, p_, b, t) in enumerate(((.10, .5, .36, .36, .46), (.12, .5, .28, .30, .30), (.14, .5, .44, .42, .58), (.10, .5, .20, .50, .38))): R, E = windows(140 + i, l, f, .06, p_, b, t, (.2, .8)); s.mat_(f'wall{i}', tex=R, etex=E)
    with moved(s, Rz(16), (0, 0, 0)):
        s.m['street'].quad((-500, -500, -.2), (500, -500, -.2), (500, 700, -.2), (-500, 700, -.2)); bw, bd, st = 78, 58, 15
        for i in range(-3, 4):
            for j in range(-2, 6):
                x0, y0 = i * (bw + st) - bw / 2, j * (bd + st) - bd / 2; s.poly('walk', sg.box(x0, y0, x0 + bw, y0 + bd).buffer(-3).buffer(3, 8), -.2, .1)
                if (i, j) == (0, 0): continue
                x = x0 + 3
                while x < x0 + bw - 8:
                    w = min(r.uniform(12, 24), x0 + bw - 3 - x)
                    for y, d in ((y0 + 3, bd / 2 - 5), (y0 + bd / 2 + 1, bd / 2 - 5)):
                        h = r.choice([9, 12, 15, 19, 24]) * (.55 if j < 0 else .9) ; k = int(r.integers(0, 4)); s.prism(f'wall{k}', 'roof', [(x, y), (x + w - .6, y), (x + w - .6, y + d), (x, y + d)], 0, h, uv=(2.8, 3.3)); g = sg.box(x, y, x + w - .6, y + d); s.poly('conc' if r.random() < .3 else 'roof', g.difference(g.buffer(-.4)), h, h + .8); [s.box('kit', x + r.uniform(2, max(2.1, w - 3)), y + r.uniform(2, d - 2), h, r.uniform(1, 3), r.uniform(1, 3), r.uniform(.8, 2)) for _ in range(2)]
                    x += w
        for i in range(-3, 4): xx = i * (bw + st) + (bw + st) / 2; [s.box('line', xx, y, -.19, .2, 3, .03) for y in np.arange(-150, 380, 7)]
        for j in range(-2, 6): yy = j * (bd + st) + (bd + st) / 2; [s.box('line', x, yy, -.19, 3, .2, .03) for x in np.arange(-300, 300, 7)]
        s.box('lot', 0, 0, .1, bw - 3, bd - 3, .1); w, d, h0, H = 44., 24., 3.4, 33.
        [s.tube('dark', [(x, y - 1.6, 2.0), (x, y + 1.6, 2.0)], 2.1, 28) or s.tube('steel', [(x, y - 1.75, 2.0), (x, y + 1.75, 2.0)], .9, 18) for x in (-17, 17) for y in (-9.6, 9.6)]; s.box('dark', 0, 0, 1.6, w - 6, d - 8, 2.2)
        s.box('conc', 0, 0, h0, w, d, 4.6); [s.box('dark', x, -d / 2 - .02, h0 + .5, 5.6, .16, 3.0) for x in np.linspace(-18, 18, 6)]; s.box('dark', 0, 0, h0 + 4.6, w - 1.4, d - 1.4, H - h0 - 6.2); s.box('conc', 0, 0, H - 1.8, w, d, 1.8); s.box('roof', 0, 0, H, w - 1.2, d - 1.2, .06); [s.box('conc', 0, 0, z, w - .7, d - .7, .55) for z in np.arange(h0 + 8.4, H - 3, 3.6)]
        for x in np.linspace(-w / 2 + .3, w / 2 - .3, 29): [s.box('fin', x, y, h0 + 4.6, .34, 1.0, H - h0 - 6.2) for y in (-d / 2, d / 2)]
        for y in np.linspace(-d / 2 + .3, d / 2 - .3, 16): [s.box('fin', x, y, h0 + 4.6, 1.0, .34, H - h0 - 6.2) for x in (-w / 2, w / 2)]
        for x in (-8.6, 8.6): s.tube('steel', [(x, 0, H), (x, 0, H + 11)], 1.05, 20); s.tube('steel', [(x, 0, H + 10), (x, 0, H + 21)], .78, 20); s.box('dark', x, 0, H, 4.4, 4.4, 1.0)   # the handle, pulled up
        s.tube('conc', [(-10.4, 0, H + 21.4), (10.4, 0, H + 21.4)], 1.9, 24); [s.tube('steel', [(q_ * 10.4, 0, H + 21.4), (q_ * 11.2, 0, H + 21.4)], 1.9, 24) for q_ in (-1, 1)]; s.box('steel', 0, 0, H + 21.0, 3.0, 3.8, .9)
        [s.box('kit', x, y, H, 3, 2.4, 1.6) for x, y in ((-16, 5), (-14, -6), (15, 6), (17, -5))]
        for i in range(60): v = r.random() < .5; k = int(r.integers(-2, 3)); u = r.uniform(-140, 140); off = 3.4 * (1 if r.random() < .5 else -1); car(s, *((k * (bw + st) + (bw + st) / 2 + off, u) if v else (u, k * (bd + st) + (bd + st) / 2 + off)), -.2, 90 if v else 0, r, True)
        for x, y in ((-34, -26), (-22, -26.5), (30, -26), (35, 12), (-35, 14), (-34, 25)): tree(s, 'leaf2', x, y, .1, 2.4, 6.5, r)
    lit, hot, z = s.shoot((0, 0, 38), 372, spp=24 if q else 160, key=4.4, sky=.32, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.15, .8, (460, 420), .03)))

def iso(s, k, f, lo, hi, n=150):   # a solid given by how far each spot is from its skin
    from skimage.measure import marching_cubes
    lo, hi = np.array(lo, float), np.array(hi, float); d = (hi - lo).max() / n; G = np.meshgrid(*[np.arange(a, b + d, d) for a, b in zip(lo, hi)], indexing='ij'); v, t, _, _ = marching_cubes(f(*G).astype(np.float32), 0., spacing=(d, d, d)); s.m[k].add(v + lo, t[:, ::-1]); return v + lo
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def ell(x, y, z, c, r): q = np.sqrt(((x - c[0]) / r[0]) ** 2 + ((y - c[1]) / r[1]) ** 2 + ((z - c[2]) / r[2]) ** 2); return (q - 1) * min(r)
def cap3(x, y, z, a, b, r0, r1=None):
    a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((x - a[0]) * d[0] + (y - a[1]) * d[1] + (z - a[2]) * d[2]) / d.dot(d), 0, 1); return np.sqrt((x - a[0] - d[0] * t) ** 2 + (y - a[1] - d[1] * t) ** 2 + (z - a[2] - d[2] * t) ** 2) - (r0 + ((r1 if r1 is not None else r0) - r0) * t)
def onto(face, up=(0, 0, 1.)):   # turns +x to look along `face`
    f = np.array(face, float); f /= np.linalg.norm(f); u = np.array(up, float); u -= f * f.dot(u); u /= np.linalg.norm(u); return np.c_[f, np.cross(u, f), u]

@place
def knowhere(q):
    # the severed head of something older than worlds, and the mining town that lives in it: lamps in the eyes, the mouth, and up the skull
    s = Scene(); common(s); s.mat_('bone', .62, smooth=True); s.mat_('lit', 1, emit=3.); s.mat_('dim', .9, emit=.9); s.mat_('steel', .40, spec=.2); s.mat_('rock', .42); r = rnd(91); n1, n2, n3 = noise2(191, 5), noise2(192, 6), noise2(193, 7)
    # x forward out of the face, y to its left, z up; about 100 high
    def skull(x, y, z):
        Y = np.abs(y); g = ell(x, y, z, (-9, 0, 20), (47, 35, 36)); g = smin(g, ell(x, y, z, (15, 0, 20), (26, 29, 26)), 10); g = smin(g, ell(x, Y, z, (30, 15, 13.5), (9.5, 14, 5.4)), 6)   # crown, forehead, brow
        g = smin(g, ell(x, Y, z, (25, 21, -7), (11.5, 8.5, 7)), 7); g = smin(g, cap3(x, Y, z, (20, 25, -5), (-14, 32, 1), 3.4, 3.0), 4); g = smin(g, ell(x, y, z, (24, 0, -13), (16, 16.5, 17)), 7)   # cheek, its arch, the upper jaw
        jaw = smin(cap3(x, Y, z, (-8, 27, -7), (-3, 22, -34), 5.4, 5.0), cap3(x, Y, z, (-3, 22, -34), (29, 8.5, -47), 5.2, 6.4), 5); jaw = smin(jaw, ell(x, y, z, (30, 0, -46), (9, 12, 7.5)), 6); g = np.minimum(g, jaw)
        g = smax(g, -ell(x, Y, z, (37, 14.2, 3.6), (17, 9.8, 8.6)), 2.4); nose = smax(ell(x, y, z, (43, 0, -7.4), (16, 6.4, 9.5)), -(np.abs(y) - .9 + np.clip(z + 9, 0, 9) * .0), .6); g = smax(g, -nose, 1.6)   # eyes, nose
        g = smax(g, -ell(x, Y, z, (3, 33, 1), (17, 7, 11)), 3); g = smax(g, -ell(x, y, z, (8, 0, -34), (24, 15, 9)), 3)   # temples, the mouth's inside
        th = np.arctan2(y, x - 14); t = np.abs(((th * 9.2) % 1) - .5); up_ = (z < -17) & (z > -31); lo_ = (z < -31) & (z > -43); g = np.where((up_ | lo_) & (x > 16), np.maximum(g, (.10 - t) * 7 * (np.abs(z + 31) < 10.5)), g); g = np.maximum(g, np.where(x > 6, 1.0 + .5 * n1(y * .3, 3) - np.abs(z + 31.2 + .02 * (x - 20)), -9))   # teeth, a gap
        g = np.maximum(g, -ell(x, y, z, (-52, 8, 8), (15, 15, 13)) * 1.0); w = n1(x * .09 + z * .05, y * .09 - z * .07) + .6 * n2(x * .2 - z * .13, y * .2 + z * .16); return g + .8 * w + .35 * n3(x * .5 + z * .3, y * .5 - z * .4)
    F = onto((.42 * .329 - .05 + .02, -.80, .30)); F = onto(tuple(np.array([.329, -.739, .588]) * .80 + np.array([-.9135, -.4067, 0]) * .50 + np.array([0, 0, -.10])), (0, 0, 1.)); K = 1.0
    with moved(s, F * K, (0, 0, 0)):
        V = iso(s, 'bone', skull, (-60, -44, -58), (60, 44, 60), 110 if q else 230)
        Y = np.abs(V[:, 1]); eye = (np.hypot((Y - 14.2) / 9.5, (V[:, 2] - 3.6) / 8.4) < 1.0) & (V[:, 0] < 33) & (V[:, 0] > 14); nose = (Y < 6) & (np.abs(V[:, 2] + 8) < 8) & (V[:, 0] < 36) & (V[:, 0] > 22); mouth = (np.abs(V[:, 2] + 32) < 7) & (V[:, 0] > 2) & (V[:, 0] < 30) & (Y < 15); crown = (V[:, 2] > 26) & (n2(V[:, 0] * .12, V[:, 1] * .12) > .32); side = (Y > 24) & (np.abs(V[:, 2] - 2) < 12) & (V[:, 0] > -12) & (V[:, 0] < 18)
        for m, n, k0, a in ((eye, 300, 'lit', .34), (nose, 50, 'lit', .3), (mouth, 260, 'lit', .32), (crown, 210, 'dim', .30), (side, 120, 'dim', .3)):
            I = np.flatnonzero(m)
            for i in (r.choice(I, min(n, len(I)), False) if len(I) else ()): s.m[k0 if r.random() < .6 else 'dim'].add(I1[0] * a * r.uniform(.4, 1.2) + V[i], I1[1])
        for y_ in (-14.2, 14.2): s.lamp(26, y_, 3, 900)
        s.lamp(16, 0, -33, 1200); s.lamp(8, 6, -30, 500)
        for i in range(90):   # the works bolted to it: towers, gantries, tanks
            I = np.flatnonzero(crown | side); v = V[r.choice(I)]; c = np.array([0, 0, 15.]); n = (v - c) / np.linalg.norm(v - c); h = r.uniform(1.5, 6.5) if r.random() < .8 else r.uniform(8, 13); s.tube('steel', [v - n, v + n * h], [r.uniform(.5, 1.5), r.uniform(.3, .9)], 6); r.random() < .5 and s.m['lit'].add(I1[0] * .32 + v + n * (h + .3), I1[1])
        for a, b in (((36, -24, 14), (40, 22, 16)), ((30, 22, -9), (35, 12, -46)), ((30, -22, -9), (34, -12, -46))): a, b = np.array(a, float), np.array(b, float); s.tube('steel', [a + (b - a) * t + np.array([1.5 * math.sin(math.pi * t) * 2, 0, 0]) for t in np.linspace(0, 1, 12)], .45, 5)
    for i in range(420):   # what broke off, drifting
        d = np.array([r.normal(0, 95), r.normal(0, 95), r.normal(-40, 30)]); R0 = np.linalg.norm(d); 
        if R0 < 62: continue
        k = r.uniform(.4, 2.2) if r.random() < .93 else r.uniform(3, 6); v = I1[0] * k * (1 + .5 * r.random((len(I1[0]), 1))) * r.uniform(.6, 1.3, 3); s.m['rock'].add(v + d, I1[1])
    for i in range(16):   # ships in and out of the eye
        t = i / 16; e = F @ np.array([44 + 90 * t, 14 + 40 * t * t, 4 - 18 * t]) + r.normal(0, 1.2, 3); s.m['lit'].add(I1[0] * .5 + e, I1[1])
    lit, hot, z = s.shoot(tuple(F @ np.array([20., 6, 4])), 780, spp=24 if q else 160, key=4.6, sky=.16, sun=(-.70, -.45, .62), scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.15, .9, (1100, 700), .02)))

@place
def spidey(q):
    # Liberty Island on that night: the statue inside its scaffolding, the great round shield they had put in her hand
    s = Scene(); common(s); s.mat_('sea', .10, spec=.14, smooth=True); s.mat_('foam', .4, smooth=True); s.mat_('cop', .84, smooth=True); s.mat_('stone', .60); s.mat_('stone2', .44); s.mat_('land', .20); s.mat_('path', .42); s.mat_('pole', .50); s.mat_('plank', .74); s.mat_('gold', .92, spec=.18, smooth=True); s.mat_('gold2', .34, spec=.3, smooth=True); s.mat_('hot', 1, emit=3.4); r = rnd(101); n1, n2, n3 = noise2(201), noise2(202, 6), noise2(203, 7)
    storm(s, 171, -9, .28, x=(-420, 420), y=(-300, 700), foam=1.2, sc=.8); I_ = sg.Polygon([uv(u, v) for u, v in ((-120, -40), (-70, -66), (0, -72), (84, -60), (150, -20), (190, 40), (150, 84), (60, 80), (-40, 66), (-110, 20))]).buffer(20, 8).buffer(-6); s.poly('land', I_, -12, 0, wall='stone2'); s.poly('path', I_.difference(I_.buffer(-5)), 0, .3)
    A = [math.radians(24 - 90 + i * 360 / 11) for i in range(11)]; star = sg.Polygon([(rr * math.cos(a), rr * math.sin(a)) for i in range(22) for a, rr in ((A[0] + i * math.pi / 11, 45 if i % 2 == 0 else 29),)]); s.poly('stone2', star, 0, 9, wall='stone'); s.poly('stone', star.difference(star.buffer(-1.4)), 9, 10.4); s.poly('path', star.buffer(9).difference(star.buffer(4)), 0, .25); a_ = 24.
    P0 = np.array([0., 0, 0]); bx = lambda k, w, z0, z1: s.box(k, 0, 0, z0, w, w, z1 - z0, a_)
    bx('stone', 28, 9, 13); bx('stone', 21, 13, 17); bx('stone', 19, 17, 40); bx('stone2', 19.3, 25, 29); [s.box('stone', *(Rz(a_ + g)[:2, :2] @ np.array([u, -9.7])), 24.5, 1.5, .8, 5.5, a_ + g) for g in (0, 90, 180, 270) for u in (-7.4, -3.7, 0, 3.7, 7.4)]; bx('stone', 22, 40, 42.4); bx('stone2', 17, 42.4, 45)
    # she faces the camera's left a little: x to her right hand as we see it, -y out of her front
    def woman(x, y, z):
        th = np.arctan2(y, x); R = np.hypot(x / 1.0, y / .86); prof = np.interp(z, [0, 1, 8, 16, 22, 27, 30, 32.4, 34], [7.4, 7.3, 6.5, 5.9, 5.5, 5.3, 5.0, 3.4, 1.6]); fold = .34 * np.sin(th * 13 + .22 * z + 1.2 * np.sin(z * .13 + th)) + .20 * np.sin(th * 23 - .3 * z); sash = .55 * np.exp(-((z - 24 - 5.4 * np.sin(th + 2.2)) / 1.5) ** 2) - .4 * np.exp(-((z - 26.4 - 5.4 * np.sin(th + 2.2)) / .9) ** 2)
        b = (R - prof - fold * np.clip((33 - z) / 8, 0, 1) - sash) * .72; b = np.maximum(b, np.maximum(-z, z - 34)); b = smin(b, ell(x, y, z, (3.4, .2, 30.4), (3.2, 3.0, 2.6)), 1.6); b = smin(b, ell(x, y, z, (-3.4, 0, 30.6), (3.2, 3.0, 2.7)), 1.6); b = smin(b, cap3(x, y, z, (0, -.2, 31), (0, -.5, 36), 1.9, 1.7), 1.0)
        h = ell(x, y, z, (0, -.7, 37.6), (2.25, 2.6, 3.1)); h = smin(h, ell(x, y, z, (0, .9, 37.8), (2.6, 2.4, 2.6)), .8); h = smin(h, ell(x, y, z, (0, -3.1, 37.2), (.42, .6, 1.0)), .4); h = smax(h, -ell(np.abs(x), y, z, (.95, -3.2, 38.0), (.6, .7, .42)), .3); b = smin(b, h, .5)
        ra = cap3(x, y, z, (-4.0, -.2, 31.2), (-6.0, -.6, 38.2), 2.0, 1.55); ra = smin(ra, cap3(x, y, z, (-6.0, -.6, 38.2), (-6.4, -1.2, 45.6), 1.5, .95), .6); b = smin(b, ra, 1.2)   # the arm held up
        la = cap3(x, y, z, (4.6, -.2, 30), (6.2, -2.0, 24.4), 1.9, 1.6); la = smin(la, cap3(x, y, z, (6.2, -2.0, 24.4), (4.4, -5.6, 26.0), 1.6, 1.0), .8); b = smin(b, la, 1.0); X, Y_, Z_ = x - 5.4, y + 5.8, z - 28; c, w = math.cos(.35), math.sin(.35); X, Y_ = X * c + Y_ * w, -X * w + Y_ * c; Y_, Z_ = Y_ * .94 + Z_ * .34, -Y_ * .34 + Z_ * .94; tb = np.maximum(np.maximum(np.abs(X) - 2.1, np.abs(Y_) - .45), np.abs(Z_) - 3.6); return np.minimum(b, tb)
    B = Rz(24 + 14); K = 1.0; T0 = np.array([0, 0, 45.])
    with moved(s, B * K, T0):
        iso(s, 'cop', woman, (-10, -10, -.5), (10, 10, 48), 130 if q else 300); s.lathe('cop', [(2.75, 0), (3.0, .35), (3.0, .9), (2.7, 1.1)], 0, .0, 39.2, 32)
        for g in np.radians(np.linspace(-150, -30, 7) * 1.0 + 0): c, w = math.cos(g), math.sin(g); s.tube('cop', [(2.6 * c, 2.6 * w + .2, 40.0), (6.6 * c * 1.0, 3.9 * w + .2, 43.6 + 2.2 * abs(w))], [.34, .05], 6)
    M = onto(tuple(np.array([.329, -.739, .588]) * .90 + np.array([-.9135, -.4067, 0]) * .30)); R9 = np.c_[M[:, 1], M[:, 2], M[:, 0]]; hand = B @ np.array([-6.4, -1.2, 46.]) + T0; C = hand + np.array([0, 0, 6.4]) + M[:, 0] * 1.4   # the shield: its face to us
    with moved(s, R9, C):
        sph = lambda rr: 1.9 * (1 - (rr / 9.) ** 2)
        for k_, a, b in (('gold', 7.1, 9.0), ('gold2', 5.2, 7.1), ('gold', 3.3, 5.2), ('gold2', 0, 3.3)): s.lathe(k_, [(rr, sph(rr)) for rr in np.linspace(b, max(a, 0), 8)], n=96)
        s.lathe('gold', [(9.0, 0), (9.2, -.3), (8.8, -.5)], n=96); st = sg.Polygon([(rr * math.sin(t), rr * math.cos(t)) for i in range(10) for t, rr in ((i * math.pi / 5, 3.2 if i % 2 == 0 else 1.24),)]); s.poly('gold', st, 1.6, 2.25)
    s.tube('pole', [hand - (0, 0, 1), C - M[:, 0] * .6], .6, 8)
    def scaf(x0, x1, y0, y1, z0, z1, nx, ny, dz):   # poles, rails, boards, braces
        X, Y_ = np.linspace(x0, x1, nx), np.linspace(y0, y1, ny); on = [(x, y) for x in X for y in Y_ if x in (X[0], X[-1]) or y in (Y_[0], Y_[-1])]; [s.tube('pole', [(x, y, z0), (x, y, z1 + r.uniform(0, 2))], .13, 4, cap=False) for x, y in on]
        for z in np.arange(z0 + dz, z1 + .1, dz):
            for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))): s.tube('pole', [(*a, z), (*b, z)], .11, 4, cap=False); s.tube('pole', [(*a, z + 1), (*b, z + 1)], .07, 4, cap=False)
            for q_, (w, d) in (((x0 + x1) / 2, (x1 - x0, 1.5)),): s.box('plank', q_, y1 - .8, z - .12, w, d, .16)
            for x in (x0 + .8, x1 - .8): s.box('plank', x, (y0 + y1) / 2, z - .12, 1.5, y1 - y0, .16)
        for i, x in enumerate(X[:-1]): [s.tube('pole', [(x if (i + j) % 2 else X[i + 1], y0, z), (X[i + 1] if (i + j) % 2 else x, y0, z + dz)], .08, 4, cap=False) for j, z in enumerate(np.arange(z0, z1 - .1, dz))]
    with moved(s, B, T0): scaf(-10.6, 10.6, -9.6, 9.6, -4, 27.5, 6, 5, 3.9); scaf(-12.4, -1.2, -4.6, 4.6, 27.5, 47, 4, 3, 3.9); scaf(2.6, 10.6, -5, 6, 27.5, 35.5, 3, 3, 3.9); [s.lamp(x, y, z, p_) for x, y, z, p_ in ((-9, -9, 6, 260), (9, -9, 16, 260), (0, -10, 28, 320), (-12, -5, 44, 240), (8, -7, 33, 200))]; [s.box('hot', x, y, z, .7, .3, .5) for x, y, z in ((-10.6, -9.8, 8), (10.6, -9.8, 16), (0, -9.8, 24), (-12.4, -4.8, 43.5), (10.6, -5.2, 35.6), (2, -9.8, 4.2), (-6, -9.8, 16))]
    x, y = uv(30, 10)   # the crane
    for z in np.arange(0, 104, 3.0): [s.tube('pole', [(x + a, y + b, z), (x + c, y + d, z + 3)], .16, 4, cap=False) for a, b, c, d in ((-1, -1, -1, -1), (1, -1, 1, -1), (1, 1, 1, 1), (-1, 1, -1, 1), (-1, -1, 1, -1), (1, 1, -1, 1), (1, -1, 1, 1), (-1, 1, -1, -1))]
    e = np.array([*uv(-1, 0), 0]) / 1.; D = np.array([.80, .60, 0]); [s.tube('pole', [np.array([x, y, 104 + h]) - D * 16, np.array([x, y, 104 + h * .4]) + D * 40], .26, 5) for h in (0, 2.4)]; [s.tube('pole', [np.array([x, y, 104]) + D * t, np.array([x, y, 105.6]) + D * (t + 1.6)], .1, 4) for t in np.arange(-15, 38, 3.2)]; s.box('stone', *(np.array([x, y]) - D[:2] * 14), 101.5, 4, 2, 3, 38); s.box('kit', x, y, 101, 2.6, 2.6, 2.6, 20); s.m['hot'].add(I1[0] * .5 + (x, y, 108), I1[1]); s.tube('pole', [np.array([x, y, 104]) + D * 26, np.array([x, y, 92]) + D * 26], .07, 4)
    for i in range(330):
        u, v = r.uniform(-135, 195), r.uniform(-84, 96); x, y = uv(u, v); g = sg.Point(x, y)
        if not I_.buffer(-9).contains(g) or star.distance(g) < 12 or (abs(u - .1 * v) < 9 and v > 0): continue
        tree(s, 'leaf' if r.random() < .6 else 'leaf2', x, y, 0, r.uniform(2.4, 4.2), r.uniform(7, 11), r)
    s.poly('path', sg.LineString([uv(0, 50), uv(0, 90)]).buffer(6), 0, .3); [s.box('stone2', *uv(u, v), 0, 26, 12, 6, 24) for u, v in ((66, 40), (104, 30))]; [s.box('hot', *uv(u, v), .4, .5, .5, .8) for t in np.linspace(0, 6.283, 44, False) for u, v in ((62 * math.cos(t), 58 * math.sin(t)),)]
    lit, hot, z = s.shoot((*(hand[:2] * .45), 75), 455, spp=24 if q else 200, key=3.9, sky=.26, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.45, .8, (560, 420), .02)))

@place
def wakanda(q):
    # the Golden City under its shield: the river, the palace with its two towers, the round towers with their woven crowns
    s = Scene(); common(s); s.mat_('land', .24, smooth=True); s.mat_('river', .10, spec=.5); s.mat_('gold', .74, spec=.12, smooth=True); s.mat_('gold2', .52, smooth=True); s.mat_('dk', .14); s.mat_('thatch', .40, smooth=True); s.mat_('path', .46); s.mat_('lit', .9, emit=1.7); s.mat_('net', 1, emit=1.05); s.mat_('net2', 1, emit=.075); s.mat_('low', .44); r = rnd(111); n1, n2 = noise2(211), noise2(212, 6)
    riv = np.array([uv(u, v) for u, v in bez((-520, -120), (-260, -190), (-180, 20), (-40, -96), n=60) + bez((-40, -96), (110, -210), (190, -60), (520, -150), n=60)[1:]]); RL = sg.LineString(riv); RB = RL.buffer(30)
    from scipy.spatial import cKDTree
    KT = cKDTree(np.array([RL.interpolate(t, normalized=True).coords[0] for t in np.linspace(0, 1, 900)]))
    def land(x, y): d = KT.query(np.c_[np.ravel(x), np.ravel(y)])[0].reshape(np.shape(x)); h = np.hypot(x, y); return -9 * (1 - np.clip((d - 26) / 12, 0, 1)) + 3 * n1(x * .01, y * .01) * np.clip((d - 30) / 60, 0, 1) + np.clip((h - 330) / 400, 0, 1) ** 1.3 * (150 + 90 * n2(x * .006, y * .006)) * (d > 40)
    s.ground('land', land, -1100, 1100, -700, 1700, 800, 800); s.m['river'].quad((-1100, -700, -4), (1100, -700, -4), (1100, 1700, -4), (-1100, 1700, -4)); Z = lambda x, y: float(land(np.array([x]), np.array([y]))[0])
    def tw(x, y, R, h, kind, a=0):   # one tower: a waisted drum, its bands of light, its crown
        z0 = Z(x, y) - 2; k = 'gold' if kind != 1 else 'gold2'; w = lambda t: R * (1 - .26 * math.sin(math.pi * min(1, t * 1.12)) + .10 * t); T_ = np.linspace(0, 1, 14); s.lathe(k, [(w(t), h * t) for t in T_], x, y, z0, 40)
        n = max(3, int(h / 11)); [s.lathe('dk', [(w(t) + .16, h * t - 1.5), (w(t) + .16, h * t + 1.5)], x, y, z0, 40) for t in np.linspace(.14, .92, n)]; [s.lathe('lit', [(w(t) + .3, h * t - .6), (w(t) + .3, h * t + .6)], x, y, z0, 40) for t in np.linspace(.14, .92, n)[::2]]
        for g in np.linspace(0, 6.283, 12, False): s.tube(k, [(x + (w(t) + .3) * math.cos(g), y + (w(t) + .3) * math.sin(g), z0 + h * t) for t in T_[1:]], .5, 4)
        top = z0 + h
        if kind == 0: s.lathe('thatch', [(w(1) * 1.24, -1), (w(1) * 1.26, .5), (w(1) * .78, R * .75), (w(1) * .34, R * 1.35), (0, R * 2.1)], x, y, top, 40); [s.lathe('gold', [(w(1) * c + .2, zz), (w(1) * c + .2, zz + .8)], x, y, top, 40) for c, zz in ((1.25, -1), (.80, R * .72), (.36, R * 1.31))]; s.tube('gold', [(x, y, top + R * 2), (x, y, top + R * 3.1)], [.7, .15], 6)
        elif kind == 1: s.lathe('gold', [(w(1), 0), (w(1) * 1.5, R * .5), (w(1) * 1.56, R * .7), (w(1) * 1.3, R * .8), (0, R * .8)], x, y, top, 48); s.lathe('lit', [(w(1) * 1.54, R * .52), (w(1) * 1.57, R * .64)], x, y, top, 48); [tree(s, 'leaf2', x + w(1) * .8 * math.cos(g), y + w(1) * .8 * math.sin(g), top + R * .8, 2.6, 5, r) for g in np.linspace(0, 6.283, 7, False)]
        else: s.lathe('gold', [(w(1), 0), (w(1) * .9, R * .5), (w(1) * .5, R * 1.3), (.6, R * 3), (0, R * 3.3)], x, y, top, 40)
    def P_(u, v): return uv(u, v)
    # the palace: two leaning towers on one great plinth, the bridge between them
    with moved(s, np.eye(3) * 1.38, (0, 0, 0)):
        s.poly('path', sg.Point(0, 0).buffer(62, 48), -4, 5); s.poly('gold2', sg.Point(0, 0).buffer(46, 48), 5, 11); s.poly('gold', sg.Point(0, 0).buffer(46, 48).difference(sg.Point(0, 0).buffer(43.6, 48)), 11, 13); s.poly('gold', sa.rotate(sg.box(-34, -13, 34, 13).buffer(5), 24), 11, 30); s.poly('lit', sa.rotate(sg.box(-34, -13, 34, 13).buffer(5.3), 24).difference(sa.rotate(sg.box(-34, -13, 34, 13).buffer(5), 24)), 23, 25)
        for q_ in (-1, 1):
            base = np.array([*uv(q_ * 23, 0), 28]); tip = np.array([*uv(q_ * 15.5, 0), 128]); n = 26; R = []
            for t in np.linspace(0, 1, n): c = base + (tip - base) * t; w = 13.5 * (1 - .34 * t - .22 * math.sin(math.pi * t)); R.append([c + np.array([*(U_ * w * .86 * math.cos(g) + V_ * w * math.sin(g)), 0]) for g in np.linspace(0, 6.283, 28, False)])
            loft(s, 'gold', R); [s.tube('lit', [*np.array(R[i]) * 1.0, R[i][0]], .55, 4, cap=False) for i in range(3, 24, 4)]; [s.tube('gold2', [R[i][g] for i in range(n)], .7, 4) for g in range(0, 28, 4)]
            x, y = tip[:2]; s.lathe('thatch', [(10.5, -1), (10.7, .8), (7, 6), (3.4, 12), (0, 24)], x, y, 128, 36); s.lathe('gold', [(10.9, -1), (10.9, .9)], x, y, 128, 36); s.tube('gold', [(x, y, 150), (x, y, 164)], [.7, .12], 6)
        s.box('gold', 0, 0, 84, 26, 10, 8, 24); s.box('lit', *uv(0, -5.2), 87, 22, .4, 2, 24); s.lathe('gold', [(9, 0), (9.4, 1), (6, 5), (0, 7)], 0, 0, 92, 32)
    spots = [(-118, 34, 15, 86, 0), (-86, 98, 13, 70, 1), (108, 44, 16, 104, 0), (128, 112, 14, 74, 2), (40, 116, 15, 90, 1), (-34, 128, 14, 112, 0), (-154, 104, 12, 60, 2), (176, 34, 13, 66, 1), (-190, 22, 11, 48, 0), (10, 196, 15, 86, 2), (-104, 184, 13, 66, 0), (110, 196, 13, 92, 0), (210, 128, 13, 58, 0), (104, -40, 9, 34, 1), (-100, -30, 9, 38, 1), (232, 0, 10, 40, 0)]
    for u, v, R, h, k in spots: tw(*P_(u, v), R, h, k)
    C = [sg.Point(*P_(u, v)).buffer(R * 1.7) for u, v, R, h, k in spots] + [sg.Point(0, 0).buffer(88)]; hs = so.unary_union(C)
    for i in range(900):   # the streets between: low round houses, gardens
        u, v = r.uniform(-300, 320), r.uniform(-250, 330); x, y = P_(u, v); g = sg.Point(x, y); d = math.hypot(u, v)
        if d > 318 or RB.distance(g) < 8 or hs.distance(g) < 5: continue
        z0 = Z(x, y) - 1
        if r.random() < .52: R = r.uniform(3.4, 7); h = r.uniform(5, 17) * (1.3 - d / 420); s.lathe('low', [(R, 0), (R * .94, h), (R * 1.14, h + .3), (R * .5, h + R * .5), (0, h + R * .85)], x, y, z0, 16); r.random() < .5 and s.lathe('lit', [(R + .1, h * .5), (R + .1, h * .5 + .8)], x, y, z0, 16)
        else: tree(s, 'leaf' if r.random() < .6 else 'leaf2', x, y, z0, r.uniform(3, 6), r.uniform(6, 11), r)
    for i in range(500):
        u, v = r.uniform(-700, 700), r.uniform(-330, 900); x, y = P_(u, v)
        if math.hypot(u, v) < 332 or RB.distance(sg.Point(x, y)) < 6: continue
        tree(s, 'leaf', x, y, Z(x, y), r.uniform(6, 11), r.uniform(12, 20), r)
    a, b = P_(-24, -60), P_(-34, -150); s.poly('path', sg.LineString([a, b]).buffer(5), -1, 2.4); [s.tube('gold', [(*(np.array(a) + (np.array(b) - a) * t + np.array([.9, .4]) * o), 2 + 12 * math.sin(math.pi * t)) for t in np.linspace(0, 1, 16)], .7, 5) for o in (-5, 5)]
    R0 = 322.   # the shield: a dome of six-sided panes, faint, bright where it meets the ground
    H, dz = R0 * .80, 0; rows = 13
    for i in range(rows):
        e0 = math.radians(3 + i * 6.5); m = max(6, int(round(56 * math.cos(e0)))); 
        for j in range(m):
            f = lambda e, a: np.array([R0 * math.cos(e) * math.cos(a), R0 * math.cos(e) * math.sin(a), H * math.sin(e) - 4]); w = 2 * math.pi / m; a = (j + (i % 2) * .5) * w; h_ = math.radians(6.5); hx = [f(e0 + h_ * v_, a + w * u_) for u_, v_ in ((0, .66), (.5, .33), (.5, -.33), (0, -.66))]
            s.tube('net' if i < 1 else 'net2', hx, .5 if i < 1 else .26, 3, cap=False)
    s.lathe('net', [(R0 + 1.5, -6), (R0 + 1.5, -1)], 0, 0, 0, 120)
    lit, hot, z = s.shoot((0, 0, 104), 1340, spp=24 if q else 160, key=4.6, sky=.30, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.3, .6, (1700, 1000), .03)))

@place
def wanda(q):
    # Westview inside the Hex: six walls of light, the picture's own lines running round them, the town going about its evening
    s = Scene(); common(s); s.mat_('land', .20, smooth=True); s.mat_('out', .13, smooth=True); s.mat_('road', .15); s.mat_('walk', .46); s.mat_('white', .82); s.mat_('wood', .56); s.mat_('tin', .44); s.mat_('slate', .30); s.mat_('brick', .40); s.mat_('lit', .9, emit=2.4); s.mat_('wall', 1, emit=1.5); s.mat_('wall2', 1, emit=.42); s.mat_('base', 1, emit=3.0); s.mat_('tent', .66); r = rnd(121); n1 = noise2(221); R0 = 172.; hexa = lambda k=1.: np.array([(R0 * k * math.cos(math.radians(24 + 60 * i)), R0 * k * math.sin(math.radians(24 + 60 * i))) for i in range(6)]); HX = sg.Polygon(hexa())
    s.m['out'].quad((-900, -900, -.5), (900, -900, -.5), (900, 1400, -.5), (-900, 1400, -.5)); s.poly('land', HX, -.5, 0)
    T = lambda u, v: uv(u, v); bx = lambda k, u, v, z, w, d, h, a=0: s.box(k, *T(u, v), z, w, d, h, 24 + a); inn = HX.buffer(-7); roads = [((-190, 0), (190, 0)), ((0, -190), (0, 190)), ((-190, 62), (190, 62)), ((-190, -60), (190, -60)), ((-74, -170), (-74, 170)), ((74, -170), (74, 170))]; RD = so.unary_union([sg.LineString([T(*a), T(*b)]).buffer(4.2) for a, b in roads]).intersection(HX); s.poly('walk', RD.buffer(1.7).intersection(HX), 0, .16); s.poly('road', RD, .0, .22)
    s.poly('road', sg.LineString([T(150, 0), T(620, 26)]).buffer(4.4), -.5, .05); [bx('walk', u, 0, .22, 2.6, .24, .03) for u in np.arange(-160, 162, 6) if abs(u) > 5]; [bx('walk', 0, v, .22, .24, 2.6, .03) for v in np.arange(-140, 142, 6) if abs(v) > 5]
    def house(u, v, a, k=1., st=2):
        x, y = T(u, v)
        with at(s, x, y, 0, 24 + a, k):
            h = 3.1 * st; m = 'white' if r.random() < .6 else 'wood'; gable(s, 8.6, 11.5, h, 3.0, m, 'slate' if r.random() < .5 else 'tin', .6, .3); s.box(m, 6.6, -1.5, 0, 5, 6.4, 3.0); s.side('tin', [(3.9, 3.0), (9.5, 3.0), (9.5, 3.3), (3.9, 3.9)], -5.0, 2.0); s.box('brick', -2.6, 2, h, .9, .9, 4.2); [s.box('lit', q_, -5.80, z, 1.2, .1, 1.3) for q_ in (-2.3, 2.3) for z in ((1.0, 4.1) if st > 1 else (1.0,)) if r.random() < .8]; [s.box('lit', -4.35, q_, 1.2, .1, 1.2, 1.3) for q_ in (-2.6, 2.6) if r.random() < .5]; s.box('walk', 6.6, -9, .02, 3, 9, .08); s.box('walk', 0, -9, .02, 1.1, 7, .08)
    for v0, a in ((-14.5, 180), (-45, 0), (77, 0), (47, 180), (15.5, 0), (-75.5, 180)):
        for u in np.arange(-138, 150, 18.5):
            if abs(abs(u) - 74) < 13.5 or abs(u) < 14 or not inn.buffer(-6).contains(sg.Point(*T(u, v0))) or (abs(u) < 66 and 0 < v0 < 60 ): continue
            mine = v0 == -14.5 and abs(u - 28.5) < 1; house(u + (0 if mine else r.uniform(-1, 1)), v0, 0 if mine else a, 1.2 if mine else r.uniform(.94, 1.06), 2 if mine else 1 if r.random() < .3 else 2)
    # the square, its bandstand, the shops and the picture house round it
    sq = sg.box(8, 9, 66, 55); s.poly('walk', sa.translate(sa.rotate(sa.translate(sq, 0, 0), 24, origin=(0, 0)), 0, 0), .05, .2); s.poly('land', sa.rotate(sg.box(11, 12, 63, 52).buffer(-1), 24, origin=(0, 0)), .1, .3); [s.poly('walk', sa.rotate(sg.LineString(L).buffer(1.2), 24, origin=(0, 0)), .1, .36) for L in (((11, 12), (63, 52)), ((63, 12), (11, 52)))]; x, y = T(37, 32); s.lathe('white', [(6, 0), (6, 1.1), (0, 1.1)], x, y, .2, 8); [s.tube('white', [(x + 5.3 * math.cos(g), y + 5.3 * math.sin(g), 1.2), (x + 5.3 * math.cos(g), y + 5.3 * math.sin(g), 5)], .22, 6) for g in np.linspace(0, 6.283, 8, False)]; s.lathe('tin', [(6.7, 5), (6.7, 5.3), (1.4, 8), (1.2, 9.2), (0, 10.4)], x, y, 0, 8); s.lamp(x, y, 4, 160)
    for u, w, h in ((-60, 14, 8), (-45, 14, 10), (-29, 16, 9), (-13, 13, 12)): bx('brick' if u % 2 else 'white', u, 22, 0, w, 15, h); bx('tin', u, 22, h, w - .8, 14, .15); bx('walk', u, 22, h, w, 15, .0); bx('lit', u, 14.2, .8, w - 2, .3, 2.0); bx('white', u, 13.4, 3.2, w - 1, 2.0, .3)
    bx('white', -32, 45, 0, 24, 20, 13); bx('tin', -32, 45, 13, 23, 19, .2); bx('lit', -32, 33.6, 5, 13, 3, .9); bx('white', -32, 34.2, 6, 2, 1.6, 12); bx('lit', -32, 33.3, 7, .7, .3, 10)
    for i in range(330):
        u, v = r.uniform(-165, 165), r.uniform(-150, 150); g = sg.Point(*T(u, v))
        if not inn.contains(g) or RD.distance(g) < 3 or any(abs(v - (v0 + (5 if a else -5) * 0)) < 9 for v0, a in ((-14.5, 0), (-45, 0), (77, 0), (47, 0), (15.5, 0), (-75.5, 0))) or (8 < u < 66 and 9 < v < 55 and r.random() < .7) or (-70 < u < -5 and 10 < v < 57): continue
        tree(s, 'leaf' if r.random() < .5 else 'leaf2', *T(u, v), 0, r.uniform(1.8, 3.2), r.uniform(5, 9), r)
    for i in range(26): h = r.random() < .5; k = r.choice([0, 62, -60]) if h else r.choice([0, -74, 74]); t = r.uniform(-130, 130); u, v = (t, k + 2 * (1 if i % 2 else -1)) if h else (k + 2 * (1 if i % 2 else -1), t); inn.contains(sg.Point(*T(u, v))) and car(s, *T(u, v), .2, 24 + (0 if h else 90), r, True)
    P = hexa(); L_ = np.vstack([P, P[:1]])   # the wall
    for i in range(17): z = .6 + i * 4.1; s.tube('base' if i == 0 else 'wall' if i % 4 == 0 else 'wall2', [(*c, z) for c in np.vstack([[P[k] + (P[(k + 1) % 6] - P[k]) * t for t in np.linspace(0, .98, 8)] for k in range(6)] + [P[:1]])], .75 if i == 0 else .40 if i % 4 == 0 else .20, 4, cap=False)
    [s.tube('wall', [(*c, 0), (*c, 67)], .55, 5) for c in P]; [s.lamp(*(P[k] + (P[(k + 1) % 6] - P[k]) * t) * 1.04, 10, 900) for k in range(6) for t in (.2, .5, .8)]
    for u, v, w, d, h, a in ((236, 34, 22, 12, 6, 0), (236, 54, 22, 12, 6, 0), (262, 40, 14, 14, 5, 0), (240, -14, 26, 10, 5, 4), (276, -20, 12, 9, 4, 4)): bx('tent', u, v, -.4, w, d, h, a)   # the ones outside, looking in
    [car(s, *T(r.uniform(205, 300), r.uniform(-40, 74)), -.4, r.uniform(0, 360), r) for _ in range(16)]; [(s.tube('iron', [(*T(u, v), 0), (*T(u, v), 11)], .2, 5), s.box('base', *T(u, v), 11, 2, .6, .5), s.lamp(*T(u, v), 10, 700)) for u, v in ((214, 20), (214, -24), (256, 8))]
    for i in range(1500):
        u, v = r.uniform(-420, 520), r.uniform(-260, 560); g = sg.Point(*T(u, v))
        if HX.distance(g) < 16 or (u > 195 and -52 < v < 84) or abs(v - .06 * u) < 9 and u > 0: continue
        tree(s, 'leaf', *T(u, v), -.5, r.uniform(4, 7), r.uniform(9, 15), r)
    lit, hot, z = s.shoot((*T(28.5, -15), 5), 800, spp=24 if q else 160, key=3.4, sky=.28, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.3, .8, (900, 560), .02)))

@place
def falcon(q):
    # Madripoor by night: Low Town's packed roofs and signs along the water, the bridge, High Town's towers
    s = Scene(); common(s); s.mat_('sea', .10, spec=.12, smooth=True); s.mat_('foam', .3, smooth=True); s.mat_('quay', .36); s.mat_('st', .12); s.mat_('conc', .62); s.mat_('glass', .20, spec=.3, smooth=True); s.mat_('fin', .80); s.mat_('sign', 1, emit=3.4); s.mat_('sign2', 1, emit=1.6); s.mat_('band', .9, emit=1.25); s.mat_('roof', .30); s.mat_('tinr', .46); s.mat_('box', .56); s.mat_('ship', .60); r = rnd(131)
    for i, (l, f, p_, b, t) in enumerate(((.34, .5, .22, .34, .34), (.30, .5, .34, .40, .26), (.42, .5, .16, .30, .40))): R, E = windows(160 + i, l, f, .07, p_, b, t, (.25, 1.)); s.mat_(f'w{i}', tex=R, etex=E)
    storm(s, 231, -5, .22, x=(-700, 700), y=(-420, 1000), foam=1.3, sc=.7); T = lambda u, v: uv(u, v); bx = lambda k, u, v, z, w, d, h, a=0: s.box(k, *T(u, v), z, w, d, h, 24 + a)
    low = sg.Polygon([(-420, 30), (-250, -18), (-150, -30), (-40, -26), (18, -46), (62, -20), (60, 60), (76, 150), (60, 330), (-60, 460), (-420, 420)]).buffer(6).buffer(-3); high = sg.Polygon([(150, -80), (240, -120), (420, -110), (560, 40), (560, 420), (240, 440), (150, 300), (128, 120), (118, 0)]).buffer(14).buffer(-6); rot = lambda g: sa.rotate(g, 24, origin=(0, 0))
    for g in (low, high): s.poly('st', rot(g), -8, 0, wall='quay'); s.poly('quay', rot(g.difference(g.buffer(-3.4))), 0, .5)
    for i in range(60):   # Low Town
        for j in range(60):
            u, v = -330 + i * 13.4 + r.uniform(-1, 1), -40 + j * 12.8 + r.uniform(-1, 1)
            if (i % 6 == 5) or (j % 7 == 6): continue
            w, d = r.uniform(8.5, 12.6), r.uniform(8.5, 12.2)
            if not low.buffer(-9).contains(sg.box(u - w / 2, v - d / 2, u + w / 2, v + d / 2)): continue
            h = r.choice([8, 11, 14, 18, 24, 31], p=[.2, .26, .24, .16, .10, .04]) * (1 + .3 * (v > 60)); P = [T(u + a * w / 2, v + b * d / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; s.prism(f'w{int(r.integers(0, 3))}', 'roof' if r.random() < .5 else 'tinr', P, 0, h, uv=(2.4, 3.1)); g_ = sg.Polygon(P); s.poly('conc' if r.random() < .3 else 'roof', g_.difference(g_.buffer(-.35)), h, h + .9)
            for _ in range(int(r.integers(1, 4))): bx(r.choice(['kit', 'tinr', 'roof2', 'conc']), u + r.uniform(-.3, .3) * w, v + r.uniform(-.3, .3) * d, h, r.uniform(1, 3.6), r.uniform(1, 3), r.uniform(.8, 2.8))
            if r.random() < .22: z = r.uniform(3, max(3.5, h - 6)); bx('sign' if r.random() < .5 else 'sign2', u + r.uniform(-.3, .3) * w, v - d / 2 - .8, z, .5, 1.5, r.uniform(3, min(9, max(3.2, h - z))))
            if r.random() < .10: bx('sign', u, v - d / 2 + .4, h + .8, w * .7, .3, 2.2)
            if r.random() < .5: bx('sign2', u, v - d / 2 - .12, 2.6, w * .8, .2, .7)
    for i in range(46): u = r.uniform(-300, 40); v = r.uniform(-30, 300); low.buffer(-12).contains(sg.Point(u, v)) and s.lamp(*T(-330 + round((u + 330) / 80.4) * 80.4 - 6.7, v), 6, 240)
    spots = [(176, -36, 16, 150), (214, 26, 19, 214), (168, 66, 14, 128), (262, -46, 15, 118), (290, 44, 20, 176), (222, 112, 17, 160), (172, 162, 15, 108), (296, 138, 18, 206), (352, -30, 16, 134), (366, 88, 17, 168), (240, 208, 16, 132), (330, 236, 17, 150), (190, 262, 14, 96), (420, 20, 16, 150)]
    for i, (u, v, R, h) in enumerate(spots):   # High Town: round, glassed, ringed with light
        h = h * .72
        x, y = T(u, v); k = i % 3; f = [lambda t: 1 - .10 * t, lambda t: 1 - .30 * t ** 2, lambda t: .82 + .26 * math.sin(2.6 * t)][k]; Q = np.linspace(0, 1, 16); s.lathe('glass', [(R * f(t), h * t) for t in Q] + [(0, h)], x, y, 0, 44); m = int(h / 4.2); [s.lathe('fin' if j % 5 else 'band', [(R * f(j / m) + .5, h * j / m - .35), (R * f(j / m) + .5, h * j / m + .35)], x, y, 0, 44) for j in range(1, m)]; [s.tube('fin', [(x + (R * f(t) + .5) * math.cos(g), y + (R * f(t) + .5) * math.sin(g), h * t) for t in Q], .42, 4) for g in np.linspace(0, 6.283, 10, False)]
        rt = R * f(1); s.lathe('fin', [(rt + .8, h - .6), (rt + .8, h + 1.8), (rt - .8, h + 1.8), (rt - .8, h + .2), (0, h + .2)], x, y, 0, 44); s.lathe('band', [(rt + .95, h + .2), (rt + .95, h + 1.2)], x, y, 0, 44)
        if k == 0: s.lathe('conc', [(rt * .6, 0), (rt * .55, 7), (0, 7)], x, y, h, 28); s.tube('fin', [(x, y, h + 6), (x, y, h + 32)], [.9, .15], 6); s.m['sign'].add(I1[0] * .7 + (x, y, h + 32.5), I1[1])
        elif k == 1: s.poly('conc', sg.Point(x, y).buffer(rt * .72, 32), h, h + .7); s.poly('band', sg.Point(x, y).buffer(rt * .62, 32).difference(sg.Point(x, y).buffer(rt * .54, 32)), h + .7, h + .85)
        else: s.lathe('glass', [(rt * .8, 0), (rt * .7, rt * .4), (rt * .4, rt * .7), (0, rt * .8)], x, y, h, 32)
        s.poly('conc', sg.Point(x, y).buffer(R + 7, 32), 0, 6); s.poly('band', sg.Point(x, y).buffer(R + 7.1, 32).difference(sg.Point(x, y).buffer(R + 6.9, 32)), 3, 4.4)
    for i in range(170):
        u, v = r.uniform(110, 480), r.uniform(-110, 420)
        if not high.buffer(-10).contains(sg.Point(u, v)) or any(math.hypot(u - a, v - b) < R + 17 for a, b, R, _ in spots) or (u < 190 and -30 < v < 34): continue
        if r.random() < .5: h = r.uniform(16, 44); w = r.uniform(12, 18); P = [T(u + a * w / 2, v + b * w / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; s.prism('w2', 'roof', P, 0, h, uv=(2.8, 3.4)); bx('kit', u, v, h, 4, 4, 2.4)
        else: tree(s, 'leaf2', *T(u, v), 0, r.uniform(2.5, 4.4), r.uniform(6, 11), r)
    A, B = np.array([20., 14]), np.array([172., 4]); d = (B - A) / np.linalg.norm(B - A); n = np.array([-d[1], d[0]]); L = np.linalg.norm(B - A)   # the bridge between them
    s.poly('conc', rot(sg.LineString([A - d * 14, B + d * 6]).buffer(5.2, cap_style=2)), 8, 9.2); [s.tube('sign2', [(*T(*(A + n * o)), 10.2), (*T(*(B + n * o)), 10.2)], .3, 4) for o in (-5.2, 5.2)]
    for t in (.34, .72):
        c = A + d * L * t; [s.tube('fin', [(*T(*(c + n * o * 5.8)), -6), (*T(*(c + n * o * 1.6)), 56)], [1.7, 1.0], 6) for o in (-1, 1)]; s.m['sign'].add(I1[0] * .8 + (*T(*c), 57.5), I1[1]); [s.tube('fin', [(*T(*(c + n * o * 1.6)), 54 - abs(k) * 3.4), (*T(*(c + d * k * 5.4 + n * o * 5)), 9.4)], .2, 4) for o in (-1, 1) for k in (-5, -4, -3, -2, -1, 1, 2, 3, 4, 5)]
    for i in range(24): c = A + d * L * r.uniform(0, 1) + n * r.choice([-2.4, 2.4]); s.box('sign', *T(*c), 9.6, 1.6, 1.4, .8, 24)
    for u, v, a, L_ in ((-120, -78, 6, 74), (92, -64, 78, 44), (-20, -86, 14, 40)):   # freighters
        with moved(s, Rz(24 + a), (*T(u, v), -5)):
            hu = [(-L_ / 2, -6), (L_ * .34, -6), (L_ / 2, 0), (L_ * .34, 6), (-L_ / 2, 6)]; s.poly('ship', sg.Polygon(hu), 0, 5); s.poly('roof', sg.Polygon(hu).buffer(-.8), 5, 5.1); s.box('conc', -L_ * .40, 0, 5, 7, 10, 9); s.box('sign2', -L_ * .40 + 3.6, 0, 11.4, .2, 8, 1); [s.box(['box', 'tinr', 'conc', 'roof2'][int(r.integers(0, 4))], x, y, 5, 5.7, 2.3, 2.5 * r.integers(1, 4)) for x in np.arange(-L_ * .28, L_ * .30, 6.1) for y in (-3.8, -1.3, 1.3, 3.8)]
    [bx(['box', 'tinr', 'conc', 'carA'][int(r.integers(0, 4))], u, -12 + j * 2.8, .2, 6, 2.4, 2.6 * r.integers(1, 5)) for u in np.arange(-140, -44, 6.8) for j in range(4) if low.buffer(-5).contains(sg.Point(u, -12 + j * 2.8))]
    for i in range(24): u, v = r.uniform(-260, 120), r.uniform(-150, -46); low.distance(sg.Point(u, v)) > 6 and high.distance(sg.Point(u, v)) > 6 and (bx('ship', u, v, -4.6, 6, 2, 1.4, r.uniform(-30, 60)), r.random() < .6 and s.m['sign'].add(I1[0] * .4 + (*T(u, v), -2), I1[1]))
    lit, hot, z = s.shoot((*T(176, -36), 92), 780, spp=24 if q else 160, key=2.6, sky=.26, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.25, .85, (860, 620), .03)))

@place
def tva(q):
    # the TVA's own city: no sky and no edge. Round-shouldered towers in slabs, the great rings that carry its cars from one to the next
    s = Scene(); common(s); s.mat_('conc', .60, smooth=False); s.mat_('conc2', .34); s.mat_('dk', .09); s.mat_('slot', .9, emit=1.35); s.mat_('slot2', .9, emit=.5); s.mat_('rail', .84, spec=.2); s.mat_('car', 1, emit=3.); s.mat_('deep', .30, smooth=True); r = rnd(141)
    s.ground('deep', lambda x, y: -300 + 0 * x, -1500, 1500, -900, 2600, 20); rr = lambda w, d, k: sg.box(-w / 2 + k, -d / 2 + k, w / 2 - k, d / 2 - k).buffer(k, 12)
    def tw(u, v, w, h, kind, a=0, k_=1.):
        x, y = uv(u, v); base = -300; M = lambda g: sa.translate(sa.rotate(g, 24 + a, origin=(0, 0)), x, y); z = base; n = 4; hs = np.array([.48, .24, .17, .11]) * (h - base)
        for i, hh in enumerate(hs):   # each block set in from the one below, its corners rounded, its windows long slots
            wi = w * (1 - .15 * i); g = rr(wi, wi * .82, wi * .26) if kind == 0 else sg.Point(0, 0).buffer(wi * .52, 40) if kind == 1 else so.unary_union([rr(wi, wi * .46, wi * .20), rr(wi * .46, wi * .92, wi * .20)]); s.poly('conc', M(g), z, z + hh); m = max(1, int(hh / 11.5))
            for j in range(m):
                zz = z + hh * (j + .5) / m; zz > -190 and (s.poly('dk', M(g.buffer(.25)), zz - 2.0, zz + 2.0), s.poly('slot' if r.random() < .34 else 'slot2', M(g.buffer(.4)), zz - .75, zz + .75))
            s.poly('conc', M(g.buffer(1.6)), z + hh - 3, z + hh); s.poly('conc2', M(g.buffer(-1.2)), z + hh, z + hh + .8); z += hh
        wi = w * .55
        if kind == 1:
            c = wi * 1.06; s.lathe('conc', [(wi * .6, 0), (c, 7), (c * 1.03, 10), (c * .97, 12), (c * .80, 12), (c * .80, 16), (c * .60, 16), (c * .60, 20), (c * .36, 20), (c * .36, 23)], x, y, z, 48); s.lathe('slot', [(c * 1.02, 7.8), (c * 1.05, 9.4)], x, y, z, 48); s.lathe('slot', [(c * .81, 13), (c * .81, 14.6)], x, y, z, 48); s.lathe('dk', [(c * .61, 17), (c * .61, 18.6)], x, y, z, 48); s.lathe('dk', [(c * .36, 23), (c * .30, 27), (c * .16, 29.6), (0, 30.4)], x, y, z, 48); s.lathe('slot', [(c * .37, 22), (c * .37, 23)], x, y, z, 48)
            for g in np.linspace(0, 6.283, 24, False): a0, b0 = math.cos(g), math.sin(g); s.box('conc2', x + c * .885 * a0, y + c * .885 * b0, z + 12, c * .15, 1.3, 2.4, math.degrees(g)); s.box('conc2', x + c * .70 * a0, y + c * .70 * b0, z + 16, c * .17, 1.1, 2.0, math.degrees(g)); g < 6 and s.tube('rail', [(x + c * .36 * a0, y + c * .36 * b0, z + 23), (x + c * .20 * a0, y + c * .20 * b0, z + 29), (x, y, z + 31)], .5, 4)
        elif kind == 0: [s.poly('conc', M(sg.box(q_ * wi * .24 - 1.3, -wi * .34, q_ * wi * .24 + 1.3, wi * .34)), z, z + 20 - 7 * abs(q_)) for q_ in (-1, 0, 1)]
        else: s.lathe('conc', [(wi * .34, 0), (wi * .34, 12), (0, 12)], x, y, z, 32); s.lathe('rail', [(wi * .5, 12), (wi * .55, 14), (0, 15)], x, y, z, 32)
        return z
    main = tw(0, 0, 104, 96, 1); lay = [(-150, 46, 76, 40, 0, 6), (150, 30, 82, 66, 2, 0), (-64, 176, 80, 88, 0, 0), (84, 176, 78, 46, 1, 0), (232, 128, 80, 104, 0, -8), (-216, 160, 72, 10, 2, 0), (-116, -96, 66, -34, 2, 10), (112, -104, 70, -20, 0, -4), (236, -44, 70, 14, 1, 0), (0, 318, 90, 120, 2, 0), (-160, 300, 84, 60, 1, 0), (170, 300, 84, 76, 0, 0), (320, 240, 84, 60, 2, 0), (-300, 40, 70, -30, 1, 0), (0, -190, 62, -90, 0, 0), (-250, -90, 62, -76, 0, 0), (228, -170, 62, -70, 2, 0), (330, 60, 74, 40, 0, 0), (-330, 250, 80, 30, 0, 0)]
    for L in lay: tw(*L)
    for i in range(70):   # and more, on and on
        u, v = r.uniform(-900, 900), r.uniform(420, 1900); tw(u, v, r.uniform(70, 100), r.uniform(-20, 150), int(r.integers(0, 3)), r.uniform(-10, 10))
    def loop(P, k=1.):   # a track in the air: two rails, ties, cars
        P = np.asarray(P, float); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; N = np.c_[-T_[:, 1], T_[:, 0], 0 * T_[:, 0]]; N /= np.linalg.norm(N, axis=1)[:, None]; [s.tube('rail', P + N * o * 3.0 * k, .85 * k, 5) for o in (-1, 1)]; s.tube('conc2', P - (0, 0, 2.0), 1.3 * k, 6); [s.tube('rail', [P[i] - N[i] * 3 * k, P[i] + N[i] * 3 * k], .4, 4) for i in range(0, len(P), 2)]
        for i in range(5, len(P) - 3, max(6, len(P) // 9)): a = math.degrees(math.atan2(T_[i, 1], T_[i, 0])); s.box('conc', *P[i][:2], P[i][2] + .6, 13, 5.4, 3.6, a); s.box('car', *P[i][:2], P[i][2] + 2.2, 13.2, 5.6, .8, a)
    for R0, z in ((96, 26), (84, -40)): loop([(*uv(R0 * math.cos(g), R0 * .94 * math.sin(g)), z) for g in np.linspace(0, 6.283, 90)])
    B3 = lambda *p: [(*uv(c[0], c[1]), c[2]) for c in (np.array([((1 - t) ** 3) * np.array(p[0]) + 3 * t * (1 - t) ** 2 * np.array(p[1]) + 3 * t * t * (1 - t) * np.array(p[2]) + t ** 3 * np.array(p[3]) for t in np.linspace(0, 1, 70)]))]
    loop(B3((-560, -70, -70), (-330, 40, -30), (-210, -120, 6), (-70, -66, 26))); loop(B3((70, 66, 26), (200, 150, 40), (150, -60, 10), (480, -50, 4))); loop(B3((-420, 260, 20), (-160, 90, 60), (40, 96, 74), (380, 330, 60)))
    s.lamp(*uv(0, -150), -120, 26000); s.lamp(*uv(-190, 100), -140, 26000); s.lamp(*uv(190, 90), -140, 26000); s.lamp(*uv(60, 240), -130, 26000)
    lit, hot, z = s.shoot((0, 0, 122), 1010, spp=24 if q else 160, key=4.0, sky=.34, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.2, .8, (1150, 620), .10)))

if __name__ == '__main__': run()
