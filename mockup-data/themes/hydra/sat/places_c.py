# places built again from the films' own frames, each with the frame beside it (31 December 2026: "Stop drawing from memory. Always goddamn look up references"): python3 places_c.py OUT [q] name...
import places_a; from places_a import *
P = places.P; P.clear(); run = places.run
def pt(u, v, z=0): return (*uv(u, v), z)
def rot(g, a=24): return sa.rotate(g, a, origin=(0, 0))
def nights(s, lit=(.34, .30, .42), seed=160):
    for i, (l, (p_, b, t)) in enumerate(zip(lit, ((.22, .34, .34), (.34, .40, .26), (.16, .30, .40)))): R, E = windows(seed + i, l, .5, .07, p_, b, t, (.25, 1.)); s.mat_(f'w{i}', tex=R, etex=E)
def taper(s, wall, roof, F, k, z0, z1, uvs=(1.7, 1.9), r=None, cap=True):   # a footprint that narrows as it climbs, windows on its walls
    F = np.asarray(F, float); c = F.mean(0); G = c + (F - c) * k; Q, H_ = np.roll(F, -1, 0), np.roll(G, -1, 0); o = 0 if r is None else int(r.integers(0, 32)); fl = max(1, round((z1 - z0) / uvs[1]))
    for i in range(len(F)): n = max(1, round(np.hypot(*(Q[i] - F[i])) / uvs[0])); s.m[wall].quad((*F[i], z0), (*Q[i], z0), (*H_[i], z1), (*G[i], z1), np.array([(o, o), (o + n, o), (o + n, o + fl), (o, o + fl)]) / 32.)
    if cap: s.flat(roof, [G], z1)
    return G
def foot(x, y, w, d, a, n=4):
    if n > 4: g = np.linspace(0, 2 * np.pi, n, endpoint=False); p = np.c_[np.cos(g) * w / 2, np.sin(g) * d / 2]
    else: p = np.array([(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)])
    c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); return p @ np.array([[c, q], [-q, c]]) + (x, y)
def puff(s, k, x, y, z, R, r, n=7, sq=.8):   # a ball of smoke or fire
    for _ in range(n): d = r.normal(0, 1, 3); d /= np.linalg.norm(d); e = R * r.uniform(.45, .8); c = np.array([x, y, z]) + d * (R - e) * r.uniform(.4, 1) * (1, 1, sq); s.m[k].add(I2[0] * e * (1 + .16 * np.sin(I2[0][:, :1] * 5 + r.uniform(0, 6)) * np.sin(I2[0][:, 1:2] * 6 + r.uniform(0, 6))) * (1, 1, sq) + c, I2[1])

def grid(v): h, w = v.shape; return np.meshgrid((np.arange(w) + .5) / w * W, (np.arange(h) + .5) / h * H)
def warp(X, Y, seed, sc): a, b, c = noise2(seed, 5), noise2(seed + 1, 5), noise2(seed + 2, 7); x, y = X / sc, Y / sc; dx, dy = a(x, y), b(x + 5, y); return lambda ox=0, oy=0: .62 * c(x + .55 * dx + ox, y + .55 * dy + oy) + .5 * (np.abs(c((x + ox) * 2.3 + dx, (y + oy) * 2.3 + dy)) - .25) + .24 * (np.abs(c((x + ox) * 5.1, (y + oy) * 5.1)) - .25)
def spotpx(s, p, v): a = np.asarray(s.px(np.array(p, float))).ravel()[:2]; return a / (v.shape[1] / W)
def plume(v, at_, to, w0, w1, seed, tone=.12, dens=1., heat=.0, power=.8):   # smoke (or, with heat, flame) as a soft body: rolls inside a widening column, lit from the upper left, lit from below by its fire
    X, Y = grid(v); d = np.array(to, float) - at_; L = np.hypot(*d); d /= L; t = ((X - at_[0]) * d[0] + (Y - at_[1]) * d[1]) / L; c = (X - at_[0]) * -d[1] + (Y - at_[1]) * d[0]; T_ = np.clip(t, 0, 1); wd = w0 + (w1 - w0) * T_ ** power; c = c - wd * .5 * np.sin(T_ * 6 + seed) * T_; f = warp(X, Y, seed, max(9., (w0 + w1) * .55)); n, m = f(), f(-.10, -.12)
    env = 1.05 - (np.abs(c) / wd) ** 2; a = np.clip((env + 1.15 * n - .30) * 1.7, 0, 1) * np.clip(t * 14 + .6, 0, 1) * np.clip((1.02 - t) * 2.2, 0, 1) * dens
    if heat: return v * (1 - a * .4) + a * heat * (1 - .55 * T_)
    sh = tone * (1.0 + 2.6 * np.clip(n - m, -.3, .5) - .5 * c / wd) + .42 * np.exp(-T_ * 9) * np.clip(.6 + n, 0, 1); return v * (1 - a) + np.clip(sh, .015, 1) * a
def flames(v, at_, r_, seed): v = plume(v, at_, (at_[0] + r_ * .5, at_[1] - r_ * 2.6), r_ * .8, r_ * .35, seed, heat=1.0, power=1.); X, Y = grid(v); return v + .32 * np.exp(-((X - at_[0]) ** 2 + ((Y - at_[1]) * 1.5) ** 2) / (r_ * 3.2) ** 2)
def heads(v, L, seed, lo=.10, hi=.66):   # cloud as it is from above: heaps of soft round heads, back to front, each lit from the upper left, their edges broken up. L: [x, y, radius, brightness]
    h, w = v.shape; k = w / W; X, Y = grid(v); n1, n2 = noise2(seed, 6), noise2(seed + 1, 7); N = n1(X / 34., Y / 34.) * .6 + n2(X / 13., Y / 13.) * .4; v = v.copy(); A = np.zeros_like(v)
    for x, y, R_, b in L:
        x0, x1, y0, y1 = (int(np.clip(c, 0, m)) for c, m in (((x - R_ * 1.4) * k, w), ((x + R_ * 1.4) * k, w), ((y - R_ * 1.2) * k, h), ((y + R_ * 1.2) * k, h)))
        if x1 - x0 < 2 or y1 - y0 < 2: continue
        dx, dy, n = (X[y0:y1, x0:x1] - x) / R_, (Y[y0:y1, x0:x1] - y) / (R_ * .82), N[y0:y1, x0:x1]; d = np.hypot(dx, dy) * (1 + .62 * n); a = np.clip((1 - d) * 1.9, 0, 1); a = a * a * (3 - 2 * a) * .80; z = np.sqrt(np.clip(1 - d * d, 0, 1)); l = np.clip((-.52 * dx - .62 * dy + .58 * z) * .50 + .40 + .42 * n, 0, 1); V = v[y0:y1, x0:x1]; V[:] = V * (1 - a) + (lo + (hi - lo) * l * b) * a; A[y0:y1, x0:x1] = np.maximum(A[y0:y1, x0:x1], a)
    return v, A
def banks(r, B, dens=1.):   # B: [x, y, width, height, size of a head, brightness]: one bank each, its big heads at the bottom and small ones along the top
    L = []
    for x, y, bw, bh, R_, b in B:
        for i in range(int(60 * dens)): t = r.uniform(-1, 1); e = r.random(); L.append((x + t * bw, y + bh * (.5 - e * (1 - t * t)) , R_ * r.uniform(.7, 1.5) * (1.2 - .6 * e) * (1 - .35 * abs(t)), b * (.55 + .5 * e)))
    return sorted(L, key=lambda c: c[1])

