# The Mystic Arts' way in, each piece from a film: python3 mystic.py OUT [q] name...
#   gwall, gleaf, dial  the glass doors upstairs in the New York Sanctum: turn the dial and they give onto somewhere else (Doctor Strange). way1, the dark panelled hall they're in; wood, sea, hill, where they lead
#   way2  Kamar-Taj: carved columns, fretwork, a skylight with strapwork over it; mir, that passage as a sheet of the Mirror Dimension has it
#   city  New York folded up on itself (Doctor Strange, No Way Home): one storey after another, all the way round. moon, the round way out of it
#   m0..m4  the rings of a shield as they make them (x_book/26, 27)
#   room0..2  the library at Kamar-Taj; cover, inside, back, sheet  the Book of Cagliostro
import rooms; from rooms import *
from doors import passage, three
SETS = {}; place = lambda f: SETS.setdefault(f.__name__, f); UP = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])   # turned things, stood on end: (radius, height)
def wood(s, k, c, seed, rough=.42, spec=.4, uv=.7, up=True, amt=.6, clear=0., bs=.0022): g = noise(1024, 8, seed, 16, .7, .62) if up else noise(1024, 8, seed, .7, 16, .62); s.mat(k, c, rough=rough, spec=spec, tex=np.clip(.72 + amt * (g - .4) - .35 * np.clip(noise(1024, 6, seed + 1) - .6, 0, 1), .1, 1.2), bump=g, bs=bs, uv=uv, clear=clear)
def fret(w, h, c, t):   # the lattice they have everywhere there: a square, and from the middle of each side of it a bar across to the next one, those set half way between
    G = []; n, m = int(math.ceil(w / c / 2)) + 1, int(math.ceil(h / c / 2)) + 1; a = c * .47
    for i in range(-n, n + 1):
        for j in range(-m, m + 1):
            x, z = i * c, j * c
            if (i + j) % 2 == 0: o = sg.box(x - a, z - a, x + a, z + a); G.append(o.buffer(t / 2, join_style='mitre').difference(o.buffer(-t / 2, join_style='mitre')))
            else: G += [sg.box(x - c * .56, z - t / 2, x + c * .56, z + t / 2), sg.box(x - t / 2, z - c * .56, x + t / 2, z + c * .56)]
    b = sg.box(-w / 2, -h / 2, w / 2, h / 2); return so.unary_union(G).intersection(b).union(b.difference(b.buffer(-t * 1.1, join_style='mitre')))
def glyphs(seed, n=26):   # their writing: a few hard strokes to a sign, in a box 1 wide and 1 high
    r = rnd(seed); O = []
    for _ in range(n):
        L = []; px, pz = r.choice([-.38, 0, .38], 2)
        for _ in range(int(r.integers(3, 6))): qx, qz = r.choice([-.40, -.12, .16, .40], 2); L.append([(px, pz), (qx, qz)]) if (px, pz) != (qx, qz) else None; px, pz = (qx, qz) if r.random() < .7 else r.choice([-.38, 0, .38], 2)
        if r.random() < .5: L.append([(-.42, .44), (.42, .44)])
        O.append(L)
    return O
# ---- the Sanctum
def hall_m(s): wood(s, 'pan', (.050, .060, .054), 601, .34, .5); wood(s, 'panl', (.066, .079, .071), 603, .32, .5); s.mat('green', (.040, .058, .054), rough=.62, spec=.25, tex=np.clip(.75 + .5 * noise(1024, 8, 605), .1, 1.2), uv=1.); s.mat('gap', (.006, .007, .007), rough=.9); steel(s, 'brass', (.46, .31, .12), 607, .32, .9, amt=.4); s.mat('bulb', (1, .7, .35), emit=(26., 14.5, 5.6)); wood(s, 'boardf', (.110, .084, .060), 609, .26, .5, up=True, uv=.6, bs=.0006); wood(s, 'boardd', (.092, .068, .049), 611, .26, .5, up=False, uv=.6, bs=.0006); s.mat('tin', (.055, .068, .064), rough=.42, metal=.35); s.mat('iron', (.018, .022, .022), rough=.36, spec=.5); s.mat('glassf', (.5, .5, .5), rough=.2)
GX, G0, G1 = .43, -.565, .475
@place
def gwall(out, q):   # the wall they're in: panels, and the dark molding round the opening
    s = Set(); hall_m(s); o = sg.box(-GX, G0, GX, G1); s.plate('pan', sg.box(-W2, -W2, W2, W2).difference(o.buffer(.012, join_style='mitre')), 0, .12, 0)
    for a, b, y in ((.012, .040, -.030), (.040, .085, -.018), (.085, .100, -.026)): s.plate('panl', o.buffer(b, join_style='mitre').difference(o.buffer(a, join_style='mitre')).intersection(sg.box(-1, -.62, 1, 1)), y, .05, .006)
    s.box('panl', -W2, W2, -.034, .02, -W2, -.565, .008); s.box('panl', -W2, W2, -.030, .02, .578, W2, .008); s.box('pan', -.52, .52, -.016, .02, G0 - .012, G0 + .004, .004)
    s.lamp((-.4, -1.3, .7), (0, 0, 0), .8, .5, (3.0, 2.6, 2.0)); s.lamp((.7, -1.2, .1), (0, 0, 0), .4, .8, (1.3, 1.6, 1.55)); s.lamp((0, -1.2, -.6), (0, 0, .1), 1.2, .2, (.6, .7, .68)); im, a = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 1.25, 1.25), *((640,) * 2 if q else (1024,) * 2), 40 if q else 200, alpha=True); save(f'{out}/gwall.webp', film(im / np.maximum(a, .02)[..., None], 1.5, .04) * (a > .01)[..., None], a, 84)
@place
def gleaf(out, q):   # one of the pair: a thin black frame, and near its edge a second line of glazing bars all round
    s = Set(); hall_m(s); w = GX; f = lambda a, b: sg.box(a, a + G0, w - a, G1 - a).difference(sg.box(b, b + G0, w - b, G1 - b)); s.plate('iron', f(.002, .034), -.010, .02, .004); I = sg.box(.034, G0 + .034, w - .034, G1 - .034); s.plate('iron', so.unary_union([sg.box(x - .0032, G0, x + .0032, G1) for x in (.074, w - .074)] + [sg.box(0, z - .0032, w, z + .0032) for z in (G0 + .095, G1 - .095)]).intersection(I), -.004, .008, .001)
    s.box('brass', w - .026, w - .012, -.020, -.008, -.13, .02, .003); s.pipe('brass', (w - .019, -.034, -.055), (w - .019, -.01, -.055), .009); s.lamp((-.4, -1.3, .7), (0, 0, 0), .8, .5, (5., 4.4, 3.5)); s.lamp((.7, -1.2, .1), (0, 0, 0), .4, .8, (2.6, 3.2, 3.1)); door(s, out, 'gleaf', q, 1.4, (0, w, G0, G1), 200)
@place
def dial(out, q):   # turned brass, three wedges cut in it for the three doors, a hand
    s = Set(); hall_m(s); R = .062; s.turn('brass', [(0, -.004), (R * .70, -.004), (R * .74, -.016), (R * .96, -.016), (R, -.008), (R, .02)], 96); s.turn('brass', [(0, -.026), (.010, -.026), (.014, -.020), (.014, 0)], 48)
    for i in range(3): a = i * 120; s.plate('gap', arc_(R * .30, R * .66, a - 40, a + 40), -.0046, 0, 0); s.plate('brass', arc_(R * .40, R * .56, a - 26, a + 26), -.007, 0, .001)
    s.box('brass', -.0042, .0042, -.022, -.012, 0, R * .92, .0015); [s.box('gap', -.001, .001, -.0168, 0, R * .78, R * .92, 0, rot(i * 15)) for i in range(24)]; s.lamp((-.3, -.9, .7), (0, 0, 0), .5, .4, (7., 6., 4.6)); s.lamp((.5, -.8, -.1), (0, 0, 0), .3, .6, (2.6, 3.2, 3.1)); R += .003; n = 200 if q else 300; im, a = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 2 * R, 2 * R), n, n, 64 if q else 256, alpha=True); save(f'{out}/dial.webp', film(im / np.maximum(a, .02)[..., None], 1.3, .03) * (a > .01)[..., None], a, 84)
