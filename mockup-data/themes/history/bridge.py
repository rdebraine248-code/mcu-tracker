# What's behind the glass: the bridge of the Helicarrier, out of focus, as it is behind Fury's screen in The Avengers (stills at scifiinterfaces.com and pushing-pixels.org): the slatted wall with its small lights, the gallery of monitors over the amber strip, the pit of consoles, the pale floor light. python3 bridge.py OUT.webp [q]
import os, sys, math, numpy as np, cv2
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(H_, '../../doors')]
import kit3d as K; r = np.random.default_rng(8)
def go(out, q):
    S = K.Set(); g = lambda v, t=(1, 1, 1): tuple(v * c for c in t)
    S.mat('dark', g(.05, (.9, 1, 1.1)), rough=.5); S.mat('steel', g(.30, (.92, 1, 1.05)), rough=.28, metal=.8); S.mat('floor', g(.07, (.9, 1, 1.1)), rough=.22, metal=.4); S.mat('seat', (.42, .020, .024), rough=.6)
    BL, OR, WH, AM = (.30, .50, .85), (1.2, .52, .16), (1.5, 1.8, 2.4), (1.05, .48, .07); dim = lambda c: (lambda k: tuple(v * k for v in c))(r.choice((.05, .25, .6, 1.)))
    wall = 9.
    for i in range(16): z = 3.55 + i * .22; S.box('steel' if i % 5 == 0 else 'dark', -13, 13, wall, wall + .3, z, z + .15, .02)
    for i in range(24): S.lamp((r.uniform(-11, 11), wall - .05, 3.62 + .22 * r.integers(0, 15) + .16), (r.uniform(-1, 1), -4, 2), .10, .035, WH)
    S.box('dark', -13, 13, 7.2, wall, 2.05, 2.35, .02); S.box('steel', -13, 13, 7.1, 7.2, 2.02, 2.38, .02)   # the gallery
    for x in np.arange(-12, 12.1, 1.5): S.lamp((x, 7.05, 1.86), (x, -4, 1.2), 1.36, .15, AM)
    for z in (2.75, 3.0, 3.25): S.box('steel', -13, 13, 7.12, 7.16, z, z + .035, .01)
    for x in np.arange(-12.4, 12.5, .62): S.lamp((x, 8.4, 2.92 + r.uniform(-.02, .02)), (x * .9, -4, 2.2), .46, .27, dim(OR if r.random() < .15 else BL)); S.lamp((x, 8.3, 3.16), (x, -4, 2.2), .5, .035, dim(WH)); S.lamp((x + .2, 8.1, 1.42), (x * .9, -4, 1.0), .46, .28, dim(OR if r.random() < .12 else BL))
    for x in (-4.4, 3.2): S.box('steel', x, x + .1, 5.6, 7.1, .2, 2.3, .02); S.box('steel', x + .9, x + 1., 5.6, 7.1, .2, 2.3, .02)
    for j, y in enumerate((5.4, 3.6, 1.9)):   # the pit: rows of consoles, a pale light along the floor behind each
        z = .85 - j * .32
        for x in np.arange(-9.5, 9.6, 2.15): x0 = x + (j % 2) * .9; S.box('dark', x0 - .95, x0 + .95, y, y + .8, z - .75, z, .05); S.box('steel', x0 - .98, x0 + .98, y - .05, y + .3, z, z + .06, .02); S.box('seat', x0 - .32, x0 + .32, y - .75, y - .6, z - .75, z + .28, .06)
        S.lamp((0, y + .95, z - .70), (0, y - 2, z - .75), 12, .06, (.9, 1.1, 1.4))
    S.add('floor', [(-8, 9, -.9), (8, 9, -.9), (8, -8, -.9), (-8, -8, -.9)], [(0, 1, 2), (0, 2, 3)])
    S.lamp((0, 0, 7.5), (0, 3, 0), 6, 2, (1.1, 1.25, 1.6))
    im = S.shoot(('eye', (.6, -6.2, 2.1), (.1, 9, -3.6), 51.3), 892, 892, 48 if q else 256, sky=(.004, .005, .007), depth=5)
    im = cv2.GaussianBlur(im.astype(np.float32), (0, 0), 1.2); k = np.zeros((31, 31), np.float32); cv2.circle(k, (15, 15), 12, 1, -1); k = cv2.GaussianBlur(k, (0, 0), 2.2); im = cv2.filter2D(np.minimum(im, 6), -1, k / k.sum())   # a lens, so its lights go round
    im = im * .55; im = im * (2.51 * im + .03) / (im * (2.43 * im + .59) + .14); im = np.clip(im, 0, 1) ** (1 / 2.2); im = im * .38 * np.linspace(1.1, .85, 892)[:, None, None] + np.array([.022, .025, .036]); cv2.imwrite(out, cv2.resize((np.clip(im, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8), (512, 512), interpolation=cv2.INTER_AREA), [cv2.IMWRITE_WEBP_QUALITY, 78]); print(os.path.getsize(out), flush=True)
if __name__ == '__main__': go(sys.argv[1], 'q' in sys.argv)
