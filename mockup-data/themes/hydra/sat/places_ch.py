# the chapters: the same satellite, further back, over the whole of what happened: python3 places_ch.py OUT [q] name... (q: quick and small)
import places; from places import *
CH = {}; place = lambda f: CH.setdefault(f.__name__, f)
UV = lambda u, v, z=0.: np.array([.9135 * u - .4067 * v, .4067 * u + .9135 * v, z])   # right, back and up, as the picture has them
uv = lambda x, y: (.9135 * x + .4067 * y, -.4067 * x + .9135 * y)
cis = lambda t: np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
def sea(s, z=-2., amp=.4, u=(-9000, 9000), v=(-3000, 14000), n=700, sc=1.):
    w = noise2(5, 6); C = np.array([UV(a, b)[:2] for a in u for b in v]); s.ground('sea', lambda x, y: z + amp * w(x * .05 / sc, y * .09 / sc), C[:, 0].min(), C[:, 0].max(), C[:, 1].min(), C[:, 1].max(), n, n)
def gable(s, wall, roof, x, y, z, w, d, h, rh, a=0, o=.4):   # a house with a pitched roof, its ridge along its length
    c = Rz(a); V = lambda P: np.array(P, float) @ c.T + (x, y, z); w2, d2 = w / 2, d / 2; s.box(wall, x, y, z, w, d, h, a)
    A = V([(-w2, -d2, h), (-w2, d2, h), (-w2, 0, h + rh), (w2, -d2, h), (w2, d2, h), (w2, 0, h + rh)]); s.m[wall].add(A, [(0, 1, 2), (3, 5, 4)]); e = o * rh / d2; R = V([(-w2 - o, -d2 - o, h - e), (w2 + o, -d2 - o, h - e), (w2 + o, 0, h + rh), (-w2 - o, 0, h + rh), (-w2 - o, d2 + o, h - e), (w2 + o, d2 + o, h - e)]); s.m[roof].add(R + (0, 0, .15), [(0, 1, 2), (0, 2, 3), (3, 2, 5), (3, 5, 4)])
def smoke(s, v, z, shape, glow=(), seed=7, L=620., amp=25., soft=15., top=300., bot=-6., st=7., k=1., a_=.085, amb=.10, gl=.13):   # smoke and cloud, lit from the left like everything else, walked through a step at a time; shape(u, v, h): how far inside it
    N = 160; r = rnd(seed); q_ = np.fft.fftfreq(N) * N; K = np.sqrt(q_[:, None, None] ** 2 + q_[None, :, None] ** 2 + q_[None, None, :] ** 2) + 1e-6; F = np.fft.fftn(r.normal(0, 1, (N, N, N)))
    def oct_(lo, hi): b = np.real(np.fft.ifftn(F * ((K >= lo) & (K < hi)))); return (b / b.std()).astype(np.float32)
    n = sum(w * (1.1 - np.abs(oct_(a, b))) for a, b, w in ((2, 4, 1.), (4, 8, .62), (8, 16, .38), (16, 32, .22), (32, 70, .12))); n = ((n - n.mean()) / n.std()).astype(np.float32)   # round lumps with creases between them
    D = lambda P: n[tuple((P[..., i] * (N / L)).astype(np.int32) % N for i in range(3))]; R_ = np.array([[.9135, -.4067], [.4067, .9135]], np.float32)
    def den(P): m = P[..., :2] @ R_; return np.clip((shape(m[..., 0], m[..., 1], P[..., 2]) + amp * D(P)) / soft, 0, 1)
    o, at, d, fov, _, _, w_, h_ = s.cam; f = -np.asarray(d, float); rt = np.cross(f, [0, 0, 1.]); rt /= np.linalg.norm(rt); up = np.cross(rt, f); kk = (w_ / 2) / math.tan(math.radians(fov / 2)); Y, X = np.mgrid[0:h_, 0:w_]; dr = f + rt * ((X + .5 - RING[0] / W * w_) / kk)[..., None] + up * ((RING[1] / H * h_ - Y - .5) / kk)[..., None]; dr = (dr / np.linalg.norm(dr, axis=-1, keepdims=True)).astype(np.float32); o = np.asarray(o, np.float32); sun = np.array((-.66, -.60, .56), np.float32); sun /= np.linalg.norm(sun)
    t0 = (top - o[2]) / dr[..., 2]; t1 = np.minimum(np.where(z > 0, z, 1e5), (bot - o[2]) / dr[..., 2]); jit = r.random(t0.shape).astype(np.float32); A = np.ones((h_, w_), np.float32); C = np.zeros((h_, w_), np.float32); z_ = st / 7.
    for i in range(int(np.max(np.clip(t1 - t0, 0, 200 * st)) / st) + 1):
        t = t0 + (i + jit) * st; go = (t < t1) & (A > .02)
        if not go.any(): break
        P = o + dr[go] * t[go][:, None]; de = den(P); m = de > .01
        if not m.any(): continue
        Q = P[m]; dd = de[m]; tau = sum(den(Q + sun * e * z_) * g_ for e, g_ in ((6, 8), (15, 11), (29, 17), (50, 26), (84, 40), (130, 48))); li = .52 * np.exp(-tau * .036) + .22 * np.exp(-tau * .009) + amb; g_ = sum(np.exp(-((Q - np.asarray(c, np.float32)) ** 2).sum(1) / R ** 2) for c, R in glow) * gl if len(glow) else 0.; a = 1 - np.exp(-dd * 7. * a_); I = np.where(go); I = (I[0][m], I[1][m]); C[I] += A[I] * a * (li * k + g_); A[I] *= 1 - a
    return v * A + C