def arc_(r0, r1, a, b, n=60): t = np.radians(np.linspace(a, b, n)); return sg.Polygon([(math.sin(x) * r1, math.cos(x) * r1) for x in t] + [(math.sin(x) * r0, math.cos(x) * r0) for x in t[::-1]])
@place
def way1(out, q):   # a dado of raised panels, green over it, sconces with a pair of amber bulbs, a polished floor laid in squares, pressed tin overhead
    s = Set(); L = 1.7; hall_m(s); passage(s, L, 'green', 'gap', 'tin')
    for g in GG:
        P = lambda k, a, b, c, d, o, v: s.box(k, *sx(g, W2 - o, W2), a, b, c, d, v); P('pan', 0, L, -W2, -.10, .010, 0); P('panl', 0, L, -W2, -.535, .030, .008); P('panl', 0, L, -.115, -.085, .034, .008); P('pan', 0, L, -.085, -.070, .020, .004); P('panl', 0, L, .50, .56, .040, .012); P('panl', 0, L, .56, W2, .058, .014)
        for i in range(4): a, b = .055 + i * .425, .055 + i * .425 + .315; P('gap', a - .004, b + .004, -.504, -.146, .0106, 0); P('panl', a, b, -.500, -.150, .020, .010); P('pan', a + .028, b - .028, -.472, -.178, .030, .012)
        for i in range(4): a, b = .055 + i * .425, .055 + i * .425 + .315; [P('panl', *e, .012, .004) for e in ((a, a + .014, -.03, .455), (b - .014, b, -.03, .455), (a, b, -.03, -.016), (a, b, .441, .455))]
        for y in (.425, 1.275):
            s.box('brass', *sx(g, W2 - .016, W2), y - .020, y + .020, .045, .175, .006)
            for d in (-.045, .045): x = g * (W2 - .062); s.pipe('brass', (g * (W2 - .01), y, .085), (x, y + d, .075), .0055); s.pipe('brass', (x, y + d, .068), (x, y + d, .100), .012, r2=.018); s.turn('bulb', [(0, -.055), (.010, -.050), (.019, -.030), (.020, -.012), (.012, 0)], 24, UP, (x, y + d, .160))
    n = 8
    for i in range(6):   # the floor: squares of boards, one turned against the next
        for j in range(8):
            x0, y0 = -W2 + i * .2084, j * .2125; k = 'boardf' if (i + j) % 2 else 'boardd'
            for u in range(4): (s.box(k, x0 + u * .0521 + .0006, x0 + (u + 1) * .0521 - .0006, y0 + .0006, y0 + .2119, -.66, -W2 + .002, .0012) if (i + j) % 2 else s.box(k, x0 + .0006, x0 + .2078, y0 + u * .0531 + .0006, y0 + (u + 1) * .0531 - .0006, -.66, -W2 + .002, .0012))
    for i in range(5):
        for j in range(7): x, y = -.5 + i * .25, .1214 + j * .2429; s.box('tin', x - .115, x + .115, y - .112, y + .112, W2 - .010, W2, .006); s.box('tin', x - .08, x + .08, y - .078, y + .078, W2 - .018, W2 - .006, .010); s.turn('tin', [(0, .016), (.02, .012), (.045, .004), (.055, 0)], 24, UP, (x, y, W2 - .034 + .006)) if 0 else s.box('tin', x - .035, x + .035, y - .034, y + .034, W2 - .028, W2 - .014, .012)
    s.lamp((0, L - .01, .02), (0, 0, 0), .8, .95, (1.7, 2.5, 2.5)); s.lamp((0, .01, .1), (0, 1, 0), 1.1, 1., (.22, .22, .2)); three(s, out, 'way1', L, q, 2.0)
# ---- where the glass doors go
def fog(im, d, near, far, c, p=1.): f = np.clip((d - near) / (far - near), 0, 1)[..., None] ** p; return im * (1 - f) + np.array(c, np.float32) * f
VW, VH = (300, 360), (640, 768)
def land_(s, k, X, Y, H): n, m = H.shape; V = np.c_[X.ravel(), Y.ravel(), H.ravel()]; i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel(); s.add(k, V, np.r_[np.c_[i, i + 1, i + m + 1], np.c_[i, i + m + 1, i + m]])
@place
def forest(out, q):   # a wood in the morning: mossed trunks, undergrowth, sun coming down through the leaves
    s = Set(); r = rnd(17); w, h = VW if q else VH; b = noise(1024, 8, 621, 12, 1.4, .7); s.mat('bark', (.115, .095, .066), rough=.9, tex=np.clip(.5 + .8 * b, .1, 1.2), bump=b, bs=.06, uv=1.6); s.mat('soil', (.060, .070, .026), rough=1., tex=np.clip(.4 + noise(1024, 9, 623, 6, 6, .8), .1, 1.2), uv=3.); [s.mat(k, c, rough=.6, spec=.3) for k, c in (('lf0', (.085, .150, .030)), ('lf1', (.130, .190, .040)), ('lf2', (.050, .100, .026)))]
    X, Y = np.meshgrid(np.linspace(-16, 16, 200), np.linspace(1, 44, 260)); N = noise(256, 6, 627, 1.4, 1.4); Hh = cv2.resize(N, (200, 260)) * 1.5 - 2.3; land_(s, 'soil', X, Y, Hh); g_ = lambda x, y: Hh[int(np.clip((y - 1) / 43 * 259, 0, 259)), int(np.clip((x + 16) / 32 * 199, 0, 199))]
    for i, (x, y) in enumerate([(-1.05, 4.2), (1.55, 5.6), (.42, 8.6), (-2.4, 7.4)] + [(r.uniform(-.62, .62) * d, d) for d in 9 + 32 * r.random(80) ** .8]): lean = r.uniform(-.5, .5); w0 = .20 if i < 4 else r.uniform(.10, .24); z = g_(x, y); s.pipe('bark', (x, y, z - .3), (x + lean, y + r.uniform(-.3, .3), 11), w0, 18, w0 * .7); s.pipe('bark', (x, y, z - .3), (x + lean * .06, y, z + .55), w0 * 1.6, 18, w0 * .98)
    m = 260 if q else 420; P = [(r.uniform(-.7, .7) * d, d) for d in 2.8 + 24 * r.random(300) ** 1.2]; s.leaves('lf0', [(x, y, g_(x, y) + .10) for x, y in P[:150]], [(r.uniform(.3, .7), .5, r.uniform(.18, .42)) for _ in P[:150]], m, .055, 5); s.leaves('lf1', [(x, y, g_(x, y) + .10) for x, y in P[150:]], [(r.uniform(.3, .6), .5, r.uniform(.15, .35)) for _ in P[150:]], m, .05, 6)
    T = [(r.uniform(-.75, .75) * d, d, r.uniform(1.7, 5.2) + d * .10) for d in 5 + 26 * r.random(150)]; [s.leaves(f'lf{k}', T[k * 50:k * 50 + 50], [(r.uniform(.8, 1.7), 1., r.uniform(.4, .9)) for _ in range(50)], m * 2, .085, 7 + k) for k in range(3)]
    s.L.append({'type': 'directional', 'direction': [.45, .55, -.72], 'irradiance': {'type': 'rgb', 'value': [13., 11., 7.]}}); s.L.append({'type': 'directional', 'direction': [-.3, .8, -.5], 'irradiance': {'type': 'rgb', 'value': [2.4, 2.6, 2.2]}}); im = s.shoot(('eye', (0, 0, .2), (0, 1, .26), 50), w, h, 32 if q else 128, sky=(.95, 1.02, .85)); im = fog(im * .9, np.where(s.depth <= 0, 99, s.depth), 6, 40, (.86, .90, .58), 1.2); ray = np.clip(noise(1024, 7, 629, 6, .22, .6) - .52, 0, 1) * 2.; ray = cv2.warpAffine(ray, np.float32([[1, -.42, 210], [0, 1, 0]]), (1024, 1024), borderMode=cv2.BORDER_WRAP); ray = cv2.resize(ray, (w, h)); g = np.linspace(1, .15, h)[:, None]; im = im + (ray * g)[..., None] * np.array((.30, .30, .16)); save(f'{out}/forest.webp', film(im, 1.0, .12), q=78)