@place
def falcon(q):
    # The Falcon and the Winter Soldier, episode 3: the white arch of the bridge into Madripoor, its cables crossing, and the city lit up across the water. The ring is where the three of them walk in
    s = Scene(); common(s); s.mat_('sea', .10, spec=.12, smooth=True); s.mat_('foam', .16, smooth=True); s.mat_('quay', .36); s.mat_('st', .13); s.mat_('road', .22); s.mat_('arch', .95, emit=.85, smooth=True); s.mat_('cable', .95, emit=.6); s.mat_('rail', .9, emit=1.5); s.mat_('conc', .70); s.mat_('roof', .30); s.mat_('edge', 1, emit=1.7); s.mat_('crown', 1, emit=.85); s.mat_('glow', 1, emit=.30); s.mat_('glow2', 1, emit=.62); s.mat_('pearl', .9, emit=1.0, smooth=True); nights(s, (.40, .34, .5)); r = rnd(131)
    storm(s, 231, -7, .14, x=(-900, 900), y=(-520, 1300), foam=1.4, sc=.5); shore = sg.Polygon([(-900, 92), (-420, 74), (-200, 58), (-90, 40), (-26, 16), (12, -8), (90, -20), (210, -26), (330, -14), (560, -30), (560, 900), (-900, 900)]); s.poly('st', rot(shore), -9, -1.2, wall='quay'); s.poly('quay', rot(shore.difference(shore.buffer(-4))), -1.2, -.6)
    b = uv(-.915, -.404); a = math.degrees(math.atan2(b[1], b[0])); X0, L = 14., 104.
    with at(s, 0, 0, 0, a):
        s.box('road', 140, 0, -2.2, 420, 25, 2.2); [s.box('conc', 140, y, -2.4, 420, 5, 3.0) for y in (-15.2, 15.2)]; [s.box('rail', 140, y, 1.5, 420, .28, .5) for y in (-17.6, 17.6)]; [s.box('conc', 140, y, -3.6, 420, 1.2, 3.8) for y in (-18, 18)]
        [s.box('conc', x, y, 0, 3.4, .3, .06) for x in range(-60, 340, 9) for y in (-4.4, 4.4)]; [s.box('conc', 140, y, 0, 420, .22, .05) for y in (-.4, .4, -11.6, 11.6)]
        for x in (X0 - 2, X0 + 2 * L + 2): s.box('conc', x, 0, -10, 15, 44, 9.4)
        t = np.linspace(-1, 1, 61); zz = 39 * (1 - np.abs(t) ** 2.1) - 1.2; off = 1.5 + 17.2 * np.abs(t) ** 1.55; xx = X0 + L * (1 + t); tz = np.gradient(zz, xx)
        for q_ in (-1, 1):   # two legs that lean together and meet at the top
            R = []
            for x, z, o, d, tt in zip(xx, zz, off, tz, t): h, w = 2.6 + 2.2 * abs(tt) ** 2, 3.3 + 2.0 * abs(tt) ** 2; n = np.array([-d, 1.]) / math.hypot(d, 1); R.append([(x + n[0] * h * k, q_ * o + w * j, z + n[1] * h * k) for j, k in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))])
            loft(s, 'arch', R)
            for i in range(3, 58): x, z, o = xx[i], zz[i], off[i]; [z > 4 and X0 - 2 < x + g < X0 + 2 * L + 2 and s.tube('cable', [(x, q_ * o, z - 1), (x + g, q_ * 15.6, .4)], .15, 4, cap=False) for g in ((-1) ** i * (.42 * z + 3),)]
        for i in range(24): x = -40 + i * 15.5; [s.box('rail', x, y, 5.6, .8, .8, .5) for y in (-13.2, 13.2)]; [s.tube('conc', [(x, y, .4), (x, y, 5.6)], .12, 4) for y in (-13.2, 13.2)]
        for x, y, g in ((58, -6.6, 180), (96, 2.4, 0), (150, -2.6, 180), (171, 7, 0), (214, -7, 180), (252, 2.4, 0), (30, 7, 0)): car(s, x, y, 0, g, r, True, 1.25)
    px = lambda v: 2547 / (1000 + v * .81); free = lambda v: max(6., (205 - v * .588 * px(v) - 8) / (.81 * px(v))); land = shore.buffer(-7); way = sg.LineString([(-10, -4), (170, 70)]).buffer(15); done = []
    def put(u, v, w, d, h, kind, turn=0):
        x, y = uv(u, v); k = f'w{int(r.integers(0, 3))}'; g = 24 + turn
        if kind == 0: F = foot(x, y, w, d, g); taper(s, k, 'roof', F, 1, -1, h, r=r); s.poly('edge' if r.random() < .10 else 'roof', sg.Polygon(foot(x, y, w, d, g)).difference(sg.Polygon(foot(x, y, w - .7, d - .7, g))), h, h + .5); r.random() < .5 and s.box('conc', x, y, h, w * .5, d * .5, 1.8, g)
        elif kind == 1: G = taper(s, k, 'roof', foot(x, y, w, d, g), .86, -1, h * .55, r=r); G = taper(s, k, 'roof', x_ := (G.mean(0) + (G - G.mean(0)) * .84), .8, h * .55, h * .86, r=r); taper(s, 'crown', 'crown', G.mean(0) + (G - G.mean(0)) * .7, .3, h * .86, h * .95); s.tube('edge', [(x, y, h * .94), (x, y, h * 1.06)], [.35, .1], 5)
        elif kind == 2: taper(s, k, 'roof', foot(x, y, w, w, 0, 18), .97, -1, h * .92, r=r); s.lathe('crown' if r.random() < .2 else 'conc', [(w * .46, 0), (w * .40, h * .03), (w * .24, h * .06), (0, h * .08)], x, y, h * .92, 18)
        elif kind == 3: F = foot(x, y, w, d, g); G = taper(s, k, 'roof', F, .30, -1, h * .94, r=r); [s.tube('edge', [(*F[i], 0), (*G[i], h * .94)], .24, 4) for i in range(4)]; s.tube('crown', [(x, y, h * .93), (x, y, h * 1.06)], [.8, .1], 6)
        elif kind == 4: [s.tube('conc', [(x + 2.6 * math.cos(b_), y + 2.6 * math.sin(b_), -1), (x + .8 * math.cos(b_), y + .8 * math.sin(b_), h * .6)], .7, 6) for b_ in (0, 2.09, 4.19)]; s.m['pearl'].add(I2[0] * h * .062 + (x, y, h * .30), I2[1]); s.m['pearl'].add(I2[0] * h * .048 + (x, y, h * .62), I2[1]); s.m['pearl'].add(I2[0] * h * .02 + (x, y, h * .76), I2[1]); s.tube('edge', [(x, y, h * .6), (x, y, h)], [.6, .1], 6)
    for u, v, w, h, kind in ((66, 10, 17, 70, 3), (-46, 62, 9, 50, 4), (24, 40, 13, 47, 1), (112, 8, 13, 58, 1), (-104, 72, 12, 39, 1), (158, 0, 14, 74, 2), (-6, 52, 10, 40, 2), (-166, 84, 12, 36, 3), (204, 6, 15, 66, 1), (-250, 92, 12, 34, 1), (138, 30, 14, 54, 3)): put(u, v, w, w, h, kind); done.append((u, v, w))
    for v in np.arange(2, 330, 13.5):
        for u in np.arange(-430, 330, 13.0):
            u_, v_ = u + r.uniform(-2.5, 2.5), v + r.uniform(-2.5, 2.5); p = sg.Point(u_, v_)
            if not land.contains(p) or way.contains(p) or any(math.hypot(u_ - a_, v_ - c_) < 6 + w_ * .5 for a_, c_, w_ in done) or r.random() < .08: continue
            f = free(v_); h = f * r.uniform(.30, .74) if r.random() < .8 else f * r.uniform(.75, 1.0); near = v_ < shore.boundary.distance(p) + 0; h = min(h, 11 + shore.boundary.distance(p) * 2.2); put(u_, v_, r.uniform(7, 11), r.uniform(7, 11), max(5, h), int(r.choice([0, 0, 0, 0, 1, 2])), r.uniform(-8, 8))
    for i in range(520):   # their light on the water
        u = r.uniform(-430, 330); B = shore.boundary.intersection(sg.LineString([(u, -60), (u, 200)]))
        if B.is_empty: continue
        v0 = getattr(B, 'y', None) or 40; w = r.uniform(.4, 1.3); v = v0 - 1
        for j in range(int(r.integers(2, 9))): l = r.uniform(2, 7); v -= l + r.uniform(1, 4); du = r.uniform(-.5, .5); s.m['glow2' if j < 2 and r.random() < .5 else 'glow'].quad(*[pt(u + du + a_, v + b_, -5.2) for a_, b_ in ((-w / 2, 0), (w / 2, 0), (w / 2, l), (-w / 2, l))])
    lit, hot, z = s.shoot((0, 0, 1), 1000, spp=24 if q else 160, key=1.9, sky=.22, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.2, .55, (1500, 900), .02)))

