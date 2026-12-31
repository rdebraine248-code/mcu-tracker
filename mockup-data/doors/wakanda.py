# Wakanda's way in, each piece from a film: python3 wakanda.py OUT [q] name...
#   jungle  the hillside that isn't there: what anybody flying over sees (Black Panther; Infinity War's dome). city, the Golden City behind it
#   way1, lwall, lleaf  the palace: dark bronze and gold, glyphs, a floor of green glass, windows onto the city; the doors of the throne room, struts over black and a silver post down the edge of each
#   way2  the train line into Mount Bashenga: two tracks of light, white bars, amber louvres, blue ore. pan, a wall of vibranium with the mask in it
#   room0..2  Shuri's lab; tab, hud  the glass tablet; paper, what's on it when it's lit
import mystic; from mystic import *
SETS = {}; place = lambda f: SETS.setdefault(f.__name__, f); W3 = W2
CL = open(HERE + '/../themes/wakanda/cloth2.js', encoding='utf-8').read(); CL = CL[CL.index('A("black-panther-wakanda"'):]; MASK, MLINE, CROWN = [paths(re.search(r'\b' + k + r' = "([^"]+)"', CL)[1], 1.) for k in ('BASE', 'PL', 'CR')]
def fit(g, w, o=None): x0, z0, x1, z1 = (o or g).bounds; k = w / (x1 - x0); return sa.affine_transform(g, [k, 0, 0, k, -k * (x0 + x1) / 2, -k * (z0 + z1) / 2])
def script(n, seed):   # their signs, built as those of the Cross River are: arcs back to back, crossed strokes, rings, ladders; each in a box 1 by 1
    r = rnd(seed); O = []; w = .115; l = lambda *P: sg.LineString(P).buffer(w / 2, cap_style='flat'); ar = lambda cx, cz, R, a, b: sg.LineString([(cx + R * math.cos(math.radians(t)), cz + R * math.sin(math.radians(t))) for t in np.linspace(a, b, 24)]).buffer(w / 2, cap_style='flat'); K = [
        [ar(-.52, 0, .42, -62, 62), ar(.52, 0, .42, 118, 242), l((-.10, 0), (.10, 0))], [l((-.36, -.42), (.36, .42)), l((-.36, .42), (.36, -.42)), shift(disc(.075, 12), 0, .36), shift(disc(.075, 12), 0, -.36)], [ar(0, .02, .40, 20, 160), ar(0, .02, .20, 0, 360), l((-.4, -.36), (.4, -.36))], [l((0, -.46), (0, .46)), ar(0, .24, .26, 180, 360), ar(0, -.24, .26, 0, 180)],
        [l((-.38, .40), (0, .08), (.38, .40)), l((-.38, .06), (0, -.26), (.38, .06)), shift(disc(.08, 12), 0, -.40)], [ar(0, 0, .40, 40, 320), shift(disc(.10, 16), .02, 0)], [l((-.26, -.44), (-.26, .44)), l((.26, -.44), (.26, .44)), l((-.26, .22), (.26, .02)), l((-.26, -.06), (.26, -.26))], [l((0, .46), (.36, 0), (0, -.46), (-.36, 0), (0, .46)), shift(disc(.09, 12), 0, 0)], [ar(-.16, .16, .24, 60, 330), ar(.16, -.16, .24, 240, 510)]]
    p = [int(r.integers(9))]
    while len(p) < n: k = int(r.integers(9)); p.append(k) if k not in p[-3:] else 0
    return [so.unary_union(K[k]) for k in p]
def three_(s, out, name, L, q, ex, warm=(1, 1, 1), sp=128, bloom=.1):   # as three(), with pictures that shine in it
    h = 320 if q else 512; w = int(round(h * L / (2 * W2)))
    for k, a, b in (('wall', (.02, L / 2, 0), (-1, L / 2, 0)), ('floor', (0, L / 2, .02), (0, L / 2, -1)), ('roof', (0, L / 2, -.02), (0, L / 2, 1))): f = k == 'wall'; save(f'{out}/{name}-{k}.webp', film(rooms.shoot(s, ('flat', a, b, L, 2 * W2) if f else ('flat', a, b, 2 * W2, L), *((w, h) if f else (h, w)), 40 if q else sp), ex, bloom, warm), q=82)
