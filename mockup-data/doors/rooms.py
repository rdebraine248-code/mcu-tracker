# What's behind the last door: a room with a table in it and, on the table, a file. python3 rooms.py THEME OUT [q] name...
#   room0  from its doorway, room1 from in front of the table, room2 straight down at the table where the file lies. The page lays the three of them back over the same shapes (engine.js), so walls, chairs and all go past as you walk
#   cover  the file, shut; inside, the inside of its cover and what's clipped to it; sheet, the page it opens to
# shield: the briefing table on the Helicarrier's bridge (The Avengers): steel wall, the eagle lit from behind, glass monitors on their arms; round the eagle the long name as it goes round it on S.H.I.E.L.D.'s own cars (Agents of S.H.I.E.L.D.); the file as T.A.H.I.T.I.'s
import sys, time, re; from bunker import *
S_ = os.environ.get('S', '/tmp')   # S/font/mont600.ttf and mont700.ttf: Montserrat, out of npm's @fontsource/montserrat
MONT = S_ + '/font/mont600.ttf'; MONB = S_ + '/font/mont700.ttf'; F = -.625; GG = (-1, 1); disc = lambda r, n=128: sg.Point(0, 0).buffer(r, n)
sx = lambda g, a, b: sorted((g * a, g * b)); shift = sa.translate
def land(w):   # the page's own map of the world, w across, about its middle
    t = open(HERE + '/../../index.html', encoding='utf-8').read(); i = re.search(r'const LAND = ["`]', t).end(); G = []
    for r in t[i:t.index(t[i - 1], i)].split(';'):
        if not r: continue
        a = np.array([int(v) for v in r.split(',')]).reshape(-1, 2).cumsum(0) / 5.; j = [k for k in range(1, len(a)) if abs(a[k][0] - a[k - 1][0]) > 180]; L = [a] if not j else []
        if j:
            a = np.roll(a, -j[0], 0); L = [[a[0]]]
            for k in range(1, len(a)):
                if abs(a[k][0] - a[k - 1][0]) > 180: L.append([])
                L[-1].append(a[k])
        G += [sg.Polygon(np.c_[(np.array(q)[:, 0] - 180) / 360 * w, (74 - np.array(q)[:, 1]) / 360 * w]).buffer(0) for q in L if len(q) > 3]
    return so.unary_union(G)
def around(t, mid, r, size, out, font=MONT, track=.06, n=3600, span=1.1):   # letters round a circle of radius r; mid: where the middle of them is, clockwise from the top
    im = Image.new('L', (n, n), 0); k = n / 2 / (r * span + size); f = ImageFont.truetype(font, int(size * k / .70)); ws = [f.getlength(c) + size * k * track for c in t]; x = -sum(ws) / 2; rad = r * k
    for c, w in zip(t, ws):
        a = mid + (x + w / 2) / rad * (1 if out else -1); x += w; th = math.degrees(a); L = Image.new('L', (420, 420), 0); ImageDraw.Draw(L).text((210, 210 + int(size * k * .5)), c, 255, font=f, anchor='ms'); L = L.rotate(-th if out else 180 - th, resample=Image.BICUBIC); im.paste(255, (int(round(n / 2 + rad * math.sin(a) - 210)), int(round(n / 2 - rad * math.cos(a) - 210))), L)
    return trace(np.array(im), n / k, n / k, .0002, 12)
def bird(r):   # the eagle, without the ring it has on the page
    return eagle(r / .845).intersection(disc(r))
def longname(R, band=True): return so.unary_union([around('STRATEGIC HOMELAND INTERVENTION ENFORCEMENT', .012, R * .868, R * .073, True, track=.13), around('LOGISTICS DIVISION', math.pi, R * .868, R * .073, False, track=.13)])
ticks = lambda R, a, b, n=240, w=.55: so.unary_union([sa.rotate(sg.box(-math.pi * R / n * w, R * a, math.pi * R / n * w, R * b), i * 360 / n, origin=(0, 0)) for i in range(n)])
def line(t, h, font=MONB, tr=0.):
    f = ImageFont.truetype(font, 300); im = Image.new('L', (int(sum(f.getlength(c) + tr * 300 for c in t)) + 80, 420), 0); d = ImageDraw.Draw(im); x = 40
    for c in t: d.text((x, 320), c, 255, font=f, anchor='ls'); x += f.getlength(c) + tr * 300
    k = h / 210; g = trace(np.array(im), im.width * k, im.height * k, .0001 if h < .02 else .0003, 6); a, b, c_, d_ = g.bounds; return shift(g, -(a + c_) / 2, -(b + d_) / 2)

