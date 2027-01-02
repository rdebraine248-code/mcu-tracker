# HYDRA's way in, each piece from a film: python3 hydra.py OUT [q] name...
#   stone, sleaf  the wall in Strucker's castle that turns out to be a door (Age of Ultron): rough blocks, one patch of them comes away. way1 the passage to it
#   gate, gwall   the bars of the bank vault they kept the Winter Soldier in, and way2, its walls of deposit boxes (The Winter Soldier)
#   tube          the round corridor under Red Skull's base: ribs, louvres, a strip of lit panes up each side (The First Avenger). hwall, hleaf, bezel: the mark itself for a door
#   room0..2      his hall: rib after rib, slats between them, the barred window onto the mountains. The table in it is ours, the way S.H.I.E.L.D.'s is, and so's the file
import rooms; from rooms import *
from doors import passage, three
poly = lambda g: so.unary_union([p for p in getattr(g, 'geoms', [g]) if p.geom_type == 'Polygon' and p.area > 1e-6]); SETS = {}; place = lambda f: SETS.setdefault(f.__name__, f)
def mark(r): t = open(HERE + '/../themes/hydra/mark.js', encoding='utf-8').read(); return paths(re.search(r'HYDRA_D = "([^"]+)"', t)[1], r)
def unroll(s, out, name, O, L, q, ex, warm=(1, 1, 1), sp=110, bloom=.1, Q=82):   # a passage of any outline, rolled out flat (engine.js: tube)
    k = (260 if q else 420); w = int(round(k * L)); R = []
    for (a, b), (d, e) in zip(O, O[1:]):
        l = math.hypot(d - a, e - b); t = np.array(((d - a) / l, 0, (e - b) / l)); n = np.array((-t[2], 0, t[0])); m = np.array(((a + d) / 2, L / 2, (b + e) / 2)); im = s.shoot(('flat', m - n * .22, m, L, l, t), w, max(6, int(round(k * l))), 36 if q else sp); R.append(im)
    im = np.vstack(R[::-1]); save(f'{out}/{name}.webp', film(im, ex, bloom, warm), q=Q)
# ---- the castle
def stones(seed, x0=-.66, x1=.66, z0=-.66, z1=.66, rows=11):   # courses of rough blocks: where each is, and how far it stands out
    r = rnd(seed); z = np.linspace(z0, z1, rows + 1); z[1:-1] += r.uniform(-.012, .012, rows - 1); B = []
    for i in range(rows):
        x = x0 - r.uniform(0, .16)
        while x < x1: w = r.uniform(.13, .30); B.append((x, min(x + w, x1 + .2), z[i], z[i + 1], r.uniform(-.016, .010))); x += w
    return B
def rock(s): s.mat('stone', (.285, .272, .255), rough=.92, spec=.12, tex=np.clip(.78 + .62 * (noise(1024, 9, 401, 3, 3, .7) - .5) - .5 * np.clip(noise(1024, 6, 402) - .62, 0, 1), .1, 1.1), bump=noise(1024, 9, 403, 5, 5, .72), bs=.035, uv=1.1); s.mat('mortar', (.105, .098, .09), rough=.95, bump=noise(1024, 8, 405, 20, 20, .7), bs=.01); s.mat('iron', (.05, .05, .052), rough=.45, metal=.6); s.mat('red', (.9, .1, .06), emit=(20., 1.5, .8)); s.mat('bulb', (.9, .5, .2), emit=(15., 7.6, 2.9))
def block(s, b, y, k='stone', d=.2):   # its edges knocked off and its corners cut, no two the same
    x0, x1, z0, z1, o = b; r = rnd(int(abs(x0 * 991 + z0 * 7919)) % 99991); g = .0055; c = lambda: r.uniform(.006, .022); P = sg.Polygon([(x0 + g + c() * .6, z0 + g), (x1 - g - c() * .6, z0 + g), (x1 - g, z0 + g + c()), (x1 - g, z1 - g - c()), (x1 - g - c(), z1 - g), (x0 + g + c(), z1 - g), (x0 + g, z1 - g - c()), (x0 + g, z0 + g + c())]); s.plate(k, P, y + o, y + d, min(.016, (x1 - x0) * .2, (z1 - z0) * .2))
WALL = stones(7); DOOR = [b for b in WALL if -.36 < (b[0] + b[1]) / 2 < .33 and -.62 < (b[2] + b[3]) / 2 < .44]
def castle(s, k=1.): s.lamp((-.5, -1.2, .95), (0, 0, -.05), .7, .5, (6.6 * k, 5.0 * k, 3.5 * k)); s.lamp((.75, -1.1, -.2), (0, 0, 0), .4, .8, (1.5 * k, .55 * k, .38 * k)); s.lamp((0, -1.2, -.6), (0, 0, .1), 1.2, .2, (.8 * k, .62 * k, .5 * k))
@place
def stone(out, q):
    s = Set(); rock(s); [block(s, b, 0) for b in WALL if b not in DOOR]; g = so.unary_union([sg.box(b[0], b[2], b[1], b[3]) for b in DOOR]); s.plate('mortar', sg.box(-.7, -.7, .7, .7).difference(g.buffer(-.002)), .016, .2, 0); castle(s); im, a = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 1.25, 1.25), *((640,) * 2 if q else (1024,) * 2), 40 if q else 200, alpha=True); save(f'{out}/stone.webp', film(im / np.maximum(a, .02)[..., None], 1.0, .04) * (a > .01)[..., None], a, 84)
