# The app's icon, in-universe (owner, 2 January 2027: "its 4th wall breaking and not an icon for this app in universe"): the datapad itself, seen straight on and filling the icon, with no word on it.
#   node holo.mjs a.txt ART/holo.png; python3 icon2.py ART OUT [q|m] holo   (holo is the one the owner steered to; core, a and watcher were the takes before it)
import sys, os, time, math, re, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, H + '/../doors']
from icon import *
from shapely.ops import unary_union
I = np.eye(3); T = .90; PAD = (.15, .155, .17)
def sq(a, n=4.6, k=160):   # a phone's own rounded square
    t = np.linspace(0, 2 * math.pi, k, endpoint=False); f = lambda v: math.copysign(abs(v) ** (2 / n), v); return sg.Polygon([(a * f(math.cos(u)), a * f(math.sin(u))) for u in t])
def body(s, hole):   # the pad's face, all metal, with something let into it
    metals(s); n1 = noise(1024, 9, 3, 3, 3, .7); s.mat('pad', PAD, rough=.38, metal=.9, tex=np.clip(.82 + .5 * (n1 - .5), .2, 1.1), bump=n1, bs=.002)
    s.plate('pad', sg.box(-1.2, -1.2, 1.2, 1.2).difference(hole), -.05, .12, bv=.018)
def lights(s, k=1., face=1.1):
    s.lamp((-.9, -8., 1.6), (0, 0, 0), 5.5, 5.5, (face, face * 1.02, face * 1.06))   # what the metal's face gives back
    c = lambda *v: tuple(k * q for q in v); s.lamp((-1.9, -2.4, 2.8), (0, 0, .1), 2.4, 1.2, c(11., 11.6, 12.6)); s.lamp((2.5, -1.3, 1.1), (.3, 0, 0), .5, 1.9, c(7., 7., 7.4)); s.lamp((0, -2.2, -2.9), (0, 0, -.2), 2.6, .5, c(2.6, 2.8, 3.2)); s.lamp((-2.7, -.9, -.5), (0, 0, 0), .4, 1.7, c(3.6, 4., 4.8))
def cam(s, out, name, q, ex=1., bloom=.1): shot(s, out, name, q, ('eye', (0, -5.2, 0), (0, 0, 0), 2 * math.degrees(math.atan(T / 5.2))), ex, bloom)
def screen(s, im, k=1.):
    g = sq(.735); body(s, g); s.plate('edge', g.buffer(.016).difference(g.buffer(-.012)), -.062, .05, bv=.006); s.plate('blk', g.buffer(-.010), .012, .04, bv=0); lit(s, im, I, (0, 0, 0), 1.47, 1.47, .010, k); s.plate('blk', g.buffer(.1).envelope.buffer(.02).difference(g.buffer(-.012)), .004, .03, bv=0)
    for x in (-1, 1):
        for z in (-1, 1): X, Z = x * .735, z * .735; s.turn('edge', [(0, -.060), (.022, -.060), (.027, -.054), (.027, -.03)], 40, at=(X, 0, Z)); s.plate('hole', sg.Point(X, Z).buffer(.012, 2), -.0606, -.05, bv=0)
def watcher(art, out, q): s = Set(); screen(s, pic(art + '/watcher.png'), 1.25); lights(s, 1.5, .95); cam(s, out, 'watcher', q, 1., .12)
def a(art, out, q):   # the A, steel, standing on the glass with its light behind it
    s = Set(); screen(s, pic(art + '/halo.png'), 1.5); d = open(art + '/A.txt').read(); P = [sg.Polygon([tuple(map(float, v.split())) for v in re.findall(r'[-\d.]+ [-\d.]+', r)]).buffer(0) for r in d.split('M') if r.strip()]; g = P[0]
    for p in P[1:]: g = g.symmetric_difference(p)
    k = 1.195 / 64; g = sg_aff(g, k); n = noise(1024, 9, 7, 40, .5, .8); s.mat('steel', (.80, .82, .85), rough=.26, metal=1., tex=np.clip(.86 + .35 * (n - .5), .3, 1.1)); s.plate('steel', g, -.075, -.035, bv=.0095); lights(s, 1.5, .95); cam(s, out, 'a', q, 1., .1)
def band(s, k, a, w, y, h, n=18):   # the phone's own edge: a rounded band of metal all the way round, a wide, its crown h proud of y
    t = np.linspace(0, math.pi, n); O = [np.array(sq(a - w * (1 - math.cos(u)) / 2, k=720).exterior.coords)[:-1] for u in t]; Y = [y - h * math.sin(u) ** .8 for u in t]; m = len(O[0]); V = np.concatenate([np.c_[o[:, 0], np.full(m, v), o[:, 1]] for o, v in zip(O, Y)]); i = (np.arange(n - 1)[:, None] * m + np.arange(m)).ravel(); j = (np.arange(n - 1)[:, None] * m + (np.arange(m) + 1) % m).ravel(); s.add(k, V, np.r_[np.c_[i, j, j + m], np.c_[i, j + m, i + m]])
