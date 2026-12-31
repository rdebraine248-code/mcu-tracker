# The Scarlet Witch's things: each is one real thing out of a chapter, built solid, broken into pieces, every piece photographed on its own so the page can hold them apart and bring them back together.
# PYTHONPATH as for ../../doors (mitsuba, shapely, mapbox_earcut, opencv, pyoidn) and manifold3d
import os, sys, math, json, numpy as np, cv2
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../doors'))
import kit3d as K, manifold3d as m3, shapely.geometry as sg
from kit3d import rot, noise
M = m3.Manifold
class Thing:
    def __init__(s): s.P, s.S, s.sun = {}, K.Set(), None
    def mat(s, k, c, **q): s.S.mat(k, c, **q); s.P[k] = []
    def put(s, k, m, R=None, at=(0, 0, 0)):
        T = np.eye(4)[:3]; T[:, :3] = np.eye(3) if R is None else R; T[:, 3] = at; s.P[k].append(m.transform(T)); return s
    def box(s, k, x0, x1, y0, y1, z0, z1, **q): s.put(k, M.cube([abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)]).translate([min(x0, x1), min(y0, y1), min(z0, z1)]), **q)
    def front(s, k, g, y0, y1, **q):   # a flat shape facing you (x, z), from y0 back to y1
        for p in getattr(g, 'geoms', [g]):
            if p.is_empty: continue
            p = sg.polygon.orient(p); c = m3.CrossSection([np.array(r.coords)[:-1] for r in [p.exterior, *p.interiors]]); m = M.extrude(c, y1 - y0); s.put(k, m.transform(np.array([[1, 0, 0, 0], [0, 0, -1, y1], [0, 1, 0, 0]], float)), **q)
    def side(s, k, g, x0, x1, **q):   # a flat shape seen from the side (y, z), from x0 to x1
        p = sg.polygon.orient(g); m = M.extrude(m3.CrossSection([np.array(r.coords)[:-1] for r in [p.exterior, *p.interiors]]), x1 - x0); s.put(k, m.transform(np.array([[0, 0, 1, x0], [1, 0, 0, 0], [0, 1, 0, 0]], float)), **q)
    def top(s, k, g, z0, z1, **q):   # seen from above (x, y), from z0 to z1
        for p in getattr(g, 'geoms', [g]):
            if p.is_empty: continue
            p = sg.polygon.orient(p); s.put(k, M.extrude(m3.CrossSection([np.array(r.coords)[:-1] for r in [p.exterior, *p.interiors]]), z1 - z0).translate([0, 0, z0]), **q)
    def rod(s, k, a, b, r, r2=None, n=24):
        a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = np.linalg.norm(d); d /= L; u = np.cross(d, (0, 0, 1.) if abs(d[2]) < .9 else (1., 0, 0)); u /= np.linalg.norm(u); w = np.cross(d, u); s.put(k, M.cylinder(L, r, r if r2 is None else r2, n), R=np.c_[u, w, d], at=a)
    def lathe(s, k, prof, n=64, **q): s.put(k, M.revolve(m3.CrossSection([np.asarray(prof, float)]), n), **q)
    def hull(s, k, pts, **q): s.put(k, M.hull_points(np.asarray(pts, float)), **q)
    def solid(s): return {k: M.batch_boolean(v, m3.OpType.Add) for k, v in s.P.items() if v}