@place
def sleaf(out, q):
    s = Set(); rock(s); [block(s, b, 0) for b in DOOR]; g = so.unary_union([sg.box(b[0], b[2], b[1], b[3]) for b in DOOR]).buffer(-.003); s.plate('mortar', g, .016, .2, 0); castle(s); im, a = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 1.25, 1.25), *((640,) * 2 if q else (1024,) * 2), 40 if q else 200, alpha=True); save(f'{out}/sleaf.webp', film(im / np.maximum(a, .02)[..., None], 1.0, .04) * (a > .01)[..., None], a, 84)
@place
def way1(out, q):   # a stone passage: courses along the walls, slabs underfoot, beams, a caged lamp or two on a cable
    s = Set(); L = 1.7; rock(s); s.mat('slab', (.20, .19, .18), rough=.6, spec=.3, tex=np.clip(.8 + .5 * (noise(1024, 8, 411) - .5), .1, 1.1), bump=noise(1024, 8, 412), bs=.02, uv=1.2); s.mat('wood', (.105, .068, .042), rough=.8, tex=np.clip(.7 + .7 * (noise(1024, 8, 413, 1, 14) - .5), .1, 1.2), bump=noise(1024, 8, 414, 1, 20), bs=.012, uv=.9); s.mat('end', (.05, .05, .05)); s.box('mortar', -.8, -W2, -.1, L + .1, -.7, .7, 0); s.box('mortar', W2, .8, -.1, L + .1, -.7, .7, 0); s.box('mortar', -.7, .7, -.1, L + .1, W2, .75, 0); s.box('mortar', -.7, .7, -.1, L + .1, -.75, -W2, 0)
    for g in GG:
        M = rot(-90 * g, 'z'); r = rnd(420 + g)
        for b in stones(430 + g, -1.0, 1.0): q0 = (b[0], b[1], b[2], b[3], b[4]); s2 = q0; block(s, s2, 0) if 0 else None; n = len(s.m['stone']); block(s, q0, 0, d=.1); s.m['stone'][n:] = [(np.c_[g * (W2 - .016) + g * V[:, 1], L / 2 + V[:, 0], V[:, 2]], f) for V, f in s.m['stone'][n:]]
        s.pipe('iron', (g * (W2 - .05), 0, .405), (g * (W2 - .05), L, .405), .007)
        for y in (.45, 1.25): s.box('iron', *sx(g, W2 - .075, W2 - .01), y - .032, y + .032, .33, .345, .003); s.pipe('bulb', (g * (W2 - .046), y, .24), (g * (W2 - .046), y, .325), .020); [s.pipe('iron', (g * (W2 - .046) + .028 * math.cos(t), y + .028 * math.sin(t), .22), (g * (W2 - .046) + .028 * math.cos(t), y + .028 * math.sin(t), .335), .0026) for t in np.arange(6) * 1.047]; s.ring('iron', .028, .003, 40, 10, rot(90, 'x'), (g * (W2 - .046), y, .28))
    for i, (a, b) in enumerate(zip(np.linspace(0, L, 5), np.linspace(0, L, 5)[1:])): e = (-.70, -.22, .26, .70) if i % 2 else (-.70, -.40, .06, .70); [s.box('slab', x + .004, X - .004, a + .004, b - .004, -.70, -W2 + .006, .008) for x, X in zip(e, e[1:])]
    [s.box('wood', -W2, W2, y - .055, y + .055, W2 - .11, W2, .010) for y in (.12, .85, 1.58)]; [s.box('wood', x - .1035, x + .1035, 0, L, W2 - .012, W2 + .02, .003) for x in np.linspace(-.52, .52, 6)]
    s.lamp((0, .02, .1), (0, 1, .1), 1., 1., (.9, .75, .6)); three(s, out, 'way1', L, q, 2.7, (1.02, 1, .97))
# ---- the bank vault
def bank(s): steel(s, 'brass', (.50, .385, .20), 441, .34, .75, amt=.6); steel(s, 'brassd', (.30, .235, .125), 443, .42, .7, amt=.7); s.mat('gap', (.010, .010, .008), rough=.9); steel(s, 'frame', (.115, .125, .12), 445, .36, .6); steel(s, 'bar', (.52, .54, .53), 447, .22, .95, amt=.25); s.mat('plate', (.72, .66, .5), rough=.35, metal=.6); s.mat('tile', (.10, .105, .098), rough=.16, spec=.55, tex=np.clip(.8 + .4 * (noise(1024, 8, 449) - .5), .1, 1.1), uv=1.2); s.mat('top', (.12, .125, .115), rough=.7); s.mat('tube', (1, .95, .8), emit=(15., 13.6, 10.2)); s.mat('blk', (.02, .02, .02), rough=.5)
def boxes(s, y0, y1, z0, z1, put, r):   # doors of deposit boxes, small at the top and bigger below; put: (across, up, out) to where it is
    z = z0
    while z < z1 - .01:
        h = .15 if z < -.36 else (.098 if z < 0 else .062); h = min(h, z1 - z); n = max(1, int(round((y1 - y0) / (.30 if h > .12 else .20 if h > .08 else .15)))); w = (y1 - y0) / n
        for i in range(n):
            a = y0 + i * w; k = 'brass' if r.random() < .8 else 'brassd'; g = .0035; put(k, a + g, a + w - g, z + g, z + h - g, .012, .004); c = a + w / 2; m = z + h / 2; put('plate', c - .016, c + .016, m + h * .10, m + h * .10 + .013, .0135, .0008)
            for d in (-.012, .012): put('gap', c + d - .0035, c + d + .0035, m - h * .22, m - h * .22 + .008, .0132, 0)
            put('brassd', a + g + .003, a + g + .011, z + h * .22, z + h * .78, .015, .002)
        z += h
