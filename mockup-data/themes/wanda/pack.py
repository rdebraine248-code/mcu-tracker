# Her things, ready for the page: python3 pack.py PIECES(solid.py's folder) MAGIC(magic.py's and crown.py's folder) -> art/*.webp, art/things.json
import sys, os, json, numpy as np, cv2
T = os.path.dirname(os.path.abspath(__file__)); D, G = sys.argv[1:3]; S = float(os.environ.get('SCALE', 1)); out = {}; tot = 0
def save(n, i, q): global tot; f = f'{T}/art/{n}.webp'; cv2.imwrite(f, i, [cv2.IMWRITE_WEBP_QUALITY, q]); tot += os.path.getsize(f)
def size(i, s): return i if s == 1 else cv2.resize(i, (max(1, round(i.shape[1] * s)), max(1, round(i.shape[0] * s))), interpolation=cv2.INTER_AREA)
for f in sorted(os.listdir(D)):
    if not f.endswith('.json'): continue
    n = f[:-5]; J = json.load(open(f'{D}/{f}')); W = cv2.imread(f'{D}/{n}_whole.png', -1); P = [(p, cv2.imread(f"{D}/{n}_{p['i']:02d}.png", -1)) for p in J['p']]; P = [(p, i) for p, i in P if (i[..., 3] > 40).sum() > 60]
    H = sorted(range(len(P)), key=lambda k: -P[k][1].shape[0]); w = max(W.shape[1], 900); x, y, row = 0, W.shape[0] + 2, 0; at = {}
    for k in H:
        h_, w_ = P[k][1].shape[:2]
        if x + w_ > w: x, y, row = 0, y + row + 2, 0
        at[k] = (x, y); x += w_ + 2; row = max(row, h_)
    A = np.zeros((y + row, w, 4), np.uint8); A[:W.shape[0], :W.shape[1]] = W
    for k, (x, y) in at.items(): i = P[k][1]; A[y:y + i.shape[0], x:x + i.shape[1]] = i
    save('t-' + n, size(A, S), 82); r = lambda v: round(v * S, 1); out[n] = {'w': [*map(r, J['wb'])], 'm': [*map(r, J['m'])], 'p': [[*map(r, (*at[k], P[k][1].shape[1], P[k][1].shape[0], P[k][0]['b'][0], P[k][0]['b'][1], *P[k][0]['c'], *P[k][0]['v']))] for k in range(len(P))]}
    print(n, A.shape, len(P), 'pieces', os.path.getsize(f'{T}/art/t-{n}.webp') // 1024, 'KB')
json.dump(out, open(T + '/art/things.json', 'w'), separators=(',', ':'))
for n in ('w1', 'w2', 'w3'):
    if os.path.exists(f'{G}/{n}.png'): save(n, size(cv2.imread(f'{G}/{n}.png', -1), .8), 60)
for n, q in (('sky', 74), ('crown', 84)):
    if os.path.exists(f'{G}/{n}.png'): save(n, cv2.imread(f'{G}/{n}.png', -1), q)
for f in sorted(os.listdir(G)):
    if f.startswith('s-') and f.endswith('.png'): save(f[:-4], cv2.imread(f'{G}/{f}'), 72)
print('all', tot // 1024, 'KB')
