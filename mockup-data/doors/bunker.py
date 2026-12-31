# The way in to a S.H.I.E.L.D. bunker, each piece from a film or show it's in: python3 bunker.py OUT [q] name...
#   way1    a tunnel of board-marked concrete, and at the end of it lehigh: Camp Lehigh's bunker, E47 (Endgame): the green steel door, its straps, its hood; lleaf the door by itself, lback the inside of it
#   way2    painted walls, cream over green, pipes along them (the Playground, Agents of S.H.I.E.L.D.), and prov: Providence's door, blue-grey plates and straps, in its thick yellow frame; pside the inside of that frame
#   blast   the vault door that comes apart along its middle (Damage Control's, Homecoming), the eagle stencilled across it as it is on the Playground's walls. way4 the passage to it
#   room0, room1  the S.H.I.E.L.D. office under Camp Lehigh (The Winter Soldier): columns, desks, strip lights one behind another, the old seal on the far wall. From its door, and from where you stop
#   pfront, ptop  what stands in the middle of it: a steel base like the one the Monolith's case stood on (Agents of S.H.I.E.L.D.)
import sys, time, re, json; from kit3d import *
HERE = os.path.dirname(os.path.abspath(__file__)); W2 = .625; SETS = {}; place = lambda f: SETS.setdefault(f.__name__, f)
from doors import passage, three, paper, fridge, fback; SETS.update(paper=paper, fridge=fridge, fback=fback)
import shapely.affinity as sa; from PIL import Image, ImageDraw, ImageFont
FONT = '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'
def trace(m, w, h, tol=.0004, least=6):   # what's white in a picture, as a flat shape w by h about the middle
    H, W = m.shape; C, T = cv2.findContours((m > 127).astype(np.uint8), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); G = []; f = lambda c: np.c_[(c[:, 0, 0] + .5) / W * w - w / 2, h / 2 - (c[:, 0, 1] + .5) / H * h]
    if T is None: return sg.Polygon()
    for i, c in enumerate(C):
        if T[0][i][3] >= 0 or len(c) < 4 or cv2.contourArea(c) < least: continue
        p = sg.Polygon(f(c)).buffer(0); j = T[0][i][2]
        while j >= 0:
            if len(C[j]) >= 4: p = p.difference(sg.Polygon(f(C[j])).buffer(0))
            j = T[0][j][0]
        G.append(p.simplify(tol))
    return so.unary_union(G)
def word(t, h, font=FONT, squeeze=.78, bridges=()):   # letters h high, for a stencil: bridges are where it's left uncut, across, from 0 to 1
    f = ImageFont.truetype(font, 400); b = f.getbbox(t); im = Image.new('L', (b[2] - b[0] + 40, b[3] - b[1] + 40), 0); ImageDraw.Draw(im).text((20 - b[0], 20 - b[1]), t, 255, font=f); a = np.array(im); k = h / (b[3] - b[1]); g = trace(a, a.shape[1] * k * squeeze, a.shape[0] * k); x0, _, x1, _ = g.bounds
    for q in bridges: x = x0 + (x1 - x0) * q; g = g.difference(sg.box(x - h * .035, -h, x + h * .035, h))
    return g
def worn(g, seed, amt=.30, k=5, size=1.):   # paint that's come away in places
    x0, z0, x1, z1 = g.bounds; w, h = x1 - x0, z1 - z0; n = noise(1024, 9 if size < 4 else 7, seed, 6 * size, 6 * size, .62); n2 = noise(1024, 5, seed + 1, 1.5, 1.5); m = ((n * .7 + n2 * .3) < np.quantile(n * .7 + n2 * .3, amt * .22)).astype(np.uint8) * 255; s = max(w, h)
    return g.difference(sa.translate(trace(m, s, s, .0003, 3), (x0 + x1) / 2, (z0 + z1) / 2))
def ink(s, k, g, y): s.plate(k, g, y - .0007, y, 0)
def paths(d, r):   # one of the page's own emblems (64 across), its circle r
    G = []
    for q in re.split(r'(?=M)', d):
        p = np.array([[float(v) for v in t.split()] for t in re.findall(r'-?[\d.]+ -?[\d.]+', q)])
        if len(p) > 2: G.append(sg.Polygon(np.c_[(p[:, 0] - 32) / 27.8 * r, (32 - p[:, 1]) / 27.8 * r]).buffer(0))
    o = sg.Polygon()
    for g in G: o = o.symmetric_difference(g)
    return o
def eagle(r): t = open(HERE + '/../../index.html', encoding='utf-8').read(); i = t.index('"eagle": {"g"'); return paths(re.findall(r'"d": "([^"]+)"', t[i:i + 6000])[1], r)
def ringed(r):   # the way it's stencilled on the walls of the Playground: the ring in pieces
    g = eagle(r)
    for a in (22, 67, 112, 157, 202, 247, 292, 337): g = g.difference(sa.rotate(sg.box(r * .86, -r * .022, r * 1.1, r * .022), a, origin=(0, 0)))
    return g
def seal(R):   # the first one, on the wall at Camp Lehigh: the eagle spread, bars and stars on its breast, the name round it. What's dark of it
    a = cv2.imread(HERE + '/first.png', 0); N = a.shape[0]; Y, X = np.mgrid[:N, :N]; rr_ = np.hypot(X - N / 2 + .5, Y - N / 2 + .5) / (N / 2); dark = ((a < 90) & (rr_ < .962)).astype(np.uint8) * 255
    ri = R * .735; g = trace(dark, 2 * ri, 2 * ri, .0004)
    # bars and stars, cut out of the breast
    for i in range(4): g = g.difference(sg.box((i - 1.5) * ri * .105 - ri * .031, -ri * .30, (i - 1.5) * ri * .105 + ri * .031, ri * .06))
    for i in range(5): a0 = [math.radians(90 + j * 36) for j in range(10)]; g = g.difference(sg.Polygon([((i - 2) * ri * .092 + math.cos(q) * ri * (.036 if j % 2 == 0 else .015), ri * .135 + math.sin(q) * ri * (.036 if j % 2 == 0 else .015)) for j, q in enumerate(a0)]))
    C = lambda r: sg.Point(0, 0).buffer(r, 128); n = 3000; im = Image.new('L', (n, n), 0); f = ImageFont.truetype(FONT, int(n * .070)); q = n / 2 / R
    def arc(t, mid, r, out, gap=1.0):   # letters round a circle, their feet to the middle or away from it
        ws = [f.getlength(c) * gap + n * .0035 for c in t]; tot = sum(ws); rad = r * q; x = -tot / 2
        for c, w in zip(t, ws):
            a = mid + (x + w / 2) / rad * (1 if out else -1); x += w; th = math.degrees(a); L = Image.new('L', (400, 400), 0); ImageDraw.Draw(L).text((200, 200), c, 255, font=f, anchor='mm'); L = L.rotate(-th if out else 180 - th, resample=Image.BICUBIC); px, py = n / 2 + rad * math.sin(a), n / 2 - rad * math.cos(a); im.paste(255, (int(px - 200), int(py - 200)), L)
    arc('STRATEGIC HOMELAND INTERVENTION ENFORCEMENT', 0, R * .865, True, .97); arc('LOGISTICS', math.pi + .43, R * .865, False); arc('DIVISION', math.pi - .43, R * .865, False)
    band = C(R).difference(C(R * .765)).difference(trace(np.array(im), 2 * R, 2 * R, .0003)).difference(C(R * .972).difference(C(R * .958)))
    for a in (-1.80, 1.80, math.pi): band = band.difference(sg.Point(R * .865 * math.sin(a), R * .865 * math.cos(a)).buffer(R * .016))
    return g.union(band)