@place
def way2(out, q):
    s = Set(); L = 1.7; bank(s); passage(s, L, 'gap', 'tile', 'top')
    for g in GG:
        r = rnd(450 + g); P = lambda k, a, b, c, d, o, v: s.box(k, *sx(g, W2 - o, W2), a, b, c, d, v)
        for a, b in ((.04, .80), (.90, 1.66)): boxes(s, a, b, -.555, .52, P, r)
        for y in (.0, .85, 1.7): s.box('frame', *sx(g, W2 - .032, W2), y - .045, y + .045, -W2, W2, .006)
        s.box('frame', *sx(g, W2 - .026, W2), 0, L, -W2, -.56, .005); s.box('frame', *sx(g, W2 - .036, W2), 0, L, .525, W2, .006)
    for y in (0, .85, 1.7): s.box('frame', -W2, W2, y - .045, y + .045, W2 - .03, W2, .006)
    for y in (.425, 1.275): s.box('frame', -.24, .24, y - .05, y + .05, W2 - .026, W2, .004); s.box('tube', -.22, .22, y - .030, y + .030, W2 - .034, W2 - .025, .004)
    [s.box('gap', -W2, W2, y - .0018, y + .0018, -W2, -W2 + .001, 0) for y in np.arange(.2125, L, .425)]; [s.box('gap', x - .0018, x + .0018, 0, L, -W2, -W2 + .001, 0) for x in (-.4167, 0, .4167)]
    s.lamp((0, .02, 0), (0, 1, 0), 1.1, 1.1, (.6, .55, .44)); three(s, out, 'way2', L, q, 1.9, (1.0, 1.0, .93))
GX, G0, G1 = .40, -.60, .47
@place
def gwall(out, q):   # the wall the bars are in: more boxes, and a frame of steel round the way through
    s = Set(); bank(s); P = lambda k, a, b, c, d, o, v: s.box(k, a, b, -o, .02, c, d, v); hole = sg.box(-GX, -.63, GX, G1); s.plate('gap', sg.box(-W2, -W2, W2, W2).difference(hole), 0, .1, 0)
    for a, b in ((-W2, -.475), (.475, W2)): boxes(s, a, b, -.555, .52, P, rnd(460))
    s.plate('frame', sg.box(-.475, -W2, .475, G1 + .075).difference(hole), -.040, .1, .008); s.box('frame', -W2, W2, -.036, .1, G1 + .070, W2, .006); s.plate('bar', sg.box(-GX - .012, -.7, GX + .012, G1 + .012).difference(sg.box(-GX, -.7, GX, G1)), -.046, .1, .002)
    for g in GG: [s.bolt('bar', g * .438, -.040, z, .009) for z in np.arange(-.52, .5, .13)]
    [s.bolt('bar', x, -.040, G1 + .040, .009) for x in np.arange(-.39, .4, .13)]; s.lamp((-.3, -1.4, .95), (0, 0, 0), 1., .5, (6.6, 6.2, 5.2)); s.lamp((.8, -1.2, -.1), (0, 0, 0), .4, 1., (1.8, 1.7, 1.4)); im, a = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 1.25, 1.25), *((640,) * 2 if q else (1024,) * 2), 40 if q else 200, alpha=True); save(f'{out}/gwall.webp', film(im / np.maximum(a, .02)[..., None], .92, .04, (1, 1, .95)) * (a > .01)[..., None], a, 84)
