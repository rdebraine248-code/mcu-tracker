# The TVA's way in, each piece from the show: python3 tva.py OUT [q] name...
#   way1  the concrete halls: walls that lean out at the top under a cove of light, strips across the ceiling, a black polished floor. gwall, gleaf  the lift at the end of the office: brass doors set back in brass, a strip of light over them (Loki 1.01, 1.04)
#   way2  Repairs and Advancement: shelves to the ceiling, a coffered roof half of it lit, green and cream underfoot. rwall, rleaf  the round way out of it, a pair of doors with a window in each (2.01, 2.05)
#   loom, gang, rail  the walkway out to the Temporal Loom, and the Loom (2.01, 2.04). film_, what their doors are made of
#   room0..2, under  the office: yellow desks with white tops, orange machines, a great oval of light in a dark ceiling, the seal in the floor (1.01, 1.06, 2.01); base, lid, inlid, sheet  a TemPad, brass, with its keys (2.03)
import rooms; from rooms import *
from mystic import wood, UP, down_, fog
from wakanda import three_
from doors import passage
SETS = {}; place = lambda f: SETS.setdefault(f.__name__, f); TVA_D = re.search(r'MARK = "([^"]+)"', open(HERE + '/../themes/tva/tva.js', encoding='utf-8').read())[1]
def mark(w):   # their three letters, w across
    o = sg.Polygon()
    for q in re.findall(r'M[^M]+', TVA_D):
        P = []; x = z = 0
        for c, a in re.findall(r'([MLHV])([^MLHVZ]*)', q):
            n = [float(v) for v in re.findall(r'-?[\d.]+', a)]
            if c == 'H': x = n[0]
            elif c == 'V': z = n[0]
            else: x, z = n
            P.append((x, -z))
        o = o.symmetric_difference(sg.Polygon(P).buffer(0))
    k = w / 124; return sa.affine_transform(o, [k, 0, 0, k, 0, 0])
def planks(n, seed, rows=9, up=True):   # concrete poured against boards that stood on end
    r = rnd(seed); t = np.clip(.88 + .34 * (noise(n, 9, seed, p=.68) - .5) + .035 * (noise(n, 8, seed + 1, 26, .8, .6) - .5) - .30 * np.clip(noise(n, 6, seed + 2, 5, .5, .62) - .56, 0, 1), .1, 1.1).astype(np.float32); b = noise(n, 9, seed + 3, p=.7) * .55 + noise(n, 7, seed + 4, 30, .7) * .06; e = np.r_[0, np.cumsum(r.uniform(.8, 1.2, rows))]; e = (e / e[-1] * n).astype(int)
    for a, c in zip(e[:-1], e[1:]): q = r.uniform(.965, 1.025); t[:, a:c] *= q; b[:, a:c] += r.uniform(0, .03); t[:, a:a + 2] *= .80; b[:, a:a + 3] -= .25
    return (t, b) if up else (t.T.copy(), b.T.copy())
def mats(s):
    t, b = planks(1024, 911); s.mat('conc', (.345, .312, .252), rough=.88, spec=.2, tex=t, bump=b, bs=.014, uv=1.05); smooth(s, 'plas', (.320, .290, .235), 915, rough=.8, spec=.2); smooth(s, 'dconc', (.082, .070, .055), 919, rough=.82, spec=.25)
    n = noise(1024, 9, 921, 1.4, 4, .8); s.mat('brass', (.55, .375, .145), rough=.30, metal=.88, tex=np.clip(.80 + .32 * n, .1, 1.2), uv=.5); s.mat('brassv', (.46, .315, .125), rough=.36, metal=.85, tex=np.clip(.80 + .32 * noise(1024, 9, 923, 4, 1.4, .8), .1, 1.2), uv=.5); s.mat('brassd', (.26, .175, .072), rough=.42, metal=.8); s.mat('gap', (.010, .008, .006), rough=.9); s.mat('blk', (.016, .014, .012), rough=.45); s.mat('chr', (.52, .50, .46), rough=.18, metal=1.); s.mat('strip', (1, .9, .72), emit=(12.5, 10.4, 7.3)); s.mat('soft_', (1, .9, .72), emit=(3.6, 2.9, 1.95)); s.mat('spot_', (1, .9, .72), emit=(24., 19., 12.))
# ---- the concrete hall
@place
def way1(out, q):
    s = Set(); L = 1.7; mats(s); s.mat('fl', (.020, .017, .014), rough=.13, spec=.55, clear=.5, tex=np.clip(.75 + .4 * noise(1024, 8, 927), .1, 1.2), uv=1.); s.box('fl', -W2 - .1, W2 + .1, -.05, L + .05, -W2 - .1, -W2, 0)
    for y in (.02, .445, .87, 1.295, 1.70): s.box('gap', -W2, W2, y - .0012, y + .0012, -W2 - .01, -W2 + .0004, 0)
    for g in GG:
        # the wall: a plinth, then a long lean outward, then the cove with the light behind its lip
        P = [(-.03, -W2 - .1), (-.03, -W2 + .085), (.0, -W2 + .092), (.0, -.10), (.050, .40), (.050, .425), (.20, .425), (.20, -W2 - .1)]; pr = sg.Polygon([(g * (W2 + a) if g > 0 else -(W2 + a), z) for a, z in P]); s.plate('conc', pr if pr.exterior.is_ccw else sg.Polygon(list(pr.exterior.coords)[::-1]), -.05, L + .05, 0); s.box('plas', *sx(g, W2 + .015, W2 + .30), -.05, L + .05, .555, .66, .008); s.box('plas', *sx(g, W2 + .20, W2 + .30), -.05, L + .05, .40, .60, 0); s.box('soft_', *sx(g, W2 + .12, W2 + .18), -.05, L + .05, .432, .437, 0)
        for y in (.445, 1.295): s.box('gap', *sx(g, W2 - .001, W2 + .2), y - .0022, y + .0022, -.54, .425, 0)
        # what's on it: a brass plate, a grille low down
        y = .87 if g < 0 else .87; s.box('brassd', *sx(g, W2 - .008, W2 + .02), y - .075, y + .075, -.075, .035, .004); s.box('brass', *sx(g, W2 - .011, W2 + .02), y - .068, y + .068, -.068, .028, .003); s.plate('gap', shift(mark(.088), 0, -.020), -.0115, -.011, 0, rot(-90 * g, 'z'), (g * W2, y, 0))
        s.box('brassd', *sx(g, W2 - .034, W2), .16, .32, -.606, -.556, .003); [s.box('gap', *sx(g, W2 - .0355, W2), .168, .312, -.600 + i * .009, -.5955 + i * .009, 0) for i in range(5)]
    s.box('plas', -W2 - .02, W2 + .02, -.05, L + .05, W2, W2 + .1, 0)
    for i in range(6): y = .14 + i * .284; s.box('gap', -.47, .47, y - .020, y + .020, W2 - .003, W2 + .02, .002); s.box('strip', -.462, .462, y - .012, y + .012, W2 - .0045, W2, .001)
    s.box('gap', -W2, W2, L + .02, L + .05, -W2, W2, 0); three_(s, out, 'way1', L, q, 2.0, (1.03, 1, .95), bloom=.14)
