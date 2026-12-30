# HYDRA's screens, ready for the app: python3 pack.py DIR... (what screens.py and people.py drew) -> art/pic/<box>.webp, and art/off.webp, every one of them scrambled, 98x38 cells each, stacked in one picture
import sys, os, io, json
import numpy as np
from PIL import Image
T = os.path.dirname(os.path.abspath(__file__)); D = sys.argv[1:]; F = {}
NAME = {'beyond': 'ch-beyond-the-mcu', 'spider': 'ch-the-spider-verse', 'fox': 'ch-the-fox-men', 'pruned': 'ch-pruned-timelines', 'incursion': 'ch-incursions', 'a-reports': 'a-rep', 'a-compound': 'a-cp'}
for d in D:
    for f in sorted(os.listdir(d)):
        k = f[:-4]; k = NAME.get(k, 'ch-' + k[2:] if k[:2] == 'ch' and k[2:].isdigit() else k); F[k] = os.path.join(d, f)
os.makedirs(T + '/art/pic', exist_ok=True); tot = 0; r = np.random.default_rng(4); K = sorted(F); S = []
for k in K:
    i = Image.open(F[k]).convert('RGB'); a = np.asarray(i).astype(np.float32); m = a.max(2, keepdims=True); a = a * np.clip((m - 9) / 14, .25, 1); i = Image.fromarray(a.clip(0, 255).astype(np.uint8)); b = io.BytesIO(); i.save(b, 'WEBP', quality=66, method=6); open(f'{T}/art/pic/{k}.webp', 'wb').write(b.getvalue()); tot += len(b.getvalue())
    q = np.asarray(i.resize((98, 38), Image.BOX)).astype(float); q = q ** .82 * 2.1; y = 0
    while y < 38: n = int(r.integers(1, 5)); q[y:y + n] = np.roll(q[y:y + n], int(r.normal(0, 16)), 1) * r.uniform(.5, 1.5); y += n
    S.append(np.clip(q * 1.5 * r.uniform(.45, 1.25, q.shape[:2])[..., None], 0, 255).astype(np.uint8))
b = io.BytesIO(); Image.fromarray(np.vstack(S)).save(b, 'WEBP', quality=60, method=6); open(T + '/art/off.webp', 'wb').write(b.getvalue()); json.dump(K, open(T + '/art/off.json', 'w')); print(len(K), 'pictures', tot // 1024, 'KB, scrambled', len(b.getvalue()) // 1024, 'KB')