# ---- the hillside
@place
def jungle(out, q):
    s = Set(); r = rnd(23); [s.mat(f'l{i}', c, rough=.55, spec=.35) for i, c in enumerate([(.045, .100, .022), (.070, .130, .026), (.030, .075, .022), (.105, .150, .034), (.055, .095, .045)])]; s.mat('soil', (.010, .018, .006), rough=1.); s.mat('core', (.016, .036, .008), rough=1.); s.mat('bark', (.22, .19, .15), rough=.9)
    N = noise(256, 6, 801, 1.6, 1.6, .6); X, Y = np.meshgrid(np.linspace(-20, 20, 160), np.linspace(2.6, 30, 160)); g_ = lambda x, y: -2.9 + 1.22 * (np.asarray(y) - 4) + 2.6 * (N[((np.asarray(x) * 9 + 512) % 256).astype(int), ((np.asarray(y) * 9) % 256).astype(int)] - .5); Hh = cv2.GaussianBlur(g_(X, Y).astype(np.float32), (0, 0), 3); land_(s, 'soil', X, Y, Hh); at = lambda x, y: float(Hh[int(np.clip((y - 2.6) / 27.4 * 159, 0, 159)), int(np.clip((x + 20) / 40 * 159, 0, 159))])
    m = 170 if q else 620
    for k in range(5):
        C, R = [], []
        for _ in range(420):
            y = 3.4 + 23 * r.random() ** 1.05; x = r.uniform(-1.3, 1.3) * y; a = r.uniform(.30, .56) * (1.35 if r.random() < .12 else 1) * (1 + .045 * (y - 4)); z = at(x, y) + a * .7; C.append((x, y, z)); R.append((a, a, a * r.uniform(.55, .8)))
            for _ in range(2): d = r.uniform(-.6, .6, 2) * a; b = a * r.uniform(.45, .7); C.append((x + d[0], y + d[1], z + a * r.uniform(.05, .4))); R.append((b, b, b * .7))
        s.leaves(f'l{k}', C, R, m // 2 + 30, .062, 31 + k); s.blobs('core', C, np.array(R) * .66)
    for i in range(70):   # the tall ones, standing clear of the rest
        y = 4.2 + 17 * r.random(); x = r.uniform(-1.1, 1.1) * y; z = at(x, y); h = r.uniform(.9, 1.7); s.pipe('bark', (x, y, z), (x + r.uniform(-.1, .1), y, z + h), .028, 8, .018); s.leaves(f'l{i % 5}', [(x, y, z + h), (x + .16, y, z + h * .86), (x - .18, y - .1, z + h * .92)], [(.42, .42, .13), (.26, .26, .10), (.26, .26, .10)], m, .050, 200 + i)
    s.L.append({'type': 'directional', 'direction': [.72, .42, -.55], 'irradiance': {'type': 'rgb', 'value': [15., 11.6, 6.6]}}); n = 700 if q else 1500; im = s.shoot(('eye', (0, 0, 0), (0, 1, 0), 2 * math.degrees(math.atan(1.22))), n, n, 32 if q else 128, sky=(.42, .56, .66)); d = np.where(s.depth <= 0, 60, s.depth); im = fog(im * 1.15, d, 6.5, 40, (.60, .66, .58), 1.3); save(f'{out}/jungle.webp', film(im, 1.0, .10, (1.03, 1, .95)), q=78)
# ---- the Golden City, early, from the palace
def tower(s, k, x, y, h, w, kind, r):
    T = lambda m, P, n=40: s.turn(m, P, n, UP, (x, y, -3.2)); H = h
    if kind == 0:   # floors stacked, each with a rim, and a cone of a roof
        T('t%d' % k, [(w, 0), (w * .94, H)]); [T('rim', [(w * .95, z), (w * 1.09, z + .015), (w * 1.09, z + .05), (w * .95, z + .06)]) for z in np.arange(.3, H, .21)]; T('gold', [(w * .98, H), (w * .8, H + w * .5), (w * .3, H + w * 1.7), (.012, H + w * 3.2)])
    elif kind == 1:   # a drum with fins down it, a dome in a cage
        T('t%d' % k, [(w * .86, 0), (w * .86, H)]); [s.box('rim', x + math.cos(a) * w * .93 - .02, x + math.cos(a) * w * .93 + .02, y + math.sin(a) * w * .93 - .02, y + math.sin(a) * w * .93 + .02, -3.2, -3.2 + H, 0) for a in np.linspace(0, 2 * np.pi, 18, endpoint=False)]; T('rim', [(w, H), (w * 1.12, H + .04), (w * 1.12, H + .14), (w, H + .18)]); T('gold', [(w * math.cos(a), H + .16 + w * 1.0 * math.sin(a)) for a in np.linspace(0, math.pi / 2, 14)]); T('rim', [(w * .3, H + .14 + w), (w * .34, H + .2 + w), (.03, H + .5 + w)])
    elif kind == 2:   # a bullet, banded
        P = [(w * (1 - (z / H) ** 3.2) ** .5 + .01, z) for z in np.linspace(0, H * .998, 40)]; T('t%d' % k, P); [T('rim', [(p + .002, z - .012), (p + .03, z), (p + .002, z + .012)]) for p, z in P[3:-4:2]]
    elif kind == 3:   # a blade of glass
        for i, f in enumerate((1, .8, .62)): s.box('glassy', x - w * f, x + w * f, y - w * .35 + i * .02, y + w * .35 - i * .02, -3.2, -3.2 + H * (1 + i * .16), .03, rot(0)); s.box('rim', x - w * .06, x + w * .06, y - w * .5, y - w * .3, -3.2, -3.2 + H * 1.36, 0)
    else:   # terraces with things growing on them
        for i in range(4): f = 1 - i * .2; s.box('t%d' % k, x - w * 1.5 * f, x + w * 1.5 * f, y - w * f, y + w * f, -3.2 + H * i / 4, -3.2 + H * (i + 1) / 4, .02); s.leaves('green', [(x + r.uniform(-1.4, 1.4) * w * f, y - w * f, -3.2 + H * (i + 1) / 4) for _ in range(5)], [(.14, .10, .08)] * 5, 60, .04, int(r.integers(9999)))
def town(q):
    s = Set(); r = rnd(41); [s.mat(f't{i}', c, rough=.7, spec=.3) for i, c in enumerate([(.30, .24, .175), (.20, .165, .14), (.36, .31, .26), (.24, .155, .10)])]; s.mat('rim', (.30, .26, .22), rough=.5, metal=.3); s.mat('gold', (.55, .33, .13), rough=.35, metal=.7); s.mat('glassy', (.20, .21, .22), rough=.30, metal=.5); s.mat('green', (.08, .15, .04), rough=.7); s.mat('land', (.035, .042, .022), rough=1., tex=np.clip(.5 + noise(1024, 9, 811, 6, 6, .7), .2, 1.2), uv=20.)
    X, Y = np.meshgrid(np.linspace(-60, 60, 160), np.linspace(4, 90, 160)); N = noise(256, 6, 813, 1.4, 1.4); land_(s, 'land', X, Y, -3.3 + np.clip((Y - 44) / 40, 0, 1) ** 1.4 * 24 * (.3 + cv2.resize(N, (160, 160)))); P = []
    for i in range(1500):
        d = 7 + 40 * r.random() ** .75; x = r.uniform(-1.1, 1.1) * d
        if all((x - a) ** 2 + (d - b) ** 2 > .95 + .02 * d for a, b in P): P.append((x, d))
    for i, (x, d) in enumerate(P[:330]): k = int(r.integers(4)); tower(s, k, x, d, r.uniform(1.5, 3.6) * (1.6 if r.random() < .15 else 1), r.uniform(.26, .50), int(r.choice([0, 1, 2, 3, 4], p=[.27, .17, .2, .14, .22])), r)
    s.leaves('green', [(r.uniform(-1.1, 1.1) * d, d, -3.1) for d in 7 + 34 * r.random(500)], [(.5, .5, .3)] * 500, 60, .08, 77); s.L.append({'type': 'directional', 'direction': [-.80, -.42, -.34], 'irradiance': {'type': 'rgb', 'value': [13., 7.6, 3.4]}}); w, h = (760, 420) if q else (1500, 830)
    im = s.shoot(('eye', (0, 0, 0), (0, 1, .02), 88), w, h, 32 if q else 100, sky=(.36, .40, .48)); d = np.where(s.depth <= 0, 90, s.depth); im = fog(im, d, 8, 66, (.98, .62, .34), 1.15) if 0 else np.where((s.depth <= 0)[..., None], np.array((.98, .62, .34), np.float32), fog(im, np.minimum(d, 57), 8, 66, (.98, .62, .34), 1.15)); return im
def cityim(q):   # once is enough
    p = os.path.join(TMPD, f'city{int(q)}.npy')
    if not os.path.exists(p): np.save(p, town(q))
    return np.load(p)
TMPD = '/tmp/claude-0/s/012384828940/scratchpad/door' if os.path.isdir('/tmp/claude-0/s/012384828940/scratchpad/door') else tempfile.gettempdir()
@place
def city(out, q): save(f'{out}/city.webp', film(cityim(q), 1.0, .14), q=80)
# ---- the palace
def palace(s): steel(s, 'dark', (.052, .044, .044), 821, .38, .5, amt=.5); steel(s, 'dk2', (.080, .066, .062), 823, .34, .55, amt=.5); steel(s, 'gold', (.50, .315, .115), 825, .30, .85, amt=.45); s.mat('lit', (1, .8, .5), emit=(6.5, 4.0, 1.7)); s.mat('sil', (.62, .60, .66), rough=.22, metal=.95); s.mat('gap', (.006, .005, .006), rough=.9); s.mat('fl', (.022, .050, .052), rough=.30, spec=.55); s.mat('vein', (.42, .50, .47), rough=.3, spec=.5)
@place
def way1(out, q):
    s = Set(); L = 1.7; palace(s); im = cityim(q) * .8; r = rnd(5); B = [(.17, .75), (.95, 1.53)]
    for g in GG:
        sd = lambda k, a, b, c, d, o, v=.006, i=.0: s.box(k, *sx(g, W2 - o, W2 + .06 - i), a, b, c, d, v); sd('dark', -.02, L + .02, -W2, -.44, .0, 0); sd('dark', -.02, L + .02, .50, W2, .0, 0); [sd('dark', a, b, -.44, .50, .0, 0) for a, b in ((-.02, .17), (.75, .95), (1.53, 1.72))]
        [sd('dk2', -.02, L + .02, -W2 + i * .052, -W2 + (i + 1) * .052, .075 - i * .024, .006) for i in range(3)]; sd('gold', -.02, L + .02, -.452, -.438, .016, .003); sd('gold', -.02, L + .02, .498, .512, .016, .003)
        for y in (.0, .85, 1.70):   # gold uprights, stepped, a line of signs up the front of each
            sd('dk2', y - .10, y + .10, -.45, .60, .030, .008); sd('gold', y - .070, y - .030, -.45, .56, .052, .006); sd('gold', y + .030, y + .070, -.45, .56, .052, .006); sd('gold', y - .030, y + .030, .30, .56, .060, .006); sd('gold', y - .030, y + .030, -.45, -.30, .060, .006); sd('gap', y - .030, y + .030, -.30, .30, .034, 0)
            [s.plate('lit', sa.scale(G, .034, .040, origin=(0, 0)), -.0365, -.034, 0, rot(-90 * g, 'z'), (g * W2, y, -.255 + i * .057)) for i, G in enumerate(script(10, 7 + int(y * 10)))]
        for a, b in B:   # tall panes, thin bars
            [sd('dk2', c - .006, c + .006, -.44, .50, .008, .002) for c in np.linspace(a, b, 4)[1:-1]]; sd('dk2', a, b, .30, .312, .008, .002); [sd('gold', c, c + .010, -.44, .50, .012, .002) for c in (a, b - .010)]
            u0 = .5 + g * .22 * (a - .9) + g * .10; H, W = im.shape[:2]; cw = int(H * .60 / .98); x0 = int(np.clip(W * (.32 + .34 * (a > .5)) - cw / 2 + g * 60, 0, W - cw)); P = im[::-1, x0:x0 + cw] * 1.25; card(s, 'c', P, lambda u, v, a=a, b=b, g=g: (g * (W2 + .05), (a - .01) + (b - a + .02) * (u if g < 0 else 1 - u), -.46 + .98 * v)); s.lamp((g * (W2 + .40), (a + b) / 2 - .1, .46), (-g * .3, (a + b) / 2 + .2, -.5), .5, .6, (20., 13.5, 7.2))
    # underfoot: green glass, a web of pale lines let in; overhead dark ribs and thin gold
    s.box('fl', -W2 - .1, W2 + .1, -.05, L + .05, -W2 - .1, -W2, 0); G = [seg((-.55, 0), (-.55, L), .010), seg((.55, 0), (.55, L), .010), disc(.36, 60).difference(disc(.349, 60)), disc(.23, 60).difference(disc(.223, 60))] + [seg((.23 * math.cos(a), .23 * math.sin(a)), (.80 * math.cos(a), .80 * math.sin(a)), .008) for a in np.arange(12) * math.pi / 6 + .26]; G = shift(so.unary_union(G[2:]), 0, L / 2).intersection(sg.box(-.55, 0, .55, L)).union(so.unary_union(G[:2])); s.plate('vein', G, 0, .001, 0, UP, (0, 0, -W2 + .0015)); s.box('dark', -W2 - .1, W2 + .1, -.05, L + .05, W2, W2 + .1, 0)
    for i in range(9): y = .05 + i * .2; s.box('dk2', -W2, W2, y, y + .07, W2 - .030, W2, .006); s.box('gold', -.52, .52, y + .128, y + .134, W2 - .008, W2, .001)
    s.plate('gold', so.unary_union([disc(.30, 80).difference(disc(.27, 80)), disc(.20, 80).difference(disc(.19, 80))]), -.050, -.02, .004, np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]]), (0, L / 2, W2 - .07)); s.box('gap', -W2, W2, L + .02, L + .05, -W2, W2, 0); [s.spot((x, y, W2 - .09), (x * .4, y, -1), (.17, .14, .11), 72) for x in (-.3, .3) for y in (.3, .85, 1.4)]; three_(s, out, 'way1', L, q, 1.35, (1.02, 1, .97), bloom=.12)
