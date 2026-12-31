# The doors behind the bar code, each from the film or show it's in: python3 doors.py OUT [q] name...
#   oxe     the O.X.E. vault (Thunderbolts*): a rusted steel slab in three plates between two ladders of light
#   way1    the passage to it: blue-green panels, ribs of light. way2 to the Fridge's door: pale walls, a lamp every few steps, a floor that shines. way3 to Odin's: rough plaster with curves cut in it
#   lattice the wall at the end of Odin's Vault (Thor), with the light behind it. chamber, plinth: the Vault, and what the Casket stood on
#   paper   the sheet he draws on (Deadpool): tan, crumpled, held up with tape
#   fridge  the Fridge's round door (Agents of S.H.I.E.L.D.): the big wheel with its three arms, the little one, the crane hinge down the left
import sys, time; from kit3d import *
HERE = os.path.dirname(os.path.abspath(__file__)); W2 = .625   # half the passage's width
SETS = {}; place = lambda f: SETS.setdefault(f.__name__, f)

@place
def oxe(out, q):
    s = Set(); n1 = noise(1024, 8, 3); n2 = noise(1024, 6, 9, .35, 3); sc = noise(1024, 9, 5, 4, .2)
    rust = np.clip(.52 + .5 * (n1 - .5) + .42 * (n2 - .5), .1, 1); r_ = np.clip(.42 + .5 * n1, .2, .9)
    s.mat('slab', (.60, .40, .27), tex=rust, rtex=r_, metal=.55, spec=.5, bump=n1 * .6 + sc * .4, bs=.012, uv=1.25)
    s.mat('teal', (.10, .19, .215), rough=.42, metal=.35, tex=np.clip(.75 + .5 * (n1 - .5), 0, 1.2), bump=n2, bs=.004); s.mat('dark', (.045, .055, .06), rough=.5, metal=.5); s.mat('steel', (.30, .32, .33), rough=.34, metal=.9, tex=np.clip(.8 + .5 * (sc - .5), 0, 1.2)); s.mat('led', (.9, .9, .9), emit=(13., 11.4, 9.4)); s.mat('hole', (.01, .01, .01))
    o = .40; F = 0.   # half the opening; the wall's face
    # the wall round it: long panels with a gap between, a deep lintel, a step under the door
    for a, b in ((-W2, -o - .125), (o + .125, W2)):
        for z0, z1 in ((-W2, -.31), (-.302, .10), (.108, W2)): s.box('teal', a + .003, b - .003, F, .3, z0 + .003, z1 - .003, .008)
    s.box('teal', -W2, W2, F, .3, o + .05, W2, .010); s.box('teal', -W2, W2, F - .02, .3, -W2, -o - .045, .008)
    for x in np.linspace(-.55, .55, 12): s.bolt('steel', x, F, o + .085, .006); s.bolt('steel', x, F - .02, -o - .085, .006)
    # the two ladders of light: a channel each side, rungs, a strip down the inner edge
    for g in (-1, 1):
        x0, x1 = sorted((g * (o + .012), g * (o + .118))); s.box('dark', x0, x1, F + .05, .3, -W2, W2, .003); s.box('steel', x0, x0 + .012, F - .012, .1, -o - .045, o + .05, .003); s.box('steel', x1 - .012, x1, F - .012, .1, -o - .045, o + .05, .003)
        for z in np.arange(-o, o + .04, .088): s.box('steel', x0 + .010, x1 - .010, F, F + .05, z, z + .016, .003); [s.bolt('steel', x, F, z + .008, .0036) for x in (x0 + .026, x1 - .026)]
        a, b = sorted((g * (o + .020), g * (o + .034))); s.box('led', a, b, F + .012, F + .02, -o - .03, o + .035, 0)
        a, b = sorted((g * (o + .094), g * (o + .100))); s.box('led', a, b, F + .02, F + .026, -o - .03, o + .035, 0)
    # the slab: three plates, seams between them, a lip along the foot
    y = .075
    for z0, z1 in ((-o - .02, -.150), (-.142, .135), (.143, o + .06)): s.box('slab', -o - .02, o + .02, y, y + .1, z0, z1, .007)
    s.box('dark', -o, o, y + .02, y + .06, -o, o, 0); s.box('steel', -o, o, y - .012, y + .02, -o - .02, -o + .018, .004)
    for x in (-.30, 0, .30): s.box('slab', x - .055, x + .055, y - .010, y + .02, -o + .018, -o + .060, .006); [s.bolt('steel', x + d, y - .010, -o + .039, .005) for d in (-.036, .036)]
    s.lamp((0, -1.5, .75), (0, .1, -.1), 1.1, .5, (2.6, 2.7, 2.6)); s.lamp((0, -.9, -.60), (0, 0, .1), 1.2, .2, (.5, .7, .75)); s.lamp((-.9, -1.2, .1), (0, .1, 0), .5, 1., (.35, .55, .62))
    n = 640 if q else 1024; im = s.shoot(('flat', (0, -.7, 0), (0, 1, 0), 2 * W2, 2 * W2), n, n, 48 if q else 384); save(f'{out}/oxe.webp', film(im, 1.25))