# ---- the lift
GX, G0, G1 = .335, -.605, .335
def blight(s, k=1.): s.lamp((-.6, -1.3, .8), (0, 0, 0), .8, .5, (5.6 * k, 4.6 * k, 3.1 * k)); s.lamp((.75, -1.1, .2), (0, 0, 0), .3, 1., (3.4 * k, 2.8 * k, 2.0 * k)); s.lamp((0, -.8, -.9), (0, 0, -.2), 1., .3, (1.0 * k, .8 * k, .6 * k))
@place
def gwall(out, q):   # dark concrete, and set back in it a surround of brass
    s = Set(); mats(s); O = sg.box(-.475, -W2 - .1, .475, .545); I = sg.box(-GX, G0, GX, G1); s.plate('dconc', sg.box(-W2 - .1, -W2 - .1, W2 + .1, W2 + .1).difference(O), -.10, .1, .010); s.plate('brassd', O.difference(O.buffer(-.012)), -.085, .05, .003)
    s.plate('brass', sg.box(-.463, G1 + .012, .463, .533), -.004, .05, .004); [s.plate('brassv', sg.box(*sorted((g * (GX + .016), g * .463)), 0, 0) if 0 else sg.box(min(g * (GX + .016), g * .463), G0, max(g * (GX + .016), g * .463), G1 + .004), -.004, .05, .004) for g in GG]; s.plate('brassd', sg.box(-GX - .012, G0, GX + .012, G1 + .010).difference(I), -.020, .05, .003); s.plate('brassd', sg.box(-.475, -W2 - .1, .475, G0), -.030, .05, .004)
    s.box('gap', -.17, .17, -.012, 0, .405, .433, .003); s.box('strip', -.163, .163, -.0135, -.01, .4105, .4275, .002); [s.turn('chr', [(.024, -.0), (.026, -.006), (.031, -.006), (.033, 0)], 40, at=(g * .30, -.004, .425)) for g in GG if 0]
    for g in GG: s.plate('gap', rr(g * .405 - .020, -.12, g * .405 + .020, .0, .004), -.0075, -.003, .0006); [s.turn('soft_', [(0, -.011), (.0085, -.0105), (.010, -.007)], 32, at=(g * .405, 0, z)) for z in (-.040, -.080)]
    blight(s); wall(s, out, 'gwall', q, 1.15, 220, (1.03, 1, .95))
@place
def gleaf(out, q):   # the left one: a sheet of brass, a panel let into it, a long pull
    s = Set(); mats(s); w = GX; s.plate('brassv', sg.box(-w, G0, -.0008, G1), 0, .02, .0012); o = sg.box(-w + .040, G0 + .055, -.040, G1 - .045); s.plate('brassd', o.difference(o.buffer(-.004)), -.0006, .01, 0); s.plate('brass', o.buffer(-.004), .0, .02, .002) if 0 else s.plate('brass', o.buffer(-.004), -.0012, .02, .0012)
    s.plate('gap', sg.box(-.0022, G0, -.0004, G1), -.0004, .01, 0); s.plate('brassd', sg.box(-w, G0, 0, G0 + .030), -.003, .01, .001); blight(s); n = 460 if q else 1000; h = G1 - G0; c = ((-GX) / 2, (G0 + G1) / 2); save(f'{out}/gleaf.webp', film(s.shoot(('flat', (c[0], -1, c[1]), (c[0], 0, c[1]), w, h), int(round(n * w / h)), n, 40 if q else 220), 1.15, .08, (1.03, 1, .95)), q=84)
# ---- Repairs and Advancement
@place
def way2(out, q):
    s = Set(); L = 1.3; mats(s); r = rnd(31); steel(s, 'shelf', (.060, .125, .108), 931, .5, .15, amt=.4); C = [('c0', (.44, .13, .030)), ('c1', (.46, .30, .085)), ('c2', (.42, .37, .27)), ('c3', (.075, .13, .115)), ('c4', (.16, .085, .045)), ('c5', (.030, .028, .026)), ('c6', (.30, .29, .26))]; [s.mat(k, c, rough=.55, spec=.35, tex=np.clip(.8 + .35 * noise(512, 7, 940 + i), .1, 1.2), uv=.4) for i, (k, c) in enumerate(C)]
    s.mat('ta', (.105, .175, .140), rough=.34, spec=.5, tex=np.clip(.8 + .35 * noise(1024, 8, 951), .1, 1.2), uv=.8); s.mat('tb', (.44, .41, .33), rough=.34, spec=.5, tex=np.clip(.8 + .35 * noise(1024, 8, 953), .1, 1.2), uv=.8)
    a = 2 * W2 / 8
    for i in range(8):
        for j in range(-1, 10): x, y = -W2 + i * a, j * a; s.box('ta' if (i + j) % 2 else 'tb', x + .0008, x + a - .0008, y + .0008, y + a - .0008, -W2 - .02, -W2, .0012)
    for g in GG:
        s.box('gap', *sx(g, W2 + .13, W2 + .16), -.05, L + .05, -W2, W2, 0); P = [-.02, .325, .65, .975, 1.32]; Z = [-.585, -.375, -.175, .020, .205, .375, .545]
        for y in P: s.box('shelf', *sx(g, W2 - .004, W2 + .020), y - .014, y + .014, -W2, W2, .003); s.box('shelf', *sx(g, W2 + .11, W2 + .13), y - .014, y + .014, -W2, W2, .002)
        for z in Z: s.box('shelf', *sx(g, W2, W2 + .13), -.05, L + .05, z - .010, z, .002)
        s.box('c5', *sx(g, W2 - .004, W2 + .13), -.05, L + .05, -W2, -.597, .002)
        for z, z1 in zip(Z, Z[1:] + [W2]):
            for y0, y1 in zip(P, P[1:]):
                y = y0 + .020; H = z1 - z - .016; kind = r.random()
                while y < y1 - .034:
                    k = C[int(r.integers(len(C)))][0]; t = r.random(); f = W2 + r.uniform(.006, .020)
                    if t < .30:   # a run of binders
                        n = int(r.integers(3, 8)); h = H * r.uniform(.66, .86)
                        for _ in range(n):
                            w = r.uniform(.011, .018)
                            if y + w > y1 - .018: break
                            k2 = k if r.random() < .7 else C[int(r.integers(len(C)))][0]; s.box(k2, *sx(g, f, W2 + .10), y, y + w - .0010, z, z + h, .0016); s.box('c2', *sx(g, f - .0006, f + .002), y + w * .22, y + w * .74, z + h * .52, z + h * .74, 0); y += w
                    elif t < .62:   # a box, its label
                        w = min(r.uniform(.055, .115), y1 - .018 - y); h = H * r.uniform(.40, .84)
                        if w < .03: break
                        s.box(k, *sx(g, f, W2 + .11), y, y + w - .003, z, z + h, .003); s.box('c2' if k != 'c2' else 'c5', *sx(g, f - .0008, f + .002), y + w * .28, y + w * .70, z + h * .34, z + h * .60, .0004); y += w + .003
                    elif t < .80:   # a machine: dials, two knobs, a red light
                        w = min(r.uniform(.085, .13), y1 - .018 - y); h = H * r.uniform(.55, .82)
                        if w < .06: break
                        s.box(k, *sx(g, f, W2 + .11), y, y + w - .003, z, z + h, .004); R = min(w, h) * .24; M = rot(-90 * g, 'z'); s.turn('brassd', [(R * .80, -.001), (R, -.005), (R * 1.08, .001)], 40, M, (g * f, y + w * .38, z + h * .62)); s.turn('c2', [(0, -.0014), (R * .8, -.0014)], 40, M, (g * f, y + w * .38, z + h * .62)); [s.turn('c5', [(0, -.007), (.0055, -.0065), (.0062, .001)], 24, M, (g * f, y + w * u, z + h * .22)) for u in (.24, .46, .68)]; s.turn('hot', [(0, -.004), (.0032, -.003), (.0036, .001)], 20, M, (g * f, y + w * .78, z + h * .66)) if 'hot' in s.m else None; y += w + .004
                    else:   # spools of tape or wire
                        R = min(H * .42, .040)
                        if y + 2 * R > y1 - .016: y += .02; continue
                        M = rot(-90 * g, 'z'); at = (g * f, y + R, z + R + .001); s.turn(k, [(R * .30, -.002), (R * .42, -.004), (R * .96, -.004), (R, 0), (R, .045)], 48, M, at); s.turn('chr', [(R * .10, .004), (R * .30, .0)], 40, M, at); y += 2 * R + .005
    # overhead: a grid, every other hole of it lit
    n = 10; b = 2 * W2 / n; s.box('gap', -W2, W2, -.05, L + .05, W2 + .034, W2 + .05, 0)
    for i in range(n + 1): s.box('plas', -W2 + i * b - .006, -W2 + i * b + .006, -.05, L + .05, W2, W2 + .034, .002)
    for j in range(-1, 12): s.box('plas', -W2, W2, j * b - .006, j * b + .006, W2, W2 + .034, .002)
    for i in range(n):
        for j in range(-1, 11): x, y = -W2 + i * b, j * b; s.box('pane' if (i + j) % 2 else 'pan2', x + .007, x + b - .007, y + .007, y + b - .007, W2 + .026, W2 + .030, 0)
    s.box('gap', -W2, W2, L + .02, L + .05, -W2, W2, 0); [s.spot((-g * .30, y, z), (g * .8, y, z - .10), (.40, .34, .24), 64) for g in GG for y in (.2, .65, 1.1) for z in (.50, -.05)]; [s.spot((x, y, .3), (x, y, -1), (.16, .135, .095), 64) for x in (-.3, .3) for y in (.25, 1.05)]; three_(s, out, 'way2', L, q, 1.22, (1.03, 1, .94), bloom=.12)