# ---- what it's all made of
def boards(n, seed, rows=13):   # concrete that was poured against planks: only the edge of each and a little of its grain are still in it
    r = rnd(seed); a = np.zeros((n, n), np.float32); b = np.zeros((n, n), np.float32); g = noise(n, 9, seed + 1, .8, 6, .62); g2 = noise(n, 9, seed + 2, 1, 1, .62); fine = r.random((n, n)).astype(np.float32); fine = cv2.GaussianBlur(np.pad(fine, 8, mode='wrap'), (0, 0), 1.1)[8:-8, 8:-8]; fine = (fine - fine.mean()) / fine.std(); e = np.linspace(0, n, rows + 1).astype(int); e[1:-1] += r.integers(-9, 10, rows - 1)
    for i in range(rows):
        y0, y1 = e[i], e[i + 1]; o = r.integers(0, n); t = r.uniform(-.055, .055); w = np.roll(g, o, 1)[y0:y1] - .5; a[y0:y1] = .84 + t + w * .16; b[y0:y1] = .5 + t * 2.2 + w * .22; x = r.integers(0, n); a[y0:y1, x:x + 2] -= .07; b[y0:y1, x:x + 3] -= .2; a[y0:y0 + 3] -= .17; b[y0:y0 + 4] -= .42
    pit = np.clip(noise(n, 9, seed + 4, 40, 40, .8) - .80, 0, 1) * 2.6; run = noise(n, 6, seed + 5, 5, .5, .6); return np.clip(a + (g2 - .5) * .44 + fine * .022 - pit - np.clip(run - .60, 0, 1) * .5, .1, 1.12), np.clip(b + fine * .005 - pit * .35 + (g2 - .5) * .10, 0, 1)
def stains(n, seed, run=.28, blot=.30): return np.clip(.93 + (noise(n, 9, seed) - .5) * blot - np.clip(noise(n, 6, seed + 1, 6, .4, .62) - .58, 0, 1) * run * 1.6 - np.clip(noise(n, 5, seed + 2) - .62, 0, 1) * .5, .1, 1.1)
def concrete(s, k='conc', c=(.42, .412, .39), seed=3, uv=1.25): t, b = boards(1024, seed); s.mat(k, c, rough=.86, spec=.2, tex=t, bump=b, bs=.030, uv=uv)
def smooth(s, k, c, seed, uv=1.25, rough=.6, spec=.3): s.mat(k, c, rough=rough, spec=spec, tex=stains(1024, seed), bump=noise(1024, 8, seed + 7), bs=.008, uv=uv)
def steel(s, k, c, seed, rough=.42, metal=.35, uv=.9, amt=.4): n = noise(1024, 9, seed); s.mat(k, c, rough=rough, metal=metal, spec=.5, tex=np.clip(.9 + amt * (n - .5) - np.clip(noise(1024, 9, seed + 1, 3, 3, .72) - .68, 0, 1) * .8, .1, 1.15), bump=n, bs=.0025, uv=uv)
rr = lambda x0, z0, x1, z1, r: sg.box(x0 + r, z0 + r, x1 - r, z1 - r).buffer(r, 12)
def seg(a, b, w): return sg.LineString([a, b]).buffer(w / 2, cap_style='flat')
def door(s, out, name, q, ex, box, sp=320, warm=(1, 1, 1)):   # one piece by itself, clear all round it; box: how much of the square it's in to keep
    n = 640 if q else 1024; x0, x1, z0, z1 = box; im, a = s.shoot(('flat', ((x0 + x1) / 2, -.7, (z0 + z1) / 2), ((x0 + x1) / 2, 1, (z0 + z1) / 2), x1 - x0, z1 - z0), int(n * (x1 - x0) / 1.25), int(n * (z1 - z0) / 1.25), 40 if q else sp, alpha=True); save(f'{out}/{name}.webp', film(im / np.maximum(a, .02)[..., None], ex, .04, warm) * (a > .01)[..., None], a, 84)
def wall(s, out, name, q, ex, sp=320, warm=(1, 1, 1)): n = 640 if q else 1024; save(f'{out}/{name}.webp', film(s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 2 * W2, 2 * W2), n, n, 40 if q else sp), ex, .05, warm), q=84)