@place
def fridge(out, q):
    s = Set(); n1 = noise(1024, 8, 13); n2 = noise(1024, 7, 19, 3, .3); blue = (.115, .135, .165)
    s.mat('wall', (.085, .098, .118), rough=.55, metal=.3, tex=np.clip(.78 + .5 * (n1 - .5), 0, 1.2), bump=n1, bs=.006); s.mat('door', blue, rough=.36, metal=.55, tex=np.clip(.85 + .32 * (n1 - .5) + .2 * (n2 - .5), 0, 1.2), bump=n2, bs=.003); s.mat('rim', (.34, .37, .41), rough=.30, metal=.85, tex=np.clip(.85 + .4 * (n2 - .5), 0, 1.2)); s.mat('seg', (.17, .19, .22), rough=.38, metal=.7); s.mat('bar', (.24, .26, .29), rough=.24, metal=.95); s.mat('hub', (.48, .50, .52), rough=.22, metal=1.); s.mat('blk', (.02, .022, .026), rough=.6)
    R = .46; C = lambda r: sg.Point(0, 0).buffer(r, 128); rr = lambda x0, z0, x1, z1, r: sg.box(x0 + r, z0 + r, x1 - r, z1 - r).buffer(r, 16)
    # the wall: big plates with a seam at each side, the hole
    w = sg.box(-W2, -W2, W2, W2).difference(C(R + .004)); s.plate('wall', w.intersection(sg.box(-.575, -W2, .575, W2)), 0, .3, .004); s.plate('wall', w.intersection(sg.box(-W2, -W2, -.580, W2)), .006, .3, .004); s.plate('wall', w.intersection(sg.box(.580, -W2, W2, W2)), .006, .3, .004)
    for g in (-1, 1): [s.bolt('seg', g * .600, .006, z, .008) for z in np.linspace(-.56, .56, 9)]
    # the door: a pale rim, a ring of dark segments, the plate, and on it the works
    s.turn('rim', [(R - .040, -.030), (R - .034, -.036), (R - .006, -.036), (R, -.030), (R, .2)]); s.turn('seg', [(R - .100, -.020), (R - .040, -.020), (R - .040, 0)])
    for a in np.arange(0, 360, 22.5): s.box('blk', R - .100, R - .040, -.0215, -.01, -.0016, .0016, 0, M=rot(a))
    s.plate('door', C(R - .102), -.030, .1, .004)
    # a panel let into it behind the wheel, and the two brackets the bolts run in, top and bottom
    s.plate('seg', rr(-.115, -.125, .10, .245, .03), -.040, 0, .006); s.plate('blk', rr(-.045, .118, .045, .121, .001), -.0415, 0, 0); s.plate('blk', rr(-.045, .128, .045, .131, .001), -.0415, 0, 0)
    for g in (1, -1):
        s.plate('seg', rr(-.075, min(g * .245, g * .325), .075, max(g * .245, g * .325), .012), -.046, 0, .006); [s.bolt('hub', x, -.046, g * z, .007) for x in (-.058, .058) for z in (.262, .308)]
        s.pipe('bar', (0, -.070, g * .165), (0, -.070, g * .345), .030); s.pipe('seg', (0, -.070, g * .200), (0, -.070, g * .216), .0345); s.pipe('seg', (0, -.070, g * .300), (0, -.070, g * .316), .0345)
    s.turn('hub', [(0, -.066), (.013, -.066), (.017, -.060), (.017, -.03)], 40, at=(.155, 0, .115)); s.turn('seg', [(.017, -.045), (.027, -.045), (.030, -.040), (.030, -.02)], 48, at=(.155, 0, .115))
    # what it swings on: two forged knuckles bolted to the wall down its left side, a pin through each
    for z in (-.21, .21):
        s.plate('seg', rr(-.572, z - .075, -.470, z + .075, .010), -.016, .02, .006); s.pipe('bar', (-.492, -.040, z - .062), (-.492, -.040, z + .062), .022); [s.pipe('seg', (-.492, -.040, z + d), (-.492, -.040, z + d + .014), .0265) for d in (-.050, -.007, .036)]; [s.bolt('hub', -.550, -.016, z + d, .007) for d in (-.052, 0, .052)]
    # lights as the corridor has them: from above and to the right, a cold one from the left
    s.lamp((.35, -1.5, .9), (0, 0, 0), .9, .6, (5.4, 5.9, 6.8)); s.lamp((-1.0, -1.1, .2), (-.1, 0, 0), .35, 1.1, (1.0, 1.35, 1.9)); s.lamp((.2, -1.2, -.9), (0, 0, -.1), 1., .2, (.5, .62, .8))
    n = 640 if q else 1024; sp = 48 if q else 384
    # what moves on it is taken by itself (a wide pale sheet behind the camera for the metal to mirror), then the door without it
    L0 = list(s.L); s.lamp((0, -4, .4), (0, 0, 0), 5, 5, (.32, .38, .46))
    keep = {k: list(v) for k, v in s.m.items()}
    def only(f, name, w, at=(0, 0), hh=None):
        for k in s.m: s.m[k] = []
        f(); im, a = s.shoot(('flat', (at[0], -.6, at[1]), (at[0], 1, at[1]), w, w), int(n * w / (2 * W2) * 1.25), int(n * w / (2 * W2) * 1.25), sp, alpha=True); save(f'{out}/{name}.webp', film(im / np.maximum(a, .02)[..., None], 1.3) * (a > .01)[..., None], a)
    def wheel(R, r, sp_, hub):   # a hoop, three flat spokes, a cap with its bolts
        s.ring('bar', R, r, at=(0, -.105, 0))
        for i in range(3): s.box('bar', .008, R - r * .4, -.112, -.100, -.0105 * sp_, .0105 * sp_, .003, M=rot(90 + i * 120))
        s.turn('hub', [(0, -.124), (hub * .55, -.124), (hub * .8, -.120), (hub, -.110), (hub, -.06)], 48); [s.bolt('seg', math.cos(a) * hub * .6, -.123, math.sin(a) * hub * .6, hub * .13) for a in np.arange(6) * math.pi / 3 + .3]
    only(lambda: wheel(.098, .0092, 1.2, .026), 'wheel', .24); only(lambda: wheel(.052, .0062, .8, .015), 'wheel2', .14)
    def arm(): s.pipe('bar', (-.17, -.085, .0095), (.15, -.085, .0095), .0085); s.pipe('bar', (-.17, -.085, -.0095), (.15, -.085, -.0095), .0085); s.box('seg', -.18, -.128, -.098, -.068, -.021, .021, .005); s.pipe('hub', (.135, -.085, 0), (.185, -.085, 0), .0125); s.box('seg', .10, .14, -.099, -.070, -.021, .021, .005)
    only(arm, 'arm', .40)
    s.L = L0
    for k in s.m: s.m[k] = keep[k]
    im = s.shoot(('flat', (0, -.6, 0), (0, 1, 0), 2 * W2, 2 * W2), n, n, sp); save(f'{out}/fridge.webp', film(im, 1.3))

