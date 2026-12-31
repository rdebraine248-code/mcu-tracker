# The dark room the page opens in: the show's own poster of a set on its stand (WandaVision Colored TV Poster: the ribbed drum lamp over it, the rubber plant in its basket, the skirting, the rug), in the black and white of the first episode, papered with the first wall.
# The set itself is left out (sets.py has it, finer than this, for going up close): only its shadow, its stand and its aerial are here. Two pictures: the room with nothing on, and what the screen's light alone does to it. python3 room.py OUT [q]
import os, sys, math, json, numpy as np, cv2
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H_, '../../doors'), H_]
import kit3d as K, walls; from kit3d import noise, rot; from sets import wood
W, H, Z = 412, 892, 3; SC = 1.0   # 100 of the screen's points to a unit, as everywhere; the set's 240 wide, its glass at 206, 470
X = lambda x: (x - W / 2) / 100; Y = lambda y: (H / 2 - y) / 100
def PROJ(cam, w, h):   # where a spot in the room falls in the picture
    e, t = np.array(cam[1], float), np.array(cam[2], float); f = t - e; f /= np.linalg.norm(f); r = np.cross(f, (0, 0, 1.)); r /= np.linalg.norm(r); u = np.cross(r, f); k = w / 2 / math.tan(math.radians(cam[3]) / 2); return lambda p: (lambda d: np.array([w / 2 + d @ r / (d @ f) * k, h / 2 - d @ u / (d @ f) * k]))(np.asarray(p, float) - e)
def leaf(S, k, base, yaw, up, L, w, droop):   # one leaf of the plant: a long oval, folded a little down its middle, bending over
    n, m = 14, 6; V = []; d = np.array([math.cos(yaw) * math.cos(up), math.sin(yaw) * math.cos(up), math.sin(up)]); s = np.cross(d, (0, 0, 1.)); s /= np.linalg.norm(s); u = np.cross(s, d)
    for i in range(n + 1):
        t = i / n; c = np.array(base) + d * L * t - np.array([0, 0, 1.]) * droop * L * t * t; hw = w * math.sin(math.pi * min(1, t * .97 + .03) ** .85) ** .8
        for j in range(-m, m + 1): q = j / m; V.append(c + s * hw * q + u * (abs(q) * hw * .35))
    F = []; c = 2 * m + 1
    for i in range(n):
        for j in range(2 * m): a = i * c + j; F += [(a, a + 1, a + c + 1), (a, a + c + 1, a + c)]
    S.add(k, V, F)
