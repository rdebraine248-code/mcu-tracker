# the first half of the characters: python3 places_a.py OUT [q] name...
import sat, places; from sat import *; from places import *
P = places.P; P.clear(); run = places.run; bez, arc, Rz, noise2 = places.bez, places.arc, places.Rz, sat.noise2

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
    s = Scene(); common(s); s.mat_('snow', 0.9, smooth=True); s.mat_('skin', 0.22, spec=.22, smooth=True); s.mat_('rib', .12, spec=.3); s.mat_('red', .9, emit=2.2); s.mat_('beam', .8, emit=.30); s.mat_('eye', 1, emit=3.4, smooth=True); r = rnd(19); n1, n2, n3 = noise2(71), noise2(72, 6), noise2(73, 7)
    turn = 14.0; tilt = np.radians(3.0); R3 = Rz(turn) @ np.array([[math.cos(tilt), 0, math.sin(tilt)], [0, 1, 0], [-math.sin(tilt), 0, math.cos(tilt)]]); O = np.array([2., 4., 3.6]); w3 = lambda p: np.asarray(p, float) @ R3.T + O
    half = 92.; ch = lambda t: 17 * (1 - abs(t)) ** .72 + 6.5 + 8 * math.exp(-(t / .07) ** 2); le = lambda t: 12 - 22 * abs(t) ** 1.12   # nose forward, wings swept
    def sec(t, k=1., n=40): c, y0 = ch(t), le(t); a = np.linspace(0, 2 * np.pi, n, endpoint=False); u = (1 - np.cos(a)) / 2; th = (.25 * c * (np.sqrt(u) * 1.48 - .63 * u - 1.76 * u ** 2 + 1.42 * u ** 3 - .51 * u ** 4) * 1.05 + 2.3 * math.exp(-(t / .05) ** 2) * np.sin(np.pi * u)) * k; return np.c_[np.full(n, t * half), y0 - c * u, np.where(a < np.pi, th, -th * .7)]
    gap = [(-1, -.66), (-.50, 1)]   # whole pieces; between them only its bones
    for a, b in gap: loft(s, 'skin', w3([sec(t) for t in np.linspace(a, b, 14)]).reshape(14, -1, 3)); [loft(s, 'rib', w3([sec(t - .0016, 1.03), sec(t + .0016, 1.03)]).reshape(2, -1, 3)) for t in np.arange(a + .02, b - .01, .042)]
    for a, b in zip(gap, gap[1:]): [loft(s, 'rib', w3([sec(t - .0014, .94), sec(t + .0014, .94)]).reshape(2, -1, 3)) for t in np.linspace(a[1] + .012, b[0] - .012, 4)]; [s.tube('rib', w3([(t * half, le(t) - ch(t) * f, .06 * ch(t)) for t in np.linspace(a[1], b[0], 4)]), .35, 5) for f in (.12, .4, .7)]
    [s.m['eye'].add(I2[0] * 1.15 + w3([(q_ * 5.4, 11.6, 1.5)])[0], I2[1]) for q_ in (-1, 1)]; [s.spot(tuple(w3([(q_ * 5.4, 13, 2.2)])[0]), tuple(w3([(q_ * 9, 46, -4)])[0]), 5200, 15) for q_ in (-1, 1)]
    for t in (-.40, -.24, .20, .34): y1 = le(t) - ch(t); s.tube('rib', w3([(t * half, y1 + 9, 1.8), (t * half, y1 + 1, 1.4), (t * half, y1 - 4, 1.2)]), [1.5, 1.4, .6], 12); [s.tube('rib', w3([(t * half, y1 - 3.6, 1.2), (t * half + 4.4 * math.cos(g), y1 - 4.1, 1.2 + 4.4 * math.sin(g))]), [.5, .2], 4) for g in np.radians([20, 140, 262])]
    dome = lambda f, z: np.c_[3.3 * f * np.cos(np.linspace(0, 6.283, 24, False)), 5.5 + 5.6 * f * np.sin(np.linspace(0, 6.283, 24, False)), np.full(24, z)]; loft(s, 'rib', w3([dome(1, 3.2), dome(1, 5.0)]).reshape(2, -1, 3)); loft(s, 'pane', w3([dome(f, z) for f, z in ((.96, 5.0), (.88, 5.9), (.66, 6.8), (.34, 7.3), (.05, 7.45))]).reshape(5, -1, 3)); [s.tube('kit', w3([dome(f, z + .05)[g] for f, z in ((.97, 5.0), (.89, 5.9), (.67, 6.8), (.35, 7.3))]), .13, 4, cap=False) for g in range(0, 24, 3)]
    def land(x, y):
        X = (np.stack([x, y, np.zeros_like(x)], -1) - O) @ R3; t = np.clip(X[..., 0] / half, -1, 1); at_ = np.abs(t); c = 17 * (1 - at_) ** .72 + 6.5; y0 = 12 - 22 * at_ ** 1.12; d = np.maximum(np.maximum(X[..., 1] - y0, y0 - c - X[..., 1]), (np.abs(X[..., 0]) - half)); trough = -1.8 * np.exp(-np.clip(d, 0, None) / 9); bank = 3.0 * np.exp(-((d - 12) / 7) ** 2) * (.6 + .5 * n2(x * .06, y * .06))
        drift = 3.0 * np.clip(n2(x * .035 + 2, y * .06) + .10, 0, 1) * np.exp(-np.clip(np.abs(d), 0, None) / 20) + 10 * np.exp(-((X[..., 0] - 88) / 14) ** 2 - ((X[..., 1] + 24) / 13) ** 2)
        return 3.2 * n1(x * .018, y * .022) + 1.0 * n2(x * .05, y * .10) + .32 * n3(x * .22, y * .5) + trough + bank + drift
    s.ground('snow', land, -260, 260, -190, 420, 900, 900); Z = lambda x, y: float(land(np.array([x], float), np.array([y], float))[0])
    for (u, v), a in (((-66, -44), 40), ((-82, -30), 24)):   # two snow tractors, lamps on her
        x, y = uv(u, v); z = Z(x, y)
        with at(s, x, y, z, a): s.box('carA', 0, 0, .9, 6.4, 2.8, 1.9); s.box('pane', 1.8, 0, 2.2, 1.6, 2.5, .7); s.box('kit', 1.0, 0, 2.9, 3.6, 2.6, .25); [s.box('iron', 0, o, 0, 6.8, .7, 1.1) for o in (-1.6, 1.6)]; [s.box('neon', 3.25, o, 1.6, .12, .5, .4) for o in (-.8, .8)]
        for o in (-1.5, 1.5): s.tube('roof2', [(x - i * 4 * math.cos(math.radians(a)) + o * -math.sin(math.radians(a)), y - i * 4 * math.sin(math.radians(a)) + o * math.cos(math.radians(a)), Z(x - i * 4 * math.cos(math.radians(a)), y - i * 4 * math.sin(math.radians(a))) + .02) for i in range(1, 22)], .32, 5)
        s.spot((x + 4, y + 2, z + 4), (0, 2, 4), 9000, 16)
    for u, v in ((-34, -34), (4, -40), (44, -34), (72, -22), (-34, 26), (24, 32)): x, y = uv(u, v); z = Z(x, y); s.tube('iron', [(x, y, z), (x, y, z + 4)], .12, 5); s.m['red'].add(I1[0] * .55 + (x, y, z + 4.3), I1[1]); s.lamp(x, y, z + 5, 60)
    lit, hot, z = s.shoot((*uv(1, 0), 4), 585, spp=24 if q else 160, key=4.8, sky=0.4, sun=(-.62, .20, .50), scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, .95, .9, (640, 420), .04)))