@place
def sea(out, q):   # the open sea under a green sky, surf at the foot of it
    s = Set(); w, h = VW if q else VH; s.mat('water', (.018, .085, .095), rough=.16, spec=.6); X, Y = np.meshgrid(np.linspace(-1, 1, 420), np.linspace(0, 1, 700) ** 2.2); Y = 1.4 + Y * 160; X = X * (Y * .75 + 2); A = noise(1024, 9, 631, 2.2, 5, .60); px = ((X * 24) % 1024).astype(int); py = ((Y * 24) % 1024).astype(int); B = noise(1024, 9, 633, 6, 12, .62); px2, py2 = ((X * 70) % 1024).astype(int), ((Y * 70) % 1024).astype(int); land_(s, 'water', X, Y, -1.25 + .55 * (A[py, px] - .5) + .13 * (B[py2, px2] - .5)); s.L.append({'type': 'directional', 'direction': [.5, -.7, -.35], 'irradiance': {'type': 'rgb', 'value': [2.2, 2.4, 2.2]}})
    n = 256; V = np.linspace(1, 0, n)[:, None, None]; sky = np.array((.55, .92, .92)) * (1 - V) + np.array((.16, .42, .48)) * V; cl_ = np.clip(cv2.resize(noise(512, 8, 635, .8, 3.4, .62), (n * 2, n)) - .40, 0, 1)[..., None] * 1.5; sky = sky * np.ones((1, n * 2, 1)) + cl_ * np.array((.9, 1.05, 1.0)); card(s, 'sky', sky.astype(np.float32), lambda u, v: ((u - .5) * 420, 200, -40 + v * 200)); im = rooms.shoot(s, ('eye', (0, 0, 0), (0, 1, .10), 50), w, h, 48 if q else 160, sky=(.30, .55, .58)); im = fog(im, np.where(s.depth <= 0, 999, s.depth), 20, 190, (.50, .80, .80), .7)
    H, W = im.shape[:2]; yy = np.linspace(0, 1, H)[:, None]; f = cv2.resize(noise(1024, 9, 637, 3, 14, .68), (W, H)); m = np.clip((yy - .72) / .28, 0, 1) * np.clip(f - .50, 0, 1) * 5; im = im + np.clip(m, 0, 1.0)[..., None] * np.array((.75, .85, .82)); save(f'{out}/sea.webp', film(im, .82, .12), q=78)
@place
def hill(out, q):   # bare rock and old snow, green below it, a high blue sky
    s = Set(); w, h = VW if q else VH; X, Y = np.meshgrid(np.linspace(-1, 1, 700), np.linspace(2, 60, 700)); X = X * Y * .75; A = noise(1024, 10, 641, 1.2, 1.2, .56); r = 1 - np.abs(2 * noise(1024, 9, 643, 2.2, 2.2, .55) - 1); ix, iy = ((X * 14 + 5000) % 1024).astype(int), ((Y * 14) % 1024).astype(int); up = np.clip((Y - 7) / 22, 0, 1); Hh = -2.0 + up * (4.2 + 9.5 * r[iy, ix] ** 2.2) + 2.6 * (A[iy, ix] - .5) * (.40 + up); land_(s, 'soil', X, Y, Hh) if 0 else None
    gy, gx = np.gradient(Hh); slope = np.hypot(gx / np.maximum(np.gradient(X, axis=1), 1e-3), gy / .083); nz = noise(1024, 9, 647, 3, 3, .7)[iy, ix] - .5; gr = np.clip(1.4 - (Hh + 1.7) * .9 + nz * 2.6, 0, 1); sn = np.clip((Hh - .2 + nz * 5) * .8, 0, 1) * np.clip(1.6 - slope * .75, 0, 1)
    for k, c in (('grass', (.115, .135, .042)), ('rock', (.215, .180, .145)), ('snow', (.86, .88, .92))): s.mat(k, c, rough=.95, spec=.1, tex=np.clip(.55 + .6 * noise(1024, 9, 645, 6, 6, .8), .1, 1.1), uv=5.)
    n, m = Hh.shape; i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel(); T_ = np.where(sn.ravel()[i] > .38, 2, np.where(gr.ravel()[i] > .5, 0, 1)); V = np.c_[X.ravel(), Y.ravel(), Hh.ravel()]
    for t, k in enumerate(('grass', 'rock', 'snow')): j = i[T_ == t]; s.add(k, V, np.r_[np.c_[j, j + 1, j + m + 1], np.c_[j, j + m + 1, j + m]])
    s.L.append({'type': 'directional', 'direction': [.65, .35, -.55], 'irradiance': {'type': 'rgb', 'value': [5.2, 4.7, 4.0]}}); im = s.shoot(('eye', (0, 0, -.3), (0, 1, -.12), 50), w, h, 32 if q else 128, sky=(.62, .80, 1.12)); im = fog(im, np.where(s.depth <= 0, 0, s.depth), 14, 190, (.62, .80, 1.06), 1.0); save(f'{out}/hill.webp', film(im, .62, .12), q=78)
# ---- Kamar-Taj
def kt(s): wood(s, 'post', (.215, .150, .092), 651, .52, .35, uv=.5); wood(s, 'beam', (.165, .112, .068), 653, .5, .35, up=False, uv=.6); s.mat('turned', (.27, .125, .070), rough=.40, spec=.45, tex=np.clip(.65 + .6 * noise(1024, 8, 655), .1, 1.2), uv=.4); wood(s, 'dark', (.052, .036, .026), 657, .42, .4); s.mat('gap', (.006, .005, .004), rough=.9); s.mat('lit', (1, .95, .8), emit=(2.3, 2.15, 1.65)); s.mat('warm', (1, .8, .5), emit=(.34, .165, .055)); steel(s, 'gilt', (.45, .30, .12), 659, .36, .85, amt=.5); wood(s, 'plank', (.135, .076, .046), 661, .46, .45, uv=.8, bs=.0007); wood(s, 'plankd', (.100, .058, .036), 663, .46, .45, uv=.8, bs=.0007)
def column(s, x, y, z1, k=1., dx=(1, 0)):   # a square shaft with a carved band, then turned rings one on another, a square head and its brackets
    B = lambda k_, a, z, Z, v=.006: s.box(k_, x - a * k, x + a * k, y - a * k, y + a * k, z, Z, v); F_ = -W2; h = z1 - F_; Z = lambda t: F_ + h * t; B('dark', .098, F_, Z(.05)); B('post', .086, Z(.05), Z(.085), .008); B('post', .072, Z(.085), Z(.47)); B('gilt', .076, Z(.40), Z(.412), .003); B('post', .082, Z(.47), Z(.50), .008)
    for i in range(5):
        for d in (-1, 1): t = (i - 2) * .030 * k; s.box('turned', x + t - .010 * k, x + t + .010 * k, *sorted((y + d * .072 * k, y + d * .079 * k)), Z(.425), Z(.462), .003); s.box('turned', *sorted((x + d * .072 * k, x + d * .079 * k)), y + t - .010 * k, y + t + .010 * k, Z(.425), Z(.462), .003)
    P = []; z = .50; R = [(.074, .040), (.058, .014), (.080, .052), (.056, .012), (.072, .034), (.052, .010), (.086, .060), (.060, .014), (.070, .030)]; tot = sum(d for _, d in R); f = (.78 - .50) / tot
    for a, d in R: d *= f; P += [(a * k * (.80 + .20 * math.sin(u * math.pi)), Z(z + d * u)) for u in np.linspace(.04, .96, 9)]; z += d
    s.turn('turned', P, 40, UP, (x, y, 0)); B('post', .070, Z(.78), Z(.80), .004); B('post', .082, Z(.80), Z(.86), .008); B('gilt', .085, Z(.823), Z(.835), .003); B('dark', .098, Z(.86), Z(.90), .010); B('post', .110, Z(.90), Z(.935), .008)
def skylight(s, x, y, w, l, z, k='lit'):   # a lit panel with their strapwork over it; w across, l along
    M = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]); at = (x, y, z); f = lambda g, a, b, k_='gap', v=.001: s.plate(k_, g, a, b, v, M, at); s.box(k, x - w / 2, x + w / 2, y - l / 2, y + l / 2, z + .012, z + .02, 0); R = sg.box(-w / 2, -l / 2, w / 2, l / 2); f(R.buffer(.026, join_style='mitre').difference(R.buffer(-.006, join_style='mitre')), -.014, .02, 'dark', .005); t = .0125; r0 = min(w, l) * .20; hx = sg.Polygon([(r0 * math.sin(a), r0 * math.cos(a)) for a in np.arange(6) * math.pi / 3]); L = [[(-w / 2, -l / 2), (-r0 * .866, -r0 / 2)], [(w / 2, -l / 2), (r0 * .866, -r0 / 2)], [(-w / 2, l / 2), (-r0 * .866, r0 / 2)], [(w / 2, l / 2), (r0 * .866, r0 / 2)], [(0, l / 2), (0, r0)], [(0, -l / 2), (0, -r0)], [(0, 0), (0, -r0)], [(0, 0), (r0 * .866, r0 / 2)], [(0, 0), (-r0 * .866, r0 / 2)], [(-w * .40, -l / 2), (-w * .40, l / 2)], [(w * .40, -l / 2), (w * .40, l / 2)], [(-w * .40, 0), (-w / 2, 0)], [(w * .40, 0), (w / 2, 0)], [(-w * .40, 0), (-r0 * .866, 0)], [(w * .40, 0), (r0 * .866, 0)]]
    f(so.unary_union([seg(a, b, t) for a, b in L] + [hx.buffer(t / 2).difference(hx.buffer(-t / 2)), hx.buffer(-r0 * .30).buffer(t * .4).difference(hx.buffer(-r0 * .30 - t * .4))]).intersection(R), 0, .010)