def go(lit, out, q):
    S = K.Set(); import mitsuba as mi; TX = walls.TX; pw, ph = 560, 760; pat = walls.damask(ph * TX, pw * TX); gn = walls.rep(noise(1024, 9, 4, 5, 5), ph * TX, pw * TX); pc = np.clip(.16 + pat * .10 + gn * .02, 0, 1)[..., None].repeat(3, 2).astype(np.float32); bm = lambda v: {'type': 'bitmap', 'bitmap': mi.Bitmap(np.ascontiguousarray(np.roll(v[::-1], (v.shape[0] // 2, v.shape[1] // 2), (0, 1)))), 'raw': True, 'wrap_mode': 'repeat'}
    S.b['wall'] = {'type': 'twosided', 'bsdf': {'type': 'bumpmap', 'arbitrary': bm((pat * .6 + gn * .4)[..., None].astype(np.float32)), 'scale': .02, 'bsdf': {'type': 'principled', 'base_color': bm(pc), 'roughness': .8, 'specular': .3}}}; S.m['wall'] = []; S.uv['wall'] = np.array([pw / 100, ph / 100]); S.e['wall'] = None
    g = lambda v: (v, v, v); wd = wood(14, .5, 1.45); S.mat('wood', g(.085), rough=.32, tex=wd, uv=.7, clear=.3); S.mat('white', g(.34), rough=.5); S.mat('rib', g(.10), rough=.4, tex=wood(3, .6, 1.3, 1), uv=.5); S.mat('shade', g(.62), rough=.9); S.mat('steel', g(.6), rough=.2, metal=1.); S.mat('leaf', g(.11), rough=.25, spec=.6, clear=.5); S.mat('stem', g(.06), rough=.7); n = noise(512, 8, 4); S.mat('rug', g(.115), rough=1., tex=.4 + n * 1.3, bump=noise(512, 9, 2, 6, 6), bs=.06, uv=1.6); S.mat('floor', g(.07), rough=.35, tex=wood(9, .5, 1.4), uv=1.2)
    a = np.indices((512, 512)); wv = (np.sin(a[1] / 512 * 2 * math.pi * 12 + (a[0] // 21 % 2) * math.pi) * .5 + .5) * (.6 + .4 * np.sin(a[0] % 21 / 21 * math.pi)); S.mat('basket', g(.26), rough=.8, tex=.45 + .8 * wv, bump=wv, bs=.05, uv=.9); S.mat('box', g(.01), rough=.9)
    fl = Y(748); walls.plane(S, 'wall', -2.8, 2.8, fl - .1, fl + 9.4, 0); S.box('white', -3, 3, -.05, 0, fl, fl + .34, .02); S.box('white', -3, 3, -.075, 0, fl + .30, fl + .36, .015); S.add('floor', [(-6, .1, fl), (6, .1, fl), (6, -9, fl), (-6, -9, fl)], [(0, 1, 2), (0, 2, 3)]); S.box('rug', -2.55, 2.55, -5.2, -.55, fl - .02, fl + .025, .01)
    y0, y1 = -1.55, -.50; top = Y(470 + 100 / 372 * 240 + 6)   # what it stands on
    S.box('wood', -1.36, 1.36, y0 - .02, y1 + .1, top - .10, top, .02); S.box('wood', -1.18, 1.18, y0 + .06, y1, top - .36, top - .10, .01); S.box('steel', -.06, .06, y0 + .03, y0 + .08, top - .24, top - .21, .01)
    for sx in (-1, 1):
        for y in (y0 + .08, y1 - .02): S.pipe('wood', (sx * 1.12, y, top - .34), (sx * 1.30, y - (.08 if y < -1 else -.06), fl), .055, 20, .03)
    hh = 100 / 372 * 2.40 * 2; S.box('box', -1.14, 1.14, y0 + .10, y1 - .1, top, top + hh * .96, .06); at = top + hh * .97   # where the set is
    S.turn('steel', [(0, -.08), (.09, -.08), (.10, .0), (.10, .05)], 40, M=rot(-90, 'x') @ np.eye(3), at=(.15, -.95, at + .06)); S.pipe('steel', (.12, -.95, at + .08), (-.62, -.95, at + 1.02), .013, 12, .008); S.pipe('steel', (.18, -.95, at + .08), (.86, -.95, at + 1.16), .013, 12, .008); [S.blobs('steel', np.array([p]), np.array([[.022] * 3])) for p in ((-.62, -.95, at + 1.02), (.86, -.95, at + 1.16))]
    # the lamp
    cx, cy, cz = .0, -1.25, Y(118); R, hz = .92, .34; t = np.linspace(0, 2 * math.pi, 97)[:-1]; c = np.c_[np.cos(t), np.sin(t)]
    def tube(k, r, z0, z1): n = len(c); V = np.r_[np.c_[cx + c * [r, 1], np.full(n, z0)], np.c_[cx + c * [r, 1], np.full(n, z1)]]; V[:, 1] = np.r_[c[:, 1], c[:, 1]] * r + cy; V[:, 0] = np.r_[c[:, 0], c[:, 0]] * r + cx; i = np.arange(n); j = (i + 1) % n; S.add(k, V, np.r_[np.c_[i, j, n + j], np.c_[i, n + j, n + i]])
    tube('shade', R - .05, cz - hz, cz + hz); tube('rib', R + .005, cz - .05, cz + .05); tube('rib', R + .005, cz - hz - .02, cz - hz + .05); tube('rib', R + .005, cz + hz - .05, cz + hz + .02); V = np.r_[[(cx, cy, cz - hz + .02)], np.c_[cx + c[:, 0] * (R - .05), cy + c[:, 1] * (R - .05), np.full(96, cz - hz + .02)]]; S.add('shade', V, [(0, i + 1, (i + 1) % 96 + 1) for i in range(96)])
    for i in range(26): a_ = i * 2 * math.pi / 26; p = np.array([cx + math.cos(a_) * R, cy + math.sin(a_) * R]); S.pipe('rib', (*p, cz - hz), (*p, cz), .028, 10, .045); S.pipe('rib', (*p, cz), (*p, cz + hz), .045, 10, .028)
    S.pipe('steel', (cx, cy, cz + .1), (cx, cy, 5.2), .02, 12); S.turn('steel', [(0, -.03), (.05, -.03), (.07, .0), (.07, .03)], 32, M=rot(90, 'x'), at=(cx, cy, cz - hz))
    # the plant
    r = np.random.default_rng(5); px, py = -1.60, -1.0; b = 40
    for i in range(6): z0 = fl + .02 + i * .115; w0 = .36 + .10 * math.sin((i + .5) / 6 * math.pi * .8); S.ring('basket', w0, .066, 64, 14, M=rot(90, 'x'), at=(px, py, z0 + .05))
    for sx, L in ((-.05, 2.75), (.10, 2.1), (.02, 1.45)):
        S.pipe('stem', (px + sx, py, fl + .5), (px + sx * 2.2, py - .05, fl + .5 + L), .026, 10, .014); n_ = int(L * 4.4)
        for i in range(n_): f = .22 + .78 * i / (n_ - 1); yaw = i * 2.4 + sx * 9; leaf(S, 'leaf', (px + sx * (1 + 1.2 * f), py - .05 * f, fl + .5 + L * f), yaw, .35 + .75 * f ** 3, .56 * r.uniform(.8, 1.15), .155, .42)
    m = (0, -.4, 0); D = 11.; e = (0, -D, .25)
    if lit: gz = Y(470); S.lamp((-.22, y0 + .02, gz), (-.22, -9, gz - .6), 1.45, .98, (5.2, 5.2, 5.2)); S.lamp((-.2, -12.5, .4), (-.2, 0, .2), 3.4, 2.6, (4.2, 4.2, 4.2)); sky = (.004, .004, .004)
    else: S.lamp((-5.2, -4.5, 3.4), (.4, 0, -.4), 1.2, 2.4, (9, 9, 9)); sky = (.05, .05, .05)
    im = S.shoot(('eye', e, (0, 0, 0), 2 * math.degrees(math.atan(W / 200 / D * 1.0))), W * Z, H * Z, 24 if q else 128, sky=sky, depth=5); np.save(f'{out}/room{lit}.npy', im.astype(np.float32)); im = im * 1.5; yy, xx = np.mgrid[0:H * Z, 0:W * Z] / Z; project = PROJ; pr = project(('eye', e, (0, 0, 0), 2 * math.degrees(math.atan(W / 200 / D))), W, H); yf = y0 + .06; a_ = pr((-1.2, yf, top + .02)); b_ = pr((1.2, yf, top + .02)); w_ = float(b_[0] - a_[0]); json.dump([float(a_[0]), float(a_[1] - w_ * 200 / 372), w_, w_ * 200 / 372], open(f'{out}/room.json', 'w')); x = im * (2.51 * im + .03) / (im * (2.43 * im + .59) + .14); g_ = np.clip(x, 0, 1).mean(2) ** (1 / 2.2); cv2.imwrite(f'{out}/room{lit}.png', (g_ * 255 + .5).astype(np.uint8)); print(lit, flush=True)
if __name__ == '__main__': os.makedirs(sys.argv[1], exist_ok=True); [go(int(k), sys.argv[1], 'q' in sys.argv) for k in ([a for a in sys.argv[2:] if a in ('0', '1')] or '01')]
