# Wakanda's two painted things, both made from nothing but numbers: the sand the maps are drawn in, and the Ancestral Plane its timeline grows down out of.   python3 -I materials.py OUTDIR
import sys, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter
O = sys.argv[1]; os.makedirs(O, exist_ok=True); sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a + 1e-9), 0, 1))
def noise(r, w, h, fx, fy, oct=4, wrap=False):
    o = np.zeros((h, w), np.float32); a = 1.; t = 0.
    for i in range(oct):
        g = r.random((int(fy * 2 ** i) + 3, int(fx * 2 ** i) + 3)).astype(np.float32); o += a * np.asarray(Image.fromarray(g, 'F').resize((w, h), Image.BICUBIC)); t += a; a *= .5
    return o / t
def sand():   # black sand, every grain with its own light, a few of them vibranium; meets itself at its edges
    n = 160; r = np.random.default_rng(8); g = r.random((n, n)).astype(np.float32); b = (g + np.roll(g, 1, 0) + np.roll(g, 1, 1) + np.roll(np.roll(g, 1, 0), 1, 1)) / 4; y, x = np.mgrid[0:n, 0:n] / n * 2 * np.pi; low = .5 + .25 * np.sin(x + 1.3 * np.sin(y)) * np.cos(y * 2 + np.sin(x)) ; v = .10 + .16 * (b - .5) * 2 + .05 * low; c = np.stack([v * 1.05, v * .92, v * 1.22], 2)
    for k, col in ((130, (.62, .34, .90)), (46, (.86, .84, .94)), (10, (.20, .70, .64))):
        i = r.integers(0, n, k); j = r.integers(0, n, k); q = r.random(k)[:, None]; c[i, j] = np.array(col) * (.35 + .6 * q)
    Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8)).save(os.path.join(O, 'sand.webp'), quality=70, method=6)