# ---- Camp Lehigh's: E47
LD = (-.25, .25, -.60, .42)   # its opening
def green(s, seed=31): steel(s, 'green', (.205, .225, .150), seed, .55, .1); steel(s, 'edge', (.36, .38, .29), seed + 3, .5, .15); s.mat('rust', (.17, .075, .035), rough=.8); s.mat('dark', (.012, .012, .012), rough=.8); s.mat('iron', (.10, .10, .09), rough=.5, metal=.5)
def sunk(s, k=1.): s.lamp((-.5, -1.5, .95), (0, 0, -.05), .9, .5, (7.2 * k, 6.6 * k, 5.5 * k)); s.lamp((.8, -1.4, .1), (0, 0, 0), .5, 1., (1.5 * k, 1.6 * k, 1.75 * k)); s.lamp((0, -1.2, -.62), (0, 0, .1), 1.2, .2, (.8 * k, .75 * k, .65 * k))
@place
def lehigh(out, q):
    s = Set(); concrete(s, seed=3); concrete(s, 'pier', (.385, .378, .358), seed=8); green(s); s.mat('ink', (.085, .085, .085), rough=.8); s.mat('bulb', (1, .8, .5), emit=(9., 6.6, 3.6)); s.mat('glass', (.8, .6, .4), rough=.3, emit=(7.5, 6.3, 4.4)); x0, x1, z0, z1 = LD
    s.plate('conc', sg.box(-W2, -W2, W2, W2).difference(sg.box(x0 - .03, z0, x1 + .03, z1 + .03)), 0, .3, .003)
    for g in (-1, 1): a, b = sorted((g * .435, g * .560)); s.box('pier', a, b, -.055, .02, -W2, W2, .008); [s.box('rust', g * .4975 - .026 + d, g * .4975 - .002 + d, -.060, -.05, -.545, -.505, .002) for d in (0, .028)]; s.pipe('iron', (g * .478, -.066, -W2), (g * .478, -.066, .46), .0055); s.turn('iron', [(0, -.090), (.014, -.090), (.016, -.082), (.016, -.05)], 24, at=(g * .478, 0, .47))
    s.box('conc', -W2, W2, -.075, .02, -W2, -.603, .008)
    # the frame: an angle iron let into the concrete
    for a, b, c, d in ((x0 - .030, x0, z0, z1 + .03), (x1, x1 + .030, z0, z1 + .03), (x0 - .03, x1 + .03, z1, z1 + .03)): s.box('green', a, b, -.012, .16, c, d, .004)
    for z in (-.42, .02, .34): s.box('edge', x1 + .004, x1 + .036, -.020, -.008, z - .016, z + .016, .003)
    # a vent each side, slats leaning down
    for g in (-1, 1):
        x = g * .355; s.box('green', x - .054, x + .054, -.010, .004, .175, .395, .003); s.box('dark', x - .043, x + .043, -.0115, -.009, .186, .384, 0)
        for z in np.linspace(.196, .372, 8): s.box('green', -.043, .043, -.003, .003, -.015, .015, .001, M=rot(-52, 'x'), at=(x, -.020, z))
        [s.bolt('iron', x + d, -.010, z, .004) for d in (-.048, .048) for z in (.182, .388)]
    # a lamp in a cage under the one, the number under the other
    s.pipe('iron', (-.355, -.02, .075), (-.355, -.02, .125), .024); s.pipe('glass', (-.355, -.035, -.005), (-.355, -.035, .080), .021); [s.box('iron', -.355 + d - .0018, -.355 + d + .0018, -.0615, -.058, -.012, .085, 0) for d in (-.014, 0, .014)]; [s.ring('iron', .0225, .0022, 40, 8, M=rot(90, 'x'), at=(-.355, -.035, z)) for z in (.012, .044)]
    ink(s, 'ink', worn(sa.translate(word('E47', .058), .362, .055), 5, .3, size=2.), -.0004)
    s.box('dark', x0, x1, .20, .22, z0, z1, 0); sunk(s); wall(s, out, 'lehigh', q, 1.0)
@place
def lleaf(out, q):
    s = Set(); green(s); x0, x1, z0, z1 = LD; s.plate('green', rr(x0, z0, x1, z1, .006), 0, .06, .006); s.plate('edge', rr(x0, z0, x1, z1, .006).difference(sg.box(x0 + .012, z0 + .012, x1 - .012, z1 - .012)), -.004, .01, .002)
    for z in (.290, -.445):   # two straps right across from the hinges, bolted through
        s.plate('green', sg.Polygon([(x0, z - .026), (x1 - .11, z - .019), (x1 - .09, z), (x1 - .11, z + .019), (x0, z + .026)]), -.016, 0, .004); [s.bolt('iron', x, -.016, z, .0065) for x in np.linspace(x0 + .03, x1 - .135, 5)]
        s.pipe('iron', (x0 + .004, -.016, z - .042), (x0 + .004, -.016, z + .042), .012); [s.pipe('green', (x0 + .004, -.016, z + d), (x0 + .004, -.016, z + d + .020), .0155) for d in (-.040, -.010, .020)]
    # a speaker, a bar to pull it by, a lock, and low down the hood over its slot
    s.plate('edge', rr(.060, .105, .125, .160, .004), -.022, 0, .003); [s.box('dark', .069, .116, -.0235, -.020, z, z + .0052, 0) for z in np.arange(.112, .152, .0088)]
    s.plate('edge', rr(.085, .036, .118, .052, .003), -.010, 0, .002); s.pipe('edge', (.030, -.030, -.045), (.135, -.030, -.045), .0060); [s.pipe('edge', (x, -.030, -.045), (x, .002, -.045), .006) for x in (.036, .129)]; s.turn('iron', [(0, -.012), (.010, -.012), (.013, -.008), (.013, 0)], 32, at=(.190, 0, -.045)); s.box('dark', .188, .192, -.0125, -.010, -.054, -.038, 0)
    a, b = -.165, .055; V = [(a, -.012, -.150), (b, -.012, -.150), (b, 0, -.150), (a, 0, -.150), (a, -.075, -.265), (b, -.075, -.265), (b, 0, -.265), (a, 0, -.265)]; s.add('green', V, [(0, 1, 5), (0, 5, 4), (0, 4, 7), (0, 7, 3), (1, 2, 6), (1, 6, 5), (4, 5, 6), (4, 6, 7), (0, 3, 2), (0, 2, 1)]); s.box('edge', a - .012, b + .012, -.080, 0, -.279, -.264, .003); s.plate('green', rr(a - .014, -.283, b + .014, -.138, .004).difference(sg.box(a + .002, -.264, b - .002, -.152)), -.006, 0, .002)
    ink(s, 'rust', so.unary_union([worn(sg.box(x0 + .012, z0 + .012, x1 - .012, z0 + .05), 9, 3.2, size=.8).intersection(sg.box(x0, z0, x1, z0 + .03 + .02 * i)) for i in range(2)]) if 0 else sg.box(x0, z0, x0 + .001, z0 + .001), -.0004)
    sunk(s); door(s, out, 'lleaf', q, 1.0, LD)