@place
def hulk(q):
    # The Incredible Hulk: Culver's great lawn under the college tower, the army's trucks burning on it and the gunship down
    s = Scene(); common(s); s.mat_('land', .25, smooth=True); s.mat_('road', .36); s.mat_('walk', .54); s.mat_('stone', .66); s.mat_('stone2', .48); s.mat_('slate', .34); s.mat_('lit', .9, emit=2.6); s.mat_('dark', .06); s.mat_('truck', .62, spec=.3); s.mat_('burnt', .10); s.mat_('fire', 1, emit=3.6, smooth=True); s.mat_('fire2', 1, emit=1.5, smooth=True); s.mat_('smoke', .34, smooth=True); r = rnd(52); n1, n2 = noise2(101), noise2(102, 6)
    cr = [(*uv(u, v), a, d) for u, v, a, d in ((0, 0, 4.6, 1.2), (-7, 5, 2.4, .6), (6, -5, 2.2, .6), (11, 6, 2.6, .7), (-13, -4, 2., .5), (18, 1, 2.2, .6), (-3, -10, 1.8, .5))]
    def land(x, y):
        z = .35 * n1(x * .02, y * .02) + .05 * n2(x * .4, y * .4)
        for a, b, w, d in cr: t = np.hypot(x - a, y - b) / w; z = z - d * np.exp(-t ** 2 * 1.4) + d * .6 * np.exp(-((t - 1.35) / .35) ** 2) * (1 + .4 * n2(x * .7, y * .7))
        return z
    s.ground('land', land, -260, 260, -190, 330, 1100, 1100); Z = lambda x, y: float(land(np.array(x, float), np.array(y, float))); oval = lambda k: rot(sg.box(-74 + 20, -34 + 20, 100 - 20, 26 - 20).buffer(20 + k, 24)); s.poly('road', oval(7.5).difference(oval(0)), -1, .5); s.poly('walk', oval(0).difference(oval(-1.6)), -1, .6); s.poly('walk', oval(9.4).difference(oval(7.5)), -1, .6); [s.poly('road', rot(sg.LineString(l).buffer(3.6)), -1, .45) for l in (((-78, -4), (-240, -20)), ((104, -4), (260, 6)), ((10, -36), (22, -190)))]
    with at(s, *uv(16, 40), .4, 24):   # the college: its square tower and turret, two long wings with steep roofs and gables, a round chapter house at one end
        def wing(x0, x1, y0, y1, h, rh): M = moved(s, Rz(90), ((x0 + x1) / 2, (y0 + y1) / 2, 0)); M.__enter__(); gable(s, y1 - y0, x1 - x0, h, rh, 'stone', 'slate', .5, .3); M.__exit__(None, None, None)
        def cone(x, y, R, h, rh, n=10): s.lathe('stone', [(R, 0), (R, h), (R * 1.1, h + .3), (R * 1.1, h + .9)], x, y, 0, n); s.lathe('slate', [(R * 1.12, h + .9), (0, h + .9 + rh)], x, y, 0, n)
        wing(-46, -4, 0, 12, 10.5, 6.4); wing(4, 46, 0, 12, 10.5, 6.4); wing(-62, -46, 1, 11, 7.5, 5); wing(46, 60, 1, 11, 7.5, 5)
        for x in (-46, 46): s.box('stone', x, 14, 0, 11, 34, 10); moved_ = None; None
        for x, h in ((-35, 12.6), (-20.5, 12.6), (20.5, 12.6), (35, 12.6)):   # gabled fronts
            with moved(s, Rz(0), (x, 1.6, 0)): gable(s, 7.4, 6.4, h - 1, 5, 'stone', 'slate', .3, .28); [s.box('lit' if r.random() < .6 else 'dark', o, -3.25, z, 1.0, .14, 2.3) for o in (-1.7, 0, 1.7) for z in (2, 6.4)]
        for x in np.arange(-44, 45, 3.6):
            if abs(x) < 7 or min(abs(x - o) for o in (-35, -20.5, 20.5, 35)) < 4.4: continue
            [s.box('lit' if r.random() < .5 else 'dark', x, -.02, z, 1.2, .2, 2.2) for z in (2, 6.2)]; s.box('stone2', x + 1.8, -.4, 0, .7, .9, 8.4)
        s.box('stone', 0, 0, 0, 10.5, 11, 25); s.box('stone2', 0, 0, 25, 11.6, 12.1, 1); s.box('stone', 0, 0, 26, 11, 11.5, .7); [s.box('stone', x, y, 26.7, 1.5, 1.2, 1.4) for x in np.arange(-4.8, 5, 2.4) for y in (-5.2, 5.2)]; [s.box('stone', x, y, 26.7, 1.2, 1.5, 1.4) for y in np.arange(-3, 4, 2.4) for x in (-4.9, 4.9)]; [s.box('stone2', x, y, 0, 1.6, 1.6, 26) for x in (-5.4, 5.4) for y in (-5.6, 5.6)]
        [s.box('lit', x, -5.6, z, 1.1, .16, h) for x in (-2.2, 0, 2.2) for z, h in ((19, 4.4), (12, 3.4))]; [s.box('lit', x, y, 19, .16, 1.1, 4.4) for x in (-5.35, 5.35) for y in (-2.2, 0, 2.2)]; s.side('dark', [(-2.6, 0), (2.6, 0), (2.6, 4), (1.6, 5.8), (0, 6.6), (-1.6, 5.8), (-2.6, 4)], -5.75, -5.5); s.side('lit', [(-1.5, 0), (1.5, 0), (1.5, 3.4), (0, 4.8), (-1.5, 3.4)], -5.9, -5.7)
        s.lathe('stone', [(2.1, 0), (2.1, 30.4), (2.4, 30.6), (2.4, 31.2)], 5.4, 5.6, 0, 10); s.lathe('slate', [(2.5, 31.2), (0, 37.5)], 5.4, 5.6, 0, 10)
        cone(-52, -1.5, 3.0, 11, 7.5); cone(52, -1.5, 3.0, 11, 7.5); cone(-68, 5, 6.6, 7.5, 9, 16); cone(12, 1, 1.5, 14.5, 5); [s.box('stone2', x, 6, 14, 1.3, 1.3, 5.5) for x in (-40, -27, -13, 14, 27, 40)]
        [car(s, x, -13.6, .1, 90 + r.uniform(-3, 3), r, False, 1.15) for x in np.arange(-66, 66, 3.7) if abs(x) > 5 and r.random() < .9]
    FI = []
    def hum(u, v, a, burn=0, tip=0):
        x, y = uv(u, v); k = 'burnt' if burn else 'truck'; M = Rz(a)
        if tip: M = M @ np.array([[1, 0, 0], [0, .1, -.995], [0, .995, .1]])
        with moved(s, M * 1.35, (x, y, Z(x, y) + (1.4 if tip else 0))):
            s.box(k, 0, 0, .55, 4.8, 2.1, .75); s.box(k, -.7, 0, 1.3, 2.4, 1.9, .75); s.box('pane', -.7, 0, 1.45, 2.44, 1.7, .4); [s.tube('iron', [(q_, o - .18, .5), (q_, o + .18, .5)], .5, 12) for q_ in (-1.55, 1.55) for o in (-1.05, 1.05)]
            if not burn: s.lathe('truck', [(.55, 0), (.5, .3), (0, .32)], -.7, 0, 2.05, 12); s.tube('iron', [(-.7, 0, 2.2), (1.1, 0, 2.35)], .09, 6)
        if burn:
            FI.append((x, y, 2.4, burn)); s.lamp(x, y, 4.5, 700)
    for u, v, a, b_, t in ((-33, 5, 40, 11, 1), (-20, 13, 160, 9, 0), (26, -14, 70, 0, 1)): hum(u, v, a, b_, t)
    for u, v in ((-46, -10), (-30, -21), (-8, -27), (14, -26), (46, -18), (58, -4), (-54, 6)): hum(u, v, math.degrees(math.atan2(-uv(u, v)[1], -uv(u, v)[0])) + r.uniform(-10, 10))
    x, y = uv(33, 6)
    with moved(s, Rz(140) @ np.array([[.94, 0, .34], [0, 1, 0], [-.34, 0, .94]]) * 1.5, (x, y, 1.6)):   # the gunship, down
        loft(s, 'burnt', [[(u, w_ * math.cos(t), 1.2 + h_ * math.sin(t)) for t in np.linspace(0, 6.283, 12, False)] for u, w_, h_ in ((3.6, .1, .1), (3, .6, .7), (1.6, .9, 1.1), (-.8, .9, 1.1), (-2.2, .4, .5), (-7, .16, .2))]); s.box('burnt', 0, 0, .9, 1.2, 4.6, .2); s.box('burnt', -7, 0, 1, .7, .14, 1.7); [s.box('iron', L_, 0, 2.7, 6.4, .34, .08, a) for a, L_ in ((20, 2.4), (110, 0), (205, -1.6))]
    FI.append((x, y, 3, 20)); s.lamp(x, y, 6, 1500)
    for i in range(300): d, t = abs(r.normal(0, 8)) + 1.2, r.uniform(0, 6.283); x, y = d * math.cos(t), d * math.sin(t); s.box('stone2' if r.random() < .4 else 'land', x, y, Z(x, y), r.uniform(.15, .7), r.uniform(.15, .6), r.uniform(.1, .5), r.uniform(0, 90))
    s.lamp(*uv(-2, -3), 5, 420); K = rot(sg.box(-62, 22, 88, 66))
    for i in range(1500):
        u, v = r.uniform(-190, 170), r.uniform(-120, 190); p = sg.Point(*uv(u, v))
        if oval(12).contains(p) or K.contains(p) or abs(v + 4 + .1 * u) < 7 or (abs(u - 12) < 7 and v < 0) or r.random() > .7: continue
        tree(s, 'leaf' if r.random() < .6 else 'leaf2', *uv(u, v), .2, r.uniform(3.2, 5.6), r.uniform(8, 14), r)
    lit, hot, z = s.shoot((0, 0, 1), 735, spp=24 if q else 160, key=3.8, sky=.30, scale=.5 if q else 1); v = grade(lit, hot, z, 1.35, .7, (900, 640), .03)
    for i, (x, y, h_, b_) in enumerate(FI): a = spotpx(s, (x, y, h_), v); v = plume(v, a, a + (30 + b_ * 2.2, -70 - b_ * 4.4), 5, 13 + b_ * .9, 301 + i, tone=.10); v = flames(v, a, 5 + b_ * .22, 311 + i)
    return ring(finish(np.clip(v, 0, 1.2)))