def parquet(s, x0, x1, y0, y1, z, w=.105, l=.42):
    r = rnd(5); i = 0; x = x0
    while x < x1 - .001:
        y = y0 - (i % 3) * l / 3
        while y < y1: a, b = max(y, y0), min(y + l, y1); (s.box('plank' if r.random() < .6 else 'plankd', x + .0008, min(x + w, x1) - .0008, a + .0008, b - .0008, z - .04, z, .0016) if b > a + .002 else 0); y += l
        x += w; i += 1
def ktpass(s, L):
    kt(s); passage(s, L, 'gap', 'gap', 'gap'); parquet(s, -W2, W2, 0, L, -W2 + .002)
    for g in GG:
        P = lambda k, a, b, c, d, o, v: s.box(k, *sx(g, W2 - o, W2 + .02), a, b, c, d, v); P('dark', 0, L, -W2, -.50, .056, .010); P('beam', 0, L, -.50, -.475, .062, .006); P('beam', 0, L, .37, .52, .080, .010); P('gilt', 0, L, .372, .380, .084, .002); P('gilt', 0, L, .508, .516, .084, .002); P('beam', 0, L, .52, W2, .10, .010); M = np.array([[0, -g, 0], [1, 0, 0], [0, 0, 1]]).astype(float) if 0 else rot(-90 * g, 'z')
        for y in (.425, 1.275): s.box('warm', *sx(g, W2 - .004, W2 + .01), y - .335, y + .335, -.475, .37, 0); s.plate('dark', shift(fret(.66, .84, .066, .0135), 0, 0), -.010, .006, .002, M, (g * (W2 - .026), y, -.052))
        for i in range(17): y = .05 + i * .1; s.plate('gilt', sa.rotate(rr(-.024, -.024, .024, .024, .004), 45).difference(sa.rotate(rr(-.015, -.015, .015, .015, .002), 45)).union(disc(.007, 16)), -.004, .004, .001, M, (g * (W2 - .082), y, .444))
        for y in (0, .85, 1.7): column(s, g * (W2 - .02), y, .46, .98)
    s.plate('dark', shift(fret(1.10, L, .085, .018), 0, L / 2), 0, .02, .003, np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), (0, 0, W2 - .03)); [s.box('beam', -W2, W2, y - .05, y + .05, W2 - .075, W2, .010) for y in (0, .85, 1.7)]; [skylight(s, 0, y, .50, .36, W2 - .050) for y in (.425, 1.275)]
@place
def way2(out, q): s = Set(); L = 1.7; ktpass(s, L); s.lamp((0, .02, .05), (0, 1, 0), 1., 1., (.75, .64, .50)); three(s, out, 'way2', L, q, 1.7, (1.02, 1, .95))
@place
def mir(out, q):   # that same passage, from where the sheet of glass would stand, looking back down it
    s = Set(); L = 1.7; ktpass(s, L); s.lamp((0, .02, .05), (0, 1, 0), 1., 1., (.0, .0, .0)); s.L.pop(); s.m['end'] = []; s.mat('tealp', (.5, .8, .8), emit=(.42, .74, .74)); s.box('dark', -W2, W2, L, L + .05, -W2, W2, 0); [s.box('tealp', *sx(g, .02, .40), L - .006, L, -.50, .42, 0) for g in GG]; [s.box('gap', *sx(g, a, a + .008), L - .012, L, -.50, .42, 0) for g in GG for a in (.05, .36)]; [s.box('gap', -.40, .40, L - .012, L, z, z + .008, 0) for z in (-.44, .36)]; n = 420 if q else 900; im = s.shoot(('eye', (0, -.52, 0), (0, 1, 0), 2 * math.degrees(math.atan(W2 / .55))), n, n, 40 if q else 150, hide=('end',)); save(f'{out}/mir.webp', film(im, 1.6, .12, (.94, 1, 1.02)), q=80)
# ---- the city, folded: six fronts side by side, up and down the picture; it's laid round a six-sided way through
HXA = .60; SIDE = 2 * HXA * math.tan(math.pi / 6); CL = 2.0
@place
def city(out, q):
    s = Set(); r = rnd(31); T_ = lambda k, c, sd, rough=.85: s.mat(k, c, rough=rough, spec=.25, tex=np.clip(.66 + .5 * noise(1024, 9, sd) - .5 * np.clip(noise(1024, 6, sd + 1, 6, .6) - .6, 0, 1), .1, 1.1), bump=noise(1024, 9, sd + 2, 6, 6, .7), bs=.006, uv=.8)
    T_('stoneA', (.42, .39, .345), 671); T_('stoneB', (.30, .285, .27), 673); T_('brick', (.25, .125, .090), 675); T_('brickB', (.33, .235, .165), 677); T_('trim', (.50, .47, .42), 679); s.mat('pane', (.045, .075, .095), rough=.08, spec=.8); s.mat('pane2', (.10, .15, .18), rough=.06, spec=.9); s.mat('on', (1, .8, .5), emit=(1.5, 1.05, .52)); s.mat('sash', (.12, .13, .13), rough=.5); s.mat('sashw', (.50, .49, .46), rough=.5); s.mat('iron', (.045, .045, .048), rough=.5, metal=.5); s.mat('unit', (.42, .42, .40), rough=.6)
    def win(x, z, w, h, sash, sill, arch=False, y=.0):
        s.box('on' if r.random() < .10 else 'pane' if r.random() < .7 else 'pane2', x - w / 2, x + w / 2, y + .030, y + .034, z, z + h, 0); [s.box(sash, a, b, y + .018, y + .031, c, d, .001) for a, b, c, d in ((x - w / 2, x - w / 2 + .005, z, z + h), (x + w / 2 - .005, x + w / 2, z, z + h), (x - w / 2, x + w / 2, z + h * .5 - .003, z + h * .5 + .003), (x - w / 2, x + w / 2, z, z + .005), (x - w / 2, x + w / 2, z + h - .005, z + h), (x - .0016, x + .0016, z + h * .5, z + h))]
        s.box(sill, x - w / 2 - .010, x + w / 2 + .010, y - .014, y + .02, z - .012, z, .003); s.box(sill, x - w / 2 - .008, x + w / 2 + .008, y - .008, y + .02, z + h, z + h + .018, .003)
        if r.random() < .14: s.box('unit', x - w * .36, x + w * .36, y - .022, y + .02, z + .002, z + .034, .003); [s.box('iron', x - w * .30, x + w * .30, y - .0226, y - .02, z + .008 + i * .006, z + .011 + i * .006, 0) for i in range(4)]
    for f in range(6):   # each front runs the length of the passage; its floors go across it or along it, one or the other
        z0 = -3 * SIDE + f * SIDE; body, tr, nx, nz = [('stoneA', 'trim', 14, 4), ('brick', 'trim', 12, 4), ('stoneB', 'stoneA', 16, 5), ('brickB', 'trim', 12, 4), ('stoneA', 'stoneB', 16, 4), ('brick', 'stoneA', 14, 5)][f]; px, pz = CL / nx, SIDE / nz; ww, wh = px * .50, pz * .60; H = []
        for i in range(nx):
            for j in range(nz): x, z = -CL / 2 + (i + .5) * px, z0 + j * pz + pz * .20; H.append(sg.box(x - ww / 2, z, x + ww / 2, z + wh)); win(x, z, ww, wh, 'sashw' if f in (1, 3) else 'sash', tr)
        s.plate(body, sg.box(-CL / 2 - .05, z0, CL / 2 + .05, z0 + SIDE).difference(so.unary_union(H)), 0, .03, 0)
        for j in range(nz + 1): z = z0 + j * pz; (s.box(tr, -CL / 2 - .05, CL / 2 + .05, -.012 if 0 < j < nz else -.034, .01, z - .010, z + .010, .004) if j in (0, 2, nz) else 0)
        if f in (0, 2, 4): [s.box(tr, x - px * .09, x + px * .09, -.016, .01, z0 + .02, z0 + SIDE - .02, .004) for x in -CL / 2 + np.arange(0, nx + 1, 2) * px]
        if f in (1, 3, 5):   # fire escapes
            for c in (-.55, .45) if f != 3 else (0,):
                for j in range(1, nz): z = z0 + j * pz + pz * .12; s.box('iron', c - .15, c + .15, -.062, 0, z, z + .005, 0); [s.box('iron', c - .15, c + .15, -.062, -.059, z + e, z + e + .003, 0) for e in (.03, .058)]; [s.box('iron', c - .15 + i * .025, c - .147 + i * .025, -.062, -.059, z, z + .06, 0) for i in range(13)]; s.pipe('iron', (c - .11, -.045, z), (c + .10, -.045, z + pz), .0035); s.pipe('iron', (c - .085, -.03, z), (c + .125, -.03, z + pz), .0035)
        s.box(tr, -CL / 2 - .05, CL / 2 + .05, -.050, .01, z0 + SIDE - .014, z0 + SIDE + .014, .006); n = 100; [s.box(tr, x - .005, x + .005, -.044, 0, z0 + SIDE - .030, z0 + SIDE - .012, .001) for x in np.linspace(-CL / 2, CL / 2, n)]
    s.L.append({'type': 'directional', 'direction': [.45, .62, -.55], 'irradiance': {'type': 'rgb', 'value': [3.3, 3.0, 2.6]}}); H = 6 * SIDE; k = 260 if q else 420; im = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), CL, H), int(CL * k), int(H * k), 32 if q else 110, sky=(.62, .76, .98)); save(f'{out}/city.webp', film(im, .92, .06, (.94, 1, 1.05)), q=78)