def passage(s, L, side, floor, ceil, ends='end'):   # a square way in, y from 0 to L
    s.mat('end', (.05, .05, .055), rough=.7); s.box(side, -W2 - .1, -W2, -.1, L + .1, -W2 - .1, W2 + .1, 0); s.box(side, W2, W2 + .1, -.1, L + .1, -W2 - .1, W2 + .1, 0); s.box(floor, -W2 - .1, W2 + .1, -.1, L + .1, -W2 - .1, -W2, 0); s.box(ceil, -W2 - .1, W2 + .1, -.1, L + .1, W2, W2 + .1, 0); s.box('end', -W2, W2, L, L + .05, -W2, W2, 0); s.box('end', -W2, W2, -.05, 0, -W2, W2, 0)
def three(s, out, name, L, q, ex, warm=(1, 1, 1), sp=128):   # its left wall, its floor and its ceiling, straight on
    h = 320 if q else 512; w = int(round(h * L / (2 * W2))); O = []
    for a, b in (((.02, L / 2, 0), (-1, L / 2, 0)), ((0, L / 2, .02), (0, L / 2, -1)), ((0, L / 2, -.02), (0, L / 2, 1))): O.append(film(s.shoot(('flat', a, b, L, 2 * W2) if abs(b[2]) < .5 else ('flat', a, b, 2 * W2, L), *((w, h) if abs(b[2]) < .5 else (h, w)), 40 if q else sp), ex, .1, warm))
    save(f'{out}/{name}-wall.webp', O[0], q=82); save(f'{out}/{name}-floor.webp', O[1], q=82); save(f'{out}/{name}-roof.webp', O[2], q=82)