@place
def widow(q):
    # Black Widow: the Red Room up in the clouds. A tall ringed drum of a tower, a hub under it, and long heavy gantries reaching out on two decks, engines burning underneath
    s = Scene(); common(s); s.mat_('hull', .62, spec=.25); s.mat_('hull2', .36, spec=.3); s.mat_('dark', .09, spec=.2); s.mat_('lit', .9, emit=2.2); s.mat_('jet', 1, emit=4.); s.mat_('cloud', .80, smooth=True); s.mat_('cloudf', .22); s.mat_('smoke', .16, smooth=True); s.mat_('fire', 1, emit=3.2, smooth=True); s.mat_('fire2', 1, emit=1.3, smooth=True); r = rnd(33); n1, n2, n3 = noise2(91), noise2(92, 6), noise2(93, 7)
    s.lathe('hull', [(0, -78), (17, -78), (19, -74), (19, -52), (22, -50), (22, -44), (30, -38), (36, -30), (38, -22), (38, 14), (35, 18), (30, 20), (30, 25), (22, 28), (17.5, 30)], n=36); [s.lathe('dark', [(38.3, z), (38.3, z + 2.2)], n=36) for z in (-20, -4, 7)]; [s.lathe('dark', [(19.3, z), (19.3, z + 1.6)], n=36) for z in (-70, -64, -58)]
    for i in range(16): s.lathe('hull' if i % 2 else 'hull2', [(17.6 if i % 2 else 16, 30 + i * 5), (17.6 if i % 2 else 16, 35 + i * 5), (15, 35 + i * 5)], n=36)   # the ringed drum
    s.lathe('hull', [(17.6, 110), (18.6, 112), (18.6, 116), (14, 119), (0, 120)], n=36); s.lathe('lit', [(16.3, 36.4), (16.3, 38)], n=36); s.lathe('lit', [(16.3, 66.4), (16.3, 68)], n=36); s.lathe('lit', [(18.8, 113), (18.8, 114.4)], n=36); [s.tube('hull', [(x, y, 118), (x, y, 118 + h)], [w, .2], 6) for x, y, w, h in ((0, 0, 1.4, 34), (6, 3, .7, 18), (-5, -4, .7, 15))]
    for i in range(36): a = i * 10; c, w = math.cos(math.radians(a)), math.sin(math.radians(a)); s.box('hull2', c * 38.4, w * 38.4, -22, 1.6, 2.4, 34, a); (i % 3 == 0) and s.box('lit', c * 38.9, w * 38.9, 1.2, .5, 3.4, 2, a); s.box('hull2', c * 26, w * 26, 25, 3, 4, r.uniform(2, 6), a)
    def arm(a, L, z, W_=17., H_=19., bent=0):   # a gantry: a long armoured box, its trussed side, hatches and rails along the top, a stepped end
        with at(s, 0, 0, z, a):
            s.box('hull2', (30 + L) / 2, 0, 0, L - 30, W_, H_); s.box('hull', (30 + L) / 2, 0, H_, L - 34, W_ + 1.4, 1.6); s.box('hull', (30 + L) / 2, 0, -1.4, L - 34, W_ + 1.4, 1.6); n = int((L - 34) / 9.4)
            for i in range(n):
                x = 38 + i * 9.4; [s.box('hull', x, q_ * (W_ / 2 + .5), 0, 1.7, 1.2, H_) for q_ in (-1, 1)]; [s.tube('hull', [(x + .8, q_ * (W_ / 2 + .6), 1 if i % 2 else H_ - 1), (x + 8.6, q_ * (W_ / 2 + .6), H_ - 1 if i % 2 else 1)], .6, 5) for q_ in (-1, 1)]; [s.box('dark', x + 4.7, q_ * (W_ / 2 + .15), 4, 5.6, .5, H_ - 8) for q_ in (-1, 1)]
                if i % 3 == 1: [s.box('lit', x + 4.7, q_ * (W_ / 2 + .5), H_ * .45, 5, .3, 1.5) for q_ in (-1, 1)]
                s.box('hull2' if i % 2 else 'dark', x + 4.7, 0, H_ + 1.6, 6.2, 8, r.uniform(.6, 3.2)); (i % 4 == 2) and s.box('hull', x + 4.7, r.uniform(-3, 3), H_ + 1.6, 8, 6, r.uniform(5, 9))
            [s.tube('hull', [(36, q_, H_ + 3.2), (L - 4, q_, H_ + 3.2)], .35, 4) for q_ in (-W_ / 2, W_ / 2)]; s.side('hull', [(L, -2), (L + 13, 3), (L + 15, H_ * .55), (L + 8, H_ + 2), (L, H_ + 2)], -W_ / 2 - .6, W_ / 2 + .6); s.box('lit', L + 14.6, 0, H_ * .3, .8, W_ * .7, 1.8)
            s.side('hull', [(28, -14), (62, -1), (28, -1)], -4, 4)
    for i, L in enumerate((150, 132, 146, 138, 150)): arm(8 + 72 * i, L, -2)
    for i, L in enumerate((118, 128, 112, 124, 116)): arm(44 + 72 * i, L, -34, 14, 15)
    for i in range(5):   # the engines, seven to a group
        a = math.radians(44 + 72 * i); cx, cy = 28 * math.cos(a), 28 * math.sin(a)
        for j in range(7): g = j * 1.047; x, y = cx + (4.6 * math.cos(g) if j else 0), cy + (4.6 * math.sin(g) if j else 0); s.lathe('hull', [(2.2, -8), (1.7, 0)], x, y, -42, 12); s.lathe('jet', [(0, -7), (2.0, -8)], x, y, -42, 12); s.tube('jet', [(x, y, -50), (x, y, -66)], [1.5, .2], 6)
    s.lamp(0, 0, -96, 26000); s.lamp(0, 0, 190, 16000); None
    FI = [(66, 36, 24), (98, -24, 22)]; [s.lamp(*uv(u, v), z + 10, 2600) for u, v, z in FI]
    lit, hot, z = s.shoot((*uv(0, 0), 24), 1230, spp=24 if q else 160, key=4.0, sky=.30, scale=.5 if q else 1); v = grade(lit, hot, z, 1.25, .7, (1300, 800), .03); sky = cv2.GaussianBlur(((z <= 0) | (z > 50000)).astype(np.float32), (0, 0), .6); g = np.full_like(v, .05); Y_ = lambda y: .55 + .45 * y / H
    B = [(r.uniform(300, 1240), y, r.uniform(90, 190) * Y_(y), r.uniform(34, 70) * Y_(y), r.uniform(26, 44) * Y_(y), r.uniform(.62, 1.0)) for y in np.linspace(-20, 480, 17) for _ in range(2)]; g, _ = heads(g, banks(r, B), 321); v = v * (1 - sky) + g * sky
    for i, (u, w_, h_) in enumerate(FI): a = spotpx(s, (*uv(u, w_), h_), v); v = plume(v, a, a + (120, -105 - 12 * i), 6, 34, 331 + i, tone=.09, dens=.94); v = flames(v, a, 6.5, 341 + i)
    v, _ = heads(v, banks(r, [(500, 418, 120, 56, 34, .95), (1130, 410, 110, 60, 36, .9), (505, 262, 60, 30, 20, .8)], .8), 351)   # cloud over the ends of the nearest arms
    return ring(finish(np.clip(v, 0, 1.2)))