LX, L0, L1 = .40, -.565, .47
def plight(s, k=1.): s.lamp((-.6, -1.4, .9), (0, 0, 0), .8, .5, (7.6 * k, 5.9 * k, 4.2 * k)); s.lamp((.8, -1.2, .1), (0, 0, 0), .4, .9, (3.0 * k, 2.6 * k, 3.6 * k)); s.lamp((0, -.7, -1.0), (0, 0, -.2), 1., .3, (1.2 * k, 1.5 * k, 1.6 * k))
@place
def lwall(out, q):   # round the doors: black, and an eight-sided arch of gold inside another
    s = Set(); palace(s); O = lambda a, c, top: sg.Polygon([(-a, -W2 - .1), (a, -W2 - .1), (a, top - c), (a - c, top), (-a + c, top), (-a, top - c)]); hole = sg.box(-LX, L0, LX, L1); s.plate('dark', sg.box(-W2 - .1, -W2 - .1, W2 + .1, W2 + .1).difference(O(.56, .12, .60)), 0, .1, .0); s.plate('gold', O(.56, .12, .60).difference(O(.505, .10, .555)), -.040, .05, .008); s.plate('dk2', O(.505, .10, .555).difference(hole), -.012, .05, .004); s.plate('gold', O(.462, .086, .520).difference(O(.438, .078, .500)), -.026, .02, .005)
    for g in GG: [s.plate('lit', shift(sa.scale(G, .026, .032, origin=(0, 0)), g * .4835, -.42 + i * .072), -.0135, -.012, 0) for i, G in enumerate(script(12, 60 + g))]; s.plate('gold', sg.box(*sorted((g * .575, g * .600)), 0, 0).envelope if 0 else sg.box(min(g * .578, g * .600), -W2, max(g * .578, g * .600), .50), -.014, .01, .003)
    s.plate('dk2', sg.box(-LX - .03, -W2, LX + .03, L0), -.03, .05, .005); s.plate('gold', sg.box(-.05, .512, .05, .536).buffer(.004), -.05, -.02, .003); plight(s); wall(s, out, 'lwall', q, 1.25, 200)