@place
def gate(out, q):   # round bars in a flat frame, three straps across them, the lock in its box
    s = Set(); bank(s); x0, x1, z0, z1 = -GX - .02, GX + .02, G0, G1 + .02; s.plate('bar', sg.box(x0, z0, x1, z1).difference(sg.box(x0 + .045, z0 + .045, x1 - .045, z1 - .045)), -.02, .02, .005); n = 11
    for i in range(1, n): x = x0 + .045 + (x1 - x0 - .09) * i / n; s.pipe('bar', (x, 0, z0 + .03), (x, 0, z1 - .03), .0125)
    for z in (-.33, .16): s.plate('bar', sg.box(x0 + .02, z - .020, x1 - .02, z + .020), -.022, -.008, .003); [s.bolt('brass', x0 + .045 + (x1 - x0 - .09) * i / n, -.022, z, .007) for i in range(1, n)]
    s.box('frame', .175, x1 - .02, -.05, .03, -.165, .035, .010); s.box('brass', .20, .275, -.058, -.04, -.14, .01, .005); s.turn('bar', [(0, -.075), (.022, -.075), (.027, -.068), (.027, -.05)], 48, at=(.2375, 0, -.03)); s.box('gap', .2345, .2405, -.0765, -.07, -.045, -.018, 0); s.box('brass', .30, .362, -.066, -.05, -.085, -.045, .006); s.pipe('bar', (.331, -.085, -.12), (.331, -.085, .0), .009); [s.pipe('bar', (.331, -.085, z), (.331, -.05, z), .007) for z in (-.11, -.01)]
    s.lamp((-.3, -1.4, .95), (0, 0, 0), 1., .5, (6.6, 6.2, 5.2)); s.lamp((.8, -1.2, -.1), (0, 0, 0), .4, 1., (1.8, 1.7, 1.4)); s.lamp((-.9, -.9, 0), (0, 0, 0), .15, 1.1, (3., 2.9, 2.5)); door(s, out, 'gate', q, 1.0, (-.45, .45, -.62, .51), 200)
# ---- the round corridor
def ring_(r=.575, f=-.50, n=20):   # a circle with a floor across it, from the foot of the left wall round
    a0 = math.acos(-f / r); A = np.linspace(a0, 2 * math.pi - a0, n + 1); P = [(-math.sin(a) * r, -math.cos(a) * r) for a in A]; return P + [P[0]]
TUBE = ring_(); TL = 2.0
def under(s): steel(s, 'rib', (.090, .098, .112), 471, .40, .55, amt=.45); steel(s, 'lou', (.060, .066, .076), 473, .46, .5, amt=.5); s.mat('gap', (.008, .008, .010), rough=.9); steel(s, 'lip', (.32, .34, .37), 475, .28, .9); steel(s, 'floor', (.105, .11, .12), 477, .26, .6, amt=.4); s.mat('pane', (1, .1, .06), emit=(2.6, .030, .022)); s.mat('strip', (1, .1, .06), emit=(6., .06, .045)); s.mat('lamp', (1, .95, .85), emit=(9., 8.6, 7.8)); s.mat('blk', (.018, .018, .02), rough=.5)
def arc(r0, r1, a, b, n=80): t = np.radians(np.linspace(a, b, n)); o = [(math.sin(x) * r1, math.cos(x) * r1) for x in t]; i = [(math.sin(x) * r0, math.cos(x) * r0) for x in t[::-1]]; return sg.Polygon(o + i)   # degrees from the top, clockwise
@place
def tube(out, q):
    s = Set(); under(s); R = .575; s.plate('gap', arc(R + .02, R + .06, -179, 179, 200), -.1, TL + .1, 0); Y = np.arange(0, TL + .01, .5); s.box('floor', -.40, .40, -.1, TL + .1, -.6, -.5, 0)
    for y in Y: s.plate('rib', arc(R - .040, R + .03, -150, 150, 160), y - .050, y + .050, .006); s.plate('lip', arc(R - .046, R - .034, -138, 138, 160), y - .012, y + .012, .002); [s.box('blk', -.022, .022, y - .056, y + .056, R - .045, R, .004, rot(a)) for a in (-118, -84, -50, 50, 84, 118)]
    for g in GG:
        for i, a in enumerate(np.arange(62, 142, 4.4)): lo, hi = (a, a + 3.4); s.plate('lou', arc(R - .014, R + .02, *(sorted((g * lo, g * hi)))), 0, TL, .004)
        s.plate('pane', arc(R - .004, R + .02, *sorted((g * 36, g * 57))), 0, TL, 0); [s.plate('rib', arc(R - .018, R + .02, *sorted((g * (u - .9), g * (u + .9)))), 0, TL, .003) for u in (35.5, 46.5, 57.5)]
        for y in np.arange(0, TL, .125): s.plate('rib', arc(R - .014, R + .02, *sorted((g * 35, g * 58))), y - .006, y + .006, .002)
        s.plate('lou', arc(R - .010, R + .02, *sorted((g * 12, g * 34))), 0, TL, .004); s.box('rib', *sx(g, .235, .29), 0, TL, -.52, -.488, .004); s.box('strip', *sx(g, .222, .230), 0, TL, -.5, -.4985, 0)
    s.box('rib', -.115, .115, 0, TL, R - .075, R + .02, .006)
    for y in Y[:-1]: s.box('lamp', -.060, .060, y + .14, y + .36, R - .080, R - .074, .002)
    for y in np.arange(0, TL, .25): s.box('gap', -.4, .4, y - .0018, y + .0018, -.5, -.4988, 0)
    s.lamp((0, .02, -.05), (0, 1, 0), .7, .7, (.55, .40, .40)); s.lamp((0, TL - .02, -.05), (0, 0, 0), .7, .7, (.55, .40, .40)); unroll(s, out, 'tube', TUBE, TL, q, 1.15)
def badge(s, hot=1.):   # what the door's made of
    under(s); steel(s, 'disc', (.085, .090, .100), 481, .42, .55, amt=.5); steel(s, 'mark', (.36, .38, .41), 483, .30, .9, amt=.35); steel(s, 'bez', (.15, .16, .175), 485, .34, .7, amt=.5); s.mat('glow', (1, .08, .04), emit=(6. * hot, .06 * hot, .045 * hot))