@place
def fback(out, q):   # the inside of the Fridge's door: ribs out from the middle to the rim, a plate over where they meet
    s = Set(); n1 = noise(1024, 8, 113); s.mat('door', (.12, .138, .165), rough=.38, metal=.55, tex=np.clip(.85 + .36 * (n1 - .5), 0, 1.2)); s.mat('rim', (.34, .37, .41), rough=.30, metal=.85); s.mat('rib', (.18, .20, .235), rough=.34, metal=.7); s.mat('hub', (.42, .44, .47), rough=.24, metal=1.); R = .46; C = lambda r: sg.Point(0, 0).buffer(r, 128)
    s.turn('rim', [(R - .060, -.016), (R - .052, -.024), (R - .008, -.024), (R, -.016), (R, .2)]); s.plate('door', C(R - .058), 0, .1, 0)
    for a in range(0, 360, 45): s.box('rib', .10, R - .062, -.034, 0, -.018, .018, .006, M=rot(a + 22.5)); [s.bolt('hub', math.cos(math.radians(a + 22.5)) * r, -.034, math.sin(math.radians(a + 22.5)) * r, .0075) for r in (.19, .27, .35)]
    s.turn('rib', [(0, -.050), (.118, -.050), (.130, -.040), (.130, 0)]); s.turn('hub', [(0, -.062), (.036, -.062), (.044, -.054), (.044, -.04)], 64); [s.bolt('hub', math.cos(a) * .092, -.050, math.sin(a) * .092, .009) for a in np.arange(8) * math.pi / 4]
    for a in np.arange(0, 360, 15): s.bolt('rib', math.cos(math.radians(a)) * (R - .034), -.024, math.sin(math.radians(a)) * (R - .034), .009)
    s.lamp((.35, -1.5, .9), (0, 0, 0), .9, .6, (6.0, 6.2, 6.6)); s.lamp((-1.0, -1.1, .2), (-.1, 0, 0), .35, 1.1, (1.2, 1.4, 1.8)); s.lamp((.2, -1.2, -.9), (0, 0, -.1), 1., .2, (.6, .7, .8))
    n = 640 if q else 768; save(f'{out}/fback.webp', film(s.shoot(('flat', (0, -.6, 0), (0, 1, 0), 2 * W2, 2 * W2), n, n, 48 if q else 256), 1.3))

@place
def way1(out, q):
    s = Set(); L = 2.2; n1 = noise(1024, 8, 3); n2 = noise(1024, 6, 9, .35, 3); s.mat('teal', (.12, .225, .25), rough=.36, metal=.35, tex=np.clip(.75 + .5 * (n1 - .5), 0, 1.2)); s.mat('dark', (.05, .065, .072), rough=.5, metal=.4); s.mat('gloss', (.05, .068, .075), rough=.16, metal=.2, tex=np.clip(.8 + .5 * (n2 - .5), 0, 1.2)); s.mat('led', (.9, .9, .9), emit=(3.2, 3.4, 3.2)); s.mat('seam', (.012, .015, .017))
    passage(s, L, 'dark', 'gloss', 'dark'); Y = np.arange(.20, L, .45)
    for g in (-1, 1):
        for y in [-.25, *Y]:
            for z0, z1 in ((-W2, -.20), (-.192, .24), (.248, W2)): a, b = sorted((g * W2, g * (W2 - .022))); s.box('teal', a, b, y + .032, y + .45 - .032, z0 + .004, z1 - .004, .008)
        for y in Y: a, b = sorted((g * W2, g * (W2 - .030))); s.box('dark', a, b, y - .028, y + .028, -W2, W2, .004); a, b = sorted((g * (W2 - .030), g * (W2 - .036))); s.box('led', a, b, y - .010, y + .010, -W2, W2, 0)
    for y in Y: s.box('dark', -W2, W2, y - .028, y + .028, W2 - .03, W2, .004); s.box('led', -W2, W2, y - .010, y + .010, W2 - .036, W2 - .03, 0)
    for y in [-.25, *Y]: [s.box('teal', x + .004, x + .4086, y + .032, y + .418, W2 - .018, W2, .006) for x in (-W2, -.2083, .2083)]
    [s.box('seam', -W2, W2, y - .002, y + .002, -W2, -W2 + .001, 0) for y in Y]; [s.box('seam', x - .002, x + .002, 0, L, -W2, -W2 + .001, 0) for x in (-.21, .21)]
    three(s, out, 'way1', L, q, 2.6)