@place
def lleaf(out, q):   # the left of the two: struts over black, gold down the outside, and down the edge where they meet a post of silver in gold collars
    s = Set(); palace(s); w = LX; s.plate('dark', sg.box(.002, L0 + .002, w - .001, L1 - .002), 0, .03, .003); s.plate('gold', sg.box(.004, L0 + .004, .024, L1 - .004), -.016, .01, .004); I = sg.box(.030, L0 + .012, w - .066, L1 - .012); r = rnd(9); xs = np.linspace(.030, w - .066, 5)
    [s.box('dk2', x - .004, x + .004, -.014, .01, L0 + .012, L1 - .012, .002) for x in xs]; P = [((0, 0), (2, .16)), ((2, .16), (4, .02)), ((2, .16), (1, .36)), ((1, .36), (4, .30)), ((0, .30), (1, .36)), ((4, .30), (3, .50)), ((1, .36), (0, .58)), ((3, .50), (0, .58)), ((3, .50), (4, .70)), ((0, .58), (2, .78)), ((2, .78), (4, .70)), ((2, .78), (1, 1.0)), ((2, .78), (4, .98))]; zz = lambda t: L0 + .02 + t * (L1 - L0 - .04)
    [s.pipe('sil' if i % 3 == 1 else 'dk2', (xs[a], -.020 - .004 * (i % 2), zz(b)), (xs[c], -.020 - .004 * (i % 2), zz(d)), .0075, 16) for i, ((a, b), (c, d)) in enumerate(P)]; [s.turn('gold', [(0, -.036), (.012, -.036), (.015, -.030), (.015, 0)], 24, at=(xs[a], 0, zz(b))) for a, b in ((2, .16), (1, .36), (3, .50), (0, .58), (2, .78), (4, .30), (4, .70))]
    x = w - .034; s.box('gap', w - .064, w - .002, -.004, .01, L0 + .004, L1 - .004, 0); s.pipe('sil', (x, -.024, L0 + .012), (x, -.024, L1 - .012), .021, 48); [s.pipe('gold', (x, -.024, z - .028), (x, -.024, z + .028), .026, 48) for z in (L0 + .07, -.06, L1 - .07)]; s.box('gold', w - .012, w - .002, -.030, .01, L0 + .004, L1 - .004, .002); plight(s, 1.05); door(s, out, 'lleaf', q, 1.35, (0, w, L0, L1), 200)
# ---- into the mountain
@place
def way2(out, q):
    s = Set(); L = 1.7; r = rnd(3); k = noise(1024, 9, 831, 3, 3, .72); s.mat('rock', (.052, .056, .070), rough=.85, spec=.3, tex=np.clip(.4 + 1.1 * k, .1, 1.3), bump=k, bs=.10, uv=1.4); steel(s, 'dark', (.034, .036, .042), 833, .34, .5, amt=.5); steel(s, 'dk2', (.060, .063, .072), 835, .32, .55, amt=.5); s.mat('wh', (.9, .95, 1), emit=(13., 14.5, 16.)); s.mat('amb', (1, .6, .3), emit=(4.4, 1.9, .62)); s.mat('blue', (.1, .3, 1), emit=(.10, .62, 2.6)); s.mat('blu2', (.1, .3, 1), emit=(.05, .26, .95)); s.mat('trk', (.9, .95, 1), emit=(5.4, 5.8, 6.2)); s.mat('gap', (.004, .004, .005), rough=.9)
    # rock each side, cut back in ledges, ore in the cracks of it
    for g in GG:
        U, V = np.meshgrid(np.linspace(-.05, L + .05, 240), np.linspace(-W2 - .02, W2 + .02, 180)); N = noise(256, 7, 841 + g, 1.3, 2.2, .6); D = cv2.resize(N, (240, 180)); D = np.floor(D * 7) / 7 * .6 + D * .4; X = g * (W2 + .13 - .15 * D * np.clip(1.15 - .5 * (V + W2), .5, 1.2)); n_, m_ = X.shape; i = (np.arange(n_ - 1)[:, None] * m_ + np.arange(m_ - 1)).ravel(); s.add('rock', np.c_[X.ravel(), U.ravel(), V.ravel()], np.r_[np.c_[i, i + 1, i + m_ + 1], np.c_[i, i + m_ + 1, i + m_]])
        dd = lambda y_, z_: float(abs(X[int(np.clip((z_ + W2 + .02) / (2 * W2 + .04) * 179, 0, 179)), int(np.clip((y_ + .05) / (L + .1) * 239, 0, 239))]))
        for j in range(15):
            y0_, z0_ = r.uniform(.05, L - .05), r.choice([r.uniform(-.48, -.30), r.uniform(.16, .56)])
            for _ in range(int(r.integers(7, 16))): y_, z_ = y0_ + r.normal(0, .035), z0_ + r.normal(0, .018); h = r.uniform(.008, .026); a = np.array([-g * r.uniform(.4, 1), r.uniform(-.7, .7), r.uniform(-.7, .7)]); a /= np.linalg.norm(a); o_ = np.array([g * dd(y_, z_), y_, z_]); s.pipe('blue' if r.random() < .3 else 'blu2', o_ - a * h * .4, o_ + a * h, h * .34, 5, h * .06)
        for y in (.21, .635, 1.06, 1.485):   # a white bar in its housing, amber louvres on the far side of it
            s.pipe('dk2', (g * (W2 - .035), y, -W2 + .06), (g * (W2 - .015), y, .40), .020, 24); s.pipe('wh', (g * (W2 - .058), y, -.30), (g * (W2 - .042), y, .30), .0085, 20); s.box('dk2', *sx(g, W2 - .09, W2), y - .035, y + .035, -W2, -W2 + .10, .008)
            for j in range(5): z = -.21 + j * .058; s.box('amb', *sx(g, W2 - .040, W2 - .032), y + .060, y + .265, z, z + .020, .001); s.box('dk2', *sx(g, W2 - .058, W2), y + .050, y + .275, z + .022, z + .032, .002)
            s.box('dark', *sx(g, W2 - .032, W2 + .06), y + .045, y + .280, -.25, .10, .004)
        s.box('dk2', *sx(g, W2 - .13, W2), -.05, L + .05, -W2 - .02, -W2 + .030, .008)
    # the track: dark setts, two ladders of light
    y = -.05; s.box('gap', -W2, W2, -.05, L + .05, -W2 - .1, -W2 - .004, 0)
    for i in range(24):
        for j in range(-6, 7): x = j * .098 + (i % 2) * .049; (s.box('dark', x + .0015, x + .0965, y + i * .076 + .0015, y + i * .076 + .0745, -W2 - .03, -W2 + r.uniform(-.0015, .0015), .003) if abs(x + .049) < .60 else 0)
    for g in GG: s.box('dk2', *sx(g, .085, .150), -.05, L + .05, -W2, -W2 + .006, .002); [s.box('trk', *sx(g, .094, .141), i * .0425 + .004, i * .0425 + .0385, -W2, -W2 + .0068, 0) for i in range(40)]
    # overhead: black plates full of blue signs, an amber lamp down the middle
    s.box('gap', -W2, W2, -.05, L + .05, W2 + .005, W2 + .1, 0); G = script(200, 90); c = 0
    for i in range(10):
        for j in range(-4, 4): x, y_ = j * .155 + .0775, i * .17 + .085; s.box('dark', x - .075, x + .075, y_ - .082, y_ + .082, W2 - .004 - .012 * ((i + j) % 2), W2 + .02, .004); s.plate('blue' if (i * 3 + j) % 4 else 'blu2', sa.scale(G[c], .062, .072, origin=(0, 0)), -.0012, 0, 0, np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]) @ np.diag([1, -1, 1]) if 0 else np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]]), (x, y_, W2 - .004 - .012 * ((i + j) % 2))) if abs(j + .5) > 1 else s.box('amb', x - .040, x + .040, y_ - .05, y_ + .05, W2 - .006 - .012 * ((i + j) % 2), W2, .001); c += 1
    s.box('gap', -W2, W2, L + .02, L + .05, -W2, W2, 0); [s.spot((0, y, .45), (0, y, -1), (.028, .045, .085), 70) for y in (.3, .85, 1.4)]; [s.spot((0, y, -.45), (g, y, .2), (.030, .055, .12), 60) for y in (.4, 1.3) for g in GG]; three_(s, out, 'way2', L, q, 1.25, bloom=.16)