def lattice(s, k, p, q_, w=4., t=.6, n=None):   # a girder: four chords and the bars between them
    p, q_ = np.array(p, float), np.array(q_, float); L = np.linalg.norm(q_ - p); e = (q_ - p) / L; a = np.cross(e, [0, 0, 1.]); a = a / np.linalg.norm(a) if np.linalg.norm(a) > .05 else np.array([1., 0, 0]); b = np.cross(a, e); n = n or max(2, int(L / w / 1.2)); C = [(a * i + b * j) * w / 2 for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; [s.tube(k, [p + c, q_ + c], t, 4) for c in C]
    for i in range(n): u0, u1 = p + e * L * i / n, p + e * L * (i + 1) / n; [s.tube(k, [u0 + C[j], u1 + C[(j + 1) % 4]] if (i + j) % 2 else [u0 + C[(j + 1) % 4], u1 + C[j]], t * .7, 4, cap=False) for j in range(4)]
def end(s, lit, hot, z, *a, r=44, at=RING): return ring(finish(grade(lit, hot, z, *a)), r=r, at=at)

@place
def ch1(q):
    # the Battle of New York: the hole in the sky, the beam that opened it from the tower's roof, and what's coming through
    s = Scene(); turn = 29 + 24; city(s, 'midtown', 40.7534, -73.9767, turn, MET, 1500, lit=1.0); s.m['street'].quad((-4000, -4000, 0), (4000, -4000, 0), (4000, 4000, 0), (-4000, 4000, 0)); tower(s, (0, 0), -14); r = rnd(3)
    s.mat_('void', .0); s.mat_('rim', 1, emit=3.4); s.mat_('wisp', .7, emit=.42, smooth=True); s.mat_('wisp2', .42, emit=.05, smooth=True); s.mat_('beam', 1, emit=3.0); s.mat_('hide', .42, spec=.3, smooth=True); s.mat_('plate', .62, spec=.25)
    c = np.array([-16., 4., 396.]); R = 54.; n3, n4 = noise2(8, 6), noise2(9, 6); RR = lambda a: R * (1 + .20 * n3(np.cos(a) * 1.7 + 3, np.sin(a) * 1.7) + .10 * n4(np.cos(a) * 6, np.sin(a) * 6)); s.mat_('star', 1, emit=1.3)
    P = np.array([(c[0] + 1.12 * RR(a) * math.cos(a), c[1] + 1.12 * RR(a) * math.sin(a), c[2] - 10) for a in np.linspace(0, 2 * np.pi, 91)[:-1]]); s.m['void'].add(np.vstack([P, [(*c[:2], c[2] - 10)]]), [(i, (i + 1) % 90, 90) for i in range(90)])
    for i in range(90): d = .92 * math.sqrt(r.random()); a = r.uniform(0, 6.283); s.m['star'].add(I1[0] * r.uniform(.4, 1.0) + (c[0] + d * RR(a) * math.cos(a), c[1] + d * RR(a) * math.sin(a), c[2] - 7), I1[1])
    s.lathe('rim', [(11, -9.6), (6, -8), (0, -7)], *c, 40)
    top = np.array([-14, 3.5, 262.]); s.tube('beam', [top, c - (0, 0, 1)], [1.5, 2.6], 12); s.lamp(*(c - (0, 0, 40)), 210000); s.lamp(top[0], top[1] - 24, 300, 9000)
    def levi(u, v, z, a, k=1., b=0.):   # one of the great armoured things that swim out of it: plate over plate from the jaw to the tail, fins down both sides
        n_ = 21; t = np.linspace(0, 1, n_ + 1); P = np.c_[(t - .5) * 165, 11 * np.sin(t * 5 + b), 7 * np.sin(t * 4 + b)] * k @ Rz(a).T + UV(u, v, z); w = 12.5 * k * np.interp(t, [0, .3, .62, .86, .94, 1], [.10, .42, .92, 1.0, .82, .34]); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; l = np.cross(d, [0, 0, 1.])
        for i in range(n_): s.tube('plate' if i % 2 else 'hide', [P[i] - d[i] * 1.5 * k, P[i] + (P[i + 1] - P[i]) * .55, P[i + 1]], [w[i] * 1.16 + .8 * k, w[i] * 1.04 + .3 * k, w[i] * .84], 14)
        for i in range(3, n_ - 2): p = P[i]; e = w[i]; [s.m['plate'].add([p + l[i] * g * e * .8 + d[i] * 4.5 * k, p + l[i] * g * e * .8 - d[i] * 3.5 * k, p + l[i] * g * (e * 1.5 + 5 * k) - d[i] * (9 if i % 2 else 15) * k - (0, 0, 3 * k)], [(0, 1, 2), (0, 2, 1)]) for g in (-1, 1)]
        h = P[-1]; e = d[-1]; [s.m['plate'].add([h - e * 6 * k + l[-1] * g * 8 * k, h - e * 9 * k + l[-1] * g * 3 * k, h + e * 14 * k + l[-1] * g * 3 * k - (0, 0, 4 * k)], [(0, 1, 2), (0, 2, 1)]) for g in (-1, 1)]; s.m['rim'].add(I1[0] * 1.7 * k + h + e * 4 * k, I1[1])
    levi(-205, -40, 318, 200, 1.05); levi(196, -96, 318, 326, .95, 2.); levi(-104, -150, 250, 168, .62, 4.)
    fires = [UV(*q_) for q_ in ((-256, -84), (128, -188), (-60, -236), (-330, 60))]; [(s.lamp(*f[:2], 30, 16000), [s.m['rim'].add(I1[0] * r.uniform(2, 4.5) + f + (r.normal(0, 9), r.normal(0, 9), r.uniform(12, 40)), I1[1]) for _ in range(9)]) for f in fires]
    for i in range(70): f = r.random(); p = UV(r.normal(0, 170), r.normal(-40, 120), r.uniform(230, 360)); a = r.uniform(0, 360); s.box('plate', *p, 7, 2.2, 1.2, a); s.m['rim'].add(I1[0] * .8 + p + np.r_[-4 * cis(a), .5], I1[1])
    for u, v in ((-150, -30), (170, 60), (-300, -100), (90, -190), (250, -40)): p = UV(u, v, 24); s.lamp(*p, 26000)
    lit, hot, z = s.shoot(top - (0, 0, 6), 2250, spp=24 if q else 144, key=4.2, sky=.40, scale=.5 if q else 1); v = grade(lit, hot, z, 1.35, .7, (2500, 1800), .02); cu, cv = uv(*c[:2]); fu = [uv(*f[:2]) for f in fires]
    def cloud(u, v_, h):   # torn open round the hole, thinning away outward; and the smoke off the streets
        d = np.hypot(u - cu, (v_ - cv)); a = np.arctan2(v_ - cv, u - cu) + math.radians(24); rr = RR(a); o = np.minimum(np.minimum((d - rr) * 1.2, (rr + 46 + 26 * np.sin(np.arctan2(v_ - cv, u - cu)) + 12 * np.cos(a * 3) - d) * .5), 6 - np.abs(h - 396 - (d - rr) * .06) * .8)
        for x, y in fu: lean = np.clip(h, 0, 300); o = np.maximum(o, np.minimum(9 + lean * .11 - np.hypot(u - x + lean * .30, v_ - y - lean * .12), (190 - h) * .3))
        return o
    return ring(finish(smoke(s, v, z, cloud, [((c[0] + 1.02 * RR(t) * math.cos(t), c[1] + 1.02 * RR(t) * math.sin(t), c[2]), 13) for t in np.linspace(0, 6.283, 19)[:-1]], 7, 300., 8., 6., 440., 0., 5., .62, .09, .13, .75)))

@place
def ch3(q):
    # Sokovia: the middle of the city torn up out of the ground, church and all, its own rock hanging under it
    s = Scene(); common(s); r = rnd(9); s.mat_('land', .24, smooth=True); s.mat_('rock', .62); s.mat_('wall', .42); s.mat_('wall2', .28); s.mat_('tile', .44); s.mat_('tile2', .26); s.mat_('dome', .80, emit=.12); s.mat_('pave', .12); s.mat_('dwall', .16); s.mat_('dtile', .24); s.mat_('pale', .85); s.mat_('lit', .6, emit=1.4); s.mat_('hot', 1, emit=5.); s.mat_('dust', .5, smooth=True); n1, n2 = noise2(21, 6), noise2(22, 6)
    def R(a): b = a - math.radians(24); return (1 + .09 * n1(np.cos(a) * 1.6 + 3, np.sin(a) * 1.6) + .045 * n2(np.cos(a) * 6, np.sin(a) * 6)) / np.sqrt((np.cos(b) / 208) ** 2 + (np.sin(b) / 142) ** 2)
    T = np.linspace(0, 2 * np.pi, 361); s.mat_('grass', .22, smooth=True); s.mat_('jet', 1, emit=5.)
    kz = lambda z: np.interp(-np.asarray(z, float), [0, 10, 40, 80, 112, 132, 146, 152], [1, 1.0, .965, .915, .85, .74, .50, .02]); wr = lambda t, z: 1 + np.clip(-np.asarray(z, float) / 24 - .3, 0, 1) * (.055 * n2(np.cos(t) * 9 + z * .018, np.sin(t) * 9 - z * .012) + .05 * n1(np.cos(t) * 26, np.sin(t) * 26 + z * .05) + .03 * n2(np.cos(t) * 60, np.sin(t) * 60 + z * .09)); lv = [0, -6, -14, -24, -36, -48, -60, -72, -84, -96, -108, -118, -128, -137, -145, -152]; V, F = [], []   # its rock: broad as the city on it and nearly as sheer as a wall
    for j, z in enumerate(lv): w = R(T) * kz(z) * wr(T, z); V.append(np.c_[w * np.cos(T), w * np.sin(T), z + (9 * n2(np.cos(T) * 7 + 9, np.sin(T) * 7 + j) + 5 * n1(np.cos(T) * 22, np.sin(T) * 22 + j) if j > 3 else 0 * T)])
    n = len(T); [F.extend([(j * n + i, j * n + i + 1, (j + 1) * n + i + 1), (j * n + i, (j + 1) * n + i + 1, (j + 1) * n + i)]) for j in range(len(lv) - 1) for i in range(n - 1)]; s.m['rock'].add(np.vstack(V), F); E = sg.Polygon(V[0][:-1, :2]).buffer(0); s.poly('pave', E.buffer(-.5), -1, .3)
    def block(x, y, z, W_, D_, a, dark=False):   # houses round a yard
        k = ('dwall', 'dwall', 'dtile', 'dtile') if dark else ('wall', 'wall2', 'tile', 'tile2'); c = Rz(a)[:2, :2]
        for sd in range(4):
            L, o = (W_, D_) if sd % 2 == 0 else (D_, W_); t = -L / 2
            while t < L / 2 - 4: w = min(r.uniform(9, 17), L / 2 - t); m = np.array([(t + w / 2), -(o / 2 - 5.5)]) if sd % 2 == 0 else np.array([(o / 2 - 5.5), t + w / 2]); m = m * (1 if sd < 2 else -1); p = c @ m + (x, y); (r.random() < .93 and (dark or E.contains(sg.Point(*p).buffer(9)))) and gable(s, k[r.random() < .4], k[2 + (r.random() < .35)], *p, z, w - .3, 11, r.uniform(9, 17), r.uniform(3.5, 6), a + (0 if sd % 2 == 0 else 90)); t += w
    a = 38.; c = Rz(a)[:2, :2]; O = np.array(UV(8, -58)[:2]); hc = np.array(UV(-118, 62)[:2])
    hl = lambda x, y: 30 * np.exp(-((x - hc[0]) ** 2 + (y - hc[1]) ** 2) / 50 ** 2); import shapely; Ei = E.buffer(-3); gx, gy = np.meshgrid(np.linspace(-130, 130, 150) + hc[0], np.linspace(-130, 130, 150) + hc[1]); gi = shapely.contains_xy(Ei, gx, gy) & (hl(gx, gy) > 1.); gk = np.arange(22500).reshape(150, 150); ok = gi[:-1, :-1] & gi[1:, :-1] & gi[:-1, 1:] & gi[1:, 1:]; q0, q1, q2, q3 = gk[:-1, :-1][ok], gk[:-1, 1:][ok], gk[1:, 1:][ok], gk[1:, :-1][ok]; s.m['grass'].add(np.c_[gx.ravel(), gy.ravel(), hl(gx, gy).ravel() - .9], np.vstack([np.c_[q0, q1, q2], np.c_[q0, q2, q3]]))   # the wooded hill at its edge
    for _ in range(420): p = hc + r.normal(0, 44, 2); Ei.contains(sg.Point(*p)) and hl(*p) > 5 and tree(s, 'leaf2', *p, float(hl(*p)) - 1, r.uniform(3, 5.4), r.uniform(6, 11), r)
    for i in range(-6, 7):
        for j in range(-6, 7):
            p = c @ np.array([i * 58., j * 47.]) + O
            if i == 0 and j == 0: continue
            if E.contains(sg.Point(*p)) and hl(*p) < 6: block(*p, .3, 45, 34, a)
    # the church in its square
    M = lambda u, v: c @ np.array([u, v]) * 1.6 + O; k_ = 1.6; gable(s, 'pale', 'pale', *M(4, 0), .3, 36 * k_, 14 * k_, 13 * k_, 9 * k_, a); gable(s, 'pale', 'pale', *M(9, 0), .3, 14 * k_, 31 * k_, 12 * k_, 8 * k_, a + 90); x, y = M(-17, 0); s.box('pale', x, y, .3, 15, 15, 46, a); s.lathe('dome', [(9, 0), (6.4, 8), (7.4, 12), (5, 18), (1.6, 24), (.7, 40), (0, 46)], x, y, 46, 16, a); s.lathe('dome', [(7.4, 0), (7.4, 9), (8.4, 10), (6, 17), (.8, 22), (.4, 32), (0, 33)], *M(9, 0), 27, 24); s.lathe('lit', [(2.4, 0), (2.4, 7), (0, 8)], *(np.array([x, y]) + c @ np.array([0, -6.8])), 30, 8)
    for u, v in ((-30, -22), (4, -26), (34, 18), (-34, 14)): s.lamp(*M(u, v), 26, 11000)
    G = -400.   # what's left below: the hole, and the rest of the city round it
    rg = lambda x, y: 1 - np.abs(n1(x * .0045 + 3, y * .0045)) * 1.5 + .30 * n2(x * .02, y * .02)
    def mt(x, y): u, v = uv(x, y); return (np.clip((v - 620) / 420, 0, 1) * 260 + np.clip((-u - 520) / 340, 0, 1) * 170 + np.clip((u - 330) / 260, 0, 1) * 150) * np.clip(rg(x, y), 0, 1.4)   # the mountains it stood between
    H = lambda x, y: mt(x, y) + (lambda d, a: G + np.where(d < 1, -70 * (1 - np.clip(d, 0, 1) ** 2) - 8, 11 * np.exp(-((d - 1.05) / .10) ** 2)) + 5 * n2(x * .03, y * .03) * np.clip(1.6 - d, 0, 1) * 2)(np.hypot(x, y) / (R(np.arctan2(y, x)) * 1.10), 0); s.ground('land', H, -1500, 1100, -800, 2300, 800, 800)
    for i in range(-28, 24):
        for j in range(-16, 44):
            p = c @ np.array([i * 58., j * 47.]); d = np.hypot(*p); u, v = uv(*p)
            if d > R(np.array(math.atan2(p[1], p[0]))) * 1.10 + 44 and -860 < u < 480 and -330 < v < 1100 and float(mt(p[0], p[1])) < 7: block(*p, G + 1, 45, 34, a, True); (r.random() < .5) and s.m['hot'].add(I1[0] * 1.1 + (*(p + (24, 24)), G + 7), I1[1])
    for i in range(420):   # what's falling off it
        t = r.uniform(0, 6.283); k = r.uniform(.5, 1.0); d = R(np.array(t)) * k; z0 = -60 - (1 - k) * 160; f = r.random() ** 1.6 * 110; w = r.uniform(.8, 4.2) * (1.2 - f / 130); s.m['rock'].add(I1[0] * leaf(r, np.arctan2(I1[0][:, 1], I1[0][:, 0]), I1[0][:, 2])[:, None] * w + (d * math.cos(t), d * math.sin(t), z0 - f), I1[1])
    for u, h_, w_ in ((-128, -56, 9), (-24, -70, 11), (88, -54, 9.5), (34, -112, 8), (-88, -104, 6.5)):   # the engines burning in its face
        t = math.radians(24) - math.acos(min(1, u / 208)); rr = float(R(np.array(t)) * kz(h_) * wr(np.array(t), h_)); e = np.array([math.cos(t), math.sin(t)]); p = np.array([*(e * (rr + 1)), h_]); s.m['jet'].add(I2[0] * w_ * (1, 1, 1.12) * leaf(r, np.arctan2(I2[0][:, 1], I2[0][:, 0]), I2[0][:, 2])[:, None] + p, I2[1]); s.lamp(*(p + np.array([*e, -.5]) * 32), 15000)
    s.lamp(*UV(0, -40, G + 120), 90000)
    lit, hot, z = s.shoot((*O, 10), 2150, spp=24 if q else 160, key=4.4, sky=.40, pitch=27, scale=.5 if q else 1); v = grade(lit, hot, z, 1.25, .8, (2300, 1100), .03)
    def dust(u, v_, h): x = u * .9135 - v_ * .4067; y = u * .4067 + v_ * .9135; d = np.hypot(x, y) / R(np.arctan2(y, x)); return np.minimum(34 - 95 * np.abs(d - 1.12), 46 - (h - G) * .75)
    return ring(finish(smoke(s, v, z, dust, [(tuple(UV(0, -150, G + 60)), 160)], 5, 620., 26., 24., G + 120, G - 6, 8., .62, .06, .07, .10)))

@place
def ch5(q):
    # Hell's Kitchen at night, its streets the only light, and a ring on each of them
    s = Scene(); lat, lon = 40.7628, -73.9918; turn = 29 + 24 + 5; city(s, 'wide', lat, lon, turn, (), 1250, lit=1.25); s.mat_('street', .07); s.mat_('roof', .60); s.mat_('roof2', .40); s.mat_('sea', .05, spec=.10); s.mat_('hot', 1, emit=5.); r = rnd(4); s.m['sea'].quad((-9000, -9000, -2), (9000, -9000, -2), (9000, 9000, -2), (-9000, 9000, -2)); s.m['street'].quad(UV(-405, -1500, -1), UV(2500, -1500, -1), UV(2500, 2500, -1), UV(-515, 2500, -1)); s.mat_('pier', .20)
    a = 24 + 5.
    for v in np.arange(-330, 640, 62): u = -420 - .028 * v; w = r.choice([20, 26, 34]); L = r.uniform(120, 190); s.box('pier', *UV(u - L / 2, v)[:2], -2, L, w, 4, a); r.random() < .6 and s.box('roof2', *UV(u - L * .46, v)[:2], 2, L * .8, w * .8, 9, a)
    J = json.load(open(f'{DATA}/wide.json')); kx, c, w = 111320 * math.cos(math.radians(lat)), math.cos(math.radians(turn)), math.sin(math.radians(turn)); B = []
    for e in J:
        a_ = np.array(e['the_geom']['coordinates'][0][0]); X, Y = (a_[:, 0] - lon) * kx, (a_[:, 1] - lat) * 110950; math.hypot(X[0], Y[0]) < 1250 and B.append(sg.Polygon(np.c_[X * c - Y * w, X * w + Y * c]).buffer(0))
    from shapely.strtree import STRtree; T = STRtree(B)
    for i in range(60000):   # headlights, nose to tail up the avenues
        p = sg.Point(*UV(r.uniform(-400, 420), r.uniform(-420, 760))[:2]); d = p.distance(B[T.nearest(p)]); ((10.5 < d < 14 and r.random() < .8) or (5.5 < d < 7.6 and r.random() < .07)) and s.m['hot'].add(I1[0] * r.uniform(.6, 1.25) + (p.x, p.y, 1.5), I1[1])
    L = [(-268, 172), (214, 156), (-262, -34), (205, -58)]
    lit, hot, z = s.shoot((0, 0, 18), 2250, spp=24 if q else 160, key=5.0, sky=.34, scale=.5 if q else 1); im = finish(grade(lit, hot, z, 1.35, .6, (2500, 1300), .02)); k = W / im.shape[1]
    for u, v in L: x, y = s.px(UV(u, v, 18)); im = ring(im, r=22, at=(x * k, y * k))
    return ring(im)

def empire(s, k, x, y, a, f=1.):   # the Empire State Building, base to mast
    B = lambda w, d, z0, z1: s.prism(k, k + 'top', [tuple(Rz(a)[:2, :2] @ np.array([i * w / 2, j * d / 2]) * f + (x, y)) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z0 * f, z1 * f, uv=(3.6, 4.2))
    B(129, 57, 0, 25); B(104, 53, 25, 86); B(84, 50, 86, 108); B(64, 47, 108, 262); B(76, 34, 108, 236); B(55, 42, 262, 297); B(44, 35, 297, 320); s.lathe(k + 'top', [(11, 0), (9.6, 34), (10.4, 36), (8.4, 44), (5.4, 54), (2.2, 61), (1.7, 96), (.7, 122), (0, 123)], x, y, 320 * f, 20) if f == 1 else s.lathe(k + 'top', [(a_ * f, b * f) for a_, b in ((11, 0), (9.6, 34), (10.4, 36), (8.4, 44), (5.4, 54), (2.2, 61), (1.7, 96), (.7, 122), (0, 123))], x, y, 320 * f, 20)
def hang(s, o, M, t, pre='up_', pale=1.):   # another scene, turned by M and set into this one, its own materials with it
    M = np.asarray(M, float); fl = np.linalg.det(M) < 0
    for k, m in o.m.items():
        n = Mesh(); n.__dict__.update({a: list(b) for a, b in m.__dict__.items() if isinstance(b, list)}); n.v = [(np.asarray(v) @ M.T + np.asarray(t, float)).astype(np.float32) for v in m.v]; n.f = [np.asarray(f)[:, ::-1] for f in m.f] if fl else n.f; s.m[pre + k] = n; R, sp, tx = o.mat[k]; s.mat[pre + k] = (min(.95, R * pale) if R is not None else R, sp, None if tx is None else np.clip(tx * pale, 0, .95).astype(np.float32)); s.em[pre + k] = o.em[k]; k in o.sm and s.sm.add(pre + k)

@place
def incursion(q):
    # two Earths about to touch: a city, and right over it another, hanging the other way up, the same tower in both, tip to tip
    H = 560.; f = .61; turn = 29 + 24 - 15; E0 = UV(0, -330); wide = lambda u0, u1, v0, v1: sg.Polygon([UV(u0, v0)[:2], UV(u1, v0)[:2], UV(u1, v1)[:2], UV(u0, v1)[:2]]); clear = so.unary_union([wide(-4000, 4000, -4000, -400), wide(-74, 74, -4000, -255)]); Q = Rz(172); o = UV(0, -330)
    def one(seed, lat, lon, cl, at, a, lit):
        s = Scene(); city(s, 'midtown', lat, lon, turn, MET, 1700, lit=lit, clear=cl, seed=seed); R, E = windows(140 + seed, .30, .5, .07, .42, .30, .62, (.3, 1.)); s.mat_('es', tex=R, etex=E); s.mat_('estop', .72); empire(s, 'es', at[0], at[1], a, f); g = 14000; s.m['street'].quad((-g, -g, 0), (g, -g, 0), (g, g, 0), (-g, g, 0)); return s
    s = one(1, 40.7540, -73.9780, clear, E0, 24 - 15, 1.2); M = np.diag([1, 1, -1.]) @ Q; cl2 = sg.MultiPolygon([sg.Polygon([tuple(np.array([x - o[0], y - o[1]]) @ Q[:2, :2]) for x, y in p_.exterior.coords]) for p_ in getattr(clear, 'geoms', [clear])]).buffer(0)
    hang(s, one(5, 40.7515, -73.9800, cl2, (0, 0), 24 - 15 - 172 + 26, .55), M, (o[0], o[1], H), pale=2.3)
    for u, v in ((-90, -640), (330, -620), (-460, -640)): s.lamp(*UV(u, v, H * .5), 120000)
    lit, hot, z = s.shoot((*UV(0, -330)[:2], H / 2), 2960, spp=24 if q else 144, sun=(-.80, -.60, .0), key=4.6, sky=.22, pitch=0, scale=.5 if q else 1); g = grade(lit, hot, z, 1.3, .7, (2960, 900), .0); h, w = g.shape; X, Y = np.meshgrid(np.arange(w) / w * W, np.arange(h) / h * 450); far = np.where(z > 0, np.clip((z - 3030) / 1300, 0, 1) ** .8, 1).astype(np.float32); far = cv2.dilate(far, np.ones((3, 3) if q else (5, 5))); air = far * (np.exp(-((Y - 205) / 92) ** 2) * (.22 + .66 * np.exp(-((X - 800) / 330) ** 2)) + .30 * np.exp(-np.hypot(X - 800, (Y - 205) * 1.6) / 60)); return ring(finish(g * (1 - .5 * far) + np.clip(air, 0, .96) * (1 - g * .6)))

def plane(s, x, y, a, L=38., k='pale', tail='dull'):   # an airliner on its wheels, nose along a
    c = Rz(a); M = (c, np.array([x, y, 0.])); w = lambda P: np.array(P, float) @ c.T + M[1]; R = L * .053; z = R + 1.7; t = np.array([0, .012, .04, .09, .16, .66, .78, .88, .96, 1.]); rr = np.array([.05, .42, .72, .92, 1, 1, .86, .56, .26, .08]) * R; P = np.c_[L * (.5 - t), 0 * t, z + np.interp(t, [0, .1, .66, 1], [-.25 * R, 0, 0, .62 * R])]; s.tube(k, w(P), rr, 22)
    pl = lambda key, Q, z0, z1: s.poly(key, sa.translate(sa.rotate(sg.Polygon(Q), a, origin=(0, 0)), x, y), z0, z1)
    for g in (-1, 1): pl(k, [(L * .11, 0), (-L * .06, g * L * .47), (-L * .105, g * L * .47), (-L * .10, g * L * .15), (-L * .115, 0)], z - R * .42, z - R * .2); pl(k, [(-L * .375, 0), (-L * .45, g * L * .165), (-L * .49, g * L * .165), (-L * .47, 0)], z + R * .5, z + R * .62); e = np.array([(L * .125, g * L * .165, z - R * .95), (L * .02, g * L * .165, z - R * .95)]); s.tube(k, w(e), R * .46, 14); s.tube('dark', w([e[0] + (.03, 0, 0), e[0] + (.12, 0, 0)]), R * .36, 12); s.box('dark', *w((L * .0, g * L * .05, 0))[:2], 0, 1.2, .7, 1.7, a)
    s.side(tail, [(-L * .355, z + R * .9), (-L * .455, z + R * 3.9), (-L * .505, z + R * 3.9), (-L * .475, z + R * .8)], -.16, .16, M); s.box('dark', *w((L * .37, 0, 0))[:2], 0, .8, .5, 1.8, a)
    for g in (-1, 1): [s.box('dark', *w((u, g * R * .985, 0))[:2], z + R * .18, .42, .10, .5, a) for u in np.arange(-L * .28, L * .35, 1.05)]
    s.box('dark', *w((L * .468, 0, 0))[:2], z + R * .22, .8, R * .95, .5, a)
def runner(s, k, x, y, a, h=1.85, st=0.):   # someone running flat out along a
    c = Rz(a); w = lambda P: np.array(P, float) * h / 1.85 @ c.T + (x, y, 0); q = 1 if st < .5 else -1
    s.tube(k, w([(.0, 0, .92), (.16, 0, 1.2), (.30, 0, 1.46)]), [.17, .19, .21], 8); s.m[k].add(I1[0] * .135 * h / 1.85 + w((.42, 0, 1.70)), I1[1])
    s.tube(k, w([(0, .1, .92), (.42, .1 * q, .72), (.30, .1 * q, .22), (.44, .1 * q, .06)]), [.12, .10, .07, .06], 7); s.tube(k, w([(0, -.1, .92), (-.22, -.1 * q, .52), (-.66, -.1 * q, .50)]), [.12, .10, .06], 7)
    s.tube(k, w([(.28, .22, 1.42), (.06, .3, 1.16), (.36, .34, 1.02)]), [.08, .07, .05], 6); s.tube(k, w([(.28, -.22, 1.42), (.5, -.32, 1.18), (.78, -.26, 1.34)]), [.08, .07, .05], 6)

@place
def ch4(q):
    # the airport in Leipzig: an emptied apron, and the two sides running at each other across it
    s = Scene(); common(s); r = rnd(15); s.mat_('apron', .20); s.mat_('slab', .13); s.mat_('line', .46); s.mat_('burn', .05); s.mat_('pale', .80, spec=.25); s.mat_('dull', .42); s.mat_('dark', .05); s.mat_('man', .9, emit=2.6); s.mat_('truss', .72); R, E = windows(31, .55, .9, .10, .10, .12, .5, (.2, .8)); s.mat_('glass', tex=R, etex=E); s.mat_('hot', 1, emit=5.); A0 = 24.
    s.m['apron'].quad(UV(-400, -300), UV(400, -300), UV(400, 500), UV(-400, 500)); [s.box('slab', *UV(u, 0)[:2], 0, .22, 700, .02, A0) for u in np.arange(-230, 200, 7.5)]; [s.box('slab', *UV(0, v)[:2], 0, 700, .22, .02, A0) for v in np.arange(-150, 200, 7.5)]
    ln = lambda P, w=.42: s.poly('line', sg.LineString([UV(*p)[:2] for p in P]).buffer(w, cap_style=2), .02, .05); ln([(-200, -34), (-60, -34), (-30, -20), (120, -20)]); ln(bez((-60, -34), (-20, -34), (10, -60), (20, -110), n=16)); ln([(-200, 22), (130, 22)], .3); [ln([(u, 22), (u, 30)]) for u in (-128, -84, 6, 52)]
    # the hall behind it: one long wall of dark panels, and the yellow trusses that carry its roof standing the whole height in front
    s.mat_('panel', .12); s.mat_('panel2', .19); s.mat_('dots', 1, emit=1.5); s.mat_('truss', .95, emit=.42); u0, u1, V0 = -176, 104, 37.; um, L = (u0 + u1) / 2, u1 - u0; s.box('panel', *UV(um, V0 + 17)[:2], 0, L, 30, 19, A0); s.box('dull', *UV(um, V0 + 15)[:2], 19, L + 5, 37, 1.5, A0); s.box('pale', *UV(um, V0 - 3.6)[:2], 19, L + 5, .8, 1.9, A0); [s.box('panel2', *UV(u, V0 + 1.7)[:2], 0, .5, .5, 19, A0) for u in np.arange(u0, u1, 1.8)]; [s.box('dull', *UV(u, V0 + 16)[:2], 20.5, .5, 34, .5, A0) for u in np.arange(u0, u1, 9)]
    for z in (6.2, 9.0, 11.8, 14.6): [r.random() < .42 and s.box('dots', *UV(u, V0 + 1.3)[:2], z, .8, .2, .42, A0) for u in np.arange(u0 + 1, u1, 2.1)]
    for u in np.arange(u0, u1 - 1, 14): b, m = UV(u, V0 - 1.6, 4.4), UV(u + 7, V0 - 1.6, 18.4); s.tube('truss', [b, m], .62, 6); s.tube('truss', [m, UV(u + 14, V0 - 1.6, 4.4)], .62, 6)
    for u in np.arange(u0 + 28, u1, 56): s.box('pale', *UV(u, V0 - 2)[:2], 0, 1.7, 1.7, 19, A0)
    for z in (4.4, 18.4): s.tube('truss', [UV(u0, V0 - 1.6, z), UV(u1, V0 - 1.6, z)], .6, 6)
    for u in (-160, -138, -116, -62, -40, -18, 58, 80): plane(s, *UV(u, 25)[:2], A0 + 268 + r.uniform(-5, 5), 15, tail='pale')
    plane(s, *UV(46, 1)[:2], A0 + 196); plane(s, *UV(-88, -8)[:2], A0 - 62, 38); plane(s, *UV(-44, -40)[:2], A0 + 158, 17, tail='pale')
    # the two sides
    X = [(-9.2, 1.2), (-11.6, 4.6), (-12.4, -2.4), (-15.6, 2.0), (-15.4, -5.6), (-18.4, 6.6)]
    for i, (u, v) in enumerate(X): runner(s, 'man', *UV(u, v)[:2], A0 + r.uniform(-9, 9), 3.1, i % 2)
    for i, (u, v) in enumerate(X): runner(s, 'man', *UV(-u + .8, -v * .9 + .4)[:2], A0 + 180 + r.uniform(-9, 9), 3.1, (i + 1) % 2)
    for u, v, R_ in ((-34, 12, 5), (14, -26, 4), (-6, -40, 6), (44, -20, 4.4)):   # where something has already gone up
        P = [np.array(UV(u, v)[:2]) + R_ * (1 + .35 * math.sin(k * 2.1 + u) * math.cos(k * 1.3)) * cis(k * 10) for k in range(36)]; s.poly('burn', sg.Polygon(P).buffer(0), .03, .07); [s.m['dark'].add(I1[0] * r.uniform(.15, .7) + UV(u + r.normal(0, R_ * .8), v + r.normal(0, R_ * .8), .3), I1[1]) for _ in range(26)]
    x, y = UV(14, -26)[:2]; rig(s, x, y, 0, 64, 8, .8); [s.m['hot'].add(I1[0] * r.uniform(.2, .55) + (x + r.normal(0, 1.5), y + r.normal(0, 1.5), r.uniform(1, 3.4)), I1[1]) for _ in range(24)]; s.lamp(x, y, 6, 420)
    for u, v, a in ((4, 27, 0), (12, 26, 14), (-90, 27, 90), (38, 27, 10), (58, -34, 70), (-60, -20, 30), (-104, -26, 100), (-46, 5, 160)): car(s, *UV(u, v)[:2], 0, A0 + a, r, True, 1.1)
    for u in range(5): s.box('pale', *UV(20 + u * 3.7, 29)[:2], .5, 3, 1.7, 1.9, A0)
    lit, hot, z = s.shoot((0, 0, 1), 478, spp=24 if q else 160, sun=(-.78, -.30, .40), key=5.2, sky=.26, scale=.5 if q else 1); return end(s, lit, hot, z, 1.7, .8)

@place
def ch10(q):
    # the White House on the night of the red giant: the front broken open, the lawn torn up, the cherry trees still out
    s = Scene(); common(s); r = rnd(19); s.mat_('white', .90); s.mat_('white2', .72); s.mat_('dark', .06, spec=.1); s.mat_('lit', .6, emit=1.0); s.mat_('grass', .13, smooth=True); s.mat_('road', .34); s.mat_('slate', .40); s.mat_('blossom', .74); s.mat_('dirt', .06); s.mat_('water', .5, emit=.35); s.mat_('jet', .9, emit=.9); s.mat_('hot', 1, emit=5.); a = 24 + 13.; c = Rz(a)[:2, :2]; o = np.array(UV(-17, 7)[:2]); A = lambda x, y: tuple(c @ np.array([x, y], float) + o); n1 = noise2(31, 6)
    s.ground('grass', lambda x, y: -.5 + .5 * n1(x * .02, y * .02), -330, 330, -330, 420, 420, 420); B = lambda k, x, y, z, w, d, h: s.box(k, *A(x, y), z, w, d, h, a); G = lambda k, g, z0, z1: s.poly(k, sa.translate(sa.rotate(g, a, origin=(0, 0)), *o), z0, z1)
    # the house: eleven windows wide, the bow in the middle of its south side
    jag = sg.Polygon([(-30, -16), (-30, -1), (-24.5, .8), (-22.6, -2.4), (-20.4, -1.2), (-18.6, -5.4), (-15.4, -6.0), (-14.4, -9.4), (-11.8, -10.4), (-12.4, -16)]); s.mat_('inn', .36); hs = sg.box(-25.75, -13, 25.75, 13); G('white', hs, 0, 5.6); G('white', hs.difference(jag.buffer(-1.2)), 5.6, 11); G('white', hs.difference(jag), 11, 17.4); G('inn', hs.intersection(jag), 5.6, 5.9); G('inn', hs.intersection(jag).difference(jag.buffer(-2.6)), 11, 11.4); B('white2', 0, 0, 5.0, 52.3, 26.8, .5); G('white2', sg.box(-26.4, -13.7, 26.4, 13.7).difference(jag), 15.8, 16.6); bow = sg.Point(0, -11.2).buffer(8.6, 40); G('white', bow, 0, 17.4); G('white2', bow.buffer(.5), 15.8, 16.6)
    for x0, x1, y in ((-26, 26, -13), (-26, 26, 13)): B('white2', 0 if y > 0 else 7.5, y, 18.8, 52 if y > 0 else 37, .5, .3); [(y > 0 or x > -11) and B('white', x, y, 17.4, .35, .35, 1.5) for x in np.arange(-25.8, 26, 1.3)]
    for y in np.arange(-13, 13.1, 1.3): [(x > 0 or y > 1) and B('white', x, y, 17.4, .35, .35, 1.5) for x in (-25.8, 25.8)]
    B('slate', 0, 1, 17.4, 44, 17, 2.6); B('white', 0, 1, 19.6, 45, 18, .4); B('slate', 0, 1, 20, 30, 9, .8); [B('white', x, y, 17.4, 2.2, 5, 6.4) for x in (-17, 17) for y in (-5, 7)]
    W = [-23, -18.7, -14.4, -10.8, 10.8, 14.4, 18.7, 23]
    for x in W:
        for z, h in ((1.2, 3), (6.6, 4.4), (12.0, 3.0)): (x > -11 or z < 5) and B('lit' if r.random() < .55 else 'dark', x, -13.03, z, 1.5, .12, h); (x > -11 or z < 5) and (B('white', x, -13.2, z + h, 2.3, .5, .45), B('white2', x, -13.1, z - .4, 2.1, .4, .3))
    for x in (12.6, 16.5, 20.9, 25): B('white', x, -13.2, 5.4, .75, .5, 10.4)
    for t in (198, 226, 254, 286, 314, 342):
        for z, h in ((1.2, 3), (6.6, 4.6), (12.0, 3.0)): x, y = A(8.62 * math.cos(math.radians(t)), -11.2 + 8.62 * math.sin(math.radians(t))); s.box('lit' if z > 5 else 'dark', x, y, z, .14, 1.5, h, a + t)
    for t in (190, 212, 240, 270, 300, 328, 350): x, y = A(10.2 * math.cos(math.radians(t)), -11.2 + 10.2 * math.sin(math.radians(t))); s.tube('white', [(x, y, 5), (x, y, 15.8)], .52, 10)
    G('white', sg.Point(0, -11.2).buffer(10.9, 40), 4.6, 5.2); G('white', sg.Point(0, -11.2).buffer(10.9, 40).difference(sg.Point(0, -11.2).buffer(8, 40)), 11.2, 11.6)
    for g in (-1, 1): G('white', sg.LineString([(g * 6, -21), (g * 10.5, -21.5), (g * 12, -17), (g * 11, -14)]).buffer(1.3), 0, 3)
    # what hangs off either side
    for g in (-1, 1):
        B('white', g * 45, 3, 0, 40, 7, 5.0); B('slate', g * 45, 3, 5.0, 40.6, 7.6, .4); [B('white', g * x, -1.4, 0, .6, .6, 5) for x in range(28, 65, 4)]; [B('dark', g * (x + 2), -.6, .6, 2.2, .14, 3.4) for x in range(28, 62, 4)]
        B('white', g * 80, 2, 0, 30, 24, 8.6); B('white2', g * 80, 2, 8.6, 31, 25, .6); B('slate', g * 80, 2, 9.2, 25, 18, .7); [B('lit' if r.random() < .4 else 'dark', g * 80 + x, -10.05, z, 1.4, .12, 2.4) for x in np.arange(-12, 12.1, 3.4) for z in (1.4, 5.2)]
    # the south lawn: the drive round it, the pool and its jets
    path = lambda P, w: G('road', sg.LineString(P).buffer(w), -.3, .12); path(bez((-30, -26), (-64, -40), (-58, -104), (0, -118)) + bez((0, -118), (58, -104), (64, -40), (30, -26))[1:] + [(12, -24), (-12, -24), (-30, -26)], 2.7); P0 = sg.Point(0, -66); G('white2', P0.buffer(11.5, 48).difference(P0.buffer(10.4, 48)), -.3, .9); G('water', P0.buffer(10.4, 48), -.3, .4); x, y = A(0, -66); s.tube('jet', [(x, y, .4), (x, y, 9)], [.9, .25], 8)
    for t in range(0, 360, 30): u, v = 8 * cis(t); s.tube('jet', [(*A(u, -66 + v), .4), (*A(u * .8, -66 + v * .8), 2.4), (*A(u * .45, -66 + v * .45), .6)], [.22, .16, .3], 6)
    # what it did: the right of the front torn open to the light inside, and out across the grass
    hx, hy = -22., -10.   # the corner by the west colonnade, blown out from inside; and the round roof he went through
    for i in range(150): d = abs(r.normal(0, 5)); t = r.uniform(0, 360); e = cis(t) * d; w = r.uniform(.5, 2.4); x, y = A(hx + e[0] - 1, hy + e[1]); s.box('white2' if r.random() < .7 else 'inn', x, y, max(0, (6.2 if hx + e[0] > -25 and hy + e[1] > -13 else 0) + r.uniform(-.5, 2.2) - d * .1), w, w * r.uniform(.3, .8), w * r.uniform(.3, .9), r.uniform(0, 90))
    for i in range(60): t = r.uniform(0, 1); q_ = np.array([hx - 2 + r.normal(0, 3 + 9 * t), hy - 1 + r.normal(0, 3 + 8 * t), 10 + 26 * t]); w = r.uniform(.4, 1.9); s.box('white', *A(q_[0], q_[1]), q_[2], w, w * .6, w * .5, r.uniform(0, 90))
    for i in range(16): s.m['hot'].add(I1[0] * r.uniform(.3, .85) + (*A(hx + r.normal(0, 4), hy + 3 + r.normal(0, 2.4)), r.uniform(6, 13)), I1[1])
    s.lamp(*A(hx - 2, hy - 3), 13, 2600); s.lamp(*A(-20, -4), 10, 700); rj = r.uniform(.72, 1.05, 26); pit = sg.Polygon([(8.6 * rj[k] * math.cos(k * 6.283 / 26), -12.4 + 8.0 * rj[k] * math.sin(k * 6.283 / 26)) for k in range(26)]); G('white', sg.Point(0, -11.2).buffer(10.9, 40), 15.8, 17.4); G('dirt', pit, 17.4, 17.5)
    for t in range(150, 400, 5): x, y = 10.5 * math.cos(math.radians(t)), -11.2 + 10.5 * math.sin(math.radians(t)); (y < -12 and not 296 < t < 336) and (B('white', x, y, 17.4, .42, .42, 1.5), s.box('white2', *A(x, y), 18.8, .55, 1.1, .3, a + t))
    for i in range(80): t = r.uniform(0, 360); d = 8 * math.sqrt(r.random()); w = r.uniform(.6, 2.6); B_ = A(d * cis(t)[0], -12.2 + d * .92 * cis(t)[1]); s.box('inn' if r.random() < .6 else 'white2', *B_, 17.4, w, w * .22, r.uniform(.2, .7), r.uniform(0, 180))
    s.tube('white', [(*A(-9.6, -7.6), 19.6), (*A(10.4, -16.4), 19.0)], .34, 8); s.lathe('white', [(0, 0), (.7, .5), (0, 1.2)], *A(-9.9, -7.4), 19, 8)
    for u, v in ((9, -13), (8.2, -16), (-8, -8), (3, -19.4), (14, 2), (18, 5), (-6, 6), (-14, 5)): [s.m['hot'].add(I1[0] * r.uniform(.25, .7) * (1, 1, 1.7) + (*A(u + r.normal(0, .8), v + r.normal(0, .8)), (17.8 if v < 0 else 20.8) + r.uniform(0, 1.2)), I1[1]) for _ in range(5)]; s.lamp(*A(u, v), 24, 90)
    for i in range(170): d = abs(r.normal(0, 13)); x, y = A(hx - 2 + r.normal(0, 4 + d * .3), hy - 4 - d); w = r.uniform(.25, 1.5) * (1.4 - min(d, 30) / 30); s.box('white2' if r.random() < .7 else 'dirt', x, y, 0, w, w * .7, w * .8, r.uniform(0, 90))
    for u, v, R_ in ((-26, -26, 5), (-38, -46, 6), (15, -47, 5), (-18, -40, 5)): p = [(u + R_ * (1 + .3 * math.sin(k * 1.9 + u)) * math.cos(k * .1745), v + R_ * .8 * (1 + .3 * math.sin(k * 1.9 + u)) * math.sin(k * .1745)) for k in range(36)]; G('dirt', sg.Polygon(p).buffer(0), -.2, .16)
    busy = so.unary_union([sg.box(-104, -14, 104, 18), sg.box(-28, -26, 28, 16), P0.buffer(26), sg.LineString(bez((-30, -26), (-64, -40), (-58, -104), (0, -118)) + bez((0, -118), (58, -104), (64, -40), (30, -26))).buffer(6), sg.Polygon([(-30, -24), (30, -24), (48, -100), (-48, -100)])])
    for i in range(900):
        u, v = r.uniform(-210, 130), r.uniform(-150, 190); (busy.distance(sg.Point(u, v)) > 2) and r.random() < .75 and tree(s, 'leaf', *A(u, v), -.4, r.uniform(3, 5), r.uniform(9, 14), r)
    for u, v in [(-37, -17), (-44, -19), (-51, -17), (-59, -19), (-66, -17), (36, -20), (43, -22), (51, -20), (58, -22), (66, -20), (-52, -33), (44, -32), (56, -33), (-70, -30), (70, -31)]: tree(s, 'blossom', *A(u, v), 0, r.uniform(2.8, 3.8), r.uniform(6, 8), r)
    lit, hot, z = s.shoot((*A(hx + 1, hy), 11), 540, spp=24 if q else 170, key=4.6, sky=.30, scale=.5 if q else 1); v = grade(lit, hot, z, 1.5, .8, (700, 600), .02); bu, bv = uv(*A(hx - 1, hy + 3)); pu, pv = uv(*A(5, -12))
    def plume(u, v_, h): k = np.clip(h - 7, 0, 60); return np.maximum(np.minimum(4.0 + k * .24 - np.hypot(u - bu + k * .34, v_ - bv - k * .30), np.minimum((h - 6) * .8, (46 - h) * .3)), np.minimum(1.4 + k * .15 - np.hypot(u - pu + k * .45, v_ - pv - k * .3), np.minimum((h - 17) * .7, (40 - h) * .2)))
    return ring(finish(smoke(s, v, z, plume, [((*A(hx, hy + 1), 9), 9)], 3, 70., 2.6, 2.2, 50., 5., .8, .80, .10, .12, .55)))

@place
def spider(q):
    # the Queensboro Bridge at night, and the cable car of schoolchildren hanging off it
    s = Scene(); common(s); r = rnd(27); s.mat_('steel', .86, spec=.3); s.mat_('steel2', .56, spec=.3); s.mat_('deck', .22); s.mat_('stone', .62); s.mat_('sea', .10, spec=.10, smooth=True); s.mat_('land', .12, smooth=True); s.mat_('bulb', 1, emit=5.); s.mat_('cab', .9, emit=.35); s.mat_('win', 1, emit=2.6); s.mat_('rope', .8, emit=.25); R, E = windows(41, .34, .5, .06, .34, .4, .4, (.2, .9)); s.mat_('wall', tex=R, etex=E)
    sea(s, 0, .5, (-900, 700), (-500, 1500), 900); a = 24 - 9.; M = Rz(a); o = np.array([*UV(0, 26)[:2], 0]); V = lambda x, y, z: M @ np.array([x, y, z], float) + o; TX = 62.; D0, D1 = 38., 47.
    prof = lambda x: (lambda d: 13 + 43 * np.clip(1 - d / 118, 0, 1) ** 1.35 + 43 * np.clip((d - 118) / 118, 0, 1) ** 1.35 * (d < 240))(abs(x - TX)); xs = np.arange(TX - 13.1 * 36, TX + 13.1 * 26, 13.1)
    for y in (-11, 11):
        T = [V(x, y, D1 + prof(x)) for x in xs]; s.tube('steel', T, 1.3, 6); s.tube('steel', [V(x, y, D0) for x in xs], .9, 6); s.tube('steel', [V(x, y, D1) for x in xs], .8, 6)
        for i, x in enumerate(xs):
            s.tube('steel', [V(x, y, D0), V(x, y, D1 + prof(x))], .62, 5)
            if i + 1 < len(xs): x2 = xs[i + 1]; up = (x < TX); m = (x + x2) / 2; A_, B_ = (V(x, y, D1), V(x2, y, D1 + prof(x2))) if up else (V(x, y, D1 + prof(x)), V(x2, y, D1)); s.tube('steel2', [A_, B_], .5, 5); s.tube('steel2', [V(x, y, D0), V(x2, y, D1)], .4, 5); h = D1 + min(prof(x), prof(x2)) * .5; prof(x) > 24 and s.tube('steel2', [V(x, y, h), V(x2, y, h)], .4, 5)
        for x in np.arange(xs[0], xs[-1], 6.5): s.m['bulb'].add(I1[0] * .62 + V(x, y, D1 + prof(x) + 1.6), I1[1])
    for x in xs: prof(x) > 26 and s.tube('steel2', [V(x, -11, D1 + prof(x)), V(x, 11, D1 + prof(x))], .5, 5)
    for z in (D0, D1): s.box('deck', *V((xs[0] + xs[-1]) / 2, 0, 0)[:2], z - .6, xs[-1] - xs[0], 21, .9, a)
    for i in range(130): x = r.uniform(xs[0], xs[-1]); y = r.choice([-6.4, -2.6, 2.6, 6.4]); car(s, *V(x, y, 0)[:2], D1 + .3, a + (0 if y < 0 else 180), r, True)
    for y in (-11, 11):   # the tower over its stone pier
        for dx in (-3, 3): s.tube('steel', [V(TX + dx, y, D0), V(TX + dx * .8, y, D1 + 58)], 1.5, 6)
        s.lathe('steel', [(3.4, 0), (3.6, 1.4), (1.6, 3), (2.2, 6), (.8, 9), (.5, 17), (0, 20)], *V(TX, y, 0)[:2], D1 + 57, 12); s.m['bulb'].add(I1[0] * 1.5 + V(TX, y, D1 + 78), I1[1])
    for z in (D1 + 20, D1 + 38, D1 + 57): s.tube('steel', [V(TX, -11, z), V(TX, 11, z)], 1.1, 6)
    for z0, z1 in ((D1 + 6, D1 + 20), (D1 + 20, D1 + 38), (D1 + 38, D1 + 57)): s.tube('steel2', [V(TX, -11, z0), V(TX, 11, z1)], .7, 5); s.tube('steel2', [V(TX, 11, z0), V(TX, -11, z1)], .7, 5)
    M2 = (M, o); arch = [(TX - 12, 0), (TX - 12, D0 - 1), (TX + 12, D0 - 1), (TX + 12, 0)]; pier = sg.Polygon([(-15, -2), (-15, D0 - 1), (15, D0 - 1), (15, -2)]).difference(so.unary_union([sg.box(-7, -3, 7, 18), sg.Point(0, 18).buffer(7, 24)])); Q = M @ Rz(90); MM = (Q, V(TX, 0, 0)); s.poly
    for g in (-1, 1): s.box('stone', *V(TX, g * 11, 0)[:2], -2, 11, 8, D0 + 1, a); s.box('stone', *V(TX, g * 11, 0)[:2], D0 - 4, 12.6, 9.6, 1.6, a)
    s.box('stone', *V(TX, 0, 0)[:2], 26, 9.6, 15, D0 - 27, a); isl = sa.translate(sa.rotate(sa.scale(sg.Point(0, 0).buffer(1, 40), 40, 190), a + 8, origin=(0, 0)), *V(TX + 14, 40, 0)[:2]); s.poly('land', isl, -3, 1.6); s.poly('stone', isl.buffer(1.2).difference(isl), -3, 2.2)
    for i in range(46): p = V(TX + 14 + r.uniform(-28, 30), r.uniform(-120, 190), 0); isl.contains(sg.Point(*p[:2]).buffer(6)) and abs((np.linalg.inv(M) @ (p - o))[1]) > 20 and tree(s, 'leaf2', p[0], p[1], 1.4, r.uniform(3, 5), r.uniform(8, 12), r)
    for i in range(60): p = V(TX + 14 + r.uniform(-34, 38), r.uniform(-140, 210), 3); isl.contains(sg.Point(*p[:2])) and s.m['bulb'].add(I1[0] * .5 + p, I1[1])
    for i in range(130):   # the far bank
        u, v = r.uniform(-700, 420), r.uniform(330, 620); H = r.uniform(14, 60) * (1.8 if r.random() < .16 else 1); w, d = r.uniform(14, 30), r.uniform(14, 26); x, y = UV(u, v)[:2]; P = [(x + i_ * w / 2 * .97 - j_ * d / 2 * .26, y + i_ * w / 2 * .26 + j_ * d / 2 * .97) for i_, j_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; s.prism('wall', 'deck', P, 0, H, off=(i, i * 3))
    s.poly('land', sg.Polygon([UV(-900, 318)[:2], UV(700, 318)[:2], UV(700, 1500)[:2], UV(-900, 1500)[:2]]), -3, 2)
    bx, by = UV(-52, -92)[:2]; ba = 24 - 20; cb, wb = cis(ba); at = lambda u, v: (bx + u * cb - v * wb, by + u * wb + v * cb)   # the barge that comes under it
    s.poly('deck', sa.translate(sa.rotate(sg.Polygon([(-34, -8), (30, -8), (36, -5), (36, 5), (30, 8), (-34, 8)]), ba, origin=(0, 0)), bx, by), -1, 3); [s.box('stone', *at(u, v), 3, 9, 5.6, r.uniform(1.6, 3), ba) for u in range(-26, 26, 11) for v in (-3.4, 3.4)]; s.poly('stone', sa.translate(sa.rotate(sg.Polygon([(-60, -4.4), (-42, -4.4), (-37, 0), (-42, 4.4), (-60, 4.4)]), ba, origin=(0, 0)), bx, by), -1, 3.4); s.box('stone', *at(-50, 0), 3.4, 8, 5.6, 4, ba); s.box('win', *at(-49.8, 0), 7.4, 6, 5, 1.3, ba); s.box('stone', *at(-50, 0), 8.7, 6.6, 5.6, .6, ba); [s.m['bulb'].add(I1[0] * .7 + (*at(u, v), z), I1[1]) for u, v, z in ((34, 0, 5), (-34, 7, 5), (-34, -7, 5), (-52, 0, 13))]; s.lamp(*at(0, -12), 22, 900)
    # the cabin, on what's left of its cable
    cx, cy, cz = UV(0, 0, 40); top = V(TX - 2, -11, D1 + 56); K = 1.9; tl = 9
    for k, w, d, h, z in (('cab', 7.6, 4.6, 1.3, 0), ('win', 7.3, 4.3, 1.7, 1.3), ('cab', 7.8, 4.8, .7, 3.0)): s.box(k, cx, cy, cz - 6 + z * K, w * K, d * K, h * K, a + tl)
    for x in np.linspace(-3.7, 3.7, 6): c_, w_ = cis(a + tl); [s.box('cab', cx + (x * c_ - y * w_) * K, cy + (x * w_ + y * c_) * K, cz - 6 + 1.3 * K, .35, .35, 1.7 * K, a + tl) for y in (-2.25, 2.25)]
    hk = np.array([cx, cy, cz + 5.6]); [s.tube('cab', [hk, (cx + g * 2.6 * cis(a + tl)[0], cy + g * 2.6 * cis(a + tl)[1], cz - .6)], .3, 5) for g in (-1, 1)]; s.tube('rope', bez(hk, hk + (3, 2, 14), top - (22, 6, 22), top, n=24), .42, 6); s.tube('rope', bez(top, top + V(40, -6, 10) - o, top + V(120, -10, -4) - o, top + V(210, -12, -30) - o, n=24), .42, 6); s.lamp(cx, cy - 8, cz + 6, 900)
    lit, hot, z = s.shoot((cx, cy, cz - 1), 960, spp=24 if q else 160, key=3.6, sky=.20, scale=.5 if q else 1); return end(s, lit, hot, z, 1.6, .8, (1080, 700), .02)

@place
def fox(q):
    # the Golden Gate Bridge, pulled off its footings and set down on Alcatraz
    s = Scene(); common(s); r = rnd(33); s.mat_('steel', .66, spec=.3); s.mat_('steel2', .42); s.mat_('deck', .26); s.mat_('conc', .62); s.mat_('conc2', .36); s.mat_('sea', .11, spec=.12, smooth=True); s.mat_('land', .25, smooth=True); s.mat_('foam', .6, smooth=True); s.mat_('lit', .7, emit=1.7); s.mat_('hot', 1, emit=5.); s.mat_('dark', .06); sea(s, -1, 1.4, (-3200, 2200), (-1400, 5200), 1000, 4.); n1, n2 = noise2(71, 6), noise2(72, 6)
    I0 = np.array(UV(138, -26)[:2]); Ia = 24 - 9.; ci = Rz(-Ia)[:2, :2]
    def hill(x, y): u, v = ci @ np.stack([np.ravel(x) - I0[0], np.ravel(y) - I0[1]]); d = np.hypot(u / 262, v / 92) * (1 + .10 * n1(u * .012, v * .018) + .05 * n2(u * .05, v * .05)); h = 36 * np.clip((1 - d) / .16, -1, 1) - 8 + 9 * np.clip(1 - d * 1.7, 0, 1); h = np.where(d < .84, 24 + 10 * np.clip(1 - d * 1.5, 0, 1) + 1.6 * n2(u * .03, v * .03), h + 3 * n2(u * .09, v * .09)); return h.reshape(np.shape(x))
    s.ground('land', hill, I0[0] - 330, I0[0] + 330, I0[1] - 230, I0[1] + 230, 520, 400); L = lambda u, v: tuple(np.linalg.inv(ci) @ np.array([u, v], float) + I0); zz = lambda u, v: float(hill(np.array([[L(u, v)[0]]]), np.array([[L(u, v)[1]]]))[0, 0])
    B = lambda k, u, v, w, d, h, a=0, z=None: s.box(k, *L(u, v), (zz(u, v) if z is None else z) - 1, w, d, h + 1, Ia + a)
    B('conc', 28, 12, 156, 46, 17); B('conc2', 28, 12, 150, 40, 18); [B('conc', 28 + x, 12, 4, 47, 19.4) for x in np.arange(-74, 75, 12.4)]; B('conc', 28, 12, 150, 7, 21); [B('dark', 28 + x, -11.2, 6, .6, 11, z=zz(28, 12) + 3) for x in np.arange(-68, 72, 12.4)]; B('conc', -70, 6, 26, 40, 11); x, y = L(-88, -18); s.lathe('conc', [(4.2, 0), (3, 30), (4.4, 31), (4.4, 33), (2.4, 33), (2.2, 38), (0, 41)], x, y, zz(-88, -18), 14); s.m['hot'].add(I1[0] * 2.4 + (x, y, zz(-88, -18) + 36), I1[1])
    B('conc', 60, -48, 78, 17, 20); B('conc2', 60, -48, 80, 19, 1.2, z=zz(60, -48) + 20); [B('lit' if r.random() < .5 else 'dark', 60 + x, -56.8, 3, .5, 3.4, z=zz(60, -48) + z) for x in np.arange(-34, 36, 6) for z in (4, 9, 14)]; B('conc', 172, 4, 62, 22, 14); B('conc2', 178, -24, 30, 14, 9); B('conc', 136, 34, 40, 14, 12); x, y = L(206, 26); W0 = zz(206, 26); cn = lambda i, R_, z: (x + R_ * cis(45 + 90 * i + Ia)[0], y + R_ * cis(45 + 90 * i + Ia)[1], W0 + z)   # the water tower on its four legs
    for i in range(4): s.tube('conc', [cn(i, 11.5, -1), cn(i, 7.6, 27)], 1.0, 5); [s.tube('conc', [cn(i, 11.5 - 3.9 * z0 / 27, z0), cn(i + 1, 11.5 - 3.9 * z1 / 27, z1)], .55, 4) for z0, z1 in ((0, 9), (9, 0), (9, 18), (18, 9), (18, 27), (27, 18), (9, 9), (18, 18))]
    s.lathe('conc', [(0, 26), (9.4, 27), (9.4, 41), (10.4, 41.4), (5, 45.6), (0, 47.4)], x, y, W0, 24); s.lathe('conc2', [(9.7, 31), (9.7, 32)], x, y, W0, 24)
    for i in range(300): u, v = r.uniform(-225, 235), r.uniform(-74, 74); (.40 < math.hypot(u / 262, v / 92) < .80 and not (abs(u - 28) < 118 and -62 < v < 44) and not (130 < u < 215 and -34 < v < 46) and u > -150) and tree(s, 'leaf2', *L(u, v), zz(u, v), r.uniform(4, 7), r.uniform(9, 14), r)
    # the bridge: its near end down across the prison yard
    dr = np.r_[UV(-math.cos(math.radians(7)), math.sin(math.radians(7)))[:2]]; nn = np.array([-dr[1], dr[0]]); E = np.array(L(-132, 4)); ang = math.degrees(math.atan2(dr[1], dr[0])); T1, T2 = 255., 800.; DZ = 74.
    dz = lambda x: DZ - 34 * np.clip(1 - x / 150, 0, 1) ** 1.4; P = lambda x, y, z: np.array([*(E + dr * x + nn * y), z]); HT = 226.
    cab = lambda x: np.where(x < T1, dz(x) + 6 + (HT - DZ - 6) * (x / T1) ** 1.35, np.where(x < T2, 84 + (HT - 84) * ((x - (T1 + T2) / 2) / ((T2 - T1) / 2)) ** 2, DZ + 8 + (HT - DZ - 8) * np.clip(1 - (x - T2) / 255, 0, 1) ** 1.35)); X = np.arange(4, T2 + 250, 15.)
    for i in range(len(X) - 1):   # deck, its stiffening truss
        x0, x1 = X[i], X[i + 1]; s.m['deck'].quad(P(x0, -13.6, dz(x0)), P(x0, 13.6, dz(x0)), P(x1, 13.6, dz(x1)), P(x1, -13.6, dz(x1)))
        for y in (-13.6, 13.6): b = [P(x0, y, dz(x0)), P(x1, y, dz(x1)), P(x1, y, dz(x1) - 7.6), P(x0, y, dz(x0) - 7.6)]; [s.tube('steel', [b[j], b[(j + 1) % 4]], .95, 4) for j in (0, 1, 2)]; s.tube('steel', [b[0], b[2]] if i % 2 else [b[1], b[3]], .7, 4)
    for y in (-13.6, 13.6):
        xs = np.linspace(6, T2 + 250, 220); s.tube('steel', np.array([P(x, y, float(cab(x))) for x in xs]), 1.7, 7); [s.tube('steel', [P(x, y, float(dz(x))), P(x, y, float(cab(x)))], .42, 4, cap=False) for x in X if abs(x - T1) > 9 and abs(x - T2) > 9 and cab(x) - dz(x) > 5]
    for t in (T1, T2):
        for y in (-13.6, 13.6):
            for z0, z1, w in ((0, 74, 10.4), (74, 118, 9.2), (118, 158, 8.0), (158, 194, 6.8), (194, 227, 5.6)): s.box('steel', *P(t, y, 0)[:2], z0, w * 1.25, w * .82, z1 - z0, ang)
            s.lathe('hot', [(1.6, 0), (1.6, 3), (0, 3.4)], *P(t, y, 0)[:2], 227, 8)
        for z, h in ((112, 9), (152, 8), (188, 7), (220, 6)): s.box('steel', *P(t, 0, 0)[:2], z, 6.4, 27, h, ang)
        for z0, z1 in ((8, 38), (38, 66)): s.tube('steel', [P(t, -13, z0), P(t, 13, z1)], 1.5, 5); s.tube('steel', [P(t, 13, z0), P(t, -13, z1)], 1.5, 5)
        s.lathe('conc2', [(34, -4), (34, 6), (30, 9), (0, 9)], *P(t, 0, 0)[:2], 0, 30); s.lathe('foam', [(47, -1.6), (36, 1.6), (33, 1)], *P(t, 0, 0)[:2], 0, 40)
    for i in range(150): x = r.uniform(30, T2 + 240); y = r.choice([-9, -5, 5, 9]); p = P(x, y, float(dz(x)) + .8); s.box('conc', *p, 6.4, 2.8, 2.2, ang + r.normal(0, 14)); r.random() < .6 and s.m['hot'].add(I1[0] * 1.1 + p + (0, 0, 2), I1[1])
    for i in range(240): d = abs(r.normal(0, 26)); t = r.uniform(0, 6.283); x, y = E + dr * 4 + d * np.array([math.cos(t), math.sin(t)]); w = r.uniform(1, 6.5) * max(.3, 1.2 - d / 60); s.box('conc' if r.random() < .5 else 'steel', x, y, float(hill(np.array([[x]]), np.array([[y]]))[0, 0]) - 1, w, w * .6, w * .7, r.uniform(0, 90))
    for i in range(9): x, y = E + dr * r.uniform(-14, 20) + nn * r.uniform(-24, 24); s.m['hot'].add(I1[0] * r.uniform(1, 2.2) + (x, y, float(hill(np.array([[x]]), np.array([[y]]))[0, 0]) + 3), I1[1]); s.lamp(x, y, 48, 3200)
    lit, hot, z = s.shoot((*(E + dr * 6), 40), 2750, spp=24 if q else 160, key=4.8, sky=.30, scale=.5 if q else 1); return end(s, lit, hot, z, 1.7, .8, (3100, 2600), .04)

@place
def ch2(q):
    # Xandar: every ship the Nova Corps has, locked into one net round the Dark Aster, over the city
    s = Scene(); common(s); r = rnd(43); s.mat_('land', .10, smooth=True); s.mat_('shell', .62, spec=.2, smooth=True); s.mat_('white', .5); s.mat_('plaza', .30); s.mat_('pool', .04, spec=.10); s.mat_('green', .15); s.mat_('glass', .55, emit=.35, spec=.4, smooth=True); s.mat_('dark', .60, spec=.25); s.mat_('dark2', .84, spec=.25); s.mat_('slit', 1, emit=1.9); s.mat_('net', 1, emit=.62); s.mat_('nova', 1, emit=1.7); s.mat_('lit', .6, emit=1.1); n1 = noise2(3, 6); Z = -430.
    s.ground('land', lambda x, y: Z + 3 * n1(x * .01, y * .01), -1500, 1300, -1100, 2000, 300, 300); circ = lambda u, v, R0, R1, k, z0, z1: s.poly(k, sg.Point(*UV(u, v)[:2]).buffer(R0, 48).difference(sg.Point(*UV(u, v)[:2]).buffer(R1, 48)) if R1 else sg.Point(*UV(u, v)[:2]).buffer(R0, 48), Z + z0, Z + z1); hubs = []; leafs = ((-412, 500, 1.15),); river = sg.LineString(bez((-900, 300), (-420, 420), (-240, 260), (20, 350), n=24) + bez((20, 350), (210, 420), (300, 640), (700, 560), n=24)[1:]).buffer(34, 12); lake = sg.Polygon([(-1400, 980), (-500, 900), (-60, 1010), (400, 930), (1300, 1040), (1300, 2000), (-1400, 2000)]).buffer(-40).buffer(40); wet = river.union(lake); [s.poly('pool', sg.Polygon([UV(*q_)[:2] for q_ in g.exterior.coords]), Z + 3, Z + 4.2) for g in (river, lake)]; [s.poly('white', sg.Polygon([UV(*q_)[:2] for q_ in river.buffer(3).exterior.coords]).difference(sg.Polygon([UV(*q_)[:2] for q_ in river.exterior.coords])), Z, Z + 7)]
    for u, v, k in leafs:   # the round terraces with the glass leaf standing in the middle, two white ribs winding up it
        x, y = UV(u, v)[:2]; s.lathe('plaza', [(74 * k, 0), (74 * k, 8), (62 * k, 9), (62 * k, 16), (49 * k, 17), (49 * k, 25), (36 * k, 26), (36 * k, 33), (0, 34)], x, y, Z, 48); [s.lathe('white', [(R_ * k, h_), (R_ * k, h_ + 2.6), (R_ * k - 4, h_ + 2.6)], x, y, Z, 48) for R_, h_ in ((74.6, 7), (62.6, 15), (49.6, 24), (36.6, 32))]; s.lathe('glass', [(9 * k, 0), (17 * k, 22 * k), (19 * k, 46 * k), (15 * k, 74 * k), (7 * k, 100 * k), (0, 116 * k)], x, y, Z + 32, 20); [s.tube('shell', [(x + (21 - 17 * m) * k * math.cos(m * 3.4 + o), y + (21 - 17 * m) * k * math.sin(m * 3.4 + o), Z + 32 + 134 * k * m) for m in np.linspace(0, 1, 18)], np.linspace(3.4, .9, 18) * k, 7) for o in (0, 3.14)]; hubs.append((u, v, 78 * k))
    for i in range(2600):   # round squares with pools, white shells, thin towers, gardens between them
        u, v = r.uniform(-860, 560), r.uniform(-560, 1300); R0 = r.uniform(26, 74)
        if any(math.hypot(u - a, v - b) < R0 + c + 12 for a, b, c in hubs) or wet.distance(sg.Point(u, v)) < R0 + 6: continue
        hubs.append((u, v, R0)); t = r.random(); circ(u, v, R0, R0 * .84, 'plaza', 0, 5)
        if t < .34: circ(u, v, R0 * .5, 0, 'pool', 0, 5.5); circ(u, v, R0 * .58, R0 * .5, 'white', 0, 7); [s.lathe('shell', [(6, 0), (5, 30), (3.4, 48), (0, 58)], *UV(*(np.array([u, v]) + R0 * .72 * cis(k * 60 + i)))[:2], Z, 14) for k in range(6)]
        elif t < .62: s.lathe('shell', [(R0 * .74 * math.cos(k), R0 * .40 * math.sin(k)) for k in np.linspace(0, 1.57, 12)], *UV(u, v)[:2], Z + 4, 40); [s.tube('white', [(*(UV(u, v)[:2] + R0 * .76 * cis(k * 24) * math.cos(m)), Z + 4 + R0 * .42 * math.sin(m)) for m in np.linspace(0, 1.4, 8)], 1.1, 5) for k in range(15)]
        else:
            for k in range(int(r.integers(3, 6))): x, y = UV(*(np.array([u, v]) + r.uniform(0, R0 * .55) * cis(r.uniform(0, 360))))[:2]; h = r.uniform(50, 190); w = r.uniform(7, 14); s.lathe('shell', [(w, 0), (w * .8, h * .5), (w * .92, h * .8), (w * .5, h * .95), (0, h)], x, y, Z, 18); s.lathe('lit', [(w * .95, h * .81), (w * .95, h * .83)], x, y, Z, 18)
    HB = np.array(hubs)
    for i in range(5200):   # and all of it green between
        u, v = r.uniform(-820, 520), r.uniform(-300, 1100); (np.hypot(HB[:, 0] - u, HB[:, 1] - v) - HB[:, 2]).min() > 4 and wet.distance(sg.Point(u, v)) > 5 and s.m['green'].add(I1[0] * (r.uniform(5, 12), r.uniform(5, 12), r.uniform(5, 10)) + (*UV(u, v)[:2], Z + 4), I1[1])
    for i in range(900): u, v = r.uniform(-700, 460), r.uniform(-450, 900); x, y = UV(u, v)[:2]; s.m['lit'].add(I1[0] * r.uniform(.8, 1.7) + (x, y, Z + 9), I1[1])
    # the ship: one long bar bent like a bow both ways, sixty great plates standing side by side, its bridge on one edge and two prongs off the other
    A = Rz(24 - 9); bx = lambda k, x, y, z, w, d, h, t=0: s.box(k, *(A @ np.array([x, y, 0.]))[:2], z, w, d, h, 24 - 9 + t); mid = lambda x: 15 * math.sin(math.pi * x / 208); N_ = 62
    for i in range(N_):
        x = -190 + 380 * i / (N_ - 1); f = abs(x) / 205; d = 50 + 13 * f ** 1.5 + (5 if i % 2 else 0) + r.uniform(-1.5, 1.5); h = 24 - 5 * f + (3.4 if i % 2 else 0); t = math.degrees(math.atan2(mid(x + 1) - mid(x - 1), 2)); zc = 5 * math.sin(math.pi * x / 205 + .6); bx('dark2' if i % 2 else 'dark', x, mid(x), zc - h / 2, 4.3, d, h, t); bx('dark', x, mid(x), zc - h / 2 - 5, 6.5, d * .62, h + 9.4, t)
        i % 3 == 0 and bx('dark2', x, mid(x) + r.uniform(-8, 8), zc + h / 2 + 4, 4, r.uniform(8, 20), 2.6, t)
    y0 = 30.; bx('dark2', 14, y0, 4, 34, 15, 15); bx('dark', 14, y0 + 2, 19, 22, 11, 8); bx('dark2', 14, y0 + 2, 27, 11, 7, 7); bx('slit', 14, y0 - 3.7, 21.4, 17, .6, 2.6); [bx('dark2', 14 + e, y0 + 4, 27, 1.4, 1.4, 20) for e in (-7, 7)]
    for e, L in ((-13, 30), (-1, 38), (10, 27)): bx('dark2', e, -28 - L / 2, -9, 8, L, 11, 4); bx('slit', e, -28.4 - L, -5, 4, .6, 3)
    for i in range(26): x = r.uniform(-184, 184); bx('slit', x, mid(x) - 28 - 6 * abs(x) / 205, r.uniform(-7, 5), 1.6, .8, 2.2)
    # the net: a gold star at every knot, light from each to the next
    V, F = ico(2) if len(ico(2)[0]) > 100 else ico(3); R3 = np.array([232., 146., 118.]); V = V @ Rz(11).T; Pn = (V * R3) @ A.T + (0, 0, 18.); ed = {tuple(sorted((f[i], f[(i + 1) % 3]))) for f in F for i in range(3)}
    up = V[:, 2] > .10
    for i, j in ed: (up[i] or up[j]) or s.tube('net', [Pn[i], Pn[j]], .55, 5, cap=False)
    star = np.array([(math.cos(k * math.pi / 8) * (12.5 if k % 4 == 0 else 7.6 if k % 2 == 0 else 2.6), math.sin(k * math.pi / 8) * (15.5 if k % 8 == 4 else 12.5 if k % 4 == 0 else 7.6 if k % 2 == 0 else 2.6), 0) for k in range(16)] + [(0, 0, 2.6), (0, 0, -2.6)])
    for v, p_ in zip(V, Pn):
        if v[2] > .10: continue
        n = (v / R3) @ A.T; n /= np.linalg.norm(n); t = np.cross(n, [.2, .1, 1.]); t /= np.linalg.norm(t); B_ = np.stack([t, np.cross(n, t), n], 1); s.m['nova'].add(star @ B_.T + p_, [(k, (k + 1) % 16, 16) for k in range(16)] + [((k + 1) % 16, k, 17) for k in range(16)])
    s.lamp(-60, -120, 210, 60000)
    lit, hot, z = s.shoot((0, 0, 0), 1700, spp=24 if q else 160, key=4.0, sky=.30, scale=.5 if q else 1); return end(s, lit, hot, z, 1.25, .75, (2350, 900), .03)

@place
def ch6(q):
    # Titan: the great seven-armed wheel standing in its own rubble, and what's left of everything else
    s = Scene(); common(s); r = rnd(51); s.mat_('land', .20); s.mat_('slab', .30); s.mat_('ruin', .82, spec=.3); s.mat_('ruin2', .52, spec=.3); s.mat_('girder', .40); s.mat_('dark', .06); s.mat_('hot', 1, emit=5.); s.mat_('gleam', .9, emit=.8); n1, n2, n3 = noise2(81, 6), noise2(82, 6), noise2(83, 7)
    rid = lambda x, y: 1 - np.abs(n2(x, y)) * 1.7
    def land(x, y): d = np.hypot(x, y); u, v = uv(x, y); k = np.clip((d - 90) / 170, 0, 1); far = np.clip((v - 210) / 340, 0, 1); return k * (20 * np.clip(rid(x * .0085, y * .0085), -.4, 1) ** 3 + 9 * np.clip(rid(x * .023 + 4, y * .023), -.4, 1) ** 2) + far * 110 * np.clip(.3 + rid(x * .004 + 2, y * .004), 0, 1.3) + 2.2 * n3(x * .06, y * .06) + .8 * n1(x * .3, y * .3)
    s.ground('land', land, -900, 760, -560, 1300, 1000, 1000); g = lambda x, y: float(land(np.array([x]), np.array([y]))[0])
    a = 24 - 14.; tl = math.radians(20); T = np.array([[1, 0, 0], [0, math.cos(tl), math.sin(tl)], [0, -math.sin(tl), math.cos(tl)]]); Zc = 58.; M = (Rz(a) @ T, np.array([0, 0, Zc])); at = lambda x, y, z: M[0] @ np.array([x, y, z], float) + M[1]
    for i in range(7):   # each arm: narrow at the hub, broad further out, split at the end into two prongs
        th = math.radians(270 + 4 + i * 360 / 7); e, f = np.array([math.cos(th), math.sin(th)]), np.array([-math.sin(th), math.cos(th)]); L = (93, 90, 87, 92, 96, 91, 89)[i]; j = r.uniform(-1, 1, 8); P = lambda l, o: tuple(e * l + f * o); E = [(20, 10.2), (30, 10.8), (48, 11.6), (64, 11.8), (78, 11.4), (L - 5 + j[0] * 3, 10.2)]
        side_ = lambda sg_: [P(l, sg_ * w) for l, w in E]; tip = [P(L + 2 * j[1], -8.2), P(L + 1 + j[2], -3.0), P(L - 9 + j[3] * 2, -1.8), P(L - 15 + j[4] * 2, .2), P(L - 8 + j[5] * 2, 2.0), P(L + 4 + j[6], 3.4), P(L + 1 + j[7] * 2, 8.4)]
        s.side('ruin', side_(-1) + tip + side_(1)[::-1], -5.4, 5.4, M)
        for l in np.arange(25, L - 17, 4.6):   # its plating, no two alike
            w = np.interp(l, [k_ for k_, _ in E], [w_ for _, w_ in E]); t = r.uniform(.3, 1.8); c = r.uniform(.9, 1.06); k = 'ruin' if r.random() < .62 else 'ruin2'; g_ = r.uniform(2.9, 4.1); s.side(k, [P(l, -w * c), P(l + g_, -w * c), P(l + g_, -w * .22), P(l, -w * .22)], -5.4 - t, 5.4 + t, M); s.side(k, [P(l, w * .22), P(l + g_, w * .22), P(l + g_, w * c), P(l, w * c)], -5.4 - t * .8, 5.4 + t, M)
        s.side('ruin2', [P(24, -2.0), P(L - 17, -2.4), P(L - 17, 2.4), P(24, 2.0)], -6.6, 6.6, M); [s.side('gleam', [P(l, o - 1.1), P(l + 2.6, o - 1.1), P(l + 2.6, o + 1.1), P(l, o + 1.1)], -7.7, -7.4, M) for l, o in zip(r.uniform(30, L - 20, 3), r.uniform(-7, 7, 3))]
    A_ = np.linspace(0, 2 * np.pi, 57); an = lambda k, R0, R1, y0, y1, st=1, w=1: [s.side(k, [(R0 * math.cos(b), R0 * math.sin(b)), (R0 * math.cos(b2), R0 * math.sin(b2)), (R1 * math.cos(b2), R1 * math.sin(b2)), (R1 * math.cos(b), R1 * math.sin(b))], y0, y1, M) for b, b2 in ((A_[i_], A_[i_] + (A_[1] - A_[0]) * w) for i_ in range(0, 56, st))]
    an('ruin', 25.5, 20.5, -9.5, 9.5); an('ruin2', 26.4, 24.6, -10.6, 10.6, 2, .8); an('ruin', 20.5, 16.6, -7.4, 7.4); an('ruin2', 20.2, 17.2, -8.2, 8.2, 2, .6); an('dark', 16.6, 13.6, -4.5, 4.5); an('ruin', 14.2, 12.6, -5.6, 5.6)   # the hub: ring inside ring, ribbed, open in the middle
    for t in (20, 78, 141, 197, 262, 318): c, w = cis(t); s.side('ruin2', [(12.8 * c - 3.2 * w, 12.8 * w + 3.2 * c), (12.8 * c + 3.2 * w, 12.8 * w - 3.2 * c), (r.uniform(2, 6) * c, r.uniform(2, 6) * w)], -2, 2, M)
    s.side('gleam', [(12.4 * math.cos(b), 12.4 * math.sin(b)) for b in A_[:-1]], 4., 4.4, M)
    # a second one, smaller and further off, and all that fell between them
    def slabs(n, u0, u1, v0, v1, w0, w1):
        for _ in range(n): u, v = r.uniform(u0, u1), r.uniform(v0, v1); x, y = UV(u, v)[:2]; w = r.uniform(w0, w1); t = Rz(r.uniform(0, 180)) @ np.array([[1, 0, 0], [0, math.cos(b_ := r.normal(0, .32)), -math.sin(b_)], [0, math.sin(b_), math.cos(b_)]]) @ np.array([[math.cos(c_ := r.normal(0, .26)), 0, -math.sin(c_)], [0, 1, 0], [math.sin(c_), 0, math.cos(c_)]]); s.side('slab' if r.random() < .7 else 'ruin2', [(-w, -w * .1), (w, -w * .1), (w * .8, w * .1), (-w * .9, w * .1)], -w * r.uniform(.3, .8), w * r.uniform(.3, .8), (t, np.array([x, y, g(x, y) + w * .06])))
    slabs(330, -430, 240, -210, 230, 2., 8.); slabs(60, -90, 90, -60, 50, 3, 10)
    for i in range(40): u, v = r.uniform(-400, 230), r.uniform(-170, 200); p = np.array([*UV(u, v)[:2], 0]); p[2] = g(*p[:2]) - 2; e = r.normal(0, 1, 3); e[2] = abs(e[2]) * .6; e /= np.linalg.norm(e); (math.hypot(u, v) > 60) and lattice(s, 'girder', p, p + e * r.uniform(14, 40), r.uniform(2.6, 5), .45)
    def arch(u, v, R, t0, t1, turn_, lean, w, k='ruin2'):   # part of something round, ribbed like the hub
        x, y = UV(u, v)[:2]; c_ = math.radians(lean); MM = (Rz(turn_) @ np.array([[1, 0, 0], [0, math.cos(c_), math.sin(c_)], [0, -math.sin(c_), math.cos(c_)]]), np.array([x, y, g(x, y) - R * .10])); t = np.radians(np.arange(t0, t1, 5.))
        for i, b in enumerate(t[:-1]): b2 = t[i + 1]; R1 = R - w; s.side(k, [(R * math.cos(b), R * math.sin(b)), (R * math.cos(b2), R * math.sin(b2)), (R1 * math.cos(b2), R1 * math.sin(b2)), (R1 * math.cos(b), R1 * math.sin(b))], -w * .6, w * .6, MM); i % 2 == 0 and s.side('ruin', [(R * 1.03 * math.cos(b), R * 1.03 * math.sin(b)), (R * 1.03 * math.cos(b + .05), R * 1.03 * math.sin(b + .05)), (R1 * math.cos(b + .05), R1 * math.sin(b + .05)), (R1 * math.cos(b), R1 * math.sin(b))], -w * .8, w * .8, MM)
    arch(156, 34, 46, 0, 128, 40, 16, 9); arch(-262, -6, 30, 0, 110, 60, 8, 6)
    for u, v, t, L, R in ((-120, -22, 24 + 22, 54, 8), (128, -78, 24 - 34, 44, 7), (-214, -96, 24 + 50, 40, 6)):   # giant columns lying where they fell
        c = np.array([*UV(u, v)[:2], 0]); c[2] = g(*c[:2]) + R * .5; e = np.array([*cis(t), .06]); [s.tube('ruin' if m % 2 else 'ruin2', [c + e * L * (m / 9 - .5), c + e * L * ((m + .82) / 9 - .5)], R * (1.12 if m % 3 == 0 else .94), 18) for m in range(9)]
    with moved(s, Rz(a + 16) * .32, tuple(np.array([*UV(-196, 78)[:2], 0]) + (0, 0, g(*UV(-196, 78)[:2]) + 19))):
        an2 = M; M = (T, np.zeros(3))
        for i in range(7): th = math.radians(262 + i * 360 / 7); e, f = np.array([math.cos(th), math.sin(th)]), np.array([-math.sin(th), math.cos(th)]); P = lambda l, o: tuple(e * l + f * o); s.side('ruin2', [P(18, -6), P(60, -11), P(98, -8), P(86, 0), P(100, 7), P(60, 11), P(18, 6)], -5, 5, M)
        [s.side('ruin2', [(26 * math.cos(b), 26 * math.sin(b)), (26 * math.cos(b2), 26 * math.sin(b2)), (14 * math.cos(b2), 14 * math.sin(b2)), (14 * math.cos(b), 14 * math.sin(b))], -9, 9, M) for b, b2 in zip(A_[:-1], A_[1:])]; M = an2
    for i in range(24): t = r.uniform(200, 340); d = r.uniform(36, 90); x, y = UV(*(d * cis(t)))[:2]; s.m['hot'].add(I1[0] * r.uniform(.4, 1.0) + (x, y, g(x, y) + 1), I1[1])
    s.lamp(*UV(-40, -90, 40), 2600)
    lit, hot, z = s.shoot((0, 0, Zc), 1130, spp=24 if q else 160, sun=(-.60, -.70, .40), key=5.6, sky=.26, scale=.5 if q else 1); return end(s, lit, hot, z, 1.25, .8, (1290, 520), .06)

@place
def ch7(q):
    # the TVA from a long way off: a city with no ground under it and no sky, saucers on spindles, decks and gantries, going on for ever
    s = Scene(); r = rnd(61); R, E = windows(91, .5, .30, .08, .12, .5, .5, (.3, 1.)); s.mat_('wall', tex=R, etex=E); s.mat_('gold', .84, spec=.3); s.mat_('gold2', .52, spec=.3); s.mat_('deck', .30); s.mat_('deck2', .17); s.mat_('bar', .40); s.mat_('band', 1, emit=2.6); s.mat_('band2', .9, emit=1.0); s.mat_('hot', 1, emit=5.); s.mat_('under', .05); s.m['under'].quad((-14000, -14000, -520), (14000, -14000, -520), (14000, 14000, -520), (-14000, 14000, -520)); A = lambda x, y: (Rz(24 - 13.) @ np.array([x, y, 0.]))[:2]
    def spire(x, y, z, k, lo=-520., hi=260., n=32, big=False):   # the spindle, the vase it swells into, two decks of windows, the dome, and the mast going on up
        P = lambda key, prof: s.lathe(key, [(a * k, b * k) for a, b in prof], x, y, z, n)
        P('gold2', [(4.4, (lo - z) / k), (4.4, -46), (5.8, -45), (5.8, -40), (4.0, -39)]); P('gold', [(4.0, -39), (4.6, -30), (8, -22), (14, -16), (20, -12.6)]); P('band', [(20, -12.6), (20.6, -9.4)]); P('gold', [(20.6, -9.4), (25, -8.4), (30, -6.2), (31.4, -4.6), (31.4, -3.6), (26, -2.8)]); P('gold2' if big else 'band', [(26, -2.8), (26.4, 1.2)]); P('gold', [(26.4, 1.2), (31, 1.9), (31, 3.0), (24, 5.6), (18.6, 7.4)]); P('gold2' if big else 'band2', [(18.6, 7.4), (18.2, 9.6)]); P('gold', [(18.2, 9.6), (19.4, 10.2), (15, 13), (9, 15.6), (6.2, 18), (5.2, 24), (4.2, 32), (3.4, 40)]); P('gold2', [(3.4, 40), (3.4, 74), (4.8, 75), (4.8, 80), (3.4, 81), (3.4, hi / k), (0, hi / k)])
        if big: [s.box('band', x + 26.3 * k * c, y + 26.3 * k * w, z - 2.4 * k, 1., 3.2 * k, 3.2 * k, t) for t, (c, w) in ((t, cis(t)) for t in range(0, 360, 9))]; [s.box('band', x + 18.5 * k * c, y + 18.5 * k * w, z + 7.6 * k, 1., 1.6 * k, 1.7 * k, t) for t, (c, w) in ((t, cis(t)) for t in range(0, 360, 12))]; [s.tube('gold2', [(x + 31 * k * c, y + 31 * k * w, z - 5 * k), (x + 20 * k * c, y + 20 * k * w, z - 13 * k)], .8 * k, 5) for c, w in (cis(t) for t in range(0, 360, 20))]; [s.m['hot'].add(I1[0] * .5 * k + (x + 31.6 * k * c, y + 31.6 * k * w, z - 4 * k), I1[1]) for c, w in (cis(t) for t in range(0, 360, 12))]
    hero = A(0, 0); spire(*hero, 0, 3.0, hi=420, n=72, big=True); used = [(0, 0, 190)]; r2 = rnd(5)
    for x, y, z, k in ((-330, 210, -60, 1.7), (290, 150, -30, 1.5), (-190, -240, -120, 1.35), (330, -190, -90, 1.7), (110, 420, 10, 1.6), (-120, 560, 0, 1.8), (440, 520, 20, 1.9), (-520, 420, -40, 1.5), (-560, -60, -90, 1.4), (120, -330, -170, 1.2), (-400, 800, 0, 1.8), (220, 880, 20, 2.0)): spire(*A(x, y), z, k, hi=330); used.append((x, y, 70 * k / 1.5))
    for i in range(420):
        x, y = r2.uniform(-1500, 1200), r2.uniform(-650, 3600); k = r2.uniform(.55, 1.25) * (1 + max(0, y) / 4200)
        if any(math.hypot(x - a, y - b) < c + 32 * k for a, b, c in used): continue
        used.append((x, y, 30 * k)); spire(*A(x, y), r2.uniform(-240, 30), k, hi=r2.uniform(80, 260), n=18)
    def blk(k, x, y, z, w, d, h): c, e = cis(24 - 13.); X, Y = A(x, y); s.prism(k, 'deck' if r.random() < .6 else 'gold2', [(X + (i * w * c - j * d * e) / 2, Y + (i * w * e + j * d * c) / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], z, z + h, uv=(5, 7), off=(int(x) % 32, int(z) % 32))
    for i in range(3600):   # decks on decks, all the way down
        x, y = r.uniform(-1500, 1150), r.uniform(-650, 3600); z = -470 + 330 * r.random() ** 1.3; w, d = r.uniform(18, 92), r.uniform(16, 70); near = math.hypot(x, y) < 135
        if near and z > -330: continue
        t = r.random(); blk('wall' if t < .62 else 'deck2', x, y, z, w, d, r.uniform(8, 46)); t > .55 and [s.m['hot'].add(I1[0] * r.uniform(1.0, 2.4) + (*A(x + r.uniform(-.5, .5) * w, y - d * .5), z + r.uniform(4, 16)), I1[1]) for _ in range(4)]
    for i in range(150):   # gantries across the gaps
        x, y = r.uniform(-1300, 900), r.uniform(-560, 1500); z = r.uniform(-300, -90); L = r.uniform(120, 420); (d := (1, 0) if r.random() < .6 else (0, 1)); p, q_ = A(x, y), A(x + L * d[0], y + L * d[1])
        if min(math.hypot(x + L * f * d[0], y + L * f * d[1]) for f in np.linspace(0, 1, 9)) < 125: continue
        lattice(s, 'bar', (*p, z), (*q_, z), 9, 1.1, int(L / 14)); r.random() < .6 and [s.m['hot'].add(I1[0] * 1.3 + (*(p + (q_ - p) * f), z + 7), I1[1]) for f in np.linspace(.05, .95, int(L / 26))]
    for i in range(46): x, y = r.uniform(-1100, 800), r.uniform(-500, 1300); math.hypot(x, y) > 190 and s.lathe('gold2', [(R0 * math.cos(k), R0 * .62 * math.sin(k)) for R0 in (r.uniform(18, 40),) for k in np.linspace(0, 1.57, 8)], *A(x, y), r.uniform(-260, -120), 22)
    for u, v, z, p in ((-170, -240, 60, 60000), (240, -120, 90, 40000), (-420, 260, 120, 60000), (260, 560, 160, 70000)): s.lamp(*UV(u, v, z), p)
    lit, hot, z = s.shoot((*hero, -8), 2250, spp=24 if q else 160, key=3.6, sky=.26, scale=.5 if q else 1); return end(s, lit, hot, z, 1.15, .75, (2400, 1000), .11)

@place
def ch8(q):
    # Omnipotence City: two walls of gold as tall as mountains, the city of the gods strung between them, its own sun over it, in a hole in the clouds
    s = Scene(); r = rnd(71); s.mat_('gold', .90, spec=.3); s.mat_('gold2', .62, spec=.3); s.mat_('dim', .36); s.mat_('dark', .10); s.mat_('lit', .9, emit=1.6); s.mat_('sun', 1, emit=5.); s.mat_('hot', 1, emit=5.); s.mat_('air', .03); s.m['air'].quad((-9000, -9000, -420), (9000, -9000, -420), (9000, 9000, -420), (-9000, 9000, -420)); a = 24 - 16.; C = Rz(a); T = lambda x, y: (C @ np.array([x, y, 0.]))[:2]
    for g in (-1, 1):   # each wall: round outside, flat and buttressed within, its top stepping down toward the middle
        for R0, R1, t, z0, z1, k in ((118, 88, 46, -118, 96, 'gold'), (122, 114, 34, -118, 82, 'gold'), (92, 76, 41, -110, 84, 'gold2'), (80, 66, 32, -96, 66, 'gold'), (70, 57, 21, -70, 40, 'gold2')):
            b = np.linspace(-t, t, 40) + (0 if g > 0 else 180); P = [T(*(R0 * cis(x))) for x in b] + [T(*(R1 * cis(x))) for x in b[::-1]]; s.poly(k, sg.Polygon(P).buffer(0), z0, z1)
        for sg_ in (-1, 1):
            for R_, t, w, z1 in ((103, 43, 26, 108), (84, 38, 15, 94), (72, 28, 12, 76)): x, y = T(*(R_ * cis(sg_ * t + (0 if g > 0 else 180)))); ta = a + sg_ * t; s.box('gold', x, y, -122, w, 13, z1 + 122, ta); s.box('gold2', x, y, z1, w * .7, 8, 7, ta); s.box('gold', x, y, z1 + 7, w * .4, 4.5, 6, ta)
        for t in np.arange(-40, 41, 4.4): e = cis(t + (0 if g > 0 else 180)); p0 = T(*(122.6 * e)); s.tube('gold2', [(*p0, -116), (*p0, 80)], 1.5, 5)
        for t in np.arange(-26, 27, 13): e = cis(t + (0 if g > 0 else 180)); x, y = T(*(123 * e)); s.box('gold', x, y, -116, 5, 5, 190, a + t); s.box('lit', *T(*(122.6 * cis(t + 6.5 + (0 if g > 0 else 180)))), 22, 1.2, 1.5, 46, a + t) if t < 26 else 0
        for i in range(74): t = r.uniform(-33, 33); e = cis(t + (0 if g > 0 else 180)); R_ = r.choice([57.4, 66, 76]); x, y = T(*(R_ * e)); s.box('lit' if r.random() < .5 else 'gold2', x, y, r.uniform(-66, 34 if R_ < 60 else 58), 1.6, 3, r.uniform(4, 11), a + t)
    # the city between: spires thick as reeds, standing up out of it and hanging down under it
    Q = []
    for i in range(2200):
        x, y = r.uniform(-58, 58), r.uniform(-64, 64); d = math.hypot(x / 56, y / 66)
        if d > 1 or any((x - a_) ** 2 + (y - b_) ** 2 < (c_ + 2.6) ** 2 for a_, b_, c_ in Q): continue
        w = r.uniform(2.6, 5.2) * (1.25 - .3 * d); Q.append((x, y, w)); up = 12 + 66 * (1 - d) ** 1.1 * r.uniform(.45, 1.) + r.uniform(0, 14); dn = 30 + 84 * (1 - d) * r.uniform(.4, 1); X, Y = T(x, y); k = 'gold' if r.random() < .7 else 'gold2'; s.box(k, X, Y, -20 - dn * .55, w * 1.5, w * 1.5, 20 + dn * .55 + up * .5, a); s.box(k, X, Y, up * .5, w * 1.05, w * 1.05, up * .28, a); s.lathe('gold', [(w * .5, 0), (w * .3, up * .12), (.3, up * .34), (0, up * .36)], X, Y, up * .78, 8); s.box('gold2', X, Y, -20 - dn, w * .8, w * .8, dn * .46, a); r.random() < .5 and s.box('lit', X, Y, up * .30, w * 1.6, w * 1.6, 1.4, a)
    s.poly('gold2', sg.Polygon([T(58 * math.cos(t), 68 * math.sin(t)) for t in np.linspace(0, 6.283, 60)[:-1]]), -26, -16)
    for t in (90, 270): [s.box('gold2', *T(0, g * 0 + (1 if t == 90 else -1) * (66 + m * 9)), -24, 26 - m * 5, 9, 7 - m, a) for m in range(4) for g in (0,)]; [s.m['hot'].add(I1[0] * 1.1 + (*T(x, (1 if t == 90 else -1) * 72), -15), I1[1]) for x in (-10, 0, 10)]
    so_ = np.array([*T(0, 40), 116.]); s.m['sun'].add(ico(3)[0] * 21 + so_, ico(3)[1]); s.lamp(*(so_ - (0, 30, 30)), 34000); s.lamp(*T(0, -110), 20, 5200)
    lit, hot, z = s.shoot((*T(0, 0), 10), 1880, spp=24 if q else 160, key=4.6, sky=.30, scale=.5 if q else 1); v = grade(lit, hot, z, 1.2, .8)
    def cloud(u, w, h): d = np.hypot(u, w * .92); return np.minimum(d - 214 + 60 * np.clip((h + 60) / 140, -1, 1), (np.clip((d - 200) / 220, 0, 1) * 150 - 150) - h)
    v = smoke(s, v, z, cloud, [(tuple(so_), 210)], 12, 760., 46., 22., 70., -420., 11., .62, .085, .05, .16); hh, ww = v.shape; X, Y = np.meshgrid(np.arange(ww) / ww * W, np.arange(hh) / hh * 450); sx, sy = s.px(so_); sx, sy = sx * W / ww, sy * W / ww; dd = np.hypot(X - sx, Y - sy); ang = np.arctan2(Y - sy, X - sx); ray = .5 + .5 * np.sin(ang * 13 + 2 * np.sin(ang * 5)); return ring(finish(np.clip(v + .34 * np.exp(-dd / 46) + .11 * np.exp(-dd / 150) * (.45 + ray), 0, 1.15)))

@place
def ch9(q):
    # Jersey City from over the river: the towers along the water, the low streets behind, and one light that isn't a street lamp
    s = Scene(); common(s); r = rnd(77); W3 = []
    for i, (l, f, g, p_, t) in enumerate(((.34, .5, .05, .12, .24), (.26, .5, .06, .34, .46), (.42, .5, .05, .10, .20), (.22, .5, .06, .44, .52))): R, E = windows(120 + i, l, f, g, p_, .3, t, (.2, .95)); s.mat_(f'w{i}', tex=R, etex=E)
    s.mat_('roof', .34); s.mat_('dimroof', .24); s.mat_('street', .10, emit=.04); s.mat_('sea', .07, spec=.12, smooth=True); s.mat_('pier', .30); s.mat_('hot', 1, emit=5.); s.mat_('one', 1, emit=9.); s.mat_('pale', .8, emit=.5); s.mat_('foam', .7); s.mat_('streak', .5, emit=.62); s.mat_('stripe', .34); s.mat_('tile', .74, spec=.2); sea(s, -3, .8, (-1900, 1400), (-1100, 700), 900); a = 24 - 4.; c = Rz(a)[:2, :2]; A = lambda x, y: tuple(c @ np.array([x, y], float))
    inland = sg.Polygon([A(-900, -128), A(-330, -150), A(-318, -186), A(-60, -196), (A(-50, -180)), A(120, -190), A(700, -206), A(700, 2600), A(-1500, 2600), A(-1500, 120), A(-960, 40)]); s.poly('street', inland, -3, 0); s.poly('pier', inland.difference(inland.buffer(-7)), 0, .8)
    for x, w, L in ((-262, 20, 90), (-205, 13, 60), (-24, 44, 80), (66, 13, 110), (150, 30, 96), (268, 16, 120)): s.box('pier', *A(x, -188 - L / 2), -2, w, L + 10, 3, a); [s.m['hot'].add(I1[0] * .8 + (*A(x + g * w * .4, -190 - f), 4), I1[1]) for f in np.arange(6, L, 15) for g in (-1, 1)]
    def tw(x, y, w, d, h, k, tp=1., cap=None): s.prism(f'w{k}', 'roof', [A(x + i * w / 2, y + j * d / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 0, h * .8, uv=(3.4, 4), off=(int(x) % 32, int(y) % 32)); s.prism(f'w{k}', 'roof', [A(x + i * w / 2 * tp, y + j * d / 2 * tp) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], h * .8, h, uv=(3.4, 4), off=(int(x) % 32, int(y) % 32)); s.box('kit', *A(x, y), h, w * .4, d * .4, 5, a)
    # Exchange Place and Newport, tallest by the water; the great glass one with its crown stands on its own
    tw(-176, -150, 44, 40, 184, 0, .84); s.box('pale', *A(-176, -150), 184, 30, 28, 8, a); s.box('hot', *A(-176, -150), 187, 31, 29, 1.6, a)
    for x, y, w, d, h, k in ((-112, -152, 34, 34, 112, 1), (-70, -146, 30, 38, 146, 2), (-22, -150, 36, 32, 92, 3), (-120, -92, 32, 32, 128, 0), (-66, -92, 36, 30, 84, 1), (-236, -146, 38, 34, 74, 3), (-238, -92, 30, 30, 106, 2), (-184, -88, 32, 34, 88, 1), (30, -152, 30, 34, 72, 0), (196, -160, 36, 34, 118, 2), (246, -158, 30, 32, 152, 1), (296, -160, 38, 34, 100, 0), (246, -104, 32, 30, 116, 3), (344, -160, 34, 34, 132, 2), (300, -104, 30, 34, 78, 1), (-292, -140, 32, 36, 60, 0)): tw(x, y, w, d, h, k, r.choice([1., .86, .7]))
    # the clock on the shore
    x, y = A(-292, -200); s.box('pier', *A(-292, -196), -2, 34, 22, 4, a); M = (Rz(a), np.array([x, y, 14.])); o8 = [(9.5 * math.cos(math.radians(22.5 + 45 * k)), 9.5 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]; s.side('pale', o8, -.6, .6, M); s.side('hot', [(-.4, 0), (.4, 0), (.4, 7), (-.4, 7)], -1, -.7, M); s.side('hot', [(0, -.4), (5, -.4), (5, .4), (0, .4)], -1, -.7, M); [s.tube('pier', [(*A(-292 + g * 5, -200), 0), (*A(-292 + g * 5, -200), 8)], .5, 5) for g in (-1, 1)]
    # behind them, street on street of row houses
    for i in range(-22, 20):
        for j in range(-1, 26):
            x0, y0 = i * 34., -44 + j * 74.
            if not inland.contains(sg.Point(*A(x0, y0)).buffer(20)) or (-40 < x0 < 78 and abs(y0 + 40) < 40): continue
            big = r.random() < .05
            if big: tw(x0, y0, 26, 48, r.uniform(20, 46), int(r.integers(0, 4))); continue
            for g in (-1, 1):
                t = -31.
                while t < 28: w = r.uniform(5.6, 7.4); h = r.choice([9.5, 9.5, 12.6, 12.6, 15.5]); s.prism('w1' if r.random() < .5 else 'w3', 'roof' if r.random() < .5 else 'dimroof', [A(x0 + g * 7.6 + p * 5.4, y0 + t + w / 2 + q_ * (w / 2 - .1)) for p, q_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 0, h, uv=(2.4, 3.2), off=(int(r.integers(0, 32)), int(r.integers(0, 32)))); t += w
    for i in range(-22, 20):
        for y in np.arange(-70, 1900, 24): x0 = i * 34. + 17; p = A(x0, y); inland.contains(sg.Point(*p)) and s.m['hot'].add(I1[0] * .75 + (*p, 7), I1[1])
    # the one: the corner shop's roof, and her on it
    x, y = A(-8, -40); tw(-8, -40, 26, 34, 13, 1); tw(-8, -6, 26, 26, 12, 3); s.m['one'].add(I2[0] * 3.6 + (x, y, 21), I2[1]); s.lamp(x, y, 40, 42000)
    for i in range(30): t = r.uniform(0, 360); d = r.uniform(19, 40); e = cis(t); s.m['one'].add(I1[0] * r.uniform(.5, 1.2) + (x + e[0] * d, y + e[1] * d, r.uniform(15, 38)), I1[1])
    # the mosque next door: striped stone, a ribbed dome, one square minaret
    mx, my = 48., -34.; [s.box('tile' if i % 2 else 'stripe', *A(mx, my), i * 2.2, 46, 44, 2.2, a) for i in range(8)]; s.box('tile', *A(mx, my), 17.6, 47, 45, 1.2, a); [s.box('tile', *A(mx + g * i, my - 22), 18.8, 2.2, 1.4, 2.2, a) for g in (-1, 1) for i in range(2, 23, 5)]; [s.box('hot', *A(mx + i, my - 22.1), 4, 2.4, .5, 7, a) for i in (-14, -7, 7, 14)]; s.box('hot', *A(mx, my - 22.1), 1, 4, .5, 10, a)
    s.lathe('stripe', [(15.4, 0), (15.4, 6)], *A(mx + 3, my + 2), 18.8, 32); s.lathe('tile', [(16, 6), (16.6, 10), (15.4, 15), (12, 20), (6.6, 24), (0, 26.4)], *A(mx + 3, my + 2), 18.8, 32); [s.tube('stripe', [(*A(mx + 3 + R_ * cis(t)[0], my + 2 + R_ * cis(t)[1]), 18.8 + h) for R_, h in ((16.4, 6), (17, 10), (15.8, 15), (12.3, 20.2), (6.8, 24.3), (0, 26.8))], .5, 5) for t in range(0, 360, 24)]; s.lathe('one', [(.9, 0), (.9, 3), (0, 6)], *A(mx + 3, my + 2), 45, 8); [s.lathe('tile', [(4.6, 0), (4.2, 3), (0, 5)], *A(mx + e * 17, my - 16), 18.8, 16) for e in (-1, 1)]
    [s.box('tile' if i % 2 else 'stripe', *A(mx - 20, my - 18), i * 3., 9.4, 9.4, 3., a) for i in range(20)]; s.box('tile', *A(mx - 20, my - 18), 60, 12, 12, 1.6, a); s.box('hot', *A(mx - 20, my - 18), 61.6, 6, 6, 5, a); s.box('tile', *A(mx - 20, my - 18), 66.6, 7.6, 7.6, 1.6, a); s.lathe('tile', [(4, 0), (3.6, 4), (1.4, 8), (0, 13)], *A(mx - 20, my - 18), 68, 14)
    s.lamp(*A(52, -110), 52, 11000)
    for i in range(1500):   # every lit window over again in the water
        x0 = r.uniform(-900, 620); y0 = -206 - abs(r.normal(0, 95)); f = max(0, 1 - (-206 - y0) / 260); L_ = r.uniform(4, 15); w_ = r.uniform(.5, 1.7); r.random() < f and s.poly('streak', sg.Polygon([A(x0 - w_, y0), A(x0 + w_, y0), A(x0 + w_ * .7, y0 - L_), A(x0 - w_ * .7, y0 - L_)]), -2.0, -1.6)
    for i in range(3): u, v = ((-420, -300), (-120, -345), (170, -330))[i]; x, y = A(u, v); b = a + (12, -20, 170)[i]; s.poly('foam', sa.translate(sa.rotate(sg.Polygon([(-15, -4.4), (10, -4.4), (17, 0), (10, 4.4), (-15, 4.4)]), b, origin=(0, 0)), x, y), -2, 2.4); s.box('pale', x, y, 2.4, 17, 6.4, 3.6, b); s.poly('pier', sa.translate(sa.rotate(sg.Polygon([(-16, -2), (-78, -11), (-70, 0), (-78, 11), (-16, 2)]), b, origin=(0, 0)), x, y), -2.8, -1.4)
    lit, hot, z = s.shoot((*A(-8, -40), 18), 1530, spp=24 if q else 160, key=3.4, sky=.26, scale=.5 if q else 1); return end(s, lit, hot, z, 1.35, .8, (1700, 900), .02)

@place
def ch11(q):
    # Battleworld: what was left of every world, sewn together, and Doom's castle in the middle of it
    s = Scene(); common(s); r = rnd(83); s.mat_('seam', 1, emit=2.3); s.mat_('stone', .90, spec=.15); s.mat_('stone2', .62); s.mat_('slate', .40); s.mat_('rock', .34); s.mat_('lit', 1, emit=2.2); s.mat_('sand', .27, smooth=True); s.mat_('ice', .50, spec=.2); s.mat_('sea', .06, spec=.12, smooth=True); s.mat_('wood', .13); s.mat_('ash', .10); s.mat_('field', .28); s.mat_('field2', .20); s.mat_('street', .10); s.mat_('dome', .60, spec=.3, smooth=True); n1, n2 = noise2(101, 6), noise2(102, 7)
    R, E = windows(131, .34, .5, .06, .3, .34, .44, (.2, .9)); s.mat_('wall', tex=R, etex=E); s.mat_('roof', .40); from shapely.ops import voronoi_diagram as vd
    pts = [(0, 0)] + [tuple(UV(*(R_ * cis(t + d)))[:2]) for R_, n, d in ((245, 7, 12), (440, 11, 4), (650, 15, 9), (880, 19, 0), (1130, 22, 6)) for t in np.arange(0, 359, 360 / n)]; pts = [(x + r.normal(0, 22), y + r.normal(0, 22)) if i else (x, y) for i, (x, y) in enumerate(pts)]; cells = [g for g in vd(sg.MultiPoint(pts), envelope=sg.box(-1700, -1700, 1700, 1700)).geoms]; order = ['city', 'sand', 'ice', 'wood', 'sea', 'field', 'ash']; near = {}
    def lay(k, g, f, n=140): x0, y0, x1, y1 = g.bounds; m = sg.Polygon(g.exterior); import shapely; h = lambda X, Y: np.where(shapely.contains_xy(m, X, Y), f(X, Y), -60.); s.ground(k, h, x0, x1, y0, y1, n, n)
    for g in cells:
        i = int(np.argmin([g.distance(sg.Point(*p)) + math.hypot(p[0] - g.representative_point().x, p[1] - g.representative_point().y) * 1e-3 for p in pts])); u, v = uv(*pts[i])
        if not (-720 < u < 420 and -400 < v < 1100): continue
        g0 = g; g = g.buffer(-5.5, join_style=2); s.poly('seam', g0.exterior.buffer(2.6).intersection(g0.buffer(3)), -3, -1.5)
        if i == 0: s.poly('rock', g, -4, 2); continue
        k = order[(i * 3 + i // 7) % 7]; x0, y0, x1, y1 = g.bounds; N = int(g.area ** .5)
        if k == 'city':
            s.poly('street', g, -4, 1); a = r.uniform(0, 90); c = Rz(a)[:2, :2]; o = np.array(g.centroid.coords[0])
            for p in range(-9, 10):
                for q_ in range(-9, 10):
                    b = c @ np.array([p * 21., q_ * 26.]) + o
                    if g.contains(sg.Point(*b).buffer(11)): d = np.hypot(*(b - o)) / (N * .5); h = (18 + 92 * max(0, 1 - d) ** 1.4 * r.uniform(.4, 1.1)); w = 13; e = cis(a); s.prism('wall', 'roof', [(b[0] + (u_ * w * e[0] - v_ * 16 * e[1]) / 2, b[1] + (u_ * w * e[1] + v_ * 16 * e[0]) / 2) for u_, v_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))], 1, h, uv=(3, 4), off=(p, q_))
        elif k == 'sand': ph = r.uniform(0, 3); lay('sand', g, lambda X, Y: 3 + 5.5 * np.abs(np.sin(X * .045 + Y * .02 + ph + 1.4 * n1(X * .008, Y * .008))) ** .7)
        elif k == 'ice':
            s.poly('ice', g, -4, 3)
            for _ in range(46): b = np.array([r.uniform(x0, x1), r.uniform(y0, y1)]); w = r.uniform(7, 20); g.contains(sg.Point(*b).buffer(w)) and s.lathe('ice', [(w, 0), (w * .55, w * .9), (w * .2, w * 1.7), (0, w * 2.0)], *b, 2, int(r.integers(4, 7)), r.uniform(0, 60), r.uniform(0, 60) + 360)
        elif k == 'wood':
            s.poly('field2', g, -4, 1)
            for _ in range(int(g.area / 125)): b = (r.uniform(x0, x1), r.uniform(y0, y1)); w = r.uniform(4, 6.5); g.contains(sg.Point(*b).buffer(w)) and s.lathe('leaf2' if r.random() < .3 else 'leaf', [(w, 1), (w * .5, w * 1.8), (0, w * 3.3)], *b, 0, 7)
        elif k == 'sea':
            lay('sea', g, lambda X, Y: -1 + 1.2 * n1(X * .05, Y * .09)); b = g.centroid; s.lathe('sand', [(26, -3), (22, 1), (12, 5), (0, 7)], b.x, b.y, 0, 24); s.lathe('leaf2', [(9, 0), (6, 5), (0, 8)], b.x, b.y, 5, 9)
        elif k == 'field':
            a = r.uniform(0, 180); L = [sg.box(b, -400, b + 15, 400) for b in range(-400, 400, 22)]; s.poly('field2', g, -4, 1); b = g.centroid; [s.poly('field', sa.translate(sa.rotate(l, a, origin=(0, 0)), b.x, b.y).intersection(g), 0, 2.2) for l in L]
        else:
            lay('ash', g, lambda X, Y: 2 + 5 * np.abs(n2(X * .03, Y * .03))); b = g.centroid; w = N * .26; s.lathe('rock', [(w * 1.3, 0), (w * .8, w * .5), (w * .40, w * 1.05), (w * .33, w * 1.05), (w * .26, w * .86), (0, w * .86)], b.x, b.y, 0, 26); s.lathe('seam', [(w * .28, w * .90), (0, w * .90)], b.x, b.y, 0, 20); [s.tube('seam', [(b.x + w * f * math.cos(t + .5 * math.sin(f * 4)), b.y + w * f * math.sin(t + .5 * math.sin(f * 4)), np.interp(f, [.4, .8, 1.3, 1.6], [w * 1.05, w * .5, 2, 3]) + 1.4) for f in np.linspace(.38, 1.55, 14)], 1.3, 5) for t in (4.2, 5.1, 3.4)]
    # the crag, and the castle on it
    A_ = lambda x, y: np.arctan2(y, x); crag = lambda x, y: (lambda d: np.where(d < 1, 64 + 0 * d, 64 * np.clip(1 - (d - 1) / .62, 0, 1) ** 1.25) * (1 + .0 * d) + np.where(d < 1, 0, 9 * np.abs(n2(x * .05, y * .05)) * np.clip(1.7 - d, 0, 1)))(np.hypot(x, y) / (92 * (1 + .12 * n1(np.cos(A_(x, y)) * 2.4, np.sin(A_(x, y)) * 2.4) + .07 * n2(np.cos(A_(x, y)) * 8, np.sin(A_(x, y)) * 8)))) - 2; s.ground('rock', crag, -170, 170, -170, 170, 340, 340); Z = 60.
    ca = 24 - 20.; C = Rz(ca)[:2, :2]; K = lambda x, y: tuple(C @ np.array([x, y], float)); B = lambda k, x, y, z, w, d, h: s.box(k, *K(x, y), Z + z, w, d, h, ca); r3 = rnd(12)
    def mass(x, y, w, d, h, z=0., chips=1.):   # a plain tower of it, its corners built up in blocks that never line up
        B('stone', x, y, z, w, d, h)
        for cx, cy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            t = 0.
            while t < h - 3: q_ = r3.uniform(5, 17) * (.7 + h / 260); q_ = min(q_, h - t + r3.uniform(0, 3)); e = r3.uniform(.6, 4.2) * chips; bw, bd = w * r3.uniform(.16, .34), d * r3.uniform(.20, .40); B('stone' if r3.random() < .66 else 'stone2', x + cx * (w / 2 - bw / 2 + e), y + cy * (d / 2 - bd / 2 + e), z + t, bw, bd, q_ - .5); t += q_
        B('stone2', x, y, z + h, w * .86, d * .86, h * .035 + 1); B('stone', x, y, z + h * 1.035 + 1, w * .6, d * .6, h * .05 + 1)
    def slits(x, y, w, z0, z1, n): [B('lit', x + (i - (n - 1) / 2) * w, y, z0 + 5 * abs(i - (n - 1) / 2), w * .46, .7, z1 - z0 - 11 * abs(i - (n - 1) / 2)) for i in range(n)]; [B('stone2', x + (i - n / 2) * w, y - .4, z0 - 4, w * .26, 2.2, z1 - z0 + 7) for i in range(n + 1)]
    [B('stone2' if i % 2 else 'stone', 0, 2, -14 + i * 5, 118 - i * 13, 92 - i * 10, 7) for i in range(4)]
    mass(2, 10, 40, 34, 148, 0); mass(-27, 8, 24, 28, 106); mass(31, 9, 24, 28, 94); mass(-45, 12, 16, 24, 62); mass(49, 13, 17, 24, 54); mass(2, 34, 62, 18, 78); mass(-14, -14, 9, 16, 120, 0, .5); mass(18, -14, 9, 16, 120, 0, .5); mass(2, 12, 24, 22, 40, 148, .7)
    slits(2, -7.6, 6.2, 40, 116, 3); slits(-28, -6.6, 5.0, 26, 78, 3); slits(32, -5.6, 5.0, 24, 68, 3); slits(2, .4, 4.4, 154, 182, 3)
    B('stone', 2, -22, 24, 26, 26, 6); B('stone2', 2, -22, 30, 26, 26, 1.2); B('stone', 2, -34, 24, 26, 2, 9); B('stone2', 2, -20, 0, 14, 16, 24); [B('stone2' if i % 2 else 'stone', 2, -30 - i * 4.4, 9 - i * 3.2, 20 + i * 2.2, 5, 5) for i in range(7)]   # the ledge he stands on, the steps under it
    x, y = K(66, -26); s.lathe('stone', [(23, -20), (23, 6), (21, 8), (18, 8), (18, 3), (0, 3)], x, y, Z - 6, 48); s.lathe('seam', [(15.6, 3.1), (15.6, 3.4), (14.4, 3.4)], x, y, Z - 6, 48); s.lathe('seam', [(8.6, 3.1), (8.6, 3.4), (7.8, 3.4)], x, y, Z - 6, 40); [s.tube('seam', [(x + 8.2 * c, y + 8.2 * w, Z - 2.8), (x + 15 * c, y + 15 * w, Z - 2.8)], .45, 5) for c, w in (cis(t) for t in range(0, 360, 45))]; [s.box('stone', x + 20 * c, y + 20 * w, Z, 4, 4, 13, t) for t, (c, w) in ((t, cis(t)) for t in range(0, 360, 30))]   # the round court with his circle in its floor
    s.lamp(*K(-60, -120), 120, 15000); s.lamp(*K(60, -100), 60, 6000)
    lit, hot, z = s.shoot((*K(2, 2), 134), 1640, spp=24 if q else 160, key=5.0, sky=.30, scale=.5 if q else 1); return end(s, lit, hot, z, 1.2, .75, (1800, 760), .04)

@place
def pruned(q):
    # the Void: everything ever pruned lying half sunk in it, and Alioth coming over the top
    s = Scene(); common(s); r = rnd(91); s.mat_('land', .15, smooth=True); s.mat_('hull', .86, spec=.2); s.mat_('hull2', .50, spec=.2); s.mat_('line', .95); s.mat_('deckk', .50); s.mat_('cloud', .46, smooth=True); s.mat_('rock', .30); s.mat_('hot', 1, emit=5.); n1, n2, n3 = noise2(111, 6), noise2(112, 6), noise2(113, 7); C0 = UV(10, -6); S0 = C0[:2] + Rz(37)[:2, :2] @ np.array([-150., 0])
    land = lambda x, y: 10 * n1(x * .005, y * .005) + 4 * n2(x * .02, y * .02) + .9 * n3(x * .10, y * .10) + 19 * np.exp(-((x - S0[0]) ** 2 + (y - S0[1]) ** 2) / 62 ** 2) * (1 + .25 * n2(x * .06, y * .06)); s.ground('land', land, -1500, 1200, -900, 2200, 1000, 1000); g = lambda x, y: float(land(np.array([x]), np.array([y]))[0])
    # the carrier: stern under, bow in the air, its deck to the sky
    rx = lambda t: np.array([[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]]); ry = lambda t: np.array([[math.cos(t), 0, -math.sin(t)], [0, 1, 0], [math.sin(t), 0, math.cos(t)]])
    with moved(s, Rz(24 + 13) @ ry(math.radians(13)) @ rx(.17), (*C0[:2], g(*C0[:2]) + 8)):
        D = sg.Polygon([(-166, -30), (-150, -39), (66, -39), (112, -24), (152, -11), (166, -2), (152, 10), (108, 30), (22, 48), (-76, 48), (-106, 37), (-166, 30)]); s.poly('deckk', D, 0, 6, 'hull'); s.poly('hull2', sa.scale(D, .93, .74), -16, 0); s.poly('hull2', sa.scale(D, .82, .5), -36, -16); L_ = lambda P, w: s.poly('line', sg.LineString(P).buffer(w, cap_style=2), 6, 6.4); L_([(-160, -8), (156, -3)], 1.1); L_([(-132, 37), (132, -16)], 1.1); L_([(-160, 14), (110, 16)], .8); [L_([(x, -5.8), (x + 11, -5.6)], 1.) for x in range(-150, 145, 24)]
        for x in (-70, 40): L_([(x - 8, 40), (x + 8, 40), (x + 8, 27), (x - 8, 27), (x - 8, 40)], .7)
        s.box('hull', -24, -30, 6, 48, 13, 15); s.box('hull', -19, -30, 21, 31, 11, 10); s.box('rock', -19, -36, 25, 30, .5, 2.4); s.box('hull2', -17, -30, 31, 15, 8, 8); s.tube('hull', [(-17, -30, 39), (-17, -30, 68)], [1.7, .5], 6); s.lathe('hull', [(6, 0), (7, 2), (0, 3)], -26, -30, 40, 16)
        for x, y in ((-104, -68), (86, -64), (-98, 76), (70, 74)):
            s.lathe('hull', [(33, -9), (34, 0), (33, 7), (27, 7), (27, -9)], x, y, -3, 44); s.lathe('hull', [(6, -6), (6, 6), (0, 8)], x, y, -3, 16); [s.poly('hull2', sa.translate(sa.rotate(sg.Polygon([(5, -2), (27, -4.4), (27, 4.4), (5, 2)]), t, origin=(0, 0)), x, y), -4, -3) for t in range(0, 360, 45)]; [s.box('hull', x + e, y * .70, -9, 7, abs(y) * .5, 7) for e in (-12, 12)]
        for x, y, a in ((-120, 6, 20), (-96, 8, 20), (60, 22, 200), (84, 14, 190)): s.poly('hull', sa.translate(sa.rotate(sg.Polygon([(8, 0), (-3, 6), (-7, 6), (-5, 0), (-7, -6), (-3, -6)]), a, origin=(0, 0)), x, y), 6.4, 8)
    # Avengers Tower, on its side and going under
    d0 = Rz(24 + 150) @ ry(math.radians(-62)) if False else Rz(24 + 4) @ ry(math.radians(28)); up = d0 @ np.array([0, 0, 1.]); b0 = UV(-176, 58)
    with moved(s, d0 @ Rz(-24), tuple(b0 - up * 104 + (0, 0, g(*b0[:2])))): tower(s, (0, 0), 0)
    s.mat['steel'] = (.80, .3, None)
    def hoop(u, v, R, t0_, t1, turn_, w, k='hull'): t = np.radians(np.linspace(t0_, t1, 40)); x, y = UV(u, v)[:2]; e = cis(turn_); P = np.c_[x + R * np.cos(t) * e[0], y + R * np.cos(t) * e[1], g(x, y) - R * .16 + R * np.sin(t)]; s.tube(k, P, w, 8); [s.tube('hull2', P[i:i + 2], w * 1.3, 8) for i in range(2, 38, 5)]
    hoop(196, -108, 48, 4, 126, 50, 5)
    with moved(s, Rz(24 + 28) @ rx(math.radians(5)) * 1.28, tuple(UV(-236, -52, -9))):   # the lighthouse of Alexandria: square, then eight-sided, then round, and its fire still lit
        s.mat_('sand', .74); s.mat_('fire', 1, emit=5.); s.prism('sand', 'sand', [(-15, -15), (15, -15), (15, 15), (-15, 15)], 0, 9); o_ = lambda k, R0, R1, z0, z1, m, t0=0: s.lathe(k, [(R0, z0), (R1, z1), (0, z1)], 0, 0, 0, m)
        s.lathe('sand', [(17.6, 9), (13.8, 62)], 0, 0, 0, 4, 45); s.box('sand', 0, 0, 62, 22, 22, 2.6); [s.box('hull', i * 9.6, j * 9.6, 64.6, 2.4, 2.4, 4) for i in (-1, 1) for j in (-1, 1)]; o_('sand', 8.2, 6.8, 64.6, 90, 8); s.lathe('sand', [(8, 90), (8, 92), (0, 92)], 0, 0, 0, 8); o_('sand', 4.8, 4.4, 92, 104, 20); s.lathe('fire', [(3.4, 104), (3.4, 107.4), (0, 108)], 0, 0, 0, 12); s.lathe('sand', [(5.2, 108), (3.6, 111), (0, 114)], 0, 0, 0, 16); [s.box('rock', 0, -11.9 + (z - 14) * .051 - .1, z, 1.8, .7, 4) for z in range(16, 60, 10)]
    s.lamp(*UV(-236, -76, 150), 5000); s.lamp(*UV(-262, -150, 60), 15000)
    for i in range(260):
        u, v = r.uniform(-560, 330), r.uniform(-250, 300); x, y = UV(u, v)[:2]; w = r.uniform(1.5, 7) * (1.6 if r.random() < .1 else 1)
        if r.random() < .5: s.m['rock'].add(I1[0] * leaf(r, np.arctan2(I1[0][:, 1], I1[0][:, 0]), I1[0][:, 2])[:, None] * w + (x, y, g(x, y)), I1[1])
        else: e = r.normal(0, 1, 3); e[2] = abs(e[2]) * .7; e /= np.linalg.norm(e); s.tube('hull2', [np.array([x, y, g(x, y) - 2]), np.array([x, y, g(x, y) - 2]) + e * w * 3], w * .2, 5)
    lit, hot, z = s.shoot((*C0[:2], g(*C0[:2]) + 26), 1560, spp=24 if q else 160, sun=(-.72, -.62, .46), key=5.6, sky=.24, scale=.5 if q else 1); v = grade(lit, hot, z, 1.2, .8, (1900, 900), .03)
    return ring(finish(smoke(s, v, z, lambda u, v_, h: np.minimum(v_ - (184 - 138 * np.clip((u + 560) / 1060, 0, 1.3) ** 1.5 + 24 * np.sin(u * .0085 + 1)), 64 + 200 * np.clip((u + 560) / 1000, 0, 1.2) ** .8 - h), [(tuple(UV(96, 150, 96)), 62), (tuple(UV(210, 120, 60)), 44), (tuple(UV(-60, 230, 90)), 50)], 7, 620., 27., 13., 330., -6., 7., .80, .10, .07, .17)))
@place
def beyond(q):
    # the way the Watcher goes: space cracked like a pane of glass, another space in every piece
    h, w = (H, W) if q else (H * 2, W * 2); k = w / W; Y, X = np.mgrid[0:h, 0:w].astype(np.float32) / k; r = rnd(97); v = np.zeros((h, w), np.float32)
    def f3(x, y, z, o=6, g=.55, sd=0): q_ = rnd(500 + sd); return sum(g ** i * np.sin(x * (d := q_.normal(0, 1, 3) * 1.9 ** i)[0] + y * d[1] + z * d[2] + q_.uniform(0, 6.28) + 1.2 * np.sin(x * d[2] - z * d[0] + i)) for i in range(o) for _ in range(3)) / 3
    def stars(n, sd, big=1.): q_ = rnd(sd); im = np.zeros((h, w), np.float32); [cv2.circle(im, (int(x * k * 16), int(y * k * 16)), int(max(.35, m) * k * 16), float(b), -1, cv2.LINE_AA, 4) for x, y, m, b in zip(q_.uniform(0, W, n), q_.uniform(0, H, n), .42 * big * q_.pareto(2.4, n).clip(0, 3.2), q_.uniform(.25, 1, n))]; return im + .5 * blur(im, 2.4 * k)
    def ball(cx, cy, R, sun=(-.62, -.5, .6), kind='rock', sd=0, sp=1.):   # a world, lit from one side
        x, y = (X - cx) / R, (Y - cy) / R; d = x * x + y * y; m = np.clip((1 - np.sqrt(d)) * R * k, 0, 1); z = np.sqrt(np.clip(1 - d, 0, 1)); L = np.array(sun) / np.linalg.norm(sun); s_ = np.clip(x * L[0] + y * L[1] + z * L[2], 0, 1)
        t = {'rock': lambda: .55 + .22 * f3(x * 2.4, y * 2.4, z * 2.4, 7, .62, sd), 'gas': lambda: .60 + .26 * np.sin((y + .25 * x) * 17 + 1.5 * f3(x * 1.3, y * 3.4, z * 1.3, 5, .5, sd)), 'earth': lambda: np.where(f3(x * 1.5, y * 1.5, z * 1.5, 6, .55, sd) > .10, .72, .26) + .55 * np.clip(f3(x * 2.6 + 4, y * 4.4, z * 2.6, 7, .6, sd + 1) - .15, 0, 1), 'sun': lambda: 1.5 + .4 * f3(x * 5, y * 5, z * 5, 5, .6, sd)}[kind](); b = np.clip(t, 0, 1.6) * (s_ ** .75 if kind != 'sun' else .72 + .28 * z); return b * m, m, np.exp(-np.clip(np.sqrt(d) - 1, 0, None) * R / (R * .16)) * (d > 1) * (.5 if kind == 'sun' else .13 * np.clip(.5 + x * L[0] + y * L[1], 0, 1))
    def put(bg, *a, **o): b, m, g = ball(*a, **o); return bg * (1 - m) + b + g
    neb = lambda sd, c=0., s_=.008: np.clip(.36 * f3(X * s_, Y * s_ * 1.5, 0 * X + sd, 7, .60, sd) + c, 0, 1) ** 1.6
    def galaxy(cx, cy, R, a, sq, sd): c_, s_ = cis(a); x, y = ((X - cx) * c_ + (Y - cy) * s_) / R, (-(X - cx) * s_ + (Y - cy) * c_) / R / sq; d = np.hypot(x, y) + 1e-3; t = np.arctan2(y, x); arm = (.5 + .5 * np.cos(2 * t - 5.2 * np.log(d + .06))) ** 2.2; return np.clip(1.5 * np.exp(-(d / .10) ** 1.1) + (.22 + arm * (1 + .5 * f3(x * 8, y * 8, 0 * x, 5, .6, sd))) * np.exp(-(d / .42) ** 1.6) * .95, 0, 1.5)
    def ringed(cx, cy, R, sd):
        b = put(stars(260, sd), cx, cy, R, kind='gas', sd=sd); c_, s_ = cis(-19); x, y = ((X - cx) * c_ + (Y - cy) * s_) / R, (-(X - cx) * s_ + (Y - cy) * c_) / R / .30; d = np.hypot(x, y); g = ((d > 1.32) & (d < 2.25)) * (.62 + .30 * np.sin(d * 46) * np.sin(d * 13)); hide = (np.hypot((X - cx) / R, (Y - cy) / R) < 1) & (y < 0); shade = np.where((x > .2) & (y < 0) & (np.abs(x * .3 + y * .3) < .35), .4, 1); return np.where(g * ~hide > 0, np.maximum(b * .25, g * shade), b)
    field = lambda n, sd, b=1.: stars(n, sd, b)
    # the break: pieces knocked loose round one point, smaller toward it, the light behind them coming through the gaps
    from shapely.ops import polylabel, split
    C = np.array(RING, float); n = 12; A_ = np.arange(n) * 30 + r.normal(0, 6.5, n) + 8; RR = [16, 62, 132, 226, 350, 540]; J = np.zeros((n, 6, 2))
    for i, a in enumerate(A_):
        for j_, R in enumerate(RR): J[i, j_] = C + cis(a + r.normal(0, 4.5) * (j_ > 0)) * R * (1 + r.normal(0, .12)) * (1.22, .84)
    sh = []
    for i in range(n):
        i2 = (i + 1) % n; j_ = 0
        while j_ < 5:
            st = 2 if 0 < j_ < 4 and r.random() < .50 else 1; P = [J[i, m] for m in range(j_, j_ + st + 1)] + [J[i2, m] for m in range(j_ + st, j_ - 1, -1)]; g = sg.Polygon(P).buffer(0)
            if g.geom_type == 'Polygon' and j_ > 0 and r.random() < .34: p0, p1 = np.array(P[0]), np.array(P[st + 1]); cut = sg.LineString([p0 + (p0 - p1) * .2, p1 + (p1 - p0) * .2]); sh += [x for x in split(g, cut).geoms if x.area > 90]
            elif g.geom_type == 'Polygon': sh.append(g)
            j_ += st
    keep = sg.Polygon([(392, 250), (470, 120), (560, -60), (1300, -60), (1300, 520), (600, 520), (470, 400)]); sh = [g for g in sh if keep.contains(g.centroid)]; sh.sort(key=lambda g: -g.intersection(sg.box(0, 0, W, 450)).area); v = .55 * stars(420, 1, 1.2) + .05 * neb(3, .1, .005)
    tone = [.05, .24, .11, .32, .07, .17, .28, .09, .20, .13]
    def view(m, g):   # what's in this piece, whole, and set where there's room for it
        o = polylabel(g.intersection(sg.box(4, 4, W - 4, 446)), 2.) if g.intersection(sg.box(4, 4, W - 4, 446)).geom_type == 'Polygon' else g.representative_point(); x, y = o.x, o.y; R = max(10., g.exterior.distance(o)); sd = 200 + m * 7; b = lambda k_: tone[m % 10] * k_ + .30 * neb(sd, .25, .013) + stars(1500, sd, 1.25)
        return [lambda: ringed(x, y, R * .46, sd) + .10 + .22 * neb(sd, .2, .012), lambda: .10 + 1.0 * galaxy(x, y, R * 1.5, 28, .56, sd) + .8 * stars(1200, sd, 1.2), lambda: put(b(1.), x + R * .1, y + R * 1.0, R * 1.35, kind='earth', sd=sd), lambda: 1.05 * neb(sd, .52, .014) + stars(1500, sd, 1.3), lambda: put(b(.7), x, y, R * .60, kind='sun', sd=sd), lambda: put(b(1.), x, y, R * .74, kind='rock', sd=sd), lambda: .06 + stars(9000, sd, 1.5), lambda: put(b(1.2), x, y, R * .72, kind='gas', sd=sd), lambda: put(put(b(1.), x - R * .1, y + R * .1, R * .62, kind='earth', sd=sd), x + R * .62, y - R * .56, R * .17, kind='rock', sd=sd + 1), lambda: .30 + .5 * neb(sd, .4, .02) + stars(900, sd, 1.4)][m % 10]()
    gap = np.exp(-np.hypot(X - C[0], (Y - C[1]) * 1.35) / 150); hole = np.zeros((h, w), np.float32); shut = np.zeros((h, w), np.float32); top = np.zeros((h, w), np.float32)
    for m, g in enumerate(sh):
        c = np.array(g.centroid.coords[0]); d = c - C; L_ = np.hypot(*d) + 1e-6; g2 = g.buffer(-(1.1 + 2.0 * math.exp(-L_ / 190)), join_style=2); g2 = max(getattr(g2, 'geoms', [g2]), key=lambda q_: q_.area)
        if g2.is_empty or g2.area < 24: continue
        g2 = sa.translate(sa.rotate(g2, r.normal(0, 1.7), origin='centroid'), *(d / L_ * r.uniform(0, 5))); im = view(m, g2) if g.area > 900 else tone[m % 10] * 1.5 + .06 + .6 * stars(900, 900 + m, 1.1)
        fill = lambda gg: (lambda M: (cv2.fillPoly(M, [(np.array(gg.exterior.coords) * k * 16).astype(np.int32)], 255, cv2.LINE_AA, 4), M)[1].astype(np.float32) / 255)(np.zeros((h, w), np.uint8)); a = fill(g2); shut = np.maximum(shut, fill(g)); hole = np.maximum(hole, a); v = v * (1 - a) + a * np.clip(im * r.uniform(.85, 1.1) + .07 * np.clip(np.sin((X * math.cos(m) + Y * math.sin(m)) * .022 + m * 2.4), 0, 1) ** 4, 0, 1.4); P = np.array(g2.exterior.coords); ccw = g2.exterior.is_ccw
        for p0, p1 in zip(P[:-1], P[1:]):   # its cut edge, bright where it faces the light
            e = p1 - p0; e = e / (np.hypot(*e) + 1e-6); nn = np.array([e[1], -e[0]]) * (1 if ccw else -1); mid = (p0 + p1) / 2; lit_ = .34 + .62 * max(0, nn @ (C - mid) / (np.hypot(*(C - mid)) + 1e-6)) + .20 * max(0, nn @ np.array([-.6, -.8])); near = math.exp(-np.hypot(*(mid - C)) / 420); b_ = float(np.clip(lit_ * (.42 + .75 * near), 0, 1)); T_ = np.zeros((h, w), np.float32); cv2.line(top, tuple((p0 * k * 16).astype(int).tolist()), tuple((p1 * k * 16).astype(int).tolist()), b_, max(1, int(round((1.0 + 1.3 * near) * k))), cv2.LINE_AA, 4)
    v = np.maximum(v * .92, top); leak = np.clip(shut - hole, 0, 1) * (.10 + 1.15 * gap); v = np.maximum(v, leak); P0 = np.array([[J[i, 5] if keep.contains(sg.Point(*J[i, 5])) else J[i, 4], A_[i]] for i in range(n)], dtype=object); hair = np.zeros((h, w), np.float32)
    for p, a in P0:   # hair cracks running on into what hasn't gone yet
        if not (300 < p[0] < 700): continue
        for m in range(5): q_ = p + cis(a + r.normal(0, 13)) * r.uniform(16, 40) * (1.2, .85); cv2.line(hair, tuple((p * k * 16).astype(int).tolist()), tuple((q_ * k * 16).astype(int).tolist()), .62 - .1 * m, max(1, int(k)), cv2.LINE_AA, 4); p = q_
    v = np.maximum(v, hair * (1 - hole)); core = np.exp(-(np.hypot(X - C[0], (Y - C[1]) * 1.15) / 17) ** 1.3); lt = np.maximum(leak, core); v = np.clip(v + core + .40 * blur(lt, 4 * k) + .42 * blur(lt, 16 * k) + .16 * blur(top, 3 * k), 0, 1.1); v = v if q else cv2.resize(v, (W, H), interpolation=cv2.INTER_AREA); return ring(finish(v))

if __name__ == '__main__':
    A = sys.argv[1:]; O = A.pop(0); q = 'q' in A; A = [a for a in A if a != 'q'] or list(CH); os.makedirs(O, exist_ok=True)
    for a in A: t = time.time(); save(CH[a](q), f'{O}/{a}.png'); print(a, round(time.time() - t, 1), 's', flush=True)