_m = mats
def mats(s): _m(s); s.mat('hot', (1, .2, .05), emit=(7., 1.0, .2)); s.mat('pane', (1, .92, .75), emit=(3.4, 2.95, 2.1)); s.mat('pan2', (.30, .26, .20), emit=(.42, .35, .24))
RR, RZ, RF = .515, -.090, -.600   # the round hole: how wide, how high its middle is, where its sill cuts it
hole = lambda r=0: shift(disc(RR + r, 128), 0, RZ).intersection(sg.box(-1, RF - r, 1, 1))
@place
def rwall(out, q):   # concrete, board-marked; a wide rounded lip runs round the hole
    s = Set(); mats(s); s.plate('conc', sg.box(-W2 - .1, -W2 - .1, W2 + .1, W2 + .1).difference(hole(.030)), 0, .1, 0); P = [(RR + .034, .004), (RR + .034, -.012), (RR + .026, -.020), (RR + .010, -.020), (RR + .002, -.012), (RR, .0), (RR, .1)]; s.turn('plas', P, 200, at=(0, 0, RZ)); s.plate('brassd', sg.box(-.36, -W2 - .1, .36, RF), -.022, .05, .004)
    for g in GG:   # call boxes: grey, a dial; and a red one
        x = g * .565
        if g > 0: s.box('c6_', x - .032, x + .032, -.034, .02, -.10, .0, .006); s.turn('c2_', [(0, -.0375), (.017, -.0372), (.019, -.034)], 48, at=(x, 0, -.036)); s.box('blk', x - .0012, x + .0012, -.0385, -.037, -.036, -.024, 0); s.box('blk', x - .020, x + .020, -.0355, -.033, -.086, -.070, .001); s.pipe('blk', (x + .02, -.010, -.10), (x + .02, -.010, -.40), .0032, 16)
        else: s.box('red_', x - .021, x + .021, -.026, .02, -.09, -.01, .005); s.box('blk', x - .012, x + .012, -.0275, -.024, -.072, -.052, .001); s.box('c2_', x - .013, x + .013, -.0272, -.024, -.036, -.022, .0006)
    blight(s, 1.05); wall(s, out, 'rwall', q, 1.15, 220, (1.03, 1, .95))