def tris(m): g = m.to_mesh(); return np.asarray(g.vert_properties, float)[:, :3], np.asarray(g.tri_verts, int)
def shatter(T, n, seed, group, stretch=(1, 1, 1), blocks=0, keep=None):
    # n small cells, gathered into group pieces, so where it breaks is uneven. blocks: cells are upright bricks of about that size (as her own things come apart) instead of splinters
    W = T.solid(); b = np.array([m.bounding_box() for m in W.values()]); lo, hi = b[:, :3].min(0), b[:, 3:].max(0); r = np.random.default_rng(seed); st = np.array(stretch, float)
    al = M.batch_boolean(list(W.values()), m3.OpType.Add)
    if blocks:
        cells = []; B = np.array(blocks, float) if np.ndim(blocks) else np.full(3, float(blocks)); z = lo[2]
        while z < hi[2]:
            dz = B[2] * r.uniform(.7, 1.3); y = lo[1]
            while y < hi[1]:
                dy = B[1] * r.uniform(.7, 1.3); x = lo[0] - r.uniform(0, B[0])
                while x < hi[0]: dx = B[0] * r.uniform(.6, 1.5); cells.append((np.array([x, y, z]), np.array([x + dx, y + dy, z + dz]))); x += dx
                y += dy
            z += dz
        C = np.array([(a + c) / 2 for a, c in cells]); cut = lambda m, i: m ^ M.cube((cells[i][1] - cells[i][0]).tolist()).translate(cells[i][0].tolist())
    else:
        pts = []; V, _ = tris(al); 
        while len(pts) < n: p = V[r.integers(len(V))] * .8 + (lo + r.random(3) * (hi - lo)) * .2 + r.normal(0, .03, 3) * (hi - lo); pts.append(p)
        C = np.array(pts); q = C / st
        def cut(m, i):
            d = np.argsort(((q - q[i]) ** 2).sum(1))[1:22]
            for j in d: v = (q[i] - q[j]) / st; e = (q[i] + q[j]) / 2 * st; v = v / np.linalg.norm(v); m = m.trim_by_plane(v.tolist(), float(v @ e)); 
            return m
    # gather: seeds spread out, each cell to the nearest
    s = [C[r.integers(len(C))]]
    while len(s) < min(group, len(C)): d = np.min([(((C - a) / st) ** 2).sum(1) for a in s], 0); s.append(C[r.choice(len(C), p=d / d.sum())])
    s = np.array(s); own = (((C[:, None] - s[None]) / st) ** 2).sum(2).argmin(1); O = []; skin = {k: tris(m) for k, m in W.items()}
    for g in range(len(s)):
        idx = np.where(own == g)[0]
        if not len(idx): continue
        parts, any_ = {}, False
        cell = [cut(al, i) for i in idx]; body = M.batch_boolean([c for c in cell if not c.is_empty()], m3.OpType.Add) if any(not c.is_empty() for c in cell) else None
        if body is None or body.is_empty() or body.volume() < 1e-7: continue
        for k, m in W.items():
            q_ = m ^ body
            if not q_.is_empty(): parts[k] = tris(q_)
        if parts: O.append(parts)
    return W, O, (lo, hi)
def cutfaces(V, F, SV, SF, eps):   # the faces that weren't there before it broke: not lying in any plane the whole thing has, at that spot
    n = lambda V, F: np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); u = lambda N: N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12); A, B = u(n(V, F)), u(n(SV, SF)); c = V[F].mean(1); db = (B * SV[SF[:, 0]]).sum(1); T = SV[SF]; out = np.ones(len(F), bool)
    lo, hi = T.min(1) - eps, T.max(1) + eps
    for i in range(0, len(F), 400):
        j = slice(i, i + 400); near = (np.abs(c[j] @ B.T - db) < eps) & (A[j] @ B.T > .999) & (c[j][:, None] > lo[None]).all(2) & (c[j][:, None] < hi[None]).all(2)
        for a, b in zip(*np.where(near)):
            if not out[i + a]: continue
            p = c[i + a]; t = T[b]; e = np.roll(t, -1, 0) - t; q = np.cross(e, p - t) @ B[b]
            if (q > -eps * np.linalg.norm(e, axis=1)).all(): out[i + a] = False
    return out
VEIN = None
def hot(S):   # where it's broken: dark, with her light in the cracks
    global VEIN
    if VEIN is None:
        a, b = noise(512, 5, 5, p=.5), noise(512, 6, 9); a = (a - a.min()) / np.ptp(a); VEIN = np.clip((a - .46) * 2.6, 0, 1) ** 1.6 * (.45 + .75 * b)
    d = np.clip(noise(512, 5, 3) - .25, 0, 1); S.mat('cut', (.16, .02, .035), rough=.8, tex=.35 + d, uv=1.); c = np.stack([.10 + .22 * d + 1.9 * VEIN, .003 + .26 * VEIN ** 2, .02 + .03 * d + .52 * VEIN ** 1.5], 2).astype(np.float32); return c
