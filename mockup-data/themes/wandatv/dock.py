# The dock: the keys you change the channel with, ivory, on brushed metal set in wood. Two pictures: every key up, and every key pushed in with its lamp lit, so the page can show whichever one's down. python3 dock.py OUT [q]
import os, sys, math, numpy as np, cv2
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H_, '../../doors'), H_]
import kit3d as K; from kit3d import noise; from sets import wood
W, H, Z = 412, 92, 3; import shapely.geometry as sg
X = lambda x: (x - W / 2) / 100; Y = lambda y: (H / 2 - y) / 100
def R(x0, y0, x1, y1, r): r /= 100; return sg.box(X(x0) + r, Y(y1) + r, X(x1) - r, Y(y0) - r).buffer(r, 16)
def go(on, out, q):
    S = K.Set(); n = 512; br = cv2.GaussianBlur(np.random.default_rng(1).random((n, n)).astype(np.float32), (0, 0), 14, None, .6); br = (br - br.min()) / np.ptp(br); S.mat('wood', (.155, .066, .034), rough=.28, tex=wood(14, .5, 1.45), uv=.55, clear=.5); S.mat('alu', (.34, .33, .32), rough=.36, metal=.85, tex=.75 + .4 * br, bump=br, bs=.002); S.mat('dark', (.010, .010, .012), rough=.6); g = noise(512, 8, 3)
    S.mat('key', (.86, .78, .62) if not on else (.62, .02, .035), rough=.22, clear=.8, tex=.93 + .10 * g, emit=None); S.mat('lamp', (.1, .01, .01) if not on else (.9, .1, .1), rough=.2, emit=(9., .5, .7) if on else None); S.box('wood', X(-20), X(W + 20), -.10, .4, Y(9), Y(-3), .03); S.box('wood', X(-20), X(W + 20), -.10, .4, Y(H + 10), Y(H - 5), .03); S.box('alu', X(-20), X(W + 20), .02, .4, Y(H), Y(6), .004)
    c = W / 6
    for i in range(6):
        x0, x1 = i * c + 4, (i + 1) * c - 4; S.plate('dark', R(x0 - 1.6, 12.2, x1 + 1.6, 84.4, 9), .005, .1, .004); d = .0 if on else -.17; V = lambda a, y, b, e: [(X(a), y, Y(b)), (X(a), y, Y(e))]
        S.plate('key', R(x0, 14, x1, 82.6, 7), d, .3, .035); S.box('lamp', X((x0 + x1) / 2 - 8), X((x0 + x1) / 2 + 8), d - .012, d + .02, Y(20.4), Y(18.2), .004)
    m = (0, 0, 0); S.lamp((-3.0, -6, 4.8), m, 4, 2.4, (4.6, 4.2, 3.6)); S.lamp((4.6, -6, 1.8), m, 2.4, 3, (.9, .9, 1.1)); S.lamp((0, -9, 5), m, 7, 1.4, (1, 1, 1)); D = 15.; im = S.shoot(('eye', (0, -D, 0), (0, 0, 0), math.degrees(2 * math.atan(W / 200 / D))), W * Z, H * Z, 32 if q else 160, sky=(.07, .07, .075), depth=5); im = im * 1.6
    if on:   # lit from under: brightest at its middle
        yy, xx = np.mgrid[0:H * Z, 0:W * Z] / Z; cx = (np.floor(xx / c) + .5) * c; r_ = np.hypot((xx - cx) / 31, (yy - 46) / 38); im = im * (1 + (np.clip(1 - r_, 0, 1) ** 1.2 * 2.6)[..., None])
    im = im; x = im * (2.51 * im + .03) / (im * (2.43 * im + .59) + .14); cv2.imwrite(f'{out}/dock{"1" if on else "0"}.png', (np.clip(x, 0, 1) ** (1 / 2.2) * 255 + .5).astype(np.uint8)[..., ::-1])
if __name__ == '__main__': os.makedirs(sys.argv[1], exist_ok=True); go(0, sys.argv[1], 'q' in sys.argv); go(1, sys.argv[1], 'q' in sys.argv)
