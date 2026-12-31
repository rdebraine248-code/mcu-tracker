# From west.py's four pictures (and how far off everything in them is) to what the page sends for: the lot and the town whole, the two houses cut out to their own patch with their edges, the distances, and where the camera stood.
# usage: westpack.py RENDERS OUT       writes OUT/*.webp and OUT/view.json; js(OUT) is the file itself, art and code, for split.py
import os, sys, json, base64, math
H = os.path.dirname(os.path.abspath(__file__)); r = lambda p: open(p, encoding='utf-8').read()
def js(d=os.path.join(H, 'west')): return 'window.WESTART = ' + json.dumps({**json.loads(r(d + '/view.json')), 'pics': {f[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(f'{d}/{f}', 'rb').read()).decode() for f in sorted(os.listdir(d)) if f.endswith('.webp')}}) + ';\n' + r(H + '/west.js')
def far(d):   # the sky comes as nought: it's the farthest there is, and what's against it is as far as the thing beside it, not halfway to nought
    import numpy as np, cv2; d = d.astype(np.float32); sky = (d < 1).astype(np.uint8); ring = (cv2.dilate(sky, np.ones((5, 5), np.uint8)) > 0) & (sky == 0); return np.where(sky > 0, 1e5, np.where(ring, cv2.dilate(d, np.ones((7, 7), np.uint8)), d))
def main(src, out):
    import numpy as np, cv2; os.makedirs(out, exist_ok=True); im = {k: cv2.imread(f'{src}/{k}.webp') for k in ('lot', 'town', 'inside', 'house')}; D = {k: far(np.load(f'{src}/{k}.npy')) for k in im}; N = im['lot'].shape[0]; TOP = 1800 / N
    M = {k: cv2.morphologyEx(((D['lot'] - D[k] > np.maximum(.10, .003 * D[k])) & (D[k] < 60)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((3, 3), np.uint8)) for k in ('inside', 'house')}
    for k in M:   # only what hangs together with the house, not a stray leaf
        n, l, s, _ = cv2.connectedComponentsWithStats(M[k]); b = s[1:, 4].argmax() + 1; M[k] = np.isin(l, [i for i in range(1, n) if i == b or s[i, 4] > 12 and s[b, 0] - 9 < s[i, 0] and s[i, 0] + s[i, 2] < s[b, 0] + s[b, 2] + 9 and s[b, 1] - 9 < s[i, 1] and s[i, 1] + s[i, 3] < s[b, 1] + s[b, 3] + 9]).astype(np.uint8)
    y, x = np.nonzero(M['house'] | M['inside']); g = int(26 / TOP); x0, x1, y0, y1 = max(0, x.min() - g), min(N, x.max() + g), max(0, y.min() - g), min(N, y.max() + g * 2)
    import importlib.util, types
    FOV = 56.; YAW, DIST, HIGH, PITCH = 23., 36.5, 17.8, 16.; T = math.tan(math.radians(FOV / 2)); h = np.array([math.sin(math.radians(YAW)), math.cos(math.radians(YAW))]); R = np.array([h[1], -h[0], 0]); C = np.array([*(np.array([.1, 3.6]) - h * DIST), HIGH]); p = math.radians(PITCH); F = np.array([h[0] * math.cos(p), h[1] * math.cos(p), -math.sin(p)]); U = np.cross(R, F); q = np.array([0, 3.2, 1.0]) - C; core = [float(.5 + .5 * (q @ R) / (q @ F) / T), float(.5 - .5 * (q @ U) / (q @ F) / T)]
    json.dump(dict(n=N, crop=[int(v) for v in (x0, y0, x1 - x0, y1 - y0)], view=dict(eye=C.round(4).tolist(), fwd=F.round(5).tolist(), right=R.round(5).tolist(), up=U.round(5).tolist(), tan=round(T, 5), core=core)), open(f'{out}/view.json', 'w'))
    for k in ('lot', 'town'): cv2.imwrite(f'{out}/{k}.webp', im[k], [cv2.IMWRITE_WEBP_QUALITY, 80])
    for k in M: a = cv2.GaussianBlur(M[k].astype(np.float32), (0, 0), .7); cv2.imwrite(f'{out}/{k}.webp', np.dstack([im[k], np.clip(a * 255, 0, 255).astype(np.uint8)])[y0:y1, x0:x1], [cv2.IMWRITE_WEBP_QUALITY, 84])
    for k, o in (('lot', 'dl'), ('town', 'dt')):
        d = D[k]; m = 720; i = (np.arange(m) * N / m + N / m / 2).astype(int).clip(0, N - 1); d = d[i][:, i]; v = np.where(d > 5e3, 255, np.clip(np.log(np.maximum(d, 12) / 12) / 6.2146 * 255, 0, 249)).round().astype(np.uint8); sk = (cv2.resize((D[k] > 5e3).astype(np.float32), (m, m), interpolation=cv2.INTER_AREA) * 255).round().astype(np.uint8); cv2.imwrite(f'{out}/{o}.webp', np.dstack([v, sk, v]), [cv2.IMWRITE_WEBP_QUALITY, 101])
    print({f: os.path.getsize(f'{out}/{f}') // 1024 for f in sorted(os.listdir(out))}, (x0, y0, x1, y1), core)
if __name__ == '__main__': main(*sys.argv[1:3])
