# HYDRA's boxes: what Project Insight sees. The film's own screens: a satellite finds a person, closes in on the place they are and puts a ring on them. Every picture is one camera at one angle, the ring at one spot, and a
# place built for real: New York from the city's own building records (NYC Open Data, footprints and roof heights), the rest modelled from frames of the films. Rendered by Mitsuba, then read as heat: black, red, white where it's hot.
# Needs PYTHONPATH with mitsuba, shapely, mapbox_earcut, opencv; the building records in DATA (fetch.sh)
import os, json, math, tempfile, numpy as np, cv2, mitsuba as mi
mi.set_variant('llvm_ad_rgb')
import shapely.geometry as sg, shapely.affinity as sa, shapely.ops as so, mapbox_earcut as ec
W, H = 1176, 450; RING = (800, 205); PITCH = 36.; YAW = 24.; FOV = 26.; DATA = os.environ.get('SATDATA', '/tmp/claude-0/s/012384828940/scratchpad/sat/data'); TMP = tempfile.mkdtemp(prefix='sat')
rnd = lambda s: np.random.default_rng(s)

class Mesh:   # triangles of one material
    def __init__(s): s.v, s.f, s.t, s.n = [], [], [], 0
    def add(s, v, f, t=None):
        v = np.asarray(v, np.float32).reshape(-1, 3); f = np.asarray(f, np.int32).reshape(-1, 3); t = np.zeros((len(v), 2), np.float32) if t is None else np.asarray(t, np.float32).reshape(-1, 2); s.v.append(v); s.f.append(f + s.n); s.t.append(t); s.n += len(v); return s
    def quad(s, a, b, c, d, t=None): return s.add([a, b, c, d], [[0, 1, 2], [0, 2, 3]], t)
    def ply(s, smooth=False):
        v, f, t = np.concatenate(s.v), np.concatenate(s.f), np.concatenate(s.t); p = os.path.join(TMP, f'{id(s)}.ply'); a = np.zeros(len(v), [('x', '<f4'), ('y', '<f4'), ('z', '<f4'), ('u', '<f4'), ('v', '<f4')]); a['x'], a['y'], a['z'], a['u'], a['v'] = *v.T, *t.T
        g = np.zeros(len(f), [('n', 'u1'), ('i', '<i4', 3)]); g['n'] = 3; g['i'] = f
        with open(p, 'wb') as o: o.write(f'ply\nformat binary_little_endian 1.0\nelement vertex {len(v)}\nproperty float x\nproperty float y\nproperty float z\nproperty float u\nproperty float v\nelement face {len(f)}\nproperty list uchar int vertex_indices\nend_header\n'.encode()); o.write(a.tobytes()); o.write(g.tobytes())
        return p

