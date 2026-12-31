# python3 things.py OUT [q] name…   each thing, from its own picture in the films (what it was looked up in is named beside it)
from solid import *
def GRASS(T, c=(.105, .19, .045)): n = noise(512, 8, 8); T.mat('grass', c, rough=1, tex=.35 + n * 1.1, bump=n, bs=.10, uv=1.5)
def SOIL(T, c=(.17, .115, .08)): n = noise(512, 7, 2); T.mat('soil', c, rough=1, tex=.25 + n * 1.2, bump=n, bs=.35, uv=2.2)
def cobble(n, seed, s=512):   # fitted stones
    r = np.random.default_rng(seed); g = np.stack(np.meshgrid(np.arange(n), np.arange(n), indexing='ij'), -1).reshape(-1, 2) + r.uniform(.12, .88, (n * n, 2)); y, x = np.mgrid[0:s, 0:s] / s * n; D = np.full((2, s, s), 9.); w = np.zeros((s, s)); t = r.uniform(.6, 1.1, n * n)
    for i, (a, b) in enumerate(g):
        d = np.hypot((y - a + n / 2) % n - n / 2, (x - b + n / 2) % n - n / 2); k = d < D[0]; D[1] = np.where(k, D[0], np.minimum(D[1], d)); w[k] = t[i]; D[0] = np.minimum(D[0], d)
    return w * np.clip((D[1] - D[0]) * 7, .25, 1)
def clod(T, g, z, deep, seed, k='soil', n=26):   # what came up with it: ground torn out in a rough point, never a smooth bowl
    r = np.random.default_rng(seed); q = g.buffer(-.02); c = np.array(g.centroid.coords[0]); P = np.array([q.exterior.interpolate(t, True).coords[0] for t in np.linspace(0, 1, n, endpoint=False)]); L = [M.hull_points(np.r_[np.c_[P * .5 + c * .5, np.full(n, z)], np.c_[P * .4 + c * .6, np.full(n, z - deep * .4)]])]
    for i in range(n * 2):
        a = P[i % n] * r.uniform(.45, 1.0) + 0; a = c + (P[i % n] - c) * r.uniform(.15, .93); f = 1 - np.linalg.norm(a - c) / np.linalg.norm(P[i % n] - c); h = deep * (.22 + .78 * f ** .8) * r.uniform(.6, 1.1); w = r.uniform(.5, 1.0) * min(g.bounds[2] - g.bounds[0], g.bounds[3] - g.bounds[1]) * .20; q_ = [[a[0] + w * math.cos(t) * r.uniform(.7, 1.2), a[1] + w * math.sin(t) * r.uniform(.7, 1.2), z] for t in np.linspace(0, 6.28, 7)]; L.append(M.hull_points(np.array(q_ + [[a[0] + w * .45 * math.cos(t), a[1] + w * .45 * math.sin(t), z - h * .62] for t in r.uniform(0, 6.28, 4)] + [[a[0] + r.normal(0, w * .2), a[1] + r.normal(0, w * .2), z - h]])))
    m = M.batch_boolean(L, m3.OpType.Add) ^ M.extrude(m3.CrossSection([np.array(sg.polygon.orient(q).exterior.coords)[:-1]]), deep * 2).translate([0, 0, z - deep * 2 + .001]); T.put(k, m)
def shell(T, k, i, x0, x1, y0, y1, z0, z1, t):   # a building's walls: its outside, and the rooms' side of them
    b = lambda a: M.cube([x1 - x0 - 2 * a, y1 - y0 - 2 * a, z1 - z0 - 2 * a]).translate([x0 + a, y0 + a, z0 + a]); T.put(k, b(0) - b(t / 2)); T.put(i, b(t / 2) - b(t))
def bush(T, x, y, z, s, k='bush', seed=0):
    r = np.random.default_rng(int(abs(x * 97 + y * 31)) + seed); L = [M.sphere(s * r.uniform(.34, .52), 10).translate((np.array([x, y, z]) + r.normal(0, .42, 3) * s * (1.1, .7, .7)).tolist()) for _ in range(9)]
    if k not in T.P: n = noise(256, 7, 21); T.mat(k, (.055, .115, .035), rough=1, tex=.3 + n * 1.4, bump=n, bs=.14, uv=.8)
    T.put(k, M.batch_boolean(L, m3.OpType.Add))
