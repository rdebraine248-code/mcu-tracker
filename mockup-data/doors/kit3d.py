# Solid things in color, for the doors behind the bar code: bevelled plates, turned metal, pipes, stone. Mitsuba makes the light, Open Image Denoise cleans it.
# One unit is the short side of the screen. x right, y away from you, z up. Needs PYTHONPATH with mitsuba, shapely, mapbox_earcut, opencv, pyoidn
import os, math, tempfile, numpy as np, cv2, mitsuba as mi
mi.set_variant('llvm_ad_rgb')
import pyoidn, shapely.geometry as sg, shapely.ops as so, mapbox_earcut as ec
TMP = tempfile.mkdtemp(prefix='door'); rnd = lambda s: np.random.default_rng(s); T4 = mi.ScalarTransform4f
def rot(a, ax='y'): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); return np.array({'y': [[c, 0, s], [0, 1, 0], [-s, 0, c]], 'x': [[1, 0, 0], [0, c, -s], [0, s, c]], 'z': [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax])
def noise(n, o=6, seed=1, sx=1, sy=1, p=.55):   # soft noise that repeats at its edges, 0 to 1
    r = rnd(seed); a = np.zeros((n, n), np.float32); w = 1.
    for i in range(o):
        k = 2 ** (i + 1); g = r.random((max(1, int(k * sy)), max(1, int(k * sx)))).astype(np.float32); g = np.pad(g, 2, mode='wrap'); h, q = g.shape; b = cv2.resize(g, (int(n * q / (q - 4)), int(n * h / (h - 4))), interpolation=cv2.INTER_CUBIC); y0, x0 = (b.shape[0] - n) // 2, (b.shape[1] - n) // 2; a += b[y0:y0 + n, x0:x0 + n] * w; w *= p
    a -= a.min(); return a / a.max()
class Set:
    def __init__(s): s.m, s.b, s.e, s.uv = {}, {}, {}, {}; s.L = []; s.G, s.I = {}, []
    def group(s, k):   # one thing to be stood in many places: draw it with the same calls, then put(k, matrix, where) for each
        g = Set(); g.b, g.e, g.uv, g.L = s.b, s.e, s.uv, s.L; g.m = {q: [] for q in s.b}; s.G[k] = g; return g
    def put(s, k, M=None, at=(0, 0, 0)): T = np.eye(4); T[:3, :3] = np.eye(3) if M is None else M; T[:3, 3] = at; s.I.append((k, T))
    def mat(s, k, c, rough=.5, metal=0., spec=.5, tex=None, bump=None, bs=.02, emit=None, uv=1., rtex=None, clear=0.):
        # c: a color, or with tex a grey picture, that color darkened and lightened by it. bump: how high the surface is
        bm = lambda a: {'type': 'bitmap', 'bitmap': mi.Bitmap(np.asarray(a, np.float32)[..., None] if np.ndim(a) == 2 else np.asarray(a, np.float32)), 'raw': True, 'wrap_mode': 'repeat'}
        base = {'type': 'rgb', 'value': list(c)} if tex is None else bm(np.clip(np.asarray(tex)[..., None] * np.array(c, np.float32), 0, .98)); f = {'type': 'principled', 'base_color': base, 'roughness': bm(np.clip(rtex, .05, 1)) if rtex is not None else rough, 'metallic': metal, 'specular': spec}
        if clear: f['clearcoat'] = clear; f['clearcoat_gloss'] = .9
        if bump is not None: f = {'type': 'bumpmap', 'arbitrary': bm(bump), 'scale': bs, 'bsdf': f}
        s.b[k] = {'type': 'twosided', 'bsdf': f}; s.m[k] = []; s.uv[k] = uv; s.e[k] = emit
    def add(s, k, V, F, M=None, at=(0, 0, 0)):
        V = np.asarray(V, float); V = V if M is None else V @ np.asarray(M).T; s.m[k].append((V + np.asarray(at, float), np.asarray(F, int)))
    def box(s, k, x0, x1, y0, y1, z0, z1, bv=.006, M=None, at=(0, 0, 0)):   # a block with its edges taken off
        b = min(bv, abs(x1 - x0) * .45, abs(y1 - y0) * .45, abs(z1 - z0) * .45); c = np.array([(x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2]); h = np.array([abs(x1 - x0), abs(y1 - y0), abs(z1 - z0)]) / 2; V = []; F = []; ix = {}
        for sx in (-1, 1):
            for sy in (-1, 1):
                for sz in (-1, 1):
                    for a in range(3): q = h - b; q[a] = h[a]; ix[sx, sy, sz, a] = len(V); V.append(c + q * (sx, sy, sz))
        def quad(a, d, e, f): F.extend([(a, d, e), (a, e, f)])
        for a in range(3):
            o = [i for i in range(3) if i != a]
            for sg_ in (-1, 1):
                p = []
                for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1)): t = [0, 0, 0]; t[a] = sg_; t[o[0]] = u; t[o[1]] = v; p.append(ix[*t, a])
                quad(*(p if (sg_ > 0) == (a != 1) else p[::-1]))   # each face looks outwards, so a lamp shines out of all of them
            for u in (-1, 1):
                for v in (-1, 1):
                    p = [0, 0, 0]; q = [0, 0, 0]; p[a], q[a] = -1, 1; p[o[0]] = q[o[0]] = u; p[o[1]] = q[o[1]] = v; quad(ix[*p, o[0]], ix[*q, o[0]], ix[*q, o[1]], ix[*p, o[1]])
        F += [(ix[*t, 0], ix[*t, 1], ix[*t, 2]) for t in [(i, j, l) for i in (-1, 1) for j in (-1, 1) for l in (-1, 1)]]; s.add(k, V, F, M, at)
    def plate(s, k, g, y0, y1, bv=.006, M=None, at=(0, 0, 0)):   # a flat shape facing you (x, z), its front at y0, with its edge taken off
        for q in getattr(g, 'geoms', [g]):
            if q.is_empty or q.geom_type != 'Polygon': continue
            i = q.buffer(-bv, join_style='mitre') if bv else q; i = i if i.geom_type == 'Polygon' and len(i.interiors) == len(q.interiors) and not i.is_empty else q; a = bv if i is not q else 0
            R = [np.array(r.coords)[:-1] for r in [i.exterior, *i.interiors]]; p = np.concatenate(R); t = ec.triangulate_float64(p, np.cumsum([len(r) for r in R]).astype(np.uint32)).reshape(-1, 3); o_ = p[t]; w_ = (o_[:, 1, 0] - o_[:, 0, 0]) * (o_[:, 2, 1] - o_[:, 0, 1]) - (o_[:, 1, 1] - o_[:, 0, 1]) * (o_[:, 2, 0] - o_[:, 0, 0]); t = np.where((w_ < 0)[:, None], t[:, ::-1], t); s.add(k, np.c_[p[:, 0], np.full(len(p), y0), p[:, 1]], t, M, at)
            near = lambda r: min(i.interiors, key=lambda e: e.distance(r) + sg.Polygon(e).centroid.distance(sg.Polygon(r).centroid))   # taking the edge off can put its holes in another order
            for r0, r1 in zip([q.exterior, *q.interiors], [i.exterior, *map(near, q.interiors)]):
                o = np.array(r0.coords)[:-1]; n = len(o); j = np.arange(n); e = (j + 1) % n; w = np.c_[o[:, 0], np.full(n, y0 + a), o[:, 1]]; s.add(k, np.r_[w, w + (0, y1 - y0 - a, 0)], np.r_[np.c_[j, e, e + n], np.c_[j, e + n, j + n]], M, at)
                if a:   # the taken-off edge: each corner of the shape to the nearest spot on the smaller one
                    u = np.array([r1.interpolate(r1.project(sg.Point(*c))).coords[0] for c in o]); s.add(k, np.r_[w, np.c_[u[:, 0], np.full(n, y0), u[:, 1]]], np.r_[np.c_[j, e, e + n], np.c_[j, e + n, j + n]], M, at)
    def turn(s, k, prof, n=160, M=None, at=(0, 0, 0)):   # turned about the way you're looking: (radius, y) from the middle outwards
        P = np.asarray(prof, float); a = np.linspace(0, 2 * np.pi, n, endpoint=False); V = np.stack([P[:, None, 0] * np.cos(a), np.repeat(P[:, None, 1], n, 1), P[:, None, 0] * np.sin(a)], 2).reshape(-1, 3); m = len(P); i = (np.arange(m - 1)[:, None] * n + np.arange(n)).ravel(); j = (np.arange(m - 1)[:, None] * n + (np.arange(n) + 1) % n).ravel(); s.add(k, V, np.r_[np.c_[i, j, j + n], np.c_[i, j + n, i + n]], M, at)
    def pipe(s, k, a, b, r, n=40, r2=None, cap=.12):   # a round bar from a to b, its ends rounded off a little
        a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = np.linalg.norm(d); d /= L; u = np.cross(d, (0, 0, 1.) if abs(d[2]) < .9 else (1., 0, 0)); u /= np.linalg.norm(u); w = np.cross(d, u); r2 = r if r2 is None else r2; c = cap * r; P = [(0, 0), (r - c, 0), (r, c), (r2, L - c), (r2 - c, L), (0, L)]; t = np.linspace(0, 2 * np.pi, n, endpoint=False); V = np.concatenate([a + d * h + q * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * w) for q, h in P]); m = len(P); i = (np.arange(m - 1)[:, None] * n + np.arange(n)).ravel(); j = (np.arange(m - 1)[:, None] * n + (np.arange(n) + 1) % n).ravel(); s.add(k, V, np.r_[np.c_[i, j, j + n], np.c_[i, j + n, i + n]])
    def ring(s, k, R, r, n=160, m=28, M=None, at=(0, 0, 0)):   # a hoop facing you
        a, b = np.meshgrid(np.linspace(0, 2 * np.pi, n, endpoint=False), np.linspace(0, 2 * np.pi, m, endpoint=False), indexing='ij'); q = R + r * np.cos(b); V = np.stack([q * np.cos(a), r * np.sin(b), q * np.sin(a)], 2).reshape(-1, 3); i = np.arange(n * m); j = (i // m) * m + (i + 1) % m; s.add(k, V, np.r_[np.c_[i, j, (j + m) % (n * m)], np.c_[i, (j + m) % (n * m), (i + m) % (n * m)]], M, at)
    def bolt(s, k, x, y, z, r=.008): s.turn(k, [(0, y - r * .7), (r * .7, y - r * .7), (r, y - r * .35), (r, y + r)], 6, at=(x, 0, z))
    def blobs(s, k, C, R, n=7):   # plain rounded lumps, many at once: C, their middles, R, how wide, deep and high
        t = np.linspace(0, np.pi, n); f = np.linspace(0, 2 * np.pi, 2 * n, endpoint=False); B = np.stack([np.sin(t)[:, None] * np.cos(f), np.sin(t)[:, None] * np.sin(f), np.repeat(np.cos(t)[:, None], 2 * n, 1)], 2).reshape(-1, 3); m = 2 * n; i = (np.arange(n - 1)[:, None] * m + np.arange(m)).ravel(); j = (np.arange(n - 1)[:, None] * m + (np.arange(m) + 1) % m).ravel(); F = np.r_[np.c_[i, i + m, j + m], np.c_[i, j + m, j]]; C, R = np.asarray(C, float), np.asarray(R, float); V = (C[:, None] + B[None] * R[:, None]).reshape(-1, 3); s.add(k, V, (F[None] + (np.arange(len(C)) * len(B))[:, None, None]).reshape(-1, 3))
    def leaves(s, k, C, R, m, size, seed, flat=.35):   # crowns: C, their middles, R, how wide and high each is (n by 3); m leaves to a crown, each a bent-over pair of triangles, thickest on the outside
        r = rnd(seed); C, R = np.asarray(C, float), np.asarray(R, float); n = len(C); u = r.normal(size=(n, m, 3)); u /= np.linalg.norm(u, axis=2, keepdims=True); u[..., 2] = np.where(u[..., 2] < -.35, -u[..., 2], u[..., 2]); P = C[:, None] + u * R[:, None] * r.uniform(.72, 1.06, (n, m, 1)); N = u + r.normal(size=(n, m, 3)) * .55 + (0, 0, flat); N /= np.linalg.norm(N, axis=2, keepdims=True); a = np.cross(N, r.normal(size=(n, m, 3))); a /= np.linalg.norm(a, axis=2, keepdims=True); b = np.cross(N, a); L = size * r.uniform(.6, 1.3, (n, m, 1)); w = L * .42
        V = np.stack([P - a * L, P + b * w + N * L * .12, P + a * L - N * L * .18, P - b * w + N * L * .12], 2).reshape(-1, 3); i = np.arange(n * m) * 4; s.add(k, V, np.r_[np.c_[i, i + 1, i + 2], np.c_[i, i + 2, i + 3]])
    def lamp(s, o, t, w, h, c):   # a soft light: a sheet at o facing t
        s.L.append({'type': 'rectangle', 'to_world': T4().look_at(list(map(float, o)), list(map(float, t)), [0, 1., 0] if abs(o[0] - t[0]) + abs(o[1] - t[1]) < 1e-6 else [0.01, .02, 1.]) @ T4().scale([w / 2, h / 2, 1.]), 'emitter': {'type': 'area', 'radiance': {'type': 'rgb', 'value': list(map(float, c))}}})
    def spot(s, o, t, c, a=30): s.L.append({'type': 'spot', 'to_world': T4().look_at(list(map(float, o)), list(map(float, t)), [0.01, .02, 1.]), 'intensity': {'type': 'rgb', 'value': list(map(float, c))}, 'cutoff_angle': a, 'beam_width': a * .4})
    def shoot(s, cam, w, h, spp=256, sky=(.0, .0, .0), depth=7, alpha=False, hide=(), far=90., crop=None):   # alpha: clear where there's nothing (so no lamp may stand behind it, and no sky)
        # cam: ('flat', from, to, width, height) straight on with no perspective, or ('eye', from, to, degrees across)
        up = list(map(float, cam[5])) if len(cam) > 5 else [0, 0, 1.] if abs(cam[2][2] - cam[1][2]) < .9 * np.linalg.norm(np.subtract(cam[2], cam[1])) else [0, 1., 0]
        to = T4().look_at(list(map(float, cam[1])), list(map(float, cam[2])), up); sen = {'type': 'orthographic', 'near_clip': .001, 'far_clip': 60., 'to_world': to @ T4().scale([cam[3] / 2, cam[3] / 2, 1.])} if cam[0] == 'flat' else {'type': 'perspective', 'fov': float(cam[3]), 'fov_axis': 'x', 'near_clip': .001, 'far_clip': far, 'to_world': to}
        sen['film'] = {'type': 'hdrfilm', 'width': w, 'height': h, 'pixel_format': 'rgba' if alpha else 'rgb', 'component_format': 'float32', 'rfilter': {'type': 'box'}, **({'crop_offset_x': crop[0], 'crop_offset_y': crop[1], 'crop_width': crop[2] - crop[0], 'crop_height': crop[3] - crop[1]} if crop else {})}; D = {'type': 'scene', 'sensor': sen}
        if any(sky): D['sky'] = {'type': 'constant', 'radiance': {'type': 'rgb', 'value': list(map(float, sky))}}
        for i, l in enumerate(s.L): D[f'l{i}'] = l
        def shape(P, k, tag):
            tri = np.concatenate([v[f] for v, f in P]); N = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); g = np.linalg.norm(N, axis=1) > 1e-12; tri, N = tri[g], N[g]; ax = np.abs(N).argmax(1); q = tri.reshape(-1, 3); A = np.repeat(ax, 3); uv = np.where((A == 0)[:, None], q[:, [1, 2]], np.where((A == 1)[:, None], q[:, [0, 2]], q[:, [0, 1]])) / s.uv[k]
            p = os.path.join(TMP, f'{id(s)}_{tag}_{k}.ply'); a = np.zeros(len(q), [(c, '<f4') for c in 'xyzuv']); a['x'], a['y'], a['z'] = q.T; a['u'], a['v'] = uv.T; f = np.zeros(len(tri), [('n', 'u1'), ('i', '<i4', 3)]); f['n'] = 3; f['i'] = np.arange(len(q)).reshape(-1, 3)
            with open(p, 'wb') as o: o.write(f'ply\nformat binary_little_endian 1.0\nelement vertex {len(q)}\nproperty float x\nproperty float y\nproperty float z\nproperty float u\nproperty float v\nelement face {len(tri)}\nproperty list uchar int vertex_indices\nend_header\n'.encode()); o.write(a.tobytes()); o.write(f.tobytes())
            d = {'type': 'ply', 'filename': p, 'face_normals': True, 'bsdf': {'type': 'ref', 'id': 'b_' + k}}
            if s.e[k]: d['emitter'] = {'type': 'area', 'radiance': {'type': 'rgb', 'value': list(map(float, s.e[k]))}}
            if k == 'cut' and getattr(s, 'cutmap', None) is not None: d['emitter'] = {'type': 'area', 'radiance': {'type': 'bitmap', 'bitmap': s.cutmap, 'raw': True, 'wrap_mode': 'repeat'}}
            return d
        for k in s.b: D['b_' + k] = s.b[k]
        for k, P in s.m.items():
            if P and k not in hide: D['m_' + k] = shape(P, k, 'm')
        for g, S_ in s.G.items(): D['g_' + g] = {'type': 'shapegroup', **{'m_' + k: shape(P, k, g) for k, P in S_.m.items() if P and k not in hide}}
        for i, (g, M) in enumerate(s.I): D[f'i{i}'] = {'type': 'instance', 'to_world': T4(M), 'g': {'type': 'ref', 'id': 'g_' + g}}
        R = np.nan_to_num(np.array(mi.render(mi.load_dict(D), integrator=mi.load_dict({'type': 'aov', 'aovs': 'al:albedo,nn:sh_normal,dd:depth', 'img': {'type': 'path', 'max_depth': depth, 'hide_emitters': bool(alpha and any(sky))}}), spp=spp))); c = 4 if alpha else 3; s.depth = R[..., c + 6]
        im = pyoidn.denoise(np.ascontiguousarray(R[..., :3].astype(np.float32)), albedo=np.ascontiguousarray(np.clip(R[..., c:c + 3], 0, 1).astype(np.float32)), normal=np.ascontiguousarray(R[..., c + 3:c + 6].astype(np.float32)), hdr=True); return (im, np.clip(R[..., 3], 0, 1)) if alpha else im