@place
def lback(out, q):   # its inside, turned to face you: a frame of channel, two bars that throw the bolts
    s = Set(); green(s, 41); x0, x1, z0, z1 = LD; s.plate('green', sg.box(x0, z0, x1, z1), 0, .05, 0); s.plate('edge', sg.box(x0, z0, x1, z1).difference(sg.box(x0 + .03, z0 + .03, x1 - .03, z1 - .03)), -.018, .01, .004)
    for z in (-.36, -.09, .18): s.box('edge', x0 + .02, x1 - .02, -.018, .01, z - .016, z + .016, .004)
    s.box('edge', -.016, .016, -.018, .01, z0, z1, .004)
    for x in (-.13, .13): s.pipe('iron', (x, -.034, z0 + .02), (x, -.034, z1 - .02), .0085); [s.box('green', x - .020, x + .020, -.046, 0, z - .014, z + .014, .003) for z in (-.48, -.22, .05, .31)]
    s.box('iron', -.15, .15, -.048, -.034, -.060, -.040, .003); [s.bolt('iron', x, -.018, z, .0055) for x in (x0 + .015, x1 - .015) for z in np.linspace(z0 + .05, z1 - .05, 8)]
    sunk(s, .8); door(s, out, 'lback', q, 1.0, LD)
def cage(s, x, y, z, g):   # a lamp in a cage on a side wall
    a = lambda d: x - g * d; s.pipe('iron', (a(.03), y, z + .045), (a(.03), y, z + .085), .026); s.pipe('glass', (a(.034), y, z - .045), (a(.034), y, z + .05), .021); [s.box('iron', *sorted((a(.058), a(.061))), y + d - .0018, y + d + .0018, z - .05, z + .05, 0) for d in (-.014, 0, .014)]
@place
def way1(out, q):
    s = Set(); L = 2.2; concrete(s, 'conc', (.40, .405, .40), 13); concrete(s, 'roof', (.33, .335, .33), 17); smooth(s, 'floor', (.24, .235, .22), 19, rough=.45, spec=.4); concrete(s, 'pier', (.36, .365, .36), 23); s.mat('iron', (.10, .10, .095), rough=.45, metal=.6); s.mat('glass', (.8, .6, .4), rough=.3, emit=(15., 13., 9.8)); s.mat('seam', (.03, .03, .03), rough=.9)
    passage(s, L, 'conc', 'floor', 'roof')
    for g in (-1, 1):
        I = lambda d: sorted((g * W2, g * (W2 - d)))
        for y in (.0, .733, 1.467, 2.2): s.box('pier', *I(.045), y - .055, y + .055, -W2, W2, .006)
        s.pipe('iron', (g * (W2 - .016), 0, .33), (g * (W2 - .016), L, .33), .008); s.pipe('iron', (g * (W2 - .016), 0, .355), (g * (W2 - .016), L, .355), .008); [s.box('iron', *I(.028), y - .010, y + .010, .312, .372, .002) for y in (.37, 1.10, 1.83)]
        [cage(s, g * W2, y, .20, g) for y in (.37, 1.10, 1.83)]; [s.pipe('iron', (g * (W2 - .022), y, .27), (g * (W2 - .022), y, .335), .006) for y in (.37, 1.10, 1.83)]
        s.box('pier', *I(.03), 0, L, -W2, -W2 + .06, .006)
    for y in (.0, .733, 1.467, 2.2): s.box('pier', -W2, W2, y - .055, y + .055, W2 - .045, W2, .006)
    [s.box('seam', -W2, W2, y - .002, y + .002, -W2, -W2 + .001, 0) for y in (.733, 1.467)]
    s.lamp((0, L - .02, .1), (0, 0, 0), 1., 1., (.55, .55, .5)); three(s, out, 'way1', L, q, 1.9, (1.0, 1, .97))

# ---- the Playground's paint, and Providence's door
PV = (-.36, .36, -.60, .455)
def paint(s): smooth(s, 'cream', (.60, .545, .40), 43, rough=.5); smooth(s, 'olive', (.150, .168, .108), 47, rough=.42); smooth(s, 'grey', (.30, .30, .285), 51, rough=.4)
@place
def way2(out, q):
    s = Set(); L = 1.25; paint(s); smooth(s, 'floor', (.27, .265, .24), 53, rough=.28, spec=.5); s.mat('pipe', (.42, .42, .38), rough=.4, metal=.3, tex=stains(1024, 55, .3)); s.mat('iron', (.13, .13, .12), rough=.45, metal=.6); s.mat('tube', (1, 1, .9), emit=(17., 16.2, 13.6)); s.mat('tin', (.6, .6, .56), rough=.4); s.mat('line', (.055, .055, .05), rough=.6)
    passage(s, L, 'cream', 'floor', 'cream')
    for g in (-1, 1):
        I = lambda d: sorted((g * W2, g * (W2 - d))); s.box('olive', *I(.003), 0, L, -W2, .02, 0); s.box('line', *I(.004), 0, L, .012, .022, 0); s.box('line', *I(.012), 0, L, -W2, -W2 + .05, .002)
        s.pipe('pipe', (g * (W2 - .050), 0, .515), (g * (W2 - .050), L, .515), .036); s.pipe('iron', (g * (W2 - .020), 0, .43), (g * (W2 - .020), L, .43), .011); s.pipe('iron', (g * (W2 - .020), 0, .395), (g * (W2 - .020), L, .395), .011)
        for y in (.31, .94): s.pipe('iron', (g * (W2 - .050), y - .012, .515), (g * (W2 - .050), y + .012, .515), .042); s.box('iron', *I(.040), y - .008, y + .008, .375, .56, .002)
        s.box('iron', *I(.030), .55, .70, -.06, .14, .005); s.box('grey', *I(.034), .562, .688, -.048, .128, .004); s.box('iron', *I(.040), .672, .680, .02, .06, .001); s.pipe('iron', (g * (W2 - .018), .625, .14), (g * (W2 - .018), .625, .40), .008)
    s.box('tin', -.075, .075, .25, 1.0, W2 - .03, W2, .004); [s.box('tube', x - .014, x + .014, .27, .98, W2 - .040, W2 - .031, .004) for x in (-.035, .035)]
    s.lamp((0, .02, 0), (0, 1, 0), 1.1, 1.1, (.75, .72, .62)); s.lamp((0, L - .02, 0), (0, 0, 0), 1.1, 1.1, (.75, .72, .62)); three(s, out, 'way2', L, q, 1.0, (1.02, 1, .94))