@place
def way2(out, q):
    s = Set(); L = 3.0; n1 = noise(1024, 8, 23); n2 = noise(1024, 6, 29, 3, .3); s.mat('pale', (.40, .43, .47), rough=.5, tex=np.clip(.86 + .25 * (n1 - .5), 0, 1.2)); s.mat('floor', (.20, .22, .25), rough=.12, spec=.7, tex=np.clip(.85 + .3 * (n1 - .5), 0, 1.2)); s.mat('grey', (.22, .24, .27), rough=.42, metal=.5); s.mat('blk', (.02, .024, .03), rough=.5); s.mat('lamp', (.9, .9, .9), emit=(3.0, 3.2, 3.6)); s.mat('blue', (.1, .3, .9), emit=(.12, .6, 2.4)); s.mat('chrome', (.5, .52, .55), rough=.22, metal=1.)
    passage(s, L, 'pale', 'floor', 'pale')
    for g in (-1, 1):
        I = lambda d: sorted((g * W2, g * (W2 - d))); s.box('grey', *I(.020), 0, L, -W2, -W2 + .07, .004); s.box('grey', *I(.012), 0, L, W2 - .035, W2, .004)
        for y in (.75, 1.5, 2.25): s.box('grey', *I(.016), y - .05, y + .05, -W2, W2, .005)
        for y in (.375, 1.125, 2.625):   # a lamp: a metal half-round with the light coming out of its top and its foot
            s.box('chrome', *I(.052), y - .036, y + .036, .08, .30, .012); s.box('lamp', *I(.044), y - .028, y + .028, .302, .306, 0); s.box('lamp', *I(.044), y - .028, y + .028, .074, .078, 0)
        s.box('grey', *I(.022), 1.62, 2.12, -W2 + .07, .34, .008); s.box('blk', *I(.024), 1.866, 1.874, -W2 + .07, .335, 0); s.box('blk', *I(.028), 1.52, 1.57, -.10, .0, .004); s.box('blue', *I(.030), 1.529, 1.561, -.045, -.012, 0)
    for y in (.75, 1.5, 2.25): s.box('grey', -W2, W2, y - .05, y + .05, W2 - .016, W2, .005)
    [s.box('lamp', -.10, .10, y - .16, y + .16, W2 - .004, W2 - .001, 0) for y in (.375, 1.125, 1.875, 2.625)]; [s.box('grey', -.118, .118, y - .178, y + .178, W2 - .003, W2, 0) for y in (.375, 1.125, 1.875, 2.625)]
    [s.box('blk', -W2, W2, y - .002, y + .002, -W2, -W2 + .001, 0) for y in np.arange(.375, L, .375)]
    three(s, out, 'way2', L, q, 1.9, (.94, .98, 1.05))