def plane():   # a violet night with its light hanging in curtains over an open plain, and one flat-topped acacia with somebody lying up in it
    W, H = 900, 520; r = np.random.default_rng(4); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); u = X / W; v = Y / H; hz = .80
    lerp = lambda K, t: np.stack([np.interp(t, [k[0] for k in K], [k[1][i] for k in K]) for i in range(3)], 2); c = lerp([(0, (.030, .024, .060)), (.30, (.075, .045, .16)), (.55, (.20, .085, .36)), (.72, (.42, .16, .52)), (.80, (.74, .36, .62)), (.81, (.10, .04, .15)), (1, (.05, .035, .07))], v)
    n = noise(r, W, H, 5, 2.2, 5); warp = u * 7 + 1.5 * n + .5 * np.sin(v * 5 + u * 6); cur = (.5 + .5 * np.sin(warp * 3.1)) ** 3 * (.45 + .8 * noise(r, W, H, 90, 1.2, 3)); fold = np.exp(-((v - (.30 + .10 * np.sin(u * 7 + 1))) / .20) ** 2) * (v < hz); c += (cur * fold)[..., None] * np.array([.46, .20, .78]) * .95; c += (np.roll(cur, 60, 1) * np.exp(-((v - (.40 + .07 * np.sin(u * 5 + 3))) / .13) ** 2) * (v < hz))[..., None] * np.array([.10, .48, .56]) * .55
    st = np.zeros((H, W), np.float32); k = 520; i = (r.random(k) ** 1.5 * H * .7).astype(int); j = r.integers(0, W, k); st[i, j] = .25 + .75 * r.random(k) ** 2; big = np.asarray(Image.fromarray(st, 'F').filter(ImageFilter.GaussianBlur(.0)) if False else st); c += (big * (1 - .75 * np.clip(cur * fold, 0, 1)))[..., None] * np.array([.92, .88, 1.])
    # far hills, then the plain with its grass
    wl = lambda s, K: sum(a * np.sin(u[0] * 6.2832 * f + p) for f, a, p in zip(K, (1., .55, .34, .2), r.random(4) * 6)); hill = hz - .022 - .011 * wl(1, (1.3, 2.9, 5.7, 11.3)); c = np.where(((v > hill) & (v < hz + .02))[..., None], np.array([.21, .09, .30]) * (.7 + .5 * (1 - v))[..., None], c); gr = np.interp(np.arange(W), np.arange(0, W + 3, 3), r.random(W // 3 + 1)); c = np.where((v > hz - .012 * gr + .004)[..., None], np.array([.055, .035, .085]) + (.05 * np.exp(-((v - hz) / .03) ** 2))[..., None] * np.array([.9, .4, 1.]), c)
    # the tree: drawn four times over size, all in one dark
    q = 3; m = Image.new('L', (W * q, H * q), 0); d = ImageDraw.Draw(m); P = lambda x, y: (x * q, y * q); base = (450, 440)
    def limb(x, y, a, l, w, dep):
        n_ = 9; pts = [(x, y)]
        for t in range(n_): a += (r.random() - .5) * .22; x += np.cos(a) * l / n_; y += np.sin(a) * l / n_; ww = w * (1 - .45 * (t + 1) / n_); d.line([P(*pts[-1]), P(x, y)], fill=255, width=max(1, int(ww * q))); d.ellipse([(x - ww / 2) * q, (y - ww / 2) * q, (x + ww / 2) * q, (y + ww / 2) * q], fill=255); pts.append((x, y))
        if dep > 0 and y > 176:
            for s in ((-1, 1) if dep > 1 or r.random() < .8 else (1,)): b = a + s * (.34 + .26 * r.random()); b = b * .72 + (-np.pi / 2 + s * .95) * .28; limb(x, y, b, l * (.70 + .16 * r.random()), w * .60, dep - 1)
        return x, y
    d.polygon([P(*p) for p in ((424, 449), (437, 436), (442, 408), (440, 384), (432, 362), (445, 370), (452, 376), (466, 356), (462, 378), (458, 408), (463, 434), (480, 449))], fill=255); limb(439, 372, -2.14, 100, 13, 4); limb(460, 366, -1.02, 104, 13, 4); limb(450, 378, -1.60, 96, 9, 3)
    for k in range(1500):   # leaves, in flat shelves
        t = r.random() * 2 - 1; lv = r.integers(0, 3); cx = 450 + t * (200, 236, 150)[lv] + r.normal() * 5; cl = np.sin(cx * .075 + lv * 2.1) + .6 * np.sin(cx * .19 + lv); cy = (180, 160, 142)[lv] + 20 * t * t - 3.2 * cl + r.normal() * (4.6 + 1.2 * cl); a, b = 2.5 + r.random() * 8, 1.1 + r.random() * 2.4;
        if cl < -.9 and r.random() < .7: continue
        d.ellipse([(cx - a) * q, (cy - b) * q, (cx + a) * q, (cy + b) * q], fill=255)
    # and up on the long bough, a cat
    bx, by = 548, 292; d.line([P(470, 336), P(520, 306), P(610, 288)], fill=255, width=9 * q, joint='curve'); body = [(520, 303), (524, 288), (538, 279), (556, 277), (572, 279), (580, 274), (585, 264), (588, 270), (594, 270), (598, 264), (600, 275), (600, 284), (592, 290), (586, 293), (584, 303)]; d.polygon([P(*p) for p in body], fill=255); d.line([P(522, 292), P(512, 304), P(510, 326), P(515, 338)], fill=255, width=4 * q, joint='curve'); d.line([P(574, 296), P(578, 316)], fill=255, width=5 * q)
    t = np.asarray(m.resize((W, H), Image.LANCZOS), np.float32) / 255; rim = np.clip(t - np.roll(np.roll(t, 2, 0), -1, 1), 0, 1); c = c * (1 - t[..., None]) + t[..., None] * np.array([.030, .016, .045]) + (rim * .55)[..., None] * np.array([.66, .36, .92]); 
    for ex in (589.5, 595.5): c += (np.exp(-(((X - ex) / 1.5) ** 2 + ((Y - 277.5) / 1.) ** 2)) * 1.5)[..., None] * np.array([.86, .74, 1.])
    a = 1 - sm(.80, 1., v); a *= sm(0, .10, v) * .999 + .001; bg = np.array([14, 12, 18]) / 255.; c = c * a[..., None] + bg * (1 - a[..., None]); Image.fromarray((np.clip(c, 0, 1) * 255 + .5).astype(np.uint8)).save(os.path.join(O, 'plane.webp'), quality=66, method=6)
sand(); plane(); print({f: os.path.getsize(os.path.join(O, f)) for f in os.listdir(O) if f.endswith('.webp')})