def blue(s): steel(s, 'blue', (.175, .205, .240), 61, .38, .45, amt=.5); steel(s, 'strap', (.205, .235, .270), 65, .34, .5, amt=.4); s.mat('rivet', (.26, .29, .32), rough=.3, metal=.7); steel(s, 'yel', (.80, .43, .055), 69, .45, .05, amt=.35); steel(s, 'ora', (.66, .27, .035), 73, .5, .05, amt=.35); s.mat('dark', (.012, .012, .012), rough=.8)
@place
def prov(out, q):   # the wall, its yellow frame, and in the frame the slab
    s = Set(); paint(s); blue(s); x0, x1, z0, z1 = PV; F = .135; s.plate('cream', sg.box(-W2, .02, W2, W2).difference(sg.box(x0 - .06, z0, x1 + .06, z1 + .06)), 0, .3, .002); s.plate('olive', sg.box(-W2, -W2, W2, .02).difference(sg.box(x0 - .06, z0, x1 + .06, z1 + .06)), 0, .3, .002)
    out_ = sg.box(x0 - F, z0, x1 + F, z1 + F).difference(sg.box(x0 - .062, z0 - 1, x1 + .062, z1 + .062)); s.plate('yel', out_, -.055, .02, .005)   # a flat band, and inside it a channel with a web every so often
    s.plate('ora', sg.box(x0 - .064, z0, x1 + .064, z1 + .064).difference(sg.box(x0, z0 - 1, x1, z1)), .012, .3, 0); s.plate('yel', sg.box(x0 - .010, z0, x1 + .010, z1 + .010).difference(sg.box(x0, z0 - 1, x1, z1)), -.040, .02, .002)
    for z in np.arange(-.50, .46, .155): [s.box('yel', *sorted((g * (x1 + .004), g * (x1 + .064))), -.038, .02, z - .006, z + .006, .002) for g in (-1, 1)]
    for x in np.arange(-.31, .32, .155): s.box('yel', x - .006, x + .006, -.038, .02, z1 + .004, z1 + .064, .002)
    for g in (-1, 1): [s.bolt('ora', g * (x1 + .098), -.055, z, .0085) for z in np.arange(-.53, .56, .155)]
    [s.bolt('ora', x, -.055, z1 + .098, .0085) for x in np.arange(-.31, .32, .155)]
    s.box('grey', -W2, W2, -.05, .1, -W2, z0, .006)
    slab(s); s.lamp((-.3, -1.5, .95), (0, 0, 0), 1., .5, (6.6, 6.3, 5.6)); s.lamp((.9, -1.3, .1), (0, 0, 0), .5, 1., (1.6, 1.75, 2.0)); s.lamp((0, -1.2, -.62), (0, 0, .1), 1.2, .2, (.8, .8, .75)); wall(s, out, 'prov', q, 1.0)
def slab(s, Y=.07):
    x0, x1, z0, z1 = PV; m = (z0 + z1) / 2; s.plate('blue', sg.box(x0 - .02, z0 - .01, x1 + .02, m - .002), Y, Y + .06, .003); s.plate('blue', sg.box(x0 - .02, m + .002, x1 + .02, z1 + .02), Y, Y + .06, .003); w = .046; R = []
    for lo, hi, g in ((m + .012, z1 - .012, 1), (z0 + .012, m - .012, -1)):   # each half: straps round its edge, one corner cut off, one strap across from corner to corner
        a, b = x0 + .012, x1 - .012; c = .16; near, far = (lo, hi) if g > 0 else (hi, lo); P = [(a, near), (b, near), (b, far - g * c), (b - c, far), (a, far)]; O = sg.Polygon(P); s.plate('strap', O.difference(O.buffer(-w, join_style='mitre')), Y - .012, Y, .003); s.plate('strap', seg((a + .02, near + g * .02), (b - c / 2 - .02, far - g * (c / 2 + .02)), w).intersection(O), Y - .0105, Y, .003)
        for (p, q_), n in zip(zip(P, P[1:] + P[:1]), (9, 4, 3, 7, 6)):
            p, q_ = np.array(p), np.array(q_); d = q_ - p; d = d / np.linalg.norm(d); c_ = np.array(O.centroid.coords[0]); nrm = np.array([-d[1], d[0]]); nrm = nrm if nrm @ (c_ - p) > 0 else -nrm; R += [tuple(p + (q_ - p) * t + nrm * w / 2) for t in (np.arange(n) + .5) / n]
        p, q_ = np.array((a + .02, near + g * .02)), np.array((b - c / 2 - .02, far - g * (c / 2 + .02))); R += [tuple(p + (q_ - p) * t) for t in np.linspace(.13, .87, 8)]
    [s.bolt('rivet', x, Y - .012, z, .0055) for x, z in R]
@place
def pside(out, q):   # the inside of the frame: a web every so often, a round hole between each two
    s = Set(); blue(s); D = .20; s.plate('ora', sg.box(-D / 2, -W2, D / 2, W2).difference(so.unary_union([sg.Point(.03, z + .0775).buffer(.020, 32) for z in np.arange(-.655, .6, .155)])), 0, .02, .001); s.box('dark', -D / 2, D / 2, .03, .04, -W2, W2, 0); s.box('yel', -D / 2, -D / 2 + .03, -.012, .01, -W2, W2, .002)
    ink(s, 'dark', so.unary_union([sg.Point(.03, z + .0775).buffer(.020, 32) for z in np.arange(-.655, .6, .155)]), -.0004); [s.box('yel', -D / 2, D / 2 - .02, -.020, .01, z - .006, z + .006, .002) for z in np.arange(-.50, .6, .155)]; s.lamp((-1.0, -1.2, .7), (0, 0, 0), .8, .8, (5., 4.8, 4.4)); s.lamp((.6, -1.2, -.2), (0, 0, 0), .6, 1., (1.4, 1.5, 1.6))
    h = 512; save(f'{out}/pside.webp', film(s.shoot(('flat', (0, -.7, 0), (0, 1, 0), D, 2 * W2), int(h * D / 1.25), h, 40 if q else 256), 1.0, .03), q=82)

