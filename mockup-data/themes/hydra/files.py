# HYDRA's files: the boxes the owner sent back on 31 December 2026, each one now what HYDRA would have on that person ("every hydra box should have the idea in mind of this is a file on this person"). Drawn with people.py's tools, plus words, solid marks and a few green or blue lines.
# FONT: Share Tech Mono (OFL), the pad's own. python people.py OUTDIR id...
from people import *
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); MK = json.load(open(HERE + '/marks.json')); TTF = os.environ.get('HYTTF', '/tmp/claude-0/s/012384828940/scratchpad/ttf'); _F = {}
GREEN = (.30, 1., .36); BLUE = (.35, .62, 1.)
def font(h, f='ShareTechMono'): return _F.setdefault((h, f), ImageFont.truetype(f'{TTF}/{f}.ttf', int(h * Z)))
def wide(t, h, sp=1.5): return sum(font(h).getlength(c) / Z + sp for c in t) - sp
def words(s, x, y, t, h=27, k=.62, ch=1, sp=1.5, at='l', clear=.0):   # set in light; y is the middle of the capitals; what's under it goes out first
    w = wide(t, h, sp); x = x - (w if at == 'r' else w / 2 if at == 'm' else 0); i = Image.new('L', (int((w + 12) * Z), int(h * 1.5 * Z)), 0); d = ImageDraw.Draw(i); q = 4 * Z
    for c in t: d.text((q, h * .75 * Z), c, font=font(h), fill=255, anchor='lm'); q += font(h).getlength(c) + sp * Z
    a = np.asarray(i, np.float32) / 255; X, Y = int(round((x - 4) * Z)), int(round((y - h * .72) * Z)); x0, y0 = max(X, 0), max(Y, 0); a = a[y0 - Y:, x0 - X:][:H * Z - y0, :W * Z - x0]; b = s.B[:, y0:y0 + a.shape[0], x0:x0 + a.shape[1]]
    if clear is not None: m = np.zeros((H * Z, W * Z), np.float32); cv2.rectangle(m, (int((x - 8) * Z), int((y - h * .55) * Z)), (int((x + w + 8) * Z), int((y + h * .55) * Z)), 1, -1); s.B *= 1 - m * (1 - clear)
    b[ch] += a * k; return x + w
def lead(s, p, *Q, k=.75, dot=4.5): P = np.array([p, *Q], float); s.seg2(P[:-1], P[1:], k, 1); s.ring(P[0], dot, k * 1.1, 1, n=40); s.ring(P[0], dot * .45, k * 1.4, 1, n=30)   # a pale line from the thing to its word
def row(s, x, y, a, b=None, h=27, w=0, k=.62): x1 = words(s, x, y, a, h, k * .62, 0); return words(s, x + (w or x1 - x + h * .5), y, b, h, k) if b is not None else x1   # a name in red, what it says in white
def bar(s, x, y, w, h, k=.5, ch=0): s.B[ch, int(y * Z):int((y + h) * Z), int(x * Z):int((x + w) * Z)] += k * .4
def mask(polys): m = np.zeros((H * Z, W * Z), np.uint8); cv2.fillPoly(m, [np.round(np.asarray(p, float) * Z * 16).astype(np.int32) for p in polys], 1, cv2.LINE_8, 4); return m > 0
def put(k, c, q, mid=(32, 32), rot=0): u = R(rot); M = np.array([[math.cos(u), -math.sin(u)], [math.sin(u), math.cos(u)]]); return [(np.array(p, float) - mid) @ M.T * q + c for p in MK[k]]   # one of the app's marks, flat
def line(s, polys, k=1.5, ch=0, wd=.8):   # its outline, as thick as wd each way
    for p in polys:
        p = np.asarray(p, float); q = np.vstack([p, p[:1]])
        for e in np.linspace(-wd, wd, max(1, int(wd * 3) + 1)): s.seg2(q[:-1] + (e, 0), q[1:] + (e, 0), k * .5, ch); s.seg2(q[:-1] + (0, e), q[1:] + (0, e), k * .5, ch)
def hatch(s, m, gap=5., k=.5, ch=0, ang=0, ph=0):   # ruled across, only inside it
    yy, xx = np.mgrid[0:H * Z, 0:W * Z] / Z; v = yy * math.cos(R(ang)) + xx * math.sin(R(ang)) + ph; s.B[ch] += m * k * .4 * np.clip(1 - np.abs((v % gap) - gap / 2) * 1.7, 0, 1)
def solid(s, polys, z0, z1, k=1.5, step=1, fill=.0, back=.4, wall=.3, ch=0):   # a mark with thickness: its back, its walls, then its face over them. polys in space units, x and y
    P = [np.column_stack([np.asarray(p, float), np.full(len(p), 0.)]) for p in polys]
    for p in P: a = p + (0, 0, z0); b = p + (0, 0, z1); s.path(a, k * back, ch, True); s.seg(a[::step], b[::step], k * wall, ch)
    F = [s.pr(p + (0, 0, z1))[0] for p in P]; m = mask(F); s.B[:, m] *= .0
    if fill: hatch(s, m, 5, fill, ch)
    line(s, F, k, ch); return F, m
def space(k, q, mid=(32, 32)): return [(np.array(p, float) - mid) * (q, -q) for p in MK[k]]

def avengers(s):   # their mark, and the six of them ranked by how much trouble each one is
    s.cam(-24, 7, 0, (0, 0, 8), 1010, (W * .765, H * .475)); a = np.linspace(0, TAU, 200)
    solid(s, space('avengers1', .0505), -.34, .06, 1.7, 5, .34, .34, .22)
    c = np.array((W * .765, H * .475)); s.ring(c, 208, .5); s.ticks(c, 208, 214, 120, .45); [s.ring(c, 211, 2.4, 0, q - 9, q + 9) for q in (0, 90, 180, 270)]
    for i, (n, v) in enumerate((('THOR', 10), ('BANNER', 10), ('STARK', 9), ('ROGERS', 8), ('ROMANOFF', 7), ('BARTON', 6))):
        y = 30 + i * 37; words(s, 352, y, n, 25, .55)
        for j in range(10): bar(s, 482 + j * 11.5, y - 8, 7.5, 15, (1.5 if j < v else .16))
def cap(s):   # every round fired at him, and where it went
    s.cam(0, 0, 0, (0, 0, 7), 1000, (W * .635, H * .44)); r0 = 1.10; n = np.array((.66, .10, .74)); n /= np.linalg.norm(n); u = np.cross((0, 1, 0), n); u /= np.linalg.norm(u); v = np.cross(n, u); at = lambda q, t, o=0: q * r0 * (np.cos(t)[..., None] * u + np.sin(t)[..., None] * v) + n * (o + .17 * r0 * (1 - q * q))[..., None] if np.ndim(q) else q * r0 * (np.cos(t)[..., None] * u + np.sin(t)[..., None] * v) + n * (o + .17 * r0 * (1 - q * q)); a = np.linspace(0, TAU, 260); r = s.r
    s.path(at(1., a) - n * .10, .7); s.shut(at(1., a), .0)
    for q, k in ((1., 2.), (.975, .8), (.78, 1.6), (.76, .6), (.56, 1.6), (.54, .6), (.35, 1.8)): s.path(at(q, a), k)
    for q in np.r_[np.arange(.79, .97, .018), np.arange(.37, .54, .018)]: s.path(at(q, a), .30)
    S = star(.33); P = np.array([at(np.hypot(*p) / 1., np.array(math.atan2(p[1], p[0]))) + n * .004 for p in S]); s.path(P, 2.1, 0, True); [s.seg([at(0., np.array(0.)) + n * .03], [p], .8) for p in P]
    hits = [(.90, 80), (.66, 118), (.88, 28), (.60, 58), (.30, 98), (.70, -8), (.92, -34), (.44, -52), (.16, 10), (.74, -76), (.90, -104), (.90, 150), (.62, 170), (.36, 196)]
    for i, (q, t) in enumerate(hits):
        t = np.array(R(t)); p = at(q, t); e = math.cos(t) * u + math.sin(t) * v; m = n + .34 * q * e; m /= np.linalg.norm(m); d = np.array((-.985, .0, -.17 + .02 * r.normal())); d /= np.linalg.norm(d); o = d - 2 * (d @ m) * m; L = 2.4 + r.uniform(0, .7); k = np.linspace(1., .0, 40) ** .8
        s.seg([p - d * 4.2], [p], .42, 0, (16, 10)); s.path(p + o * np.linspace(0, L, 40)[:, None], 1.7 * k); s.path(p + o * np.linspace(0, L, 40)[:, None] + (0, .006, 0), 1.2 * k)
        g = s.pr([p])[0][0]; s.splat(g + r.normal(0, 1, (60, 2)) * 1.7, 1.1, 1); [s.seg2([g], [g + np.array((math.cos(w), math.sin(w))) * r.uniform(5, 13)], .8, 1) for w in r.uniform(0, TAU, 6)]
    x = 352; row(s, x, 148, 'FIRED', '14', 27, 130); row(s, x, 182, 'THROUGH', '0', 27, 130)