@place
def farm(q):
    # the farm nobody was told about: the white house, the two red barns, the oak with the target on it, the fence and the long drive
    s = Scene(); common(s); s.mat_('white', .86); s.mat_('wood', .40); s.mat_('wood2', .26); s.mat_('bark', .50); s.mat_('tin', .56, spec=.3); s.mat_('slate', .42); s.mat_('stone_', .5); s.mat_('brick_', .34); s.mat_('land', .24, smooth=True); s.mat_('dirt', .56); s.mat_('lit', .7, emit=1.5); s.mat_('ring1', .95); s.mat_('ring2', .06); r = rnd(27); n1, n2 = noise2(81), noise2(82, 6)
    land = lambda x, y: 1.6 * n1(x * .012, y * .012) + .25 * n2(x * .1, y * .1) + .10 * np.sin((x * .5 + y * .86) * 1.5) * (np.hypot(x - 78, y - 78) < 62) * 2; s.ground('land', land, -260, 260, -150, 460, 900, 900); Z = lambda x, y: float(land(np.array(x, float), np.array(y, float)))
    def path(P, w): L = [uv(*c) for c in P]; Q = np.array(L); T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]; [s.m['dirt'].quad(*[(*c, Z(*c) + .12) for c in (Q[i] - N[i] * w, Q[i + 1] - N[i + 1] * w, Q[i + 1] + N[i + 1] * w, Q[i] + N[i] * w)]) for i in range(len(Q) - 1)]
    path(bez((-190, -46), (-90, -34), (-60, -20), (-16, -22), n=60) + bez((-16, -22), (10, -23), (22, -16), (30, -4), n=30)[1:], 2.3); path(bez((-14, -22), (-8, -8), (4, 6), (24, 20), n=30), 1.9); PD = lambda a, b: uv(*((np.array((16, -8)) * (1 - a) + np.array((48, -6)) * a) * (1 - b) + (np.array((18, 16)) * (1 - a) + np.array((44, 6)) * a) * b)); [s.m['dirt'].quad(*[(*PD(a / 24, b / 24), Z(*PD(a / 24, b / 24)) + .22) for a, b in ((i, k), (i + 1, k), (i + 1, k + 1), (i, k + 1))]) for i in range(24) for k in range(24)]
    x, y = uv(-2, 6)   # the house
    with at(s, x, y, Z(x, y) - .2, 12):
        gable(s, 8.6, 13.5, 6.8, 4.0, 'white', 'slate', .55, .30)
        with at(s, 8.4, 1.6, 0, 90): gable(s, 7.6, 9.6, 6.0, 3.3, 'white', 'slate', .5, .28)
        for x0, y0, w, d in ((.6, -8.5, 10.4, 3.5), (8.9, -4.3, 8.6, 4.4)): s.box('white', x0, y0, 0, w, d, .6)
        s.m['slate'].quad((-4.9, -10.7, 3.2), (6.1, -10.7, 3.2), (4.4, -6.7, 4.5), (-4.4, -6.7, 4.5)); s.m['slate'].quad((6.1, -10.7, 3.2), (6.1, -6.9, 3.2), (4.4, -6.7, 4.5), (4.4, -6.7, 4.5)); s.m['slate'].quad((4.3, -6.9, 3.2), (13.6, -6.9, 3.2), (13.2, -2.2, 4.4), (4.3, -2.2, 4.4)); s.m['white'].quad((-4.9, -10.72, 2.9), (6.1, -10.72, 2.9), (6.1, -10.72, 3.25), (-4.9, -10.72, 3.25)); s.m['white'].quad((6.1, -6.92, 2.9), (13.6, -6.92, 2.9), (13.6, -6.92, 3.25), (6.1, -6.92, 3.25))
        [s.box('white', u, -10.4, .5, .28, .28, 2.6) for u in np.linspace(-4.6, 5.8, 6)]; [s.box('white', u, -6.7, .5, .28, .28, 2.6) for u in (8.2, 10.8, 13.3)]; [s.box('white', u, -10.45, 1.25, 2.0, .10, .12) for u in (-3.6, -1.5, 2.7, 4.8)]; s.box('wood2', .7, -6.84, .6, 1.3, .12, 2.2); s.box('stone_', .7, -11.4, 0, 2.2, 1.6, .35)
        for u, z in ((-2.4, 1.2), (2.9, 1.2), (-2.4, 4.3), (2.4, 4.3)): s.box('lit', u, -6.82, z, 1.0, .10, 1.6); [s.box('wood2', u + q_ * .82, -6.84, z - .05, .5, .12, 1.7) for q_ in (-1, 1)]
        s.box('lit', 0, -6.82, 8.0, .7, .10, 1.0)
        for u in (7.2, 10.6): s.box('lit', u, -2.26, 4.0, 1.0, .10, 1.4); [s.box('wood2', u + q_ * .80, -2.28, 3.95, .46, .12, 1.5) for q_ in (-1, 1)]
        for v in (-3.6, 1.2): [s.box('lit', -4.36, v, z, .10, 1.0, 1.5) for z in (1.2, 4.3)]
        s.box('brick_', 1.4, 2.4, 9.2, 1.1, 1.1, 3.4); s.box('brick_', 1.4, 2.4, 12.6, 1.35, 1.35, .3); s.box('brick_', 12.0, 1.6, 6.8, .9, .9, 3.6)
    for (u, v), a, k in (((25, 24), 14, .94),):   # the barns
        x, y = uv(u, v)
        with at(s, x, y, Z(x, y) - .2, a, k):
            with at(s, 0, 0, 0, 90): gable(s, 8.6, 22, 3.8, 2.5, 'wood', 'tin', .6); s.side('wood', [(-4.4, 0), (4.4, 0), (4.4, 3.4), (-4.4, 2.2)], 11, 18)
            s.side('tin', [(-4.9, 2.1), (4.7, 3.5), (4.7, 3.7), (-4.9, 2.3)], 10.8, 18.4)
            with at(s, 3.4, -4.2, 0, 0): gable(s, 6.2, 4.4, 4.2, 2.4, 'wood', 'tin', .4)
            s.box('iron', 3.4, -6.46, 0, 3.6, .14, 3.4); [s.box('white', 3.4 + q_ * 1.9, -6.48, 0, .24, .16, 3.5) for q_ in (-1, 0, 1)]; s.box('white', 3.4, -6.48, 3.4, 4.0, .16, .24); [s.box('iron', u, -4.36, 1.2, 1.0, .12, 1.0) for u in (-8, -4.6)]
    x, y = uv(-23, 0); s.tube('bark', [(x, y, Z(x, y) - .3), (x + .2, y, Z(x, y) + 7)], [.8, .5], 9); [tree(s, 'leaf2', x + a, y + b, Z(x, y) + c, w, h, r) for a, b, c, w, h in ((0, 0, 3.4, 5.4, 11), (-2.8, 1.6, 3.6, 3.8, 8), (3, 1.4, 4, 3.8, 8), (.6, 3, 5, 4, 9))]   # the oak
    tz = Z(x, y); d = np.array([.33, -.94, 0]); c0 = np.array([x, y, tz + 3.2]) + d * .74; e1, e2 = np.array([.94, .33, 0]), np.array([0, 0, 1.])
    for i, rr in enumerate((1.9, 1.5, 1.1, .7, .32)): a = np.linspace(0, 6.283, 28, False); v = c0 + d * (.05 + i * .02) + rr * (np.cos(a)[:, None] * e1 + np.sin(a)[:, None] * e2); s.m['ring1' if i % 2 == 0 else 'ring2'].add(np.vstack([v, c0 + d * (.05 + i * .02)]), [[i_, (i_ + 1) % 28, 28] for i_ in range(28)] + [[(i_ + 1) % 28, i_, 28] for i_ in range(28)])
    for u, v, h in ((-48, 30, 17), (14, 30, 16), (24, 44, 18), (-22, 40, 17), (58, 26, 16), (-60, 6, 15), (54, -20, 13)): x, y = uv(u, v); tree(s, 'leaf2', x, y, Z(x, y), h * .30, h * .82, r); tree(s, 'leaf', x + h * .16, y + 1.5, Z(x, y), h * .22, h * .66, r)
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