def shoot(T, name, out, cam, w, h, n=60, group=18, seed=1, spp=96, stretch=(1, 1, 1), blocks=0, cutuv=1., ex=1., inner=1., sky=(.5, .55, .65), only=None):
    # cam as kit3d's. Writes out/name.json and its pieces: whole.png, p00.png ...
    os.makedirs(out, exist_ok=True); W, O, (lo, hi) = shatter(T, n, seed, group, stretch, blocks); S = T.S; eye = np.array(cam[1], float); SK = {k: tris(m) for k, m in W.items()}; mid = (lo + hi) / 2; S.mat('cut', (.2, .02, .04)); S.uv['cut'] = cutuv; C = hot(S); S.uv['cut'] = cutuv
    S.b['cut'] = {'type': 'twosided', 'bsdf': {'type': 'diffuse', 'reflectance': {'type': 'rgb', 'value': [.10, .012, .022]}}}; S.e['cut'] = None; em = K.mi.Bitmap(C)
    R = {}
    proj = project(cam, w, h)
    def pic(parts, tag, lamp):
        q = proj(np.concatenate([V for V, _ in parts.values()])); c = [int(max(0, q[0].min() - 3)), int(max(0, q[1].min() - 3)), int(min(w, q[0].max() + 4)), int(min(h, q[1].max() + 4))]
        if c[2] - c[0] < 2 or c[3] - c[1] < 2: return None, None, c
        S.m = {k: [] for k in S.b}; cv, cf = [], []
        for k, (V, F) in parts.items():
            x = cutfaces(V, F, *SK[k], 1e-4 * np.linalg.norm(hi - lo)) if tag != 'whole' else np.zeros(len(F), bool)
            if (~x).any(): S.m[k].append((V, F[~x]))
            if x.any(): S.m['cut'].append((V, F[x]))
        L = list(S.L); n = max(float(np.linalg.norm(hi - lo)) * 1.4, float(np.linalg.norm(eye - mid)) * 1.2); m = mid
        for o, f in (((0, 0, 1), 1.25), ((-1, -.35, .25), 1.), ((1, -.35, .25), .9), ((.1, -1, .15), .75), ((0, -.4, -1), .32)): o = np.array(o, float); o /= np.linalg.norm(o); S.lamp(tuple(m + o * n), tuple(m + (0, .001, 0)), n * 1.5, n * 1.5, tuple(1.1 * f * v for v in sky))
        if T.sun: d, c_ = T.sun; d = np.array(d, float); d /= np.linalg.norm(d); S.lamp(tuple(m + d * n * .82), tuple(m), n * .10, n * .10, tuple(v * 67 for v in c_))   # the sun, inside the sky's own sheets
        sk, S.L = S.L, L; S.L = sk + ([{'type': 'point', 'position': mid.tolist(), 'intensity': {'type': 'rgb', 'value': [3.2 * lamp, .16 * lamp, .5 * lamp]}}] if lamp else []); S.cutmap = em; im, a = S.shoot(cam, w, h, spp, depth=5, alpha=True, crop=c); S.L = L; return im, a, c
    def keep(im, a, f):
        im = im * ex; x = np.clip(im, 0, None); x = x * (2.51 * x + .03) / (x * (2.43 * x + .59) + .14); x = np.clip(x, 0, 1) ** (1 / 2.2); a_ = np.clip(a, 0, 1)[..., None]; col = np.where(a_ > .003, x, 0); cv2.imwrite(f, (np.concatenate([col[..., ::-1], a_], 2) * 255 + .5).astype(np.uint8))
    im, a, c = pic(SK, 'whole', 0); keep(im, a, f'{out}/{name}_whole.png'); J = {'w': w, 'h': h, 'wb': c, 'p': []}
    # painter's order: farthest middle first
    mids = [np.concatenate([V[F].mean(1) for V, F in p.values()]).mean(0) for p in O]; order = sorted(range(len(O)), key=lambda i: -np.linalg.norm(mids[i] - eye))
    if only: return
    for q, i in enumerate(order):
        im, a, c = pic(O[i], 'p', inner)
        if im is None: continue
        ys, xs = np.where(a > .02)
        if len(xs) < 12: continue
        x0, y0, x1, y1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1; keep(im[y0:y1, x0:x1], a[y0:y1, x0:x1], f'{out}/{name}_{q:02d}.png')
        c0, c1 = proj(mids[i]), proj(mids[i] + (mids[i] - mid) * .5); J['p'].append({'i': q, 'b': [int(c[0] + x0), int(c[1] + y0), int(c[0] + x1), int(c[1] + y1)], 'c': [round(float(v), 1) for v in c0], 'v': [round(float(v), 1) for v in (c1 - c0) * 2], 'z': round(float(np.linalg.norm(mids[i] - eye)), 3)})
    J['m'] = [round(float(v), 1) for v in proj(mid)]; json.dump(J, open(f'{out}/{name}.json', 'w'))
def project(cam, w, h):   # where a spot in the room falls in the picture; many at once too
    e, t = np.array(cam[1], float), np.array(cam[2], float); f = t - e; f /= np.linalg.norm(f); r = np.cross(f, (0, 0, 1.)); r /= np.linalg.norm(r); u = np.cross(r, f); k = w / cam[3] if cam[0] == 'flat' else w / 2 / math.tan(math.radians(cam[3]) / 2)
    def go(p): d = np.asarray(p, float) - e; z = 1. if cam[0] == 'flat' else d @ f; return np.array([w / 2 + d @ r / z * k, h / 2 - d @ u / z * k])
    return go