# ---- S.H.I.E.L.D.
class R_: pass
SH = R_(); SH.X, SH.Z, SH.TOP, SH.IN = 2.6, 11.0, 1.35, 7.7; SH.PT = -.285; SH.PL = 9.25; SH.R, SH.CZ = .66, .40
SH.E = dict(room0=(0, 7.05, 0), room1=(0, 8.46, .10), room2=(0, 9.25, -.285 + .27))
TB = [(-.80, 9.02), (-.58, 8.86), (.58, 8.86), (.80, 9.02), (.80, 9.46), (.58, 9.64), (-.58, 9.64), (-.80, 9.46)]   # the table top, from above
def flat(s, k, g, z0, z1, bv=.004): s.plate(k, sa.scale(g, 1, -1, origin=(0, 0)), 0, z1 - z0, bv, M=np.array([[1, 0, 0], [0, 0, -1], [0, -1, 0]]), at=(0, 0, z1))   # a flat shape lying down: x, y as they are, its top at z1
def screen(w, h, kind, seed):   # what's on a screen, as light: 0 to 1, three colors
    n = 1000; H = int(n * h / w); im = np.zeros((H, n, 3), np.float32); c = np.array((.20, .62, 1.)); r = rnd(seed); a = Image.new('L', (n, H), 0); d = ImageDraw.Draw(a); f = lambda q: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf', q)
    if kind == 'map':
        M = Image.new('L', (n, H), 0); m = ImageDraw.Draw(M); g = land(n * .94); cx, cy = n / 2, H * .54
        for p in getattr(g, 'geoms', [g]): xy = [(cx + x, cy - y) for x, y in p.exterior.coords]; m.polygon(xy, fill=74); m.line(xy, fill=215, width=2)
        for x in range(0, n, 50): d.line([(x, 0), (x, H)], fill=26)
        for y in range(0, H, 50): d.line([(0, y), (n, y)], fill=26)
        d.rectangle([20, 16, n - 20, 20], fill=150); d.text((24, 28), 'S.H.I.E.L.D.  GLOBAL OPERATIONS', 210, font=f(26)); im += (np.array(M)[..., None] / 255.) * c + (np.array(a)[..., None] / 255.) * c; o = Image.new('L', (n, H), 0); q = ImageDraw.Draw(o)
        for lat, lon in ((40.7, -74), (38.9, -77), (34, -118), (35, -106.6), (47, 8), (51.5, 0), (46, 25), (-1.3, 36.8), (28, 77), (37.5, 127), (55.7, 37.6), (43, 132)): x, y = cx + lon / 360 * n * .94, cy - (lat - 16) / 360 * n * .94; q.ellipse([x - 5, y - 5, x + 5, y + 5], fill=255); q.ellipse([x - 13, y - 13, x + 13, y + 13], outline=150, width=2)
        im += (np.array(o)[..., None] / 255.) * np.array((1., .52, .12)); return im
    d.rectangle([24, 22, n - 24, 27], fill=170); d.text((30, 38), {'log': 'S.H.I.E.L.D. PERSONNEL', 'plan': 'HELICARRIER 64'}.get(kind, 'S.H.I.E.L.D.'), 230, font=f(40))
    if kind == 'log':
        for i in range(17):
            y = 110 + i * (H - 150) / 17
            for x, w_ in ((34, 90), (150, r.integers(180, 330)), (520, r.integers(90, 180)), (760, r.integers(80, 190))): d.rectangle([x, y, x + int(w_), y + (H - 150) / 17 * .36], fill=int(r.integers(70, 200)))
    im += (np.array(a)[..., None] / 255.) * c; return im
def lit(s, k, w, h, kind, seed, gain):   # a screen's own stuff: what it shows is what it shines
    s.shows = getattr(s, 'shows', []); s.shows.append((k, w, h, screen(w, h, kind, seed) * gain))