MR = .455
@place
def moon(out, q):   # the round way into the library: timber, bands of carving, gilt
    s = Set(); kt(s); s.plate('dark', sg.box(-.72, -.72, .72, .72).difference(disc(MR)), 0, .16, 0); s.turn('post', [(MR, .16), (MR, -.024), (MR + .006, -.032), (MR + .030, -.032), (MR + .036, -.020)], 220); s.turn('beam', [(MR + .036, -.012), (MR + .108, -.012)], 220); s.turn('gilt', [(MR + .036, 0), (MR + .036, -.022), (MR + .042, -.022), (MR + .042, 0)], 220); s.turn('gilt', [(MR + .102, 0), (MR + .102, -.022), (MR + .108, -.022), (MR + .108, 0)], 220); s.turn('post', [(MR + .108, .0), (MR + .108, -.028), (MR + .114, -.034), (MR + .134, -.034), (MR + .140, -.028), (MR + .140, 0)], 220)
    G = glyphs(44); n = 40; r = rnd(45)
    for i in range(n): a = i * 360 / n; g = so.unary_union([seg((x * .050, z * .044), (X * .050, Z * .044), .0062) for (x, z), (X, Z) in G[int(r.integers(26))]]); s.plate('gilt', sa.rotate(shift(g, 0, MR + .072), -a, origin=(0, 0)), -.019, -.008, .0015)
    for sx_ in GG:
        for sz in GG: s.plate('post', sa.scale(sg.Polygon([(.44, .625), (.625, .625), (.625, .44), (.585, .50), (.50, .585)]), sx_, sz, origin=(0, 0)), -.020, .01, .006); s.turn('gilt', [(0, -.034), (.018, -.030), (.028, -.018), (.030, 0)], 40, at=(sx_ * .565, 0, sz * .565))
    s.lamp((-.3, -1.3, .8), (0, 0, 0), .8, .5, (6.6, 5.6, 4.4)); s.lamp((.7, -1.0, -.2), (0, 0, 0), .4, .8, (2.6, 1.6, .7)); s.lamp((-.8, -1.0, -.4), (0, 0, 0), .3, .8, (1.3, 1.5, 1.8)); im, a = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 1.44, 1.44), *((640,) * 2 if q else (1100,) * 2), 40 if q else 200, alpha=True); save(f'{out}/moon.webp', film(im / np.maximum(a, .02)[..., None], 1.15, .04) * (a > .01)[..., None], a, 84)
# ---- a shield, ring by ring. Drawn as light on black: it's added to what's behind it. A line of it is never quite steady, hot along the middle, orange out to the edge
class Fire:
    def __init__(s, n, seed): s.n = n; s.k = n / 2 / 1.06; s.a = np.zeros((n, n), np.float32); s.r = rnd(seed); s.N = noise(1024, 7, seed + 1, 3, 3, .7)
    def P(s, x, z): w = s.N[(np.asarray(z) * 300 + 512).astype(int) % 1024, (np.asarray(x) * 300 + 512).astype(int) % 1024] - .5; w2 = s.N[(np.asarray(x) * 300 + 212).astype(int) % 1024, (np.asarray(z) * 300 + 712).astype(int) % 1024] - .5; return np.c_[s.n / 2 + (np.asarray(x) + w * s.wob) * s.k, s.n / 2 - (np.asarray(z) + w2 * s.wob) * s.k]
    wob = .018
    def line(s, xz, w=.006, g=1., bits=1.):
        p = s.P(*np.asarray(xz, float).T); t = np.zeros_like(s.a)
        for i in range(len(p) - 1):
            if s.r.random() < bits: cv2.line(t, tuple(int(v * 16) for v in p[i]), tuple(int(v * 16) for v in p[i + 1]), float(g * s.r.uniform(.62, 1.1)), max(1, int(round(w * s.k * s.r.uniform(.7, 1.3)))), cv2.LINE_AA, 4)
        s.a = np.maximum(s.a, t)
    def circle(s, r, w=.006, g=1., bits=1., n=260): a = np.linspace(0, 2 * np.pi, n + 1); s.line(np.c_[r * np.sin(a), r * np.cos(a)], w, g, bits)
    def seg(s, a, b, w=.006, g=1.): t = np.linspace(0, 1, 14)[:, None]; s.line(np.asarray(a) + (np.asarray(b) - a) * t, w, g, .94)
    def script(s, r, h, n, seed, w=.006, g=.9, wide=1.):
        G = glyphs(seed); R = rnd(seed + 9)
        for i in range(n):
            a = i / n * 2 * np.pi; u = 2 * np.pi * r / n * .86 * wide; q = G[int(R.integers(len(G)))]
            for (x, z), (X, Z) in q: f = lambda x, z: ((r + z * h) * np.sin(a + x * u / r), (r + z * h) * np.cos(a + x * u / r)); s.seg(f(x, z), f(X, Z), w, g * R.uniform(.5, 1.))
    def save(s, out, name):
        c = s.a * (.72 + .5 * cv2.resize(s.N, (s.n, s.n))); f = lambda q: cv2.GaussianBlur(c, (0, 0), s.n * q); a = np.clip(c, 0, 1.2); im = a[..., None] * np.array((1.0, .60, .20)) + (np.clip(a - .62, 0, 1) * 1.7)[..., None] * np.array((.4, .55, .45)) + f(.0045)[..., None] * np.array((1.05, .40, .07)) + f(.016)[..., None] * np.array((.62, .17, .02)); Y, X = np.mgrid[:s.n, :s.n]; e = np.hypot(X - s.n / 2, Y - s.n / 2) / (s.n / 2); im *= np.clip((1 - e) / .03, 0, 1)[..., None]; save(f'{out}/{name}.webp', np.clip(im, 0, 1), q=80)
@place
def m0(out, q): f = Fire(1024, 701); f.circle(.985, .016, 1.1); f.circle(.955, .004, .6, .8); f.script(.865, .115, 34, 11, .0075); f.circle(.775, .006, .8, .9); f.save(out, 'm0')
@place
def m1(out, q): f = Fire(1024, 711); f.circle(.985, .007, .9); f.script(.930, .065, 74, 12, .0065, .85); f.circle(.875, .011, 1.); f.circle(.845, .004, .6, .75); f.circle(.800, .004, .5, .6); f.save(out, 'm1')
def star(f, n, r, R, w, g, tw=0.): A = [(i * 2 * np.pi / n + tw) for i in range(n)]; [(f.seg((R * np.sin(a), R * np.cos(a)), (r * np.sin(a + np.pi / n), r * np.cos(a + np.pi / n)), w, g), f.seg((r * np.sin(a + np.pi / n), r * np.cos(a + np.pi / n)), (R * np.sin(a + 2 * np.pi / n), R * np.cos(a + 2 * np.pi / n)), w, g)) for a in A]
@place
def m2(out, q): f = Fire(1024, 721); f.circle(.98, .011, 1.); star(f, 7, .66, .97, .008, .95); star(f, 7, .80, .97, .006, .7, .22); f.circle(.60, .007, .8); A = np.arange(7) * 2 * np.pi / 7; [f.seg((.97 * np.sin(a), .97 * np.cos(a)), (.60 * np.sin(b), .60 * np.cos(b)), .005, .7) for a, b in zip(A, A + .9)]; f.save(out, 'm2')
@place
def m3(out, q): f = Fire(768, 731); f.circle(.98, .014, 1.); A = np.arange(5) * 2 * np.pi / 5; [f.seg((.96 * np.sin(a), .96 * np.cos(a)), (.96 * np.sin(b), .96 * np.cos(b)), .010, .95) for a, b in zip(A, np.roll(A, -2))]; f.circle(.70, .008, .7, .8); f.script(.83, .16, 22, 13, .010, .8); f.save(out, 'm3')
@place
def m4(out, q): f = Fire(512, 741); f.circle(.96, .022, 1.); f.circle(.72, .012, .8, .85); [f.seg((.72 * np.sin(a), .72 * np.cos(a)), (.95 * np.sin(a + .1), .95 * np.cos(a + .1)), .016, .9) for a in np.arange(16) * np.pi / 8]; star(f, 4, .22, .70, .016, 1.); f.circle(.24, .018, 1.); f.save(out, 'm4')
# ---- the library: the way down the middle of it, two and two columns, shelves of hexagons each side with a book hung in each, light at the far end
LB = R_(); LB.E = dict(room0=(0, 4.75, 0), room1=(0, 6.26, .10), room2=(0, 7.05, -.015)); LB.PT = -.285; ZE, YI, TOP = 9.7, 5.55, 1.10; NAVE = .98
def bookf(s, k, x, y, z, w, h, d, M, at, trim='gilt'):   # a big old book, face on
    s.box(k, x - w / 2, x + w / 2, y, y + d, z - h / 2, z + h / 2, .005, M, at); o = sg.box(x - w / 2, z - h / 2, x + w / 2, z + h / 2); s.plate(trim, o.buffer(-.007, join_style='mitre').difference(o.buffer(-.011, join_style='mitre')), y - .0015, y + .001, 0, M, at); s.plate(trim, shift(disc(w * .20, 20).difference(disc(w * .15, 20)), x, z), y - .0025, y + .001, 0, M, at)