def mjol(s, T, k=1.):   # the hammer, anywhere: T puts its own space (head in the middle, handle down) into the picture's
    a, b, c, e = .86, .42, .42, .13; D = lambda P: T(np.asarray(P, float)); N = lambda v: ((T(np.asarray(v, float)) - T(np.zeros(3))) @ s.M.T)[..., 2]
    O = lambda x, q: np.array([(x, y * b * q, z * c * q) for y, z in ((-1, -.58), (-.58, -1), (.58, -1), (1, -.58), (1, .58), (.58, 1), (-.58, 1), (-1, .58))])
    y = np.linspace(-b, -b - 1.02, 60); tube(s, D(np.stack([0 * y, y, 0 * y], 1)), .074 + .006 * np.sin(np.arange(60) * 1.6), 20, .9 * k, .55 * k, 6, .0); yb = -b - 1.02; tube(s, D([(0, yb, 0), (0, yb - .05, 0), (0, yb - .10, 0)]), (.10, .12, .08), 20, 1.4 * k, .9 * k, 6)
    S = [O(-a - e, .70), O(-a, 1), O(-a + .12, 1.), O(a - .12, 1.), O(a, 1), O(a + e, .70)]; q = s.pr(D(np.vstack(S)))[0]; s.shut(cv2.convexHull(q.astype(np.float32))[:, 0], .0, True)
    def face(P, w):
        P = np.array(P); n = np.cross(P[1] - P[0], P[2] - P[0]); n = n * np.sign(n @ P.mean(0)); 
        if N(n) > 0: s.path(D(P), w * k, 0, True); return True
    for A, C in zip(S, S[1:]):
        for i in range(8): face((A[i], A[(i + 1) % 8], C[(i + 1) % 8], C[i]), 1.2)
    face(S[0], 1.8); face(S[-1], 1.8)
    for x in np.linspace(-a + .12, a - .12, 64):
        P = O(x, 1.)
        for i in range(8):
            A, B = P[i], P[(i + 1) % 8]; n = np.cross(B - A, (1, 0, 0)); n = n * np.sign(n @ ((A + B) / 2 * (0, 1, 1)))
            if N(n) > 0: s.seg(D([A]), D([B]), .15 * k)
    if N((0, 0, 1)) > 0:
        f = lambda x, y: np.stack([x, y * b, np.full(np.shape(x), c + .003)], -1); t = np.linspace(0, TAU, 80)
        for q in (.60, .53): s.path(D(f(.30 * q / .52 * np.cos(t) * 1.1, q * np.sin(t))), 1.3 * k)
        for i in range(3): g = i * TAU / 3 + math.pi / 2; s.path(D(f(.10 * math.cos(g) + .15 * np.cos(t), (.08 * math.sin(g) + .13 * np.sin(t)) / b)), 1.2 * k)
    return D([(0, yb - .10, 0), (0, yb, 0), (0, -b - .55, 0)])
def thor(s):   # where it came down, and everything they've hitched to it since
    s.cam(-20, 15, 0, (0, .02, 7), 1010, (W * .735, H * .47)); r = s.r; a = np.linspace(0, TAU, 260); g = lambda q: -1.18 + .34 * np.exp(-((q - 2.05) / .42) ** 2) - .10 * np.exp(-(q / 1.3) ** 2)
    for q in np.r_[np.arange(.55, 3.6, .15)]: P = np.stack([q * np.cos(a), g(q) + .03 * np.sin(a * 7 + q * 3) * (q > .9), q * np.sin(a)], 1); s.path(P, .42 * np.exp(-max(0, q - 2.2) / .8) * (.55 + .45 * np.sin(a)))
    for t in np.arange(0, TAU, TAU / 60): q = np.linspace(.6, 3.3, 40); s.path(np.stack([q * np.cos(t), g(q), q * np.sin(t)], 1), .24 * np.exp(-np.maximum(0, q - 2.2) / .8))
    T = lambda P: P * (1, -1, -1) @ np.array([[math.cos(.12), 0, math.sin(.12)], [0, 1, 0], [-math.sin(.12), 0, math.cos(.12)]]) + (0, -.80, 0)
    top = None; Q = T(np.array([(0, -.42 - 1.02 - .10, 0), (0, -.42 - .82, 0)])); A = [(-3.05, .30, .75), (3.05, .42, .55), (-2.65, .62, -1.6), (2.75, .72, -1.5)]
    for e in A[2:]: L = np.linspace(Q[1], e, 90); [s.path(L + (0, .018 * math.sin(p), .018 * math.cos(p)), .55) for p in (0, 2, 4)]
    mjol(s, T, 1.05)
    for e in A[:2]:
        L = np.linspace(Q[1], e, 200); w = np.arange(200) * .9
        for p in (0, 2.1, 4.2): s.path(L + np.stack([0 * w, .024 * np.sin(w + p), .024 * np.cos(w + p)], 1), .75)
    for y in (-.02, .02, .06): s.path(np.stack([.115 * np.cos(a), Q[1][1] + y + 0 * a, .115 * np.sin(a)], 1), 1.3)
    c = s.pr(Q[:1])[0][0]; bolt(s, c + (118, -150), c, 3., .17, 0, 6); bolt(s, c + (118, -150), c, 1.4, .17, 1, 6); bolt(s, c + (-40, -140), c + (2, 0), 1.3, .2, 0, 6); s.splat(c + r.normal(0, 1, (500, 2)) * 7, 1.1)
    for p in s.pr(T(np.array([(-.7, .1, .42), (.3, .3, .42), (.8, -.2, .42), (-.2, -.3, .42)])))[0]: bolt(s, p, p + r.normal(0, 26, 2), 1., .25, 0, 4)
    x = 352; row(s, x, 40, 'PULL', '160 T', 27, 100); row(s, x, 74, 'MOVED', '0', 27, 100)
def widow(s):   # what the Red Room had on her, let out for anyone to read
    r = s.r; c = np.array((W * .745, H * .465)); q = 172; y = np.linspace(-1, 1, 80); w = lambda v: .10 + .66 * np.abs(v) ** 1.16; L = np.stack([-w(y), y], 1); hg = [np.vstack([L, L[::-1] * (-1, 1)]) * q + c]; m = mask(hg); I = Image.new('L', (W * Z, H * Z), 0); d = ImageDraw.Draw(I); f = font(17); cw = f.getlength('0'); G = '0123456789ABCDEF'
    for j, yy in enumerate(np.arange(10, H, 17.4)):
        x = 330 * Z
        while x < W * Z:
            n = int(r.integers(2, 9)); t = ''.join(r.choice(list(G), n)); b = int(r.uniform(120, 255))
            if r.random() < .10: d.rectangle((x, (yy - 6) * Z, x + n * cw, (yy + 6) * Z), fill=int(b * .8))
            else: d.text((x, yy * Z), t, font=f, fill=b, anchor='lm')
            x += (n + 1) * cw
    a = np.asarray(I, np.float32) / 255; yy, xx = np.mgrid[0:H * Z, 0:W * Z] / Z; far = np.clip((xx - 330) / 170, 0, 1) * np.exp(-((xx - c[0]) / 330) ** 2) * np.clip(1.25 - yy / 330, .12, 1); s.B[0] += np.where(m, a * .62, a * .062 * far); s.B[1] += np.where(m, a * .10, 0)
    line(s, hg, 2.2, 0, 1.6); line(s, [(p - c) * (1.10, 1.045) + c for p in hg], .7, 0, .4)
def hulk(s):   # his heart rate, up to the beat this screen didn't survive
    r = s.r; x = np.linspace(0, W, 6000); y = np.zeros(6000); b = W * .10
    while b < W + 40: u = np.clip((b - W * .30) / (W * .66), 0, 1); k = .24 + 2.3 * u ** 1.7; gap = 104 - 66 * u; [y.__iadd__(h * k * np.exp(-((x - b - d * (.5 + .5 * gap / 104)) / (q * (.55 + .45 * gap / 104))) ** 2)) for d, h, q in ((-26, 10, 8), (-8, -14, 3.2), (0, 96, 3.8), (9, -44, 3.6), (31, 16, 11))]; b += gap
    yb = H * .60; P = np.stack([x, yb - y], 1); u = np.clip((x - W * .2) / (W * .8), 0, 1); k = .25 + 1.5 * u ** 1.3; g0 = np.clip((x - W * .755) / 60, 0, 1)
    for ch, w in ((0, 1 - g0), (2, g0 * 1.25)):
        [s.seg2(P[:-1] + (0, g), P[1:] + (0, g), (k * w)[:-1], ch) for g in (-1.1, -.5, 0, .5, 1.1)]
        for j, g in enumerate((5, 11, 19, 30)): s.seg2(P[:-1] + (g * .5, g), P[1:] + (g * .5, g), (k * w)[:-1] * (.34, .22, .13, .07)[j], ch)
    for yy in range(18, H, 24): s.seg2([(0, yy)], [(W, yy)], .11)
    for xx in range(0, W, 24): s.seg2([(xx, 0)], [(xx, H)], .11)
    X = W * .555; c = np.array((X + 164, 72)); t = np.linspace(0, TAU, 80); h = np.stack([16 * np.sin(t) ** 3, -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))], 1) * 1.05 + c
    # the glass: broken from the top of the beat that did it. every piece has slipped a little, and what was on it with it
    o = np.array((W * .868, H * .30)); n = 15; A = np.sort((np.arange(n) + r.uniform(-.32, .32, n)) * TAU / n); RR = [0, 46, 112, 205, 330, 640]; J = {}
    pt = lambda i, j: J.setdefault((i % n, j), o + (RR[j] * r.uniform(.84, 1.16) if j else 0) * np.array((math.cos(A[i % n] + r.normal(0, .045)), math.sin(A[i % n] + r.normal(0, .045))))); B = s.B.copy()
    for i in range(n):
        for j in range(5):
            if j == 0: q = [o, pt(i, 1), pt(i + 1, 1)]
            else: q = [pt(i, j), pt(i, j + 1), pt(i + 1, j + 1), pt(i + 1, j)]
            m = mask([q]); f = (1.7, 1.3, .8, .12, 0)[j]; dx, dy = (r.normal(0, 7 * f, 2) * Z).astype(int); s.B[:, m] = np.roll(np.roll(B, dy, 1), dx, 2)[:, m] * r.uniform(.62, 1.18)
    for i in range(n):
        for j in range(5):
            a, b = (o if j == 0 else pt(i, j)), pt(i, j + 1); k = 1.35 * (1 - j / 5.6)
            if j >= 3 and i % 2: continue
            [s.seg2([a + (e, 0)], [b + (e * .3, 0)], k, 1) for e in (0, .7 if j < 2 else 0)]
            if j and j < 3: s.seg2([pt(i, j)], [pt(i + 1, j)], .95 * (1 - j / 7), 1)
    s.splat(o + r.normal(0, 1, (900, 2)) * 7, .5, 1); s.shut([(X, 26), (X + 196, 26), (X + 196, 118), (X, 118)], .0, True); s.seg2([(X, 26), (X + 196, 26), (X + 196, 118), (X, 118)], [(X + 196, 26), (X + 196, 118), (X, 118), (X, 26)], .7); digits(s, X + 24, 45, '200', 54, .8); s.seg2(h[:-1], h[1:], 1.5)
    return dict(tint=((1., .055, .035), (.80, 1., .80), GREEN))
