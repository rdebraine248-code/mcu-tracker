# The Ancestral Plane's trees: the one already at the head of the line (wakanda/materials.py), cut out of its picture, and three more grown the same way.   python3 -I trees.py OUTDIR
import sys, os, numpy as np
from PIL import Image, ImageDraw
O = sys.argv[1]; os.makedirs(O, exist_ok=True); Z = 3
def grow(name, seed, W, H, base, trunk, limbs, shelves, n, cat=None, flat=1., low=176):
    r = np.random.default_rng(seed); q = Z * 2; m = Image.new('L', (W * q, H * q), 0); d = ImageDraw.Draw(m); P = lambda x, y: (x * q, y * q)
    def limb(x, y, a, l, w, dep):
        n_ = 9; pts = [(x, y)]
        for t in range(n_): a += (r.random() - .5) * .22; x += np.cos(a) * l / n_; y += np.sin(a) * l / n_; ww = w * (1 - .45 * (t + 1) / n_); d.line([P(*pts[-1]), P(x, y)], fill=255, width=max(1, int(ww * q))); d.ellipse([(x - ww / 2) * q, (y - ww / 2) * q, (x + ww / 2) * q, (y + ww / 2) * q], fill=255); pts.append((x, y))
        if dep == 0 or y <= low:   # leaves where a twig ends
            for _ in range(26): a_, b_ = 2.5 + r.random() * 7, 1.1 + r.random() * 2.2; X, Y = x + r.normal() * 15, y - 2 + r.normal() * 4; d.ellipse([(X - a_) * q, (Y - b_) * q, (X + a_) * q, (Y + b_) * q], fill=255)
        if dep > 0 and y > low:
            for s in ((-1, 1) if dep > 1 or r.random() < .8 else (1,)): b = a + s * (.34 + .26 * r.random()); b = b * .72 + (-np.pi / 2 + s * .95) * .28; limb(x, y, b, l * (.70 + .16 * r.random()), w * .60, dep - 1)
    d.polygon([P(*p) for p in trunk], fill=255); [(d.line([P(451, 392), P(a[0], a[1])], fill=255, width=int(a[4] * 1.15 * q)), d.ellipse([(a[0] - a[4] * .52) * q, (a[1] - a[4] * .52) * q, (a[0] + a[4] * .52) * q, (a[1] + a[4] * .52) * q], fill=255), limb(*a)) for a in limbs]
    for k in range(n):
        t = r.random() * 2 - 1; lv = r.integers(0, len(shelves)); sx, sy, sw = shelves[lv]; cx = sx + t * sw + r.normal() * 5; cl = np.sin(cx * .075 + lv * 2.1 + seed) + .6 * np.sin(cx * .19 + lv); cy = sy + 20 * t * t * flat - 3.2 * cl + r.normal() * (4.6 + 1.2 * cl); a, b = 2.5 + r.random() * 8, 1.1 + r.random() * 2.4
        if cl < -.9 and r.random() < .7: continue
        d.ellipse([(cx - a) * q, (cy - b) * q, (cx + a) * q, (cy + b) * q], fill=255)
    eyes = []
    if cat: eyes = cat(d, P, q)
    t = np.asarray(m.resize((W * Z, H * Z), Image.LANCZOS), np.float32) / 255; rim = np.clip(t - np.roll(np.roll(t, 2 * Z, 0), -Z, 1), 0, 1); rim2 = np.clip(t - np.roll(np.roll(t, Z, 0), Z, 1), 0, 1)
    c = np.array([.030, .016, .045]) + (rim * .62)[..., None] * np.array([.66, .36, .92]) + (rim2 * .28)[..., None] * np.array([.35, .40, .95]); im = Image.fromarray((np.clip(np.dstack([c, t]), 0, 1) * 255 + .5).astype(np.uint8), 'RGBA'); bb = im.getchannel('A').getbbox(); im.crop(bb).save(os.path.join(O, name + '.png')); print(name, bb, im.crop(bb).size, 'foot', (base[0] * Z - bb[0], base[1] * Z - bb[1]), 'eyes', [(round(x * Z - bb[0]), round(y * Z - bb[1])) for x, y in eyes])
def lying(d, P, q):   # the one that was already up there
    d.line([P(470, 336), P(520, 306), P(610, 288)], fill=255, width=9 * q, joint='curve'); body = [(520, 303), (524, 288), (538, 279), (556, 277), (572, 279), (580, 274), (585, 264), (588, 270), (594, 270), (598, 264), (600, 275), (600, 284), (592, 290), (586, 293), (584, 303)]; d.polygon([P(*p) for p in body], fill=255); d.line([P(522, 292), P(512, 304), P(510, 326), P(515, 338)], fill=255, width=4 * q, joint='curve'); d.line([P(574, 296), P(578, 316)], fill=255, width=5 * q); return [(589.5, 277.5), (595.5, 277.5)]
T0 = ((424, 449), (437, 436), (442, 408), (440, 384), (432, 362), (445, 370), (452, 376), (466, 356), (462, 378), (458, 408), (463, 434), (480, 449))
grow('t0', 4, 900, 520, (450, 445), T0, [(439, 372, -2.14, 100, 13, 4), (460, 366, -1.02, 104, 13, 4), (450, 378, -1.60, 96, 9, 3)], [(450, 180, 200), (450, 160, 236), (450, 142, 150)], 2000, lying)
mv = lambda P, k, x, y: tuple((450 + (a - 450) * k + x, 449 + (b - 449) * 1 + y) for a, b in P)
grow('t2', 35, 900, 520, (450, 445), mv(T0, .8, 0, 0), [(446, 366, -1.9, 88, 9, 3), (456, 360, -1.2, 92, 9, 3)], [(440, 226, 120), (456, 208, 150), (450, 194, 84)], 1300, None, .8, 220)