# ---- vibranium: plates that fit each other, no two lying quite the same way, and the mask in silver over them
def tris(n=11):   # the wall in triangles: rows of them, points up and points down (show.js has the same)
    a = 2 * W2 / (n - .5); h = 2 * W2 / round(2 * W2 / (a * .8660)); O = []
    for j in range(int(round(2 * W2 / h))):
        for i in range(-1, 2 * n + 1): x = -W2 + (i - (j % 2)) * a / 2 - a * .25; z = -W2 + j * h; up = i % 2 == 0; O.append(((x, z), (x + a, z), (x + a / 2, z + h)) if up else ((x, z + h), (x + a / 2, z), (x + a, z + h)))
    return O
@place
def pan(out, q):
    s = Set(); r = rnd(12); n = noise(1024, 9, 851, 3, 3, .7); s.mat('vib', (.030, .027, .038), rough=.27, metal=.6, spec=.6, tex=np.clip(.7 + .6 * n, .1, 1.3), bump=noise(1024, 9, 853, 30, 30, .7), bs=.0012, uv=.6); s.mat('vio', (.6, .3, 1), emit=(.16, .040, .44)); s.mat('sil', (.64, .62, .70), rough=.20, metal=.95); s.mat('dsil', (.20, .19, .24), rough=.3, metal=.8); box = sg.box(-W2, -W2, W2, W2); s.box('vio', -W2, W2, .012, .02, -W2, W2, 0); mk = fit(MASK, .66); ml = fit(MLINE, .66, MASK); mk, ml = shift(mk, 0, .03), shift(ml, 0, .03)
    for T in tris():
        p = sg.Polygon(T).buffer(-.0022, join_style='mitre').intersection(box)
        if p.is_empty: continue
        c = np.array(p.centroid.coords[0]); tilt = r.normal(0, .055, 2); i = p.buffer(-.007, join_style='mitre'); i = i if not i.is_empty and i.geom_type == 'Polygon' else p.buffer(-.001)
        O = np.array(p.exterior.coords)[:-1]; I = np.array([i.exterior.interpolate(i.exterior.project(sg.Point(*o))).coords[0] for o in O]); y = lambda P, b: b + (P - c) @ tilt; m = len(O); V = np.r_[np.c_[O[:, 0], np.full(m, .014), O[:, 1]], np.c_[O[:, 0], y(O, -.002), O[:, 1]], np.c_[I[:, 0], y(I, -.010), I[:, 1]], [[c[0], -.010 - .006 * (p.area > .003), c[1]]]]; a = np.arange(m); b = (a + 1) % m; F = np.r_[np.c_[a, b, b + m], np.c_[a, b + m, a + m], np.c_[a + m, b + m, b + 2 * m], np.c_[a + m, b + 2 * m, a + 2 * m], np.c_[a + 2 * m, b + 2 * m, np.full(m, 3 * m)]]; s.add('vib', V, F)
    s.plate('vib', mk, -.034, .0, .007); s.plate('sil', ml.intersection(mk.buffer(-.004)), -.0385, -.030, .0012); s.plate('sil', mk.difference(mk.buffer(-.0055)), -.0375, -.02, .0012)
    s.lamp((-.8, -1.2, .8), (0, 0, 0), .5, .9, (5.6, 5.6, 7.4)); s.lamp((.95, -1.0, -.1), (0, 0, 0), .3, 1.2, (7.2, 2.6, 13.)); s.lamp((-1.1, -.7, -.4), (0, 0, 0), .2, 1.0, (1.6, 2.6, 7.)); s.lamp((0, -1.2, -1.1), (0, 0, -.3), 1.2, .3, (2.2, 2.4, 2.8)); s.lamp((.5, -2.2, .9), (0, 0, .05), 2.6, 1.6, (1.9, 1.8, 2.2)); wall(s, out, 'pan', q, 1.5, 256)
# ---- Shuri's lab
class LA: E = dict(room0=(0, 3.95, 0), room1=(0, 5.52, .10), room2=(0, 6.30, -.015)); PT = -.285
LZ, LT, LXX = 9.3, 1.45, 2.5
def hudim(w, h, seed, kind=0):   # what's on their glass: thin blue drawing, red marks on it
    H = 900; W = int(H * w / h); k = H / 900; im = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(im); r = rnd(seed); B, D, R_, Wt = (60, 170, 255), (20, 66, 120), (255, 60, 44), (190, 232, 255)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(6, 18, 34))
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(6, 18, 34))
    n = max(1, W // 700)
    for i in range(n):
        cx, cy, R = W * (i + .5) / n + r.uniform(-40, 40), H * r.uniform(.40, .56), H * r.uniform(.20, .28)
        for q_, wd, c in ((1., 5, B), (.90, 2, D), (.70, 3, B), (.46, 2, B), (.2, 4, Wt)): a0 = r.uniform(0, 360); d.arc([cx - R * q_, cy - R * q_, cx + R * q_, cy + R * q_], a0, a0 + r.uniform(200, 360), fill=c, width=wd)
        for a in np.arange(24) * math.pi / 12: d.line([(cx + R * .93 * math.cos(a), cy + R * .93 * math.sin(a)), (cx + R * 1.0 * math.cos(a), cy + R * 1.0 * math.sin(a))], fill=B, width=3)
        for _ in range(4): a = r.uniform(0, 6.28); x, y = cx + R * .7 * math.cos(a), cy + R * .7 * math.sin(a); d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=R_); X = cx + (1.45 if x > cx else -1.45) * R; d.line([(x, y), (X, y - 60)], fill=R_, width=3); [d.rectangle([X + (0 if x > cx else -150), y - 66 + j * 18, X + (0 if x > cx else -150) + r.uniform(60, 150), y - 58 + j * 18], fill=B if j else R_) for j in range(5)]
    for i in range(int(W / 90)): x = r.uniform(30, W - 120); y = r.choice([r.uniform(30, H * .13), r.uniform(H * .86, H - 40)]); d.rectangle([x, y, x + r.uniform(30, 110), y + 7], fill=(B, D, R_, Wt)[int(r.integers(4))])
    return np.array(im).astype(np.float32) / 255