def fury(s):   # the one part of him anyone agrees on, lifted off a scan of his face, and the rest of the page
    s.cam(-19, 7, 0, (.0, .0, 7), 1010, (W * .765, H * .505)); q = .0385; o = np.array((33.5, 32.)); r = s.r
    zf = lambda x, y: 1.02 * np.sqrt(np.maximum(0, 1 - np.abs(x / 1.34) ** 2.1 - np.abs(y / 2.1) ** 2.2)); up = lambda P, d=0.: np.column_stack([P, zf(*np.asarray(P).T) + d]); em = lambda p: (np.vstack([p, p[:1]]) - o) * (q, -q)
    def dens(p, n=6): p = np.asarray(p, float); t = np.linspace(0, len(p) - 1, (len(p) - 1) * n + 1); return np.stack([np.interp(t, range(len(p)), p[:, k]) for k in (0, 1)], 1)
    fade = lambda x, y: np.clip(1.28 - np.hypot(x / 1.02, y / 1.02), 0, 1) ** 1.1
    for y in np.arange(-1.2, 1.21, .060): x = np.linspace(-1.22, 1.22, 200); s.path(up(np.stack([x, 0 * x + y], 1)), .72 * fade(x, y))
    for x in np.arange(-1.2, 1.21, .060): y = np.linspace(-1.2, 1.2, 200); s.path(up(np.stack([0 * y + x, y], 1)), .52 * fade(x, y))
    F = lambda k, d=0.: [up(dens(em(np.array(p, float))), d) for p in MK[k]]
    for k, d, w, h in (('strap', .03, 1.3, .07), ('fury1', .0, 1.3, .62), ('fury8', .09, 2.0, .05)):
        if k == 'strap':   # right round his head, not just to the edge of the drawing
            sl = -.24; ang = np.linspace(-math.pi * .62, math.pi * .62, 260); Y = lambda x: (32. - 24.1 - .0) * q * .92 - sl * x * 0 + (x + .10) * .235; R1 = lambda e: np.stack([1.36 * np.sin(ang), Y(1.36 * np.sin(ang)) + e, 1.05 * np.cos(ang)], 1); T0, T1 = s.pr(R1(.085))[0], s.pr(R1(-.085))[0]; fr = (R1(0) * (1, 0, 1) @ s.M.T)[:, 2] > -.05; P = [np.vstack([T0[fr], T1[fr][::-1]])]
        else: P = [s.pr(p)[0] for p in F(k, d)]
        m = mask(P); s.B[:, m] = 0; line(s, P, w, 0, .5); s.B[0] += m * h; s.B[1] += m * h * (.34 if k == 'fury1' else 0)
        if k == 'strap': [s.seg2(T0[i:i + 1], T1[i:i + 1], .34) for i in range(0, 260, 2) if fr[i]]
        if k == 'fury8':
            hatch(s, m, 4.2, .42); c = np.array(MK[k][0], float).mean(0)
            for e, w2, dash in ((.90, 1.0, (5, 5)), (.80, .5, None)): p = up(dens(em(c + (np.array(MK[k][0], float) - c) * e)), d); s.path(p, w2, 0, False, dash) if dash else s.path(p, w2)
    x = 352; row(s, x, 124, 'CLEARANCE', '10', 27, 166); row(s, x, 158, 'LAST SEEN', None); bar(s, x + 166, 147, 96, 21, 1.2); row(s, x, 192, 'TRUSTS', 'NO ONE', 27, 166)
def carrier(s):   # what S.H.I.E.L.D. built, and where it can be hurt
    s.B *= 0; people_carrier(s); s.B[1] *= 0; B = s.B.copy(); s.B[:] = np.roll(np.roll(B, -50 * Z, 1), -34 * Z, 2); s.B[:, -50 * Z:] = 0; s.B[:, :, -34 * Z:] = 0
    P = lambda *p: s.pr([p])[0][0] + (-34, -50)
    p = P(.40, .60, -.46); lead(s, p + (-6, 4), p + (-54, -30), (p[0] - 74, p[1] - 30)); words(s, p[0] - 84, p[1] - 30, 'BRIDGE', 25, .55, 1, at='r')
    p = P(-.45, .02, 1.75); lead(s, p, p + (-40, -44), p + (-66, -44)); words(s, p[0] - 76, p[1] - 44, 'FLIGHT DECK', 25, .55, 1, at='r')
    p = P(-1.02, -.10, 1.02) if s.M[2, 0] < 0 else P(1.02, -.10, 1.02); s.lock(p, 62, 1.1); words(s, p[0] + 98, p[1] + 18, 'WEAK POINT', 25, .62, 1, clear=.0)
def carol(s):   # the star she wears, and three of them who won't stay in one place
    r = s.r; c = np.array((W * .745, H * .50)); x = np.linspace(330, W + 30, 900); u = (x - c[0]) / 210; T = [(x, c[1] + (30 + 66 * np.exp(-(u * .9) ** 2)) * np.sin(u * 2.35 + p)) for p in (0, TAU / 3, 2 * TAU / 3)]
    z = [np.cos(u * 2.35 + p) for p in (0, TAU / 3, 2 * TAU / 3)]; fade = np.clip((x - 330) / 200, 0, 1)
    for i in range(3):   # all three braided together, changing places at every crossing
        P = np.stack(T[i], 1); k = (fade * (.80 + .35 * z[i]))[:-1]
        for e, w in ((-1.6, .7), (-.8, 1), (0, 1.3), (.8, 1), (1.6, .7)): s.seg2(P[:-1] + (0, e), P[1:] + (0, e), k * w)
        n = 1600; j = r.integers(0, 899, n); s.splat(P[j] + r.normal(0, 1, (n, 2)) * 6, .5 * fade[j])
    for i in range(420): t = r.uniform(0, TAU); e = np.array((math.cos(t), math.sin(t))); v = 90 + r.gamma(1.5, 24); s.seg2([c + e * v], [c + e * (v + r.gamma(1.6, 20))], .55 * math.exp(-(v - 90) / 60))
    q = 6.7; O = put('hala5', c, q); s.B[:, mask(O)] *= 0; hatch(s, mask(put('hala7', c, q)), 5, .95, 0, 90); hatch(s, mask(put('hala8', c, q)), 6, .22, 0, 0); line(s, O, 2.2, 0, 1.4); line(s, put('hala7', c, q), .9, 0, .4); s.splat(c + r.normal(0, 1, (500, 2)) * 5, .9)
    for i, X in enumerate((1068, 588, 480)):
        j = int(np.argmin(np.abs(x - X))); s.lock((x[j], T[i][1][j]), 24, 1.1)
    x0 = 352; words(s, x0, 34, 'ENERGY', 27, .40, 0)
    for j in range(16): bar(s, x0 + 104 + j * 13, 23, 8.5, 22, 1.5)
    s.seg2([(x0 + 104 + 12 * 13 - 2.5, 14)], [(x0 + 104 + 12 * 13 - 2.5, 54)], 1.4, 1); words(s, x0 + 104 + 12 * 13 + 66, 34, 'OFF SCALE', 27, .62)
def spiderman(s):   # what he leaves behind, and the only name they have
    s.cam(26, 6, 0, (0, 0, 7), 1000, (W * .735, H * .45)); r = s.r; n = 16; A = np.arange(n) * TAU / n + r.uniform(-.09, .09, n) + .1; pt = lambda i, q: np.array((q * math.cos(A[i % n]) * 1.05, q * math.sin(A[i % n]), -.55 + .05 * q * q))
    for i in range(n): L = np.array([pt(i, q) for q in np.linspace(.0, 4.2, 40)]); s.path(L, np.linspace(1.5, .8, 40)); s.path(L + (0, .008, 0), .6)
    for j, q in enumerate(np.r_[np.arange(.22, 2.9, .22)]):
        for i in range(n):
            a, b = pt(i, q * r.uniform(.96, 1.04)), pt(i + 1, q * r.uniform(.96, 1.04)); v = np.linspace(0, 1, 16)[:, None]; m = (a + b) / 2 * (.84, .84, 1); s.path((1 - v) ** 2 * a + 2 * v * (1 - v) * m + v ** 2 * b, .80 * math.exp(-q / 2.6))
    sp = space('spider0', .0425); F = [s.pr(np.column_stack([p, np.full(len(p), .28)]))[0] for p in sp]; halo = cv2.dilate(mask(F).astype(np.uint8), np.ones((15, 15), np.uint8)) > 0; s.B[:, halo] *= .10; solid(s, sp, .02, .28, 2.0, 3, .95, .8, .55)
    x = 352; row(s, x, 166, 'NAME', 'UNKNOWN', 27, 86); row(s, x, 200, 'AREA', 'QUEENS', 27, 86)