def cuts(n, seed, k=9, big=(.12, .55)):   # Asgard's stone: long arcs and loops cut fine in it; it repeats at its edges. 1 where it's cut
    r = rnd(seed); m = 2 * n; a = np.zeros((m, m), np.float32); w = max(2, m // 520)
    for _ in range(k):
        c = r.uniform(0, 1, 2) * m; R = r.uniform(*big) * m; e = R * r.uniform(.82, 1); t0 = r.uniform(0, 360); t1 = t0 + r.uniform(120, 330); q = r.uniform(0, 180)
        for dx in (-m, 0, m):
            for dy in (-m, 0, m): cv2.ellipse(a, (int((c[0] + dx) * 16), int((c[1] + dy) * 16)), (int(R * 16), int(e * 16)), q, t0, t1, 1., w, cv2.LINE_AA, 4)
    return cv2.resize(np.clip(a, 0, 1), (n, n), interpolation=cv2.INTER_AREA)
def plaster(s, k, c, seed, uv=1.2, cut=9, deep=.5):
    n1 = noise(1024, 9, seed); n2 = noise(1024, 6, seed + 1, .3, 1.6); a = cuts(1024, seed + 2, cut); s.mat(k, c, rough=.85, spec=.2, tex=np.clip((.82 + .40 * (n1 - .5) + .26 * (n2 - .5)) * (1 - deep * a), 0, 1.15), bump=n1 * .5 + n2 * .5 - cv2.GaussianBlur(a, (0, 0), 1.) * .7 * deep, bs=.045, uv=uv)

@place
def way3(out, q):
    s = Set(); L = 2.2; plaster(s, 'wall', (.50, .485, .46), 31, 1.6, 5, .34); plaster(s, 'floor', (.40, .39, .375), 41, 1.8, 2, .3); s.mat('gold', (.85, .58, .22), rough=.28, metal=1.); s.mat('glow', (1, .8, .5), emit=(9., 6.2, 3.)); s.mat('deep', (.05, .045, .04), rough=.9)
    passage(s, L, 'wall', 'floor', 'wall')
    for g in (-1, 1):
        for y in (.36, 1.10, 1.84):   # leaning slabs stood along it, a dark gap behind each
            P = [(y - .31, -W2), (y + .23, -W2), (y + .31, W2), (y - .05, W2)]; a, b = sorted((g * W2, g * (W2 - .07))); V = [(x, p, z) for x in (a, b) for p, z in P]; s.add('wall', V, [(0, 1, 2), (0, 2, 3), (4, 5, 6), (4, 6, 7)] + [f for i in range(4) for f in ((i, (i + 1) % 4, (i + 1) % 4 + 4), (i, (i + 1) % 4 + 4, i + 4))])
        a, b = sorted((g * W2, g * (W2 - .02))); [s.box('glow', a, b, y - .010, y + .010, -W2, -W2 + .5, 0) for y in (.70, 1.44)]
    for x in (-.30, .30): s.box('gold', x - .006, x + .006, 0, L, -W2, -W2 + .003, 0)
    s.lamp((0, L - .02, 0), (0, 0, 0), 1.1, 1.1, (3.6, 3.1, 2.4)); s.lamp((0, .03, 0), (0, 1, 0), 1.1, 1.1, (1.5, 1.6, 1.75))
    three(s, out, 'way3', L, q, .72, (1.0, 1, .98))

@place
def lattice(out, q):
    s = Set(); N = 6; c = 2 * W2 / N; n1 = noise(1024, 8, 51); s.mat('bar', (.17, .13, .09), rough=.42, metal=.6, tex=np.clip(.8 + .5 * (n1 - .5), 0, 1.2), bump=n1, bs=.01); s.mat('back', (.4, .3, .2), rough=.5)
    sq = sg.box(-c / 2 - .001, -c / 2 - .001, c / 2 + .001, c / 2 + .001); h = c * .40; hole = sg.box(-h, -h, h, h)
    spike = sg.Polygon([(-h * .20, h + .002), (0, h * .16), (h * .20, h + .002)]); pair = sg.Polygon([(-h * .06, h + .002), (0, h * .42), (h * .06, h + .002)]); import shapely.affinity as sa
    cell = sq.difference(hole.difference(so.unary_union([sa.rotate(spike, a, origin=(0, 0)) for a in (0, 90, 180, 270)])))
    for i in range(N):
        for j in range(N): s.plate('bar', sa.translate(cell, -W2 + c * (i + .5), -W2 + c * (j + .5)), 0, .05, .004)
    for i in range(N + 1): x = -W2 + c * i; s.box('bar', x - .010, x + .010, -.012, .02, -W2, W2, .004); s.box('bar', -W2, W2, -.012, .02, x - .010, x + .010, .004)
    [s.lamp((x, .40, z), (0, .03, 0), .5, 1.3, (9., 7.2, 4.8)) for x, z in ((-1.1, 0), (1.1, 0), (0, -1.1), (0, 1.1))]; s.lamp((0, -1.4, .9), (0, 0, 0), 1.2, .5, (2.2, 2., 1.7)); s.lamp((-.8, -1.2, -.4), (0, 0, 0), .4, .8, (.8, .9, 1.1))
    n = 640 if q else 1024; im, a = s.shoot(('flat', (0, -.6, 0), (0, 1, 0), 2 * W2, 2 * W2), n, n, 48 if q else 256, alpha=True); save(f'{out}/lattice.webp', film(im / np.maximum(a, .03)[..., None], 1.0, .0) * (a > .02)[..., None], a, 84)

@place
def chamber(out, q):
    # looking down the Vault from its own end: the leaning slabs with a dark place behind each, the light through the roof, the broken steps at the far end
    s = Set(); plaster(s, 'wall', (.56, .54, .51), 61, 1.7, 6, .42); plaster(s, 'floor', (.40, .39, .375), 71, 2.2, 2, .3); s.mat('step', (.34, .32, .30), rough=.8); s.mat('deep', (.07, .062, .055), rough=.9); s.mat('gold', (.90, .62, .24), rough=.3, metal=1.); s.mat('grid', (.14, .11, .08), rough=.5, metal=.5); s.mat('sun', (1, .9, .7), emit=(8., 7.3, 6.0))
    F, T = -.62, 2.1; s.box('floor', -4, 4, -1, 12, F - .1, F, 0); s.box('deep', -3.2, -3.1, -1, 12, F, 3, 0); s.box('deep', 3.1, 3.2, -1, 12, F, 3, 0); s.box('wall', -4, 4, 9.4, 9.6, F, 3, 0)
    s.box('wall', -4, -.42, -1, 12, T, T + .1, 0); s.box('wall', .42, 4, -1, 12, T, T + .1, 0); s.box('wall', -.42, .42, 6.2, 12, T, T + .1, 0); s.box('wall', -.42, .42, -1, .6, T, T + .1, 0); s.box('sun', -.42, .42, .6, 6.2, T + .12, T + .14, 0)
    for x in np.linspace(-.42, .42, 6): s.box('grid', x - .022, x + .022, .6, 6.2, T, T + .05, 0)
    for y in np.arange(.6, 6.3, .17): s.box('grid', -.42, .42, y - .022, y + .022, T, T + .05, 0)
    for g in (-1, 1):
        for i, y in enumerate((1.15, 2.65, 4.15, 5.65, 7.15)):   # each slab: wide at the foot, leaning in over you, its near edge cut on a slant
            V = [(g * x, yy, z) for x, yy, z in ((1.28, y - .34, F), (3.1, y - .34, F), (3.1, y - .10, T), (.70, y - .10, T), (1.28, y + .42, F), (3.1, y + .42, F), (3.1, y + .30, T), (.70, y + .30, T))]; s.add('wall', V, [(0, 1, 2), (0, 2, 3), (4, 5, 6), (4, 6, 7), (0, 4, 7), (0, 7, 3), (1, 5, 6), (1, 6, 2)])
    r = rnd(5)
    for i in range(9):   # the steps, broken off at their ends the way the Frost Giants left them
        z = F + .075 * i; x = -1.05 + r.uniform(-.08, .08)
        while x < 1.0: w = r.uniform(.16, .40); s.box('step', x, min(x + w, 1.08), 6.9 + .17 * i + r.uniform(-.014, .014), 9.4, F, z + .075, .010); x += w + .004
    s.spot((0, 1.9, T - .1), (0, 1.9, F), (11., 10.4, 9.2), 24); s.lamp((0, -.8, .9), (0, 4, -.2), 2.6, 1.6, (.75, .80, .90)); s.lamp((0, 8.2, T - .1), (0, 9.4, F + 1), 1.6, .8, (3.2, 2.6, 1.7))
    n = 900 if q else 2048; save(f'{out}/chamber.webp', film(s.shoot(('eye', (0, 0, 0), (0, 1, 0), 2 * math.degrees(math.atan(1.2))), n, n, 64 if q else 200), .78, .14, (1.0, 1, .985)), q=84)

@place
def plinth(out, q):
    s = Set(); n1 = noise(1024, 9, 81); a = cuts(1024, 86, 9, (.12, .34)); s.mat('st', (.58, .565, .54), rough=.8, spec=.25, tex=np.clip((.84 + .4 * (n1 - .5)) * (1 - .45 * a), 0, 1.15), bump=n1 * .5 - cv2.GaussianBlur(a, (0, 0), 1.) * .28, bs=.035, uv=.9)
    P = [(.36, -.62), (.36, -.585), (.27, -.545), (.205, -.40), (.170, -.20), (.160, -.05), (.172, .0), (.172, .02)]   # half its width, how high: a foot that spreads, a waist, a lip
    for (a0, z0), (a1, z1) in zip(P[:-1], P[1:]): d0, d1 = a0 * .8, a1 * .8; V = [(x * w, y * d, z) for z, w, d in ((z0, a0, d0), (z1, a1, d1)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; s.add('st', V, [f for i in range(4) for f in ((i, (i + 1) % 4, (i + 1) % 4 + 4), (i, (i + 1) % 4 + 4, i + 4))] + [(4, 5, 6), (4, 6, 7)])
    s.lamp((.1, -1.0, 1.9), (0, 0, -.1), .8, .5, (11., 10.6, 9.6)); s.lamp((0, -2.6, .3), (0, 0, -.3), 2., 1.4, (1.1, 1.1, 1.1)); s.lamp((-1.4, -1.2, .2), (0, 0, -.3), .6, 1.2, (1.3, 1.35, 1.5)); s.lamp((1.5, -.4, -.2), (0, 0, -.3), .5, 1., (2.2, 1.5, .8))
    h = 420 if q else 760; im, a = s.shoot(('flat', (0, -1, -.30), (0, 1, -.30), .80, .66), int(h * .8 / .66), h, 64 if q else 384, alpha=True); save(f'{out}/plinth.webp', film(im / np.maximum(a, .02)[..., None], 1.0, .0) * (a > .01)[..., None], a, 84)

@place
def paper(out, q):
    # crumpled up once and smoothed out again: flat facets with creases between them, two folds, a rough edge; tape across the top corners
    s = Set(); r = rnd(12); w, h = .42, .54; nx, ny = (210, 270) if q else (420, 540); from scipy.spatial import Delaunay
    X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, nx), np.linspace(-h / 2, h / 2, ny)); Z = np.zeros_like(X)
    for n, k in ((26, .0085), (90, .0042), (300, .0016)):
        P = np.r_[np.c_[r.uniform(-w * .6, w * .6, n), r.uniform(-h * .6, h * .6, n)], [(-w, -h), (w, -h), (w, h), (-w, h)]]; D = Delaunay(P); v = r.uniform(-1, 1, len(P)) * k; q_ = np.c_[X.ravel(), Y.ravel()]; i = D.find_simplex(q_); t = D.transform[i]; b = np.einsum('nij,nj->ni', t[:, :2], q_ - t[:, 2]); b = np.c_[b, 1 - b.sum(1)]; Z += (v[D.simplices[i]] * b).sum(1).reshape(X.shape)
    Z += -.0045 * np.exp(-np.abs(Y - .012) / .006) - .003 * np.exp(-np.abs(X + .01) / .005); Z += .010 * np.clip(-Y / h - .30, 0, 1) ** 1.2 * 3 * np.clip(X / w + .55, 0, 1)   # the lower right corner lifts
    e = noise(512, 7, 6); ed = lambda t, j: (cv2.resize(e[j:j + 1], (t, 1), interpolation=cv2.INTER_LINEAR)[0] - .5) * .009; X2 = X * (1 + (ed(ny, 5)[:, None] - .003) * 2 / w * np.abs(X) / (w / 2)); Y2 = Y * (1 + (ed(nx, 90)[None] - .003) * 2 / h * np.abs(Y) / (h / 2))
    i = (np.arange(ny - 1)[:, None] * nx + np.arange(nx - 1)).ravel(); F_ = np.r_[np.c_[i, i + 1, i + nx + 1], np.c_[i, i + nx + 1, i + nx]]; n1 = noise(1024, 9, 91); fib = noise(1024, 8, 95, 3, .5); s.mat('sheet', (.80, .605, .385), rough=.92, spec=.15, tex=np.clip(.90 + .22 * (n1 - .5) + .14 * (fib - .5), 0, 1.1), uv=.5); s.add('sheet', np.c_[X2.ravel(), Z.ravel() - .012, Y2.ravel()], F_)
    n3 = noise(512, 7, 97, 1, 6); s.mat('tape', (.50, .51, .53), rough=.34, metal=.35, spec=.6, tex=np.clip(.9 + .3 * (n3 - .5), 0, 1.1), bump=n3, bs=.012, uv=.2)
    for g in (-1, 1):
        m = 60; u = np.linspace(-.075, .075, m); t = np.linspace(-.021, .021, 12); U, V_ = np.meshgrid(u, t); jag = np.where(np.abs(U) > .0735, (np.arange(12)[:, None] % 2) * .004 * np.sign(U), 0); lift = .0014 * np.sin(U * 210 + V_ * 60) + .0012 * np.sin(U * 90); M = rot(g * 38); a = np.arange(11)[:, None] * m + np.arange(m - 1); a = a.ravel(); s.add('tape', np.c_[(U - jag).ravel(), -.030 + lift.ravel() + .010 * (np.abs(U).ravel() / .075) ** 3, V_.ravel()], np.r_[np.c_[a, a + 1, a + m + 1], np.c_[a, a + m + 1, a + m]], M=M, at=(g * (w / 2 - .022), 0, h / 2 - .016))
    s.lamp((-.8, -.9, 1.1), (0, 0, 0), .5, .5, (8.6, 8.0, 7.2)); s.lamp((.7, -1.3, .2), (0, 0, 0), .8, .8, (1.6, 1.65, 1.8)); s.lamp((0, -1.4, -.8), (0, 0, 0), .8, .4, (.8, .7, .6))
    k = 1.14; H = 560 if q else 1140; im, a = s.shoot(('flat', (0, -1, 0), (0, 1, 0), w * k, h * k), int(round(H * w / h)), H, 64 if q else 384, alpha=True); save(f'{out}/paper.webp', film(im / np.maximum(a, .02)[..., None], 1.12, .0) * (a > .01)[..., None], a, 86)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); q = 'q' in sys.argv[2:]
    for n in sys.argv[2:]:
        if n != 'q': t0 = time.time(); SETS[n](out, q); print(n, round(time.time() - t0, 1), 's', flush=True)
