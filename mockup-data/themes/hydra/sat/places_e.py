# the owner's second notes, the Spider-Verse built again beside its frames (31 December 2026): python3 places_e.py OUT [q] name...
import places_c; from places_c import *
P = places.P; P.clear(); run = places.run

@place
def spider(q):
    # Into the Spider-Verse: the super-collider under Fisk Tower. Two great guns face each other across a round white hall lit by thousands of lamps; where they meet the world has come open, and whole blocks of other New Yorks are tumbling out
    D = 100.; pxm = 2547 / D; s = Scene(); common(s); r = rnd(61); a_, b_ = math.radians(PITCH), math.radians(YAW); O = np.zeros(3)
    F = -np.array([math.sin(b_) * math.cos(a_), -math.cos(b_) * math.cos(a_), math.sin(a_)]); R = np.array([math.cos(b_), math.sin(b_), 0.]); U = np.cross(R, F); C = lambda x, y, d=0.: (x - RING[0]) / pxm * R - (y - RING[1]) / pxm * U + F * d   # a spot in the picture, and how much further off than the ring
    unit = lambda v: np.asarray(v, float) / np.linalg.norm(v)
    def frame(ax, up): ax = unit(ax); e = unit(np.cross(up, ax)); return np.stack([e, np.cross(ax, e), ax], 1)   # local z along ax
    # ---- what it's made of ----
    for k, v, o in (('steel', .80, dict(spec=.20)), ('dark', .20, dict(spec=.22)), ('mid', .44, dict(spec=.24)), ('plate', .60, {}), ('pit', .06, {}), ('kitb', .72, {}), ('pipe', .30, dict(spec=.2, smooth=True)), ('drum', .52, dict(spec=.22))): s.mat_(k, v, **o)
    s.mat_('wall', .07, emit=.135); s.mat_('rib', .04, emit=.018); s.mat_('rib2', .08, emit=.07); s.mat_('dot', .20, emit=.44); s.mat_('scaf', .85, emit=.10); s.mat_('green', 1, emit=1.0); s.mat_('bore', .3, emit=.30)
    for i, e in enumerate((.34, .48, .64, .92, 2.2)): s.mat_(f'b{i}', .9, emit=e)
    AX = unit(R - .09 * U); Q = frame(AX, F)   # the line the two guns share, a little downhill to the right
    # ---- the hall: a barrel lying round that line, dark ribs, a lamp in every plate ----
    RW = 21.; fan = lambda t, x: 1 + (x - 1) * (1 + .60 * max(0, sg_ * t + .42) ** 2); fp = unit(F - F.dot(AX) * AX); sg_ = np.sign(np.cross(AX, fp).dot(U)); th = lambda t, x, k=0.: C(*RING, 6.) + AX * fan(t, x) + (RW - k) * (math.cos(t) * unit(F - F.dot(AX) * AX) + math.sin(t) * np.cross(AX, unit(F - F.dot(AX) * AX)))
    T = np.linspace(-.80, .80, 41); xs = np.arange(-30.5, 26, 7.)
    for x0 in xs:
        V = np.array([[th(t, x0 + .55), th(t, x0 + 6.45)] for t in T]).reshape(-1, 3); i = np.arange(len(T) - 1) * 2; s.m['wall'].add(V, np.concatenate([np.c_[i, i + 1, i + 3], np.c_[i, i + 3, i + 2]]))
        for w, h, k in ((.62, .5, 'rib'), (.20, .85, 'rib2')):
            V = np.array([[th(t, x0 - w), th(t, x0 - w, h), th(t, x0 + w, h), th(t, x0 + w)] for t in T]).reshape(-1, 3); i = np.arange(len(T) - 1) * 4; s.m[k].add(V, np.concatenate([np.concatenate([np.c_[i + j, i + j + 1, i + j + 5], np.c_[i + j, i + j + 5, i + j + 4]]) for j in range(3)]))
    st = 1.02; g8 = np.linspace(0, 2 * np.pi, 9)[:-1]
    for i, t in enumerate(np.arange(-.78, .78, st * .87 / RW)):
        for x0 in xs:
            for j in range(6):
                x = x0 + .95 + j * st + (i % 2) * st * .5; 
                if x > x0 + 6.3: continue
                c = th(t, x, .06); e2 = unit(th(t + .01, x) - th(t, x)); s.m['dot'].add(np.vstack([c + .17 * (np.cos(a) * AX + np.sin(a) * e2) for a in g8]), [[0, m, m + 1] for m in range(1, 7)])
    # ---- the guns ----
    def gun(o, ax, seed):   # local z points at the tear, 0 at the mouth
        g = rnd(seed); M = frame(ax, -F)
        with moved(s, M, o):
            s.lathe('steel', [(1.62, -1.6), (1.62, -.05), (1.75, .0), (2.10, .0), (2.16, -.12), (2.16, -.42), (2.02, -.5)], n=64); s.lathe('bore', [(0, -.9), (1.62, -.9)], n=40)
            z = -.5
            for w, rr, k in ((.34, 1.98, 'mid'), (.10, 1.86, 'pit'), (.34, 2.06, 'steel'), (.10, 1.90, 'pit'), (.42, 2.10, 'mid'), (.10, 1.95, 'pit'), (.30, 2.22, 'steel'), (.12, 2.0, 'pit')): s.lathe(k, [(rr - .3, z), (rr, z), (rr, z - w), (rr - .3, z - w)], n=64); z -= w
            s.lathe('mid', [(2.0, z), (2.42, z - .05), (2.42, z - .34), (2.2, z - .36)], n=64)   # the collar and its ring of bolts
            for i in range(40): a = i * 2 * np.pi / 40; s.tube('steel', [(2.32 * math.cos(a), 2.32 * math.sin(a), z - .42), (2.32 * math.cos(a), 2.32 * math.sin(a), z - .30 - .36)], .115, 6)
            z -= .66; s.lathe('steel', [(2.2, z), (2.62, z), (2.66, z - .12), (2.66, z - .62), (2.5, z - .66)], n=72); z -= .66; s.lathe('mid', [(2.3, z), (2.50, z), (2.50, z - .3), (2.62, z - .32), (2.62, z - .56), (2.4, z - .6)], n=72); z -= .6
            s.lathe('pit', [(2.45, z), (2.45, z - 1.05)], n=72)   # the slotted drum
            for i in range(26): a = i * 360 / 26; s_ = Rz(a); s.side('plate', [(2.40, z - .02), (2.74, z - .02), (2.74, z - .98), (2.40, z - .98)], -.20, .20, (s_, np.zeros(3)))
            s.lathe('dark', [(2.3, z), (2.82, z), (2.82, z - .12), (2.4, z - .13)], n=72); z -= 1.0; s.lathe('steel', [(2.4, z), (2.92, z), (2.98, z - .1), (2.98, z - .26), (2.6, z - .3)], n=72); z -= .3
            # the bell: wedges of plate between trays of works
            z1 = z - 3.3; r0, r1 = 3.0, 5.7; N = 16; s.lathe('pit', [(r0 - .25, z), (r1 - .30, z1)], n=80); f = lambda t, a, up=0.: ((r0 + (r1 - r0) * t + up * .77) * math.cos(a), (r0 + (r1 - r0) * t + up * .77) * math.sin(a), z + (z1 - z) * t + up * .63)
            for i in range(N):
                a0 = i * 2 * np.pi / N; hw = np.pi / N
                if i % 2 == 0:
                    q0, q1 = a0 - hw * .80, a0 + hw * .80; A_ = [f(.02, q0, .16), f(.02, q1, .16), f(.98, q1, .16), f(.98, q0, .16)]; B_ = [f(.02, q0, -.25), f(.02, q1, -.25), f(.98, q1, -.25), f(.98, q0, -.25)]; m = 'plate' if i % 4 else 'steel'; s.m[m].quad(*A_); [s.m[m].quad(A_[j], A_[(j + 1) % 4], B_[(j + 1) % 4], B_[j]) for j in range(4)]
                else:
                    q0, q1 = a0 - hw * 1.12, a0 + hw * 1.12; s.m['dark'].quad(f(.02, q0, -.16), f(.02, q1, -.16), f(.98, q1, -.16), f(.98, q0, -.16))
                    for t in np.arange(.14, .92, .125):
                        nb = 2 if t < .45 else 3
                        for j in range(nb):
                            if g.random() < .12: continue
                            u = (j + .5) / nb; a = a0 + hw * .92 * (2 * u - 1); da = hw * .92 / nb * .72; dt = .040; up = g.uniform(.02, .14); A_ = [f(t - dt, a - da, up), f(t - dt, a + da, up), f(t + dt, a + da, up), f(t + dt, a - da, up)]; B_ = [f(t - dt, a - da, -.16), f(t - dt, a + da, -.16), f(t + dt, a + da, -.16), f(t + dt, a - da, -.16)]; m = 'kitb' if g.random() < .8 else 'green'; s.m[m].quad(*A_); [s.m[m].quad(A_[c], A_[(c + 1) % 4], B_[(c + 1) % 4], B_[c]) for c in range(4)]
            z = z1; s.lathe('steel', [(5.4, z + .1), (5.9, z + .1), (6.0, z), (6.0, z - .3), (5.8, z - .36)], n=96); s.lathe('dark', [(5.8, z - .3), (5.95, z - 1.2), (5.4, z - 1.3)], n=96)
            for i in range(14):   # canisters standing round the rim, and the fat hoses that feed it
                a = (i + .5) * 2 * np.pi / 14; c, q_ = math.cos(a), math.sin(a); P0 = np.array([c * 6.6, q_ * 6.6, z - 1.4]); d = np.array([c * .5, q_ * .5, .866]); 
                if i % 2: s.tube('drum', [P0, P0 + d * 1.0, P0 + d * 1.02, P0 + d * 1.25], [.74, .74, .84, .84], 24); s.tube('steel', [P0 + d * 1.25, P0 + d * 1.6], [.5, .04], 20)
                else: L_ = bez((c * 5.7, q_ * 5.7, z - .7), (c * 7.6, q_ * 7.6, z + .5), (c * 9.2, q_ * 9.2, z - 1.5), (c * 9.6, q_ * 9.6, z - 7), n=26); s.tube('pipe', L_, .46, 16); [s.tube('mid', [L_[j], L_[j + 1]], .56, 16) for j in (2, 5, 8, 12, 16)]
            s.lathe('mid', [(5.5, z - 1.3), (8.4, z - 2.2), (8.6, z - 2.5), (8.6, z - 3.6)], n=96); [s.side('kitb' if i % 3 else 'dark', [(7.3, z - 1.75), (8.45, z - 2.1), (8.45, z - 2.4), (7.3, z - 2.1)], -.34, .34, (Rz(i * 7.5), np.array([0, 0, .16]))) for i in range(48)]
            s.lathe('dark', [(8.6, z - 3.4), (10.5, z - 5), (10.8, z - 9)], n=96)
        return M
    m0, m1 = 8.3, 7.2; dl, dr = unit(-AX + .24 * F), unit(AX + .22 * F); gun(dl * m0, -dl, 3); gun(dr * m1, -dr, 5)
    # the scaffold under the right-hand gun, the way the hall has it
    # ---- the two beams: light in fat drops, thickest where they meet ----
    def drops(n, pos, siz, mats):
        for _ in range(n): p, k = pos(), siz(); s.m[f'b{mats()}'].add(I1[0] * k + p, I1[1])
    for d, m in ((dl, m0), (dr, m1)):
        E = frame(d, F); wd = lambda t: .36 + .80 * (1 - t) ** .8
        def pos(k=1., t=None):
            t = r.random() if t is None else t; c, q_ = r.normal(0, .5, 2) * wd(t) * k; return d * (m * t + (-.4 if t > .95 else 0)) + E[:, 0] * c + E[:, 1] * q_
        drops(620, lambda: pos(1.5), lambda: r.uniform(.07, .31), lambda: r.integers(0, 2)); drops(420, lambda: pos(.95), lambda: r.uniform(.08, .31), lambda: r.integers(2, 4)); it = iter(np.linspace(.12, 1, 300)); drops(300, lambda: pos(.30, next(it)) - F * 2.3, lambda: r.uniform(.08, .21), lambda: 4)
    sph = lambda R_: unit(r.normal(0, 1, 3)) * R_ * r.random() ** .5
    s.m['b4'].add(I2[0] * .85 - F * 3.4, I2[1]); drops(90, lambda: unit(r.normal(0, 1, 3)) * r.uniform(.75, 1.25) - F * 3.2, lambda: r.uniform(.07, .22), lambda: 4); drops(420, lambda: sph(2.3), lambda: r.uniform(.10, .36), lambda: r.integers(2, 4)); drops(620, lambda: sph(3.2), lambda: r.uniform(.07, .32), lambda: r.integers(0, 2))
    # ---- what came through: whole pieces of other New Yorks, all at one scale, each turned its own way ----
    nights(s, (.40, .36, .46), 311); R_, E_ = windows(331, .42, .7, .06, .14, .16, .70, (.3, 1.)); s.mat_('gl', tex=R_, etex=E_ * .6); R_, E_ = windows(337, .34, .7, .06, .42, .40, .74, (.35, 1.)); s.mat_('stone', tex=R_, etex=E_); R_, E_ = windows(341, .40, .7, .06, .46, .42, .50, (.35, 1.)); s.mat_('brick', tex=R_, etex=E_)
    s.mat_('lime', .80); s.mat_('lroof', .56); s.mat_('dirt', .16); s.mat_('road', .24); s.mat_('walk', .62); s.mat_('paint', .95, emit=.12); s.mat_('cab', .95, emit=.25); s.mat_('tar', .34)
    K = 1 / 15.
    def out(c, up, face, h):   # stand a piece in the air: its middle at c, its roof towards `up`, read off the picture (right, up, towards us), its front turned `face` degrees off facing us
        w = lambda v: v[0] * R + v[1] * U - v[2] * F; z = unit(w(up)); f_ = unit(-F + F.dot(z) * z); y = -(math.cos(math.radians(face)) * f_ + math.sin(math.radians(face)) * np.cross(z, f_)); x = np.cross(y, z); M = np.stack([x, y, z], 1) * K; return moved(s, M, c - M @ np.array([0, 0, h / 2]))
    def torn(g, z0, d, k='dirt'):   # the ground it was standing on, broken off underneath
        for i in range(4): s.poly(k, g.buffer(-i * 2.4 - .3 * i * i, join_style=2), z0 - d * (i + 1) / 4, z0 - d * i / 4)
    def flatiron(k='stone'):
        T_ = sg.Polygon([(-13, 28), (13, 28), (1.6, -28), (-1.6, -28)]).buffer(1.6, 8); p = lambda b: np.array(T_.buffer(b).exterior.coords); s.prism('lime', 'lime', p(1.0), 0, 1.2); s.prism(k, 'lime', p(.5), 1.2, 15, uv=(5, 6)); s.poly('lime', T_.buffer(1.5), 15, 16.6); s.prism(k, 'lime', p(0), 16.6, 66, uv=(4.6, 5.5)); s.poly('lime', T_.buffer(1.2), 66, 67.4); s.prism(k, 'lime', p(.3), 67.4, 80, uv=(4.6, 6)); s.poly('lime', T_.buffer(1.4), 80, 81.6); s.poly('lime', T_.buffer(3.2), 81.6, 84); s.poly('lroof', T_.buffer(1.0), 84, 85); s.poly('lime', T_.buffer(1.0).difference(T_.buffer(-.4)), 85, 87.4); s.box('plate', 0, 14, 85, 12, 16, 5); s.box('dark', -3, 24, 85, 5, 5, 4); torn(T_.buffer(6), 0, 10)
    def deco():
        b = lambda w, d, z0, z1, k='stone': (s.prism(k, 'lroof', [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], z0, z1, uv=(4.4, 5.6)), s.poly('lime', sg.box(-w / 2 - .5, -d / 2 - .5, w / 2 + .5, d / 2 + .5).difference(sg.box(-w / 2 + .7, -d / 2 + .7, w / 2 - .7, d / 2 - .7)), z1, z1 + 1.5))
        b(42, 36, 0, 26); b(34, 29, 26, 62); b(25, 22, 62, 88); b(16, 14, 88, 100); s.prism('lime', 'lime', [(-6, -5.5), (6, -5.5), (6, 5.5), (-6, 5.5)], 100, 106)
        v = [(-6, -5.5, 106), (6, -5.5, 106), (6, 5.5, 106), (-6, 5.5, 106), (0, 0, 122)]; s.m['steel'].add(v, [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]); s.tube('steel', [(0, 0, 120), (0, 0, 130)], [.7, .2], 6)
        for x, y, z in ((16, -13, 27.5), (-16, 12, 27.5), (12, 9.5, 63.5)): tank(s, x, y, z, 1.25)
        torn(sg.box(-26, -23, 26, 23), 0, 11)
    def slab():
        s.prism('gl', 'lroof', [(-22, -12), (22, -12), (22, 12), (-22, 12)], 0, 92, uv=(4.9, 5.4)); s.poly('lime', sg.box(-22.4, -12.4, 22.4, 12.4).difference(sg.box(-21, -11, 21, 11)), 92, 94); s.box('plate', -6, 1, 92, 18, 13, 6); s.box('dark', 12, -2, 92, 8, 9, 4); [s.lathe('steel', [(1.9, 0), (1.9, 2.4), (1.4, 2.5)], x, 6, 92, 16) for x in (10, 15)]; torn(sg.box(-27, -17, 27, 17), 0, 11)
    def block():   # a street of walk-ups, the road still in front of them
        E = sg.Polygon([(-47, -24), (-30, -27), (4, -25), (30, -28), (48, -23), (46, 6), (49, 21), (20, 25), (-14, 22), (-45, 25), (-49, 4)]); torn(E, -.3, 9); s.poly('road', E, -.3, 0); walk = sg.box(-60, -6, 60, -1).intersection(E); s.poly('walk', walk, 0, .4); s.poly('walk', sg.box(-60, -40, 60, -21.5).intersection(E), 0, .4)
        [s.box('paint', x, -13.8, .02, 3.4, .5, .06) for x in np.arange(-41, 44, 7.5)]; [s.box('paint', 34, y, .02, 5, 1.1, .06) for y in np.arange(-20, -7, 2.3)]
        x = -45.
        for i, (w, h, k) in enumerate(((19, 21, 'brick'), (16, 25, 'stone'), (21, 18.5, 'brick'), (15, 28, 'w0'), (18, 22, 'brick'))):
            B = sg.box(x + .1, -1, x + w - .1, 19); s.prism(k, 'tar', np.array(B.exterior.coords), .3, h, uv=(3.9, 4.6)); s.poly('lime', B.difference(B.buffer(-.8, join_style=2)), h, h + 1.3); s.box('lime', x + w / 2, -1.3, h - .6, w - .4, 1.5, 1.6); s.box('tar', x + w * .3, 13, h, 3.4, 4, 3)
            if i in (1, 3): tank(s, x + w * .62, 7, h, 1.35)
            for fz in np.arange(5, h - 3, 3.7): s.box('iron', x + w * .5, -1.9, fz, w * .34, 1.5, .25)
            x += w
        for cx, cy, a, k in ((-27, -17, 0, 'cab'), (-8, -10.5, 180, 'carA'), (14, -17, 0, 'cab'), (22, -10.5, 180, 'carB')): s.box(k, cx, cy, .4, 5.4, 2.3, 1.0, a); s.box('pane', cx - .3, cy, 1.4, 3.0, 2.0, .8, a); s.box(k, cx - .3, cy, 2.1, 2.7, 1.9, .2, a)
    with out(C(686, 84, -1.), (-.62, .55, .56), 32, 118): deco()
    with out(C(906, 90, -1.), (.48, .42, .77), 56, 86): flatiron()
    with out(C(716, 362, -2.), (-.16, .72, .67), 16, 20): block()
    with out(C(918, 356, -1.), (.62, -.52, .58), 4, 92): slab()
    for u in (0, .9, 1.8, 2.8, 3.8, 4.8): p = (math.cos(u) * R + math.sin(u) * U) * 3.6 - F * 2.6; s.lamp(*p, 18)
    s.lamp(*(-F * 7), 40); s.lamp(*C(1040, 440, -6), 70); [s.lamp(*C(x_, y_, d_), e_) for x_, y_, d_, e_ in ((430, 60, -9, 420), (520, 330, -9, 160), (1080, 60, -9, 120), (690, 440, -9, 90))]
    for d, m in ((dl, m0), (dr, m1)): [s.lamp(*(d * t - F * .3), 16) for t in (1.8, 3.4, 5.)]
    SUN = tuple(-.30 * R + .34 * U - .89 * F); shot = lambda n: s.shoot((0, 0, 0), D, spp=n, key=1.4, sky=.17, sun=SUN, scale=.5 if q else 1); _, hot, _ = shot(4); em = dict(s.em); s.em.update({k: ((1., None) if k in {f'b{i}' for i in range(5)} else (None, None)) for k in em}); _, m, _ = shot(4); s.em = em; [s.m.pop(f'b{i}') for i in range(5)]; lit, _, z = shot(24 if q else 144)   # light throws no shadow: the hall is shot again without it
    m = np.clip(m, 0, 1); lit = lit * (1 - m); h, w = lit.shape; X, Y = grid(lit); far = np.where(z > 119, 1, 0) * (1 - m); hot = hot * (1 - far * (1 - (.42 + .75 * np.exp(-((X - 800) / 330) ** 2 - ((Y - 190) / 230) ** 2)))); g = grade(lit, hot, z, 1.15, .42)
    return ring(finish(g))

if __name__ == '__main__': run()