@place
def tva(q):
    # Loki: the TVA's city as they see it from the canteen and past the statue. Tall thin columns with a wide lit saucer strung on each, one behind another, over a floor of lights with roads through the air
    s = Scene(); common(s); s.mat_('st', .06); s.mat_('conc', .62, spec=.35, smooth=False); s.mat_('conc2', .40, spec=.3); s.mat_('dark', .07); s.mat_('rim', 1, emit=2.4); s.mat_('win', 1, emit=1.5); s.mat_('low', 1, emit=1.1); s.mat_('road', .40); s.mat_('line', 1, emit=.9); s.mat_('car', 1, emit=3.0); s.mat_('roof', .26); s.mat_('dome', .5, spec=.2, smooth=True); nights(s, (.40, .34, .5), 660); r = rnd(151); F = -150.
    s.m['st'].quad((-1500, -1200, F - 2), (1500, -1200, F - 2), (1500, 2400, F - 2), (-1500, 2400, F - 2))
    def spin(u, v, k=1., z=0., top=150.):   # one column and its saucer
        x, y = uv(u, v); L = lambda key, prof, n=48: s.lathe(key, [(a * k, z + b * k) for a, b in prof], x, y, 0, n); n = 40 if k > .8 else 26; bot = (F - z) / k; tp = top / k
        L('conc', [(9, bot), (9, bot + 6), (6, bot + 14), (4.6, bot + 30), (4.4, -72), (6.2, -58), (6.6, -52), (5.6, -47), (6.6, -41), (9, -37), (9.6, -33), (8.2, -30), (10.5, -25), (15, -19), (17, -16.6), (17, -14.6), (23, -9.4), (28, -6.4), (29.4, -5)], n)
        L('rim', [(29.5, -5), (29.7, -3.6), (29.5, -2.2)], n); L('conc', [(29.4, -2.2), (30, -1.6), (30, -.4), (27, 1.2)], n); L('conc2', [(27, 1.2), (24.4, 2.5), (22, 3.6)], n); L('dark', [(22, 3.6), (21.4, 3.3), (20.6, 4.2)], n); L('conc', [(20.6, 4.2), (16, 6.6), (13.4, 7.8)], n); L('rim', [(13.4, 7.8), (13.3, 9.3)], n); L('conc', [(13.3, 9.3), (13.8, 9.6), (13.2, 10.6), (9.6, 13.2), (7.2, 17), (5.6, 22), (4.7, 30), (4.5, 34), (5.7, 35), (5.7, 38), (4.4, 39), (4.1, 70), (5.2, 71), (5.2, 75), (3.9, 76), (3.7, tp - 8), (2.4, tp - 4), (.5, tp), (0, tp + .1)], n)
        for i in range(24 if k > .8 else 12): g = i * 6.283 / (24 if k > .8 else 12); c, w = math.cos(g), math.sin(g); s.tube('conc2', [(x + c * 29.6 * k, y + w * 29.6 * k, z - .3 * k), (x + c * 22 * k, y + w * 22 * k, z + 4.0 * k)], .42 * k, 4, cap=False); s.box('win', x + c * 19.4 * k, y + w * 19.4 * k, z - 13.4 * k, 1.1 * k, 2.6 * k, 1.5 * k, math.degrees(g)); (i % 3 == 0) and s.tube('conc2', [(x + c * 4.6 * k, y + w * 4.6 * k, z + 26 * k), (x + c * 3.9 * k, y + w * 3.9 * k, z + (tp - 12) * k)], .34 * k, 4, cap=False)
        [s.lathe('win', [(rr * k, z + b * k), (rr * k, z + (b + 1.0) * k)], x, y, 0, 24) for rr, b in ((6.75, -52), (4.75, -96), (5.8, 36), (5.3, 72.6))]
    spin(0, 0, 1.0, -8, 190); done = [(0, 0, 38)]
    for u, v, k, z in ((70, 62, .92, 4), (-74, 44, .80, -6), (-20, 120, .84, 10), (58, 150, .8, -4), (120, 8, .86, -20), (128, 116, .8, 8), (-120, 126, .8, 2), (-64, 186, .78, -4), (20, 214, .8, 6), (104, 218, .78, -8), (44, -74, .66, -62), (-48, -52, .60, -66), (-150, 20, .74, -18), (-200, 84, .76, 4), (-210, 190, .74, 0), (170, -44, .7, -44), (-140, -60, .62, -60), (166, 190, .76, 10)): spin(u, v, k, z, 175 - 5 * abs(z) ** .5); done.append((u, v, 34 * k))
    bx = lambda key, u, v, z, w, d, h, a=0: s.box(key, *uv(u, v), z, w, d, h, 24 + a)
    for v in np.arange(-190, 420, 13):   # the floor: blocks upon blocks, all their windows on
        for u in np.arange(-330, 260, 13):
            a, b = u + r.uniform(-3, 3), v + r.uniform(-3, 3)
            if r.random() < .06: continue
            h = r.gamma(2.2, 13) + 6; h = min(h, 88 if min(math.hypot(a - c, b - d) - e for c, d, e in done) > 0 else 40); w, d = r.uniform(6, 12), r.uniform(6, 12); k = f'w{int(r.integers(0, 3))}'; x, y = uv(a, b); G = taper(s, k, 'roof', foot(x, y, w, d, 24 + r.uniform(-4, 4)), 1 if r.random() < .8 else .7, F, F + h, (1.5, 1.7), r)
            for _ in range(int(r.integers(1, 4))): t = r.random(); bx('conc2' if t < .6 else 'roof', a + r.uniform(-3, 3), b + r.uniform(-3, 3), F + h, r.uniform(1.5, 5), r.uniform(1.5, 5), r.uniform(1, 6))
            if r.random() < .35: bx('low', a + r.uniform(-4, 4), b - d / 2 - .3, F + h * r.uniform(.3, .95), r.uniform(1.5, 5), .5, r.uniform(.5, 1.3))
            if r.random() < .10: s.tube('conc2', [(x, y, F + h), (x, y, F + h + r.uniform(12, 34))], [.7, .2], 5)
            if r.random() < .05: s.lathe('dome', [(w * .55 * math.cos(g), F + h + w * .5 * math.sin(g)) for g in np.linspace(0, 1.57, 8)], x, y, 0, 20)
    def road(P, z, w=2.8):   # a road through the air, its light down the middle, traffic on it
        A = np.array([uv(*p) for p in P]); g = np.linspace(0, 1, 60); i = np.linspace(0, 1, len(A)); from_ = np.array([np.interp(g, i, A[:, k]) for k in (0, 1)]).T; ker = np.ones(9) / 9; sm = np.array([np.convolve(np.pad(from_[:, k], 4, 'edge'), ker, 'valid') for k in (0, 1)]).T; T = np.gradient(sm, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; N = np.c_[-T[:, 1], T[:, 0]]
        for a, b, na, nb in zip(sm, sm[1:], N, N[1:]):
            for key, o0, o1, dz in (('road', -w, w, 0), ('line', -w, -w + .5, .12), ('line', w - .5, w, .12)): s.m[key].quad((*(a + na * o0), z + dz), (*(a + na * o1), z + dz), (*(b + nb * o1), z + dz), (*(b + nb * o0), z + dz))
            for o in (-w, w): s.m['road'].quad((*(a + na * o), z - 1.6), (*(b + nb * o), z - 1.6), (*(b + nb * o), z), (*(a + na * o), z))
        for j in range(3, 57, 5): s.box('car', *(sm[j] + N[j] * r.choice([-1.2, 1.2])), z + .5, 3.0, 1.3, .9, math.degrees(math.atan2(T[j, 1], T[j, 0]))); (j % 10 == 3) and s.tube('conc2', [(*sm[j], F), (*sm[j], z - 1.4)], .9, 6)
    for P, z in ((((-330, -30), (-160, -34), (-40, -70), (60, -46), (180, -80), (260, -76)), -92), (((-330, 86), (-160, 76), (-40, 88), (60, 104), (200, 66), (280, 80)), -76), (((-260, 150), (-90, 158), (40, 178), (180, 156), (280, 170)), -60), (((-96, -170), (-88, -20), (-34, 74), (-30, 260)), -84), (((86, -170), (92, -20), (98, 84), (72, 260)), -66)): road(P, z)
    for i in range(60): bx('car', r.uniform(-260, 200), r.uniform(-60, 240), r.uniform(-90, 10), 2.6, 1.0, .7, r.uniform(0, 180))
    [s.lamp(*pt(u, v, -110), 5200) for u, v in ((-60, 90), (50, 60), (10, 160), (-150, 60), (110, 120), (0, -60))]
    lit, hot, z = s.shoot((*uv(0, 0), -4), 560, spp=24 if q else 160, key=2.5, sky=.20, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.2, .55, (560, 420), .10)))