def house(q):   # 2800 Sherwood Drive, Westview, as it stands in episode five: green boards, white trim, dark red shutters, three little gables with round windows
    T = Thing(); r = np.random.default_rng(3); y = np.linspace(0, 1, 512); lap = np.tile((((y * 8) % 1) ** .5)[:, None], (1, 512)); sh = np.zeros((512, 512))
    for i in range(16):
        x = r.integers(0, 40)
        while x < 552: w = r.integers(22, 46); sh[i * 32:i * 32 + 32, max(0, x - 40):max(0, x - 40 + w)] = r.uniform(.62, 1.05); x += w
        sh[i * 32:i * 32 + 4] *= .5
    br = np.full((512, 512), .55)
    for i in range(32):
        for j in range(-1, 9): x = j * 64 + (i % 2) * 32; br[i * 16 + 2:i * 16 + 16, max(0, x + 2):max(0, x + 62)] = r.uniform(.75, 1.1)
    T.mat('board', (.36, .50, .38), rough=.7, tex=.80 + .22 * lap, bump=lap, bs=.03, uv=2.0); T.mat('white', (.80, .79, .74), rough=.6); T.mat('shut', (.20, .045, .05), rough=.6); T.mat('roof', (.30, .27, .27), rough=.9, tex=sh, uv=1.7); T.mat('low', (.13, .13, .17), rough=.9, tex=sh, uv=1.7); T.mat('brick', (.46, .20, .15), rough=.9, tex=br, uv=1.3)
    T.mat('glass', (.10, .15, .20), rough=.08, spec=.9); T.mat('stone', (.34, .31, .28), rough=.95, tex=cobble(8, 6), uv=1.5); T.mat('door', (.17, .07, .04), rough=.5); GRASS(T); SOIL(T); T.mat('path', (.48, .46, .43), rough=.9)
    W = 5.6; D = 4.2; t = .14   # half its width, its depth
    b = lambda k, *a: T.box(k, *a)
    up = sg.box(-W, 0, W, 5.0)
    WX = [(-4.75, .62, 1.05, 2.98, 4.62), (-2.65, .5, .5, 3.02, 4.6), (-.55, .5, .5, 3.45, 4.55), (2.0, .5, .5, 3.0, 4.6), (4.35, .5, .5, 3.0, 4.6)]
    T.mat('room', (.62, .55, .44), rough=.9); shell(T, 'board', 'room', -W, W, 0, D, 0, 5.0, .2); T.box('room', -W + .1, W - .1, .1, D - .1, 2.6, 2.76)
    def win(x, hw, z0, z1, y=0., sh_=.24, bars=3):
        b('white', x - hw - .07, x + hw + .07, y - .07, y + .05, z0 - .07, z1 + .07); b('glass', x - hw, x + hw, y - .09, y + .03, z0, z1); b('white', x - .02, x + .02, y - .105, y, z0, z1)
        for i in range(1, bars + 1): z = z0 + (z1 - z0) * i / (bars + 1); b('white', x - hw, x + hw, y - .105, y, z - .018, z + .018)
        b('white', x - hw - .12, x + hw + .12, y - .14, y, z0 - .15, z0 - .05)
        if sh_: [b('shut', x + s * (hw + .09), x + s * (hw + .09 + sh_), y - .075, y + .02, z0 - .02, z1 + .02) for s in (-1, 1)]
    for x in (-4.6, -2.45, 2.05, 4.45): win(x, .36, 3.25, 4.62)
    win(-.35, .36, 3.72, 4.62, bars=1)
    for x in (-4.35, 4.35): win(x, .42, .62, 2.12)
    for x in (.0,): pass
    # the bay window, the door in its stone, the porch
    bay = sg.Polygon([(1.0, .1), (1.35, -.42), (2.9, -.42), (3.25, .1)]); T.top('white', bay, .35, 2.25)
    for x in (1.52, 2.12, 2.72): b('glass', x - .23, x + .23, -.45, -.3, .72, 2.05); b('white', x - .015, x + .015, -.47, -.3, .72, 2.05); [b('white', x - .23, x + .23, -.47, -.3, z - .015, z + .015) for z in (1.16, 1.6)]
    b('stone', -3.3, .55, -.03, .1, 0, 2.5); b('white', -1.75, -.72, -.08, .1, .1, 2.3); b('door', -1.62, -.85, -.12, .1, .12, 2.18); b('glass', -1.45, -1.02, -.135, -.1, 1.15, 1.95)
    T.side('low', sg.Polygon([(-1.5, 2.42), (-1.5, 2.56), (.1, 3.22), (.1, 2.42)]), -W - .12, W + .12); b('white', -W - .14, W + .14, -1.55, -1.44, 2.36, 2.52)
    for x in (-3.35, -1.95, -.35, .62): b('white', x - .07, x + .07, -1.42, -1.28, .12, 2.42); b('white', x - .11, x + .11, -1.46, -1.24, .1, .28); b('white', x - .11, x + .11, -1.46, -1.24, 2.26, 2.42)
    b('brick', -3.5, .8, -1.55, 0, -.05, .1); b('brick', -2.4, -.1, -2.05, -1.5, -.05, .03)
    # the roof along it, the three gables, the chimney
    [T.side('board', sg.Polygon([(0, 5.0), (D, 5.0), (D / 2, 6.45)]), x, x + .16) for x in (-W + .02, W - .18)]; T.side('roof', sg.Polygon([(-.42, 4.84), (D / 2, 6.44), (D + .42, 4.84), (D + .42, 5.02), (D / 2, 6.70), (-.42, 5.02)]), -W - .3, W + .3); b('white', -W - .32, W + .32, -.47, -.40, 4.80, 5.0)
    for x in (-4.35, -1.35, 3.35):
        T.front('board', sg.Polygon([(x - .55, 5.0), (x + .55, 5.0), (x, 6.02)]), -.30, .9); g = sg.Polygon([(x - .74, 4.92), (x, 6.30), (x + .74, 4.92), (x + .56, 4.92), (x, 5.98), (x - .56, 4.92)]); T.front('white', g, -.42, -.28); T.front('roof', sg.Polygon([(x - .74, 4.94), (x, 6.32), (x + .74, 4.94), (x + .66, 4.94), (x, 6.18), (x - .66, 4.94)]), -.30, 1.6)
        c = sg.Point(x, 5.42); T.front('white', c.buffer(.2), -.36, -.2); T.front('glass', c.buffer(.135), -.38, -.2)
    b('brick', -5.35, -4.65, 1.1, 1.9, 5.0, 7.75); b('brick', -5.43, -4.57, 1.02, 1.98, 7.4, 7.62)
    # the garage, set back on the right
    shell(T, 'board', 'room', W, 8.3, 1.2, D, 0, 2.3, .16); T.side('low', sg.Polygon([(.8, 2.24), (.8, 2.38), (2.7, 3.35), (D + .2, 2.38), (D + .2, 2.24)]), W - .1, 8.55); b('white', 6.05, 7.95, 1.12, 1.3, 0, 1.98); b('door', 6.15, 7.85, 1.08, 1.3, 0, 1.9)
    # the ground that came up with it
    g = sg.Polygon([(-6.7, -2.4), (-4.5, -3.2), (-1, -3.45), (3, -3.3), (7.4, -2.6), (8.9, -.8), (8.9, 4.6), (4, 5.0), (-4, 5.0), (-6.8, 4.4)]); T.top('grass', g, -.30, -.03); T.top('path', sg.Polygon([(-1.85, -3.36), (-.65, -3.42), (-.75, -2.0), (-1.75, -2.0)]), -.1, .0)
    clod(T, g, -.29, 1.7, 8)
    for x, y_, s in ((-5.3, -.75, .62), (-4.2, -.7, .5), (3.6, -.75, .5), (4.7, -.75, .6), (5.6, -.6, .55), (1.4, -.95, .36), (2.6, -.95, .38)): bush(T, x, y_, .12, s)
    T.sun = (-.62, -.62, .62), (3.6, 3.0, 2.2)
    return T, dict(cam=('eye', (-8.2, -24, 3.6), (1.1, 0, 2.5), 40), w=900, h=560, n=0, blocks=(1.7, 2.4, 1.15), group=26, seed=4, cutuv=2.4, inner=9, sky=(.40, .46, .62), ex=.80)
ALL = {'ch-7': house}
if __name__ == '__main__':
    a = sys.argv[2:]; q = 'q' in a; O = sys.argv[1]
    for k in [x for x in a if x not in 'qw'] or ALL: T, o = ALL[k](q); w = o.pop('w'); h = o.pop('h'); shoot(T, k, O, o.pop('cam'), w, h, spp=24 if q else 96, only='w' in a, **o); print(k, flush=True)