def strange(s):   # the window of the New York Sanctum, straight on, line for line (owner: "Look at the original shield emblem. They don't match")
    s.cam(0, 0, 0, (0, 0, 7), 1000, (W * .80, H * .455)); r = s.r; q = .0432; c = np.array(s.c); a = np.linspace(0, TAU, 400)
    for e in np.linspace(0, 1, 26): z = -1.3 * e; s.path(np.stack([1.40 * np.cos(a), 1.40 * np.sin(a), 0 * a + z], 1), .16 + .5 * (e in (0, 1)))
    s.seg([(1.40 * math.cos(t), 1.40 * math.sin(t), 0) for t in np.arange(0, TAU, TAU / 72)], [(1.40 * math.cos(t), 1.40 * math.sin(t), -1.3) for t in np.arange(0, TAU, TAU / 72)], .26)
    G = [s.pr(np.column_stack([p, np.zeros(len(p))]))[0] for p in space('agamotto1', q)]; B = [s.pr(np.column_stack([p, np.zeros(len(p))]))[0] for p in space('agamotto2', q)]; m = mask(B); s.shut(np.stack([1.36 * np.cos(a), 1.36 * np.sin(a), 0 * a], 1), .0); s.B[0] += mask(G) * .13
    yy, xx = np.mgrid[0:H * Z, 0:W * Z] / Z; d = np.hypot(xx - c[0], yy - c[1]); s.B[0] += (d < 196) * .10 * np.exp(-(d / 95) ** 2)
    s.B[:, m] *= 0; hatch(s, m, 4.6, .55, 0, 45); line(s, B, 2.0, 0, 1.); s.ring(c, 209, .6); s.ticks(c, 209, 216, 96, .5)
def book(s, T, k=1.):   # a red book with a star on it
    w, h, d = .62, .86, .13; D = lambda P: T(np.asarray(P, float)); rc = lambda w, h, z: np.array([(-w, -h, z), (w, -h, z), (w, h, z), (-w, h, z)])
    s.shut(cv2.convexHull(s.pr(D(np.vstack([rc(w, h, d), rc(w, h, -d)])))[0].astype(np.float32))[:, 0], .0, True); s.path(D(rc(w, h, -d)), .5 * k, 0, True)
    for y in (-h, h): s.seg(D([(-w, y, d), (w, y, d)]), D([(-w, y, -d), (w, y, -d)]), 1.1 * k)
    [s.path(D([(w - .03, -h + .03, z), (w - .03, h - .03, z)]), .45 * k) for z in np.linspace(-d + .03, d - .03, 9)]; [s.path(D([(-w + .02, h - .03, z), (w - .03, h - .03, z)]), .40 * k) for z in np.linspace(-d + .03, d - .03, 9)]
    s.shut(D(rc(w, h, d)), .0); s.path(D(rc(w, h, d)), 2. * k, 0, True); s.path(D(rc(w - .07, h - .07, d)), .6 * k, 0, True); s.seg(D([(-w + .13, -h, d)]), D([(-w + .13, h, d)]), .9 * k)
    S = star(.36); P = [s.pr(D(np.column_stack([S[:, 0] + .06, S[:, 1] + .02, np.full(10, d)])))[0]]; hatch(s, mask(P), 4.2, 1.5); line(s, P, 1.6, 0, .8)
def wings(s, T, k=1.):   # the EXO-7, open
    D = lambda P: T(np.asarray(P, float)); r = s.r
    for g in (-1, 1):
        J = smooth([(.17, .16), (.62, .44), (1.12, .42), (1.70, .20)], 60); arm = lambda u: J[int(round(u * 59))]
        for i in range(17):   # the longest plates at the wrist, turning down toward the pack
            u = 1 - i / 16; p = arm(.10 + .90 * u); t = R(-94 + 78 * u ** 1.25); L = .46 + .82 * u ** .85 - .16 * max(0, u - .85) / .15; w = .052; e = np.array((math.cos(t), math.sin(t))); n = np.array((-e[1], e[0])); q = np.array([p + n * w, p + e * L * .82 + n * w * 1.1, p + e * L, p + e * L * .93 - n * w * 1.1, p - n * w]); z = -.02 * i - .10 * u ** 2
            V = np.column_stack([q[:, 0] * g, q[:, 1], np.full(5, z)]); s.shut(D(V), .0); s.path(D(V), 1.25 * k, 0, True); C = np.array([p, p + e * L * .97]); s.path(D(np.column_stack([C[:, 0] * g, C[:, 1], np.full(2, z)])), .45 * k)
            Q = [s.pr(D(np.column_stack([np.array([p + e * L * .70 + n * w, p + e * L * .82 + n * w * 1.1, p + e * L, p + e * L * .93 - n * w * 1.1, p + e * L * .70 - n * w])[:, 0] * g, np.array([p + e * L * .70 + n * w, p + e * L * .82 + n * w * 1.1, p + e * L, p + e * L * .93 - n * w * 1.1, p + e * L * .70 - n * w])[:, 1], np.full(5, z)])))[0]]; hatch(s, mask(Q), 3.6, .9 * k)
        th = np.linspace(.085, .035, 60); N = np.gradient(J, axis=0); N = np.stack([-N[:, 1], N[:, 0]], 1) / np.linalg.norm(N, axis=1)[:, None]; A = np.vstack([J + N * th[:, None], (J - N * th[:, None])[::-1]]); V = np.column_stack([A[:, 0] * g, A[:, 1], np.full(120, .06)]); s.shut(D(V), .0); s.path(D(V), 1.7 * k, 0, True); V = np.column_stack([J[:, 0] * g, J[:, 1], np.full(60, .06)]); s.path(D(V), .6 * k)
        for u in (.0, .36, .70): c = arm(u); a = np.linspace(0, TAU, 40); s.path(D(np.stack([(c[0] + .055 * np.cos(a)) * g, c[1] + .055 * np.sin(a), 0 * a + .07], 1)), 1.4 * k)
    B = np.array([(-.17, .34), (.17, .34), (.21, .12), (.15, -.42), (.06, -.52), (-.06, -.52), (-.15, -.42), (-.21, .12)]); V = np.column_stack([B, np.full(8, .10)]); s.shut(D(V), .0); s.path(D(V), 2. * k, 0, True); s.path(D(V * (.72, .78, 1)), .8 * k, 0, True); [s.path(D([(-.09, y, .10), (.09, y, .10)]), .8 * k) for y in (-.30, -.24, -.18)]
    for g in (-1, 1): a = np.linspace(0, TAU, 40); s.path(D(np.stack([g * .07 + .045 * np.cos(a), .16 + .045 * np.sin(a), 0 * a + .10], 1)), 1.2 * k)
def bucky(s):   # the two of them: the one they made, by the book he was run from, and the one they'd have liked to
    s.cam(24, 8, 4, (0, 0, 7), 1000, (446, 116)); book(s, lambda P: P * .80)
    s.cam(-9, -6, -5, (0, 0, 7), 1000, (832, 104)); wings(s, lambda P: P * (.80, .92, .9))
    words(s, 446, 246, 'ASSET', 26, .62, at='m'); c = (832, 108); s.lock(c, 58, 1.); words(s, 832, 246, 'TARGET', 26, .62, at='m')
