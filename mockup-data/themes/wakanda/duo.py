# The four archives' pictures for this theme: HYDRA's surveillance photographs of them (../hydra/photos.py) in violet and silver.   python3 -I duo.py
import os, numpy as np
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__)); K = [(0, (10, 7, 15)), (.22, (38, 19, 58)), (.5, (110, 58, 158)), (.75, (186, 150, 220)), (1, (246, 243, 252))]
for k in ('a-rep', 'a-cp', 'a-raft', 'a-coll'):
    g = np.asarray(Image.open(os.path.join(H, '../hydra/art/photos', k + '.webp')).convert('L').resize((400, 240), Image.LANCZOS), np.float32) / 255; c = np.stack([np.interp(g, [q[0] for q in K], [q[1][i] for q in K]) for i in range(3)], 2); p = os.path.join(H, 'art/photos', k + '.webp'); Image.fromarray(c.astype(np.uint8)).save(p, quality=50, method=6); print(k, os.path.getsize(p))