def lib(s):
    kt(s); r = rnd(71); PT = LB.PT; Z = ZE; pal = [(.16, .035, .028), (.05, .075, .11), (.055, .085, .055), (.19, .11, .045), (.095, .055, .035), (.25, .19, .11)]; [s.mat(f'bk{i}', c, rough=.55, spec=.35, tex=np.clip(.6 + .6 * noise(512, 8, 681 + i), .1, 1.1), uv=.3) for i, c in enumerate(pal)]; s.mat('leafp', (.62, .52, .36), rough=.85, tex=np.clip(.75 + .35 * noise(512, 7, 689, 1, 40), .1, 1.1), uv=.2); s.mat('hexb', (.30, .165, .080), rough=.38, metal=.45); s.mat('red', (.19, .045, .028), rough=.35, spec=.5, tex=np.clip(.6 + .6 * noise(512, 7, 691, 9, 1), .1, 1.1), uv=.4); wood(s, 'top', (.085, .042, .026), 693, .30, .55, up=False, uv=.55, bs=.0006); s.mat('day', (1, .86, .62), emit=(3.3, 2.5, 1.45)); s.mat('lamp', (1, .9, .7), emit=(13., 10.4, 6.6)); s.mat('wax', (.75, .66, .48), rough=.6); s.b['glow'] = None; del s.b['glow']
    parquet(s, -2.4, 2.4, 5.2, Z + .4, F, .13, .52); s.box('gap', -2.5, 2.5, YI - .5, Z + .5, TOP + .06, TOP + .1, 0)
    # overhead: fretwork, three skylights down the middle, and the two great beams with their carving
    M = UP; s.plate('dark', shift(fret(1.80, 4.3, .100, .022), 0, 7.62), 0, .02, .003, M, (0, 0, TOP)); [skylight(s, 0, y, .74, .46, TOP - .03) for y in (6.25, 7.45, 8.65)]
    for y in (5.65, 6.85, 8.05, 9.25): s.box('beam', -NAVE, NAVE, y - .05, y + .05, TOP - .06, TOP + .03, .010)
    for g in GG:
        s.box('beam', *sx(g, NAVE - .09, NAVE + .09), YI - .4, Z, .62, TOP + .04, .012); s.box('post', *sx(g, NAVE - .115, NAVE + .115), YI - .4, Z, .60, .655, .010); s.box('post', *sx(g, NAVE - .115, NAVE + .115), YI - .4, Z, TOP - .05, TOP + .02, .010); Q = rot(-90 * g, 'z'); L = 4.2; c = .058; s.plate('gilt', fret(L, .30, c, .0135), -.006, .004, .002, Q, (g * (NAVE - .092), 7.6, .865)); s.plate('gilt', so.unary_union([shift(disc(.011, 12), x, 0) for x in np.arange(-L / 2, L / 2, .033)]), -.005, .003, .002, Q, (g * (NAVE - .117), 7.6, .628))
        for y in (6.05, 7.05, 8.05, 9.05): column(s, g * NAVE, y - .115, .61, 1.12); column(s, g * NAVE, y + .115, .61, 1.12); s.box('beam', *sx(g, NAVE, 2.4), y - .06, y + .06, .62, .74, .010)
        s.plate('dark', shift(fret(1.4, 4.3, .100, .020), 0, 7.62), 0, .02, .003, M, (g * 1.72, 0, .76)); s.box('gap', *sx(g, NAVE + .05, 2.5), YI - .4, Z, .80, .84, 0)
        # hexagons
        a = .152; H3 = a * math.sqrt(3); hx = sg.Polygon([(a * math.sin(t), a * math.cos(t)) for t in np.arange(6) * math.pi / 3]); ho = hx.buffer(.0062, join_style='mitre').difference(hx.buffer(-.0062, join_style='mitre')); X0 = 1.34
        for i in range(13):
            for j in range(5):
                y, z = 6.05 + i * H3 + (j % 2) * H3 / 2, F + .19 + j * a * 1.5
                if y > 9.35: continue
                [s.plate('hexb', ho, d, d + .010, .002, Q, (g * X0, y, z)) for d in (0, .11)]; [s.pipe('hexb', (g * X0, y + a * math.sin(t), z + a * math.cos(t)), (g * (X0 + .115), y + a * math.sin(t), z + a * math.cos(t)), .0055, 6) for t in np.arange(6) * math.pi / 3]
                if r.random() < .86: bookf(s, f'bk{int(r.integers(6))}', 0, .035, 0, r.uniform(.120, .150), r.uniform(.165, .195), .055, Q, (g * X0, y, z))
        # behind them, ordinary shelves
        s.box('dark', *sx(g, 2.30, 2.4), YI - .4, Z, F, .8, 0)
        for j in range(5): s.box('beam', *sx(g, 2.05, 2.32), YI - .4, Z, F + .02 + j * .262, F + .045 + j * .262, .004)
        for y in np.arange(YI - .4, Z, .60): s.box('beam', *sx(g, 2.04, 2.32), y - .02, y + .02, F, .8, .006)
        for j in range(5):
            y = YI - .36
            while y < Z - .05: w = r.uniform(.022, .050); h = r.uniform(.150, .215); s.box(f'bk{int(r.integers(6))}', *sx(g, 2.10 + r.uniform(0, .015), 2.3), y, y + w - .002, F + .045 + j * .262, F + .045 + j * .262 + h, .004); y += w
    # the far end: steps, a doorway with the light behind its lattice, fretwork each side
    s.box('dark', -2.5, 2.5, Z, Z + .1, .50, TOP + .1, 0); s.box('beam', -NAVE, NAVE, Z - .06, Z + .1, .50, .60, .010); s.plate('gilt', fret(1.7, .30, .058, .0135), Z - .006, Z + .004, .002, None, (0, 0, .78))
    for g in GG: s.box('dark', *sx(g, .44, NAVE), Z + .05, Z + .1, F, .5, 0); s.plate('post', fret(.42, 1.06, .070, .018), Z, Z + .02, .003, None, (g * .73, 0, -.04)); column(s, g * .47, Z - .04, .50, .86)
    [s.box('post', -.52, .52, Z - .10 - (3 - i) * .075, Z + .5, F + i * .045, F + (i + 1) * .045, .006) for i in range(4)]; s.box('day', -.50, .50, Z + .46, Z + .47, F, .5, 0); s.plate('gap', fret(.84, .34, .042, .010), Z + .36, Z + .37, .001, None, (0, 0, .30)); s.plate('gap', fret(.84, .30, .042, .012), Z + .36, Z + .37, .001, None, (0, 0, -.28)); s.box('post', -.44, .44, Z + .34, Z + .38, .11, .14, .003); s.box('post', -.44, .44, Z + .34, Z + .38, -.135, -.11, .003)
    # the table
    fl = lambda k, g, a, b, v=.003: flat(s, k, g, a, b, v); x0, x1, y0, y1 = -.66, .66, 6.72, 7.40; fl('top', rr(x0, y0, x1, y1, .03), PT - .030, PT, .006); fl('beam', rr(x0 + .02, y0 + .02, x1 - .02, y1 - .02, .02), PT - .044, PT - .030, .004); s.box('dark', x0 + .06, x1 - .06, y0 + .06, y1 - .06, PT - .105, PT - .044, .004); [s.plate('gilt', fret(1.14, .040, .020, .0042), y0 + .056, y0 + .062, .0008, None, (0, 0, PT - .075))]
    for g in GG:
        for y in (y0 + .10, y1 - .10): s.turn('red', [(.026, F), (.030, F + .02), (.020, F + .035), (.030, F + .06), (.034, F + .10), (.022, F + .13), (.020, F + .19), (.032, F + .215), (.026, F + .24), (.034, PT - .10)], 28, UP, (g * .55, y, 0))
    # what's on it: a stack or two, a scroll, a lamp; the middle's kept for the one that matters
    def pile(x, y, n, a):
        z = PT
        for i in range(n): w, h, d = r.uniform(.15, .19), r.uniform(.20, .24), r.uniform(.028, .045); Q = rot(a + r.uniform(-5, 5), 'z'); k = f'bk{int(r.integers(6))}'; B = lambda k_, *b, v=.003: s.box(k_, *b, v, Q, (x, y, z)); B('leafp', -w / 2 + .004, w / 2 - .006, -h / 2 + .005, h / 2 - .005, .004, d - .004); B(k, -w / 2, w / 2, -h / 2, h / 2, 0, .005); B(k, -w / 2, w / 2, -h / 2, h / 2, d - .005, d); B(k, -w / 2 - .003, -w / 2 + .004, -h / 2, h / 2, 0, d, v=.002); z += d
    pile(-.50, 7.22, 4, 3); pile(.47, 7.26, 3, -3); pile(.52, 6.92, 1, 3); s.pipe('leafp', (-.55, 6.86, PT + .017), (-.36, 6.80, PT + .017), .017, 24); s.pipe('red', (-.57, 6.866, PT + .017), (-.34, 6.794, PT + .017), .005, 12)
    s.turn('gilt', [(0, 0), (.045, 0), (.045, .008), (.012, .018), (.008, .05), (.014, .06), (.008, .07), (.008, .13)], 32, UP, (.30, 7.30, PT)); s.turn('lamp', [(.0, .215), (.022, .21), (.040, .185), (.040, .15), (.022, .128), (0, .125)], 32, UP, (.30, 7.30, PT))
    for x, y, a in ((-.92, 7.02, 90), (.92, 7.10, -90)):   # red chairs
        Q = rot(a, 'z'); o = (x, y, F); B = lambda *b, v=.004: s.box('red', *b, v, Q, o); [B(*sx(g, .085, .105), u - .010, u + .010, 0, .20) for g in GG for u in (-.09, .09)]; [B(*sx(g, .085, .105), .080, .100, .2, .48) for g in GG]; B(-.115, .115, -.105, .105, .195, .215); B(-.09, .09, .083, .097, .40, .48, v=.008); B(-.03, .03, .086, .096, .215, .40); [B(*sx(g, .088, .102), -.09, .09, .09, .10) for g in GG]
    [s.spot((x, y0_ + d, TOP - .07), (x * 1.5, y0_ + d * 1.5, -1), (.62, .60, .54), 74) for y0_ in (6.25, 7.45, 8.65) for x in (-.26, 0, .26) for d in (-.15, .15)]; [s.spot((x, ZE - .12, .42), (x * 1.5, 7.3, -.5), (1.5, 1.1, .62), 60) for x in (-.3, 0, .3)]; [s.spot((x, 5.3, .8), (x * .5, 7.4, -.3), (.55, .44, .32), 60) for x in (-.6, 0, .6)]; [s.spot((g * 1.14, y, .56), (g * 1.40, y, -.3), (.40, .29, .17), 80) for g in GG for y in (6.55, 7.55, 8.55)]