_m2 = mats
def mats(s): _m2(s); s.mat('c6_', (.27, .26, .22), rough=.5); s.mat('c2_', (.60, .54, .40), rough=.5); s.mat('red_', (.34, .035, .022), rough=.4, spec=.5)
@place
def rleaf(out, q):   # the left of the pair, cut to the round of the hole: dark metal, a window with light behind it, a push plate, a kick plate
    s = Set(); mats(s); steel(s, 'dr', (.085, .066, .046), 961, .46, .45, amt=.45); s.mat('win', (1, .85, .5), emit=(3.0, 2.15, 1.0)); g = hole(-.003).intersection(sg.box(-1, -1, -.0012, 1)); W_ = rr(-.215, .085, -.085, .235, .008); s.plate('dr', g.difference(W_), 0, .03, .003); s.plate('brassd', W_.buffer(.012).difference(W_), -.006, .02, .002); s.box('win', -.215, -.085, .010, .012, .085, .235, 0); s.pipe('brassd', (-.150, .004, .08), (-.150, .004, .24), .0022, 8); s.pipe('brassd', (-.22, .004, .16), (-.08, .004, .16), .0022, 8)
    s.plate('brass', rr(-.060, -.17, -.018, .03, .003), -.0035, .01, .001); s.plate('brass', g.buffer(-.022).intersection(sg.box(-1, -.60, -.020, -.485)), -.003, .01, .001); [s.bolt('brassd', x, -.0035, z, .0032) for x, z in ((-.054, -.163), (-.024, -.163), (-.054, .023), (-.024, .023))]; e = g.buffer(-.030, join_style='mitre'); s.plate('gap', e.difference(e.buffer(-.0022, join_style='mitre')).difference(sg.box(-1, -1, 1, -.47)), -.0004, .01, 0); blight(s); n = 512 if q else 1100; im, a = shoot(s, ('flat', (-RR / 2, -1, RZ), (-RR / 2, 0, RZ), RR, 2 * RR), n // 2, n, 64 if q else 256, alpha=True); save(f'{out}/rleaf.webp', film(im / np.maximum(a, .02)[..., None], 1.15, .06, (1.03, 1, .95)) * (a > .01)[..., None], a, 84)
# ---- the Loom
def locks(im, r, k, N, side, mid, high, spread, reach, cols, gain, n_in=(10, 26), curl=1., th=1):   # threads of time, caught together in locks as wet hair is: each lock starts tight in at the middle, swings out, and comes apart at its end
    H, W = im.shape[:2]; t = np.linspace(0, 1, 100)
    for i in range(N):
        a = np.clip(r.normal(0, .55), -1.25, 1.25); l = reach * r.uniform(.30, 1.0); f1, p1, f2, p2 = r.uniform(.5, 1.2), r.uniform(0, 6.3), r.uniform(1.3, 2.6), r.uniform(0, 6.3); c, c2 = np.array(cols[int(r.integers(len(cols)))]), np.array(cols[int(r.integers(len(cols)))]); b = gain * r.uniform(.35, 1.3); wd = r.uniform(.004, .017) * W; pw = r.uniform(.75, 1.35); y0 = mid[1] + a * high; bx = l * r.uniform(-.05, .05)
        for _ in range(int(r.integers(*n_in))):
            q = r.normal(0, .5); d = r.normal(0, .010) * W; x = mid[0] + side * (t * l * r.uniform(.72, 1.05)) + bx * np.sin(t * 3); y = y0 + q * wd * .35 + a * spread * t ** pw + q * wd * t ** .7 * 1.4 + d * t ** 3 + curl * W * t ** 1.2 * (.045 * np.sin(f1 * t * 6.3 + p1) + .014 * np.sin(f2 * t * 6.3 + p2 + q * 1.1)); P = np.stack([x, y], 1); g = b * r.uniform(.4, 1.5)
            for s0 in range(0, 100, 7):
                S_ = P[s0:s0 + 9]; m = t[s0]; f = min(1., m * 7 + .5) * (1 - m) ** .75; x0, yy = np.maximum(S_.min(0).astype(int) - 3, 0); x1, y1 = S_.max(0).astype(int) + 4; x1, y1 = min(x1, W), min(y1, H)
                if x1 <= x0 or y1 <= yy: continue
                q_ = np.zeros((y1 - yy, x1 - x0), np.uint8); cv2.polylines(q_, [np.round((S_ - (x0, yy)) * 8).astype(np.int32)], False, 255, th, cv2.LINE_AA, 3); im[yy:y1, x0:x1] += (q_[..., None] / 255. * g * f * (c * (1 - m) ** 1.5 + c2 * (1 - (1 - m) ** 1.5))).astype(np.float32)
@place
def loom(out, q):   # seen from the walkway: a great spool of light on its side; time comes in from the left like fire in a wind and goes out to the right in one braid
    n = 1100 if q else 1800; k = n / 1100; r = rnd(43); cx, cy = n * .5, n * .44; z, x = np.mgrid[0:n, 0:n].astype(np.float32); u, v = (x - cx) / n, (z - cy) / n; FIRE = [(1.5, .72, .22), (1.6, .98, .46), (1.45, .55, .15), (1.5, 1.25, .92), (1.5, .85, .4)]; FAR = [(.30, .95, .84), (.74, .50, 1.0), (.40, .62, 1.0), (1.2, .40, .20), (1.3, 1.1, .8), (.95, .45, .75)]
    rs = lambda a: cv2.resize(a, (n, n), interpolation=cv2.INTER_CUBIC); N1, N2 = rs(noise(1024, 8, 971, 1.2, 1.4, .62)), rs(noise(1024, 8, 973, 1.4, 1.2, .62)); im = np.array((.0080, .0054, .0040), np.float32) * (.5 + 1.2 * N1)[..., None] + np.array((.024, .012, .0068), np.float32) * (np.clip(N1 - .36, 0, 1) * np.exp(-(u * u * 5 + v * v * 8)) * 3)[..., None] + np.array((.0018, .0074, .0082), np.float32) * (np.clip(N2 - .55, 0, 1) * 4 * np.clip(np.abs(u) * 2.4, 0, 1))[..., None] + np.array((.0062, .0028, .0095), np.float32) * (np.clip(.45 - N2, 0, 1) * 4 * np.clip(-u * 2.4, 0, 1))[..., None]
    A = np.zeros((n, n, 3), np.float32); th = 1 if q else 2; W_ = float(n); L = (cx - .070 * n, cy); locks(A, r, k, 40, -1, L, .050 * n, .17 * n, .40 * n, FIRE, .058, th=th); locks(A, r, k, 30, -1, L, .040 * n, .16 * n, .60 * n, FAR, .042, curl=1.7, th=th); locks(A, r, k, 26, -1, (cx - .055 * n, cy), .055 * n, .13 * n, .17 * n, FIRE, .075, curl=.6, th=th); locks(A, r, k, 13, 1, (cx + .092 * n, cy), .022 * n, .012 * n, .58 * n, [FIRE[3], FIRE[1], FAR[0], FAR[1], FAR[2], FAR[4]], .055, curl=.95, th=th); locks(A, r, k, 14, -1, (cx - .10 * n, cy + .02 * n), .10 * n, .25 * n, .56 * n, FAR + FIRE[:1], .030, curl=2.2, th=th)
    im += A + cv2.GaussianBlur(A, (0, 0), 2.6 * k) * .9 + cv2.GaussianBlur(A, (0, 0), 9 * k) * .55
    # the spool: hot from end to end, but in bands, some of them dark; its edges ragged with what's coming off it
    e1, e2 = noise(1024, 9, 977, 26, 26, .85), noise(1024, 8, 979, 46, 4, .75); f = lambda a, sc: a[np.clip((v * sc + .5) * 1023, 0, 1023).astype(int), np.clip((u * sc + .5) * 1023, 0, 1023).astype(int)]; e1, e2 = f(e1, 3.4), f(e2, 3.4)
    h = np.interp(u, [-.098, -.090, -.076, -.060, -.036, -.010, .014, .040, .062, .078, .092, .100], [.030, .056, .064, .052, .046, .032, .029, .031, .036, .044, .046, .034]) * (1 + .46 * (e1 - .5)); ins = np.clip((h - np.abs(v)) * n / (3.4 * k), 0, 1) * np.clip((u + .098) * n / (4 * k), 0, 1) * np.clip((.100 - u) * n / (2 * k), 0, 1); B_ = np.interp(u, [-.098, -.082, -.070, -.066, -.040, -.030, -.018, -.004, .008, .020, .032, .036, .050, .060, .066, .076, .080, .088, .092, .100], [1.0, 2.0, 1.1, 2.4, 2.4, .9, .5, 1.5, .7, 1.1, .8, .28, 1.0, .9, 1.9, 1.3, .20, .34, .16, .30]); lit_ = B_ * np.clip(.35 + 2.1 * (e2 - .30), .06, 1.6) * np.clip(1 - .35 * (np.abs(v) / np.maximum(h, .01)) ** 2, .2, 1)
    im = im * (1 - .85 * ins[..., None]) + np.stack([1.25 * lit_, 1.0 * lit_ ** 1.12, .72 * lit_ ** 1.3], 2) * ins[..., None]
    for a, w_, l_, g_ in ((.082, .0040, .080, .34), (.112, .0022, .040, .30), (.070, .010, .10, .10)): im += np.array((1.3, .78, .34), np.float32) * (np.exp(-((u - a - .10 * np.clip(v, 0, 1) * (a - .06)) / w_) ** 2) * np.clip((v - .015) * 60, 0, 1) * np.exp(-np.clip(v, 0, 1) / l_ * 2) * g_)[..., None]   # light running down off the end of it
    for s_, a in ((.005, .40), (.020, .26), (.070, .15)): im += cv2.GaussianBlur(np.minimum(im, 3), (0, 0), n * s_) * a * np.array((1, .72, .44), np.float32)
    im += np.array((.055, .030, .015), np.float32) * np.exp(-((u / .24) ** 2 + (v / .15) ** 2))[..., None]; P_ = im.max(2, keepdims=True) + 1e-5; im = im * np.minimum(1, (1 - np.exp(-P_ * 1.05)) / P_ * 1.02); m = n if q else n // 1; save(f'{out}/loom.webp', film(cv2.resize(im, (min(m, 1500), min(m, 1500)), interpolation=cv2.INTER_AREA), 1., .0), q=84)
GW, GL = .36, 1.7   # half the walkway, and how much of it one picture is
def gm(s): mats(s); steel(s, 'gr', (.060, .050, .040), 981, .5, .5, amt=.5); s.mat('hotb', (1, .8, .5), emit=(15., 10., 4.8))
@place
def gang(out, q):   # straight down on it: grating between two rails let into the floor, a kerb down each side with a line of light in it
    s = Set(); gm(s); s.box('gap', -GW, GW, -.05, GL + .05, F - .06, F - .03, 0); [s.box('gr', -GW + .06, GW - .06, y - .0022, y + .0022, F - .02, F, .0006) for y in np.arange(0, GL, .0142)]; [s.box('gr', x - .0022, x + .0022, -.05, GL + .05, F - .02, F - .002, .0005) for x in np.arange(-GW + .07, GW - .065, .029)]
    for g in GG: s.box('gr', *sx(g, GW - .075, GW), -.05, GL + .05, F - .06, F + .018, .006); s.box('hotb', *sx(g, GW - .044, GW - .030), -.05, GL + .05, F + .016, F + .0195, .002); s.box('brassd', *sx(g, .100, .114), -.05, GL + .05, F - .01, F + .006, .002); [s.box('brassd', *sx(g, GW - .080, GW + .002), y - .03, y + .03, F - .03, F + .023, .003) for y in np.arange(.2125, GL, .425)]; [s.bolt('brassd', 0, 0, 0, .0001) for _ in ()]
    s.lamp((-.4, GL / 2, .4), (0, GL / 2, F), .5, GL, (2.0, 1.3, .62)); H = 900 if q else 1500; W = int(H * 2 * GW / GL); save(f'{out}/gang.webp', film(shoot(s, ('flat', (0, GL / 2, 0), (0, GL / 2, -1), 2 * GW, GL), W, H, 40 if q else 128), 1.15, .14), q=82)
@place
def rail(out, q):   # the railing, from inside: a post every so often, three bars, the top one lit from under
    s = Set(); gm(s); s.box('gap', 3, 4, 3, 4, 3, 4, 0); X = lambda y, z: (y, 0, z)
    for z, R in ((.230, .011), (.140, .0055), (.060, .0055)): s.pipe('brass' if z > .2 else 'brassd', (-.05, 0, z), (GL + .05, 0, z), R, 24)
    s.box('hotb', -.05, GL + .05, -.004, .004, .2135, .2185, .001); [s.box('gr', y - .012, y + .012, -.010, .010, -.02, .235, .003) for y in np.arange(.2125, GL, .425)]; s.lamp((GL / 2, -.8, .5), (GL / 2, 0, .1), GL, .4, (3.4, 2.4, 1.3)); H = 150 if q else 250; W = int(H * GL / .27); im, a = shoot(s, ('flat', (GL / 2, -1, .115), (GL / 2, 0, .115), GL, .27), W, H, 64 if q else 256, alpha=True); save(f'{out}/rail.webp', film(im / np.maximum(a, .02)[..., None], 1.15, .05) * (a > .01)[..., None], a, 84)
@place
def slab(out, q):   # one of their doors: a sheet of amber standing in the air, brightest at its edges, clouded, something moving deep in it
    h = 512 if q else 900; w = int(h * .52); z, x = np.mgrid[0:h, 0:w].astype(np.float32); u, v = x / w, z / h; e = np.minimum(np.minimum(u, 1 - u) * .52, np.minimum(v, 1 - v)); n1 = cv2.resize(noise(1024, 6, 991, .8, 1.6, .5), (w, h)); n2 = cv2.resize(noise(1024, 7, 993, .5, 3.4, .55), (w, h)); c = np.array((.200, .082, .024), np.float32) * (.35 + .9 * n1)[..., None] + np.array((.26, .130, .046), np.float32) * (np.clip(n2 - .50, 0, 1) * 2.2)[..., None]; c += np.array((.80, .35, .10), np.float32) * np.exp(-e / .028)[..., None] * .50 + np.array((1.9, 1.15, .52), np.float32) * np.exp(-(e / .0055) ** 2)[..., None]
    a = np.clip(.80 + .20 * np.exp(-e / .05) - .16 * np.clip(n1 - .4, 0, 1), 0, 1); save(f'{out}/slab.webp', film(c, 1.1, .1), a, 84)
# ---- the office
class OF: E = dict(room0=(0, 4.80, 0), room1=(0, 7.22, .10), room2=(0, 8.0, -.015)); PT = -.285
OX, OZ, OT = 2.7, 11.4, 1.30; CX, CY, RX, RY = 0, 8.6, 1.42, 1.75   # half as wide as it is, its far wall, its ceiling; the oval of light in that
SIDE = [(g, y) for g in (-1, 1) for y in (7.05, 8.75)]; FRONT = (-.66, .66, 7.66, 8.34)
def office(s):
    mats(s); PT = OF.PT; r = rnd(9); s.mat('yel', (.52, .300, .050), rough=.42, spec=.45, tex=np.clip(.88 + .2 * (noise(1024, 8, 1001) - .5), .1, 1.1), uv=1.); s.mat('top', (.60, .565, .48), rough=.34, spec=.45); s.mat('org', (.62, .150, .022), rough=.36, spec=.5); s.mat('orgd', (.34, .075, .014), rough=.45); s.mat('pap', (.66, .62, .52), rough=.8); s.mat('scr', (1, .5, .1), emit=(.95, .34, .055)); s.mat('lite', (1, .93, .78), emit=(3.6, 3.2, 2.45)); s.mat('bulb_', (1, .85, .6), emit=(17., 13., 8.)); s.mat('exit', (.9, .85, .7), emit=(.9, .8, .6)); s.mat('car', (.052, .044, .032), rough=.95, spec=.1, tex=np.clip(.7 + .6 * noise(1024, 9, 1003, p=.8), .1, 1.2), uv=.6); s.mat('wdk', (.135, .113, .086), rough=.85, spec=.2, tex=stains(1024, 1005), bump=noise(1024, 9, 1006), bs=.012, uv=1.6)
    sp = noise(1024, 10, 1007, 22, 22, .95); s.mat('terr', (.50, .44, .34), rough=.20, spec=.5, tex=np.clip(.92 + .9 * (sp - .5), .2, 1.15), uv=.42, clear=.25); s.mat('sealc', (.100, .072, .045), rough=.24, spec=.5); s.mat('shade', (.022, .021, .019), rough=.35, metal=.3); s.mat('post_', (.17, .075, .035), rough=.75); s.mat('post2', (.33, .18, .075), rough=.75)
    # underfoot: terrazzo up the middle, carpet to each side of it
    AW = 1.02; s.box('car', -OX - .1, OX + .1, 4.6, OZ + .1, F - .1, F - .002, 0); s.box('terr', -AW, AW, 4.6, OZ - .02, F - .05, F, .002); [s.box('brassd', *sx(g, AW, AW + .010), 4.6, OZ - .02, F - .05, F + .0004, 0) for g in GG]; s.box('terr', -OX, OX, OZ - .50, OZ, F - .05, F - .0004, 0)
    R = .40; M = lambda g, k='sealc': s.plate(k, shift(sa.scale(g, 1, 1), 0, 6.72), 0, .0008, 0, UP, (0, 0, F + .0004)); M(disc(R).difference(disc(R * .955))); M(disc(R * .735).difference(disc(R * .705))); M(around('FOR ALL TIME. ALWAYS.', 0, R * .845, R * .125, True, MONB, .16).union(around('TIME VARIANCE AUTHORITY', math.pi, R * .845, R * .098, False, MONB, .14))); M(ticks(R, .655, .690, 90, .5)); M(mark(R * 1.10))
    # overhead: dark, a deep round lip of plaster, and past it a grid of frosted glass with the light on
    el = lambda a, b, n=140: sa.scale(disc(1, n), a, b, origin=(0, 0)); O = shift(el(RX, RY), CX, CY); D_ = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]); s.plate('wdk', sg.box(-OX - .2, 4.6, OX + .2, OZ + .2).difference(O), 0, .05, 0, D_, (0, 0, OT)); a = np.linspace(0, 2 * np.pi, 161)
    P = [(1.035, .0), (1.03, -.012), (1.0, -.012), (.985, .02), (.90, .30), (.885, .34)]; V = np.concatenate([np.c_[CX + RX * k * np.cos(a), CY + RY * k * np.sin(a), np.full(161, OT + z)] for k, z in P]); n = 161; i = (np.arange(len(P) - 1)[:, None] * n + np.arange(n - 1)).ravel(); s.add('plas', V, np.r_[np.c_[i, i + 1, i + n + 1], np.c_[i, i + n + 1, i + n]]); G = shift(el(RX * .89, RY * .89), CX, CY); s.plate('lite', G, 0, .01, 0, D_, (0, 0, OT + .345)); L_ = so.unary_union([sg.box(-3, CY + y - .012, 3, CY + y + .012) for y in np.arange(-1.6, 1.7, .40)] + [sg.box(x - .012, 5, x + .012, 12) for x in np.arange(-1.6, 1.7, .40)]).intersection(G); s.plate('brassd', L_, 0, .012, 0, D_, (0, 0, OT + .325))
    for x, y in [(g * 1.95, y) for g in GG for y in (6.4, 7.7, 9.0, 10.3)] + [(g * .9, 11.0) for g in GG]: s.turn('chr', [(.026, 0), (.036, -.006), (.040, .002)], 36, D_, (x, y, OT - .002)); s.turn('spot_', [(0, .003), (.026, .003)], 32, D_, (x, y, OT - .006)); s.spot((x, y, OT - .02), (x, y + .02, F), (2.0, 1.55, .92), 44)
    # the far wall: the lift, set back in brass; a poster each side; a way out at each end
    I = sg.box(-.36, F - .1, .36, .62); X_ = [sg.box(g * 1.92 - .27, F - .1, g * 1.92 + .27, .28).union(shift(disc(.27, 48), g * 1.92, .28)) for g in GG]; s.plate('wdk', sg.box(-OX - .2, F - .2, OX + .2, OT + .2).difference(so.unary_union([I, *X_])), 0, .1, .010, None, (0, OZ, 0)); y = OZ + .16; s.plate('brass', sg.box(-.40, .22, .40, .70), y, y + .05, .003); [s.plate('brassv', sg.box(*sorted((g * .19, g * .40)), 0, 0) if 0 else sg.box(min(g * .19, g * .40), F - .1, max(g * .19, g * .40), .22), y, y + .05, .003) for g in GG]; s.plate('brass', sg.box(-.185, F - .1, -.002, .205), y + .02, y + .05, .002); s.plate('brass', sg.box(.002, F - .1, .185, .205), y + .02, y + .05, .002); s.plate('gap', sg.box(-.2, F - .1, .2, .22), y + .045, y + .05, 0); [s.box('brassd', *sx(g, .36, .40), OZ - .004, OZ + .2, F, .62, .003) for g in GG]; s.box('brassd', -.40, .40, OZ - .004, OZ + .2, .62, .66, .003); s.box('strip', -.12, .12, y - .008, y, .262, .284, .002); s.spot((0, OZ + .02, .58), (0, OZ + .15, -.3), (1.3, .95, .52), 60)
    for g in GG:
        x = g * 1.92; s.box('gap', x - .28, x + .28, OZ + .30, OZ + .32, F, .60, 0); s.plate('sealc', sg.box(x - .155, F, x + .155, .10), OZ + .27, OZ + .30, .004); s.box('exit', x - .062, x + .062, OZ + .23, OZ + .25, .155, .225, .003); T_ = shift(line('EXIT', .030, MONB, .06), x, .190); s.plate('blk', T_, OZ + .2285, OZ + .23, 0); s.spot((x, OZ + .10, .50), (x, OZ + .2, F), (.8, .6, .34), 50)
        x = g * .98; s.plate('brassd', sg.box(x - .185, -.20, x + .185, .32), OZ - .010, OZ, .003); s.plate('post_', sg.box(x - .176, -.191, x + .176, .311), OZ - .0115, OZ, 0); o = OZ - .0125; pl = lambda k, G: s.plate(k, shift(G, x, .06), o, o + .001, 0)
        if g < 0: pl('post2', disc(.105, 60).difference(disc(.088, 60))); [pl('post2', sa.rotate(sg.box(-.003, .066, .003, .083), i * 30, origin=(0, 0))) for i in range(12)]; pl('post2', seg((0, -.012), (0, .056), .007)); pl('post2', seg((-.010, 0), (.046, 0), .007)); pl('post2', shift(line('FOR ALL TIME.', .024, MONB, .05), 0, .192)); pl('post2', shift(line('ALWAYS.', .024, MONB, .05), 0, -.198))
        else: pl('post2', sg.LineString([(-.13, -.16), (-.05, -.09), (-.01, .02), (0, .15)]).buffer(.007)); pl('post2', sg.LineString([(-.028, -.045), (.06, .02), (.11, .09)]).buffer(.0045)); pl('post2', sg.LineString([(-.006, .045), (-.07, .10), (-.12, .13)]).buffer(.0045)); pl('org', seg((.028, .042), (.066, -.022), .010)); pl('post2', shift(line('STAY ON THE LINE', .021, MONB, .03), 0, .196)); pl('post2', shift(line('TVA', .026, MONB, .10), .075, -.200))
        s.box('wdk', *sx(g, OX, OX + .1), 4.6, OZ + .1, F - .1, OT + .1, 0); s.box('dconc', *sx(g, OX - .05, OX), 4.6, OZ, F, F + .10, .004)
        for y in (6.2, 7.9, 9.6): s.box('dconc', *sx(g, OX - .14, OX + .02), y - .13, y + .13, F, OT + .02, .020)
        [s.spot((g * 1.7, y, 1.1), (g * 2.7, y + .1, -.1), (1.5, 1.2, .82), 66) for y in (6.4, 7.9, 9.4)]; s.spot((g * 1.2, 10.2, 1.1), (g * 1.3, OZ, .1), (2.6, 2.0, 1.3), 60)
    # their desks: a yellow box with its corners round and a white top on it, up on bright legs
    def desk(x0, x1, y0, y1, face):
        z = PT; flat(s, 'top', rr(x0, y0, x1, y1, .018), z - .020, z, .005); flat(s, 'chr', rr(x0 + .004, y0 + .004, x1 - .004, y1 - .004, .015), z - .0225, z - .020, 0); flat(s, 'yel', rr(x0 + .014, y0 + .014, x1 - .014, y1 - .014, .012), z - .235, z - .0225, .006); [s.box('chr', x - .011, x + .011, y - .011, y + .011, F, z - .02, .002) for x in (x0 + .030, x1 - .030) for y in (y0 + .012, y1 - .012)]; flat(s, 'gap', rr(x0 + .05, y0 + .05, x1 - .05, y1 - .05, .012), z - .240, z - .235, 0)
    def machine(x, y, face, z=PT):   # an orange one, round-shouldered, keys at the front, a little amber screen in its back
        M = rot(90 if face > 0 else -90, 'z') if face else np.eye(3); at = (x, y, z); G = sg.Polygon([(-.105, .006), (.105, .006), (.105, .070), (.088, .135), (.060, .150), (-.060, .150), (-.088, .135), (-.105, .070)]).buffer(.006); s.plate('org', G, .0, .105, .012, M, at); s.box('orgd', -.095, .095, -.100, .004, .004, .034, .012, M, at); s.box('gap', -.066, .066, -.0015, .004, .050, .122, .006, M, at); s.box('scr', -.058, .058, -.0022, .0, .058, .114, .004, M, at); [s.box('pap', -.078 + i * .0165, -.066 + i * .0165, -.090 + j * .020, -.076 + j * .020, .034, .038, .0015, M, at) for i in range(10) for j in range(4)]
    def lamp_(x, y, dx, dy, z=PT):   # a black cone on a brass stalk
        s.turn('shade', [(0, .012), (.040, .012), (.046, .004), (.046, 0)], 48, UP, (x, y, z)); e = np.array([x + dx * .5, y + dy * .5, z + .20]); t = np.array([x + dx, y + dy, z + .235]); s.pipe('brass', (x, y, z + .01), e, .0042, 14); s.pipe('brass', e, t, .0042, 14); s.bolt('brass', 0, 0, 0, .0001); c = t + (dx * .16, dy * .16, -.012); d = np.array([dx * .55, dy * .55, -.075]); d /= np.linalg.norm(d); s.pipe('shade', c - d * .042, c + d * .040, .016, 40, .046, 0); s.pipe('bulb_', c + d * .0405, c + d * .042, .036, 32); s.spot(c + d * .05, c + d, (.26, .20, .12), 62)
    def papers(x, y, a, n=3, z=PT):
        for i in range(n): s.box('pap', -.052, .052, -.068, .068, i * .0016, i * .0016 + .0012, 0, rot(a + r.uniform(-7, 7), 'z'), (x + r.uniform(-.006, .006), y + r.uniform(-.006, .006), z))
    for g, y in SIDE:
        a, b = sx(g, 1.28, 1.86); desk(a, b, y - .56, y + .56, g); machine(g * 1.58, y - .26, -g); lamp_(g * 1.70, y + .30, -g * .12, -.06); papers(g * 1.44, y + .12, 8 * g, 5); s.box('org', *sx(g, 1.40, 1.50), y + .36, y + .49, PT, PT + .012, .002, None); flat(s, 'shade', rr(*sx(g, 1.96, 2.26)[:1], y - .16, sx(g, 1.96, 2.26)[1], y + .16, .05), F + .23, F + .275, .015); s.pipe('chr', (g * 2.11, y, F + .02), (g * 2.11, y, F + .23), .014, 20); s.plate('shade', rr(-.15, .02, .15, .30, .04), 0, .030, .010, rot(-90 * g, 'z') @ rot(-8, 'x'), (g * 2.24, y, F + .29)); [s.pipe('chr', (g * 2.11, y, F + .03), (g * 2.11 + .15 * math.cos(t), y + .15 * math.sin(t), F + .014), .008, 10) for t in np.arange(5) * 2 * math.pi / 5]
    x0, x1, y0, y1 = FRONT; desk(x0, x1, y0, y1, 0); lamp_(-.50, 8.20, .13, -.07); machine(.44, 8.14, 0); papers(-.40, 7.86, 9, 4); s.turn('org', [(0, .004), (.022, .004), (.023, .050), (.026, .052), (.026, .0), (0, .0)], 40, UP, (.50, 7.86, PT)); s.turn('gap', [(0, .044), (.0225, .044)], 32, UP, (.50, 7.86, PT))
    s.spot((-.35, 7.0, 1.1), (0, 8.0, PT), (.62, .52, .35), 44); s.spot((.6, 8.6, 1.15), (.05, 8.0, PT), (.44, .37, .26), 44); s.spot((0, 5.9, 1.15), (0, 7.2, F), (2.4, 1.9, 1.25), 60)
