# Ready for the page: python3 pack.py SETS WALLS PICS DOCK ROOM -> art/*.webp, art/sets.json
import sys, os, json, cv2, numpy as np
T = os.path.dirname(os.path.abspath(__file__)); A, B, C, D, R = sys.argv[1:6]; os.makedirs(T + '/art', exist_ok=True); tot = 0; J = {}
def save(n, i, q, s=1.):
    global tot; i = i if s == 1 else cv2.resize(i, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); f = f'{T}/art/{n}.webp'; cv2.imwrite(f, i, [cv2.IMWRITE_WEBP_QUALITY, q]); tot += os.path.getsize(f)
for f in sorted(os.listdir(A)):
    if f.endswith('.png'): save(f[:-4], cv2.imread(f'{A}/{f}', -1), 80)
    if f.endswith('.json'): J[f[:-5]] = json.load(open(f'{A}/{f}'))
for f in sorted(os.listdir(B)):
    if f.endswith('.png'): save(f[:-4], cv2.imread(f'{B}/{f}'), 62 if f[0] in 'wr' else 72, 2 / 3 if f[0] in 'wr' else 1)
for f in sorted(os.listdir(C)):
    if f.endswith('.png'): save(f[:-4], cv2.imread(f'{C}/{f}'), 72)
for f in sorted(os.listdir(D)):
    if f.startswith('dock') and f.endswith('.png'): save(f[:-4], cv2.imread(f'{D}/{f}'), 80)
for k in '01': save('room' + k, cv2.imread(f'{R}/room{k}.png', 0), 62, 2 / 3)
sys.path.insert(0, os.path.join(T, '../../doors')); import walls; hx = walls.hexed(892, 824, 8); hx = hx * .45; hx = hx * (2.51 * hx + .03) / (hx * (2.43 * hx + .59) + .14); save('hx', (np.clip(hx, 0, 1)[..., ::-1] ** (1 / 2.2) * 255).astype(np.uint8), 48, .6); J['room'] = json.load(open(f'{R}/room.json'))
json.dump(J, open(T + '/art/sets.json', 'w'), separators=(',', ':')); print('all', tot // 1024, 'KB')