LB.over = lambda s: s.b['top']['bsdf'].__setitem__('roughness', .42) if 'roughness' in s.b['top']['bsdf'] else s.b['top']['bsdf']['bsdf'].__setitem__('roughness', .42)
SETS['under'] = lambda out, q: rooms.under(out, q, LB, lib, -1.3, 7.3, 2.6, 1.3, 1.35, (1.02, 1, .94), .16)
for n_ in ('room0', 'room1', 'room2'): SETS[n_] = lambda out, q, n=n_: look(out, q, n, LB, lib, 1.35, (1.02, 1, .94), bloom=.16)
# ---- the Book of Cagliostro: black-green hide, straps of old brass down both sides and across, studs, and set in the middle of it a disc with a light in it
BW, BH = CW, CH_
def bmats(s): n = noise(1024, 9, 731, 9, 9, .72); s.mat('hide', (.022, .040, .034), rough=.50, spec=.4, tex=np.clip(.6 + .7 * noise(1024, 9, 733), .1, 1.2), bump=n, bs=.0009, uv=.12); g = noise(1024, 9, 735, 4, 4, .7); s.mat('brass', (.34, .225, .092), rough=.38, metal=.9, tex=np.clip(.30 + .95 * g - .5 * np.clip(noise(1024, 6, 745) - .58, 0, 1), .06, 1.1), bump=g, bs=.00012, uv=.10); s.mat('worn', (.60, .44, .20), rough=.28, metal=.95); s.mat('blk', (.012, .012, .010), rough=.8); s.mat('stud', (.34, .30, .22), rough=.30, metal=.9); s.mat('ember', (1, .5, .1), emit=(9., 3.6, .5)); s.mat('ember2', (1, .45, .08), emit=(3.0, 1.1, .12)); vel = np.clip(.80 + .30 * (noise(1024, 9, 737) - .5) - .45 * np.clip(noise(1024, 5, 739) - .62, 0, 1), .1, 1.05); s.mat('vellum', (.80, .69, .49), rough=.9, spec=.12, tex=vel, uv=.17); s.mat('ink', (.055, .040, .030), rough=.85, spec=.1); s.mat('rust', (.36, .055, .030), rough=.85, spec=.1); s.mat('leafs', (.60, .49, .32), rough=.9, tex=np.clip(.55 + .6 * noise(1024, 8, 743, .6, 60), .1, 1.1), uv=.17)
blight = lambda s: (s.lamp((-.12, -.55, .50), (0, 0, 0), .34, .30, (9.0, 7.9, 6.0)), s.lamp((.5, -.8, .1), (0, 0, 0), .5, .8, (1.9, 1.5, 1.0)), s.lamp((-.2, -.8, -.5), (0, 0, 0), .6, .4, (.7, .66, .6)))
def frame_(s, y=0.):   # the brass: a strap down each side with a raised edge, one across top and bottom, a stud at every corner and half way
    w, h = BW, BH; o = rr(-w / 2, -h / 2, w / 2, h / 2, .003); i = sg.box(-w / 2 + .0185, -h / 2 + .0125, w / 2 - .0185, h / 2 - .0125); s.plate('brass', o.difference(i), y - .0022, y + .002, .0006); s.plate('worn', i.buffer(.0022, join_style='mitre').difference(i), y - .0032, y, .0004); s.plate('worn', o.difference(o.buffer(-.0018, join_style='mitre')), y - .0030, y, .0005); [s.plate('worn', sg.box(g * (w / 2 - .0055) - .0004, -h / 2 + .012, g * (w / 2 - .0055) + .0004, h / 2 - .012), y - .0028, y, 0) for g in GG]
    for g in GG:
        for z in (-h / 2 + .0095, -.028, .028, h / 2 - .0095): R = .0062 if abs(z) > .05 else .0046; s.turn('stud', [(0, y - .0070), (R * .28, y - .0066), (R * .34, y - .0050), (R * .75, y - .0044), (R, y - .0030), (R, y)], 32, at=(g * (w / 2 - .0098), 0, z)); s.ring('worn', R * 1.02, .0005, 32, 8, at=(g * (w / 2 - .0098), y - .0026, z))
