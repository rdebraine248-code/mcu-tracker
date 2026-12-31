# the owner's notes on the first set, each place built again beside its frames (31 December 2026): python3 places_d.py OUT [q] name...
import places_c; from places_c import *
P = places.P; P.clear(); run = places.run

@place
def falcon(q):
    # The Falcon and the Winter Soldier, episode 3: the bridge into Madripoor. It is Prague's Troja bridge: one flat arch, 200 m long and 20 high, a single broad band at the top that parts into two legs at each end; trams in the middle, a road on each side, lit ribs along both edges. It runs from the near bank straight into the city
    D = 860; s = Scene(); common(s); s.mat_('sea', .10, spec=.12, smooth=True); s.mat_('foam', .15, smooth=True); s.mat_('quay', .34); s.mat_('st', .15); s.mat_('road', .24, emit=.06); s.mat_('arch', .95, emit=1.05, smooth=True); s.mat_('line', 1, emit=1.9, smooth=True); s.mat_('cable', .95, emit=.62); s.mat_('rail', 1, emit=1.7); s.mat_('fin', .9, emit=.50); s.mat_('conc', .66); s.mat_('tram', .52); s.mat_('roof', .30); s.mat_('edge', 1, emit=1.7); s.mat_('crown', 1, emit=.85); s.mat_('glow', 1, emit=.26); s.mat_('glow2', 1, emit=.55); s.mat_('pearl', .9, emit=1.0, smooth=True); s.mat_('grass', .26, smooth=True); s.mat_('bulb', 1, emit=2.6); nights(s, (.52, .46, .62)); r = rnd(131)
    storm(s, 231, -9, .14, x=(-900, 900), y=(-620, 1300), foam=1.4, sc=.5)
    shore = sg.Polygon([(-900, 116), (-420, 96), (-200, 80), (-60, 69), (20, 60), (66, 52), (100, 38), (150, 19), (260, -2), (420, -22), (620, -40), (620, 1000), (-900, 1000)]); near = sg.Polygon([(-900, 8), (-260, -10), (-170, -20), (-120, -30), (-92, -46), (-70, -66), (-36, -98), (30, -150), (60, -700), (-900, -700)])
    for g in (shore, near): s.poly('st' if g is shore else 'grass', rot(g), -11, -.9, wall='quay'); s.poly('quay', rot(g.difference(g.buffer(-3.4))), -.9, -.3)
    th = 24.; a = 24 + th; dv = np.array([math.cos(math.radians(th)), math.sin(math.radians(th))]); L = 100.; on = lambda x, y=0: tuple(dv * x + np.array([-dv[1], dv[0]]) * y)
    with at(s, 0, 0, 0, a):
        for x0, x1 in ((-460, 420),):
            m, l = (x0 + x1) / 2, x1 - x0; s.box('road', m, 0, -1.5, l, 30, 1.5); s.box('tram', m, 0, 0, l, 8.6, .18); [s.box('conc', m, y, .18, l, .22, .10) for y in (-3.0, -1.5, 1.5, 3.0)]; [s.box('conc', x, y, 0, 3.2, .26, .05) for x in np.arange(x0, x1, 9) for y in (-9.6, 9.6)]; [s.box('conc', m, y, 0, l, .3, .7) for y in (-4.8, 4.8)]
        for y in (-16.4, 16.4): s.box('conc', 0, y, -1.3, 2 * L + 14, 3.6, 1.55)
        for e in (-1, 1):   # the lit ribs that hang off both edges, and the rail over them
            s.tube('rail', [(-L - 7, e * 18.4, 1.7), (L + 7, e * 18.4, 1.7)], .24, 6); s.tube('fin', [(-L - 7, e * 17.8, -2.4), (L + 7, e * 17.8, -2.4)], .3, 5)
            for x in np.arange(-L - 6, L + 7, 3.1): s.tube('fin', [(x, e * 18.5, 1.6), (x, e * 19.1, .2), (x, e * 18.7, -1.4), (x, e * 17.6, -2.5)], .20, 4, cap=False)
        for e in (-1, 1): s.box('conc', e * (L + 3), 0, -11, 13, 35, 9.4); s.box('conc', e * (L + 9), 0, -11, 9, 40, 9.8)
        t = np.linspace(-1, 1, 81); A = np.abs(t); zz = 21.5 * (1 - A ** 2.15) + .2; o = 4.6 + 5.0 * A ** 1.5; i_ = 5.4 * np.clip((A - .26) / .74, 0, 1) ** 1.1; hh = 1.3 + 2.0 * A ** 2; xx = L * t; sl = np.gradient(zz, xx)
        for e in (-1, 1):
            R = []
            for x, z, a_, b_, h, d in zip(xx, zz, i_, o, hh, sl): n = np.array([-d, 1.]) / math.hypot(d, 1); R.append([(x + n[0] * h * k, e * y, z + n[1] * h * k - dz) for y, k, dz in ((a_, -.5, 0), (b_, -.5, .5), (b_, .5, .7), (a_, .5, 0))])
            loft(s, 'arch', R); s.tube('line', [(x, e * (b_ + .1), z - .5) for x, z, b_ in zip(xx, zz, o)], .34, 6); s.tube('line', [(x, e * a_, z + h * .5) for x, z, a_, h in zip(xx, zz, i_, hh) if a_ > .9 and x < 0], .2, 5); s.tube('line', [(x, e * a_, z + h * .5) for x, z, a_, h in zip(xx, zz, i_, hh) if a_ > .9 and x > 0], .2, 5)
            for k in range(4, 77, 2):   # its cables, crossing
                for g in (-1, 1): x2 = xx[k] + g * (zz[k] * .42 + 1.5); abs(x2) < L - 2 and s.tube('cable', [(xx[k], e * o[k], zz[k] - 1), (x2, e * 5.4, .5)], .13, 4, cap=False)
        for x in np.arange(-450, 415, 21):
            if abs(x) < L + 8: continue
            for y in (-15.6, 15.6): s.tube('conc', [(x, y, -.2), (x, y, 7.5)], .14, 4); s.m['bulb'].add(I1[0] * .62 + (x, y, 7.8), I1[1])
        for x, y, g in ((-150, -7.4, 0), (-122, 12, 180), (-66, -7.2, 0), (-38, 7.4, 180), (-12, -12, 0), (24, 12, 180), (52, -7.2, 0), (78, 7.4, 180), (126, -12, 0), (150, 7.4, 180), (182, -7.2, 0), (214, 12, 180), (240, -12, 0)): car(s, x, y, 0, g, r, True, 1.3)
        for x in (-30, 118): [s.box('carA', x + j * 15.4, 1.9, .3, 14.6, 2.6, 3.2) or s.box('rail', x + j * 15.4, .58, 1.6, 13, .06, 1.1) for j in (0, 1)]   # trams
    px = lambda v: 2547 / (D + v * .81); free = lambda v: max(6., (205 + 10 * .81 * px(0) - v * .588 * px(v) - 6) / (.81 * px(v))); land = shore.buffer(-19); way = sg.LineString([on(60), on(520)]).buffer(18.5); done = []
    for g, k in ((shore, 1), (near, -1)):   # the road along the water, lamps on it
        ln = g.buffer(-10).exterior; s.poly('road', rot(ln.buffer(4.2)), -.9, -.72)
        for dd in np.arange(0, ln.length, 15.): p = ln.interpolate(dd); (-520 < p.x < 420 and -260 < p.y < 200 and not way.contains(p)) and (s.tube('conc', [pt(p.x, p.y, -.9), pt(p.x, p.y, 5)], .12, 4), s.m['bulb'].add(I1[0] * (.55 if g is shore else .42) + np.array(pt(p.x, p.y, 5.3)), I1[1]))
    def put(u, v, w, d, h, kind, turn=0, rim=.10):
        x, y = uv(u, v); k = f'w{int(r.integers(0, 3))}'; g = 24 + turn
        if kind == 0: F = foot(x, y, w, d, g); taper(s, k, 'roof', F, 1, -1, h, r=r); s.poly('edge' if r.random() < rim else 'roof', sg.Polygon(foot(x, y, w, d, g)).difference(sg.Polygon(foot(x, y, w - .7, d - .7, g))), h, h + .5); r.random() < .5 and s.box('conc', x, y, h, w * .5, d * .5, 1.8, g)
        elif kind == 1: G = taper(s, k, 'roof', foot(x, y, w, d, g), .86, -1, h * .55, r=r); G = taper(s, k, 'roof', G.mean(0) + (G - G.mean(0)) * .84, .8, h * .55, h * .86, r=r); taper(s, 'crown', 'crown', G.mean(0) + (G - G.mean(0)) * .7, .3, h * .86, h * .95); s.tube('edge', [(x, y, h * .94), (x, y, h * 1.06)], [.35, .1], 5)
        elif kind == 2: taper(s, k, 'roof', foot(x, y, w, w, 0, 18), .97, -1, h * .92, r=r); s.lathe('crown' if r.random() < .2 else 'conc', [(w * .46, 0), (w * .40, h * .03), (w * .24, h * .06), (0, h * .08)], x, y, h * .92, 18)
        elif kind == 3: F = foot(x, y, w, d, g); G = taper(s, k, 'roof', F, .30, -1, h * .94, r=r); [s.tube('edge', [(*F[i], 0), (*G[i], h * .94)], .24, 4) for i in range(4)]; s.tube('crown', [(x, y, h * .93), (x, y, h * 1.06)], [.8, .1], 6)
        elif kind == 4: [s.tube('conc', [(x + 2.6 * math.cos(b_), y + 2.6 * math.sin(b_), -1), (x + .8 * math.cos(b_), y + .8 * math.sin(b_), h * .6)], .7, 6) for b_ in (0, 2.09, 4.19)]; s.m['pearl'].add(I2[0] * h * .062 + (x, y, h * .30), I2[1]); s.m['pearl'].add(I2[0] * h * .048 + (x, y, h * .62), I2[1]); s.m['pearl'].add(I2[0] * h * .02 + (x, y, h * .76), I2[1]); s.tube('edge', [(x, y, h * .6), (x, y, h)], [.6, .1], 6)
    for u, v, w, h, kind in ((146, 28, 16, 74, 3), (-46, 92, 9, 44, 4), (22, 86, 13, 44, 1), (184, 40, 13, 58, 1), (-104, 104, 12, 36, 1), (222, 22, 14, 70, 2), (-12, 96, 10, 36, 2), (-166, 112, 12, 30, 3), (124, 100, 15, 46, 1), (-250, 126, 12, 28, 1), (70, 84, 14, 50, 3)): put(u, v, w, w, min(h, free(v)), kind); done.append((u, v, w))
    for v in np.arange(0, 360, 13.5):
        for u in np.arange(-450, 330, 13.0):
            u_, v_ = u + r.uniform(-2.5, 2.5), v + r.uniform(-2.5, 2.5); p = sg.Point(u_, v_)
            if not land.contains(p) or way.buffer(5).contains(p) or any(math.hypot(u_ - a_, v_ - c_) < 6 + w_ * .5 for a_, c_, w_ in done) or r.random() < .08: continue
            f = free(v_); h = f * r.uniform(.30, .74) if r.random() < .8 else f * r.uniform(.75, 1.0); h = min(h, 9 + (shore.boundary.distance(p) - 14) * 2.2, 8 + way.distance(p) * 1.5); put(u_, v_, r.uniform(7, 11), r.uniform(7, 11), max(5, h), int(r.choice([0, 0, 0, 0, 1, 2])), r.uniform(-8, 8))
    for i in range(150):   # the near bank: sheds and trees
        u, v = r.uniform(-420, 40), r.uniform(-230, 0); p = sg.Point(u, v); w2 = sg.LineString([on(-60), on(-520)]).buffer(22)
        if not near.buffer(-19).contains(p) or w2.contains(p): continue
        put(u, v, r.uniform(9, 16), r.uniform(8, 12), r.uniform(4, 9), 0, r.uniform(-5, 5), 0) if r.random() < .4 else tree(s, 'leaf2', *uv(u, v), -.9, r.uniform(2.4, 4), r.uniform(6, 9), r)
    def streak(u, v, w, k): l = r.uniform(1.4, 4.2); s.m[k].quad(*[pt(u + a_, v + b_, -7.2) for a_, b_ in ((-w / 2, 0), (w / 2, 0), (w / 2, l), (-w / 2, l))])
    wet = lambda u, v: not shore.contains(sg.Point(u, v)) and not near.contains(sg.Point(u, v))
    for i in range(620):   # the city on the water
        u = r.uniform(-430, 330); B = shore.boundary.intersection(sg.LineString([(u, -80), (u, 220)]))
        if B.is_empty: continue
        v = (getattr(B, 'y', None) or 60) - 1; w = r.uniform(.4, 1.3)
        for j in range(int(r.integers(2, 10))): v -= r.uniform(3, 10); wet(u, v) and streak(u + r.uniform(-.5, .5), v, w, 'glow2' if j < 2 and r.random() < .5 else 'glow')
    for x, z, o_ in zip(xx[::1], zz, o):   # and the arch, upside down under itself
        for z_ in (z, z * .5, 0): u, v = on(x + r.uniform(-1, 1), -o_ if z_ else -18.4); v -= 1.376 * (z_ + 9); wet(u, v) and v < on(x, -19)[1] and streak(u, v + r.uniform(-1, 1), r.uniform(.9, 2.0), 'glow2' if z_ == z else 'glow')
    lit, hot, z = s.shoot((0, 0, 10), D, spp=24 if q else 160, key=2.6, sky=.34, scale=.5 if q else 1); return ring(finish(grade(lit, hot, z, 1.25, .5, (1500, 900), .02)))