def loki(s):   # what he left behind, and what he was picked up with
    kw = people_loki(s, (-20, 5, -66, (.0, .0, 6), 640, (560, 176)))
    s.cam(-26, 10, 5, (0, 0, 7), 1000, (W * .835, H * .48)); w, h, d = .84, 1.13, .16; a = np.linspace(0, TAU, 60)
    def rr(w, h, q, z): P = [np.stack([sx * (w - q) + q * np.cos(t), sy * (h - q) + q * np.sin(t)], 1) for sx, sy, t in ((1, 1, np.linspace(0, math.pi / 2, 12)), (-1, 1, np.linspace(math.pi / 2, math.pi, 12)), (-1, -1, np.linspace(math.pi, 1.5 * math.pi, 12)), (1, -1, np.linspace(1.5 * math.pi, TAU, 12)))]; P = np.vstack(P); return np.column_stack([P, np.full(len(P), z)])
    s.shut(cv2.convexHull(s.pr(np.vstack([rr(w, h, .16, d), rr(w, h, .16, -d)]))[0].astype(np.float32))[:, 0], .0, True); s.path(rr(w, h, .16, -d), .6, 0, True); s.seg(rr(w, h, .16, -d)[::2], rr(w, h, .16, d)[::2], .5); s.shut(rr(w, h, .16, d), .0); s.path(rr(w, h, .16, d), 2., 0, True); s.path(rr(w - .06, h - .06, .13, d), .6, 0, True)
    at = lambda P: s.pr(np.column_stack([np.asarray(P, float), np.full(len(P), d + .002)]))[0]; sc = rr(.70, .66, .07, d); sc[:, 1] += .32; s.path(sc, 1.5, 0, True); m = mask([s.pr(sc)[0]])
    for y in np.arange(-.32, .97, .034): q = at([(-.68, y), (.68, y)]); s.seg2(q[:1], q[1:], .16)
    for y in (.72, -.10): q = at([(-.66, y), (.66, y)]); s.seg2(q[:1], q[1:], .9, 1, (7, 5))   # the two lines it isn't meant to cross, and it crossing one
    X = np.linspace(-.66, .66, 200); y = .31 + .035 * np.sin(X * 9); q = at(np.stack([X, y], 1)); [s.seg2(q[:-1] + (0, e), q[1:] + (0, e), 1.3) for e in (-1., 0, 1.)]
    for x0, x1, y1, k in ((-.30, .60, .93, 1.2), (.0, .62, .57, .9), (.14, .64, .05, .9)): u = np.linspace(0, 1, 80); q = at(np.stack([x0 + (x1 - x0) * u, .31 + .035 * math.sin(x0 * 9) + (y1 - .31) * u ** 1.9 * (3 - 2 * u) / 1.], 1)); q = q[np.arange(80) < 80]; [s.seg2(q[:-1] + (0, e), q[1:] + (0, e), k * .7) for e in (-.7, .7)]
    P = lambda q, mid, z=d: [np.column_stack([(np.array(p) - 32) * (q, -q) + mid, np.full(len(p), z)]) for p in MK['tva0']]; T = [s.pr(p)[0] for p in P(.0092, (0, -.72))]; hatch(s, mask(T), 3.6, 1.3); line(s, T, 1.2, 0, .4)
    for g in (-1, 1):
        for y in (-.62, -.82): s.path(np.stack([g * .50 + .075 * np.cos(a), y + .055 * np.sin(a), 0 * a + d], 1), 1.1)
    words(s, 352, 34, 'LAST SEEN', 27, .40, 0); words(s, 352 + wide('LAST SEEN ', 27), 34, 'OUT OF TIME', 27, .62); return kw
def tbolts(s):   # their file, on its way out: Valentina wanted all of it gone
    r = s.r; x0, x1, ys, c = W * .660, W * .900, H * .545, np.array((W * .78, H * .36)); w = x1 - x0; m = mask([[(x0, -20), (x1, -20), (x1, ys), (x0, ys)]])
    q = 4.75; st = put('bolt0', c, q); P = Screen(5); ms = mask(st); hatch(P, ms, 4.4, .95); line(P, st, 2., 0, 1.2);
    # what's still paper, then what's strips: each one fallen its own way
    s.B += P.B * m; [s.seg2([(x, 0)], [(x, ys)], 1.5) for x in (x0, x1)]
    n = 19; sw = w / n; off = r.normal(0, 7, n); lean = r.normal(0, .055, n); long = r.uniform(.72, 1., n); L = 180; yy, xx = np.mgrid[0:H * Z, 0:W * Z] / Z
    for i in range(n):
        a = x0 + i * sw; v = np.linspace(0, 1, 60); y = ys + 30 + v * L * long[i]; X = a + sw * .5 + (y - ys - 30) * lean[i] + 5 * np.sin(v * 3 + i) * v + (i - n / 2 + .5) * 3.2 * v; h = sw * .40
        g = mask([np.vstack([np.stack([X - h, y], 1), np.stack([X + h, y], 1)[::-1]])]); s.shut(np.vstack([np.stack([X - h, y], 1), np.stack([X + h, y], 1)[::-1]]), .0, True); row_ = np.clip(((yy - ys - 30) / (L)), 0, 1); src_y = ((ys - 6 - (1 - row_ / 1.) * 0 + (yy - ys - 30) + off[i])).clip(0, H - 1); cx = np.interp(yy[:, 0], y, X)[:, None]; src_x = (a + sw * .5 + (xx - cx)).clip(0, W - 1); s.B[0] += g * P.B[0][(src_y * Z).astype(int), (src_x * Z).astype(int)] * .95
        for e in (-h, h): s.seg2(np.stack([X + e, y], 1)[:-1], np.stack([X + e, y], 1)[1:], np.linspace(1., .35, 59)); 
        s.seg2([(X[-1] - h, y[-1])], [(X[-1] + h, y[-1])], .6)
    # the slot
    bx = [(x0 - 34, ys - 13), (x1 + 34, ys - 13), (x1 + 46, ys + 3), (x1 + 46, ys + 30), (x0 - 46, ys + 30), (x0 - 46, ys + 3)]; s.shut(bx, .0, True); line(s, [bx], 1.9, 0, .7); s.seg2([(x0 - 46, ys + 3)], [(x1 + 46, ys + 3)], 1.1); [s.seg2([(x0 - 8, ys - 5 + e)], [(x1 + 8, ys - 5 + e)], 1.4) for e in (-1.2, 0, 1.2)]
    for x in np.arange(x0 - 26, x1 + 30, 11): s.seg2([(x, ys + 9)], [(x, ys + 24)], .45)
    s.ring((x1 + 28, ys + 17), 5, 1.6, 1, n=40)
    x = 352; row(s, x, 124, 'ON FILE', '5', 27, 128); row(s, x, 158, 'TO KEEP', '0', 27, 128)
def four(s):   # their mark, and what space did to each of them
    s.cam(-22, 6, 0, (0, 0, 8), 1000, (W * .805, H * .47)); a = np.linspace(0, TAU, 200); solid(s, space('four1', .0475), -.26, .06, 1.7, 6, .42, .34, .24); r = s.r
    y0, wd, ht = 24, 82, 82; X = [352 + i * 92 for i in range(4)]
    for i, x in enumerate(X):
        c = np.array((x + wd / 2, y0 + ht / 2)); s.seg2([(x, y0), (x + wd, y0), (x + wd, y0 + ht), (x, y0 + ht)], [(x + wd, y0), (x + wd, y0 + ht), (x, y0 + ht), (x, y0)], .9); Q = Screen(7 + i); t = np.linspace(0, TAU, 90); m = mask([[(x + 2, y0 + 2), (x + wd - 2, y0 + 2), (x + wd - 2, y0 + ht - 2), (x + 2, y0 + ht - 2)]])
        if i == 0:   # stretched: one reach, all the way across and back, and still going
            t = np.linspace(0, 1, 400); xx = np.interp(t, (0, .30, .36, .64, .70, 1), (-4, wd - 20, wd - 20, 20, 20, wd + 4)); yy = np.interp(t, (0, .30, .36, .64, .70, 1), (18, 18, 41, 41, 64, 64)); k = np.array((.0, .30, .33, .36, .64, .67, .70, 1)); sx = lambda e: smooth([(x - 4, y0 + 18), (x + wd * .30, y0 + 17), (x + wd - 22, y0 + 18), (x + wd - 11, y0 + 29), (x + wd - 22, y0 + 40), (x + wd * .5, y0 + 41), (x + 22, y0 + 42), (x + 11, y0 + 53), (x + 22, y0 + 64), (x + wd * .7, y0 + 65), (x + wd + 4, y0 + 64)], 240)
            C0 = sx(0); T = np.gradient(C0, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); u = np.linspace(0, 1, 240); g = (7.5 - 4.2 * np.sin(np.pi * u) ** 2)[:, None]
            for e in (-1, -.5, 0, .5, 1): P = C0 + N * g * e; [Q.seg2(P[:-1] + (0, z), P[1:] + (0, z), 1.6 if abs(e) == 1 else .5) for z in ((0, .7) if abs(e) == 1 else (0,))]
        elif i == 1:   # not there
            for q, k in ((29, 1.6), (22, 1.0), (15, .7)): [Q.ring(c, q + e, k, 0, dash=(13, 11)) for e in (0, .7)]
        elif i == 2:   # alight
            for q, k in ((1., 2.), (.62, 1.4), (.30, 1.6)):
                F = np.array([(0, -36), (7, -20), (17, -8), (22, 8), (17, 23), (0, 31), (-17, 23), (-22, 8), (-15, -4), (-9, -10), (-7, -22)]) * q + (0, 30 * (1 - q)); F = smooth(np.vstack([F, F[:1]]), 160) + c; Q.seg2(F[:-1], F[1:], k); Q.seg2(F[:-1] + (.7, 0), F[1:] + (.7, 0), k * .7)
        else:   # stone
            V = {}; g = lambda u, v: V.setdefault((u, v), np.array((x + 1 + u * wd / 4 + (r.normal(0, 5) if 0 < u < 4 else 0) + (10 if v % 2 and 0 < u < 4 else 0), y0 + 1 + v * ht / 4 + (r.normal(0, 4) if 0 < v < 4 else 0))))
            for u in range(5):
                for v in range(5):
                    if u < 4: Q.seg2([g(u, v)], [g(u + 1, v)], 1.6); Q.seg2([g(u, v) + (0, 1)], [g(u + 1, v) + (0, 1)], 1.2)
                    if v < 4: Q.seg2([g(u, v)], [g(u, v + 1)], 1.6); Q.seg2([g(u, v) + (1, 0)], [g(u, v + 1) + (1, 0)], 1.2)
        s.B += Q.B * m
    row(s, 352, 140, 'DNA', 'CHANGED IN SPACE', 27, 66)