@place
def wakanda(q):
    # Black Panther: the Golden City. Ribbed drums with domed heads, tall curved blades, thatched cones, stacked slabs, packed along the bend of the river with the forest right up to it, and the shield over all of it
    s = Scene(); common(s); s.mat_('land', .20, smooth=True); s.mat_('sea', .05, spec=.06); s.mat_('clay', .60); s.mat_('clay2', .40); s.mat_('pale', .78); s.mat_('dark', .08); s.mat_('lit', 1, emit=1.1); s.mat_('path', .44); s.mat_('thatch', .42); s.mat_('low', .20); s.mat_('low2', .28); r = rnd(111); n1, n2 = noise2(211), noise2(212, 6); from scipy.spatial import cKDTree
    RV = [(150, -330), (128, -210), (104, -120), (94, -40), (88, 30), (62, 100), (10, 170), (-30, 260), (40, 400)]; RL = rot(sg.LineString([tuple(p) for p in np.array([np.interp(np.linspace(0, 8, 90), range(9), [p[k] for p in RV]) for k in (0, 1)]).T])).buffer(15, 8).buffer(-3).buffer(3); KT = cKDTree(np.array(rot(sg.LineString(RV)).segmentize(3).coords))
    def land(x, y): d = KT.query(np.c_[np.ravel(x), np.ravel(y)])[0].reshape(np.shape(x)); h = np.hypot(x, y); return -4 * (1 - np.clip((d - 14) / 5, 0, 1)) + np.clip((h - 215) / 260, 0, 1) ** 1.25 * (74 + 60 * n2(x * .008, y * .008)) * np.clip((d - 14) / 90, 0, 1)
    s.ground('land', land, -700, 700, -620, 1000, 900, 900); s.m['sea'].quad((-900, -900, -1.6), (900, -900, -1.6), (900, 1300, -1.6), (-900, 1300, -1.6)); Z = lambda x, y: float(land(np.array([x], float), np.array([y], float))[0])
    def rib(key, k2, R0, R1, z0, z1, x, y, step=3.6, n=26, a=.93):   # a drum of ledges
        m = max(2, int((z1 - z0) / step)); P_ = []
        for i in range(m): t = i / m; R = R0 + (R1 - R0) * t; h0 = z0 + (z1 - z0) * t; h1 = z0 + (z1 - z0) * (i + 1) / m; P_ += [(R, h0), (R, h0 + (h1 - h0) * .52), (R * a, h0 + (h1 - h0) * .52), (R * a, h1)]
        s.lathe(key, P_, x, y, 0, n)
    def tw(x, y, R, h, kind, g=0):
        z = Z(x, y) - 1; key = 'clay' if r.random() < .5 else 'pale' if r.random() < .5 else 'clay2'; band = lambda t, rr: s.lathe('lit', [(rr * 1.02, z + h * t), (rr * 1.02, z + h * t + .8)], x, y, 0, 22)
        if kind == 0: rib(key, None, R, R * .93, z, z + h * .86, x, y); s.lathe(key, [(R * .98, z + h * .86), (R * 1.06, z + h * .88), (R * 1.06, z + h * .90), (R * .72, z + h * .90), (R * .72, z + h * .95), (R * .42, z + h * .95), (R * .42, z + h * .99), (R * .08, z + h * .99), (R * .05, z + h * 1.14), (0, z + h * 1.14)], x, y, 0, 22); band(.86, R * .95)
        elif kind == 1:   # the curved blade
            L = []; m = int(h / 2.0)
            for i in range(m + 1): t = i / m; w = R * 1.25 * max(.03, 1 - t ** 2.0) ** .8; e = 1 if i % 2 else .92; b = np.linspace(0, 6.283, 18, False); X = np.c_[np.cos(b) * w * e - R * .75 * t ** 2, np.sin(b) * R * .50 * e * (1 - .92 * t)]; c, q_ = math.cos(math.radians(g)), math.sin(math.radians(g)); L.append(np.c_[X[:, 0] * c - X[:, 1] * q_ + x, X[:, 0] * q_ + X[:, 1] * c + y, np.full(18, z + h * t)])
            loft(s, key, L); s.tube('lit', [np.array([x, y, z + h * t]) + Rz(g) @ np.array([R * 1.26 * max(0, 1 - t ** 2.0) ** .8 - R * .75 * t ** 2, 0, 0]) for t in np.linspace(.04, .97, 14)], .22, 5) if h > 60 else None
        elif kind == 2: rib('thatch' if r.random() < .5 else key, None, R * 1.1, R * .42, z, z + h * .72, x, y, 3.2); s.lathe(key, [(R * .38, z + h * .72), (R * .34, z + h * .94), (R * .46, z + h * .95), (R * .46, z + h * .98), (0, z + h * .98)], x, y, 0, 16); band(.73, R * .40)
        elif kind == 3:
            m = max(4, int(h / 5.5))
            for i in range(m): s.box(key if i % 4 else 'pale', x + r.uniform(-.6, .6), y + r.uniform(-.6, .6), z + h * i / m, R * r.uniform(1.5, 2.0), R * r.uniform(1.4, 1.9), h / m * .72, g); s.box('dark', x, y, z + h * (i + .7) / m, R * 1.35, R * 1.3, h / m * .32, g)
            s.box('lit', x, y, z + h * .5, R * 1.44, R * 1.4, .8, g)
        elif kind == 4: s.lathe(key, [(R * 1.2, z), (R * 1.2, z + h * .4)] + [(R * 1.34, z + h * .4), (R * 1.34, z + h * .46), (R * .9, z + h * .52), (R * .8, z + h * .74), (R * .98, z + h * .76), (R * .98, z + h * .80), (R * .3, z + h * .92), (0, z + h * 1.1)], x, y, 0, 20)
        elif kind == 5: s.lathe(key, [(R * .4, z), (R * .34, z + h * .7), (R * 1.0, z + h * .76), (R * 1.05, z + h * .82), (R * .5, z + h * .95), (0, z + h)], x, y, 0, 22); band(.76, R * .98)
    pts = []; free = lambda p, d: all((p[0] - a) ** 2 + (p[1] - b) ** 2 > (d + e) ** 2 for a, b, e in pts); ok = lambda p, e: RL.distance(sg.Point(*p)) > e
    for u, v, R, h, k, g in ((2, 8, 9.5, 92, 1, 200), (-24, -6, 8, 72, 0, 0), (30, 26, 8, 84, 2, 0), (-8, 40, 7.5, 88, 0, 0), (46, -22, 7, 58, 0, 0), (-52, 22, 8.5, 78, 1, 150), (22, -34, 9, 46, 3, 30), (-34, 54, 7, 74, 2, 0), (56, 14, 6.5, 70, 0, 0), (-78, -10, 7, 54, 2, 0), (120, 40, 6.5, 48, 0, 0), (8, 74, 7.5, 80, 3, 24), (-66, 62, 7, 70, 0, 0), (-14, -52, 6.5, 40, 2, 0), (-46, -40, 7, 44, 3, 60)): p = uv(u, v); tw(*p, R, h, k, 24 + g); pts.append((*p, R))
    p = uv(-104, -40); s.lathe('clay', [(17, 0), (17, 3), (14, 3), (14, 1.5), (10, 1.5), (10, 5), (6, 5), (6, 10), (2, 13), (0, 18)], *p, 0, 36); s.lathe('lit', [(17.1, 1.6), (17.1, 2.6)], *p, 0, 36); pts.append((*p, 17))   # the round arena
    for i in range(6000):
        a, d = r.uniform(0, 6.283), 190 * math.sqrt(r.random()); p = (d * math.cos(a), d * math.sin(a)); c = math.exp(-(d / 96) ** 2)
        if len(pts) > 190: break
        R = r.uniform(3.4, 6.4) * (.7 + .5 * c); h = (12 + 74 * c) * r.uniform(.45, 1.05)
        if not free(p, R + 2.4) or not ok(p, R + 5) or r.random() > .15 + c: continue
        tw(*p, R, h, int(r.choice([0, 0, 1, 2, 2, 3, 3, 5, 4])), r.uniform(0, 360)); pts.append((*p, R))
    T_ = cKDTree(np.array([a[:2] for a in pts])); Rs = np.array([a[2] for a in pts])
    for i in range(3600):
        a, d = r.uniform(0, 6.283), 208 * math.sqrt(r.random()); x, y = d * math.cos(a), d * math.sin(a); e, j = T_.query((x, y))
        if e < Rs[j] + 2 or not ok((x, y), 2): continue
        if r.random() < .72: s.box(('low', 'low2', 'low', 'clay2')[int(r.integers(0, 4))], x, y, Z(x, y) - 1, r.uniform(2.4, 6), r.uniform(2.4, 6), r.uniform(3, 8), r.uniform(0, 90)); r.random() < .16 and s.box('lit', x, y, Z(x, y) + 3, 3.4, 3.4, .5, 0)
        else: tree(s, 'leaf' if r.random() < .6 else 'leaf2', x, y, Z(x, y), r.uniform(1.8, 3), r.uniform(4, 7), r)
    for i in range(6500):
        u, v = r.uniform(-620, 420), r.uniform(-330, 640); x, y = uv(u, v)
        if math.hypot(x, y) < 210 or not ok((x, y), 4): continue
        tree(s, 'leaf' if r.random() < .6 else 'leaf2', x, y, Z(x, y) - .5, r.uniform(4, 7.5), r.uniform(8, 13), r)
    for v0 in (-70, 6, 62): X = RL.intersection(rot(sg.LineString([(-10, v0), (190, v0 + 16)]).buffer(1.8))); s.poly('pale', X.buffer(2), 1.2, 2.2)
    lit, hot, z = s.shoot((0, 0, 30), 1500, spp=24 if q else 160, key=4.2, sky=.32, scale=.5 if q else 1); v = grade(lit, hot, z, 1.55, .6, (1700, 1150), .03)
    # the shield: a shell of light, brightest where we look along it, its light running down from the crown
    o, at_, d_, fov, pitch, yaw, w, h = s.cam; f = -d_; rt = np.cross(f, [0, 0, 1.]); rt /= np.linalg.norm(rt); up = np.cross(rt, f); k = (w / 2) / math.tan(math.radians(fov / 2)); X, Y = np.meshgrid(np.arange(w) + .5, np.arange(h) + .5); D = f + ((X - RING[0] / W * w) / k)[..., None] * rt - ((Y - RING[1] / H * h) / k)[..., None] * up; D /= np.linalg.norm(D, axis=2)[..., None]; S_ = np.array([1 / 214., 1 / 214., 1 / 118.]); a, b = D * S_, o * S_; A = (a ** 2).sum(2); B = (a * b).sum(2); C = (b ** 2).sum() - 1; dd = B * B - A * C; hit = dd > 0; t = (-B - np.sqrt(np.maximum(dd, 0))) / A; p = o + D * t[..., None]; hit &= p[..., 2] > 0; n = p * S_ ** 2; n /= np.linalg.norm(n, axis=2)[..., None] + 1e-9; fr = (1 - np.abs((n * D).sum(2))); az = np.arctan2(p[..., 1], p[..., 0]); hz = np.clip(p[..., 2] / 118, 0, 1); n4 = noise2(215, 6); st = np.clip(n4(np.cos(az) * 16, np.sin(az) * 16 + 7) - .25, 0, 1) * (hz ** .7) * (.4 + fr)
    v = v + np.where(hit, .030 + 0.62 * np.clip(fr, 0, 1) ** 3.0 + .24 * st + .10 * np.exp(-(1 - hz) * 9), 0); e = cv2.GaussianBlur(hit.astype(np.float32), (0, 0), 1.1 * w / W); return ring(finish(v))