@place
def watcher(q):
    # What If...?: the place between universes. Two walls of broken glass, every piece another world, running back to one column of light; the Watcher from behind, his collar standing in its two steps, his cape blown out to the left
    from scipy.spatial import Delaunay
    s = Scene(); common(s); r = rnd(57); D = 13.6
    for i, (a, e) in enumerate(((.05, None), (.12, None), (.24, .02), (.40, .06), (.62, .20), (.85, .62), (.95, 1.7))): s.mat_(f'g{i}', a, emit=e, spec=.16)
    s.mat_('edge', .9, emit=.36); s.mat_('beam', 1, emit=6.); s.mat_('bit', 1, emit=1.5); s.mat_('bit2', .7, emit=.30); s.mat_('spark', 1, emit=1.9); s.mat_('robe', .26, smooth=True); s.mat_('cape', .30, smooth=True); s.mat_('coll', .26); s.mat_('skin', .58, smooth=True); s.mat_('gold', .6, spec=.2)
    def wall(a, b, flip, near, far, seed):   # from beside the light (a) to beside us (b): slivers far off, great panes up close
        a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); d = (b - a) / L; n = np.array([-d[1], d[0]]) * flip; g = rnd(seed); x, C = 0., []
        while x < L: c = far + (near - far) * (x / L) ** 1.3; C.append((x, c)); x += c
        P, S_ = [], []
        for i, (x, c) in enumerate(C):
            h = 2.5 * c ** .55 + .5; zz = np.arange(-34, 16, h) + (h / 2 if i % 2 else 0)
            for z in zz: P.append((x + g.uniform(-.44, .44) * c, z + g.uniform(-.44, .44) * h)); S_.append((c, h))
        P, S_ = np.array(P), np.array(S_); T_ = Delaunay(P / S_.mean(0)).simplices; k = g.normal(0, .26, len(P)) * S_[:, 0]; w = g.random(len(P)) < .13; k[w] += g.uniform(.5, 1.25, w.sum()) * S_[w, 0]; V = np.array([(*uv(*(a + d * p[0] + n * e)), p[1]) for p, e in zip(P, k)]); seen = set()
        for t in T_:
            A = V[t]; c = P[t].mean(0); f = c[0] / L; sz = np.ptp(P[t][:, 0]) / S_[t, 0].mean()
            if sz > 3: continue
            m = int(g.choice(7, p=(.17, .22, .23, .17, .12, .07, .02))); m = min(6, m + (1 if f < .30 and g.random() < .55 else 0)); nn = np.cross(A[1] - A[0], A[2] - A[0]); A = A if nn @ np.array([*uv(*n), 0]) > 0 else A[::-1]; s.m[f'g{m}'].add(A, [[0, 1, 2]])
            for u_, v_ in ((0, 1), (1, 2), (2, 0)):
                e = tuple(sorted((t[u_], t[v_]))); 
                if e in seen or g.random() < .25: continue
                seen.add(e); o_ = np.array([*uv(*(n * .02)), 0]); s.tube('edge', [V[e[0]] + o_, V[e[1]] + o_], .008 + .010 * (1 - f), 3, cap=False)
    wall((.9, 58), (-9.6, 5), 1 if False else -1, 2.9, .75, 61); wall((3.6, 58), (9.4, 13), 1, 2.8, .75, 62)
    bu, bv = 2.25, 60.; bx, by = uv(bu, bv); s.tube('beam', [(bx, by, -60), (bx, by, 40)], 1.05, 24)
    for z in np.arange(-24, 9, 4.2): s.lamp(*pt(bu, bv - 7, z), 1500); 
    for z in (-7, -2, 3): s.lamp(*pt(1.2, 24, z), 260)
    for i in range(330):   # pieces adrift
        v = r.uniform(-4, 44); k = 2547 / (D + v); u = (r.uniform(120, 1200) - 800) / k; z = 1.45 - v * .176 + r.uniform(-250, 210) / k; a = r.uniform(.03, .10) * (1 + v * .045); 
        if v < 2.5 and abs(u + .6) < 1.5: continue
        e1, e2 = r.normal(0, 1, 3), r.normal(0, 1, 3); e1 /= np.linalg.norm(e1); e2 -= e1 * e1.dot(e2); e2 /= np.linalg.norm(e2); c = np.array(pt(u, v, z)); T3 = [c + (e1 * math.cos(b) * r.uniform(.7, 1.5) + e2 * math.sin(b) * r.uniform(.5, 1.)) * a for b in (0, 1.9, 3.6, 4.8)[:3 if r.random() < .6 else 4]]; m = 'bit' if r.random() < .35 else 'bit2'; I_ = [[0, j_, j_ + 1] for j_ in range(1, len(T3) - 1)]; s.m[m].add(T3, I_); s.m[m].add(T3, np.array(I_)[:, ::-1])
    for i in range(150): v = r.uniform(6, 40); k = 2547 / (D + v); u = (r.uniform(860, 1190) - 800) / k; z = 1.45 - v * .176 - r.uniform(-60, 250) / k; s.box('spark', *pt(u, v, z), .9 / k, .9 / k, r.uniform(5, 16) / k)
    # ---- him: local x is where he faces
    A = 50; F_ = lambda x, y, z: np.stack(np.broadcast_arrays(x, y, z), -1)
    with at(s, 0, 0, 0, 24 + A):
        hd = lambda X, Y, Q: smin(smin(smin(ell(X, Y, Q, (-.012, 0, 1.955), (.122, .096, .118)), ell(X, Y, Q, (.040, 0, 1.880), (.080, .070, .098)), .035), ell(X, np.abs(Y), Q, (-.005, .093, 1.900), (.026, .016, .036)), .008), smin(cap3(X, Y, Q, (.104, 0, 1.915), (.132, 0, 1.880), .010, .016), smin(cap3(X, Y, Q, (.100, -.04, 1.945), (.100, .04, 1.945), .017), cap3(X, Y, Q, (.095, 0, 1.838), (.104, 0, 1.838), .024), .01), .02), .02)
        iso(s, 'skin', lambda X, Y, Q: smin(hd(X, Y, Q), cap3(X, Y, Q, (-.03, 0, 1.62), (-.015, 0, 1.86), .066, .058), .03), (-.17, -.13, 1.6), (.17, .13, 2.1), 70 if q else 150)
        g = np.linspace(0, 2 * np.pi, 240, endpoint=False); R = []
        for z in np.r_[np.linspace(-.5, 1.2, 26), np.linspace(1.25, 1.70, 16)]:   # the long robe
            zs = (-.5, .1, .7, 1.05, 1.25, 1.42, 1.54, 1.61, 1.66, 1.70); rx = np.interp(z, zs, (.36, .28, .19, .165, .17, .165, .145, .12, .09, .07)); ry = np.interp(z, zs, (.40, .32, .245, .225, .255, .285, .285, .225, .14, .08)); f = np.interp(z, (-.5, .9, 1.3), (.16, .06, 0)); w = 1 + f * (np.abs(np.cos(5 * g + .5 * np.sin(2 * g))) ** .8 * 1.2 - .6 + .3 * np.cos(13 * g)); R.append(np.c_[np.cos(g) * rx * w - .02, np.sin(g) * ry * w, np.full(240, z)])
        loft(s, 'robe', R)
        for k_, (z0, r0, w0) in enumerate(((1.595, 1.10, .046), (1.545, 1.18, .042), (1.640, .92, .038))):   # the mantle wound round his shoulders
            b = np.linspace(0, 2 * np.pi, 60); s.tube('cape', F_(-.02 + .165 * r0 * np.cos(b), .262 * r0 * np.sin(b), z0 + .030 * np.cos(b + 2.4 + k_) - .035 * np.cos(b)), w0 * (1 + .25 * np.sin(3 * b + k_ * 2)), 10, cap=False)
        for y in (-1, 1): s.tube('robe', [(-.02, y * .27, 1.52), (.02, y * .33, 1.30), (.12, y * .30, 1.12), (.26, y * .14, 1.14)], [.075, .072, .062, .05], 14)
        # the collar: tall behind the head, a step down, then out to a point at each side
        b = np.unique(np.r_[np.linspace(-118, 118, 60), -46.01, -45.99, 45.99, 46.01]); m = np.abs(b); h = np.where(m < 46, .455 + .10 * (m / 46) ** 2, .235 + .165 * ((m - 46) / 72) ** 1.5); b_ = np.radians(180 - b); lo, hi = [], []
        for t, H_ in zip(b_, h): e = np.array([math.cos(t), math.sin(t)]); fl = 1 + .95 * H_ / .5; lo.append((-.018 + e[0] * .098, e[1] * .108, 1.60)); hi.append((-.018 + e[0] * .098 * fl - .02, e[1] * .108 * (1 + 1.05 * H_ / .5), 1.60 + H_))
        lo, hi = np.array(lo), np.array(hi); n = np.c_[np.cos(b_), np.sin(b_), 0 * b_] * .007; md = (lo + hi) / 2 - np.c_[np.cos(b_), np.sin(b_), 0 * b_] * .012; loft(s, 'coll', np.stack([lo - n, md - n, hi - n, hi + n, md + n, lo + n], 1))
    # the cape, from his shoulders out into the wind
    nt, ns = 150, 60; t = np.linspace(0, 1, nt)[None, :]; q_ = np.linspace(0, 1, ns)[:, None]; ca, sa_ = math.cos(math.radians(A)), math.sin(math.radians(A)); be = np.radians(100 + 172 * t); lx, ly = -.02 + .17 * np.cos(be), .275 * np.sin(be); u0, v0 = lx * ca - ly * sa_, lx * sa_ + ly * ca; z0 = 1.575 + .02 * np.cos(be)
    th = np.radians(17 + 66 * t ** 1.05 + 10 * q_ * (1 - t)); L = 2.75 - .65 * t; fo = q_ ** .8 * (.115 * np.sin(t * 2 * np.pi * 4.2 + .8 - q_ * 1.1) + .045 * np.sin(t * 2 * np.pi * 9.3 + 2 + q_ * 2)); U = u0 - L * q_ * np.cos(th) + fo * np.sin(th) * .55; Z_ = z0 - L * q_ * np.sin(th) + fo * np.cos(th) * .75 + .10 * np.sin(q_ * 5 + t * 3) * q_; V_1 = v0 - .30 * q_ * (1 - t) - .12 * np.sin(math.pi * q_) + fo * .95; X_, Y_ = U_[0] * U + V_[0] * V_1, U_[1] * U + V_[1] * V_1; G = np.stack([X_, Y_, Z_], 2); N_ = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); N_ /= np.linalg.norm(N_, axis=2)[..., None] + 1e-9
    loft(s, 'cape', np.concatenate([G + N_ * .008, (G - N_ * .008)[:, ::-1]], 1))
    s.lamp(*pt(1.6, 3.2, 2.4), 9); s.lamp(*pt(-2.2, 2.6, 3.0), 8); s.lamp(*pt(-1.8, -3.5, 3.2), 1.6)
    lit, hot, z = s.shoot(pt(-.02, 0, 1.47), D, spp=24 if q else 160, pitch=10., key=1.3, sky=.16, sun=(*uv(-.55, -.55), .7), scale=.5 if q else 1); v = grade(lit, hot, z, 1.2, .75); h, w = v.shape; X, Y = grid(v); bp = np.asarray(s.px(pt(bu, bv, -9)), float)[0] * W / w; far = z > 9
    v = v + far * (.42 * np.exp(-np.abs(X - bp) / 38.) + .13 * np.exp(-np.abs(X - bp) / 130.)); v = np.where(z <= 0, np.maximum(v, .10), v); return ring(finish(v))

if __name__ == '__main__': run()