def daredevil(s):   # the cowl and the club, off a scanner: half a face, two short horns, and nothing at all behind the eyes
    s.cam(-32, 9, 0, (.04, -.10, 7), 1130, (W * .775, H * .44)); r = s.r; both = lambda P: [np.asarray(P, float), np.asarray(P, float) * (-1, 1)]
    A, B2, C = .98, 1.20, 1.16; zf = lambda x, y: C * np.sqrt(np.maximum(0, 1 - np.abs(x / A) ** 2.2 - np.abs((y - .05) / B2) ** 2.3)) + .16 * np.exp(-(x / .13) ** 2) * np.exp(-((y + .34) / .17) ** 2) + .05 * np.exp(-((np.abs(x) - .34) / .26) ** 2 - ((y - .12) / .10) ** 2) - .06 * np.exp(-((np.abs(x) - .36) / .17) ** 2 - ((y + .09) / .09) ** 2)
    F = lambda P: np.column_stack([np.asarray(P, float), zf(*np.asarray(P, float).T)]); flat = lambda P: s.pr(F(P))[0]; seen = lambda P: 1.
    # the skull of it as it turns away, then the face over that
    u = np.linspace(0, TAU, 200); low = lambda x: np.interp(np.abs(x), (0, .10, .30, .58, .80, .92, .98), (-.50, -.47, -.40, -.31, -.16, .06, .22)); a = np.linspace(-math.pi / 2, math.pi / 2, 90)
    G = np.zeros((H * Z, W * Z), np.uint8); xs = np.linspace(-.975, .975, 260); T = np.array([(x, .05 + B2 * max(0, 1 - abs(x / A) ** 2.2) ** (1 / 2.3)) for x in xs]); L = np.array([(x, low(x)) for x in xs])
    bk = lambda P, q=1.: np.column_stack([np.asarray(P)[:, 0], np.asarray(P)[:, 1], -.72 * q * np.sqrt(np.maximum(0, 1 - np.abs(np.asarray(P)[:, 0] / A) ** 2.2 - np.abs((np.asarray(P)[:, 1] - .05) / B2) ** 2.3))]); BL = np.array([(x, np.interp(abs(x), (0, .7, .98), (.02, .06, .22))) for x in xs]); hb = s.pr(np.vstack([bk(T), bk(BL)]))[0]; s.shut(cv2.convexHull(hb.astype(np.float32))[:, 0], .0, True); q = s.pr(bk(BL))[0]; s.seg2(q[:-1], q[1:], .7); hull = cv2.convexHull(np.vstack([s.pr(bk(T))[0], q, flat(T)]).astype(np.float32))[:, 0]; Q = Screen(3); Q.M, Q.o, Q.f, Q.c = s.M, s.o, s.f, s.c
    for y in np.arange(-.05, 1.2, .085): w = A * max(0, 1 - abs((y - .05) / B2) ** 2.3) ** (1 / 2.2); x = np.linspace(-w, w, 80); p = np.stack([x, 0 * x + y], 1); Q.path(bk(p), .22)
    for x in np.arange(-.9, .95, .14): y = np.linspace(.0, .05 + B2 * (1 - abs(x / A) ** 2.2) ** (1 / 2.3), 60); Q.path(bk(np.stack([0 * y + x, y], 1)), .20)
    s.B += Q.B; edge = np.vstack([T, L[::-1]]); m = mask([cv2.convexHull(np.vstack([flat(T), flat(np.array([(x, .2) for x in xs]))]).astype(np.float32))[:, 0], ]) | mask([flat(edge)]); s.B[:, m] = 0
    line(s, [hull], .9, 0, .4) if False else None; D = Screen(4); D.M, D.o, D.f, D.c = s.M, s.o, s.f, s.c
    for y in np.arange(-.5, 1.25, .058): w = A * max(0, 1 - abs((y - .05) / B2) ** 2.3) ** (1 / 2.2); x = np.linspace(-w, w, 200); D.path(F(np.stack([x, 0 * x + y], 1)), np.where(y > low(x), .34, 0))
    for x in np.arange(-.96, .97, .064): y = np.linspace(low(x), .05 + B2 * max(0, 1 - abs(x / A) ** 2.2) ** (1 / 2.3), 120); D.path(F(np.stack([0 * y + x, y], 1)), .24)
    s.B += D.B; p = flat(L); [s.seg2(p[:-1] + (0, e), p[1:] + (0, e), 1.2) for e in (-.9, 0, .9)]; p = flat(T); s.seg2(p[:-1], p[1:], 1.0)
    sil = cv2.convexHull(np.vstack([s.pr(bk(T))[0], flat(T), flat(np.array([(x, y) for x in xs[::6] for y in np.linspace(.0, 1.1, 24) if abs(x / A) ** 2.2 + abs((y - .05) / B2) ** 2.3 < 1]))]).astype(np.float32))[:, 0]; top = sil[sil[:, 1] < s.c[1] + 40]; line(s, [sil], 0., 0, .4)
    for w in (-.022, .022):   # the bands over it
        for P in ([(.06 + w, 1.15), (.10 + w, .92), (.05 + w, .72), (.09 + w, .54), (.24, .44 + w), (.30 + w, .30), (.36, .26 + w), (.80, .10 + w)], [(.80 + w, .10), (.66 + w, -.10), (.58 + w, -.30)], [(.62 + w, 1.0), (.72 + w, .70), (.74 + w, .40), (.80 + w, .10)]):
            for e in both(smooth(P, 90)): p = flat(e); s.seg2(p[:-1], p[1:], .95)
    for e in both([(.14, -.13), (.24, -.045), (.42, .0), (.60, .035), (.62, -.02), (.52, -.125), (.34, -.19), (.20, -.19)]):   # the eyes
        o = smooth(np.vstack([e, e[:1]]), 110); c = o.mean(0); p, q = flat(o), flat(c + (o - c) * (.80, .68)); s.shut(p, .0, True); line(s, [p], 1.9, 0, .7); hatch(s, mask([q]), 3., 2.); line(s, [q], 1.2, 0, .4)
    for e in both(smooth([(.03, -.02), (.12, -.055), (.24, .03), (.46, .085), (.66, .10)], 60)): p = flat(e); s.seg2(p[:-1], p[1:], 1.5); s.seg2(p[:-1] + (0, 1), p[1:] + (0, 1), 1.)
    for g in (-1, 1):   # the horns: short, out of the forehead, turning up
        b = np.array((g * .42, .62)); zb = float(zf(*b)); ax = smooth([(b[0], b[1], zb - .10), (b[0] + g * .035, b[1] + .08, zb + .11), (b[0] + g * .07, b[1] + .22, zb + .22), (b[0] + g * .08, b[1] + .42, zb + .25)], 40); rr = .142 * (1 - np.linspace(0, 1, 40)) ** .82 + .003; tg = np.gradient(ax, axis=0); tg /= np.linalg.norm(tg, axis=1)[:, None]; ux = np.cross(tg, (g * 1., 0, .2)); ux /= np.linalg.norm(ux, axis=1)[:, None]; v2 = np.cross(tg, ux); t = np.linspace(0, TAU, 40); R3 = ax[:, None] + rr[:, None, None] * (np.cos(t)[None, :, None] * ux[:, None] + np.sin(t)[None, :, None] * v2[:, None]); S2 = np.array([s.pr(k)[0] for k in R3])
        hm = np.zeros((H * Z, W * Z), np.uint8); [cv2.fillConvexPoly(hm, cv2.convexHull(np.round(np.vstack([S2[i], S2[i + 1]]) * Z).astype(np.int32)), 1) for i in range(39)]; s.B[:, hm > 0] = 0; [s.seg2(S2[i][:-1], S2[i][1:], .42) for i in range(0, 39, 3)]; c2 = max(cv2.findContours(hm, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0] / Z; c2 = cv2.GaussianBlur(np.vstack([c2[-9:], c2, c2[:9]]).astype(np.float32), (1, 9), 0)[9:-9]; line(s, [c2], 1.9, 0, .6)
    # the club
    s.cam(0, 0, 0, (0, 0, 7), 1000, (W * .775, H * .44)); X = np.linspace(-1.95, 1.95, 300); P3 = np.stack([X, -1.00 + X * .20, .5 - X * .5], 1); q = np.where(np.abs(np.abs(X) - .16) < .13, .088, np.where(np.abs(X) < .03, .06, .078)); pp, _ = s.pr(P3); nn = np.array((-.196, .98)); hw = s.pr(P3 + np.column_stack([q[:, None] * nn, 0 * X]))[0] - pp; hw = np.linalg.norm(hw, axis=1)[:, None]; tt = np.gradient(pp, axis=0); tt /= np.linalg.norm(tt, axis=1)[:, None]; n2 = np.stack([-tt[:, 1], tt[:, 0]], 1); s.shut(np.vstack([pp + n2 * hw, (pp - n2 * hw)[::-1]]), .0, True); [s.seg2((pp + n2 * hw * e)[:-1], (pp + n2 * hw * e)[1:], 1.7 if abs(e) == 1 else .3) for e in (-1, 1)]
    for sg in (-1, 1):   # wound grips either side of the join
        for ph in np.arange(0, TAU, TAU / 5): e = np.sin(X * 11 * sg + ph); k = np.where((np.abs(X) > .36) & (np.cos(X * 11 * sg + ph) > 0), .8, 0); y = pp + n2 * hw * e[:, None]; s.seg2(y[:-1], y[1:], k[:-1])
    for v in (-1.95, -1.88, -.34, -.29, -.24, -.10, -.05, .05, .10, .24, .29, .34, 1.88, 1.95): i = int(np.argmin(np.abs(X - v))); t = np.linspace(-1, 1, 20); E = pp[i] + n2[i] * hw[i] * t[:, None] + tt[i] * hw[i] * .34 * np.sqrt(1 - t[:, None] ** 2); s.seg2(E[:-1], E[1:], 1.3)
    x = 352
    for i, (n, v) in enumerate((('SIGHT', 0), ('HEARING', 12), ('SMELL', 12))): y = 110 + i * 37; words(s, x, y, n, 27, .42, 0); [bar(s, x + 124 + j * 11.5, y - 9, 7.5, 17, 1.5 if j < v else .16) for j in range(12)]
def watcher(s):   # something out past everything, and it isn't looking at them by accident
    r = s.r; c = np.array((W * .765, H * .50)); q = 6.35; mv = np.array((32, 31)); P = {k: [(np.array(p, float) - mv) * q + c for p in MK['watcher' + str(k)]] for k in (0, 2, 4, 5, 7)}
    n = 2600; p = np.stack([r.uniform(330, W, n), r.uniform(0, H, n)], 1); s.splat(p, r.gamma(.45, .9, n)); m = mask(P[0]); hd = mask(P[2]); s.B[:, m] *= .15
    yy, xx = np.nonzero(m); w = np.where(hd[yy, xx], .55, 1.); i = r.choice(len(yy), 26000, p=w / w.sum()); s.splat(np.stack([xx[i], yy[i]], 1) / Z + r.normal(0, .3, (26000, 2)), r.gamma(.6, .30, 26000)); d = cv2.distanceTransform(m.astype(np.uint8), cv2.DIST_L2, 5) / Z; j = np.nonzero((d > 0) & (d < 9)); i = r.integers(0, len(j[0]), 9000); s.splat(np.stack([j[1][i], j[0][i]], 1) / Z, .55 * np.exp(-d[j[0][i], j[1][i]] / 4))
    line(s, P[0], 1.8, 0, .7); s.B[:, mask(P[4])] += .0; s.B[0] += mask(P[4]) * .22; s.B[0] += mask(P[5]) * .46
    e = mask(P[7]); s.B[1] += e * 1.1; s.B[1] += cv2.GaussianBlur(e.astype(np.float32), (0, 0), 16) * .35
    t = np.array([(p.min(0) + p.max(0)) / 2 for p in P[7]]); g = t.mean(0); w2 = 58; h2 = 26
    for sx in (-1, 1):
        for sy in (-1, 1): k = g + (sx * w2, sy * h2); s.seg2([k, k], [k - (sx * 20, 0), k - (0, sy * 12)], 1.2, 1)
    lead(s, g + (-w2, 0), (g[0] - w2 - 46, g[1]), (g[0] - w2 - 74, g[1] - 34), (g[0] - w2 - 92, g[1] - 34), dot=.01) if False else None
    row(s, 352, 124, 'RANGE', 'UNKNOWN', 27, 108); row(s, 352, 158, 'LOOKING', 'BACK', 27, 108 + 22)
def ringat(s, c, R0, rr, ax, k=1.):   # one iron ring in the round
    ax = np.array(ax, float); ax /= np.linalg.norm(ax); u = np.cross((0, 1, 0), ax); u /= np.linalg.norm(u); v = np.cross(ax, u); a = np.linspace(0, TAU, 120); e = np.cos(a)[:, None] * u + np.sin(a)[:, None] * v; c = np.array(c, float)
    lay = [s.pr(c + e * q + ax * o)[0] for q, o in ((R0 + rr, -rr), (R0 + rr, rr), (R0 - rr, -rr), (R0 - rr, rr))]; A, B, C, D = lay
    s.shut(cv2.convexHull(np.vstack([A, B]).astype(np.float32))[:, 0], .0, True) if False else None
    m = (mask([cv2.convexHull(np.vstack([A, B]).astype(np.float32))[:, 0]]) & ~(mask([C]) & mask([D]))); s.B[:, m] = 0; f = ((e @ s.M.T)[:, 2])
    for P, w in ((B, 2.), (D, 1.7), (A, .9), (C, .8)): s.seg2(P[:-1], P[1:], w * k); s.seg2(P[:-1] + (.6, 0), P[1:] + (.6, 0), w * k * .6)
    for j in range(0, 120, 4): s.seg2([A[j]], [B[j]], .55 * k); s.seg2([B[j]], [D[j]], .60 * k)
def shang(s):   # ten of them, five to an arm
    s.cam(-27, 9, 0, (0, 0, 7), 1000, (W * .742, H * .30)); r = s.r
    for g, y in enumerate((.34, -.70)):
        X = np.linspace(-2.2, 2.0, 300); w = .022 * np.sin(X * 16); [s.path(np.stack([X, y + w * a + o, w * b], 1), np.clip(np.minimum(X + 2.2, 2.0 - X) * 2.4, 0, 1) * .75) for a, b, o in ((1, 0, 0), (-1, 0, 0), (0, 1, .02), (0, -1, -.02))]
        for i in range(5): x = -1.45 + i * .72; ringat(s, (x, y + g * 0, 0), .37, .062, (1, .0, 0), 1.); p = s.pr([(x, y + .36 + .14, 0)])[0][0]
    row(s, 352, 124, 'COUNT', '10', 27, 100); row(s, 352, 158, 'METAL', 'UNKNOWN', 27, 100)
def defenders(s):   # one island, four of them
    r = s.r
    M = [(40.7003, -74.0150), (40.7060, -74.0190), (40.7130, -74.0165), (40.7260, -74.0115), (40.7420, -74.0095), (40.7560, -74.0050), (40.7625, -74.0005), (40.7720, -73.9945), (40.7850, -73.9850), (40.8010, -73.9735), (40.8180, -73.9610), (40.8340, -73.9505), (40.8500, -73.9465), (40.8655, -73.9355), (40.8770, -73.9275), (40.8785, -73.9215), (40.8735, -73.9110), (40.8640, -73.9155), (40.8480, -73.9285), (40.8330, -73.9345), (40.8180, -73.9340), (40.8080, -73.9330), (40.8000, -73.9285), (40.7930, -73.9320), (40.7830, -73.9430), (40.7760, -73.9420), (40.7690, -73.9480), (40.7580, -73.9585), (40.7475, -73.9680), (40.7350, -73.9740), (40.7270, -73.9715), (40.7180, -73.9740), (40.7110, -73.9775), (40.7095, -73.9900), (40.7060, -74.0020), (40.7010, -74.0110)]; o = (40.7830, -73.9712); K = 31.5
    def ll(p, y=0.): e, n = (p[1] - o[1]) * math.cos(R(40.78)), p[0] - o[0]; t = R(29); return np.array(((n * math.cos(t) + e * math.sin(t)) * K, y, (e * math.cos(t) - n * math.sin(t)) * K))   # the island's own north to the right, its streets straight up
    s.cam(-5, 44, 0, (.0, .0, 7), 1000, (W * .690, H * .575)); isl = np.array([ll(p) for p in M]); isl = np.vstack([smooth(np.vstack([isl, isl[:1]])[:, [0, 2]], 420)]); I3 = lambda y: np.column_stack([isl[:, 0], np.full(len(isl), y), isl[:, 1]]); F = s.pr(I3(0))[0]; m = mask([F])
    for y, k in ((-.16, .5), (-.08, .3)): s.path(I3(y), k)
    s.seg(I3(0)[::6], I3(-.16)[::6], .3); s.B[:, m] = 0; G = Screen(2); G.M, G.o, G.f, G.c = s.M, s.o, s.f, s.c; pk = [ll(p) for p in ((40.7681, -73.9819), (40.8003, -73.9582), (40.7969, -73.9493), (40.7644, -73.9730))]
    for x in np.arange(-3.4, 3.8, .068): G.seg([(x, 0, -.9)], [(x, 0, .9)], .40)
    for z in np.arange(-.9, .91, .105): G.seg([(-3.4, 0, z)], [(3.8, 0, z)], .62)
    p = s.pr(pk)[0]; G.shut(p, .0, True); line(G, [p], 1.2, 0, .4); s.B += G.B * m; line(s, [F], 1.9, 0, .8)
    A = []   # its two crowds of towers, and the low blocks between
    for x in np.arange(-3.2, 3.2, .085):
        for z in np.arange(-.6, .6, .115):
            f = s.pr([(x, 0, z)])[0][0]; la = o[0] + x / K * math.cos(R(29)); 
            if not (0 < f[0] < W - 1 and m[int(f[1] * Z), int(f[0] * Z)]) or cv2.pointPolygonTest(p.astype(np.float32), (float(f[0]), float(f[1])), False) >= 0 or r.random() < .34: continue
            h = .05 + r.gamma(1.3, .035) + .36 * math.exp(-((la - 40.7555) / .0085) ** 2) * r.random() ** 1.4 + .34 * math.exp(-((la - 40.7085) / .0055) ** 2) * r.random() ** 1.2; A.append((x, z, .050, .070, h))
    A = np.array(sorted(A, key=lambda a: a[1])); [(s.shut(cv2.convexHull(s.pr([(a[0] + u * a[2] / 2, y, a[1] + v * a[3] / 2) for u in (-1, 1) for v in (-1, 1) for y in (0, a[4])])[0].astype(np.float32))[:, 0], .0, True), s.seg(*boxes([a]), .62)) for a in A]
    for (n, at_, h, side) in (('MURDOCK', (40.7655, -73.9930), 1.12, 'm'), ('JONES', (40.7600, -73.9900), .74, 'r'), ('CAGE', (40.8116, -73.9465), .62, 'm'), ('RAND', (40.7158, -73.9985), .86, 'm')):
        a, b = ll(at_), ll(at_, h); q, t = s.pr([a, b])[0]; s.seg2([q], [t], 1.3, 1); s.ring(q, 5, 1.2, 1, n=40); e = np.linspace(0, TAU, 60)
        for w, k in ((.10, 1.2), (.20, .7)): s.path(a + np.stack([w * np.cos(e), 0 * e, w * np.sin(e)], 1), k, 1)
        words(s, t[0] + (0 if side == 'm' else -10), t[1] - (17 if side == 'm' else 0), n, 26, .64, 1, at=side, clear=.0)
def moon(s):   # one print, and more than one name to go with it
    r = s.r; c = np.array((W * .775, H * .455)); Rr = 184; yy, xx = np.mgrid[0:H * Z, 0:W * Z] / Z; X, Y = (xx - c[0]) / Rr, (yy - c[1]) / Rr; d = np.hypot(X, Y); full = d < 1; cres = full & (np.hypot(X - .36, Y + .02) > .80)   # the moon he answers to, standing inside the print
    # ridges: a loop low in the middle, arches over it, everything bowing round it
    ux, uy = X * 1.12, Y - .10; wob = .035 * np.sin(6 * X + 3 * Y) + .03 * np.sin(9 * Y - 4 * X) + .02 * np.sin(15 * X * Y + 2); loop = np.hypot(ux * (1 + .30 * np.clip(-uy, 0, 1)), np.where(uy > 0, uy * .62, uy * .92)); base = np.clip(uy, 0, 2); f = loop + .22 * base * np.abs(ux) + wob; p = np.sin(f * TAU * 15.5); ridge = np.clip((p + .12) * 2.2, 0, 1)
    pores = 1 - .5 * (np.sin(xx * 1.1 + 4 * f) * np.sin(yy * 1.0 + 9 * f) > .72); edge = np.clip((1 - d) * 14, 0, 1); s.B[0] += ridge * pores * edge * np.where(cres, .60, .12); s.B[1] += ridge * edge * cres * .05
    s.ring(c, Rr + 12, .8); s.ticks(c, Rr + 14, Rr + 21, 90, .5)
    for a in (np.linspace(0, TAU, 400),): P = c + Rr * np.stack([.36 + .80 * np.cos(a), -.02 + .80 * np.sin(a)], 1); k = np.where(np.hypot(*((P - c) / Rr).T) < 1., 1.2, 0); s.seg2(P[:-1], P[1:], k[:-1])
    x = 352; row(s, x, 124, 'NAME', 'M. SPECTOR', 27, 92); words(s, x + 92, 158, 'S. GRANT', 27, .62); row(s, x, 200, 'PRINTS', 'SAME', 27, 112)
def werewolf(s): people_werewolf(s)
def land():   # the app's own coastlines
    t = open(HERE + '/../../../index.html', encoding='utf8').read(); i = t.index('const LAND = "') + 14; P = []
    for q in t[i:t.index('"', i)].split(';'): v = np.array([float(x) for x in q.split(',')]).reshape(-1, 2); P.append(np.cumsum(v, 0))
    return P
def foxmen(s):   # Cerebro: the round room, the walk out to the middle of it, and everyone it has found
    c = (W * .735, H * .43); s.cam(0, -5, 0, (0, -.10, 2.75), 470, c); r = s.r; q = 3.; a = np.linspace(0, TAU, 400); back = lambda P: P[..., 2] < 1.55
    def arc(P, k): s.path(P, np.where(back(P), k, 0))
    for la in np.arange(-84, 85, 12): y, w = math.sin(R(la)) * q, math.cos(R(la)) * q; arc(np.stack([w * np.cos(a), np.full(400, y), w * np.sin(a)], 1), .50)
    for i, la in enumerate(np.arange(-84, 84, 12)):   # its panels, laid like bricks
        for lo in np.arange(0, 360, 12) + (6 if i % 2 else 0): v = np.linspace(la, la + 12, 8); arc(np.stack([np.cos(R(1) * v) * math.cos(R(lo)), np.sin(R(1) * v), np.cos(R(1) * v) * math.sin(R(lo))], 1) * q, .40)
    w0 = 2.55; tl = R(17); TM = np.array([[1, 0, 0], [0, math.cos(tl), -math.sin(tl)], [0, math.sin(tl), math.cos(tl)]]); ball = lambda lon, lat: np.stack([w0 * np.cos(R(1) * lat) * np.sin(R(1) * (lon + 13)), w0 * np.sin(R(1) * lat), -w0 * np.cos(R(1) * lat) * np.cos(R(1) * (lon + 13))], -1) @ TM.T
    for p in land():
        lon, lat = p[:, 0] / 5 - 180, 90 - p[:, 1] / 5; P = ball(lon, lat); P = np.vstack([P, P[:1]]); s.path(P, np.where(P[:, 2] < .3, 1.15, 0)[:-1] if False else np.where(P[:, 2] < .3, 1.15, 0))
    ma = np.zeros((900, 1800), np.uint8); cv2.fillPoly(ma, [np.round(p).astype(np.int32) for p in land()], 1); n = 60000; u, v = r.uniform(0, 1800, n), np.degrees(np.arcsin(r.uniform(-1, 1, n))); ok = ma[((90 - v) * 5).astype(int).clip(0, 899), u.astype(int).clip(0, 1799)] > 0; P = ball(u[ok] / 5 - 180, v[ok]); P = P[P[:, 2] < .3]; s.pts(P, .75); L = P[r.permutation(len(P))[:90]]; s.pts(np.repeat(L, 40, 0) + r.normal(0, .012, (len(L) * 40, 3)), 1.2, 0); s.pts(np.repeat(L[:26], 40, 0) + r.normal(0, .010, (26 * 40, 3)), 1.3, 1)
    y = -.78; w = .20; Dk = np.stack([.62 * np.cos(a), np.full(400, y), .62 * np.sin(a) - .55], 1); s.shut([(-w, y, 1.9), (w, y, 1.9), (w, y, -.1), (-w, y, -.1)], .0); s.shut(np.vstack([[(-w, y, 1.9)], [(-w, y - .5, 1.9)], [(-w, y - .12, 0)], [(-w, y, 0)]]), .0)
    for g in (-w, w): s.seg([(g, y, 1.9)], [(g, y, -.03)], 2.1); s.seg([(g, y + .26, 1.9)], [(g, y + .26, -.03)], 1.1); [s.seg([(g, y, z)], [(g, y + .26, z)], .9) for z in np.arange(-.03, 1.9, .24)]
    [s.seg([(-w, y, z)], [(w, y, z)], .6) for z in np.arange(-.03, 1.9, .10)]; s.shut(Dk, .0)
    for o, k in ((0, 2.1), (-.06, .9)): s.path(Dk + (0, o, 0), k)
    for g in (.82, .5): s.path((Dk - (0, 0, -.55)) * (g, 1, g) + (0, 0, -.55), .6)
    # the desk, and the helmet waiting over it
    b = np.array((0, y, -.60)); top = [b + (-.34, .34, .06), b + (.34, .34, .06), b + (.26, .40, -.14), b + (-.26, .40, -.14)]; s.shut([b + (-.26, 0, .06), b + (.26, 0, .06), top[1], top[0]], .0); s.path([b + (-.26, 0, .06), top[0], top[1], b + (.26, 0, .06)], 1.4); s.shut(top, .0); s.path(top, 1.7, 0, True); [s.path([top[0] * (1 - v) + top[3] * v, top[1] * (1 - v) + top[2] * v], .6) for v in (.35, .7)]
    h = b + (0, .74, -.04); t = np.linspace(0, math.pi, 60); dome = [h + np.stack([.27 * np.cos(t) * math.cos(f), .30 * np.sin(t), .27 * np.cos(t) * math.sin(f)], 1) for f in np.linspace(0, math.pi, 9)[:-1]]; s.shut(np.vstack([h + np.stack([.27 * np.cos(t), .30 * np.sin(t), 0 * t], 1)]), .0); [s.path(p, .7) for p in dome]; s.path(dome[0], 2.); e = np.linspace(0, TAU, 80); s.path(h + np.stack([.27 * np.cos(e), 0 * e, .27 * np.sin(e)], 1), 1.6); s.path(h + np.stack([.27 * np.cos(e), 0 * e + .06, .27 * np.sin(e)], 1), .8)
    for g in (-1, 1): s.path(h + np.stack([g * .275 + .06 * np.cos(e) * .5, .0 + .080 * np.sin(e), 0 * e], 1), 1.6); s.path(smooth([h + (g * .28, .05, 0), h + (g * .42, .02, -.02), h + (g * .36, -.20, -.02), b + (g * .16, .37, -.04)], 40), 1.)
    s.seg([b + (0, .40, -.10)], [h + (0, 0, -.08)], 1.2)
    s.B[:2] *= np.clip((np.arange(W * Z) / Z - 300) / 300, .22, 1)[None, None, :]
import people as _p; people_carrier, people_loki, people_werewolf = _p.carrier, _p.loki, _p.werewolf
NEW = 'avengers cap thor widow hulk fury carrier carol spiderman strange bucky loki tbolts four daredevil shang defenders moon werewolf foxmen watcher'.split()