HR = .440
@place
def hwall(out, q):   # the end of the corridor: a ring of ribs down to a round hole
    s = Set(); badge(s); C = disc; s.plate('disc', sg.box(-W2, -W2, W2, W2).difference(C(HR)), 0, .2, 0); s.turn('rib', [(HR, .2), (HR, -.030), (HR + .008, -.040), (HR + .040, -.040), (HR + .052, -.012), (HR + .09, -.012), (.575, -.03), (.60, -.03), (.60, .1)], 220); s.ring('strip', HR + .062, .006, 200, 12, at=(0, -.010, 0)); [s.bolt('lip', math.sin(a) * (HR + .024), -.040, math.cos(a) * (HR + .024), .010) for a in np.arange(24) * math.pi / 12]
    for i in range(12): a = i * 30 + 15; s.box('bez', -.026, .026, -.050, 0, HR + .012, .565, .006, rot(a))
    s.lamp((-.3, -1.3, .8), (0, 0, 0), .8, .5, (6.2, 5.4, 5.2)); s.lamp((.7, -1.0, -.3), (0, 0, 0), .4, .8, (2.6, .5, .4)); s.lamp((-.7, -1.0, -.3), (0, 0, 0), .4, .8, (2.6, .5, .4)); im, a = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 1.25, 1.25), *((640,) * 2 if q else (1024,) * 2), 40 if q else 200, alpha=True); save(f'{out}/hwall.webp', film(im / np.maximum(a, .02)[..., None], 1.05, .06) * (a > .01)[..., None], a, 84)
@place
def hleaf(out, q):   # the mark, standing off its disc, red behind it
    s = Set(); badge(s); m = mark(.350); C = disc; s.plate('disc', C(HR + .02).difference(m.buffer(.010)), 0, .1, .003); s.plate('glow', m.buffer(.012), .014, .02, 0); s.plate('mark', m, -.040, -.004, .0045); [s.plate('blk', sg.box(-.0016, -.5, .0016, .5).intersection(disc(.375)).difference(m.buffer(.012)), -.0008, .01, 0)]
    s.turn('bez', [(.372, .01), (.376, -.020), (.384, -.026), (.424, -.026), (.432, -.018), (HR + .02, -.018), (HR + .02, .1)], 220)
    for a in np.arange(0, 360, 10): s.box('blk', -.0045, .0045, -.0275, -.02, .392, .416, .001, rot(a + 5))
    s.lamp((-.35, -1.3, .85), (0, 0, 0), .8, .5, (7.0, 6.4, 6.2)); s.lamp((.8, -1.0, -.1), (0, 0, 0), .3, .9, (2.2, .7, .6)); s.lamp((0, -1.2, -.7), (0, 0, 0), 1., .2, (1.2, .5, .45)); im, a = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 1.25, 1.25), *((640,) * 2 if q else (1024,) * 2), 40 if q else 200, alpha=True); save(f'{out}/hleaf.webp', film(im / np.maximum(a, .02)[..., None], 1.05, .07) * (a > .01)[..., None], a, 84)

# ---- his hall. The table is where S.H.I.E.L.D.'s is, 2.2 nearer
HY = R_(); HY.O = -2.2; HY.E = dict(room0=(0, 4.75, 0), room1=(0, 6.26, .10), room2=(0, 7.05, -.015)); HY.PT = -.285; Z, IN, AR, AC = 9.3, 5.4, 2.05, -.25   # the arch: its size and how high its middle is
def poster(w, h, seed):   # a wall screen, red
    n = 900; H = int(n * h / w); a = Image.new('L', (n, H), 0); d = ImageDraw.Draw(a); r = rnd(seed); f = lambda q: ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf', q); im = np.zeros((H, n, 3), np.float32); c = np.array((1., .022, .016))
    for x in range(0, n, 60): d.line([(x, 0), (x, H)], fill=22)
    for y in range(0, H, 60): d.line([(0, y), (n, y)], fill=22)
    m = mark(H * .30); q = Image.new('L', (n, H), 0); D = ImageDraw.Draw(q)
    for p in getattr(m, 'geoms', [m]): D.polygon([(n * .27 + x, H * .5 - y) for x, y in p.exterior.coords], fill=220); [D.polygon([(n * .27 + x, H * .5 - y) for x, y in i.coords], fill=0) for i in p.interiors]
    for i in range(15): y = H * .14 + i * H * .05; d.rectangle([n * .56, y, n * .56 + int(r.integers(60, 340)), y + H * .018], fill=int(r.integers(80, 220)))
    return im + ((np.array(a, np.float32) + np.array(q, np.float32)) / 255.)[..., None] * c
