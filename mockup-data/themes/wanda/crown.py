# The dock: her crown, stretched across the foot of the page. A horn at each end, and the ribs that sweep down from them to the points in the middle, dark red over black, carved the way the crown she's given in Westview is.
# python3 crown.py OUT [q]   looked up in: Scarlet Witch smiles, Scarlet Witch Infobox, Wintry Wanda, Scarlet Witch (2023)
import sys, os, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../doors'))
import kit3d as K
from kit3d import noise
W, UP, DN = 4.12, .66, .92   # as wide as the phone; how far above the dock's top the horns go, how far down it goes
def bez(P, n=90): P = np.array(P, float); t = np.linspace(0, 1, n)[:, None]; from math import comb; k = len(P) - 1; return sum(comb(k, i) * t ** i * (1 - t) ** (k - i) * P[i] for i in range(k + 1))
def rib(S, k, P, w, hgt, y0=0., lean=0., n=90):   # one rib: along P (x, z), w(t) half its width, hgt(t) how far its edge stands up; the crest runs off centre, so one side is steep and catches the light
    c = bez(P, n); t = np.linspace(0, 1, n); d = np.gradient(c, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True); nx = np.c_[-d[:, 1], d[:, 0]]; Wd, H = w(t), hgt(t); prof = [(-1, 0), (-.80, .42), (-.34 + lean, .93), (-.12 + lean, 1.), (.20 + lean, .80), (.72, .34), (1, 0)]; m = len(prof); V = np.zeros((n, m, 3))
    for j, (a, b) in enumerate(prof): V[:, j, 0] = c[:, 0] + nx[:, 0] * a * Wd; V[:, j, 2] = c[:, 1] + nx[:, 1] * a * Wd; V[:, j, 1] = y0 - b * H
    i = (np.arange(n - 1)[:, None] * m + np.arange(m - 1)).ravel(); S.add(k, V.reshape(-1, 3), np.r_[np.c_[i, i + m, i + m + 1], np.c_[i, i + m + 1, i + 1]])
def crown(q):
    S = K.Set(); a = noise(512, 7, 4, sx=1.6, sy=.5); g = noise(512, 8, 9); S.mat('rib', (.150, .026, .050), rough=.40, metal=.35, spec=.6, tex=.55 + .75 * a, bump=.6 * a + .4 * g, bs=.020, uv=1.1, clear=.35); S.mat('back', (.040, .012, .022), rough=.75, tex=.5 + g, bump=g, bs=.02, uv=.6); S.mat('band', (.085, .016, .034), rough=.5, metal=.25, tex=.6 + .7 * a, bump=a, bs=.02, uv=1.3)
    h = W / 2
    # the plate everything lies on: its top edge dips to the middle
    n = 80; x = np.linspace(-h - .05, h + .05, n); top = -.015 - .0 * x; V = np.r_[np.c_[x, np.full(n, .10), top], np.c_[x, np.full(n, .10), np.full(n, -DN - .3)]]; i = np.arange(n - 1); S.add('back', V, np.r_[np.c_[i, i + n, i + n + 1], np.c_[i, i + n + 1, i + 1]])
    L = lambda a, b, p=1.: (lambda t: a + (b - a) * t ** p); sw = lambda base, tip=.12: (lambda t: base * (tip + (1 - tip) * np.sin(np.pi * np.clip(t * .82 + .12, 0, 1)) ** .7)); pt = lambda base, p=.8: (lambda t: base * np.clip(1 - t, 0, 1) ** p + .002)
    for s in (-1, 1):
        m = lambda *P: [(s * x_, z_) for x_, z_ in P]
        # the ribs: from the root of the horn, along, and down to the points in the middle; each one tucked under the one above
        for (P, w, hh, y0, ln) in ((((h + .12, .02), (1.45, -.075), (.80, -.05), (.36, -.20), (.055, -.60)), .052, .085, .00, .1), (((h + .15, -.16), (1.55, -.225), (.95, -.17), (.42, -.36), (.105, -.80)), .046, .070, .02, .05), (((h + .15, -.35), (1.60, -.40), (1.10, -.30), (.55, -.50), (.175, -.93)), .044, .062, .03, .0), (((h + .15, -.56), (1.65, -.59), (1.20, -.47), (.72, -.62), (.30, -1.05)), .042, .056, .04, 0.), (((h + .15, -.78), (1.72, -.78), (1.30, -.66), (.95, -.78), (.52, -1.12)), .040, .050, .045, 0.)): rib(S, 'rib', m(*P), sw(w, .30), sw(hh, .35), y0, s * ln)
        # fine ones between
        for (P, w) in ((((h + .1, -.075), (1.5, -.145), (.9, -.10), (.39, -.27), (.08, -.68)), .013), (((h + .1, -.25), (1.6, -.31), (1.0, -.235), (.48, -.42), (.14, -.86)), .013), (((h + .1, -.455), (1.6, -.495), (1.15, -.385), (.64, -.55), (.24, -1.0)), .012)): rib(S, 'band', m(*P), sw(w, .3), sw(.045, .4), .055)
        # the horn: three strands off the root, twisting into one point
        rib(S, 'rib', m((h - .245, -.06), (h - .10, .06), (h - .015, .24), (h - .055, .44), (h - .135, .645)), pt(.082, .72), pt(.10, .62), -.02, s * .1); rib(S, 'rib', m((h - .06, -.10), (h - .01, .06), (h + .02, .22), (h - .03, .40), (h - .118, .60)), pt(.050, .7), pt(.085, .6), .015, 0); rib(S, 'band', m((h - .36, -.05), (h - .19, .02), (h - .075, .15), (h - .06, .30), (h - .085, .46)), pt(.040, .8), pt(.07, .7), -.005, 0)
    # the middle: the small horned piece her crown has over the brow
    for s in (-1, 1): rib(S, 'rib', [(s * .115, .005), (s * .085, -.10), (s * .035, -.20), (s * .012, -.42)], pt(.042, .55), pt(.10, .5), -.035, 0); rib(S, 'rib', [(s * .03, -.10), (s * .035, -.22), (s * .02, -.36), (s * .004, -.62)], pt(.024, .6), pt(.115, .5), -.03, 0)
    # evening light from above, her own from the page's middle
    S.lamp((-1.2, -3.0, 3.4), (0, 0, -.3), 2.2, 1.4, (15, 12.5, 15.5)); S.lamp((2.6, -2.2, 1.6), (0, 0, -.2), 1.0, 1.0, (11, 3.2, 5.0)); S.lamp((0, -4, -3.4), (0, 0, -.4), 4, 2, (.8, .25, .6))
    w = 412 * 3; z = (UP - DN) / 2; hh = round((UP + DN) * 300); im, al = S.shoot(('flat', (0, -6, z), (0, 0, z), W, UP + DN), w, hh, 48 if q else 256, depth=5, alpha=True); return im, al
if __name__ == '__main__':
    o = sys.argv[1]; q = 'q' in sys.argv; im, a = crown(q); x = np.clip(im * 1.15, 0, None); x = x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14); x = np.clip(x, 0, 1) ** (1 / 2.2); p = (np.dstack([x[..., ::-1], a]) * 255 + .5).astype(np.uint8); cv2.imwrite(o + '/crown.png', p); cv2.imwrite(o + '/crown.webp', p, [cv2.IMWRITE_WEBP_QUALITY, 84]); print(p.shape, os.path.getsize(o + '/crown.webp') // 1024, 'KB')