def helicarrier(s, k=1.):   # bow along +x, 420 long
    s.mat_('hull', .80, spec=.2); s.mat_('deck', .44, spec=.3); s.mat_('dark', .07); s.mat_('line', .92); s.mat_('jet', 1, emit=1.6); s.mat_('lit', .8, emit=1.8); s.mat_('kitL', .7)
    up = [(210, 34), (215, 14), (210, -6), (128, -16), (84, -24), (54, -46), (-60, -54), (-150, -48), (-204, -42), (-212, -22), (-206, 0), (-130, 10), (-74, 24), (-50, 46), (60, 50), (150, 44)]; low = lambda f, dz: [(x * (.97 if x < 0 else .95) * f, y * .74 * f, dz) for x, y in up]
    loft(s, 'hull', [low(.42, -52), low(.80, -40), low(.98, -22), [(x, y, -7) for x, y in up], [(x, y, 0) for x, y in up]]); G = sg.Polygon(up); s.poly('deck', G.buffer(-1.6), 0, .5); s.poly('hull', G.difference(G.buffer(-1.6)), 0, 1.4)
    F = sg.Polygon([(208, 31), (212, 14), (208, -3), (84, -7), (-44, -9), (-60, 4), (-46, 28), (40, 32), (150, 33)]); s.poly('deck', F.buffer(-1.2), .5, 7); s.poly('hull', F.difference(F.buffer(-1.2)), .5, 7.8)   # the forward runway, a step higher
    for i in range(38): x = -196 + i * 10.6; y = G.intersection(sg.LineString([(x, -80), (x, 80)])).bounds; s.box('dark', x, y[1] - .1, -16, 5, 1.4, 5); s.box('lit' if i % 3 == 0 else 'hull', x, y[1] + .1, -5.6, 4, 1.4, 1.1)
    L = lambda P, w=.8, z=.5: s.poly('line', sg.LineString(P).buffer(w, cap_style=2), z, z + .12)
    for o in (0, 1): L([(-44, -4 + o * 30), (207, -1 + o * 29)], .8, 7); L([(-204, -38 + o * 32), (46, -42 + o * 26)], .8)
    [L([(-34 + i * 15, 11 + i * .1), (-25 + i * 15, 11.1 + i * .1)], .9, 7) for i in range(16)]; [L([(-196 + i * 15, -22 - i * .4), (-187 + i * 15, -22.2 - i * .4)], .9) for i in range(16)]; [L([(196, 4 + i * 5), (206, 4 + i * 5)], 1.2, 7) for i in range(5)]; [L([(-203, -36 + i * 5), (-194, -36 + i * 5)], 1.2) for i in range(6)]
    C = (88, 13); s.poly('deck', sg.Point(*C).buffer(17, 64), 7.12, 7.3); s.poly('line', sg.Point(*C).buffer(17, 64).difference(sg.Point(*C).buffer(15.4, 64)), 7.3, 7.42); flatmark(s, 'line', 'eagle1', 28, 7.3, C, -90, .15)
    M_ = moved(s, np.eye(3), (56, 5, 0)); M_.__enter__()
    s.box('hull', -66, 34, .5, 78, 14, 9); s.box('hull', -62, 35, 9.5, 58, 11, 8); s.box('dark', -62, 29.3, 12, 54, .5, 2.6); s.box('hull', -58, 35.5, 17.5, 40, 9, 7); s.box('lit', -58, 30.8, 20, 37, .5, 2.0); s.box('hull', -54, 36, 24.5, 20, 7, 7); s.box('lit', -54, 32.3, 27, 18, .5, 1.6); s.tube('hull', [(-54, 36, 31), (-54, 36, 54)], [1.4, .4], 8); s.box('hull', -54, 36, 42, .8, 13, .8); s.box('hull', -54, 36, 47, .8, 8, .8); s.lathe('hull', [(4.4, 0), (4.6, 1.4), (0, 2)], -76, 36, 17.5, 20); s.lathe('hull', [(3.2, 0), (3, 3), (0, 4)], -40, 36, 24.5, 20); [s.box('dark', -92 + i * 7, 26.8, 2.4, 4, .5, 4) for i in range(10)]
    M_.__exit__(None, None, None)
    for x, y in ((104, 90), (92, -78), (-86, 76), (-112, -100)):   # the four great fans, each sunk in its own slab of armour
        sg_ = 1 if y > 0 else -1; d = 1 if x > 0 else -1; H_ = sg.Polygon([(x - d * 66, sg_ * 30), (x + d * 70, sg_ * 26), (x + d * 64, y - sg_ * 26), (x + d * 46, y + sg_ * 22), (x + d * 18, y + sg_ * 45), (x - d * 26, y + sg_ * 45), (x - d * 48, y + sg_ * 20), (x - d * 52, y - sg_ * 26)]); O_ = sg.Point(x, y).buffer(36, 32); s.poly('hull', H_.difference(O_), -19, -3); s.poly('deck', H_.buffer(-4).difference(O_.buffer(4)), -3, -2); s.poly('hull', H_.buffer(-9).difference(O_.buffer(9)), -2, 0); [s.box('dark', x - d * 40 + i * d * 13, sg_ * 50, 0, 8, 3.4, .3) for i in range(7) if H_.contains(sg.Point(x - d * 40 + i * d * 13, sg_ * 50)) and O_.distance(sg.Point(x - d * 40 + i * d * 13, sg_ * 50)) > 8]; s.lathe('hull', [(34, -20), (39, -14), (39, 1), (36, 4), (33, 1), (33, -20), (34, -20)], x, y, -4, 56); s.lathe('dark', [(33, -14), (0, -14)], x, y, -4, 48); s.lathe('jet', [(32, -13), (25, -13)], x, y, -4, 48); s.lathe('hull', [(6.5, -18), (6.5, 0), (3, 4), (0, 5)], x, y, -4, 24)
        for b in range(9): g = b * 6.283 / 9 + x; s.m['kitL'].quad(*[(x + d * math.cos(g + o), y + d * math.sin(g + o), zz - 4) for d, o, zz in ((6, -.16, -2), (32.6, -.06, -4), (32.6, .13, 0), (6, .3, 2))])
        [s.box('hull', x, y, -5.5, 66, 2.2, 1.6, g) for g in (20, 80, 140)]
    for i, (x, y, a) in enumerate(((-168, -22, 60), (-150, -26, 60), (-132, -30, 60), (-168, 22, -60), (-150, 26, -60), (-20, -40, 60), (0, -41, 60), (20, -40, 60), (150, 13, -70), (170, 11, -70), (10, 33, -60), (28, 32, -60), (-100, -8, 10))): quinjet(s, x, y, 7 if F.contains(sg.Point(x, y)) else .5, a, .78) if G.buffer(-6).contains(sg.Point(x, y)) else None
    for i in range(26): r = i * 37 % 90; (lambda x, y: G.buffer(-3).contains(sg.Point(x, y)) and s.box('kitL', x, y, .5, 3 + i % 3, 2, 1.6))(-190 + i * 12 + r % 5, -44 + (i * 53 % 7) if i % 2 else 42 - (i * 31 % 5))