# ---- the vault: pale panels, black steel posts, and it comes apart along the middle
BL = (-.44, .44, -.60, .455)
def vault(s): s.mat('pan', (.46, .46, .44), rough=.62, spec=.3, tex=np.clip(stains(1024, 81, .75, .5) * .97, .1, 1.1), bump=noise(1024, 9, 82), bs=.010, uv=1.25); s.mat('panb', (.47, .47, .445), rough=.5, spec=.3, tex=np.clip(stains(1024, 87, .9, .55), .1, 1.1), bump=noise(1024, 9, 88), bs=.008, uv=1.1); steel(s, 'post', (.060, .066, .072), 91, .42, .4, amt=.5); steel(s, 'lip', (.30, .31, .31), 93, .34, .7); steel(s, 'yel', (.74, .43, .045), 95, .5, 0, amt=.6); s.mat('blk', (.03, .03, .032), rough=.55); s.mat('gap', (.010, .010, .011), rough=.9); s.mat('ink', (.045, .048, .052), rough=.75); steel(s, 'grey', (.26, .265, .265), 97, .5, .1)
def chev(s, k, x0, x1, z0, z1, y, step=.060, lean=1, wear=0):   # the stripes, on black
    b = sg.box(x0, z0, x1, z1); s.plate('blk', b, y - .001, y, 0); c = (x0 + x1) / 2; G = []; long = x1 - x0 > z1 - z0; h = (z1 - z0) if long else (x1 - x0)
    for t in np.arange((x0 if long else z0) - 2 * h, (x1 if long else z1) + 2 * h, step): G.append(sg.Polygon([(t, z0), (t + step / 2, z0), (t + step / 2 + lean * h, z1), (t + lean * h, z1)] if long else [(x0, t), (x0, t + step / 2), (x1, t + step / 2 + lean * h), (x1, t + lean * h)]))
    g = so.unary_union(G).intersection(b); s.plate(k, worn(g, wear, .25, size=2.6) if wear else g, y - .0018, y, 0)
@place
def blast(out, q):
    s = Set(); vault(s); x0, x1, z0, z1 = BL
    for a, b in ((-W2, -.565), (.565, W2)): s.box('pan', a, b, 0, .3, -W2, W2, .004)
    s.box('pan', -W2, W2, 0, .3, .605, W2, .003)
    for g in (-1, 1):   # a post each side, clamped every so often, stripes down its inner edge
        a, b = sorted((g * x1, g * .565)); s.box('post', a, b, -.055, .2, -W2, W2, .007); s.box('post', *sorted((g * .470, g * .540)), -.066, -.05, -W2, W2, .004)
        for z in (-.44, -.075, .29): s.box('post', *sorted((g * (x1 - .002), g * .578)), -.078, 0, z - .024, z + .024, .005); [s.bolt('lip', g * x, -.078, z, .006) for x in (x1 + .016, .505, .560)]
        for u, v in ((-W2 + .02, -.47), (-.41, -.105), (-.045, .26)): chev(s, 'yel', *sorted((g * (x1 + .003), g * (x1 + .027))), u, v, -.056, .052, g, 7)
    s.box('post', -.585, .585, -.060, .2, z1, .600, .007); s.box('post', -.585, .585, -.072, -.05, .575, .600, .004); s.box('post', -.585, .585, -.072, -.05, z1, z1 + .020, .004); chev(s, 'yel', -.42, .42, z1 + .032, .563, -.061, .125, 1, 9); s.box('grey', -W2, W2, -.02, .1, -W2, z0, .004)
    m = (z0 + z1) / 2; w = (x1 - x0 + .04) / 3
    for lo, hi in ((z0 - .01, m - .010), (m + .010, z1 + .02)):
        for i in range(3): s.plate('panb', sg.box(x0 - .02 + w * i + .0015, lo, x0 - .02 + w * (i + 1) - .0015, hi), .050, .17, .002)
    s.box('gap', x0 - .02, x1 + .02, .056, .06, z0, z1, 0); s.box('lip', x0 - .02, x1 + .02, .040, .17, m + .0025, m + .022, .003); s.box('lip', x0 - .02, x1 + .02, .040, .17, m - .022, m - .0025, .003)
    g = sa.translate(ringed(.315), 0, m); g = worn(g, 11, .24, size=2.2); ink(s, 'ink', g.difference(sg.box(-1, m - .0245, 1, m + .0245)), .0496); ink(s, 'ink', g.intersection(sg.box(-1, m - .0215, 1, m - .003)), .0396); ink(s, 'ink', g.intersection(sg.box(-1, m + .003, 1, m + .0215)), .0396)
    s.lamp((-.3, -1.5, .95), (0, 0, 0), 1., .5, (6.0, 6.0, 5.9)); s.lamp((.9, -1.3, .1), (0, 0, 0), .5, 1., (1.8, 1.9, 2.1)); s.lamp((0, -1.2, -.62), (0, 0, .1), 1.2, .2, (.9, .9, .9)); wall(s, out, 'blast', q, 1.0)
@place
def way4(out, q):
    s = Set(); L = 2.4; vault(s); smooth(s, 'floor', (.30, .30, .30), 101, rough=.24, spec=.5); s.mat('tube', (1, 1, 1), emit=(15., 15., 14.4)); smooth(s, 'top', (.17, .175, .18), 105, rough=.6)
    passage(s, L, 'pan', 'floor', 'top')
    for g in (-1, 1):
        I = lambda d: sorted((g * W2, g * (W2 - d)))
        for y in (0, .8, 1.6, 2.4): s.box('post', *I(.05), y - .06, y + .06, -W2, W2, .006); s.box('post', *I(.062), y - .025, y + .025, -W2, W2, .004); [s.box('post', *I(.066), y - .07, y + .07, z - .022, z + .022, .004) for z in (-.44, -.075, .29)]
        s.box('post', *I(.02), 0, L, -W2, -W2 + .07, .004); [s.box('gap', *I(.001), 0, L, z - .0015, z + .0015, 0) for z in (-.20, .20)]; s.pipe('lip', (g * (W2 - .03), 0, .46), (g * (W2 - .03), L, .46), .016); s.pipe('post', (g * (W2 - .02), 0, .41), (g * (W2 - .02), L, .41), .010)
        s.box('yel', *sorted((g * .47, g * .485)), 0, L, -W2, -W2 + .001, 0)
    for y in (0, .8, 1.6, 2.4): s.box('post', -W2, W2, y - .06, y + .06, W2 - .05, W2, .006)
    for y in (.4, 1.2, 2.0): s.box('grey', -.28, .28, y - .045, y + .045, W2 - .022, W2, .004); s.box('tube', -.26, .26, y - .026, y + .026, W2 - .030, W2 - .021, .004)
    s.lamp((0, .02, 0), (0, 1, 0), 1.1, 1.1, (.6, .62, .64)); s.lamp((0, L - .02, 0), (0, 0, 0), 1.1, 1.1, (.6, .62, .64)); three(s, out, 'way4', L, q, 1.35, (.99, 1, 1.01))