def mine(q):   # what's out there: the vibranium, blue all the way down
    n = 700; k = noise(1024, 9, 861, 3, 2, .74)[:n, :n]; c = noise(1024, 9, 863, 40, 26, .8)[:n, :n]; e = np.clip(c * 3.4 - 1.95, 0, 1) * np.clip(k * 2.6 - 1.05, 0, 1); z = np.linspace(1, .5, n)[:, None]; im = (k[..., None] ** 2) * np.array((.008, .040, .13)) * z[..., None] * 2.6 + e[..., None] * np.array((.08, .40, 1.3)); return cv2.GaussianBlur(im.astype(np.float32), (0, 0), .8)
def lab(s):
    r = rnd(8); k = noise(1024, 9, 871, 5, 1.2, .72); s.mat('rock', (.092, .074, .062), rough=.88, spec=.25, tex=np.clip(.4 + 1.0 * k, .1, 1.3), bump=k, bs=.09, uv=1.8); s.mat('flo', (.013, .013, .017), rough=.24, spec=.5, tex=np.clip(.7 + .5 * noise(1024, 8, 873), .1, 1.2), uv=1.5); s.mat('web', (.72, .73, .76), rough=.35, spec=.5); s.mat('wht', (.70, .71, .74), rough=.26, spec=.5, clear=.4); s.mat('top', (.60, .61, .65), rough=.30, spec=.5); s.mat('seam', (.05, .05, .06), rough=.6); s.mat('fr', (.020, .021, .025), rough=.35, metal=.4); s.mat('strip', (.9, .95, 1), emit=(9., 10., 11.5)); s.mat('soft_', (.9, .95, 1), emit=(2.5, 2.8, 3.3)); s.mat('disc_', (.95, .97, 1), emit=(4.2, 4.4, 4.7)); s.mat('gls', (.03, .06, .09), rough=.08, spec=.6); s.mat('vio', (.6, .3, 1), emit=(2.2, .8, 5.)); s.mat('blk', (.018, .018, .021), rough=.5)
    PT = LA.PT; s.box('flo', -LXX - .1, LXX + .1, 4.4, LZ + .1, F - .1, F, 0)
    # the floor's white web
    P = sg.MultiPoint([(r.uniform(-2.7, 2.7), r.uniform(4.2, 9.5)) for _ in range(46)]); C = so.voronoi_diagram(P, sg.box(-3, 4, 3, 10)); G = so.unary_union([c.boundary.buffer(.0075, cap_style='flat', join_style='mitre') for c in C.geoms]).intersection(sg.box(-LXX, 4.4, LXX, LZ)); s.plate('web', G, 0, .0015, 0, UP, (0, 0, F))
    # rock: both sides and overhead
    def cliff(k, A, B, C_, sd, amp, nn=(200, 170)):
        U, V = np.meshgrid(np.linspace(0, 1, nn[0]), np.linspace(0, 1, nn[1])); N = noise(256, 7, sd, 5, 1.1, .62); D = cv2.resize(N, nn) - .5; A, B, C_ = map(np.array, (A, B, C_)); n = np.cross(B - A, C_ - A).astype(float); n /= np.linalg.norm(n); X = A + (B - A) * U[..., None] + (C_ - A) * V[..., None] + n * (D[..., None] * amp); h, w = U.shape; i = (np.arange(h - 1)[:, None] * w + np.arange(w - 1)).ravel(); s.add(k, X.reshape(-1, 3), np.r_[np.c_[i, i + 1, i + w + 1], np.c_[i, i + w + 1, i + w]])
    cliff('rock', (-LXX - .1, 4.3, F - .1), (-LXX - .1, LZ + .3, F - .1), (-LXX - .1, 4.3, LT + .1), 881, .55); cliff('rock', (LXX + .1, LZ + .3, F - .1), (LXX + .1, 4.3, F - .1), (LXX + .1, LZ + .3, LT + .1), 883, .55); cliff('rock', (-LXX, 4.3, LT), (LXX, 4.3, LT), (-LXX, LZ + .3, LT), 885, .40)
    # the far wall: tall windows in black frames, the blue of the mine behind them
    m = mine(0); xs = np.linspace(-1.62, 1.62, 5); [card(s, 'm', m[:, int(i * 60):int(i * 60) + 420] * 1.5, lambda u, v, a=a, b=b: (a + (b - a) * u, LZ + .02, F + .12 + 1.62 * v)) for i, (a, b) in enumerate(zip(xs[:-1], xs[1:]))]
    [(s.box('fr', x - .055, x + .055, LZ - .16, LZ + .06, F, LT, .010), s.box('strip', x - .006, x + .006, LZ - .166, LZ - .158, F + .62, F + 1.22, .001)) for x in xs]; s.box('fr', -1.7, 1.7, LZ - .10, LZ + .06, F, F + .14, .008); s.box('fr', -1.7, 1.7, LZ - .10, LZ + .06, LT - .42, LT - .34, .008); [s.box('rock', *sx(g, 1.62, LXX + .1), LZ - .1, LZ + .3, F, LT, .02) for g in GG]
    # through the middle of it, floor to roof: the strand she's working on for her brother (the opening of Wakanda Forever). Balls of light, glossy: red up the two sides, big ones with small ones let into them; green where they pair
    cx, cy, HR, rise, TOP_ = 0, 8.35, .325, .122, 1.06; nb = int((TOP_ - F - .02) / rise) + 1; pt = lambda t, R, z: np.stack([cx + R * np.cos(t), cy + R * np.sin(t), z], -1)
    s.mat('dred', (.50, .016, .012), rough=.10, spec=.7, clear=1., emit=(.105, .0042, .0026)); s.mat('dgrn', (.022, .42, .130), rough=.10, spec=.7, clear=1., emit=(.0060, .095, .030)); i = np.arange(nb); th = .55 - i * 2 * np.pi / 10.; z = F + .03 + i * rise; R_, G2 = [], []
    for off in (0., 2.42):   # not quite across from each other: one groove's wide and one's narrow
        t = th + off; P = [(pt(t, HR, z), .086), (pt(t - .31, HR * .95, z + rise * .50), .070), (pt(t + .02, HR * 1.22, z + rise * .34), .042), (pt(t - .16, HR * .74, z + rise * .16), .050)]; [R_.append(np.c_[c, np.full(nb, r_)]) for c, r_ in P]
    A, B = pt(th - .10, HR * .62, z + rise * .16), pt(th + 2.42 - .10, HR * .62, z + rise * .16); m = 4
    for j in range(m): u = (j + .5) / m; q = A + (B - A) * u; q[:, 2] += (.009 if j % 2 else -.009); G2.append(np.c_[q, np.full(nb, .056 if j in (1, 2) else .048)])
    [s.blobs(k_, X[:, :3], np.repeat(X[:, 3:], 3, 1), 18) for k_, X in (('dred', np.concatenate(R_)), ('dgrn', np.concatenate(G2)))]
    for z0, g in ((F, 1), (TOP_ + .05, -1)): s.turn('wht', [(.48, z0), (.485, z0 + g * .026), (.495, z0 + g * .032), (.585, z0 + g * .032), (.60, z0 + g * .022), (.605, z0 - (g < 0) * -.03)], 96, UP, (cx, cy, 0)); s.turn('strip', [(.530, z0 + g * .0325), (.548, z0 + g * .0325)], 96, UP, (cx, cy, 0))
    s.turn('wht', [(0, TOP_ + .05), (.50, TOP_ + .05), (.605, TOP_ + .08), (.60, TOP_ + .10), (.57, TOP_ + .115), (.24, TOP_ + .125)], 96, UP, (cx, cy, 0)); s.turn('fr', [(.24, TOP_ + .12), (.20, TOP_ + .15), (.17, TOP_ + .20), (.17, LT + .3)], 64, UP, (cx, cy, 0))
    s.spot((-1.1, 6.7, .95), (0, 8.35, .3), (3.4, 3.4, 3.8), 44); s.spot((1.2, 7.0, .1), (0, 8.35, .1), (1.5, 1.5, 1.8), 50); s.spot((.9, 9.1, .9), (0, 8.35, .3), (1.6, 2.0, 3.4), 50)
    # the long glass along the left, and its counter; a second one, smaller, on the right
    def pane(x0, y0, x1, y1, z0, z1, sd, gain, lean=0.):
        im = hudim(math.hypot(x1 - x0, y1 - y0), z1 - z0, sd) * gain + np.array((.004, .020, .042), np.float32); card(s, 'h', im[::-1], lambda u, v: (x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, z0 + (z1 - z0) * v), .86); d = np.array([x1 - x0, y1 - y0]); d = d / np.linalg.norm(d); [s.pipe('soft_', (x0, y0, z), (x1, y1, z), .006, 10) for z in (z1 + .004,)]; s.pipe('wht', (x0, y0, z0 - .008), (x1, y1, z0 - .008), .012, 12)
    def counter(x0, x1, y0, y1, z=PT + .02): f = lambda k, g, a_, b_, v=.004: flat(s, k, g, a_, b_, v); f('wht', rr(x0, y0, x1, y1, .05), z - .035, z, .010); f('wht', rr(x0 + .04, y0 + .04, x1 - .04, y1 - .04, .05), F + .03, z - .05, .010); f('soft_', rr(x0 + .02, y0 + .02, x1 - .02, y1 - .02, .05), z - .050, z - .035, 0); f('blk', rr(x0 + .06, y0 + .06, x1 - .06, y1 - .06, .04), F, F + .03, 0)
    pane(-1.86, 6.1, -1.62, 8.7, -.16, .40, 5, 1.5); counter(-1.98, -1.52, 6.0, 8.8); pane(1.62, 8.6, 1.86, 7.2, -.16, .36, 9, 1.4); counter(1.52, 1.98, 7.0, 8.8)
    # beads on a stand on the one, gauntlets' box on the other; stools
    for i in range(12): t = i / 12 * 2 * np.pi; c = (-1.62 + .0, 6.42 + .055 * math.cos(t), PT + .10 + .055 * math.sin(t)); s.turn('blk', [(.0137 * math.sin(b), .0137 * math.cos(b)) for b in np.linspace(0, np.pi, 10)], 16, UP, c)
    s.pipe('wht', (-1.62, 6.42, PT + .02), (-1.62, 6.42, PT + .05), .010, 16); s.box('wht', 1.58, 1.78, 7.2, 7.44, PT + .02, PT + .09, .012); s.box('vio', 1.576, 1.582, 7.23, 7.41, PT + .045, PT + .052, 0)
    for x, y in ((-1.18, 6.75), (1.14, 7.3), (-1.10, 7.75)):
        s.turn('wht', [(0, F + .27), (.075, F + .27), (.085, F + .28), (.085, F + .292), (.075, F + .302), (0, F + .302)], 32, UP, (x, y, 0)); [s.pipe('wht', (x + .055 * math.cos(b), y + .055 * math.sin(b), F + .27), (x + .085 * math.cos(b), y + .085 * math.sin(b), F), .007, 10) for b in (.4, 1.97, 3.54, 5.11)]; s.turn('wht', [(.066, F + .10), (.074, F + .10), (.074, F + .11), (.066, F + .11)], 32, UP, (x, y, 0))
    # hung from the rock: white discs, like leaves, and bars of light
    for x, y, z, R in ((-.95, 5.9, .86, .24), (.86, 6.6, .92, .28), (-1.0, 7.5, .98, .22)): s.turn('wht', [(0, z + .03), (R * .8, z + .02), (R, z), (R * .8, z - .008), (0, z - .012)], 48, UP, (x, y, 0)); s.turn('disc_', [(0, z - .013), (R * .72, z - .0095)], 48, UP, (x, y, 0)); s.pipe('fr', (x, y, z), (x, y, LT + .1), .004, 8)
    for x, y, b in ((-.42, 5.5, .5), (.50, 5.7, -.6), (.36, 7.1, .3)): d = np.array([math.sin(b), math.cos(b), 0]) * .42; o = np.array([x, y, 1.12]); s.pipe('strip', o - d, o + d, .0085, 12); [s.pipe('fr', o + d * k_, o + d * k_ + (0, 0, .5), .002, 6) for k_ in (-.8, .8)]
    # the bench it's on: white, its corners round, a lit band under the top, panels let into its sides
    x0, x1, y0, y1 = -.64, .64, 5.98, 6.64; f = lambda k, g, a_, b_, v=.003: flat(s, k, g, a_, b_, v); f('top', rr(x0, y0, x1, y1, .07), PT - .034, PT, .009); f('soft_', rr(x0 + .018, y0 + .018, x1 - .018, y1 - .018, .06), PT - .046, PT - .034, 0); f('wht', rr(x0 + .03, y0 + .03, x1 - .03, y1 - .03, .06), F + .05, PT - .046, .010); f('blk', rr(x0 + .07, y0 + .07, x1 - .07, y1 - .07, .05), F, F + .05, 0)
    for a_, b_ in ((-.52, -.20), (-.16, .16), (.20, .52)): s.plate('seam', rr(a_, F + .09, b_, PT - .075, .018).difference(rr(a_ + .003, F + .093, b_ - .003, PT - .078, .016)), y0 + .0285, y0 + .04, 0); s.plate('soft_', rr(a_ + .03, PT - .120, b_ - .03, PT - .112, .003), y0 + .0285, y0 + .04, 0)
    s.plate('seam', G_ := rr(x0 + .05, y0 + .05, x1 - .05, y1 - .05, .05).difference(rr(x0 + .053, y0 + .053, x1 - .053, y1 - .053, .048)), 0, .0004, 0, UP, (0, 0, PT))
    s.spot((-.3, 5.6, 1.2), (0, 6.3, PT), (.9, .95, 1.1), 40); s.spot((.5, 6.9, 1.2), (.1, 6.4, PT), (.7, .75, .95), 44); [s.spot((x, 4.5, .9), (x * .5, 6.6, -.4), (.9, 1., 1.3), 60) for x in (-.6, .6)]; [s.spot((g * 1.5, y, -.30), (g * 2.5, y + .3, .5), (2.3, 1.95, 1.7), 66) for g in GG for y in (5.6, 6.8, 8.0)]; [s.spot((g * .5, y, .2), (g * .9, y + .3, 1.5), (1.0, .95, .95), 70) for g in GG for y in (5.4, 6.9)]; s.spot((0, 8.35, 1.3), (0, 8.35, -1), (1.6, 1.7, 2.), 60)