def film(im, ex=1., bloom=.10, warm=(1, 1, 1)):   # the way a film camera would have it: soft shoulders, a little glow round what's bright
    im = np.maximum(im, 0) * ex * np.array(warm, np.float32); n = im.shape[0]; b = np.minimum(im, 6); g = sum(cv2.GaussianBlur(b, (0, 0), n * q) for q in (.006, .02, .06)) / 3; im = im * (1 - bloom) + g * bloom; a, b, c, d, e = 2.51, .03, 2.43, .59, .14; im = np.clip(im * (a * im + b) / (im * (c * im + d) + e), 0, 1); return np.where(im <= .0031308, im * 12.92, 1.055 * np.power(np.maximum(im, 1e-6), 1 / 2.4) - .055)
def save(p, im, a=None, q=86):
    x = np.clip(im * 255 + rnd(3).uniform(-.5, .5, im.shape), 0, 255).astype(np.uint8)[..., ::-1]; x = np.dstack([x, np.clip(a * 255, 0, 255).astype(np.uint8)]) if a is not None else x; cv2.imwrite(p, x, [cv2.IMWRITE_WEBP_QUALITY, q] if p.endswith('.webp') else []); print(os.path.basename(p), x.shape[:2], os.path.getsize(p) // 1024, 'KB', flush=True)