# ---- the office under Camp Lehigh. y as the engine has it: 7.7 is the vault door
F, TOP, X_, END_ = -.625, 1.42, 2.3, 10.5; DESK = [(8.62, .60), (9.98, .54)]; COL = (8.30, 9.45); CX = (.68, .92); LAMPS = ((8.05, 1.04), (8.90, 1.04), (9.70, 1.04), (10.26, 1.24)); SEAL = (.83, .34)
def office(s):
    smooth(s, 'cream', (.52, .485, .405), 111, 1.6); smooth(s, 'low', (.105, .125, .130), 115, 1.5, .5); smooth(s, 'floor', (.285, .275, .255), 119, 1.7, .5, .35); smooth(s, 'ceil', (.37, .35, .305), 123, 1.4); smooth(s, 'colm', (.47, .445, .38), 127, .9); smooth(s, 'coll', (.115, .135, .138), 131, .9, .5)
    s.mat('tube', (1, .95, .8), emit=(24., 22.4, 18.6)); s.mat('tin', (.62, .60, .52), rough=.45, tex=stains(1024, 133, .4)); s.mat('rail', (.05, .05, .048), rough=.5, metal=.5); s.mat('ink', (.055, .048, .038), rough=.8); s.mat('sand', (.56, .48, .345), rough=.8, tex=stains(1024, 137, .5)); steel(s, 'desk', (.155, .170, .170), 141, .45, .3); smooth(s, 'dtop', (.36, .345, .30), 145, 1., .5); steel(s, 'cab', (.135, .155, .150), 149, .42, .35); s.mat('pull', (.45, .45, .42), rough=.3, metal=.9); s.mat('card', (.62, .58, .46), rough=.8); s.mat('chip', (.60, .57, .48), rough=.9); s.mat('black', (.02, .02, .02), rough=.35)
    L0 = .71   # where the paint changes
    s.box('floor', -X_, X_, 7.3, END_, F - .1, F, 0); s.box('ceil', -X_, X_, 7.3, END_, TOP, TOP + .1, 0)
    s.box('cream', -X_, X_, END_, END_ + .1, L0, TOP, 0); s.box('low', -X_, X_, END_, END_ + .1, F, L0, 0)
    for g in (-1, 1): a, b = sorted((g * X_, g * (X_ + .1))); s.box('cream', a, b, 7.3, END_, L0 - .25, TOP, 0); s.box('low', a, b, 7.3, END_, F, L0 - .25, 0)
    s.box('ceil', -X_, X_, 7.2, 7.3, F, TOP, 0)
    for g in (-1, 1):
        for y in (*COL, 10.40):
            a, b = sorted((g * CX[0], g * CX[1])); y1 = y + .24 if y < 10 else END_; s.box('colm', a, b, y, y1, .30 if y < 10 else L0, TOP, .010); s.box('coll', a, b, y, y1, F, .30 if y < 10 else L0, .010)
        a, b = sorted((g * CX[0], g * CX[1])); s.box('ceil', a, b, 7.3, END_, 1.22, TOP, .010)
    for y in COL: s.box('ceil', -X_, X_, y + .02, y + .22, 1.26, TOP, .010)
    for y, z in ((8.72, 1.18), (9.22, 1.20), (9.98, 1.19)): s.pipe('rail', (-X_, y, z), (X_, y, z), .013)
    for x in (-.52, .50): s.pipe('rail', (x, 7.3, 1.30), (x, END_, 1.30), .017)
    for y, z in LAMPS:   # two tubes under a tin shade, hung on rods
        for x in ((0,) if y > 10 else (0, -1.55, 1.55)):
            s.box('tin', x - .46, x + .46, y - .055, y + .055, z, z + .016, .004); s.box('rail', x - .465, x + .465, y - .060, y - .055, z - .026, z + .018, .001); s.box('rail', x - .465, x + .465, y + .055, y + .060, z - .026, z + .018, .001); [s.pipe('rail', (x + d, y, z + .01), (x + d, y, TOP), .0035) for d in (-.34, .34)]
            for u in (-.023, .023): [s.pipe('tube', (x + a, y + u, z - .014), (x + b, y + u, z - .014), .0095) for a, b in ((-.44, -.012), (.012, .44))]
            s.box('rail', x - .010, x + .010, y - .05, y + .05, z - .026, z, .002)
    # the seal: sand inside its ring, then what's dark of it
    cz, R = SEAL; at = lambda g: sa.translate(g, 0, cz); C = sg.Point(0, 0).buffer(R, 128); ink(s, 'sand', at(worn(C, 21, .16, size=2.4)), END_ - .0008); ink(s, 'ink', at(worn(seal(R), 23, .20, size=2.4)), END_ - .0018)
    c1 = worn(sg.box(-X_, F, X_, L0), 27, .0, size=2.); n = noise(1024, 9, 29, 9, 9, .74) + noise(1024, 4, 30, 1, 1) * .35; m = (n > np.quantile(n, .9965)).astype(np.uint8) * 255; ink(s, 'chip', trace(m, 2.4, 2.4, .0006, 4).intersection(sg.box(-1.2, F, 1.2, L0)).difference(at(C)), END_ - .0004)
    for g in (-1, 1):   # steel desks down both sides of the aisle, and cabinets against the columns
        for y0, xi in DESK:
            xo = xi + .66; y1 = y0 + .36; B = lambda k, a, b, c, d, e, f, v=.005: s.box(k, *sorted((g * a, g * b)), c, d, e, f, v); B('dtop', xi - .012, xo, y0 - .012, y1 + .012, -.262, -.244); B('desk', xi, xi + .20, y0, y1, F + .035, -.262); B('desk', xo - .20, xo, y0, y1, F + .035, -.262); B('desk', xi + .2, xo - .2, y0 + .01, y0 + .03, F + .10, -.262)
            for a in (xi, xo - .2):
                for e, f in ((-.352, -.272), (-.446, -.360), (F + .045, -.454)): B('desk', a + .010, a + .190, y0 - .007, y0 + .01, e, f, .003); B('pull', a + .072, a + .128, y0 - .016, y0 - .006, (e + f) / 2 + .012, (e + f) / 2 + .020, .001)
        for i, y0 in enumerate((8.32,)):
            a = CX[1] + .015; s.box('cab', *sorted((g * a, g * (a + .22))), y0, y0 + .22, F, .12, .004); [(s.box('cab', *sorted((g * (a + .010), g * (a + .210))), y0 - .006, y0 + .01, z + .006, z + .172, .003), s.box('pull', *sorted((g * (a + .080), g * (a + .140))), y0 - .016, y0 - .005, z + .080, z + .090, .001), s.box('card', *sorted((g * (a + .085), g * (a + .135))), y0 - .0075, y0 - .004, z + .110, z + .135, 0)) for z in np.arange(F + .012, .0, .182)]
    # a telephone on each of the near ones
    for g in (-1, 1): x, y = g * .80, 8.80; s.box('black', x - .045, x + .045, y - .05, y + .05, -.244, -.215, .010); s.pipe('black', (x - .062, y, -.196), (x + .062, y, -.196), .012); [s.pipe('black', (x + d, y, -.215), (x + d, y, -.196), .010) for d in (-.03, .03)]
    s.lamp((0, 7.35, .5), (0, 9.5, -.2), 2., 1., (.55, .52, .46))