@place
def carrier(q):
    # the Helicarrier, up out of the sea on its four fans, water still coming off it
    s = Scene(); common(s); s.mat_('sea', .13, spec=.16, smooth=True); s.mat_('foam', .74, smooth=True); r = rnd(61); storm(s, 141, -150, 1.6, x=(-900, 900), y=(-700, 1500), foam=1.55, sc=1.9)
    with moved(s, Rz(24 - 20), (0, 0, 0)): helicarrier(s)
    lit, hot, z = s.shoot((*(Rz(4) @ np.array([22., -2, 0]))[:2], 0), 1420, spp=24 if q else 160, key=4.3, sky=.30, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.3, .8, (2000, 1500), .03)))

@place
def antman(q):
    # Pym's lab, full size on an empty lot in San Francisco: the fins, the wheels it rolls on, and the suitcase handle folded down on its roof
    s = Scene(); common(s); s.mat_('street', .13); s.mat_('walk', .40); s.mat_('line', .66); s.mat_('conc', .80); s.mat_('fin', .92); s.mat_('grip', .74, spec=.22, smooth=False); s.mat_('dark', .07, spec=.12); s.mat_('steel', .80, spec=.16, smooth=True); s.mat_('roof', .36); s.mat_('lot', .24); r = rnd(82)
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
        s.box('lot', 0, 0, .1, bw - 3, bd - 3, .1); w, d, h0, H = 44., 36., 3.4, 29.
        [s.tube('dark', [(x, y - 1.6, 2.0), (x, y + 1.6, 2.0)], 2.1, 28) or s.tube('steel', [(x, y - 1.75, 2.0), (x, y + 1.75, 2.0)], .9, 18) for x in (-17, 17) for y in (-15.4, 15.4)]; s.box('dark', 0, 0, 1.6, w - 6, d - 8, 2.2)
        s.box('conc', 0, 0, h0, w, d, 4.6); [s.box('dark', x, -d / 2 - .02, h0 + .5, 5.6, .16, 3.0) for x in np.linspace(-18, 18, 6)]; s.box('dark', 0, 0, h0 + 4.6, w - 1.4, d - 1.4, H - h0 - 6.2); s.box('conc', 0, 0, H - 1.8, w, d, 1.8); s.box('roof', 0, 0, H, w - 1.2, d - 1.2, .06); [s.box('conc', 0, 0, z, w - .7, d - .7, .55) for z in np.arange(h0 + 8.4, H - 3, 3.6)]
        for x in np.linspace(-w / 2 + .3, w / 2 - .3, 29): [s.box('fin', x, y, h0 + 4.6, .34, 1.0, H - h0 - 6.2) for y in (-d / 2, d / 2)]
        for y in np.linspace(-d / 2 + .3, d / 2 - .3, 24): [s.box('fin', x, y, h0 + 4.6, 1.0, .34, H - h0 - 6.2) for x in (-w / 2, w / 2)]
        [s.box('conc', x, y, H, a, b, 1.5) for x, y, a, b in ((0, -d / 2 + .35, w, .7), (0, d / 2 - .35, w, .7), (-w / 2 + .35, 0, .7, d), (w / 2 - .35, 0, .7, d))]; s.box('dark', 0, -d / 2 + 1.1, H, w - 1.6, .7, .3)   # the roof inside its raised edge, as it is when it's a building
        hb = [(x, -d / 2 + 6.4, H + z) for x, z in ((-16.4, .1), (-16.2, 1.7), (-15.2, 3.1), (-13.4, 3.7), (12.0, 3.7), (13.8, 3.1), (14.8, 1.7), (15.0, .1))]; loft(s, 'grip', [[(x, y + b, z + c) for b, c in ((-2.2, -.7), (-2.2, .7), (-1.4, 1.4), (1.4, 1.4), (2.2, .7), (2.2, -.7))] for x, y, z in hb]); s.box('dark', -.7, -d / 2 + 6.4, H, 34, 6.2, .22)   # the handle, folded down flat along the front
        s.box('conc', -14.5, 10.6, H, 10, 8, 4.2); s.box('roof', -14.5, 10.6, H + 4.2, 9, 7, .12); s.box('conc', 2, 8.6, H, 14, 9, 3.6); s.box('roof', 2, 8.6, H + 3.6, 13, 8, .12); s.box('dark', 4.4, 8.6, H + 3.7, 3.6, 2.6, .6); [s.tube('kit', [(x, 1.8, H), (x, 1.8, H + 2.1)], .95, 14) for x in (-3.4, -.8, 1.8)]
        for x, y in ((14.6, -3.6), (18.2, -3.6), (14.6, 0), (18.2, 0)): s.box('kit', x, y, H + .8, 3.1, 3.1, 1.0); s.tube('dark', [(x, y, H + 1.8), (x, y, H + 2.05)], 1.2, 18); [s.tube('steel', [(x + a, y + b, H), (x + a, y + b, H + .9)], .11, 4) for a in (-1.4, 1.4) for b in (-1.4, 1.4)]
        for x, y, g in ((13.0, 12.6, 60), (18.4, 9.0, 20)):   # two dishes and the mast
            s.tube('steel', [(x, y, H), (x, y, H + 2.4)], .26, 6); n = np.array([math.cos(math.radians(g - 100)) * .7, math.sin(math.radians(g - 100)) * .7, .72]); n /= np.linalg.norm(n); e1 = np.cross(n, [0, 0, 1.]); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1); c = np.array([x, y, H + 3.1]); an = np.linspace(0, 2 * np.pi, 26, endpoint=False); loft(s, 'fin', [[c + n * (.75 * f * f - .3) + (e1 * math.cos(b) + e2 * math.sin(b)) * 2.6 * f for b in an] for f in (.05, .4, .7, 1.)], cap=False); s.tube('steel', [c - n * .3, c + n * 1.8], .1, 5)
        s.tube('steel', [(-6.6, 13.6, H), (-6.6, 13.6, H + 9.5)], [.26, .1], 6); [s.tube('steel', [(-6.6 + a, 13.6 + b, H), (-6.6, 13.6, H + 5)], .07, 4) for a, b in ((-2, -1.4), (2, -1.4), (0, 2))]
        for i in range(60): v = r.random() < .5; k = int(r.integers(-2, 3)); u = r.uniform(-140, 140); off = 3.4 * (1 if r.random() < .5 else -1); car(s, *((k * (bw + st) + (bw + st) / 2 + off, u) if v else (u, k * (bd + st) + (bd + st) / 2 + off)), -.2, 90 if v else 0, r, True)
        for x, y in ((-34, -26), (-22, -26.5), (30, -26), (35, 12), (-35, 14), (-34, 25)): tree(s, 'leaf2', x, y, .1, 2.4, 6.5, r)
    lit, hot, z = s.shoot((*(Rz(16) @ np.array([0, 5., 0]))[:2], 29), 398, spp=24 if q else 160, key=4.4, sky=.32, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.15, .8, (460, 420), .03)))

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
    with moved(s, B, T0): scaf(-10.6, 10.6, -9.6, 9.6, -4, 8, 6, 5, 4); scaf(-13.4, -8.2, -3.6, 3.6, 8, 47, 3, 3, 3.9); scaf(8.4, 13, -3.6, 5, 8, 36, 3, 3, 3.9); [s.lamp(x, y, z, p_) for x, y, z, p_ in ((-9, -9, 6, 260), (9, -9, 16, 260), (0, -16, 20, 900), (-12, -9, 40, 420), (10, -9, 33, 300))]; [s.box('hot', x, y, z, .7, .3, .5) for x, y, z in ((-10.6, -9.8, 8), (-13.4, -3.8, 43.5), (13, -3.8, 35.6), (2, -9.8, 4.2))]
    x, y = uv(30, 10)   # the crane
    for z in np.arange(0, 104, 3.0): [s.tube('pole', [(x + a, y + b, z), (x + c, y + d, z + 3)], .16, 4, cap=False) for a, b, c, d in ((-1, -1, -1, -1), (1, -1, 1, -1), (1, 1, 1, 1), (-1, 1, -1, 1), (-1, -1, 1, -1), (1, 1, -1, 1), (1, -1, 1, 1), (-1, 1, -1, -1))]
    e = np.array([*uv(-1, 0), 0]) / 1.; D = np.array([.80, .60, 0]); [s.tube('pole', [np.array([x, y, 104 + h]) - D * 16, np.array([x, y, 104 + h * .4]) + D * 40], .26, 5) for h in (0, 2.4)]; [s.tube('pole', [np.array([x, y, 104]) + D * t, np.array([x, y, 105.6]) + D * (t + 1.6)], .1, 4) for t in np.arange(-15, 38, 3.2)]; s.box('stone', *(np.array([x, y]) - D[:2] * 14), 101.5, 4, 2, 3, 38); s.box('kit', x, y, 101, 2.6, 2.6, 2.6, 20); s.m['hot'].add(I1[0] * .5 + (x, y, 108), I1[1]); s.tube('pole', [np.array([x, y, 104]) + D * 26, np.array([x, y, 92]) + D * 26], .07, 4)
    for i in range(330):
        u, v = r.uniform(-135, 195), r.uniform(-84, 96); x, y = uv(u, v); g = sg.Point(x, y)
        if not I_.buffer(-9).contains(g) or star.distance(g) < 12 or (abs(u - .1 * v) < 9 and v > 0): continue
        tree(s, 'leaf' if r.random() < .6 else 'leaf2', x, y, 0, r.uniform(2.4, 4.2), r.uniform(7, 11), r)
    s.poly('path', sg.LineString([uv(0, 50), uv(0, 90)]).buffer(6), 0, .3); [s.box('stone2', *uv(u, v), 0, 26, 12, 6, 24) for u, v in ((92, 34), (124, 22), (110, 52))]; s.poly('path', sg.LineString([uv(70, 70), uv(96, 136)]).buffer(4.4), -3, 0, wall='stone2'); s.poly('path', sg.Point(*uv(98, 140)).buffer(9).envelope, -3, 0, wall='stone2'); [s.lamp(*uv(u, v), 16, 900) for u, v in ((-44, -40), (44, -44), (-60, 20), (60, 14))]; [s.box('hot', *uv(u, v), .4, .5, .5, .8) for t in np.linspace(0, 6.283, 44, False) for u, v in ((62 * math.cos(t), 58 * math.sin(t)),)]
    lit, hot, z = s.shoot((*(hand[:2] * .2), 70), 800, spp=24 if q else 200, key=3.9, sky=.26, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.5, .8, (980, 760), .02)))