def glass(s, x, y, z, w, h, yaw, tilt, k):   # a glass monitor, its edge alight, leaning back on two arms
    M = rot(yaw, 'z') @ rot(tilt, 'x'); s.box('glass', -w / 2, w / 2, -.003, .003, 0, h, .001, M, (x, y, z)); s.box('edge', -w / 2, w / 2, -.004, .004, h, h + .005, .001, M, (x, y, z)); e = 1 if x > 0 else -1; s.box('edge', *sorted((-e * w / 2, -e * (w / 2 + .005))), -.004, .004, h * .45, h, .001, M, (x, y, z)); s.show_at = getattr(s, 'show_at', []); s.show_at.append((k, M, (x, y, z), w, h))
    for g in GG: s.plate('chrome', sg.Polygon([(g * (w / 2 + .012), -.045), (g * (w / 2 - .012), -.045), (g * (w / 2 - .004), .02), (g * (w / 2 + .004), h * .45), (g * (w / 2 + .020), h * .45), (g * (w / 2 + .030), .02)]).buffer(.004), -.010, .010, .003, M, (x, y, z))
    a = M @ np.array([-w / 2, 0, -.03]) + (x, y, z); b = M @ np.array([w / 2, 0, -.03]) + (x, y, z); s.pipe('chrome', a, b, .013)
def chair(s, x, y, yaw):   # high-backed, black, on a five-pointed foot
    M = rot(yaw, 'z'); o = (x, y, F); B = lambda k, *b, v=.012: s.box(k, *b, v, M, o); B('hide', -.105, .105, -.10, .10, .185, .222, v=.016); B('hide', -.10, .10, .085, .118, .235, .50, v=.018); B('hide', -.085, .085, .074, .09, .26, .47, v=.012)
    for g in GG: B('blk', *sx(g, .108, .124), -.06, .07, .285, .30, v=.004); B('blk', *sx(g, .110, .122), .035, .052, .19, .29, v=.003)
    s.pipe('chrome', M @ (0, 0, .03) + o, M @ (0, 0, .19) + o, .012)
    for i in range(5): t = i * 1.2566 + .3; s.pipe('chrome', M @ (0, 0, .035) + o, M @ (.115 * math.cos(t), .115 * math.sin(t), .016) + o, .008, r2=.005); s.pipe('blk', M @ (.112 * math.cos(t) - .007, .112 * math.sin(t), .010) + o, M @ (.112 * math.cos(t) + .007, .112 * math.sin(t), .010) + o, .010)