def hall(s):
    PT = HY.PT; PL = 7.05; steel(s, 'rib', (.165, .165, .170), 501, .46, .5, amt=.4); steel(s, 'slat', (.100, .102, .110), 503, .5, .45, amt=.4); s.mat('gap', (.006, .006, .007), rough=.9); steel(s, 'wall', (.185, .182, .180), 505, .6, .25, amt=.4, uv=1.4); s.mat('floor', (.115, .115, .118), rough=.30, spec=.5, tex=np.clip(.78 + .5 * (noise(1024, 9, 507) - .5) - .3 * np.clip(noise(1024, 6, 508) - .6, 0, 1), .1, 1.1), uv=1.6); steel(s, 'iron', (.075, .078, .085), 509, .36, .6); steel(s, 'lip', (.42, .43, .45), 511, .28, .9, amt=.3); s.mat('blk', (.018, .018, .02), rough=.4); s.mat('hide', (.022, .018, .018), rough=.42, spec=.5); s.mat('bowl', (1, .8, .5), emit=(9.5, 6.4, 3.2)); s.mat('red', (1, .05, .03), emit=(8., .08, .06)); s.mat('halo', (1, .05, .03), emit=(6.4, .055, .04)); steel(s, 'mark', (.30, .31, .33), 513, .3, .9, amt=.3); s.mat('letters', (.8, .5, .46), rough=.3, metal=.3, emit=(2.6, .07, .055)); s.mat('sky', (.7, .8, .9), emit=(.88, 1.10, 1.42)); s.mat('snow', (.6, .7, .8), emit=(.56, .72, .96)); s.mat('far', (.4, .5, .6), emit=(.24, .33, .47)); s.mat('near', (.2, .3, .4), emit=(.065, .095, .15)); s.mat('top', (.010, .010, .012), rough=.07, spec=.6); s.mat('chrome', (.42, .43, .45), rough=.2, metal=1.)
    s.b['top0'] = s.b['top']; del s.b['top0']
    up = lambda g: shift(g, 0, AC); F0 = F; s.box('floor', -3, 3, IN - .4, Z + .3, F - .1, F, 0); W0 = math.degrees(math.acos(max(-1, min(1, (F - AC) / AR))))
    # rib after rib, and slats between them
    s.plate('gap', up(arc(AR + .05, AR + .12, -W0 - 3, W0 + 3, 160)), IN - .4, Z + .3, 0)
    for y in (IN, IN + .78, IN + 1.56, IN + 2.34, IN + 3.12, Z - .02): s.plate('rib', up(arc(AR - .10, AR + .10, -W0, W0, 180)), y - .075, y + .075, .012); s.plate('iron', up(arc(AR - .125, AR - .09, -W0, W0, 180)), y - .028, y + .028, .005); [s.box('iron', -.05, .05, y - .085, y + .085, AR - .12, AR - .02, .006, rot(a), (0, 0, AC)) for a in (-84, -56, -28, 0, 28, 56, 84)]
    for a in np.arange(-W0 + 1, W0 - 1, 2.55): s.plate('slat', up(arc(AR - .012, AR + .055, a, a + 2.02, 6)), IN - .3, Z + .1, .005)
    for a in (-42, 42): s.plate('iron', up(arc(AR - .05, AR + .05, a - 1.1, a + 1.1, 6)), IN - .3, Z, .006); s.plate('red', up(arc(AR - .056, AR - .05, a - .30, a + .30, 4)), IN - .3, Z, 0)
    # a step up at the end, and over it the window: three tall lights and their panes, the mountains
    s.box('floor', -2.2, 2.2, 8.35, Z + .3, F - .02, F + .09, .008); s.box('floor', -2.2, 2.2, 8.20, 8.36, F - .02, F + .045, .008); wz0, wR, wc = -.26, 1.24, .22; win = disc(wR).intersection(sg.box(-2, wz0 - wc, 2, 3)); win = shift(win, 0, wc); s.plate('wall', up(disc(AR + .05)).difference(win), Z, Z + .22, .006)
    L3 = [sg.box(-1.30, wz0, -.44, 2), sg.box(-.395, wz0, .395, 2), sg.box(.44, wz0, 1.30, 2)]; fr = win.buffer(.05).difference(so.unary_union([win.buffer(-.035).intersection(b) for b in L3])); s.plate('iron', fr, Z + .02, Z + .12, .008); s.box('wall', -1.36, 1.36, Z - .07, Z + .1, wz0 - .06, wz0 + .005, .010)
    for x in [-1.085, -.87, -.655, -.198, 0, .198, .655, .87, 1.085]: s.plate('iron', sg.box(x - .006, wz0, x + .006, 2).intersection(win), Z + .05, Z + .075, .001)
    for z in np.arange(wz0 + .205, 1.4, .205): s.plate('iron', sg.box(-1.4, z - .006, 1.4, z + .006).intersection(win), Z + .05, Z + .075, .001)
    s.box('sky', -4, 4, Z + 2.2, Z + 2.21, -2, 4, 0); r = rnd(9); ridge = lambda n, h, rough, seed: (lambda x, y: sg.Polygon([(-4, -2), *zip(x, y), (4, -2)]))(np.linspace(-4, 4, n), h + rough * (noise(256, 7, seed, .6, 1, .62)[7][np.linspace(0, 255, n).astype(int)] - .5)); s.plate('snow', ridge(240, .42, 1.15, 521), Z + 1.9, Z + 1.95, 0); s.plate('far', ridge(240, .10, 1.0, 523), Z + 1.6, Z + 1.65, 0); s.plate('near', ridge(240, -.28, .7, 525), Z + 1.2, Z + 1.25, 0)
    # the mark, hung in front of it, red behind; and what they say, round it
    R, CZ = .66, .58; at = lambda g: shift(g, 0, CZ); s.turn('iron', [(R * .775, .02), (R * .775, -.02), (R * .99, -.02), (R * 1.0, -.045), (R * 1.055, -.045), (R * 1.075, -.02), (R * 1.075, .03)], 220, at=(0, Z - .10, CZ)); s.plate('blk', at(disc(R)), Z - .085, Z - .06, 0); s.ring('lip', R * .775, .009, 220, at=(0, Z - .125, CZ)); s.ring('lip', R * .99, .008, 220, at=(0, Z - .13, CZ))
    s.plate('letters', at(so.unary_union([around('CUT OFF ONE HEAD, TWO MORE SHALL TAKE ITS PLACE', 0, R * .868, R * .073, True, MONB, .09), around('HAIL HYDRA', math.pi, R * .868, R * .073, False, MONB, .16)])), Z - .134, Z - .12, .0008); m = mark(R * .70); s.plate('halo', at(m.buffer(.010)), Z - .098, Z - .094, 0); s.plate('mark', at(m), Z - .155, Z - .115, .010); [s.box('iron', *sx(g, .30, .34), Z - .09, Z + .03, .98, 1.5, .004) for g in GG]
    # bowl lamps down the sides, and red screens under them
    for y in (6.55, 8.12):
        for g in GG: x = g * (AR * .985 - .10); s.turn('bowl', [(0, -.075), (.05, -.066), (.085, -.035), (.098, 0)], 48, rot(-90, 'x') if 0 else np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), (x - g * .10, y, .36)); s.turn('iron', [(.090, .010), (.104, .006), (.104, -.008), (.090, -.012)], 48, np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), (x - g * .10, y, .36)); s.box('iron', *sx(g, abs(x) - .02, abs(x) + .10), y - .02, y + .02, .33, .41, .004)
    s.wall = []
    for y in (6.95, 7.75):
        for g in GG: s.box('iron', *sx(g, 1.62, 1.84), y - .34, y + .34, F, -.34, .010); s.box('iron', *sx(g, 1.70, 1.78), y - .33, y + .33, -.30, .16, .010); s.box('lip', *sx(g, 1.60, 1.64), y - .335, y + .335, -.345, -.330, .003); [s.box('blk', *sx(g, 1.6165, 1.63), a - .10, a + .10, b - .045, b + .045, .003) for a in (y - .17, y + .17) for b in (-.54, -.42)]; card(s, f'p{y}{g}', poster(.62, .42, int(y * 10) + g) * 1.5 + np.array((.022, .001, .001)), lambda u, v, y=y, g=g: (g * 1.698, y + g * (u - .5) * -.62, -.07 + (v - .5) * .42))
    # the table: riveted plate on trestles, a sheet of black glass let into it, and a map under that
    x0, x1, y0, y1 = -.72, .72, 6.68, 7.42; fl = lambda k, g, a, b, v=.003: flat(s, k, g, a, b, v); T = rr(x0, y0, x1, y1, .03); I_ = rr(x0 + .06, y0 + .06, x1 - .06, y1 - .06, .012); fl('iron', T.difference(I_), PT - .05, PT + .002, .005); fl('top', I_.buffer(.001), PT - .05, PT, 0); fl('iron', T.buffer(-.02), PT - .075, PT - .05, .003)
    for x in np.arange(x0 + .03, x1, .069): [s.turn('lip', [(0, -.005), (.005, -.004), (.0075, 0)], 14, np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]) @ np.diag([1, -1, 1]), (x, y, PT + .002)) for y in (y0 + .03, y1 - .03)]
    for y in np.arange(y0 + .099, y1 - .06, .0676): [s.turn('lip', [(0, -.005), (.005, -.004), (.0075, 0)], 14, np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]) @ np.diag([1, -1, 1]), (x, y, PT + .002)) for x in (x0 + .03, x1 - .03)]
    M = land(1.28); M = poly(shift(M, 0, 7.05 - .03).intersection(I_.buffer(-.012))); s.mat('coast', (1, .1, .05), emit=(2.0, .024, .018)); s.mat('ground', (.3, .03, .02), emit=(.12, .002, .002)); s.mat('grid', (.3, .03, .02), emit=(.17, .003, .002)); fl('ground', M, PT, PT + .0004, 0); fl('coast', M.buffer(.0011).difference(M.buffer(-.0011)), PT, PT + .0007, 0); G = [sg.box(x - .0005, y0 + .066, x + .0005, y1 - .066) for x in np.arange(-.64, .65, .08)] + [sg.box(x0 + .066, y - .0005, x1 - .066, y + .0005) for y in np.arange(6.75, 7.36, .08)]; fl('grid', so.unary_union(G), PT, PT + .0005, 0)
    for lon, lat in ((10, 47), (30, 50), (21, 44), (105, 60), (-77, 39), (-74, 41), (-45, -15), (127, 37), (10, 63)): p = sg.Point(lon / 360 * 1.28, 7.02 + (lat - 16) / 360 * 1.28); fl('red', p.buffer(.0055), PT, PT + .001, 0); fl('red', p.buffer(.0125).difference(p.buffer(.0112)), PT, PT + .001, 0)
    for g in GG:
        for y in (y0 + .10, y1 - .10): s.box('iron', *sx(g, .50, .56), y - .03, y + .03, F, PT - .07, .005)
        s.box('iron', *sx(g, .505, .555), y0 + .1, y1 - .1, F + .05, F + .08, .004); s.pipe('iron', (g * .53, y0 + .10, F + .07), (g * .53, y1 - .10, PT - .08), .011); s.pipe('iron', (g * .53, y1 - .10, F + .07), (g * .53, y0 + .10, PT - .08), .011)
    s.box('iron', -.53, .53, y0 + .085, y0 + .115, F + .05, F + .08, .004); s.box('iron', -.60, .60, y0 + .05, y0 + .08, PT - .14, PT - .075, .005)
    # chairs: tall backs, squared, studded; the one at the head of the table is taller
    for x, y, a, h in ((-1.0, 6.86, 90, .52), (-1.0, 7.24, 90, .52), (1.0, 6.86, -90, .52), (1.0, 7.24, -90, .52), (0, 7.78, 0, .575)):
        Q = rot(a, 'z'); o = (x, y, F); B = lambda k, *b, v=.008: s.box(k, *b, v, Q, o); [B('iron', *sx(g, .10, .125), u - .0125, u + .0125, 0, .20, v=.003) for g in GG for u in (-.10, .10)]; B('iron', -.125, .125, -.115, .115, .185, .205, v=.004); B('hide', -.11, .11, -.105, .09, .205, .235, v=.014); B('iron', -.125, .125, .088, .118, .20, h, v=.006); B('hide', -.10, .10, .070, .09, .25, h - .03, v=.012); [B('iron', *sx(g, .108, .128), -.09, .10, .325, .345, v=.004) for g in GG]; [B('iron', *sx(g, .11, .126), -.085, -.065, .2, .33, v=.003) for g in GG]
        if h > .55: s.plate('mark', shift(mark(.055), 0, h - .11), .062, .071, .002, Q, o)
    s.lamp((0, IN - .2, .9), (0, 7.4, -.1), 2.4, .7, (1.5, 1.25, 1.2)); s.mat('over', (1, .95, .9), emit=(4.6, 4.2, 4.0)); s.box('over', -.42, .42, 6.81, 7.29, 1.555, 1.566, 0); s.spot((.25, Z + 1.1, 1.9), (0, 7.6, -.7), (26., 31., 38.), 44); [s.spot((g * .9, 7.7, 1.35), (g * .15, Z - .1, CZ), (1.5, 1.35, 1.35), 36) for g in GG]
    s.box('iron', -.45, .45, 6.78, 7.32, 1.565, 1.60, .006); [s.pipe('iron', (g * .4, 7.05, 1.6), (g * .4, 7.05, 1.85), .012) for g in GG]