OF.over = lambda s: s.b.__setitem__('top', {'type': 'twosided', 'bsdf': {'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.42, .385, .315]}, 'roughness': .55, 'specular': .3}})
SETS['under'] = lambda out, q: rooms.under(out, q, OF, office, -1.3, 8.25, 2.6, 1.3, 1.25, (1.03, 1, .94), .16)
for n_ in ('room0', 'room1', 'room2'): SETS[n_] = lambda out, q, n=n_: look(out, q, n, OF, office, 1.25, (1.03, 1, .94), bloom=.16)
# ---- the TemPad, lying with its hinge to the left: w away from the hinge, h along it
DW, DH = .172, .2145; SW, SH_ = .1525, .1955
def tm(s): mats(s); wood(s, 'lea', (.088, .036, .018), 1021, .42, .4, uv=.16, amt=.5, bs=.0004); s.mat('oli', (.135, .140, .088), rough=.45, spec=.4); s.mat('key', (.60, .565, .43), rough=.35, spec=.5); s.mat('dial', (.012, .013, .014), rough=.10, spec=.6, clear=.6); s.mat('steel_', (.42, .43, .42), rough=.22, metal=.95); s.mat('ink_', (.030, .026, .020), rough=.6); n = noise(1024, 9, 1023, .8, 40, .8); s.mat('br', (.47, .295, .115), rough=.27, metal=.92, tex=np.clip(.86 + .22 * (n - .5), .1, 1.1), uv=.25); s.mat('brk', (.34, .225, .085), rough=.36, metal=.9)
def tl(s, k=1.): s.lamp((-.14, -.55, .42), (0, 0, 0), .34, .24, (8.6 * k, 7.2 * k, 5.2 * k)); s.lamp((.5, -.6, .1), (0, 0, 0), .2, .7, (3.2 * k, 2.6 * k, 1.8 * k)); s.lamp((-.10, -1.1, .16), (0, 0, 0), .55, .36, (2.4 * k, 2.0 * k, 1.45 * k)); s.lamp((.06, -1.1, -.30), (0, 0, 0), .9, .20, (.9 * k, .75 * k, .55 * k))
turnccw = lambda G: sa.rotate(G, 90, origin=(0, 0))
@place
def base(out, q):   # its keys: leather let into brass, a black dial in a bright ring, a pad of keys, two small panels
    s = Set(); tm(s); o = rr(-DW / 2, -DH / 2, DW / 2, DH / 2, .007); s.plate('br', o, 0, .012, .0012); s.plate('brk', o.buffer(-.0052), -.0002, .002, 0); I = rr(-DW / 2 + .013, -DH / 2 + .0062, DW / 2 - .0062, DH / 2 - .0062, .004); s.plate('lea', I, -.0008, .004, .0006)
    P = lambda u, v: (-DW / 2 + v, u)   # u along the hinge, left to right as you'd hold it; v away from it
    c = P(-.060, .086); R = .036; s.turn('brk', [(R + .009, -.0008), (R + .0085, -.0030), (R + .005, -.0042), (R + .002, -.0034), (R + .0015, 0)], 96, at=(c[0], 0, c[1])); s.turn('steel_', [(R + .0015, -.0018), (R + .001, -.0036), (R - .004, -.0036), (R - .0055, -.0014)], 96, at=(c[0], 0, c[1])); s.turn('dial', [(0, -.0016), (R - .010, -.0015), (R - .0052, -.0011)], 96, at=(c[0], 0, c[1])); s.plate('brk', shift(turnccw(mark(.026)), *c), -.0019, -.0010, 0)
    def panel(u0, v0, u1, v1, k='oli'): (a, b), (c_, d) = P(u0, v0), P(u1, v1); g = rr(min(a, c_), min(b, d), max(a, c_), max(b, d), .0022); s.plate('br', g.buffer(.0016).difference(g), -.0022, .001, .0005); s.plate(k, g, -.0013, .001, 0)
    panel(-.006, .026, .040, .158); panel(.050, .026, .096, .074); panel(.050, .084, .096, .158); panel(-.096, .018, -.030, .032, 'lea')
    for i in range(7):   # the pad, three across
        for j in range(3): t = '7894561230CEMR-/+=x.%'[i * 3 + j]; u, v = .003 + j * .0143, .035 + i * .0178; a, b = P(u, v); s.plate('key', rr(a - .0062, b - .0052, a + .0062, b + .0052, .0042), -.0042, -.001, .0012); (s.plate('ink_', shift(turnccw(line(t, .0052, MONT)), a, b), -.0044, -.0041, 0))
    for j in range(2):
        for i in range(2): a, b = P(.061 + j * .024, .040 + i * .020); s.plate('key', rr(a - .0052, b - .0078, a + .0052, b + .0078, .003), -.0040, -.001, .0012)
    a, b = P(.073, .112); s.turn('br', [(.0165, -.0012), (.0165, -.0030), (.0145, -.0030), (.0140, -.0016)], 64, at=(a, 0, b)); s.turn('key', [(0, -.0017), (.0140, -.0017)], 64, at=(a, 0, b)); [s.plate('ink_', shift(sa.rotate(sg.box(-.0005, .0100, .0005, .0125), i * 30, origin=(0, 0)), a, b), -.0019, -.0016, 0) for i in range(12)]; s.plate('ink_', shift(turnccw(seg((0, -.001), (0, .0080), .0010).union(seg((-.001, 0), (.0062, 0), .0010))), a, b), -.0020, -.0016, 0)
    for u in (.056, .073, .090): a, b = P(u, .146); s.turn('hot' if u < .06 else 'brk', [(0, -.0036), (.0022, -.0034), (.0030, -.0012)], 24, at=(a, 0, b))
    for g in GG: s.pipe('br', (-DW / 2 + .0040, -.0010, g * .064 - .020), (-DW / 2 + .0040, -.0010, g * .064 + .020), .0036, 24); [s.pipe('brk', (-DW / 2 + .0040, -.0011, g * .064 + d - .0004), (-DW / 2 + .0040, -.0011, g * .064 + d + .0004), .0038, 24) for d in (-.010, .010)]
    tl(s); down_(s, out, 'base', DW, DH, q, .95, 88)
@place
def lid(out, q):   # shut: plain brass, a raised edge, their three letters pressed into it, the catch
    s = Set(); tm(s); o = rr(-DW / 2, -DH / 2, DW / 2, DH / 2, .007); s.plate('br', o.difference(o.buffer(-.0056)), -.0012, .006, .0010); s.plate('br', o.buffer(-.0062), .0, .006, .0006); s.plate('brk', o.buffer(-.0054).difference(o.buffer(-.0064)), .0006, .006, 0); e = o.buffer(-.0150); s.plate('brk', e.difference(e.buffer(-.0011)), -.0002, .003, 0); M = turnccw(mark(.082)); s.plate('brk', M, -.0001, .002, 0); s.plate('ink_', M.buffer(-.0010), -.00025, .002, 0); s.plate('br', rr(DW / 2 - .0050, -.020, DW / 2 - .0008, .020, .0014), -.0028, .002, .0008); tl(s); down_(s, out, 'lid', DW, DH, q, .80, 88)
@place
def inlid(out, q):   # its other side: the brass round the glass, the hinge now on the right
    s = Set(); tm(s); o = rr(-DW / 2, -DH / 2, DW / 2, DH / 2, .007); g = rr(-SW / 2 - .0012, -SH_ / 2 - .0012, SW / 2 + .0012, SH_ / 2 + .0012, .004); s.plate('br', o.difference(g), -.0004, .006, .0012); s.plate('brk', g.buffer(.0022).difference(g), -.0008, .002, .0003); s.plate('ink_', g, .0016, .006, 0); s.plate('dial', g.buffer(-.0010), .0012, .006, 0); [s.pipe('br', (DW / 2 - .0036, -.0010, k * .064 - .020), (DW / 2 - .0036, -.0010, k * .064 + .020), .0034, 24) for k in GG]; tl(s); down_(s, out, 'inlid', DW, DH, q, .80, 88)
@place
def sheet(out, q):   # lit: black, their orange grid, a double line round it, marks down one side
    H = 460 if q else 1140; W = int(round(H / 1.2857)); k = H / 1140; z, x = np.mgrid[0:H, 0:W].astype(np.float32); im = np.zeros((H, W, 3), np.float32) + np.array((.0065, .0036, .0018), np.float32); a = Image.new('RGB', (W, H), (0, 0, 0)); d = ImageDraw.Draw(a); O_, D = (255, 146, 52), (74, 38, 14); c = 44 * k; m = 30 * k; t = lambda v: max(1, int(round(v * k)))
    for i in range(int((W - 2 * m) / c) + 1): x_ = W / 2 + (i - int((W - 2 * m) / c) / 2) * c; d.line([(x_, m), (x_, H - m)], fill=D, width=t(3))
    for i in range(int((H - 2 * m) / c) + 1): y_ = H / 2 + (i - int((H - 2 * m) / c) / 2) * c; d.line([(m, y_), (W - m, y_)], fill=D, width=t(3))
    d.rectangle([m, m, W - m, H - m], outline=O_, width=t(6)); d.rectangle([m + 13 * k, m + 13 * k, W - m - 13 * k, H - m - 13 * k], outline=(150, 82, 28), width=t(2.4)); a = np.array(a).astype(np.float32) / 255; g = cv2.GaussianBlur(a, (0, 0), 6 * k) * .55 + cv2.GaussianBlur(a, (0, 0), 22 * k) * .4; im = np.clip(im ** (1 / 2.2) + a + g * .8, 0, 1); im *= (.93 + .07 * np.cos(z / (4 * k) * 2 * np.pi))[..., None]; o = np.zeros((H, W), np.float32); R = int(16 * k); cv2.rectangle(o, (R, 0), (W - R, H), 1, -1); cv2.rectangle(o, (0, R), (W, H - R), 1, -1); [cv2.circle(o, (x_, y_), R, 1, -1, cv2.LINE_AA) for x_ in (R, W - R - 1) for y_ in (R, H - R - 1)]; save(f'{out}/paper.webp', im * o[..., None], o, 88)
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); q = 'q' in sys.argv[2:]
    for n in sys.argv[2:]:
        if n != 'q': t0 = time.time(); SETS[n](out, q); print(n, round(time.time() - t0, 1), 's', flush=True)