def holo(art, out, q):   # a phone, or the pad as they'd make it now: a slim polished band, a thin black border, and glass
    s = Set(); metals(s); W = .050; s.mat('ti', (.56, .58, .62), rough=.42, metal=1.); s.mat('bez', (.004, .004, .005), rough=.3, spec=.12)
    band(s, 'ti', T - .004, W, .0, .040); g = sq(T - W - .030, k=720); s.plate('bez', sq(T - W + .006, k=720).difference(g), -.004, .03, bv=.004); lit(s, pic(art + '/holo.png'), I, (0, 0, 0), 1.66, 1.66, .004, 1.15); s.plate('bez', sg.box(-1.4, -1.4, 1.4, 1.4), .06, .1, 0)
    s.lamp((-1.5, -2.2, 3.0), (0, 0, .2), 2.6, .9, (15., 15.6, 16.6)); s.lamp((2.9, -1.5, 1.4), (.3, 0, 0), .45, 2.0, (11., 11.4, 12.)); s.lamp((-3., -1.4, -.6), (0, 0, 0), .5, 2.0, (7., 8., 9.6)); s.lamp((.6, -2., -3.1), (0, 0, -.2), 2.4, .5, (5., 6.4, 8.)); s.lamp((-.9, -8., 1.6), (0, 0, 0), 5.5, 5.5, (.9, .92, .97)); cam(s, out, 'holo', q, 1., .09)
