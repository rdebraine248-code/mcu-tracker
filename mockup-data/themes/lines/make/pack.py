# The pictures behind the timeline pages, graded and packed into each theme's own art: python3 pack.py SCRATCH   (SCRATCH has nyc/city.png, trees/, apple/)
import sys, os, json, numpy as np
from PIL import Image, ImageFilter
S = sys.argv[1]; H = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); sm = lambda a, b, v: (lambda t: t * t * (3 - 2 * t))(np.clip((v - a) / (b - a), 0, 1)); J = os.path.join
def heat(v): return np.stack([np.interp(v, [0, .08, .45, .80, 1], K) for K in ([5, 34, 176, 255, 255], [2, 3, 20, 92, 236], [3, 4, 14, 70, 226])], 2)   # HYDRA's: black, red, white where it's hot
def save(im, p, q): im.save(J(H, p), quality=q, method=6); print(p, im.size, os.path.getsize(J(H, p)))
if os.path.exists(J(S, 'nyc/city.png')):
    c = np.asarray(Image.open(J(S, 'nyc/city.png')).convert('L'), np.float32) / 255; save(Image.fromarray(heat(np.clip(c, 0, 1) ** 1.15 * .62).clip(0, 255).astype(np.uint8)), 'hydra/art/city.webp', 34)
for n, w in (('t0', 620), ('t2', 430)):
    i = Image.open(J(S, 'trees', n + '.png')); i = i.resize((w, round(w * i.size[1] / i.size[0])), Image.LANCZOS); save(i, f'wakanda/art/{n}.webp', 60)
A = [Image.open(J(S, 'apple', f'a{k:02d}.png')) for k in range(15)]; w, h = A[0].size; w, h = 190, round(190 * h / w); m = Image.new('RGBA', (w * 5, h * 3))
for i, a in enumerate(A): m.paste(a.resize((w, h), Image.LANCZOS), (i % 5 * w, i // 5 * h))
save(m, 'mystic/art/done/apple.webp', 72); print(w, h)