@place
def cover(out, q):
    s = Set(); bmats(s); w, h = BW, BH; s.plate('hide', rr(-w / 2, -h / 2, w / 2, h / 2, .003), 0, .003, 0); frame_(s); R = .0265; cz = .004; at = (0, 0, cz)
    # tooled into the hide: rings, and lines that lean off them
    T = lambda g: s.plate('blk', shift(g, 0, cz), -.00012, 0, 0); I = sg.box(-w / 2 + .021, -h / 2 + .015, w / 2 - .021, h / 2 - .015); lim = shift(I, 0, -cz); T(so.unary_union([disc(r).difference(disc(r - .00035)) for r in (.0325, .0355, .042, .0435, .050)]).intersection(lim)); r_ = rnd(77); T(so.unary_union([seg((a * math.sin(t), a * math.cos(t)), (b * math.sin(t + d), b * math.cos(t + d)), .0003) for t, a, b, d in [(r_.uniform(0, 6.3), .034, r_.uniform(.044, .072), r_.uniform(-.5, .5)) for _ in range(46)]]).intersection(lim))
    s.turn('brass', [(0, .0), (R * .80, 0), (R * .82, -.0036), (R * .86, -.0046), (R * .95, -.0046), (R * 1.0, -.0030), (R * 1.0, .001)], 120, at=at); s.turn('worn', [(R * .855, -.0040), (R * .87, -.0052), (R * .885, -.0040)], 120, at=at); P = lambda k, g, y=-.0006: s.plate(k, shift(g, 0, cz), y, .001, 0); P('brass', disc(R * .79), -.0005); D = lambda r, t=.0005: disc(r).difference(disc(r - t)); P('blk', so.unary_union([D(R * .76), D(R * .66), D(R * .36), D(R * .30)]), -.0007); G = glyphs(91)
    for i in range(18): g = so.unary_union([seg((x * .0040, z * .0022), (X * .0040, Z * .0022), .00035) for (x, z), (X, Z) in G[i]]); P('ember2', sa.rotate(shift(g, 0, R * .71), i * 20, origin=(0, 0)), -.0008)
    for i in range(4): g = so.unary_union([seg((x * .0056, z * .0056), (X * .0056, Z * .0056), .0006) for (x, z), (X, Z) in G[20 + i]]); P('ember2', sa.rotate(shift(g, 0, R * .51), i * 90 + 14, origin=(0, 0)), -.0008)
    P('ember', disc(R * .13), -.0012); P('ember2', so.unary_union([seg((R * .12 * math.sin(t), R * .12 * math.cos(t)), (R * .28 * math.sin(t), R * .28 * math.cos(t)), .0007) for t in np.arange(8) * math.pi / 4]), -.0010); blight(s); down_(s, out, 'cover', w, h, q, 1.0)
def down_(s, out, name, w, h, q, ex=1., Q=86, bloom=.05): H = 460 if q else 1140; im, a = shoot(s, ('flat', (0, -1, 0), (0, 1, 0), w, h), int(round(H * w / h)), H, 64 if q else 384, alpha=True); save(f'{out}/{name}.webp', film(im / np.maximum(a, .02)[..., None], ex, bloom) * (a > .01)[..., None], a, Q)
def rag(w, h, seed, d=.0009):   # a leaf whose edge was never cut straight
    n = 90; N = noise(1024, 9, seed, 3, 3, .7); P = [(-w / 2 + w * i / n, -h / 2) for i in range(n)] + [(w / 2, -h / 2 + h * i / n) for i in range(n)] + [(w / 2 - w * i / n, h / 2) for i in range(n)] + [(-w / 2, h / 2 - h * i / n) for i in range(n)]; return sg.Polygon([(x + (N[i * 2, 9] - .5) * d * 2.4, z + (N[i * 2, 400] - .5) * d * 2.4) for i, (x, z) in enumerate(P)]).buffer(0)
def lines_(x0, x1, z0, z1, h, seed, keep=None):   # a page of it: sign after sign, row after row, and nothing where the red mark goes
    G = glyphs(seed, 40); r = rnd(seed); O = []; z = z1; t = h * .11
    while z > z0:
        x = x0
        while x < x1:
            u = h * r.uniform(.62, .95)
            if r.random() < .92 and not (keep and keep.contains(sg.Point(x, z))): O += [seg((x + a * u, z + b * h * .62), (x + c * u, z + d * h * .62), t) for (a, b), (c, d) in G[int(r.integers(40))]]
            x += u * 1.18
        z -= h * 1.42
    return so.unary_union(O)
def sigil(k):   # the red mark across the writing, as it is on the page in the film once that's been squared up: two crescents back to back, an arch over both, two barbed spikes standing between them (x_book/04)
    def st(P, w, a=.5): P = np.array(P, float); u = np.linspace(0, 1, 70); t = u[:, None]; c = (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t * t * P[2] + t ** 3 * P[3]; W = w * np.where(u < a, np.sin(u / a * np.pi / 2), np.cos((u - a) / (1 - a) * np.pi / 2)) ** .8; return so.unary_union([sg.Point(*p).buffer(max(q / 2, .010), 8) for p, q in zip(c, W)] + [sg.LineString(c[i:i + 2]).buffer(max(W[i] / 2, .010)) for i in range(69)])
    L = [st([(-1.08, .52), (-.26, .30), (-.08, -.72), (-1.10, -1.10)], .185, .56), st([(-1.13, -1.12), (-1.24, -.40), (-.74, -.02), (.02, 0)], .10, .45), sg.Polygon([(-.46, 1.06), (-.365, .62), (-.20, .43), (-.285, .40), (-.255, -.04), (-.37, -.06), (-.395, .45)]).buffer(.008)]; g = so.unary_union(L); g = g.union(sa.scale(g, -1, 1, origin=(0, 0))); return sa.scale(g, k, k, origin=(0, 0))
@place
def inside(out, q):   # inside the cover, a leaf stuck down: their writing in columns and that red mark over it. The brass shows round the edge
    s = Set(); bmats(s); w, h = BW, BH; s.plate('brass', rr(-w / 2, -h / 2, w / 2, h / 2, .003), .001, .003, .0005); s.plate('hide', rr(-w / 2 + .003, -h / 2 + .003, w / 2 - .003, h / 2 - .003, .002), .0004, .002, .0003); pw, ph = .124, .161; s.plate('vellum', shift(rag(pw, ph, 751), .003, 0), .0002, .0008, .0001); m = shift(sigil(.030), .003, .006); k = m.buffer(.0035); s.plate('ink', shift(lines_(-pw / 2 + .012, pw / 2 - .010, -ph / 2 + .012, ph / 2 - .012, .0046, 753, shift(k, -.003, 0)), .003, 0), .00008, .0002, 0); s.plate('rust', m, .00006, .0002, 0); fr = shift(sg.box(-pw / 2 + .007, -ph / 2 + .007, pw / 2 - .006, ph / 2 - .007), .003, 0); s.plate('rust', fr.difference(fr.buffer(-.0004)), .00008, .0002, 0); blight(s); down_(s, out, 'inside', w, h, q, 1.0, bloom=0)
@place
def back(out, q):   # all the rest of it, under the leaf he's drawn on
    s = Set(); bmats(s); w, h = BW, BH; s.plate('brass', rr(-w / 2, -h / 2, w / 2, h / 2, .003), .012, .014, .0006); r = rnd(761)
    for i in range(7): s.plate('vellum' if i > 3 else 'leafs', shift(rag(w - .0065 - i * .0006, h - .0080 - i * .0006, 763 + i, .0007), .0006 + r.uniform(-.0004, .0004), r.uniform(-.0004, .0004)), .0090 - i * .0014, .0100 - i * .0014, .0002)
    blight(s); down_(s, out, 'back', w, h, q, 1.0, bloom=0)
@place
def sheet(out, q):   # the leaf itself, with nothing on it yet; the same size as the note's always been
    s = Set(); bmats(s); w, h = PW_, PW_ * 1.2857; s.plate('vellum', rag(w, h, 771, .0008), 0, .0006, .0001); blight(s); down_(s, out, 'paper', w * 1.14, h * 1.14, q, 1.35, bloom=0)
@place
def edge(out, q):   # the side of it, page on page
    s = Set(); bmats(s); w, d = BW, .030; r = rnd(781); s.box('blk', -w / 2, w / 2, .004, .01, 0, d, 0); s.box('brass', -w / 2, w / 2, 0, .004, 0, .0022, .0006); s.box('brass', -w / 2, w / 2, 0, .004, d - .0016, d, .0006); z = .0024
    while z < d - .0018: t = r.uniform(.0004, .0010); a = r.uniform(.0008, .0026); s.box('leafs', -w / 2 + .001, w / 2 - .003, a, .006, z, z + t * .86, 0); z += t
    s.lamp((-.1, -.5, .4), (0, 0, 0), .3, .3, (8.0, 6.8, 5.0)); s.lamp((.3, -.5, 0), (0, 0, 0), .3, .3, (2.4, 2., 1.4)); n = 512 if q else 900; save(f'{out}/edge_.webp', film(s.shoot(('flat', (0, -.3, d / 2), (0, 1, d / 2), w, d), n, int(n * d / w), 64 if q else 256), .8, 0), q=82)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); q = 'q' in sys.argv[2:]
    for n in sys.argv[2:]:
        if n != 'q': t0 = time.time(); SETS[n](out, q); print(n, round(time.time() - t0, 1), 's', flush=True)