EYE0, EYE1 = (0, 7.5, 0), (0, 8.91, .11)
def look(out, q, name, e, ex=1.0): s = Set(); office(s); n = 800 if q else 1600; save(f'{out}/{name}.webp', film(s.shoot(('eye', e, (e[0], e[1] + 1, e[2]), 2 * math.degrees(math.atan(1.2))), n, n, 48 if q else 112), ex, .14, (1.02, 1, .95)), q=80)
@place
def room0(out, q): look(out, q, 'room0', EYE0)
@place
def room1(out, q): look(out, q, 'room1', EYE1)
PW, PD, PT = .205, .30, -.30
def base(s):   # corner posts with a casting at each end, a panel let in between them, slots at the foot to lift it by, a plate on top
    steel(s, 'met', (.34, .355, .36), 151, .40, .35, uv=.6, amt=.35); steel(s, 'pan', (.235, .25, .258), 155, .45, .3, uv=.6, amt=.3); s.mat('blk', (.015, .015, .016), rough=.7); s.mat('bolt', (.5, .51, .52), rough=.28, metal=.9); s.mat('white', (.66, .67, .66), rough=.6); s.mat('pad', (.10, .105, .11), rough=.75, tex=np.clip(.9 + .3 * (noise(1024, 9, 157, 3, 3) - .5), 0, 1.1), uv=.3)
@place
def pfront(out, q):
    s = Set(); base(s); w, z0, z1 = PW, F, PT; s.box('pan', -w + .03, w - .03, .02, .1, z0 + .02, z1 - .02, 0)
    for g in (-1, 1): s.box('met', *sorted((g * w, g * (w - .052))), 0, .1, z0, z1 - .018, .006); [(s.box('met', *sorted((g * (w + .003), g * (w - .062))), -.010, .05, a, a + .062, .007), s.plate('blk', sa.translate(rr(-.012, -.016, .012, .016, .010), g * (w - .030), a + .031), -.0112, -.009, 0)) for a in (z0, z1 - .082)]
    s.box('met', -w, w, 0, .1, z0, z0 + .055, .005); s.box('met', -w, w, .002, .1, z1 - .060, z1 - .018, .005); s.box('met', -w - .010, w + .010, -.014, .1, z1 - .020, z1, .005); [s.plate('blk', sa.translate(rr(-.036, -.011, .036, .011, .010), x, z0 + .029), -.0012, .001, 0) for x in (-.085, .085)]
    [s.bolt('bolt', x, .002, z1 - .039, .005) for x in np.linspace(-w + .085, w - .085, 6)]; s.plate('met', rr(-w + .066, z0 + .068, w - .066, z1 - .072, .012).difference(rr(-w + .076, z0 + .078, w - .076, z1 - .082, .008)), .012, .03, .002)
    ink(s, 'white', sa.translate(eagle(.060), 0, (z0 + z1) / 2 - .004), .0196); s.lamp((0, -.8, 1.3), (0, 0, -.4), 1., .3, (8.6, 8., 6.6)); s.lamp((0, -1.6, -.2), (0, 0, -.45), 1.4, .9, (1.25, 1.2, 1.05)); s.lamp((-.9, -.6, -.2), (0, 0, -.45), .4, .6, (1.2, 1.15, 1.))
    W, H = 2 * (w + .012), z1 - z0; n = 420 if q else 860; im, a = s.shoot(('flat', (0, -.6, (z0 + z1) / 2), (0, 1, (z0 + z1) / 2), W, H), n, int(n * H / W), 48 if q else 384, alpha=True); save(f'{out}/pfront.webp', film(im / np.maximum(a, .02)[..., None], .86, .02, (1.02, 1, .95)) * (a > .01)[..., None], a, 84)
@place
def ptop(out, q):   # the plate on top, straight down on it: a rubber pad inside a raised edge
    s = Set(); base(s); w, d = PW + .010, PD; s.box('met', -w, w, -.014, d, -.02, 0, .005); s.box('pad', -w + .026, w - .026, .014, d - .02, -.01, .0015, .003); [s.pipe('bolt', (x, y, -.004), (x, y, .0035), .0065, 24) for x in (-w + .013, w - .013) for y in np.linspace(.02, d - .03, 5)]
    s.lamp((0, .1, 1.5), (0, .15, 0), 1., .3, (10., 9.3, 7.7)); s.lamp((0, -1.4, .7), (0, .1, 0), 1.6, .9, (1.6, 1.5, 1.3)); n = 420 if q else 860; W, H = 2 * w, d + .014; save(f'{out}/ptop.webp', film(s.shoot(('flat', (0, H / 2 - .014, .8), (0, H / 2 - .014, -1), W, H), n, int(n * H / W), 48 if q else 320), .80, .02, (1.02, 1, .95)), q=84)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); q = 'q' in sys.argv[2:]
    for n in sys.argv[2:]:
        if n != 'q': t0 = time.time(); SETS[n](out, q); print(n, round(time.time() - t0, 1), 's', flush=True)
