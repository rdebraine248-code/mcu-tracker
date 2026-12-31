# Generations (31 December 2026): python3 places_g.py OUT [q] ch9
import places_c; from places_c import *
P = places.P; P.clear(); run = places.run

def whale(L=15., bend=.05, arch=.03, flap=.3):   # a humpback, nose along +x, its back up: one body, the long white flippers with their knobbed front edge, the notched tail
    q = lambda K, t: np.interp(t, *np.array(K).T); t = np.concatenate([np.linspace(0, .06, 9)[:-1], np.linspace(.06, 1, 70)]); t_ = lambda k: np.convolve(np.pad(k, 3, 'edge'), np.ones(7) / 7, 'valid')
    w = q([(0, .012), (.015, .034), (.05, .056), (.10, .073), (.17, .090), (.25, .103), (.33, .108), (.42, .104), (.52, .089), (.62, .068), (.72, .046), (.82, .027), (.90, .016), (.96, .011), (1, .007)], t); zt = q([(0, .006), (.03, .016), (.1, .034), (.2, .056), (.3, .071), (.4, .076), (.5, .072), (.6, .061), (.7, .049), (.8, .037), (.9, .026), (.96, .015), (1, .004)], t); zb = q([(0, -.012), (.05, -.040), (.12, -.066), (.22, -.090), (.32, -.096), (.42, -.088), (.55, -.068), (.68, -.048), (.8, -.034), (.9, -.024), (1, -.004)], t); w, zt, zb = [np.r_[k[:8], t_(k)[8:]] for k in (w, zt, zb)]
    a = np.linspace(0, 2 * np.pi, 41)[:-1]; se = lambda c: np.sign(c) * np.abs(c) ** .86; path = lambda x: (bend * np.sin((x - .1) * 2.6), -arch * (np.clip(x - .45, 0, 1) * 1.5) ** 2 * 2); M = {'body': ([], []), 'fin': ([], [])}
    def loft_(k, R, cap=True):
        R = np.asarray(R, float); m, n = R.shape[:2]; i = np.arange(m - 1)[:, None] * n + np.arange(n); j = np.arange(m - 1)[:, None] * n + (np.arange(n) + 1) % n; F = np.concatenate([np.stack([i, j, i + n], 2).reshape(-1, 3), np.stack([j, j + n, i + n], 2).reshape(-1, 3)]); V = R.reshape(-1, 3)
        if cap: V = np.vstack([V, R[0].mean(0), R[-1].mean(0)]); F = np.vstack([F, [[m * n, (c + 1) % n, c] for c in range(n)], [[m * n + 1, (m - 1) * n + c, (m - 1) * n + (c + 1) % n] for c in range(n)]])
        b = sum(len(v) for v in M[k][0]); M[k][0].append(V); M[k][1].append(F + b)
    R = []
    for x, w_, u_, d_ in zip(t, w, zt, zb): y0, z0 = path(x); c, q_ = se(np.cos(a)), se(np.sin(a)); ridge = .006 * np.exp(-(np.cos(a) / .16) ** 2) * (np.sin(a) > 0) * np.exp(-((x - .1) / .07) ** 2); R.append(np.c_[np.full(40, -x), y0 + w_ * c, z0 + np.where(q_ > 0, u_, -d_) * q_ + ridge])
    loft_('body', R[::-1])
    foil = lambda c, h, n=11: np.array([(x * c, h * s_ * 2.6 * (.2969 * math.sqrt(x) - .126 * x - .3516 * x * x + .2843 * x ** 3 - .1036 * x ** 4) * 2) for s_, X in ((1, np.linspace(0, 1, n)), (-1, np.linspace(1, 0, n)[1:-1])) for x in X])
    y0, z0 = path(.62); F = foil(1, 1)   # the low fin on its back
    loft_('body', [np.c_[-(.60 + .030 * g ** 1.2) - F[:, 0] * .058 * (1 - .72 * g), y0 + F[:, 1] * .010 * (1 - .8 * g), np.full(len(F), z0 + .050 + .030 * g)] for g in np.linspace(0, 1, 8)][::-1])
    for e in (-1, 1):
        R = []
        for g in np.linspace(0, 1, 60):   # flippers, near a third of its length, swept back
            c = np.interp(g, [0, .10, .28, .5, .72, .88, .96, 1], [.050, .060, .070, .064, .050, .038, .024, .006]); knob = .0072 * max(0, math.sin(g * 30)) * (g > .10) * (g < .97); lead = .250 + .030 * g + .30 * g ** 2 - .13 * g ** 3 - knob; y0, _ = path(.28); th = flap * (1 if e > 0 else .55); o = .070 + .31 * g; R.append(np.c_[-lead - F[:, 0] * (c + knob), np.full(len(F), y0 + e * (.070 + (o - .070) * math.cos(th * (.5 + g * .5)))), -.050 - (o - .07) * math.sin(th * (.5 + g * .5)) + F[:, 1] * .026 * (1 - .75 * g)])
        loft_('fin', R if e < 0 else R[::-1]); R = []; y0, z0 = path(.985)
        for g in np.linspace(0, 1, 26):   # half the tail
            c = np.interp(g, [0, .10, .3, .6, .85, 1], [.062, .078, .074, .052, .026, .004]); lead = .945 + .078 * g ** .85 + .050 * g ** 3; R.append(np.c_[-lead - F[:, 0] * c, np.full(len(F), y0 + e * .172 * g), z0 - .020 * g + F[:, 1] * .010 * (1 - .7 * g)])
        loft_('body', R if e < 0 else R[::-1])
    return {k: (np.vstack(v) * L + (L * .42, 0, 0), np.vstack(f)) for k, (v, f) in M.items()}