@place
def carol(q):
    # Captain Marvel: high over the Earth, Ronan's warships in line, and the light of her going straight through the middle of one
    s = Scene(); common(s); s.mat_('hull', .50, spec=.28); s.mat_('hull2', .30, spec=.3); s.mat_('sleek', .66); s.mat_('under', .15); s.mat_('dark', .06); s.mat_('eng', 1, emit=1.5); s.mat_('win', 1, emit=1.6); s.mat_('trail', 1, emit=6., smooth=True); s.mat_('trail2', 1, emit=1.2, smooth=True); s.mat_('fire', 1, emit=3.4, smooth=True); s.mat_('fire2', 1, emit=1.3, smooth=True); r = rnd(71)
    def ship(c, a, k=1., roll=0, hole=0):   # the ribbed gull: a block in the middle, two wings of plates that turn from flat to upright as they go out, and end in a blunt face
        M = Rz(a) @ np.array([[1, 0, 0], [0, math.cos(roll), -math.sin(roll)], [0, math.sin(roll), math.cos(roll)]]) * k
        with moved(s, M, c):
            n = 44
            for q_ in (-1, 1):
                for i in range(n):
                    t = (i + .5) / n; x = q_ * (13 + 137 * t); dip = 15 * math.sin(t * 2.5) * .9 - 7 * t; ch = 34 - 5 * t; th = 8 + 21 * t ** 1.35; e = 1.0 if i % 2 else .93; wd = 137 / n * .5 * (1.0 if i % 2 else .8); pr = [(-ch * .52 * e, -th * .10), (-ch * .40, th * .50 * e), (ch * .1, th * .62 * e), (ch * .50 * e, th * .34), (ch * .52 * e, -th * .16), (ch * .2, -th * .52 * e), (-ch * .30, -th * .46 * e)]
                    if hole and q_ == hole and .10 < t < .28: continue
                    loft(s, 'hull' if i % 2 else 'hull2', [[(x + o, y - 6 * t, z_ + dip) for y, z_ in pr] for o in (-wd, wd)]); (i % 7 == 2) and s.box('win', x, -ch * .52 - 6 * t, dip - 1, 1.6, .7, 2.0)
                loft(s, 'dark', [[(q_ * X_, y, z_ + 1) for y, z_ in ((-9, -3), (-9, 4), (9, 4), (9, -3))] for X_ in (8, 150)])
            s.box('hull', 0, 0, -12, 24, 40, 25); s.box('hull2', 0, 2, 13, 18, 28, 7); s.box('hull', 0, 4, 20, 11, 16, 4); s.box('hull2', 0, -6, -19, 17, 28, 7); [s.box('eng', x, -20.4, z_, 3.4, 1.2, 3.0) for x in (-7.4, -2.5, 2.5, 7.4) for z_ in (-8, -3, 2, 7)]; [s.box('hull', x, 0, -14, 1.6, 44, 30) for x in (-12, 12)]
    def wing(c, a, k=1., roll=0):   # the ones that fly with it (Captain Marvel's own frames): a thick blade, flat on top, its back a deep smooth face, both tips cut off blunt; one engine in the middle under two spines
        M = Rz(a) @ np.array([[1, 0, 0], [0, math.cos(roll), -math.sin(roll)], [0, math.sin(roll), math.cos(roll)]]) * k
        with moved(s, M, c):
            R = []
            for x in (-100, -98.5, -95, -90, -84, -60, -36, -20, -10, 0, 10, 20, 36, 60, 84, 90, 95, 98.5, 100):
                q_ = abs(x) / 100; c_ = np.interp(q_, (0, .2, .84, .95, 1), (20.5, 19, 12.5, 10.5, 9)); top = np.interp(q_, (0, .84, .95, 1), (10, 8.6, 7.4, 5.0)); bot = np.interp(q_, (0, .12, .36, .84, 1), (-19, -18.4, -14.5, -9.5, .5)); R.append([(x, y * c_, z) for y, z in ((-.92, top), (.55, top), (1., top - 3.2), (.92, top - 5.5), (.35, bot * .72), (-.55, bot), (-.88, bot + 1.6), (-1., top - 3))])
            R = np.array(R); lid = R[:, [0, 1, 2, 2, 1, 0]].copy(); lid[:, 3:, 2] -= 1.3; lid[:, :, 2] += .4; lid[:, [0, 5], 1] *= 1.10; loft(s, 'under', R); loft(s, 'sleek', lid)   # the sun on its flat top, its back in the dark
            [s.box('hull', x, -1, 10, 4.2, 30, 1.5) for x in (-6.5, 6.5)]; s.tube('dark', [(0, -21.2, -2), (0, -16, -2)], 9.0, 24); s.tube('eng', [(0, -22.0, -2), (0, -20, -2)], 6.6, 24); [s.box('eng', x, -20.6, 5.0, 3.0, 1.6, 1.8) for x in (-21, -15.5, 15.5, 21)]; [s.box('eng', x, -19.4, -9, 2.4, 1.6, 2.4) for x in (-15, 15)]
    ship((0, 0, 0), 15, .86, .16); wing(pt(-84, 92, 12), 15, .62, .16); wing(pt(64, -84, -12), 15, .62, .16)
    P0 = np.array([*uv(-150, -230), -30.]); P1 = np.array([*uv(92, 150), 40.]); t = np.linspace(0, 1, 60); A = P0 + (P1 - P0) * t[:, None]; mid = np.array([0, 0, 4.]); A += (mid - A[np.argmin(np.linalg.norm(A - mid, axis=1))]) * np.exp(-((t - .56) / .5) ** 2)[:, None]
    s.tube('trail', A, .5 + 2.2 * t ** 1.6, 12); s.tube('trail2', A[:-1], 1.4 + 4.4 * t[:-1] ** 1.6, 12, cap=False) if False else None; s.m['trail'].add(I2[0] * 5.2 + A[-1], I2[1])
    for i in range(16): d = r.normal(0, 1, 3); d /= np.linalg.norm(d); e = abs(r.normal(0, 9)) + 5; puff(s, 'fire' if i < 7 else 'fire2', *(mid + d * e * .8), r.uniform(2.2, 5.4), r, 5)
    for i in range(170): d = r.normal(0, 1, 3); d /= np.linalg.norm(d); e = 16 + r.exponential(26); s.box('hull' if r.random() < .93 else 'fire2', *(mid + d * e), r.uniform(.5, 2.6), r.uniform(.5, 2.0), r.uniform(.3, 1.2), r.uniform(0, 90))
    s.lamp(*(mid + (0, -14, 26)), 9000); s.lamp(*(A[-1] + (0, 0, 8)), 5000)
    lit, hot, z = s.shoot((0, 0, 4), 960, spp=24 if q else 160, key=4.2, sky=.16, scale=.5 if q else 1); v = grade(lit, hot, z, 1.35, .9); return ring(finish(under(v, z, q)))