# For any phone ("I also want this to work universally", 2 January 2027): each maker cuts icons to a shape of its own, a circle, a rounded square, a teardrop, and a Galaxy's is the curve cut() draws with 14 for its handles (measured from the owner's home screen, off by a third of a pixel). So the metal is the
# whole picture, with the glass let into it: wherever it's cut, the edge is metal. The glass is a little rounder than a Galaxy's shape, so there's metal at the corners of a circle too. 36 of the picture's 54 from the middle to the side is what a phone shows
GLASS, SEEN = (17.2, .915), 36 / 54
def cut(c, a, k=1440):   # a phone's rounded shape: c its handles, 14 a Galaxy and 22.4 a circle; a from the middle to the side
    t = np.linspace(0, 1, k // 4, endpoint=False); q = a * np.c_[1 - ((1 - t) ** 3 * 50 + 3 * c * (1 - t) ** 2 * t) / 50, 1 - (3 * c * (1 - t) * t ** 2 + 50 * t ** 3) / 50]; return np.concatenate([np.c_[q[:, 0] * u - q[:, 1] * v, q[:, 0] * v + q[:, 1] * u] for u, v in ((1, 0), (0, -1), (-1, 0), (0, 1))])
def around(P, d):   # a closed line, d further in, the same all the way round
    t = np.roll(P, -1, 0) - np.roll(P, 1, 0); N = np.c_[t[:, 1], -t[:, 0]]; N /= np.linalg.norm(N, axis=1)[:, None]; N *= np.sign((N * P).sum(1))[:, None]; return P - N * d
def slab(art, out, q, name, P, V, wide):   # the glass P let into one bright metal that goes on past the picture's edge ("No not the darker metal"); V of it shows from the middle to the side
    s = Set(); metals(s); s.mat('ti', (.56, .58, .62), rough=.40, metal=1.); s.mat('bez', (.004, .004, .005), rough=.3, spec=.12); pg = lambda d: sg.Polygon(around(P, d))
    u = np.linspace(0, math.pi / 2, 12)[1:]; w = np.linspace(0, 1, 90)[1:] ** 2 * .88; D = np.r_[0., -.020 * (1 - np.cos(u)), -.020 - w]; Y = np.r_[0., -.036 * np.sin(u), -.036 + .085 * (1 - np.exp(-(w / .13) ** 2))]   # up out of the glass, over its crown, and away to the sides in one curve, so no band shows in a wide corner
    R = [around(P, d) for d in D]; m = len(P); n = len(D); i = (np.arange(n - 1)[:, None] * m + np.arange(m)).ravel(); j = (np.arange(n - 1)[:, None] * m + (np.arange(m) + 1) % m).ravel(); s.add('ti', np.concatenate([np.c_[o[:, 0], np.full(m, v), o[:, 1]] for o, v in zip(R, Y)]), np.r_[np.c_[i, j + m, j], np.c_[i, i + m, j + m]])
    s.plate('bez', pg(-.006).difference(pg(.026)), -.004, .066, bv=.004); lit(s, pic(f'{art}/{name}.png'), I, (0, .060, 0), wide, wide, .004, 1.15); s.plate('bez', sg.box(-2, -2, 2, 2), .10, .14, 0)
    s.lamp((-1.5, -2.2, 3.0), (0, 0, .2), 2.6, .9, (15., 15.6, 16.6)); s.lamp((2.9, -1.5, 1.4), (.3, 0, 0), .45, 2.0, (11., 11.4, 12.)); s.lamp((-3., -1.4, -.6), (0, 0, 0), .5, 2.0, (7., 8., 9.6)); s.lamp((.6, -2., -3.1), (0, 0, -.2), 2.4, .5, (5., 6.4, 8.)); s.lamp((-.9, -8., 1.6), (0, 0, 0), 5.5, 5.5, (.9, .92, .97)); shot(s, out, name, q, ('eye', (0, -5.2, 0), (0, 0, 0), 2 * math.degrees(math.atan(V / 5.2))), 1., .09)
def phone(art, out, q): slab(art, out, q, 'phone', cut(GLASS[0], GLASS[1] * T), T / SEEN, 1.70)   # its art: holo.mjs a.txt ART/phone.png .93, a little smaller, so the light at the foot keeps clear of the rounder corners
def apple(art, out, q): slab(art, out, q, 'apple', np.array(sq(.945 * T, 5., 1440).exterior.coords)[:-1], T, 1.72)   # an iPhone's: it takes a plain square and rounds it itself. Its art is holo.png's
def sg_aff(g, k):
    from shapely.affinity import affine_transform; return affine_transform(g, [k, 0, 0, -k, -32 * k, 32 * k]).simplify(.0006)
def core(art, out, q):   # the reactor, from the first film: ten copper windings over a ring of light, a steel ring, rings in that, and the white middle
    s = Set(); R = .715; body(s, sg.Point(0, 0).buffer(R, 90)); s.mat('rim', (.34, .35, .38), rough=.27, metal=1.); s.mat('steel', (.74, .76, .79), rough=.24, metal=1.); s.mat('cu', (.78, .40, .20), rough=.30, metal=1.); s.mat('cud', (.10, .07, .06), rough=.5, metal=.6)
    s.mat('glow', (.9, .95, 1), rough=.5, emit=(1.0, 3.3, 4.7)); s.mat('hot', (1, 1, 1), rough=.5, emit=(7., 9.5, 11.)); s.mat('soft', (1, 1, 1), rough=.5, emit=(.7, 1.9, 2.6)); s.mat('deep', (.03, .04, .05), rough=.45, metal=.5)
    s.turn('rim', [(.590, .05), (.590, -.085), (.600, -.098), (.690, -.098), (.706, -.084), (.712, -.04), (.712, .02)], 220); s.turn('steel', [(.578, .06), (.578, -.060), (.584, -.066), (.592, -.066), (.592, .02)], 220); s.turn('deep', [(0, .13), (.72, .13)], 120)
    s.ring('glow', .462, .070, 200, 28, at=(0, .050, 0))
    for i in range(10):   # a winding: a block, its wires running over the ring, a steel clip at either end
        M = rot(36 * i + 18, 'y'); s.box('cud', .350, .578, -.030, .11, -.052, .052, .008, M)
        for j in range(8): z = -.0455 + .013 * j; s.pipe('cu', M @ (.366, -.034, z), M @ (.566, -.034, z), .0074, 14)
        for x in (.352, .566): s.box('steel', x, x + .012, -.046, .08, -.056, .056, .003, M)
    s.turn('steel', [(.236, .08), (.236, -.052), (.243, -.060), (.340, -.060), (.348, -.052), (.348, .08)], 200)
    for i in range(40): s.box('hole', .262, .322, -.0612, -.055, -.0055, .0055, 0, rot(9 * i + 4.5, 'y'))
    s.turn('soft', [(.236, .075), (.12, .075)], 120)
    for r, y in ((.214, -.030), (.180, -.012), (.146, .004)): s.turn('steel', [(r - .010, .07), (r - .010, y), (r - .006, y - .006), (r + .004, y - .006), (r + .008, y), (r + .008, .07)], 160)
    s.turn('hot', [(.118, .06), (.100, .030), (.060, .014), (.0005, .010)], 120)
    for i in range(4):   # seams from it to the corners, and a screw on either side
        M = rot(45 + 90 * i, 'y'); s.box('hole', .735, 1.3, -.0506, -.03, -.005, .005, 0, M)
    lights(s, 1.1, .42); cam(s, out, 'core', q, 1., .16)
if __name__ == '__main__':
    art, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); q = 1 if 'q' in sys.argv[3:] else 2 if 'm' in sys.argv[3:] else 0
    for n in sys.argv[3:]:
        if n not in ('q', 'm'): t0 = time.time(); globals()[n](art, out, q); print(n, round(time.time() - t0, 1), 's', flush=True)