@place
def ch9(q):
    # Wakanda Forever: the capital of Talokan, at the bottom of the sea. From the two frames there are: a bowl of a city with lanes of lamps curving round it, low stepped blocks and terraces, square-legged arches, broken flat-topped pyramids, a few leaning pale shells, a wide-brimmed pointed roof here and there, all of it going off into the dark; in the middle
    # the palace, broad and stepped, a flat dark deck with a lit edge, a cone at each corner, arched gates with flared feet either side, and over it all the little sun they made, held between two horns. A humpback and her calf going over
    D = 960.; TURN = 24 - 9; s = Scene(); common(s); r = rnd(409)
    for k, a in dict(bed=dict(refl=.17, smooth=True), red=dict(refl=.62), red2=dict(refl=.40), deck=dict(refl=.035), low=dict(refl=.10, smooth=True), litroof=dict(refl=.6, emit=.24), lane3=dict(refl=1, emit=.12), stone=dict(refl=.50), stone2=dict(refl=.32), sail=dict(refl=.95, emit=.42, smooth=True), rim=dict(refl=1, emit=.95), rim2=dict(refl=1, emit=.26), lane=dict(refl=1, emit=.42), lane2=dict(refl=1, emit=.20), tip=dict(refl=1, emit=3.2), dot=dict(refl=1, emit=1.6), hat=dict(refl=.85, emit=.16, smooth=True), hat2=dict(refl=.30, smooth=True), wall=dict(refl=.52), wall2=dict(refl=.36), wall3=dict(refl=.42), sun=dict(refl=1, emit=30.), horn=dict(refl=1, emit=1.5, smooth=True), kelp=dict(refl=.30), kelp2=dict(refl=.50), weed=dict(refl=.12), weed2=dict(refl=.20), hide=dict(refl=.40, spec=.30, smooth=True), flip=dict(refl=.95, smooth=True), dotf=dict(refl=1, emit=.5), shell=dict(refl=.62, smooth=True), arc=dict(refl=1, emit=1.7, smooth=True), door=dict(refl=1, emit=1.1)).items(): s.mat_(k, **a)
    glyph = np.zeros((256, 256), np.float32); c = 16   # the lit panels: Maya key patterns cut through a wall
    for j in range(16):
        for i in range(16):
            y, x = j * c, i * c; glyph[y + 2:y + 14, x + 2:x + 14] = .9; k = r.integers(0, 4)
            if k == 0: glyph[y + 5:y + 11, x + 5:x + 14] = 0
            elif k == 1: glyph[y + 5:y + 14, x + 7:x + 9] = 0; glyph[y + 5:y + 7, x + 4:x + 12] = 0
            elif k == 2: glyph[y + 7:y + 9, x + 2:x + 11] = 0
            else: glyph[y + 5:y + 11, x + 6:x + 10] = 0
    s.mat_('glyph', .5, etex=glyph * 1.5)
    n2 = noise2(31, 4); bed = lambda x, y: (lambda R: np.clip((R - 92) / 150, 0, 2) ** 1.6 * 30 + n2(np.asarray(x) / 46, np.asarray(y) / 46) * 2.2 * sm_(96, 150, R))(np.hypot(x, np.asarray(y) - 4)); sm_ = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
    s.ground('bed', bed, -620, 520, -420, 620, 420)
    def hat(x, y, z, R, h, lit=True, k='hat', tip='tip'):   # the wide-brimmed cone
        s.lathe('stone2', [(R * .62, -R * .16), (R * .98, -R * .02), (R, .0)], x, y, z, 26); s.lathe(k, [(R, 0), (R * .90, R * .03), (R * .72, h * .10), (R * .50, h * .27), (R * .30, h * .52), (R * .14, h * .82), (0, h)], x, y, z, 26); s.tube(lit if isinstance(lit, str) else 'rim', [(x + R * math.cos(b_), y + R * math.sin(b_), z) for b_ in np.linspace(0, 2 * np.pi, 27)], .05 * R ** .5 + .10, 4, cap=False); s.m[tip].add(I1[0] * R * .13 + (x, y, z + h), I1[1])
    def gate(x, y, w, h, d, a, k='stone', lit=True):   # a block with an arch through it, its feet flared
        e = w * .5; o = [(e * 1.30, 0), (e * 1.10, h * .10), (e * .98, h * .30), (e * .94, h * .74), (e * 1.06, h)]; P_ = [(-u, v) for u, v in o] + [(u, v) for u, v in o[::-1]] + [(e * .52, 0)] + [(e * .52 * math.cos(b_), h * .42 + h * .26 * math.sin(b_)) for b_ in np.linspace(0, math.pi, 14)] + [(-e * .52, 0)]; s.side(k, P_, -d / 2, d / 2, (Rz(a), np.array([x[0], x[1], x[2]]) if isinstance(x, tuple) else np.array([x, y, 0.])))
    # ---- the palace, its front to the camera, turned a little ----
    with at(s, 0, 0, 0, TURN):
        for i, (w, y0, y1, z) in enumerate(((96, -58, 40, 2.4), (88, -50, 36, 5.0), (80, -43, 33, 7.6))):   # its steps
            g = sg.Polygon([(-w, y0 + 16), (-w * .62, y0), (w * .62, y0), (w, y0 + 16), (w, y1), (-w, y1)]); s.poly('stone2', g, 0, z, wall='red2'); R_ = np.array(g.exterior.coords); s.tube('lane3', np.c_[R_, np.full(len(R_), z + .1)], .22, 4, cap=False)
        G = np.array([(-28, -25), (28, -25), (37, -14), (37, 18), (28, 27), (-28, 27), (-37, 18), (-37, -14)], float); F = G * .93; loft(s, 'red', [np.c_[F, np.full(8, 7.6)], np.c_[F * .97, np.full(8, 26)], np.c_[G, np.full(8, 41)], np.c_[G, np.full(8, 43)]]); s.poly('deck', sg.Polygon(G), 43, 43.6, wall='rim2'); s.tube('rim', np.c_[G[[7, 0, 1, 2]], np.full(4, 43.7)], .34, 5); s.tube('rim2', np.c_[G[[3, 4, 5, 6]], np.full(4, 43.7)], .3, 5)
        for x, y, w_, d_ in ((0, 2, 44, 30), (0, 4, 30, 20)): s.box('deck', x, y, 43 + (0 if w_ > 40 else 1.4), w_, d_, 1.4)
        for e in (-1, 1):   # little slant-topped towers along the front of the deck
            for x in (14.5, 25.5): B = np.array([(-3.4, -2.6), (3.4, -2.6), (3.4, 2.6), (-3.4, 2.6)]); loft(s, 'stone', [np.c_[B + (e * x, -19.5), np.full(4, 43)], np.c_[B * (.72, .8) + (e * (x - .6), -19.5), [47.4, 47.4, 47.4, 47.4]]]); s.box('rim', e * (x - .6), -19.5, 47.4, 4.6, 3.9, .3)
        for i in range(34): f_ = i / 33; s.box('stone' if i % 2 else 'red', 0, -66 + 40.4 * f_, 0, 11.6 - 2.2 * f_, 1.5, 1.2 + 42.0 * f_)   # the one great stair, ground to deck
        for e in (-1, 1): loft(s, 'stone', [[(e * 6.0 + o1, -68, 0), (e * 6.0 + o2, -68, 0), (e * 6.0 + o2, -68, 1.6), (e * 6.0 + o1, -68, 1.6)] if g == 0 else [(e * 4.9 + o1, -25.4, 41), (e * 4.9 + o2, -25.4, 41), (e * 4.9 + o2, -25.4, 45), (e * 4.9 + o1, -25.4, 45)] for g in (0, 1) for o1, o2 in ((-.9, .9),)]); s.tube('rim', [(e * 6.0, -68, 1.9), (e * 4.9, -25.4, 45.2)], .42, 5); s.tube('lane', [(e * 7.6, -70, .6), (e * 7.6, -190, .6)], .34, 4)
        s.box('door', 0, -23.4, 43, 5.0, .5, 5.2); s.box('red', 0, -21.2, 43, 10.5, 4.2, 8.2); s.box('rim', 0, -21.2, 51.2, 11.2, 4.8, .4)
        for z_, k_ in ((16, .985), (25, .985), (34, .992)): B_ = F * k_ + (F * 0); w__ = F * (.97 + .03 * (z_ - 7.6) / 33) * 1.018; s.poly('stone', sg.Polygon(w__), z_, z_ + 1.1, wall='stone')
        for i in range(12): [s.m['dot'].add(I1[0] * .55 + (e * 9.6, -72 - i * 8.6, 1.4), I1[1]) for e in (-1, 1)]
        for e in (-1, 1):
            for x, y, w_, z_, R_, h_ in ((49.5, 13, 21, 38, 10.2, 15), (38, -25, 16, 25, 8.2, 12.5)):   # corner towers under their cones
                B = np.array([(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)]) * w_; loft(s, 'red', [np.c_[B * 1.16 + (e * x, y), np.full(4, 5.)], np.c_[B + (e * x, y), np.full(4, z_ * .4)], np.c_[B * .96 + (e * x, y), np.full(4, z_)]]); hat(e * x, y, z_ + 1.4, R_, h_)
                p0 = np.array([e * x - w_ * .36, y - w_ * .5 - .25]); zc = z_ * .70; s.m['glyph'].quad((*p0, zc - 2.4), (p0[0] + w_ * .72, p0[1], zc - 2.4), (p0[0] + w_ * .72, p0[1], zc + 2.4), (*p0, zc + 2.4), [(0, 0), (7 / 16, 0), (7 / 16, 2 / 16), (0, 2 / 16)])
            s.side('sail', [(e * 33.5, 40)] + [(e * (33.5 - 15 * g ** 2.4), 40 - 30 * g) for g in np.linspace(.08, 1, 16)] + [(e * 33.5, 10)], -32.6, -31.2)   # the pale curved walls between
            gate(e * 73, 6, 25, 34, 15, 0, 'stone'); s.box('deck', e * 73, 6, 34, 27, 15.6, 1.2); g = sg.box(e * 73 - 13.6, -1.9, e * 73 + 13.6, 13.9).exterior.coords; s.tube('rim', [(*p, 35.4) for p in g], .30, 4)
            for x, y in ((66.5, 6), (79, 6)): B = np.array([(-3.2, -3.6), (3.2, -3.6), (3.2, 3.6), (-3.2, 3.6)]); loft(s, 'stone', [np.c_[B + (e * x, y), np.full(4, 35)], np.c_[B * .62 + (e * (x + 1.2), y), np.full(4, 40.6)]]); s.box('rim', e * (x + 1.2), y, 40.6, 3.6, 4.2, .35)
            for x, y, h_ in ((62, 29, 32), (71, 27, 27), (86, 24, 24), (90, 12, 20), (92, -4, 16), (59, -32, 17), (66, -24, 20)):   # the outer ones, leaning away, a light on each
                s.tube('red', [(e * x, y, 4), (e * (x + 1), y, h_ * .5), (e * (x + 3.6), y + .5, h_)], [3.4, 2.5, 2.1], 8); s.lathe('hat', [(3.3, 0), (1.6, 1.4), (0, 3.8)], e * (x + 3.6), y + .5, h_, 14); s.m['tip'].add(I1[0] * .8 + (e * (x + 3.6), y + .5, h_ + 3.8), I1[1])
            P_ = bez((e * 24, -44, 8), (e * 30, -56, 23), (e * 48, -55, 23), (e * 60, -38, 8), n=26); s.tube('arc', P_, [.30 + .34 * math.sin(math.pi * k / 25) for k in range(26)], 8)   # the bright bows in front
            for o_ in (0, 2.6): s.tube('rim', bez((e * (30 + o_), -46 - o_, 10), (e * (28 + o_), -60 - o_, 6), (e * (22 + o_), -66 - o_, 3), (e * (13 + o_), -67 - o_, 2), n=20), .42, 5)
            s.tube('horn', bez((e * 5.5, 4, 47), (e * 10, 4, 50), (e * 8.2, 4, 56.5), (e * 4.4, 4, 61), n=18), np.linspace(1.15, .25, 18), 8)   # the horns that hold it
            s.tube('rim', [(e * 9, 4, 47), (e * 23, 14, 44)], .36, 5); s.lathe('hat', [(2.2, 0), (1.4, 2.4), (0, 5)], e * 23.5, 14, 44, 14)
        s.lathe('low', [(12.5, 0), (11.8, .7), (8.2, 1.7), (5.2, 3.4), (3.0, 6.2), (1.9, 9.4), (1.5, 10)], 0, 4, 45.6, 40); s.tube('rim', [(12.5 * math.cos(b_), 4 + 12.5 * math.sin(b_), 45.7) for b_ in np.linspace(0, 2 * np.pi, 40)], .34, 4)
        s.m['sun'].add(I2[0] * 4.6 + (0, 4, 61.2), I2[1]); S0 = np.array(Rz(TURN) @ np.array([0, 4, 60.5])); s.lamp(0, 4, 68, 42000); [s.lamp(e * 58, -92, 46, 7000) for e in (-1, 1)]; s.lamp(0, -84, 30, 3200)
    S0 = np.array(Rz(TURN) @ np.array([0, 4, 61.2]))
    # ---- the city, in rings round it ----
    fwd = np.array([math.sin(math.radians(TURN)), -math.cos(math.radians(TURN))]); keep = sg.LineString([(0, 0), tuple(fwd * 400)]).buffer(17); hall = rot(sg.box(-101, -66, 101, 44), TURN); done = []
    def spot_(R_, b_): return R_ * math.cos(b_), 4 + R_ * math.sin(b_)
    L_ = ((112, 1, 3, 0), (143, .7, -5, 3), (178, 1, 6, -4), (216, .8, -6, 0), (256, 1, 4, 6))
    for R_, w_, e_, f_ in L_:   # the lanes: a faint line with a string of lamps on it
        for o_ in (0, 1):
            Q = [spot_(R_ + e_ * math.sin(2 * b_ + f_) + o_ * 2.6, b_) for b_ in np.radians(np.linspace(-50 + TURN, 230 + TURN, 200))]; Q = [(x, y) for x, y in Q if hall.distance(sg.Point(x, y)) > 3]; s.tube(('lane2' if o_ else 'lane3') if R_ < 170 else 'lane3', [(x, y, float(bed(x, y)) + 3.2) for x, y in Q], .16 * w_ + .08, 4, cap=False)
        for b_ in np.arange(-50 + TURN, 230 + TURN, 330 / R_): b2 = math.radians(b_ + r.uniform(-.3, .3)); x, y = spot_(R_ + e_ * math.sin(2 * b2 + f_) + 1.3, b2); hall.distance(sg.Point(x, y)) > 3 and r.random() < (.8 if R_ < 130 else .5 if R_ < 170 else .35) and s.m['dot' if R_ < 160 else 'dotf'].add(I1[0] * r.uniform(.30, .52) + (x, y, float(bed(x, y)) + 4.2), I1[1])
    def house(x, y, w, a, k):   # k: 0 stepped block, 1 arch, 2 flat-topped pyramid, 3 terrace round a court, 4 pale shell, 5 tall block, 6 under a pointed roof
        z = float(bed(x, y)) - 1.2; R_ = math.hypot(x, y - 4); rm = 'rim2' if R_ < 165 and r.random() < .5 else 'lane3' if R_ < 230 and r.random() < .5 else None; m = str(r.choice(['wall', 'wall2', 'wall2', 'wall3'])); c_, q_ = math.cos(math.radians(a)), math.sin(math.radians(a)); L2_ = lambda u, v: (x + u * c_ - v * q_, y + u * q_ + v * c_); top = z; edge = lambda F_, z_: rm and s.tube(rm, [(*p, z_) for p in np.vstack([F_, F_[:1]])], .15, 4, cap=False)
        if k in (0, 5):   # each storey smaller, and pushed to one side
            u = v = 0.; ww, dd = w * r.uniform(1.0, 1.35), w * r.uniform(.8, 1.15); hh = w * (r.uniform(.20, .34) if k == 0 else .42)
            for i in range(int(r.integers(2, 4)) if k == 0 else 3): F = np.array(foot(*L2_(u, v), ww, dd, a)); G = F.mean(0) + (F - F.mean(0)) * .95; loft(s, m, [np.c_[F, np.full(4, top - .2)], np.c_[G, np.full(4, top + hh)]]); top += hh; i == 0 and edge(G, top + .1); u += r.uniform(-.13, .13) * ww; v += r.uniform(-.02, .15) * dd; ww *= r.uniform(.60, .76); dd *= r.uniform(.60, .76)
        elif k == 1: gate((x, y, z), 0, w * 1.15, w * .92, w * .60, a, m); s.box('wall2', x, y, z + w * .92, w * 1.26, w * .66, .5, a); edge(np.array(foot(x, y, w * 1.26, w * .66, a)), z + w * .92 + .6)
        elif k == 2:
            n_ = int(r.integers(3, 5)); cut = r.random() < .4
            for i in range(n_): ww = w * (1.30 - i * .21); o_ = (w * .05 * i if cut else 0); s.box(m, *L2_(o_, o_ * .6), z + i * w * .15, ww, ww * .94, w * .16, a)
            top = z + n_ * w * .15; f0, f1 = w * .67, w * (.67 - (n_ - 1) * .105); [s.tube('rim2' if R_ < 190 else 'lane3', [(*L2_(o_, -f0), z + .5), (*L2_(o_, -f1), top + .1)], w * .016, 4) for o_ in (-w * .10, w * .10)]; not cut and s.box('wall', *L2_(0, w * .06), top, ww * .60, ww * .42, w * .15, a)
        elif k == 3:
            g = sg.Polygon(foot(x, y, w * 1.55, w * 1.15, a)).difference(sg.Polygon(foot(*L2_(w * .12, 0), w * .80, w * .52, a))); s.poly(m, g, z, z + w * .24, wall=m); edge(np.array(foot(x, y, w * 1.55, w * 1.15, a)), z + w * .25); r.random() < .5 and s.box('wall2', *L2_(-w * .58, 0), z + w * .24, w * .34, w * .7, w * .24, a)
        elif k == 4:   # a leaning shell, open to one side
            t_ = np.linspace(0, 1, 12); C = [[(*L2_(w * (.62 * (1 - g) ** 1.25 * math.cos(b_) + .55 * g ** 2), w * .46 * (1 - g) ** .8 * math.sin(b_)), z + w * 1.05 * g) for b_ in np.radians(np.linspace(38, 322, 14))] for g in t_]
            for i in range(11): [s.m['shell'].quad(C[i][n_], C[i][n_ + 1], C[i + 1][n_ + 1], C[i + 1][n_]) for n_ in range(13)]
        else: h = w * r.uniform(.6, 1.1); F = np.array(foot(x, y, w, w * r.uniform(.85, 1.1), a)); loft(s, m, [np.c_[F, np.full(4, z)], np.c_[F.mean(0) + (F - F.mean(0)) * .86, np.full(4, z + h)]]); hat(x, y, z + h + w * .05, w * r.uniform(.54, .66), w * r.uniform(.6, 1.0), 'lane3', 'hat2', 'dot' if R_ < 190 else 'dotf')
        if k != 4 and r.random() < (.85 if R_ < 135 else .60 if R_ < 185 else .25): m_ = L2_(r.uniform(-.2, .2) * w, -w * .56); s.box('door' if R_ < 185 else 'lane', *m_, z + 1.0, w * .15, .5, w * .20, a)   # a lit doorway
        if r.random() < (.35 if R_ < 150 else .14): s.m['dot' if R_ < 170 else 'dotf'].add(I1[0] * r.uniform(.28, .5) + (*L2_(w * .6, -w * .5), z + 2.4), I1[1])
    big = []
    for R_, w_, e_, f_ in L_:   # the great houses, out along the lanes
        for b_ in np.arange(-44, 226, 5200 / R_ * .55):
            b2 = math.radians(b_ + TURN + r.uniform(-3, 3)); x, y = spot_(R_ + e_ * math.sin(2 * b2 + f_) + 9.5, b2)
            if hall.distance(sg.Point(x, y)) < 9 or keep.contains(sg.Point(x, y)): continue
            k = (2, 1, 5, 6, 3, 2, 4, 0, 1)[len(big) % 9]; house(x, y, {2: 14.5, 1: 14, 5: 12, 3: 12.5, 4: 12, 0: 14, 6: 12.5}[k], math.degrees(b2) + 90 + r.uniform(-9, 9), k); big.append((x, y))
    big = np.array(big)
    for R_ in np.arange(103, 335, 9.4):
        n_ = 2 * math.pi * R_ / 10.4
        for i in range(int(n_)):
            b_ = (i + r.uniform(-.2, .2)) / n_ * 2 * math.pi; x, y = spot_(R_ + r.uniform(-1.4, 1.4), b_); p = sg.Point(x, y); c_, q_ = math.cos(math.radians(24)), math.sin(math.radians(24)); u, v = x * c_ + y * q_, -x * q_ + y * c_
            if keep.contains(p) or hall.distance(p) < 6 or v < -66 or u < -360 or u > 230 or r.random() < .06 or np.hypot(*(big - (x, y)).T).min() < 11.2 or min(abs(R_ - k - e_ * math.sin(2 * b_ + f_) - 1.3) for k, _, e_, f_ in L_) < 4.6: continue
            house(x, y, r.uniform(5.2, 9.8), math.degrees(b_) + 90 + r.uniform(-7, 7), int(r.choice(7, p=(.31, .16, .11, .16, .03, .06, .17))))
    # ---- kelp ----
    def kelp(x, y, h, R_=1.):
        z = float(bed(x, y)); a0 = r.uniform(0, 6.28); n = 14; P_ = np.array([(x + 5.5 * (g ** 1.6) + 1.4 * math.sin(a0 + g * 5), y - 2.5 * g ** 1.6 + 1.2 * math.cos(a0 + g * 4), z + h * g) for g in np.linspace(0, 1, n)]); s.tube('weed', P_, np.linspace(.22, .08, n), 4, cap=False); L = np.linspace(0, 1, n); k = 'weed2' if r.random() < .4 else 'weed'
        for g in np.arange(.06, 1.0, .95 / h):
            p = np.array([np.interp(g, L, P_[:, j]) for j in range(3)]); b_ = a0 + g * h * 2.2; l = R_ * r.uniform(2.2, 3.4) * (1 - .45 * g); d = np.array([math.cos(b_) + .5, math.sin(b_) - .2, r.uniform(-.1, .5)]); d /= np.linalg.norm(d); n_ = np.cross(d, [0, 0, 1.]); n_ /= np.linalg.norm(n_) + 1e-6; w = .42 * R_; m = p + d * l * .5 + (0, 0, .3); e_ = p + d * l; s.m[k].quad(p, m - n_ * w, e_, m + n_ * w)
    for i in range(1100):   # the fields in front
        u, v = r.uniform(-330, 200), r.uniform(-115, -70); x, y = uv(u, v)
        if keep.contains(sg.Point(x, y)) or hall.distance(sg.Point(x, y)) < 6: continue
        kelp(x, y, r.uniform(4, 8), .8)
    # ---- the whales, high over the city, near to us ----
    a, b = math.radians(PITCH), math.radians(YAW); d = np.array([math.sin(b) * math.cos(a), -math.cos(b) * math.cos(a), math.sin(a)]); o = S0 + d * D; f = -d; ri = np.cross(f, [0, 0, 1.]); ri /= np.linalg.norm(ri); up = np.cross(ri, f); KK = 588 / math.tan(math.radians(13)); there = lambda px, py, far: o + f * far + ri * (px - 800) / KK * far - up * (py - 205) / KK * far
    def strand(x0, x1, y0, y1, far, k, sd):   # giant kelp close by: a long stem, a blade every hand's breadth on alternate sides, all of it leaning with the water
        g_ = rnd(sd); t = np.linspace(0, 1, 60); wv = g_.uniform(0, 6); px = x0 + (x1 - x0) * t ** 1.5 + 15 * np.sin(wv + t * 5.0) * t ** .7; py = y0 + (y1 - y0) * t; Q = np.array([there(a_, b_, far) for a_, b_ in zip(px, py)]); s.tube('kelp2', Q, np.linspace(.34, .10, 60) * k, 5, cap=False); [s.lamp(*(Q[j] - ri * 26 + up * 20 + d * 30), 1500) for j in (10, 24, 38, 52)]; ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]
        for i, l in enumerate(np.arange(.5, ln[-1], .30 * k)):
            p = np.array([np.interp(l, ln, Q[:, j]) for j in range(3)]); g = l / ln[-1]; e = 1 if i % 2 else -1; L2 = k * g_.uniform(3.4, 5.6) * (1 - .40 * g ** 2); a0 = (.62 if e > 0 else 2.35) + g_.uniform(-.30, .30); a1 = (.95 if e > 0 else 1.25) + g_.uniform(-.35, .25); tw = g_.uniform(-.9, .9); C = [p]; ph = g_.uniform(0, 6)
            for q_ in np.linspace(.08, 1, 9): th = a0 + (a1 - a0) * q_ + .28 * math.sin(q_ * 7 + ph); C.append(C[-1] + (ri * math.cos(th) + up * math.sin(th) + d * tw * .3) * L2 / 9)   # out from the stem, then up and along with the water
            C = np.array(C); W2 = k * .155 * np.array([.10, .30, .75, 1, 1, .92, .78, .6, .36, .04]); mt = 'kelp2' if g_.random() < .4 else 'kelp'; T_ = np.gradient(C, axis=0); N_ = np.cross(T_, d * math.cos(tw * .7) + ri * math.sin(tw * .7)); N_ /= np.linalg.norm(N_, axis=1)[:, None]
            for a_ in range(9): s.m[mt].quad(C[a_] - N_[a_] * W2[a_], C[a_] + N_[a_] * W2[a_], C[a_ + 1] + N_[a_ + 1] * W2[a_ + 1], C[a_ + 1] - N_[a_ + 1] * W2[a_ + 1])
    for x0, x1, y1, far, k in ((1164, 1158, 300, 400, 2.1), (1200, 1192, 226, 380, 2.4)): strand(x0, x1, 480, y1, far, k, int(x0))
    for px, py, far, L, hd, lean, bn in ((1002, 88, 166., 14.4, 198, 20, .06), (1086, 132, 168., 5.6, 201, 24, -.04)):   # hd: which way it swims in the picture; lean: how far its back is turned from us
        c = there(px, py, far); W_ = whale(L, bn); t = math.radians(hd); Z_ = d * math.cos(math.radians(lean)) + up * math.sin(math.radians(lean)); X_ = ri * math.cos(t) + up * math.sin(t); X_ -= Z_ * (X_ @ Z_); X_ /= np.linalg.norm(X_); M = np.c_[X_, np.cross(Z_, X_), Z_]
        for k, m in (('body', 'hide'), ('fin', 'flip')): s.m[m].add(W_[k][0] @ M.T + c, W_[k][1])
        s.lamp(*(c - ri * L * 1.3 + up * L * 1.5 + d * L * .25), 13. * L * L); s.lamp(*(c + ri * L * .5 - up * L * .9 + d * L * 1.0), 1.1 * L * L)
    lit, hot, z = s.shoot(tuple(S0), D, spp=24 if q else 160, key=.42, sky=.12, scale=.5 if q else 1)
    near = ((z > 0) & (z < 600)).astype(np.float32); k_ = lit.shape[1] / W; wh = ((z > 0) & (z < 260)).astype(np.float32); o_ = np.clip(blur(wh, 40 * k_) * 2.6, 0, 1) * (1 - np.clip(blur(cv2.dilate(near, np.ones((3, 3), np.uint8)), .8) * 1.25, 0, 1)); lit = lit * (1 - .90 * o_); hot = hot * (1 - .95 * o_)   # open water round the whales
    v = grade(lit, hot, z, 1.8, .42, (D - 60, 600), .015); X, Y = grid(v); dx, dy = X - RING[0], (Y - RING[1]) * 1.05; d2 = np.hypot(dx, dy); an = np.arctan2(dy, dx); g = rnd(5); ray = sum(np.cos(an * k + g.uniform(0, 6.28)) * a_ for k, a_ in ((4, .7), (9, .9), (15, .8), (24, .5))); ray = np.clip(.42 + .30 * ray, 0, 1.3)
    haze = .85 * np.exp(-(d2 / 50) ** 1.5) + (.04 + .34 * ray * np.clip((d2 - 46) / 70, 0, 1)) * np.exp(-d2 / 190) * np.clip(d2 / 40, 0, 1) + .20 * np.exp(-np.abs(dy) / 2.2) * np.exp(-np.abs(dx) / 150); v = v + haze * (1 - .8 * blur(near, 1.))   # the water lit up round the little sun, in shafts
    return ring(finish(v))
if __name__ == '__main__': run()
