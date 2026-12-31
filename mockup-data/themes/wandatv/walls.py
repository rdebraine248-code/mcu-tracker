# What the televisions stand in front of: the wall of each decade, after the show's own (the damask in Vision's poster, the green lattice in Wanda's, the panelling and the sage paper in the two posters with a set on its own, the white woodwork and blue paint of episode seven), with a shelf to each.
# Where the paper's torn, the Hex shows. Under the last of them is Mount Wundagore: its rock, and slabs of it carved as the wall of her temple is (Darkhold Transcripts Wundagore). PYTHONPATH as for ../../doors. python3 walls.py OUT [q] [names]
import os, sys, math, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../doors'))
import kit3d as K
from kit3d import noise, rot
FLIP = True; W, ROW, UP, TVH, SH = 412, 233, 30, 183, 20; TX = 4   # a row: 30 above the set, the set, its shelf
G = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
def rep(n, h, w): return np.tile(n, (h // n.shape[0] + 1, w // n.shape[1] + 1))[:h, :w]
def poly(im, P, v=1., w=0): P = [np.round(np.asarray(p, float) * 16).astype(np.int32) for p in P]; cv2.fillPoly(im, P, v, cv2.LINE_AA, 4) if not w else cv2.polylines(im, P, False, v, w, cv2.LINE_AA, 4)
# her crown, flat: horns, the ribs down to the middle, the point between the eyes
CROWN = np.array([[-1, -1.0], [-1.03, -.45], [-.80, .06], [-.42, .34], [-.13, .52], [0, 1.0], [.13, .52], [.42, .34], [.80, .06], [1.03, -.45], [1, -1.0], [.80, -.52], [.40, -.22], [0, .10], [-.40, -.22], [-.80, -.52]])
def smooth(P, k=8): P = np.vstack([P, P[:1]]); t = np.arange(len(P)); u = np.linspace(0, len(P) - 1, (len(P) - 1) * k + 1); from scipy.interpolate import PchipInterpolator as C; return np.c_[C(t, P[:, 0])(u), C(t, P[:, 1])(u)]
def damask(h, w):   # an ogee net, and in every eye of it, if you look, her crown
    a = np.zeros((h, w), np.float32); px, py = 62 * TX, 92 * TX; y = np.arange(-py, h + py, 4.)
    for i in range(-1, int(w / px) + 2):
        for s in (-1, 1):
            for o, t in ((0, 7), (11, 3)): x = i * px + s * (px / 2 - 5) * np.sin(2 * math.pi * y / py) ** 1 * .96 + s * o; poly(a, [np.c_[x + px / 2 * (0), y]], 1., t)
    for r in range(-1, int(h / py * 2) + 2):
        for i in range(-1, int(w / px) + 2):
            cx, cy = (i + (.5 if 0 else 0)) * px + px / 2 * (r % 2), r * py / 2 + py / 4 + 0
            C = smooth(CROWN) * (14 * TX, 12.5 * TX) + (cx, cy - 2 * TX); poly(a, [C], 1.)
            for k in range(7): q = math.radians(-90 + (k - 3) * 24); L = (17 + 6 * math.cos(math.radians((k - 3) * 24))) * TX; c = np.array([cx, cy + 0 * TX]); d = np.array([math.cos(q), math.sin(q)]); n = np.array([-d[1], d[0]]); u = np.linspace(0, 1, 12); wd = np.sin(u * math.pi) * 2.0 * TX; b = c + d * L * .80; P = np.r_[b + d * np.c_[u * 9 * TX] + n * wd[:, None], (b + d * np.c_[u * 9 * TX] - n * wd[:, None])[::-1]]; poly(a, [P], 1.)
            for s in (-1, 1): poly(a, [np.c_[cx + s * np.linspace(1, 10, 14) * TX, cy + (13 + 8 * np.sin(np.linspace(0, 2.6, 14))) * TX]], 1., 6)
    return G(a, 1.2)
def lattice(h, w):   # the green paper behind her: a net of fine double lines, a little star at every knot
    a = np.zeros((h, w), np.float32); p = 46 * TX
    for i in range(-int(h / p) - 2, int((w + h) / p) + 3):
        for o in (-5, 5): poly(a, [np.array([[i * p + o, 0], [i * p + o + h * .72, h]])], .8, 3); poly(a, [np.array([[i * p + o, 0], [i * p + o - h * .72, h]])], .8, 3)
    q = p / 2 / .72
    for r in range(-1, int(h / q) + 2):
        for i in range(-2, int(w / p) + 3):
            c = np.array([i * p + (p / 2 if r % 2 else 0), r * q])
            for k in range(8): t = k * math.pi / 4; L = (11 if k % 2 == 0 else 6) * TX; d = np.array([math.cos(t), math.sin(t)]); n = np.array([-d[1], d[0]]); poly(a, [np.array([c, c + d * L * .4 + n * 1.5 * TX, c + d * L, c + d * L * .4 - n * 1.5 * TX])], 1.)
    return G(a, 1.)
def squiggle(h, w):   # the nineties, as the show's own card for them has it
    r = np.random.default_rng(6); a = np.zeros((h, w), np.float32); s = 19 * TX
    for y in range(-1, h // s + 2):
        for x in range(-1, w // s + 2):
            c = np.array([x * s + (s / 2 if y % 2 else 0), y * s], float) + r.uniform(-3, 3, 2) * TX; t = r.uniform(0, math.pi); u = np.linspace(-1, 1, 24); L = r.uniform(5, 8) * TX; P = np.c_[u * L, np.sin(u * math.pi * r.choice([1, 1.5])) * 3.4 * TX]; R_ = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]); poly(a, [P @ R_.T + c], 1., int(2.5 * TX))
    return G(a, 1.)
def boards(h, w, bw, seed):   # board by board, each with grain of its own
    from sets import wood
    o = np.zeros((h, w), np.float32); b = np.zeros((h, w), np.float32); x = 0; r = np.random.default_rng(seed); gr = wood(seed, .35, 1.5, 1, 2048); k = 0
    while x < w: d = int(bw * TX * r.uniform(.8, 1.25)); d = min(d, w - x); q = r.integers(0, 2048 - 4); o[:, x:x + d] = rep(np.roll(gr, (q, q * 3), (0, 1)), h, d) * r.uniform(.78, 1.15); b[:, x:x + d] = 1; g = 2 * TX; b[:, x:x + g] = 0; o[:, x:x + g] *= .16; x += d; k += 1
    return o, G(b, 2)
def hexed(h, w, seed=3):   # what's behind it all: fine level lines of red that bend, chips where it's being made over, a cold blue in it here and there
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); n = rep(noise(1024, 6, seed, .6, 1.6), h, w); m = rep(noise(1024, 5, seed + 5), h, w); f = rep(noise(1024, 9, seed + 9, .5, 40), h, w); ln = .5 + .5 * np.sin((y + n * 90) / TX * 2 * math.pi / 2.6); v = (.30 + .9 * n * n) * (.55 + .45 * ln) * (.55 + .8 * f)
    r = np.random.default_rng(seed); c = cv2.resize((r.random((h // (3 * TX), w // (3 * TX))) ** 9).astype(np.float32), (w, h), interpolation=cv2.INTER_NEAREST) * np.clip(m * 3 - 1.4, 0, 1)
    c = c * .55; R_ = v * 1.25 + c * 1.6; G_ = v ** 3 * .16 + c * .42; B_ = v * .20 + np.clip(m - .5, 0, 1) * 1.1 * v + c * .8; return np.stack([np.clip(R_, 0, 3) ** 1.5, G_ ** 1.2, np.clip(B_, 0, 3) ** 1.35 * .62], 2)
GL = [[[(0, 0), (0, 1)], [(0, 0), (.7, 0), (.7, .35)], [(0, .55), (.55, .55), (.75, 1)]], [[(.35, 0), (.35, 1)], [(0, .25), (.75, .1)], [(.35, .6), (.8, .85)]], [[(0, 1), (.4, 0), (.8, 1)], [(.4, .45), (.4, 1)]], [[(0, 0), (.7, 0), (.7, .6), (.1, .6), (.1, 1), (.8, 1)]], [[(.1, 0), (.1, .7), (.75, .7)], [(.75, 0), (.75, 1)]], [[(.4, 0), (.4, 1)], [(0, .1), (.4, .5), (.8, .1)]], [[(0, .1), (.8, .1)], [(.25, .1), (.1, 1)], [(.6, .1), (.75, 1)]], [[(.05, 0), (.75, .5), (.05, 1)], [(.4, .28), (.4, .72)]], [[(0, 1), (0, .3), (.4, 0), (.8, .3), (.8, 1)]], [[(.1, 0), (.7, 0), (.35, .5), (.75, 1), (0, 1)]]]
def runes(a, c, R, h, seed, v=1., w=5, gap=.62, a0=0., a1=360.):   # letters round a ring, feet to the middle
    r = np.random.default_rng(seed); t = a0; L = 0
    while t < a1 - 2:
        g = GL[r.integers(len(GL))]; q = math.radians(t); d = np.array([math.cos(q), math.sin(q)]); n = np.array([-d[1], d[0]])
        for s in g: P = np.array(s, float); poly(a, [np.asarray(c) + d * (R + h / 2) - d * (P[:, 1:] * h) + n * ((P[:, :1] - .4) * h * .85)], v, w)
        t += math.degrees(h * (gap + .45) / R)
def ring(a, c, R, v, w): cv2.circle(a, tuple(int(q * 16) for q in c), int(R * 16), v, w, cv2.LINE_AA, 4)
def slab(k):   # carved: 1 is as it was, 0 is cut deepest; round the middle, where the chapter's name goes, it's left plain
    h, w = 120 * TX, 344 * TX; a = np.ones((h, w), np.float32); u = TX
    for s in (0, 1):
        c = np.array([(44 if s == 0 else 300) * u, 60 * u], float)
        for R, wd in ((55, 5), (52, 2), (36, 4), (33.6, 2)): ring(a, c, R * u, .25, wd)
        runes(a, c, 44 * u, 9.5 * u, 3 + s + k * 7, .1, 5)
        if (k + s) % 3 == 0:   # the eye in the middle of it
            t = np.linspace(-1, 1, 40); E = np.r_[np.c_[t * 26, -11 * (1 - t * t)], np.c_[t[::-1] * 26, 11 * (1 - t * t)]] * u + c; poly(a, [np.vstack([E, E[:1]])], .1, 6); ring(a, c, 9 * u, .15, 5); cv2.circle(a, tuple(int(q * 16) for q in c), int(4 * u * 16), 0., -1, cv2.LINE_AA, 4); [poly(a, [np.array([c + (x * u, -(15 - abs(x) * .22) * u), c + (x * 1.22 * u, -(21 - abs(x) * .3) * u)])], .3, 4) for x in (-18, -12, -6, 0, 6, 12, 18)]; [poly(a, [np.array([c + (x * u, (15 - abs(x) * .22) * u), c + (x * 1.22 * u, (21 - abs(x) * .3) * u)])], .3, 4) for x in (-12, -6, 0, 6, 12)]
        elif (k + s) % 3 == 1:   # rings in rings, like a cut log
            [ring(a, c + np.array([math.sin(q * 2.1), math.cos(q * 1.7)]) * .8 * u, (4 + q * 3.5) * u, .15 if q % 2 else .35, 4) for q in range(8)]
        else:   # her crown
            poly(a, [smooth(CROWN) * (21 * u, 21 * u) + c], .12)
    for s in (0, 1):   # a cord of bone up each side of the plain part
        x0 = (107 if s == 0 else 237) * u
        for i in range(-1, 17): y = (i * 8 + 2) * u; t = np.linspace(0, 1, 12); poly(a, [np.c_[x0 + (-4.5 + 9 * t) * u, y + (np.sin(t * math.pi) * -3.6 + t * 0) * u]], .2, 6)
        [poly(a, [np.array([[x0 + o * u, 0], [x0 + o * u, h]])], .45, 3) for o in (-6.5, 6.5)]
    return G(a, 1.3)
def plane(S, k, x0, x1, z0, z1, y, hm=None, amp=0., n=0):   # a wall facing you; hm: how far each spot stands out
    if hm is None: S.add(k, [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], [(0, 1, 2), (0, 2, 3)]); return
    h, w = hm.shape; X, Zq = np.meshgrid(np.linspace(x0, x1, w), np.linspace(z1, z0, h)); V = np.c_[X.ravel(), (y - hm * amp).ravel(), Zq.ravel()]; i = np.arange((h - 1) * w).reshape(h - 1, w)[:, :-1].ravel(); S.add(k, V, np.r_[np.c_[i, i + w, i + w + 1], np.c_[i, i + w + 1, i + 1]])
def room(k, out, q, z=3):
    rows = {'w1': 660}.get(k, ROW + 80); h, w = rows, W + 8; th, tw = h * TX, w * TX; S = K.Set(); from sets import wood; uv = 1.; al = lambda c, t: np.asarray(c, np.float32) * t[..., None]; gn = rep(noise(1024, 9, 4, 5, 5), th, tw); soft = rep(noise(1024, 4, 8), th, tw); LO = -(h - SH) / 100.; b = None; amp = .012; wain = None
    if k == 'w1': m = damask(th, tw); t = al((.052, .052, .052), .80 + .4 * soft) + al((.030, .030, .030), m * (.8 + .4 * gn)); b = m * .6 + gn * .4; shelf = (.115, .115, .115)
    if k == 'w2': m = lattice(th, tw); t = al((.070, .200, .175), .80 + .3 * soft) + al((.20, .30, .25), m * (.6 + .4 * gn)); b = m * .5 + gn * .5; shelf = (.36, .150, .055)
    if k == 'w3': g, b = boards(th, tw, 62, 21); t = al((.160, .070, .030), g); amp = .05; shelf = (.15, .062, .028)
    if k == 'w4': n = rep(noise(1024, 8, 31, 1.2, 9), th, tw); t = al((.205, .205, .135), .72 + .5 * n); b = n; amp = .03; shelf = (.105, .045, .022); wain = (.115, .046, .022)
    if k == 'w5': m = squiggle(th, tw); t = al((.235, .100, .260), .85 + .25 * soft) * (1 - m[..., None]) + al((.052, .030, .090), m); b = gn; amp = .006; shelf = (.030, .030, .036)
    if k == 'w6': t = al((.105, .190, .225), .88 + .2 * soft); b = gn; amp = .006; shelf = (.56, .55, .52); wain = (.56, .55, .52)
    if k == 'w7': t = None; shelf = (.05, .045, .05)
    lin = lambda a: np.clip(a, .002, .9).astype(np.float32); x0, x1 = -w / 200, w / 200; one = np.ones(1, np.float32)
    def tex(n, a, hh=None, s=.02, rough=.8, emit=None):
        import mitsuba as mi; fz = (LO - SH / 100) / (h / 100.) % 1; bm = lambda v: {'type': 'bitmap', 'bitmap': mi.Bitmap(np.ascontiguousarray(np.roll(v[::-1] if FLIP else v, (int(round(fz * len(v))) * (1 if FLIP else -1), v.shape[1] // 2), (0, 1)).astype(np.float32))), 'raw': True, 'wrap_mode': 'repeat'}; f = {'type': 'principled', 'base_color': bm(lin(a)), 'roughness': rough, 'specular': .3}
        if hh is not None: f = {'type': 'bumpmap', 'arbitrary': bm(hh[..., None]), 'scale': s, 'bsdf': f}
        S.b[n] = {'type': 'twosided', 'bsdf': f}; S.m[n] = []; S.uv[n] = np.array([w / 100., h / 100.]); S.e[n] = emit
    S.mat('shelf', (.5, .5, .5) if k == 'w1' else shelf, rough=.35, tex=(wood(5, .5, 1.4) * (.23 if k == 'w1' else 1.)) if k in ('w1', 'w2', 'w3', 'w4') else None, uv=.4, clear=.3); S.mat('set', (.01, .01, .01), rough=.9)
    HX = hexed(th, tw, 3 + int(k[1])); hole = np.zeros((th, tw), np.float32)
    # where it's torn: (middle x, y up from the shelf, half width, half height, seed)
    T = {'w1': [(404, 226, 66, 38, 3)], 'w2': [(8, 186, 34, 46, 4)], 'w3': [(404, 170, 30, 60, 5)], 'w4': [(404, 205, 40, 34, 8)], 'w5': [(6, 150, 26, 70, 11)], 'w6': [(406, 190, 32, 48, 13)]}.get(k, []); yy, xx = np.mgrid[0:th, 0:tw].astype(np.float32) / TX
    for cx, up, a, c, sd in T:
        n1 = rep(noise(1024, 7, sd, 1.5, 1.5 if k != 'w3' else .5), th, tw) - .5; n2 = rep(noise(1024, 9, sd + 1, 6 if k != 'w3' else 26, 6 if k != 'w3' else 2), th, tw) - .5; d = np.hypot((xx - 4 - cx) / a, (yy - (h - SH - up)) / c) + n1 * .9 + n2 * (.26 if k != 'w3' else .55); hole = np.maximum(hole, np.clip((1 - d) * 26, 0, 1))
    if k == 'w7': hole[:] = 1
    im0 = None
    if t is not None:
        rim = np.clip(G(hole, 7) * 2.2, 0, 1) * (1 - hole); fib = np.clip(rim * 1.6 - .45 + (gn - .5) * .9, 0, 1); pc = {'w1': (.55, .55, .55), 'w3': (.36, .20, .10)}.get(k, (.60, .55, .46)); t = t * (1 - fib[..., None]) + np.array(pc, np.float32) * fib[..., None] * .8; b = b * (1 - rim) + rim * (.6 + gn * .6); tex('wall', t, b, amp)
        plane(S, 'wall', x0, x1, LO - SH / 100, LO - SH / 100 + h / 100, 0.)
    else: tex('wall', np.full((4, 4, 3), .02, np.float32)); plane(S, 'wall', x0, x1, LO, LO + h / 100, 0.)
    if wain is not None:   # panelled woodwork as far up as the middle of the set
        S.mat('wain', wain, rough=.35 if k == 'w4' else .45, tex=wood(12, .5, 1.4, 1) if k == 'w4' else None, uv=.5); top = LO + 1.12; S.box('wain', x0, x1, -.06, 0, LO, top, .004); S.box('wain', x0, x1, -.13, 0, top, top + .07, .02); S.box('wain', x0, x1, -.09, 0, top - .06, top, .012)
        for i in range(-3, 4): c = i * 1.02; S.box('wain', c - .40, c + .40, -.095, 0, LO + .12, top - .16, .03); 
    P = np.array([(0, LO), (-1.02, LO - .10), (-1.02, LO - .19), (0, LO - .19)]); V = np.r_[np.c_[np.full(4, x0 - .2), P], np.c_[np.full(4, x1 + .2), P]]; S.add('shelf', V, [(a, b_, c) for i in range(4) for a, b_, c in ((i, (i + 1) % 4, 4 + (i + 1) % 4), (i, 4 + (i + 1) % 4, 4 + i))]); S.box('set', -1.63, 1.63, -.80, -.12, LO - .06, LO + 1.62, .05)
    D = 24.; mz = LO - SH / 100 + h / 200; m = (0, 0, LO + 1.1); fv = math.degrees(2 * math.atan(w / 200 / D)); S.lamp((-3.6, -6, LO + 5.4), m, 1.7, 1.5, (15, 12.6, 9.6) if k != 'w1' else (13, 13, 13)); S.lamp((3.5, -7, LO + 2.8), m, 3, 3, (.75, .85, 1.1) if k != 'w1' else (.9, .9, .9))
    if k == 'w1': S.lamp((-2.6, -4.6, LO + 8.2), (0, 0, LO + 4.6), 1.6, 1.6, (10, 10, 10))
    im = S.shoot(('eye', (0, -D, mz), (0, 0, mz), fv), w * z, h * z, 24 if q else 128, sky=(.045, .04, .05), depth=4, hide=())
    H_ = cv2.resize(hole, (w * z, h * z), interpolation=cv2.INTER_AREA)[..., None]; hx = cv2.resize(HX.astype(np.float32), (w * z, h * z), interpolation=cv2.INTER_AREA); yq, xq = np.mgrid[0:h * z, 0:w * z].astype(np.float32) / z
    blk = ((np.abs(xq - w / 2) < 171) & (yq > h - SH - 172) & (yq < h - SH + 12)) | (yq > h - SH - 1); H_ = H_ * (1 - blk[..., None]); inner = np.clip(1 - G(1 - H_[..., 0], 4 * z / 3), 0, 1)[..., None]; hx = hx * (.35 + .75 * inner)
    if k == 'w7':   # the wall of it, close to: a seam of light either side, brightest where it meets the ground
        for sx in (15., w - 15.): d = np.abs(xq - sx + np.sin(yq / 11) * .5); hx = hx + (np.exp(-d / 1.3) * 2.2)[..., None] * np.array([1, .72, .74]) + (np.exp(-d / 9) * .6)[..., None] * np.array([1, .12, .3])
    im = im * (1 - H_) + hx * H_ * np.array([1, .8, .6]) * (.27 if k != 'w7' else .17); spill = G(H_[..., 0], 16 * z)[..., None] * (1 - H_) * (1 - 0 * H_); im = im * (1 + spill * np.array([3.4, .2, .9])) + spill * np.array([.050, .002, .012]) * (1 if k != 'w7' else 2.5)
    im = im * 1.9; x = im * (2.51 * im + .03) / (im * (2.43 * im + .59) + .14); x = np.clip(x, 0, 1) ** (1 / 2.2); vg = 1 - .30 * np.clip(np.abs(xq - w / 2) / (w / 2), 0, 1)[..., None] ** 3; x = (x * vg)[:, 4 * z:-4 * z]; cv2.imwrite(f'{out}/{k}.png', (x[..., ::-1] * 255 + .5).astype(np.uint8)); print(k, flush=True)
def rock(k, out, q, z=3):   # s1-s3 slabs, r the rock they're cut in
    S = K.Set(); n1, n2, n3 = noise(1024, 9, 5, 2, 2), noise(1024, 9, 6, 5, 5), noise(1024, 5, 12)
    if k == 'r': w, h = 412, 412; hh, ww = h * 2, w * 2; hm = np.abs(noise(1024, 8, 15, 1.5, 1.1) - .5) * 2; hm = cv2.resize(np.maximum(cv2.resize(hm, (ww, hh)), .15), (ww, hh)); f = cv2.resize(n2, (ww, hh)); H_ = .75 * hm + .22 * f; amp = .42; cut = np.zeros((hh, ww), np.float32)
    else: w, h = 344, 120; hh, ww = h * 3, w * 3; c = cv2.resize(slab(int(k[1])), (ww, hh), interpolation=cv2.INTER_AREA); e = np.minimum.reduce([*np.mgrid[0:hh, 0:ww].astype(np.float32), *(np.array([[hh - 1], [ww - 1]])[..., None] - np.mgrid[0:hh, 0:ww]).astype(np.float32)]); ed = np.clip((e + (cv2.resize(n1, (ww, hh)) - .5) * 9) / 9, 0, 1) ** .6; H_ = ed * .8 + c * .55 + .10 * cv2.resize(n2, (ww, hh)) + .13 * cv2.resize(n1, (ww, hh)); amp = .085; cut = 1 - c
    S.mat('stone', (.085, .078, .088), rough=.62, spec=.45, tex=.6 + .8 * n2, bump=n2, bs=.012, uv=.8); plane(S, 'stone', -w / 200, w / 200, -h / 200, h / 200, 0, H_.astype(np.float32), amp); D = 24.; m = (0, 0, 0)
    B_ = k == 'r'; S.lamp((-9, -5.5, 8) if B_ else (-3.2, -1.7, 3.0), m, 3.4 if B_ else 1.6, 3 if B_ else 1.2, (34, 28, 31) if B_ else (21, 17, 19)); S.lamp((9, -5, -5) if B_ else (4.2, -2.2, -2.2), m, 3 if B_ else 1.4, 3 if B_ else 1.6, (11, 1.2, 2.6) if B_ else (9.0, 1.1, 2.3)); S.lamp((0, -9, 8 if B_ else 2), m, 5, 3, (.55, .5, .7))   # clear of the camera's own view
    im = S.shoot(('eye', (0, -D, 0), (0, 0, 0), math.degrees(2 * math.atan(w / 200 / D))), w * z, h * z, 24 if q else 128, sky=(.03, .025, .035), depth=4); cu = cv2.resize(cut, (w * z, h * z), interpolation=cv2.INTER_AREA)
    a = np.clip(cu * 1.6 - .5, 0, 1) ** 1.3 * (.35 + 1.1 * cv2.resize(n3, (w * z, h * z))); im = im + (a * .34)[..., None] * np.array([1.5, .05, .13]) + (G(a, 4 * z) * .26)[..., None] * np.array([1.2, .02, .10]); x = im * (2.51 * im + .03) / (im * (2.43 * im + .59) + .14); x = np.clip(x, 0, 1) ** (1 / 2.2)
    if k == 'r':   # it repeats going down
        x = x * np.clip(G(x.mean(2), 60 * z).mean() / np.maximum(G(x.mean(2).astype(np.float32), 60 * z), .02), .5, 2)[..., None] * .8; o = 60 * z; t = np.linspace(0, 1, o)[:, None, None]; x[:o] = x[:o] * t + x[-o:] * (1 - t); x = x[:-o]
    cv2.imwrite(f'{out}/{k}.png', (x[..., ::-1] * 255 + .5).astype(np.uint8)); print(k, x.shape, flush=True)
if __name__ == '__main__':
    os.makedirs(sys.argv[1], exist_ok=True); a = sys.argv[2:]
    for k in ([x for x in a if x not in 'qf'] or ['w1', 'w2', 'w3', 'w4', 'w5', 'w6', 'w7', 'r', 's0', 's1', 's2']): (room if k[0] == 'w' else rock)(k, sys.argv[1], 'q' in a)