def under(v, z, q):   # the Earth, a long way down, behind whatever is in front
    import places_b as B; h, w = v.shape; X, Y = np.meshgrid((np.arange(w) + .5) / w * W, (np.arange(h) + .5) / h * H); L = B.world(); R_, c = 860., (640., 1010.); x, y = (X - c[0]) / R_, (Y - c[1]) / R_; d = np.hypot(x, y); zc = np.sqrt(np.clip(1 - d * d, 0, 1)); lon, lat = -100, -24; a = math.radians(lat); yy = -y * math.cos(a) + zc * math.sin(a); zz = zc * math.cos(a) + y * math.sin(a); la = np.arcsin(np.clip(yy, -1, 1)); lo = np.arctan2(x, zz) + math.radians(lon)
    u = ((np.degrees(lo) + 180) % 360) / 360 * L.shape[1]; vv = (90 - np.degrees(la)) / 180 * L.shape[0]; ld = cv2.remap(L, u.astype(np.float32), vv.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP); n1, n2, n3 = noise2(201, 6), noise2(202, 7), noise2(203, 7); px, py, pz = np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la); sm = lambda a, b, t: (lambda t: t * t * (3 - 2 * t))(np.clip((t - a) / (b - a), 0, 1))
    cl = n1(px * 7 + pz * 3, pz * 14 + py * 5) + .6 * n2(px * 18 + 3 * pz, py * 18 + pz * 19) + .4 * n3(px * 44, py * 42 + pz * 50); cl = sm(.2, 1.3, cl); al = .05 + ld * (.26 + .10 * n3(px * 50 + pz * 9, py * 50)); al = al * (1 - cl * .8) + .50 * cl; lam = np.clip(-.35 * x - .62 * y + .5 * zc, 0, 1); m = np.clip((1 - d) * R_ * w / W + .5, 0, 1); g = (al * lam * .62 + np.exp(-np.clip(1 - d, 0, 1) * 70) * .40) * m + (1 - m) * .34 * np.exp(-np.clip(d - 1, 0, 9) * 60)
    st = np.zeros_like(v, np.float32); r = rnd(8); [cv2.circle(st, (int(a * w), int(b * h)), 0, float(c_), -1) for a, b, c_ in zip(r.random(700), r.random(700), r.random(700) ** 6 * .8 + .05)]; b = g + st * (1 - m); sky = cv2.GaussianBlur(((z <= 0) | (z > 50000)).astype(np.float32), (0, 0), .6); return v * 1. + b * sky

if __name__ == '__main__': run()