HY.over = lambda s: s.b.__setitem__('top', {'type': 'twosided', 'bsdf': {'type': 'principled', 'base_color': {'type': 'rgb', 'value': [.014, .012, .013]}, 'roughness': .46, 'specular': .3}})
SETS['under'] = lambda out, q: rooms.under(out, q, HY, hall, -1.3, 7.3, 2.6, 1.3, 1.25, bloom=.16)
for n_ in ('room0', 'room1', 'room2'): SETS[n_] = lambda out, q, n=n_: look(out, q, n, HY, hall, 1.25, bloom=.16)
def art_hydra(s, x):   # a file of theirs: black, the mark in red
    y = -.0002; at = lambda g, z=.018: shift(g, x, z); s.plate('red', at(mark(.040)), y, 0, 0); s.plate('red', at(disc(.0475, 200).difference(disc(.0462, 200))), y, 0, 0); s.plate('red', shift(line('HYDRA', .0098, MONB, .30), x, -.044), y, 0, 0); s.plate('wink', shift(line('PROJECT INSIGHT', .0034, MONT, .30), x, -.0560), y, 0, 0); s.plate('wink', so.unary_union([sg.box(x - .045, z, x + .045, z + .0004) for z in (-.066, -.0725)]), y, 0, 0)
FILES['hydra'] = dict(c=(.042, .042, .046), cloth=(.23, .014, .014), ink=(.62, .60, .57), head='HYDRA', sub='PROJECT INSIGHT', art=art_hydra, mark=mark, k=1.25)
_fm = rooms.f_mats
def f_mats(s, c, cloth, inkc=(.05, .055, .06)):
    _fm(s, c, cloth, inkc)
    if c == FILES['hydra']['c']: s.mat('red', (.60, .022, .018), rough=.6, spec=.3); s.mat('wink', (.10, .10, .11) if getattr(s, 'in_', 0) else (.52, .49, .46), rough=.8)
rooms.f_mats = f_mats
for n_ in ('cover', 'inside', 'back', 'sheet'): SETS[n_] = lambda out, q, n=n_: getattr(rooms, n)(out, q, 'hydra')
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); q = 'q' in sys.argv[2:]
    for n in sys.argv[2:]:
        if n != 'q': t0 = time.time(); SETS[n](out, q); print(n, round(time.time() - t0, 1), 's', flush=True)