LA.over = lambda s: s.b.__setitem__('top', {'type': 'twosided', 'bsdf': {'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.50, .51, .55]}, 'roughness': .5, 'specular': .3}})
SETS['under'] = lambda out, q: rooms.under(out, q, LA, lab, -1.3, 6.5, 2.6, 1.3, 1.15, (.98, 1, 1.04), .16)
for n_ in ('room0', 'room1', 'room2'): SETS[n_] = lambda out, q, n=n_: look(out, q, n, LA, lab, 1.15, (.98, 1, 1.04), bloom=.16)
# ---- the tablet
TW, TH_ = .1525, .1955
def tlight(s, k=1.): s.lamp((-.12, -.6, .45), (0, 0, 0), .30, .22, (9. * k, 9.4 * k, 10.5 * k)); s.lamp((.5, -.7, -.2), (0, 0, 0), .3, .8, (2.4 * k, 2.2 * k, 3.4 * k))
@place
def tab(out, q):   # asleep: a slab of blue-black glass, silver round it, a bead let into the foot
    s = Set(); w, h = TW, TH_; o = rr(-w / 2, -h / 2, w / 2, h / 2, .011); s.mat('sil', (.52, .50, .58), rough=.24, metal=.95); s.mat('gl', (.007, .016, .026), rough=.07, spec=.6, clear=.7); s.mat('ln', (.030, .060, .085), rough=.3); s.mat('vio', (.6, .3, 1), emit=(1.4, .5, 3.4)); s.mat('blk', (.012, .012, .014), rough=.3, metal=.5); s.plate('sil', o.difference(o.buffer(-.0024)), -.0004, .005, .0006); s.plate('gl', o.buffer(-.0024), .0006, .005, .0002)
    for g in GG: s.plate('sil', sg.Polygon([(g * (w / 2 - .0030), h / 2 - .030), (g * (w / 2 - .0055), h / 2 - .034), (g * (w / 2 - .0055), -h / 2 + .034), (g * (w / 2 - .0030), -h / 2 + .030)]), .0002, .001, .0001)
    s.turn('sil', [(.0030, .0002), (.0036, -.0006), (.0042, .0002)], 48, at=(0, 0, -h / 2 + .0072)); s.turn('blk', [(0, -.0010), (.0018, -.0006), (.0030, .0004)], 32, at=(0, 0, -h / 2 + .0072)); s.plate('vio', sg.box(-.0011, -.0003, .0011, .0003), -.0012, -.0008, 0, None, (0, 0, -h / 2 + .0072)); tlight(s); down_(s, out, 'tab', w, h, q, 1.0, 88)
@place
def sheet(out, q):   # lit: deep blue, thin lines round the edge of it, room in the middle
    H = 460 if q else 1140; W = int(round(H / 1.2857)); k = H / 1140; z, x = np.mgrid[0:H, 0:W].astype(np.float32); u, v = x / W - .5, z / H - .5; im = np.array((.011, .042, .086), np.float32) * (1.25 - 1.0 * np.clip(np.hypot(u, v) * 1.5, 0, 1) ** 2)[..., None]; im = im * (.95 + .10 * (noise(1024, 6, 899)[:H if H < 1024 else 1024, :W].repeat(2, 0)[:H] if H > 1024 else noise(1024, 6, 899)[:H, :W])[..., None]); a = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(a); B, D, R_ = (58, 150, 225), (22, 62, 108), (225, 60, 48); m = 26 * k; P = lambda *p: [(m + (W - 2 * m) * i, m + (H - 2 * m) * j) for i, j in p]; c = .06
    d.line(P((c, 0), (1 - c, 0), (1, c * .78), (1, 1 - c * .78), (1 - c, 1), (c, 1), (0, 1 - c * .78), (0, c * .78), (c, 0)), fill=D, width=max(1, int(3 * k))); [d.line(P(*p), fill=B, width=max(1, int(6 * k))) for p in (((0, .10), (0, c * .78), (c, 0), (.16, 0)), ((.84, 0), (1 - c, 0), (1, c * .78), (1, .10)), ((0, .90), (0, 1 - c * .78), (c, 1), (.16, 1)), ((.84, 1), (1 - c, 1), (1, 1 - c * .78), (1, .90)))]
    for i in range(19): d.line(P((.0, .14 + i * .04), (.012 if i % 3 else .024, .14 + i * .04)), fill=B if i % 3 == 0 else D, width=max(1, int(3 * k))); d.line(P((1, .14 + i * .04), (.988 if i % 3 else .976, .14 + i * .04)), fill=B if i % 3 == 0 else D, width=max(1, int(3 * k)))
    a = np.array(a).astype(np.float32) / 255; g = cv2.GaussianBlur(a, (0, 0), 5 * k) * .5; im = np.clip(im ** (1 / 2.2) + a * .8 + g * .6, 0, 1); o = np.zeros((H, W), np.float32); R = int(46 * k); cv2.rectangle(o, (R, 0), (W - R, H), 1, -1); cv2.rectangle(o, (0, R), (W, H - R), 1, -1); [cv2.circle(o, (x_, y_), R, 1, -1, cv2.LINE_AA) for x_ in (R, W - R - 1) for y_ in (R, H - R - 1)]; save(f'{out}/paper.webp', im * o[..., None], o, 88)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); q = 'q' in sys.argv[2:]
    for n in sys.argv[2:]:
        if n != 'q': t0 = time.time(); SETS[n](out, q); print(n, round(time.time() - t0, 1), 's', flush=True)