@place
def wanda(q):
    # Westview inside the Hex: six walls of light, the picture's own lines running round them, the town going about its evening
    s = Scene(); common(s); s.mat_('land', .20, smooth=True); s.mat_('out', .13, smooth=True); s.mat_('road', .15); s.mat_('walk', .46); s.mat_('white', .82); s.mat_('wood', .56); s.mat_('tin', .44); s.mat_('slate', .30); s.mat_('brick', .40); s.mat_('lit', .9, emit=2.4); s.mat_('wall', 1, emit=1.5); s.mat_('wall2', 1, emit=.42); s.mat_('base', 1, emit=3.0); s.mat_('tent', .66); r = rnd(121); n1 = noise2(221); R0 = 172.; hexa = lambda k=1.: np.array([(R0 * k * math.cos(math.radians(24 + 60 * i)), R0 * k * math.sin(math.radians(24 + 60 * i))) for i in range(6)]); HX = sg.Polygon(hexa())
    s.m['out'].quad((-1600, -1400, -.5), (1600, -1400, -.5), (1600, 2600, -.5), (-1600, 2600, -.5)); s.poly('land', HX, -.5, 0)
    T = lambda u, v: uv(u, v); bx = lambda k, u, v, z, w, d, h, a=0: s.box(k, *T(u, v), z, w, d, h, 24 + a); inn = HX.buffer(-7); roads = [((-190, 0), (190, 0)), ((0, -190), (0, 190)), ((-190, 62), (190, 62)), ((-190, -60), (190, -60)), ((-74, -170), (-74, 170)), ((74, -170), (74, 170))]; RD = so.unary_union([sg.LineString([T(*a), T(*b)]).buffer(4.2) for a, b in roads]).intersection(HX); s.poly('walk', RD.buffer(1.7).intersection(HX), 0, .16); s.poly('road', RD, .0, .22)
    OUT = so.unary_union([sg.LineString([T(*c) for c in L]) for L in (((150, 0), (620, 26)), ((-150, 0), (-330, -30), (-620, -120)), ((0, -150), (10, -260), (-40, -420)), ((205, 14), (300, -120), (360, -330)), ((0, 150), (-20, 300), (60, 700)))]).difference(HX.buffer(1)); s.poly('road', OUT.buffer(4.4), -.5, .05); s.poly('walk', OUT.buffer(.35), .05, .1); [bx('walk', u, 0, .22, 2.6, .24, .03) for u in np.arange(-160, 162, 6) if abs(u) > 5]; [bx('walk', 0, v, .22, .24, 2.6, .03) for v in np.arange(-140, 142, 6) if abs(v) > 5]
    def house(u, v, a, k=1., st=2):
        x, y = T(u, v)
        with at(s, x, y, 0, 24 + a, k):
            h = 3.1 * st; m = 'white' if r.random() < .6 else 'wood'; gable(s, 8.6, 11.5, h, 3.0, m, 'slate' if r.random() < .5 else 'tin', .6, .3); s.box(m, 6.6, -1.5, 0, 5, 6.4, 3.0); s.side('tin', [(3.9, 3.0), (9.5, 3.0), (9.5, 3.3), (3.9, 3.9)], -5.0, 2.0); s.box('brick', -2.6, 2, h, .9, .9, 4.2); [s.box('lit', q_, -5.80, z, 1.2, .1, 1.3) for q_ in (-2.3, 2.3) for z in ((1.0, 4.1) if st > 1 else (1.0,)) if r.random() < .8]; [s.box('lit', -4.35, q_, 1.2, .1, 1.2, 1.3) for q_ in (-2.6, 2.6) if r.random() < .5]; s.box('walk', 6.6, -9, .02, 3, 9, .08); s.box('walk', 0, -9, .02, 1.1, 7, .08)
    for v0, a in ((-14.5, 180), (-45, 0), (77, 0), (47, 180), (15.5, 0), (-75.5, 180)):
        for u in np.arange(-138, 150, 18.5):
            if abs(abs(u) - 74) < 13.5 or abs(u) < 14 or not inn.buffer(-6).contains(sg.Point(*T(u, v0))) or (abs(u) < 66 and 0 < v0 < 60 ): continue
            mine = v0 == 77 and abs(u - 28.5) < 1; house(u + (0 if mine else r.uniform(-1, 1)), v0, 0 if mine else a, 1.2 if mine else r.uniform(.94, 1.06), 2 if mine else 1 if r.random() < .3 else 2)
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
    s.tube('base', [(*c, .6) for c in np.vstack([P, P[:1]])], .7, 5, cap=False); [s.tube('base', [(*c, 0), (*c, 82)], .5, 5) for c in P]; [s.lamp(*(P[k] + (P[(k + 1) % 6] - P[k]) * t) * 1.04, 10, 900) for k in range(6) for t in (.2, .5, .8)]
    for u, v, w, d, h, a in ((236, 34, 22, 12, 6, 0), (236, 54, 22, 12, 6, 0), (262, 40, 14, 14, 5, 0), (240, -14, 26, 10, 5, 4), (276, -20, 12, 9, 4, 4)): bx('tent', u, v, -.4, w, d, h, a)   # the ones outside, looking in
    [car(s, *T(r.uniform(205, 300), r.uniform(-40, 74)), -.4, r.uniform(0, 360), r) for _ in range(16)]; [(s.tube('iron', [(*T(u, v), 0), (*T(u, v), 11)], .2, 5), s.box('base', *T(u, v), 11, 2, .6, .5), s.lamp(*T(u, v), 10, 700)) for u, v in ((214, 20), (214, -24), (256, 8))]
    for i in range(2600):
        u, v = r.uniform(-560, 420), r.uniform(-330, 620); g = sg.Point(*T(u, v))
        if HX.distance(g) < 16 or (u > 195 and -52 < v < 84) or OUT.distance(g) < 10: continue
        tree(s, 'leaf', *T(u, v), -.5, r.uniform(4, 7), r.uniform(9, 15), r)
    lit, hot, z = s.shoot((*T(28.5, 77), 5), 1780, spp=24 if q else 160, key=3.4, sky=.28, scale=.5 if q else 1); v = grade(lit, hot, z, 1.3, .8, (1650, 900), .02); h, w = v.shape; Q = [s.px((*c, 0)) for c in P]; U_ = [s.px((*c, 82)) for c in P]; mid = np.mean([p_[1] for p_ in Q])
    for k in sorted(range(6), key=lambda k: Q[k][1] + Q[(k + 1) % 6][1]):   # each wall a sheet of light: the picture's own lines running along it, bright breaks in them, brightest at its corners
        j = (k + 1) % 6; near = (Q[k][1] + Q[j][1]) / 2 > mid; tw, th = 1400, 420; a, b = np.meshgrid(np.linspace(0, 1, tw), np.linspace(0, 1, th)); f1, f2, f3 = noise2(401 + k, 5), noise2(411 + k, 6), noise2(421 + k, 4); ln = .5 + .5 * f1(a * 3, b * 46); br = np.clip(f2(a * 22, b * 64) - .36, 0, 1) * 2.6; cloud = .55 + .45 * f3(a * 3, b * 2.4); ed = np.exp(-np.minimum(a, 1 - a) * 24) + .7 * np.exp(-(1 - b) * 26) + .55 * np.exp(-b * 20); tx = (.13 + .20 * ln * cloud + .50 * br * cloud + .55 * ed) * (.95 if near else .60)
        M = cv2.getPerspectiveTransform(np.float32([(0, th), (tw, th), (tw, 0), (0, 0)]), np.float32([Q[k], Q[j], U_[j], U_[k]])); g = cv2.warpPerspective(tx.astype(np.float32), M, (w, h), flags=cv2.INTER_AREA); al = cv2.warpPerspective(np.full((th, tw), .42 if near else .25, np.float32), M, (w, h), flags=cv2.INTER_AREA); v = v * (1 - al) + g
    for a, b in zip(Q, U_): L_ = np.zeros((h, w), np.float32); cv2.line(L_, tuple(int(c * 8) for c in a), tuple(int(c * 8) for c in b), 1., max(1, round(2.2 * w / W)), cv2.LINE_AA, 3); v = v + L_ * .7 + blur(L_, 7 * w / W) * 1.5
    return ring(finish(np.clip(v, 0, 1.25)))

if __name__ == '__main__': run()