CH = [(-1.02, 9.02, 90), (-1.02, 9.44, 90), (1.02, 9.02, -90), (1.02, 9.44, -90), (-.44, 9.92, 0), (0, 9.95, 0), (.44, 9.92, 0)]
MON = [(-.60, 8.40, -.20, .27, .24, 24, -14, 'g1'), (.60, 8.40, -.20, .27, .24, -24, -14, 'g2'), (-1.02, 8.62, -.20, .27, .24, 42, -14, 'g3'), (1.02, 8.62, -.20, .27, .24, -42, -14, 'g4')]
def shroom(s):
    X_, Z, TOP, IN = SH.X, SH.Z, SH.TOP, SH.IN; steel(s, 'wall', (.33, .345, .37), 201, .44, .45, uv=1.3, amt=.18); steel(s, 'dark', (.105, .114, .130), 203, .40, .5, uv=1.1, amt=.2); steel(s, 'col', (.36, .37, .385), 205, .42, .45, uv=1.2, amt=.18); s.mat('floor', (.050, .054, .060), rough=.17, spec=.55, tex=np.clip(.85 + .3 * (noise(1024, 8, 207) - .5), .1, 1), uv=1.4); steel(s, 'steel', (.60, .62, .65), 209, .26, .9, uv=.8, amt=.14); steel(s, 'bird', (.50, .52, .55), 211, .30, .85, uv=1., amt=.14)
    s.mat('chrome', (.80, .81, .83), rough=.14, metal=1.); s.mat('hide', (.018, .018, .020), rough=.42, spec=.5); s.mat('blk', (.02, .021, .024), rough=.35, spec=.5); s.mat('top', (.010, .011, .014), rough=.07, spec=.6); s.mat('gap', (.008, .009, .010), rough=.8); s.mat('halo', (.8, .9, 1.), emit=(3.6, 4.4, 5.4)); s.mat('field', (.62, .66, .72), rough=.6); s.mat('edge', (.8, .9, 1), emit=(7., 9.4, 13.)); s.mat('strip', (1, 1, 1), emit=(9., 10., 11.4)); s.mat('bulb', (1, .95, .85), emit=(26., 24., 20.)); s.mat('panel', (.9, .95, 1), emit=(3.2, 3.5, 3.9)); s.mat('glow', (.9, .95, 1), emit=(4.6, 4.9, 5.4)); s.mat('letters', (.82, .85, .89), rough=.3, metal=.35, emit=(.55, .62, .72))
    s.b['glass'] = {'type': 'mask', 'opacity': .34, 'bsdf': {'type': 'twosided', 'bsdf': {'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.05, .06, .075]}, 'roughness': .08, 'specular': .5}}}; s.m['glass'] = []; s.uv['glass'] = 1.; s.e['glass'] = None
    s.box('floor', -X_, X_, IN - .3, Z, F - .1, F, 0); s.box('dark', -X_, X_, IN - .3, Z, TOP, TOP + .1, 0)
    # the far wall: steel in tall plates, a seam and its clips across them at three heights, a dark bay each side of the eagle, then a column
    s.box('gap', -X_, X_, Z + .012, Z + .1, F, TOP, 0)
    for a, b in ((-.92, -.31), (-.306, .306), (.31, .92)):
        for e, f in ((F + .10, -.36), (-.355, .10), (.105, .74), (.745, TOP)): s.box('wall', a, b, Z, Z + .05, e, f, .004)
    s.box('dark', -X_, X_, Z - .03, Z + .05, F, F + .09, .004)
    for z in (-.357, .103, .743):
        for x in (-.80, -.70, .70, .80): s.box('blk', x - .022, x + .022, Z - .010, Z + .01, z - .016, z + .016, .003)
    for g in GG:
        s.box('dark', *sx(g, .925, 1.09), Z - .02, Z + .05, F, TOP, .006); [s.box('wall', *sx(g, .955, 1.06), Z - .032, Z, z, z + .34, .006) for z in (-.44, -.06, .32, .70)]
        s.box('col', *sx(g, 1.10, 1.62), Z - .30, Z + .05, F, TOP, .010); [s.plate('gap', shift(rr(-.115, -.17, .115, .17, .02), g * 1.36, z), Z - .3006, Z - .29, 0) for z in (-.32, .10, .52)]; [s.plate('col', shift(rr(-.107, -.162, .107, .162, .018), g * 1.36, z), Z - .294, Z - .28, .003) for z in (-.32, .10, .52)]; s.box('gap', *sx(g, 1.553, 1.557), Z - .3008, Z - .29, F, TOP, 0)
        s.pipe('chrome', (g * 1.36 - .075, Z - .37, .86), (g * 1.36 + .075, Z - .37, .86), .026); [s.pipe('bulb', (g * 1.36 + d * .076, Z - .37, .86), (g * 1.36 + d * .100, Z - .37, .86), .020) for d in GG]; s.box('blk', g * 1.36 - .02, g * 1.36 + .02, Z - .37, Z - .29, .855, .875, .003)
        s.box('wall', *sx(g, 1.62, X_), Z, Z + .05, F, TOP, .004); s.plate('panel', sg.box(*sx(g, 1.75, 1.79)[:1], F + .2, sx(g, 1.75, 1.79)[1], 1.1), Z - .004, Z, 0)
        # down the sides: ribs, and between them the big screens
        s.box('dark', *sx(g, X_, X_ + .1), IN - .3, Z, F, TOP, 0)
        for y in (7.75, 8.85, 9.95): s.box('col', *sx(g, X_ - .16, X_ + .02), y - .07, y + .07, F, TOP, .010); s.box('strip', *sx(g, X_ - .163, X_ - .158), y - .008, y + .008, F + .25, TOP - .25, 0)
        for y in (8.30, 9.40, 10.42): s.box('blk', *sx(g, X_ - .05, X_), y - .45, y + .45, -.12, .62, .010); s.box('dark', *sx(g, X_ - .10, X_), y - .47, y + .47, F, -.20, .008); s.box('wall', *sx(g, X_ - .03, X_), y - .47, y + .47, .70, TOP, .006); s.shows_wall = getattr(s, 'shows_wall', []); s.shows_wall.append((g, y))
    # the eagle: a dark hoop, the long name round it in steel, and the bird standing off a lit field
    R, at = SH.R, lambda q: shift(q, 0, SH.CZ); s.turn('dark', [(R * .775, -.02), (R * .775, -.045), (R * .985, -.045), (R * 1.0, -.055), (R * 1.055, -.055), (R * 1.075, -.030), (R * 1.075, .02)], 220, at=(0, Z, SH.CZ)); s.ring('steel', R * .775, .009, 220, at=(0, Z - .045, SH.CZ)); s.ring('steel', R * .990, .008, 220, at=(0, Z - .050, SH.CZ))
    s.plate('letters', at(longname(R)), Z - .056, Z - .045, .0008); s.plate('steel', at(ticks(R, .938, .972, 220)), Z - .050, Z - .044, 0); s.plate('field', at(disc(R * .775)), Z - .008, Z, 0); b = bird(R * .772); s.plate('halo', at(b.buffer(.006).intersection(disc(R * .772))), Z - .016, Z - .012, 0); s.plate('bird', at(b), Z - .058, Z - .030, .006)
    for i in range(8): t = math.radians(i * 45 + 22.5); s.box('steel', -.022, .022, -.064, -.050, -.026, .026, .003, rot(-math.degrees(t)), (R * 1.03 * math.sin(t), Z, SH.CZ + R * 1.03 * math.cos(t)))
    # the table: black glass let into a steel rim, on a base cut from plate
    T_ = sg.Polygon(TB); pt = SH.PT; flat(s, 'steel', T_.difference(T_.buffer(-.030, join_style='mitre')), pt - .030, pt + .0015, .003); flat(s, 'top', T_.buffer(-.0295, join_style='mitre'), pt - .03, pt, 0); flat(s, 'blk', T_.buffer(-.02, join_style='mitre'), pt - .062, pt - .030, .004); flat(s, 'strip', T_.buffer(-.012, join_style='mitre').difference(T_.buffer(-.02, join_style='mitre')), pt - .040, pt - .034, 0)
    B = sg.Polygon([(-.56, pt - .062), (.56, pt - .062), (.56, pt - .13), (.44, F + .012), (-.44, F + .012), (-.56, pt - .13)]); s.plate('chrome', B, 8.98, 9.52, .008); s.plate('gap', B.buffer(-.022).difference(B.buffer(-.026)), 8.9792, 8.985, 0); s.box('gap', -.158, -.154, 8.9790, 8.985, F + .02, pt - .07, 0); s.box('gap', .154, .158, 8.9790, 8.985, F + .02, pt - .07, 0)
    for g in GG: s.plate('gap', shift(rr(-.035, -.026, .035, .026, .014), g * .36, F + .075), 8.9785, 8.985, 0); s.plate('gap', sg.Polygon([(g * .20, pt - .085), (g * .50, pt - .085), (g * .50, pt - .125), (g * .47, pt - .15), (g * .20, pt - .15)]).buffer(.004).difference(sg.Polygon([(g * .203, pt - .088), (g * .497, pt - .088), (g * .497, pt - .124), (g * .468, pt - .147), (g * .203, pt - .147)])), 8.9788, 8.985, 0)
    s.plate('steel', shift(bird(.075), 0, (F + pt - .06) / 2), 8.968, 8.98, .002); s.ring('steel', .092, .005, 90, at=(0, 8.976, (F + pt - .06) / 2))
    for c in CH: chair(s, *c)
    for x, y, z, w, h, yw, tl, k in MON:
        glass(s, x, y, z, w, h, yw, tl, k); g = 1 if x > 0 else -1; P = [np.array(p) for p in ((x + g * .20, y + .10, F), (x + g * .17, y + .09, -.46), (x + g * .09, y + .05, -.31), (x, y, z - .035))]
        for a, b, r1, r2 in zip(P, P[1:], (.034, .028, .022), (.028, .022, .014)): s.pipe('col', a, b, r1, 24, r2)
        s.box('col', x + g * .20 - .07, x + g * .20 + .07, y + .03, y + .17, F, F + .02, .006)
    # light let into the floor, from the door to the table and on round it, and overhead
    for g in GG: flat(s, 'strip', sg.LineString([(g * .47, IN - .3), (g * .47, 8.05), (g * 1.32, 8.75), (g * 1.32, 10.15), (g * .9, 10.45), (g * .9, Z)]).buffer(.0045, join_style='mitre'), F, F + .0008, 0)
    for y in (8.0, 8.55, 10.2): s.box('panel', -.75, .75, y - .035, y + .035, TOP - .012, TOP, 0)
    r = sg.Polygon(TB); flat(s, 'panel', sa.scale(r, .92, .8).buffer(.03).difference(sa.scale(r, .92, .8).buffer(-.02)), TOP - .10, TOP - .09, 0); flat(s, 'dark', sa.scale(r, 1.05, 1.05).difference(sa.scale(r, .7, .6)), TOP - .09, TOP, .006)
    flat(s, 'glow', sa.scale(r, .62, .42), TOP - .096, TOP - .088, 0); s.lamp((0, 7.42, .9), (0, 9.6, -.1), 3.4, .7, (3.4, 3.5, 3.8)); [s.spot((g * .9, 10.0, 1.3), (g * .25, Z, SH.CZ), (1.7, 1.8, 2.0), 40) for g in GG]; [s.spot((g * 1.9, 9.4, 1.25), (g * 2.1, Z, .1), (1.6, 1.7, 1.9), 50) for g in GG]; [s.spot((g * .35, 8.0, 1.3), (g * .25, 8.97, -.5), (.9, .95, 1.05), 40) for g in GG]
    # what the screens show
    W, H = .88, .72; pics = {'map': screen(W, H, 'map', 1), 'log': screen(W, H, 'log', 2)}; n = 0
    for g, y in s.shows_wall:
        k = f'w{n}'; n += 1; im = pics['map' if abs(y - 9.4) < .1 else 'log']; card(s, k, im * 1.5 + np.array((.006, .012, .024)), lambda u, v: (g * (X_ - .052), y + g * (u - .5) * -W, .25 + (v - .5) * H))
    gl = {'g1': screen(.27, .24, 'log', 5), 'g2': screen(.27, .24, 'map', 6), 'g3': screen(.27, .24, 'plan', 7), 'g4': screen(.27, .24, 'log', 8)}
    for k, M, o, w, h in s.show_at: card(s, k, gl[k] * 1.7 + np.array((.010, .016, .026)), lambda u, v, M=M, o=o: tuple(M @ np.array([(u - .5) * w * .94, -.0036, v * h * .94 + h * .03]) + o), a=.6)
# ---- the file: grey pressboard, a cloth back, the seal on its front; under it a sheet held by a two-pronged clip. Straight down on each
CW, CH_, PW_ = .137, .1745, .125
def pages(s, w, h, seed, n=5, k='paper'):   # a few sheets, none of them quite square to the next
    r = rnd(seed)
    for i in range(n): a = (r.uniform(-.8, .8) if i < n - 1 else 0); s.box(k, -w / 2, w / 2, .0004 * (n - i), .0004 * (n - i) + .0003, -h / 2, h / 2, 0, rot(a), (r.uniform(-.0012, .0012) if i < n - 1 else 0, 0, r.uniform(-.0012, .0012) if i < n - 1 else 0))
def board(s, c, seed, k='board'): n = noise(1024, 8, seed, 5, 5, .72); f = noise(1024, 5, seed + 1, 26, 3, .7); s.mat(k, c, rough=.72, spec=.25, tex=np.clip(.86 + .16 * n + .10 * (f - .5) - .5 * np.clip(noise(1024, 6, seed + 2) - .72, 0, 1), .1, 1.1), bump=n * .6 + f * .4, bs=.0004, uv=.11)
def desk_light(s, k=1.): s.lamp((-.10, -.55, .50), (0, 0, 0), .34, .30, (7.4 * k, 7.6 * k, 8.0 * k)); s.lamp((.5, -.9, -.2), (0, 0, 0), .8, .8, (1.0 * k, 1.05 * k, 1.15 * k)); s.lamp((-.2, -.8, -.5), (0, 0, 0), .6, .4, (.7 * k, .72 * k, .78 * k))
def down(s, out, name, w, h, q, ex=1., sp=384, Q=86, warm=(1, 1, 1)): H = 460 if q else 1140; im, a = shoot(s, ('flat', (0, -1, 0), (0, 1, 0), w, h), int(round(H * w / h)), H, 64 if q else sp, alpha=True); save(f'{out}/{name}.webp', film(im / np.maximum(a, .02)[..., None], ex, .0, warm) * (a > .01)[..., None], a, Q)
def stampred(t, h, seed): return worn(line(t, h, FONT, .04), seed, .9, size=7.)
def folder(s, c, tab=1): w, h = CW, CH_; o = rr(-w / 2, -h / 2, w / 2, h / 2, .004); return o
def prongs(s, y, z=.0795):   # two holes with the ends of a clip laid flat through them
    for x in (-.0175, .0175): s.plate('hole', shift(disc(.0022, 24), x, z), y - .0002, y, 0); s.plate('tin', rr(x - .0125, z - .0016, x + .0125, z + .0016, .0015), y - .0006, y - .0001, .0002)
def f_mats(s, c, cloth, inkc=(.05, .055, .06)): board(s, c, 301); s.mat('cloth', cloth, rough=.9, spec=.2, tex=np.clip(.8 + .35 * (noise(1024, 3, 311, 60, 60, .8) - .5), .1, 1), bump=noise(1024, 3, 312, 80, 80, .8), bs=.0004, uv=.06); s.mat('ink', inkc, rough=.8, spec=.15); s.mat('red', (.46, .035, .03), rough=.85, spec=.1); s.mat('paper', (.86, .865, .86), rough=.9, spec=.12, tex=np.clip(.95 + .08 * (noise(1024, 9, 315) - .5), 0, 1), uv=.12); s.mat('hole', (.05, .05, .05), rough=.9); s.mat('tin', (.72, .70, .62), rough=.3, metal=.85); s.mat('wink', (.10, .10, .11), rough=.85, spec=.1)
def cover(out, q, th='shield'):
    s = Set(); F_ = FILES[th]; f_mats(s, F_['c'], F_['cloth'], F_['ink']); w, h = CW, CH_; o = rr(-w / 2, -h / 2, w / 2, h / 2, .0035); s.plate('board', o.difference(sg.box(-w, -h, -w / 2 + .014, h)), 0, .002, .0003); s.plate('cloth', rr(-w / 2, -h / 2, -w / 2 + .0145, h / 2, .0015), -.0003, .002, .0004)
    F_['art'](s, .0062); desk_light(s, F_.get('k', 1.)); down(s, out, 'cover', w * 1.0, h * 1.0, q)
def back(out, q, th='shield'):   # what's under the sheet: the other half of the folder
    s = Set(); F_ = FILES[th]; f_mats(s, F_['c'], F_['cloth'], F_['ink']); w, h = CW, CH_; s.plate('board', rr(-w / 2, -h / 2, w / 2, h / 2, .0035), 0, .002, .0003); s.plate('cloth', rr(-w / 2, -h / 2, -w / 2 + .0145, h / 2, .0015), -.0003, .002, .0004); desk_light(s, F_.get('k', .9)); down(s, out, 'back', w, h, q, Q=80)
def inside(out, q, th='shield'):   # the inside of the cover, seen once it's over on its back: its cloth's on the right
    s = Set(); F_ = FILES[th]; f_mats(s, F_['c'], F_['cloth'], F_['ink']); w, h = CW, CH_; s.plate('board', rr(-w / 2, -h / 2, w / 2, h / 2, .0035), .0024, .004, .0003); s.plate('cloth', rr(w / 2 - .0145, -h / 2, w / 2, h / 2, .0015), .0021, .004, .0004); T = shift; dx = -.004; pw, ph = .118, .158; s2 = Set(); pages(s, pw, ph, 5, 4)
    s.m['paper'] = [(V + (dx, 0, 0), f) for V, f in s.m['paper']]; y = .0004; g = [T(line(F_['head'], .0036, MONB, .10), dx, .058), T(line(F_['sub'], .0021, MONT, .06), dx, .0525)]; r = rnd(9); zz = .044
    for i in range(27):   # a report, and what's been blacked out of it
        z = zz - i * .0042
        if i in (4, 5, 13, 14, 21): continue
        x = -pw / 2 + .012; e = pw / 2 - .012 - (r.uniform(.02, .05) if i in (3, 12, 20, 26) else r.uniform(0, .006))
        while x < e: l = min(e - x, r.choice([.004, .006, .009, .013, .02])); bar = r.random() < .34; g.append(sg.box(x + dx, z - (.0014 if bar else .0004), x + l + dx, z + (.0014 if bar else .0004))); x += l + .0016
    s.plate('wink', so.unary_union(g), y - .0002, y, 0); s.plate('ink', T(sa.scale(F_['mark'](.0085), 1, 1), dx, .069), y - .0002, y, 0) if 0 else None; prongs(s, y); F_.get('in', lambda *a: 0)(s, y); desk_light(s, F_.get('k', 1.)); down(s, out, 'inside', w, h, q)
def sheet(out, q, th='shield'):   # what he's drawn on: the same size as the note's always been, a little clear round it
    s = Set(); F_ = FILES[th]; f_mats(s, F_['c'], F_['cloth'], F_['ink']); w, h = PW_, PW_ * 1.2857; pages(s, w, h, 7, 6); desk_light(s, F_.get('k', 1.)); down(s, out, 'paper', w * 1.14, h * 1.14, q, 1.62)
def art_shield(s, x):   # the seal, the long name round it; and typed under it what it is
    R = .046; z = .021; at = lambda g: shift(g, x, z); y = -.0002; s.plate('ink', at(disc(R).difference(disc(R * .985))), y, 0, 0); s.plate('ink', at(ticks(R, .94, .972, 200)), y, 0, 0); s.plate('ink', at(longname(R)), y, 0, 0); s.plate('ink', at(bird(R * .775)), y, 0, 0)
    s.plate('ink', shift(line('S.H.I.E.L.D.', .0072, MONB, .22), x, -.040), y, 0, 0); s.plate('ink', shift(line('CLASSIFIED', .0033, MONT, .34), x, -.0505), y, 0, 0); s.plate('red', shift(sa.rotate(stampred('LEVEL 10', .0082, 33).union(worn(rr(-.030, -.0078, .030, .0078, .0016).difference(rr(-.0288, -.0066, .0288, .0066, .001)), 34, .9, size=7.)), 7), x + .024, -.0685), y - .0001, 0, 0)
FILES = {'shield': dict(c=(.50, .525, .54), cloth=(.085, .092, .105), ink=(.035, .042, .055), head='S.H.I.E.L.D.', sub='SECURITY LEVEL 10', art=art_shield, mark=bird)}
def _over(s): s.mat('top', (.016, .017, .021), rough=.30, spec=.42, tex=np.clip(.9 + .25 * (noise(1024, 8, 217) - .5), .1, 1.1), uv=.5) if 0 else s.b.__setitem__('top', {'type': 'twosided', 'bsdf': {'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.018, .020, .024]}, 'roughness': .46, 'specular': .34}})   # looked straight down on, it isn't a mirror
SH.over = _over
def card(s, k, im, at, a=1.):   # a picture that shines, laid on four corners
    s.L.append(('card', k, np.asarray(im, np.float32), [at(0, 1), at(1, 1), at(1, 0), at(0, 0)], a))
def shoot(s, *A, **K):   # cards are made here: Mitsuba wants them as rectangles with a picture for their light
    L = []
    for i, l in enumerate(s.L):
        if not isinstance(l, tuple): L.append(l); continue
        _, k, im, (tl, tr, br, bl), a = l; tl, tr, br, bl = map(np.array, (tl, tr, br, bl)); c = (tl + br) / 2; u = (tr - tl) / 2; v = (tl - bl) / 2; n = np.cross(u, v); n /= np.linalg.norm(n); M = np.eye(4); M[:3, 0] = u; M[:3, 1] = v; M[:3, 2] = n; M[:3, 3] = c
        b = {'type': 'diffuse', 'reflectance': {'type': 'rgb', 'value': [.01, .01, .012]}}; L.append({'type': 'rectangle', 'to_world': mi.ScalarTransform4f(M), 'bsdf': {'type': 'mask', 'opacity': a, 'bsdf': b} if a < 1 else b, 'emitter': {'type': 'area', 'radiance': {'type': 'bitmap', 'bitmap': mi.Bitmap(im), 'raw': True, 'filter_type': 'bilinear'}}})
    o = s.L; s.L = L
    try: return s.shoot(*A, **K)
    finally: s.L = o
def look(out, q, name, R, make, ex=1., warm=(1, 1, 1), bloom=.14, sp=84, Q=82):
    s = Set(); make(s); e = R.E[name]; dn = name == 'room2'; getattr(R, 'over', lambda s: 0)(s) if dn else 0; n = (640 if q == 1 else 1000) if q else (1720 if dn else 1440); to = (e[0], e[1], e[2] - 1) if dn else (e[0], e[1] + 1, e[2]); save(f'{out}/{name}.webp', film(shoot(s, ('eye', e, to, 2 * math.degrees(math.atan(1.2))), n, n, 40 if q else sp), ex, bloom, warm), q=Q)
def under(out, q, R, make, x0, y0, w, h, ex=1., warm=(1, 1, 1), bloom=.14, up=.15, sp=160):   # the floor behind the table, straight down on it: nobody sees it on the way in, and then the table's below you
    s = Set(); make(s); n = 360 if q else 720; save(f'{out}/under.webp', film(shoot(s, ('flat', (x0 + w / 2, y0 + h / 2, F + up), (x0 + w / 2, y0 + h / 2, F), w, h), n, int(round(n * h / w)), 40 if q else sp), ex, bloom, warm), q=80)
THEMES = {'shield': {n: (lambda out, q, n=n: look(out, q, n, SH, shroom, 1.05)) for n in ('room0', 'room1', 'room2')}}; THEMES['shield']['under'] = lambda out, q: under(out, q, SH, shroom, -1.3, 9.5, 2.6, 1.3, 1.05)
for t in FILES: THEMES.setdefault(t, {}).update(back=lambda o, q, t=t: back(o, q, t), cover=lambda o, q, t=t: cover(o, q, t), inside=lambda o, q, t=t: inside(o, q, t), sheet=lambda o, q, t=t: sheet(o, q, t))
if __name__ == '__main__':
    th, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); q = 'q' in sys.argv[3:]
    for n in sys.argv[3:]:
        if n != 'q': t0 = time.time(); THEMES[th][n](out, q); print(n, round(time.time() - t0, 1), 's', flush=True)
