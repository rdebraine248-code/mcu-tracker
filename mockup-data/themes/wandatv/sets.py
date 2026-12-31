# The televisions: one for every decade of the show, each after a set standing in the show's own posters (Vision Character Poster, Wanda Maximoff Character Poster, WandaVision Colored TV Poster, WandaVision Fourth TV Poster; pictures of the house for the last two).
# Drawn 372 by 200, the size of a box. The glass is left clear, with only what's reflected in it kept, so the page can run a picture behind it. PYTHONPATH as for ../../doors. python3 sets.py OUT [q] [names]
import os, sys, math, json, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../doors'))
import kit3d as K, shapely.geometry as sg, shapely.affinity as af
from shapely.ops import unary_union
from kit3d import rot, noise
W, H = 372, 200; X = lambda x: (x - W / 2) / 100; Z = lambda y: (H / 2 - y) / 100
def R(x0, y0, x1, y1, r=0):   # a rectangle in the box's own pixels, its corners rounded
    b = sg.box(X(x0) + r / 100, Z(y1) + r / 100, X(x1) - r / 100, Z(y0) - r / 100); return b.buffer(r / 100, 16) if r else b
def el(cx, cy, a, b, n, m=160): t = np.linspace(0, 2 * math.pi, m, endpoint=False); c, s = np.cos(t), np.sin(t); return np.c_[X(cx) + a / 100 * np.sign(c) * np.abs(c) ** (2 / n), Z(cy) + b / 100 * np.sign(s) * np.abs(s) ** (2 / n)]
def wood(seed, a, b, up=0, n=1024):   # boards' own grain: long, wandering, with darker rings
    x = noise(n, 5, seed, .16, .8); y = np.linspace(0, 1, n)[:, None] * 11 + x * 2.6; g = (np.sin(y * 2 * math.pi) * .5 + .5) ** 1.8; f = cv2.resize(np.random.default_rng(seed).random((n, 24)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC); f = cv2.GaussianBlur(f, (0, 0), .7); k = np.clip(a + (b - a) * (.55 * g + .45 * f) , 0, 2); return k.T if up else k
class TV:
    def __init__(s, q): s.S = K.Set(); s.q = q; s.o = {}; s.S.mat('tube', (.004, .004, .005), rough=.09, spec=.9)
    def mat(s, *a, **k): s.S.mat(*a, **k)
    def plate(s, k, g, y0, y1, bv=.012):
        for p in getattr(g, 'geoms', [g]): s.S.plate(k, p, y0, y1, bv)
    def slope(s, k, A, ya, B, yb): n = len(A); V = np.r_[np.c_[A[:, 0], np.full(n, ya), A[:, 1]], np.c_[B[:, 0], np.full(n, yb), B[:, 1]]]; i = np.arange(n); j = (i + 1) % n; s.S.add(k, V, np.r_[np.c_[i, j, n + j], np.c_[i, n + j, n + i]])
    def screen(s, cx, cy, a, b, n, deep=.10, bulge=.16, mask='mask', lip=(9, 8, 9), y0=0.):   # the surround, sloping in to the glass, and the glass itself, swelling towards you
        A, B = el(cx, cy, a + lip[0], b + lip[1], lip[2]), el(cx, cy, a, b, n); N = 8 if s.q else 56; s.slope(mask, A, y0, B, deep); s.o['s'] = [cx, cy, a, b, n]; r = np.linspace(0, 1, N + 1); V = []; c = np.array([X(cx), Z(cy)]); C = el(cx, cy, a + 1.5, b + 1.5, n, 160 if s.q else 720)
        for q in r: p = c + (C - c) * q; V.append(np.c_[p[:, 0], np.full(len(p), deep + .02 - bulge * (1 - q ** 2)), p[:, 1]])
        m = len(C); F = []; i = np.arange(m); j = (i + 1) % m
        for t in range(N): F += [np.c_[t * m + i, t * m + j, (t + 1) * m + j], np.c_[t * m + i, (t + 1) * m + j, (t + 1) * m + i]]
        s.S.add('tube', np.concatenate(V), np.concatenate(F)); return sg.Polygon(A)
    def knob(s, k, x, y, r, y0=0., h=.16, face=None, ribs=0, blade=None, ring=None):
        q = r / 100; at = (X(x), y0, Z(y)); 
        if ring: s.S.turn(ring, [(0, -.012), (q * 1.32, -.012), (q * 1.36, .0), (q * 1.36, .02)], 72, at=at)
        if ribs: t = np.linspace(0, 2 * math.pi, ribs * 4, endpoint=False); w = q * (1 - .055 * (np.arange(len(t)) // 2 % 2)); s.S.plate(k, sg.Polygon(np.c_[w * np.cos(t) + at[0], w * np.sin(t) + at[2]]), y0 - h * .72, y0, .01); s.S.turn(face or k, [(0, -h), (q * .74, -h), (q * .80, -h * .94), (q * .82, -h * .70)], 72, at=at)
        else: s.S.turn(k, [(0, -h), (q * .82, -h), (q * .95, -h * .86), (q, -h * .6), (q, .02)], 72, at=at); (face and s.S.turn(face, [(0, -h - .008), (q * .66, -h - .008), (q * .70, -h + .004)], 72, at=at))
        if blade: s.plate(blade, af.rotate(sg.box(at[0] - q * .20, at[2] - q * .93, at[0] + q * .20, at[2] + q * .93), -35, origin=(at[0], at[2])).buffer(.01), y0 - h - .10, y0 - h * .5, .02)
    def ticks(s, k, x, y, r, n, a0=0, a1=360, w=1., l=4, y0=-.004):
        for i in range(n): a = math.radians(a0 + (a1 - a0) * i / (n if a1 - a0 == 360 else n - 1)); c = (X(x) + r / 100 * math.sin(a), Z(y) + r / 100 * math.cos(a)); s.plate(k, af.rotate(sg.box(c[0] - w / 200, c[1] - l / 200, c[0] + w / 200, c[1] + l / 200), -math.degrees(a), origin=c), y0 - .003, y0 + .01, .001)
    def dial(s, x, y, r): s.o['k'] = [x, y, r]
def fifties(q):   # a mahogany table set: a cream mask round a tube that's nearly round at the corners, gold cloth over the speaker, brass
    t = TV(q); t.mat('wood', (.20, .070, .035), rough=.24, tex=wood(3, .55, 1.35), spec=.5, clear=.8, uv=.52); t.mat('mask', (.62, .54, .40), rough=.38); n = 512; a = np.indices((n, n)); w = ((a[0] // 8 + a[1] // 8) % 2) * .5 + .5; cl = np.clip(.62 + .5 * w * (.7 + .6 * noise(n, 7, 5)), 0, 2); t.mat('cloth', (.40, .29, .14), rough=.95, tex=cl, bump=w * .6 + noise(n, 7, 2) * .4, bs=.03, uv=.9); t.mat('brass', (.72, .50, .20), rough=.22, metal=1.); t.mat('knob', (.13, .055, .03), rough=.2, clear=1.); t.mat('red', (.9, .03, .02), emit=(5., .25, .12))
    O = R(0, 0, W, H, 12); I = R(12, 12, 360, 188, 7); t.plate('wood', O.difference(I), -.02, .5, .05); m = t.screen(146, 100, 119, 79, 3.7, .11, .17, lip=(11, 8, 9)); t.plate('mask', R(12, 12, 282, 188, 7).difference(m.buffer(-.004)), .0, .06, .004); t.plate('brass', R(279, 12, 283, 188), -.035, .06, .012); t.plate('cloth', R(283, 12, 360, 188, 0), .03, .10, .002)
    for i in range(4): x = 297 + i * 16.3; t.plate('brass', R(x - 1.1, 12, x + 1.1, 112), -.01, .05, .008)
    t.plate('wood', R(283, 111, 360, 188, 0), -.012, .08, .01); t.knob('knob', 321.5, 143, 19, -.012, .19, 'brass', 0, None, 'brass'); t.dial(321.5, 143, 19); t.ticks('brass', 321.5, 143, 27.5, 12, w=1.3, l=3.4, y0=-.012); t.knob('knob', 298, 178, 5.4, -.012, .10, 'brass'); t.knob('knob', 345, 178, 5.4, -.012, .10, 'brass'); t.S.turn('brass', [(0, -.02), (.036, -.02), (.04, .0)], 40, at=(X(321.5), -.012, Z(178))); t.S.turn('red', [(0, -.045), (.012, -.042), (.022, -.028), (.025, .0)], 32, at=(X(321.5), -.012, Z(178))); return t
def sixties(q):   # teak and black, a steel dial up in the corner, its sound through slots
    t = TV(q); t.mat('wood', (.42, .17, .062), rough=.30, tex=wood(8, .62, 1.25), spec=.5, clear=.4, uv=.50); t.mat('mask', (.018, .018, .02), rough=.30, spec=.6); t.mat('steel', (.62, .62, .62), rough=.24, metal=1.); t.mat('dark', (.02, .017, .015), rough=.6); t.mat('cream', (.75, .66, .48), rough=.4)
    m = t.screen(144, 100, 124, 81, 5.2, .10, .16, lip=(8, 8, 8)); O = R(0, 0, W, H, 9); t.plate('wood', O.difference(R(7, 7, 365, 193, 4)), -.05, .5, .03); hole = m.buffer(.012); sl = [R(305, 78 + i * 7.6, 341, 81.6 + i * 7.6, 1.6) for i in range(7)]; t.plate('wood', R(6, 6, 366, 194, 4).difference(unary_union([hole, *sl])), .0, .12, .012); t.plate('mask', hole.difference(m.buffer(-.004)), -.012, .06, .006); t.plate('dark', R(300, 72, 346, 136), .10, .14, .002)
    t.S.turn('steel', [(0, -.012), (.27, -.012), (.285, .0), (.285, .02)], 96, at=(X(323), 0, Z(43))); t.S.turn('mask', [(0, -.018), (.255, -.018), (.257, -.01)], 96, at=(X(323), 0, Z(43))); t.ticks('cream', 323, 43, 22.6, 13, w=1.3, l=3.4, y0=-.018); t.knob('steel', 323, 43, 16.5, -.018, .15, None, 34); t.dial(323, 43, 16.5)
    for i in range(3): t.knob('steel', 309 + i * 14, 150, 3.6, 0, .08)
    t.knob('steel', 323, 172, 9.5, 0, .11, 'mask', 24); return t
def seventies(q):   # wood down the sides, a deep black surround, and on brushed metal two black dials with blades to turn them by
    t = TV(q); t.mat('wood', (.155, .070, .034), rough=.38, tex=wood(14, .5, 1.45, 1), uv=.55); t.mat('mask', (.016, .016, .017), rough=.34, spec=.55); n = 512; br = cv2.GaussianBlur(np.random.default_rng(1).random((n, n)).astype(np.float32), (0, 0), 14, None, .6); br = (br - br.min()) / np.ptp(br); t.mat('alu', (.52, .51, .48), rough=.36, metal=.85, tex=.75 + .4 * br, bump=br, bs=.002, uv=1.); t.mat('steel', (.68, .67, .64), rough=.2, metal=1.); t.mat('dark', (.012, .012, .013), rough=.45); t.mat('white', (.82, .80, .72), rough=.4)
    t.plate('alu', R(0, 0, W, H, 7).difference(R(4, 4, 368, 196, 4)), -.06, .5, .018); t.plate('wood', R(3, 3, 17, 197), -.02, .4, .01); m = t.screen(153, 100, 117, 80, 5.6, .20, .16, lip=(15, 13, 12), y0=-.03); t.plate('mask', R(17, 4, 291, 196, 3).difference(m.buffer(-.004)), -.03, .1, .01); sl = [R(306, 134 + i * 6.2, 352, 137.2 + i * 6.2, 1.) for i in range(9)]; t.plate('alu', R(291, 4, 368, 196, 2).difference(unary_union(sl)), .0, .1, .008); t.plate('dark', R(300, 130, 358, 192), .09, .12, .002)
    for y, n in ((36, 12), (91, 14)): t.S.turn('steel', [(0, -.012), (.255, -.012), (.262, .0), (.262, .02)], 96, at=(X(329), 0, Z(y))); t.S.turn('dark', [(0, -.02), (.243, -.02), (.246, -.012)], 96, at=(X(329), 0, Z(y))); t.ticks('white', 329, y, 21.4, n, w=1.3, l=3.6, y0=-.02); t.knob('dark', 329, y, 14, -.02, .10, None, 0, 'steel' if y > 50 else None)
    t.dial(329, 36, 14); t.knob('steel', 298.5, 124, 3.2, 0, .08); t.knob('steel', 298.5, 64, 3.2, 0, .08); return t
def eighties(q):   # grey plastic, a black frame, a strip of speaker down one side, and buttons to press down the other
    t = TV(q); g = noise(512, 9, 3, 6, 6); t.mat('grey', (.44, .42, .41), rough=.55, tex=.94 + .12 * g, bump=g, bs=.004, uv=2.); t.mat('mask', (.015, .015, .017), rough=.32, spec=.55); t.mat('dark', (.02, .02, .024), rough=.5); t.mat('key', (.05, .05, .056), rough=.42); t.mat('white', (.70, .70, .70), rough=.5); t.mat('steel', (.6, .6, .6), rough=.25, metal=1.); t.mat('red', (.8, .03, .02), emit=(3.5, .12, .08))
    sl = R(8, 14, 26, 186, 2); fr = R(32, 9, 308, 191, 4); pn = R(314, 9, 364, 191, 3); t.plate('grey', R(0, 0, W, H, 9).difference(unary_union([sl, fr, pn])), -.03, .5, .035); t.plate('dark', sl.buffer(.02), .03, .06, .002)
    for i in range(43): t.plate('key', R(8, 16 + i * 4, 26, 18.2 + i * 4), .0, .035, .004)
    m = t.screen(170, 100, 121, 80, 6.5, .17, .13, lip=(12, 8, 12), y0=.0); t.plate('mask', fr.buffer(.01).difference(m.buffer(-.004)), .0, .08, .006); t.plate('dark', pn.buffer(.01), .0, .06, .006)
    for r in range(6):
        for c in range(3): x, y = 319 + c * 14.4, 16 + r * 11.6; t.plate('key', R(x, y, x + 11.6, y + 8.2, 1.4), -.045, .01, .008); t.plate('white', R(x + 4.4, y + 3, x + 7.2, y + 5.2), -.049, -.04, .001)
    for i, (y, p) in enumerate(((96, .62), (122, .40), (148, .75))): t.plate('mask', R(320, y + 6, 358, y + 9, 1.4), -.006, .01, .002); t.plate('steel', R(320 + 30 * p, y + 1.5, 327 + 30 * p, y + 13.5, 1.2), -.06, .0, .01); [t.plate('white', R(321 + j * 7, y + 16, 321.8 + j * 7, y + 18), -.004, .01, .0005) for j in range(6)]
    t.S.turn('red', [(0, -.03), (.016, -.026), (.022, .0)], 24, at=(X(327), 0, Z(179))); t.plate('key', R(338, 173, 358, 185, 2), -.05, .01, .01); return t
def nineties(q):   # all one black shell, a grille at either side, and sockets on the front to plug a game into
    t = TV(q); g = noise(512, 9, 3, 6, 6); t.mat('case', (.040, .042, .050), rough=.46, tex=.92 + .16 * g, bump=g, bs=.004, uv=2.); t.mat('mask', (.014, .014, .016), rough=.35, spec=.5); t.mat('dark', (.008, .008, .01), rough=.7); t.mat('key', (.075, .078, .088), rough=.4); t.mat('white', (.62, .62, .64), rough=.5); t.mat('gold', (.8, .6, .25), rough=.25, metal=1.); [t.mat(k, c, rough=.4) for k, c in (('yel', (.80, .56, .02)), ('wht', (.72, .72, .70)), ('rd', (.62, .02, .02)))]; t.mat('green', (.05, .8, .1), emit=(.2, 3.4, .5))
    O = R(0, 0, W, H, 16); gr = [R(9, 18, 34, 158, 8), R(338, 18, 363, 158, 8)]; m = t.screen(186, 88, 130, 72, 7.5, .16, .12, lip=(11, 8, 11), y0=-.03); door = R(212, 174, 344, 192, 4); t.plate('case', O.difference(unary_union([m.buffer(-.004), *gr, door])), -.03, .5, .045)
    for a in (9, 338): t.plate('dark', R(a - 1, 17, a + 26, 159, 8), .06, .08, .002); [t.plate('case', R(a, 21 + i * 4.6, a + 25, 23.6 + i * 4.6, 1), .0, .06, .006) for i in range(30)]
    t.plate('dark', door.buffer(.02), .02, .05, .002)
    for i, k in enumerate(('yel', 'wht', 'rd')): x = 228 + i * 18; t.S.turn(k, [(.030, -.02), (.058, -.02), (.062, -.01), (.062, .03)], 40, at=(X(x), 0, Z(183))); t.S.turn('gold', [(.018, -.015), (.032, -.015), (.034, .02)], 32, at=(X(x), 0, Z(183)))
    for i in range(4): t.plate('key', R(284 + i * 14, 179, 295 + i * 14, 187, 1.6), -.02, .03, .008)
    t.plate('white', R(166, 180.5, 200, 185.5, .6), -.038, -.02, .001); t.plate('key', R(28, 177, 46, 189, 5), -.055, .0, .012); t.S.turn('green', [(0, -.045), (.012, -.042), (.017, -.02)], 24, at=(X(56), 0, Z(183))); return t
def noughties(q):   # silver, its glass flat at last
    t = TV(q); g = noise(512, 9, 3, 6, 6); t.mat('case', (.60, .61, .63), rough=.34, metal=.35, tex=.97 + .06 * g, uv=2.); t.mat('mask', (.022, .022, .025), rough=.3, spec=.55); t.mat('dark', (.10, .10, .11), rough=.7); t.mat('steel', (.75, .75, .77), rough=.16, metal=1.); t.mat('blue', (.1, .3, .9), emit=(.25, 1.2, 5.))
    dots = unary_union([sg.Point(X(x + (j % 2) * 2.4), Z(24 + j * 4.15)).buffer(.0125, 6) for x0 in (11, 340) for j in range(36) for x in np.arange(x0, x0 + 21, 4.8)]); O = R(0, 0, W, H, 13); m = t.screen(186, 90, 135, 74, 16, .07, .015, lip=(6, 6, 18), y0=-.02); t.plate('case', O.difference(unary_union([m.buffer(-.004), dots])), -.03, .5, .04); t.plate('dark', R(8, 18, 364, 178).difference(m.buffer(.02)), .06, .08, .002)
    t.plate('steel', R(40, 182, 332, 183.2), -.036, -.02, .003); [t.plate('steel', R(262 + i * 15, 187, 273 + i * 15, 191, 1.6), -.05, -.02, .006) for i in range(5)]; t.S.turn('steel', [(0, -.05), (.05, -.05), (.056, -.02)], 40, at=(X(186), 0, Z(191))); t.S.turn('blue', [(0, -.055), (.018, -.055), (.02, -.04)], 24, at=(X(186), 0, Z(191))); return t
def tens(q):   # nothing but picture
    t = TV(q); t.mat('case', (.012, .012, .014), rough=.22, spec=.7); t.mat('mask', (.008, .008, .009), rough=.3); t.mat('steel', (.55, .55, .58), rough=.2, metal=1.); m = t.screen(186, 98, 180, 93, 60, .012, .0, lip=(1, 1, 60)); t.plate('case', R(0, 0, W, H, 5).difference(m.buffer(-.004)), -.02, .08, .014); t.plate('steel', R(0, 197.6, W, 200, 1.), -.03, .06, .008); return t
ALL = {'t1': fifties, 't2': sixties, 't3': seventies, 't4': eighties, 't5': nineties, 't6': noughties, 't7': tens}
def shoot(k, out, q, z=3):
    t = ALL[k](q); S = t.S; w, h = W * z, H * z; D = 15.; m = (0, 0, 0)
    S.lamp((-3.4, -6.5, 5.6), m, 4.2, 3.2, (3.5, 3.2, 2.8)); S.lamp((4.8, -7, 2.4), m, 2.4, 4.4, (1.0, 1.08, 1.25)); S.lamp((0, -5, -5.2), m, 6, 2, (.30, .28, .30)); S.lamp((.0, -9.5, 7.6), m, 7, 1.6, (1.0, 1.0, 1.0))
    S.lamp((0, -17, 0), m, 16, 16, (.16, .16, .17))   # the room round it; never a sky, or it'd fill the corners
    im, a = S.shoot(('eye', (0, -D - .02, 0), (0, 0, 0), math.degrees(2 * math.atan(1.86 / D))), w, h, 32 if q else 96, depth=6, alpha=True); im = np.clip(im * 1.62, 0, None); x = im * (2.51 * im + .03) / (im * (2.43 * im + .59) + .14); x = np.clip(x, 0, 1) ** (1 / 2.2)
    cx, cy, A, B, n = t.o['s']; yy, xx = np.mgrid[0:h, 0:w]; e = (np.abs((xx + .5) / z - cx) / A) ** n + (np.abs((yy + .5) / z - cy) / B) ** n; r = np.where(e > 0, e, 1e-9) ** (1 / n); g = np.clip((1 - r) * min(A, B) * z / 1.2 + .5, 0, 1)[..., None]   # 1 on the glass
    lum = np.clip(x.max(2, keepdims=True) - .055, 0, 1); ra = np.clip(lum * .62, 0, .5); col = x * (1 - g) + g * np.where(ra > .004, np.clip(x / np.maximum(x.max(2, keepdims=True), .01), 0, 1), 0); al = np.clip(a, 0, 1)[..., None] * (1 - g) + g * ra; col = np.where(al > .003, col, 0)
    cv2.imwrite(f'{out}/{k}.png', (np.concatenate([np.clip(col, 0, 1)[..., ::-1], al], 2) * 255 + .5).astype(np.uint8)); json.dump(t.o, open(f'{out}/{k}.json', 'w')); print(k, t.o, flush=True)
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True); a = sys.argv[2:]; [shoot(k, sys.argv[1], 'q' in a) for k in ([x for x in a if x not in 'qf'] or ALL)]