class Scene:
    def __init__(s): s.m, s.mat, s.em, s.sm = {}, {}, {}, set(); s.lights = []
    def mat_(s, k, refl=.5, emit=None, spec=None, smooth=False, tex=None, etex=None):   # a material: how pale it is, what it gives off, how much it shines
        s.m[k] = Mesh(); s.mat[k] = (refl, spec, tex); s.em[k] = (emit, etex)
        if smooth: s.sm.add(k)
        return s.m[k]
    def __getitem__(s, k): return s.m[k]
    # ---- shapes ----
    def box(s, k, x, y, z, w, d, h, a=0):   # centre of the foot, width, depth, height, turned a degrees
        c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); P = [(x + (i * w * c - j * d * q) / 2, y + (i * w * q + j * d * c) / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; s.prism(k, k, P, z, z + h)
    def prism(s, wall, roof, P, z0, z1, uv=(3., 3.4), off=(0, 0), cap=True):   # a footprint stood up, its walls measured in windows
        P = np.asarray(P, float); P = P[:-1] if np.allclose(P[0], P[-1]) else P; n = len(P); area = .5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]); P = P if area > 0 else P[::-1]; Q = np.roll(P, -1, 0); L = np.hypot(*(Q - P).T); fl = max(1, round((z1 - z0) / uv[1])); v = []; t = []; f = []
        for i in range(n):
            k = max(1, round(L[i] / uv[0])) if L[i] > uv[0] * .7 else 0; o = off[0] + i * 7; b = len(v); v += [(*P[i], z0), (*Q[i], z0), (*Q[i], z1), (*P[i], z1)]; t += [(o, off[1]), (o + k, off[1]), (o + k, off[1] + fl), (o, off[1] + fl)] if k else [(o, off[1])] * 4; f += [(b, b + 1, b + 2), (b, b + 2, b + 3)]
        s.m[wall].add(v, f, np.array(t) / 32.)
        if cap: s.flat(roof, [P], z1)
    def flat(s, k, rings, z):   # a flat face with its holes
        r = np.cumsum([len(p) for p in rings]).astype(np.uint32); p = np.concatenate(rings).astype(np.float64); i = ec.triangulate_float64(p, r).reshape(-1, 3); a = p[i]; w = (a[:, 1, 0] - a[:, 0, 0]) * (a[:, 2, 1] - a[:, 0, 1]) - (a[:, 1, 1] - a[:, 0, 1]) * (a[:, 2, 0] - a[:, 0, 0]); i[w < 0] = i[w < 0][:, ::-1]; s.m[k].add(np.c_[p, np.full(len(p), z)], i, p / 40.)
    def poly(s, k, g, z0, z1, wall=None, **o):   # a shapely shape stood up, holes and all
        for q in getattr(g, 'geoms', [g]):
            if q.is_empty or q.geom_type != 'Polygon' or q.area < .01: continue
            R = [np.array(r.coords)[:-1] for r in [q.exterior, *q.interiors]]; R[0] = R[0] if q.exterior.is_ccw else R[0][::-1]
            for j, r in enumerate(R):
                if j and sg.LinearRing(r).is_ccw: r = r[::-1]
                Q = np.roll(r, -1, 0); n = len(r); v = np.concatenate([np.c_[r, np.full(n, z0)], np.c_[Q, np.full(n, z0)], np.c_[Q, np.full(n, z1)], np.c_[r, np.full(n, z1)]]); i = np.arange(n); s.m[wall or k].add(v, np.concatenate([np.c_[i, i + n, i + 2 * n], np.c_[i, i + 2 * n, i + 3 * n]]))
            s.flat(k, R, z1)
    def side(s, k, prof, y0, y1, M=None):   # a shape drawn side on (x, z), carried from y0 to y1; M moves it into place
        P = np.asarray(prof, float); a = .5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]); P = P if a > 0 else P[::-1]; n = len(P); i = ec.triangulate_float64(P, np.array([n], np.uint32)).reshape(-1, 3); w = (lambda a: (a[:, 1, 0] - a[:, 0, 0]) * (a[:, 2, 1] - a[:, 0, 1]) - (a[:, 1, 1] - a[:, 0, 1]) * (a[:, 2, 0] - a[:, 0, 0]))(P[i]); i[w < 0] = i[w < 0][:, ::-1]
        q = np.roll(P, -1, 0); at = lambda p, y: np.c_[p[:, 0], np.full(n, y), p[:, 1]]; mv = (lambda v: v) if M is None else (lambda v: v @ M[0].T + M[1]); j = np.arange(n)
        s.m[k].add(mv(at(P, y0)), i); s.m[k].add(mv(at(P, y1)), i[:, ::-1]); s.m[k].add(mv(np.concatenate([at(P, y0), at(q, y0), at(q, y1), at(P, y1)])), np.concatenate([np.c_[j, j + 2 * n, j + n], np.c_[j, j + 3 * n, j + 2 * n]]))
    def tube(s, k, P, r, n=10, cap=True):   # a pipe along points; r may change along it
        P = np.asarray(P, float); r = np.broadcast_to(np.asarray(r, float), len(P)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; U = np.cross(T, [0, 0, 1.]); b = np.linalg.norm(U, axis=1) < .05; U[b] = np.cross(T[b], [1., 0, 0]); U /= np.linalg.norm(U, axis=1)[:, None]; N = np.cross(U, T); a = np.linspace(0, 2 * np.pi, n, endpoint=False); v = (P[:, None] + r[:, None, None] * (np.cos(a)[None, :, None] * U[:, None] + np.sin(a)[None, :, None] * N[:, None])).reshape(-1, 3); m = len(P); i = np.arange(m - 1)[:, None] * n + np.arange(n); j = np.arange(m - 1)[:, None] * n + (np.arange(n) + 1) % n
        s.m[k].add(v, np.concatenate([np.stack([i, i + n, j], 2).reshape(-1, 3), np.stack([j, i + n, j + n], 2).reshape(-1, 3)]))
        if cap: [s.m[k].add(np.vstack([v[b:b + n], P[c]]), [[(q, (q + 1) % n, n), ((q + 1) % n, q, n)][c == 0 and 1 or 0] for q in range(n)]) for b, c in ((0, 0), ((m - 1) * n, m - 1))]
    def lathe(s, k, prof, x=0, y=0, z=0, n=48, a0=0, a1=360):   # turned on a wheel: (r, z) going up the outside
        P = np.asarray(prof, float); full = a1 - a0 >= 360; a = np.radians(np.linspace(a0, a1, n + 1)); v = np.stack([x + P[:, None, 0] * np.cos(a), y + P[:, None, 0] * np.sin(a), z + np.repeat(P[:, None, 1], n + 1, 1)], 2).reshape(-1, 3); m = len(P); i = np.arange(m - 1)[:, None] * (n + 1) + np.arange(n); s.m[k].add(v, np.concatenate([np.stack([i, i + 1, i + n + 2], 2).reshape(-1, 3), np.stack([i, i + n + 2, i + n + 1], 2).reshape(-1, 3)]))
    def ground(s, k, fn, x0, x1, y0, y1, n=400, m=None):   # land: a height for every spot
        m = m or n; X, Y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, m)); Z = fn(X, Y); i = (np.arange(m - 1)[:, None] * n + np.arange(n - 1)).reshape(-1); s.m[k].add(np.stack([X, Y, Z], 2).reshape(-1, 3), np.concatenate([np.c_[i, i + 1, i + n + 1], np.c_[i, i + n + 1, i + n]]), np.stack([X, Y], 2).reshape(-1, 2) / 40.)
    # ---- light ----
    def lamp(s, x, y, z, p): s.lights.append({'type': 'point', 'position': [x, y, z], 'intensity': {'type': 'rgb', 'value': p}})
    def spot(s, o, t, p, a=30): s.lights.append({'type': 'spot', 'to_world': mi.ScalarTransform4f().look_at(list(o), list(t), [0, .01, 1]), 'intensity': {'type': 'rgb', 'value': p}, 'cutoff_angle': a, 'beam_width': a * .5})
    # ---- the camera: always the same tilt, the thing it's after always at RING ----
    def shoot(s, at, dist, spp=96, sun=(-.50, -.62, .72), key=4.6, sky=.34, yaw=YAW, pitch=PITCH, fov=FOV, scale=1., depth=4):
        w, h = int(W * scale), int(H * scale); a, b = math.radians(pitch), math.radians(yaw); at = np.array(at, float); d = np.array([math.sin(b) * math.cos(a), -math.cos(b) * math.cos(a), math.sin(a)]); o = at + d * dist; T = mi.ScalarTransform4f; TD = {}
        def tx(t, lin=True): return {'type': 'bitmap', 'bitmap': mi.Bitmap(np.asarray(t, np.float32)[..., None].repeat(3, 2)), 'raw': True} if isinstance(t, np.ndarray) else {'type': 'rgb', 'value': float(t)}
        sen = {'type': 'perspective', 'fov': fov, 'fov_axis': 'x', 'near_clip': 1., 'far_clip': 60000., 'principal_point_offset_x': -(RING[0] / W - .5), 'principal_point_offset_y': -(RING[1] / H - .5), 'to_world': T().look_at(list(o), list(at), [0, 0, 1]), 'film': {'type': 'hdrfilm', 'width': w, 'height': h, 'pixel_format': 'rgb', 'component_format': 'float32', 'rfilter': {'type': 'gaussian', 'stddev': .45}}}
        def world(glow):
            D = {'type': 'scene', 'sensor': sen}
            for k, m in s.m.items():
                if not m.v: continue
                refl, spec, tex = s.mat[k]; em, et = s.em[k]; r = tx(tex if tex is not None else refl); bs = {'type': 'diffuse', 'reflectance': r} if not spec else {'type': 'roughplastic', 'diffuse_reflectance': r, 'alpha': spec, 'nonlinear': False}; D['m_' + k] = {'type': 'ply', 'filename': TD.setdefault(k, None) or TD.__setitem__(k, m.ply()) or TD[k], 'face_normals': k not in s.sm, 'bsdf': {'type': 'twosided', 'b': bs}}
                if glow and (em or et is not None): D['m_' + k]['emitter'] = {'type': 'area', 'radiance': tx(et if et is not None else em)}
            if not glow:
                D['sky'] = {'type': 'constant', 'radiance': {'type': 'rgb', 'value': sky}}; q = np.array(sun, float)
                if key: D['sun'] = {'type': 'directional', 'direction': list(-q / np.linalg.norm(q)), 'irradiance': {'type': 'rgb', 'value': key}}
                for i, l in enumerate(s.lights): D[f'l{i}'] = l
            return mi.load_dict(D)
        A = world(False); R = np.array(mi.render(A, integrator=mi.load_dict({'type': 'aov', 'aovs': 'dd:depth', 'img': {'type': 'path', 'max_depth': depth}}), spp=spp)); lit = np.nan_to_num(R[..., 0]); z = np.nan_to_num(R[..., 3], posinf=0)
        B = world(True); hot = np.nan_to_num(np.array(mi.render(B, integrator=mi.load_dict({'type': 'path', 'max_depth': 1}), spp=max(48, spp // 2)))[..., 0]); s.cam = (o, at, d, fov, pitch, yaw, w, h); return lit, hot, z
    def px(s, p):   # where a spot lands in the picture
        o, at, d, fov, pitch, yaw, w, h = s.cam; f = -d; r = np.cross(f, [0, 0, 1.]); r /= np.linalg.norm(r); u = np.cross(r, f); q = np.array(p, float) - o; k = (w / 2) / math.tan(math.radians(fov / 2)); return RING[0] / W * w + k * (q @ r) / (q @ f), RING[1] / H * h - k * (q @ u) / (q @ f)

# ---- read as heat ----
RAMP = [(0, (4, 2, 3)), (.16, (30, 4, 6)), (.36, (98, 9, 10)), (.58, (196, 22, 15)), (.76, (255, 66, 38)), (.90, (255, 176, 150)), (1, (255, 250, 246))]
def heat(v): v = np.clip(v, 0, 1); x = [a for a, _ in RAMP]; return np.stack([np.interp(v, x, [c[i] for _, c in RAMP]) for i in range(3)], 2)
blur = lambda a, r: cv2.GaussianBlur(a.astype(np.float32), (0, 0), r)
def grade(lit, hot, z, gain=1., gl=1., far=None, fog=.0, scan=True):
    v = 1 - np.exp(-1.5 * gain * lit)
    if far: f = np.where(z > 0, np.exp(-np.clip(z - far[0], 0, None) / far[1]), 0); v = v * f + fog * (1 - f)
    hh = 1 - np.exp(-1.6 * hot); v = v * .74; v = np.maximum(v, 0) + hh * (1 - v) + gl * (.34 * blur(hh, 3) + .30 * blur(hh, 11) + .16 * blur(hh, 34)); return v
def finish(v, dark=True, scan=.06):   # the name's side goes dark, the picture's lines, a little grain
    h, w = v.shape; X, Y = np.meshgrid(np.arange(w) / w * W, np.arange(h) / h * H); sm = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
    if dark: v = v * (.26 + .74 * sm(240, 640, X)) * (1 - .42 * sm(330, 450, Y))
    v = v * (1 - scan * (np.arange(h)[:, None] % 3 == 0)) + rnd(4).normal(0, .010, v.shape); return heat(v)
def ring(im, r=44, c=(255, 236, 228), at=RING):   # found: the film's own mark
    h, w = im.shape[:2]; q = 4; k = w / W; L = np.zeros((h * q, w * q), np.uint8); p = lambda x, y: (int(round((at[0] + x) * k * q * 16)), int(round((at[1] + y) * k * q * 16))); t = lambda a: max(1, int(round(a * k * q)))
    cv2.circle(L, p(0, 0), int(r * k * q * 16), 255, t(3.4), cv2.LINE_AA, 4); cv2.circle(L, p(0, 0), int((r + 9) * k * q * 16), 120, t(1.1), cv2.LINE_AA, 4)
    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)): cv2.line(L, p(a * r * .30, b * r * .30), p(a * r, b * r), 210, t(1.5), cv2.LINE_AA, 4); cv2.line(L, p(a * (r + 9), b * (r + 9)), p(a * (r + 22), b * (r + 22)), 230, t(2.2), cv2.LINE_AA, 4)
    m = cv2.resize(L, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32)[..., None] / 255; g = np.clip(blur(m[..., 0], 5 * k) * 1.5, 0, 1)[..., None]; im = im * (1 - .45 * np.clip(blur(m[..., 0], 2.5 * k) * 2, 0, 1)[..., None]) + np.array([255, 40, 24]) * g * .55; return im * (1 - m) + np.array(c, float) * m
def save(im, p): cv2.imwrite(p, np.clip(im, 0, 255).astype(np.uint8)[..., ::-1])

# ---- New York ----
def windows(seed, lit=.16, frame=.55, glass=.10, pier=.30, sill=.34, tone=.5, bright=(.25, 1.)):   # 32 x 32 windows on a wall: how pale, and which are lit
    r = rnd(seed); c = 32; n = 32 * c; y, x = np.mgrid[0:n, 0:n]; u, v = (x % c) / c, 1 - (y % c) / c; g = (u > pier / 2) & (u < 1 - pier / 2) & (v > sill * .62) & (v < 1 - sill * .38); i, j = y // c, x // c; on = r.random((32, 32)) < lit; run = r.random(32) < .06; on |= run[:, None] & (r.random((32, 32)) < .8); a = r.uniform(*bright, (32, 32)) * on; w = r.normal(1, .05, (32, 32)); mul = (np.abs(u - .5) < .035)
    R = np.where(g & ~mul, glass * w[i, j] * 1., tone * (.94 + .10 * r.random((n, n)))); return R.astype(np.float32), (np.where(g & ~mul, a[i, j], 0)).astype(np.float32)
def city(s, name, lat, lon, turn=29., skip=(), rad=None, lit=1., detail=0, zmin=0, seed=1, floor=(3., 3.5), clear=None):
    # the city's own records, turned so its avenues run up the picture; detail: how near we are (parapets, tanks, stair heads)
    r = rnd(seed); J = json.load(open(f'{DATA}/{name}.json')); kx = 111320 * math.cos(math.radians(lat)); ky = 110950; c, q = math.cos(math.radians(turn)), math.sin(math.radians(turn)); foot = .3048
    for i, (l, f, g, p, b, t, br) in enumerate(((.16, .5, .06, .34, .42, .52, (.2, .9)), (.13, .5, .05, .14, .22, .22, (.15, .8)), (.20, .5, .05, .46, .12, .60, (.2, 1.)), (.08, .5, .07, .52, .50, .44, (.3, 1.)))):
        R, E = windows(seed * 10 + i, l * lit, f, g, p, b, t, br); s.mat_(f'wall{i}', tex=R, etex=E)
    s.mat_('roof', .42); s.mat_('roof2', .26); s.mat_('kit', .55); s.mat_('street', .10); out = []
    for e in J:
        h = float(e.get('height_roof') or 0) * foot
        if h < max(zmin, 2) or e['bin'] in skip: continue
        for P in e['the_geom']['coordinates']:
            a = np.array(P[0]); X, Y = (a[:, 0] - lon) * kx, (a[:, 1] - lat) * ky; g = sg.Polygon(np.c_[X * c - Y * q, X * q + Y * c]); g = g.buffer(0).simplify(.45 if detail else 1.2)
            for g in getattr(g, 'geoms', [g]):
                if g.is_empty or g.area < 20 or (rad and g.centroid.distance(sg.Point(0, 0)) > rad): continue
                if clear is not None and g.intersects(clear):
                    if g.intersection(clear).area > .12 * g.area: continue
                out.append((g, h, e['bin']))
    for g, h, b in out:
        k = (1 if r.random() < .5 else 2 if r.random() < .5 else 0) if h > 75 else (0 if r.random() < .62 else 3); R = np.array(g.exterior.coords); s.prism(f'wall{k}', 'roof' if r.random() < .6 else 'roof2', R, 0, h, uv=floor if k != 3 else (floor[0] * 1.15, floor[1]), off=(int(r.integers(0, 32)), int(r.integers(0, 32))))
        if detail and g.area > 40:
            p = g.buffer(-.45); 
            if not p.is_empty: s.poly('kit' if r.random() < .5 else 'roof', g.difference(p), h, h + r.uniform(.5, 1.1))
            for _ in range(int(r.integers(1, 3 + g.area // 220))):
                x0, y0, x1, y1 = p.bounds if not p.is_empty else g.bounds; x, y = r.uniform(x0, x1), r.uniform(y0, y1); w, d, t = r.uniform(1.2, 4), r.uniform(1.2, 5), r.uniform(.8, 2.8)
                if p.contains(sg.box(x - w / 2, y - d / 2, x + w / 2, y + d / 2)): s.box('kit' if r.random() < .5 else 'roof2', x, y, h, w, d, t)
            if r.random() < .16 and h > 14 and p.contains(sg.Point(*p.representative_point().coords[0]).buffer(2.4)):
                x, y = p.representative_point().coords[0]; tank(s, x, y, h)
        elif h > 60 and g.area > 300:
            p = g.buffer(-math.sqrt(g.area) * .16)
            if not p.is_empty: s.poly('kit' if r.random() < .5 else 'roof2', p, h, h + r.uniform(3, 9))
    return out
def tank(s, x, y, z, k=1.):   # a wooden water tank on its legs
    for a in (45, 135, 225, 315): c, q = math.cos(math.radians(a)) * 1.5 * k, math.sin(math.radians(a)) * 1.5 * k; s.tube('kit', [(x + c, y + q, z), (x + c, y + q, z + 3 * k)], .13, 5)
    s.lathe('roof2', [(0, 3 * k), (1.9 * k, 3 * k), (1.8 * k, 6.6 * k), (2.0 * k, 6.6 * k), (0, 8.1 * k)], x, y, z, 20)

# ---- things that stand about ----
def ico(n=2):
    t = (1 + 5 ** .5) / 2; v = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]; f = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]; v = [np.array(q) / np.linalg.norm(q) for q in v]
    for _ in range(n):
        c = {}; g = []
        def m(a, b): k = (min(a, b), max(a, b)); c[k] = c[k] if k in c else (v.append((v[a] + v[b]) / np.linalg.norm(v[a] + v[b])), len(v) - 1)[1]; return c[k]
        for a, b, d in f: x, y, z = m(a, b), m(b, d), m(d, a); g += [(a, x, z), (b, y, x), (d, z, y), (x, y, z)]
        f = g
    return np.array(v), np.array(f)
I1, I2 = ico(1), ico(2)
def leaf(r, a, b): return (1 + .32 * np.sin(a * 5.1 + r.uniform(0, 6)) * np.sin(b * 4.3 + r.uniform(0, 6)))
def tree(s, k, x, y, z, R, h, r):   # a crown of many small clumps on a trunk
    s.tube('trunk', [(x, y, z - .5), (x, y, z + h * .5)], R * .07, 5, cap=False)
    for i in range(max(7, int(R * 5))): a, u, q = r.uniform(0, 6.283), r.uniform(-.75, 1), r.random() ** .4; c = math.sqrt(1 - u * u) * q * R * .72; v = I1[0] * R * r.uniform(.22, .40); v = v * (1 + .3 * r.random((len(v), 1))); s.m[k].add(v + (x + c * math.cos(a), y + c * math.sin(a), z + h * .62 + u * q * h * .36), I1[1])
def palm(s, k, x, y, z, h, r):
    b = r.uniform(-.8, .8, 2); s.tube('trunk', [(x + b[0] * t * t, y + b[1] * t * t, z + h * t) for t in np.linspace(0, 1, 6)], .22, 5, cap=False)
    for i in range(13): a = i * 6.283 / 13 + r.uniform(-.2, .2); L = r.uniform(2.6, 3.6); lift = r.uniform(.1, .8); P = [(x + b[0] + math.cos(a) * L * t, y + b[1] + math.sin(a) * L * t, z + h + lift * 2.2 * t - 2.5 * t * t) for t in np.linspace(0, 1, 5)]; w = [.12, .42, .46, .3, .02]; n = np.array([-math.sin(a), math.cos(a), 0]); [s.m[k].quad(np.array(P[j]) - n * w[j], np.array(P[j]) + n * w[j], np.array(P[j + 1]) + n * w[j + 1], np.array(P[j + 1]) - n * w[j + 1]) for j in range(4)]
def car(s, x, y, z, a, r, lights=False, k=1.):
    c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); at = lambda u, v: (x + u * c - v * q, y + u * q + v * c); s.box('carA' if r.random() < .5 else 'carB', *at(0, 0), z + .3 * k, 4.5 * k, 1.85 * k, .75 * k, a); s.box('pane', *at(-.25 * k, 0), z + 1.05 * k, 2.5 * k, 1.6 * k, .5 * k, a); s.box('carA', *at(-.25 * k, 0), z + 1.55 * k, 2.2 * k, 1.5 * k, .08, a)
    if lights: [s.box('neon', *at(2.27 * k, v * k), z + .55 * k, .08, .4 * k, .22 * k, a) for v in (-.6, .6)]
def rig(s, x, y, z, a, L=12., k=1.):   # a trailer, or a lorry's box
    s.box('carA', x, y, z + .9 * k, L * k, 2.6 * k, 2.9 * k, a); s.box('iron', x, y, z, L * .8 * k, 2.1 * k, .9 * k, a); c, q = math.cos(math.radians(a)), math.sin(math.radians(a)); [s.box('kit', x + c * u * L * k, y + q * u * L * k, z + 3.8 * k, 1.6 * k, 1.4 * k, .5 * k, a) for u in (-.25, .2)]
def common(s):
    s.mat_('trunk', .16); s.mat_('leaf', .20); s.mat_('leaf2', .32); s.mat_('carA', .62, spec=.25); s.mat_('carB', .22, spec=.2)
    for k, a in (('pane', dict(refl=.05, spec=.08)), ('iron', dict(refl=.05)), ('neon', dict(refl=.9, emit=3.2)), ('kit', dict(refl=.55)), ('roof2', dict(refl=.26))):
        if k not in s.m: s.mat_(k, **a)
def noise2(seed, o=5):   # rolling land, any size
    r = rnd(seed); A = r.uniform(0, 6.283, (o * 5, 3)); g = [(np.cos(a) * 1.9 ** (i // 5), np.sin(a) * 1.9 ** (i // 5), b, .55 ** (i // 5)) for i, (a, b, _) in enumerate(A)]; return lambda x, y: sum(w * np.sin(x * fx + y * fy + b + 1.3 * np.sin(x * fy * .7 - y * fx * .6 + b * 2)) for fx, fy, b, w in g) / 3.

def mark(k):   # one of the app's own emblem shapes, its holes left open, centred, 1 across
    P = [sg.Polygon(np.array(p)).buffer(0) for p in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'marks.json')))[k]]; P.sort(key=lambda g: -g.area); G = P[0]
    for g in P[1:]: G = G.symmetric_difference(g)
    x0, y0, x1, y1 = G.bounds; z = 1 / max(x1 - x0, y1 - y0); return sa.scale(sa.translate(G, -(x0 + x1) / 2, -(y0 + y1) / 2), z, -z, origin=(0, 0))
