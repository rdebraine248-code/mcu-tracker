# HYDRA's insignia, traced from the picture the owner sent (2 January 2027: "This one"): python3 -I hydra_emblem.py PICTURE index.html
# the edge between red and black is followed to a fraction of a dot, each line eased to what shows at 64, and the rings are true circles at the picture's own proportions
import sys, re, json, math, numpy as np
from PIL import Image
pic, page = sys.argv[1:3]; RR = 29.4
a = np.asarray(Image.open(pic).convert('RGB')).astype(float); red = (a[..., 0] > 128) & (a[..., 1] < 90) & (a[..., 2] < 90); ys, xs = np.nonzero(red)
cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2; R = (xs.max() - xs.min() + ys.max() - ys.min() + 2) / 4; yy, xx = np.mgrid[:a.shape[0], :a.shape[1]]
v = np.where(np.hypot(xx - cx, yy - cy) < .835 * R, a[..., 0], 0.); L = 127.5
def rings(v):   # marching squares, red on the left hand
    seg = {}; H, W = v.shape; b = v > L; n = b[:-1, :-1] * 8 + b[:-1, 1:] * 4 + b[1:, 1:] * 2 + b[1:, :-1] * 1
    for y, x in zip(*np.nonzero((n > 0) & (n < 15))):
        q = n[y, x]; f = lambda p, r: (L - p) / (r - p); A, B, C, D = v[y, x], v[y, x + 1], v[y + 1, x + 1], v[y + 1, x]
        t, r, d, l = (x + f(A, B) if (A > L) != (B > L) else 0, y), (x + 1, y + f(B, C) if (B > L) != (C > L) else 0), (x + f(D, C) if (D > L) != (C > L) else 0, y + 1), (x, y + f(A, D) if (A > L) != (D > L) else 0)
        for s, e in {1: [(l, d)], 2: [(d, r)], 3: [(l, r)], 4: [(r, t)], 5: [(l, t), (r, d)], 6: [(d, t)], 7: [(l, t)], 8: [(t, l)], 9: [(t, d)], 10: [(t, r), (d, l)], 11: [(t, r)], 12: [(r, l)], 13: [(r, d)], 14: [(d, l)]}[int(q)]: seg[(round(s[0], 4), round(s[1], 4))] = (round(e[0], 4), round(e[1], 4))
    out = []
    while seg:
        s, e = seg.popitem(); t = [s]
        while e in seg: t.append(e); e = seg.pop(e)
        out.append(t)
    return out
def ease(t, tol):   # Douglas-Peucker, round a closed line
    i = max(range(len(t)), key=lambda i: math.dist(t[0], t[i])); keep = {0, i}
    def go(a, b):
        if b - a < 2: return
        (x1, y1), (x2, y2) = t[a], t[b % len(t)]; n = math.hypot(x2 - x1, y2 - y1) or 1; m, k = max((abs((x2 - x1) * (y1 - t[j][1]) - (x1 - t[j][0]) * (y2 - y1)) / n, j) for j in range(a + 1, b))
        if m > tol: keep.add(k); go(a, k); go(k, b)
    sys.setrecursionlimit(9999); go(0, i); go(i, len(t)); return [t[j] for j in sorted(keep)]
area = lambda t: sum(t[i - 1][0] * t[i][1] - t[i][0] * t[i - 1][1] for i in range(len(t))) / 2
T = [[(32 + (x - cx) / R * RR, 32 + (y - cy) / R * RR) for x, y in t] for t in rings(v)]; T = [ease(t, .035) for t in T if abs(area(t)) > .05]; s0 = 1 if area(max(T, key=lambda t: abs(area(t)))) > 0 else -1
f = lambda v: ('%.2f' % v).rstrip('0').rstrip('.'); d = ''.join('M' + 'L'.join(f(x) + ' ' + f(y) for x, y in (t if s0 > 0 else t[::-1])) + 'Z' for t in sorted(T, key=lambda t: -abs(area(t)))); print(len(T), 'lines', sum(map(len, T)), 'points', len(d), 'letters')
disc = lambda r, sw=1: f'M32 {f(32 - r)}A{f(r)} {f(r)} 0 1 {sw} {"31.99" if sw else "32.01"} {f(32 - r)}Z'
em = {"g": "rgba(255,60,48,.6)", "l": [{"d": disc(RR), "b": "radial-gradient(circle at 45% 40%,#2A0D0E 0%,#0C0405 80%)"}, {"d": disc(RR) + disc(RR * .965, 0) + disc(RR * .94) + disc(RR * .8475, 0) + d, "b": "linear-gradient(160deg,#FF7468 0%,#D8231F 46%,#7E0910 100%)"}, {"d": disc(RR), "b": "radial-gradient(circle at 34% 26%,rgba(255,255,255,.2) 0,rgba(255,255,255,0) 42%)"}]}
s = open(page).read(); i = s.index('const EMBLEMS = ') + 16; s = s[:i] + re.sub(r', "hydra": \{"g".*?\}\]\}(?=, "hala")', '', s[i:], count=1, flags=re.S); j = s.index(', "hala": {', i); open(page, 'w').write(s[:j] + ', "hydra": ' + json.dumps(em) + s[j:])
