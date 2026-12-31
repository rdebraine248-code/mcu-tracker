# Whose is whose, and how each comes apart: every one the way that thing would be put together. python people.py OUTDIR id... (people.py hands these the ids in NEW)
from bench import *
def poly3(b, V, F, k=1.5, wd=.5, shade=.12, hatch=0, kh=.34):   # a solid with flat sides, from its corners; hatch rules lines down each side
    V = np.asarray(V, float); E = {}
    for f in F: b.face([V[list(f)]], shade); [E.setdefault(tuple(sorted((f[i], f[(i + 1) % len(f)]))), 0) for i in range(len(f))]
    b.line(np.array([V[a] for a, _ in E]), np.array([V[c] for _, c in E]), k, 0, None, wd)
    if hatch:
        for f in F:
            if len(f) == 4: p = V[list(f)]; n = max(2, int(max(np.linalg.norm(p[1] - p[0]), np.linalg.norm(p[2] - p[3])) / hatch)); t = (np.arange(1, n) / n)[:, None]; b.line(p[0] + (p[1] - p[0]) * t, p[3] + (p[2] - p[3]) * t, kh)
def cut(polys, x0, x1, y0, y1, res=240):   # the part of an outline inside a window
    A = np.vstack(polys); lo, hi = A.min(0) - .05, A.max(0) + .05; m = np.zeros(np.ceil((hi - lo) * res).astype(int)[::-1] + 1, np.uint8); cv2.fillPoly(m, [np.round((p - lo) * res).astype(np.int32) for p in polys], 255); yy, xx = np.mgrid[:m.shape[0], :m.shape[1]]; X, Y = xx / res + lo[0], yy / res + lo[1]; m[(X < x0) | (X > x1) | (Y < y0) | (Y > y1)] = 0
    return [cv2.approxPolyDP(c, 1.1, True)[:, 0] / res + lo for c in cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)[0] if cv2.contourArea(c) > 160]
def four(s):   # the badge off the suit: what it's mounted on, its ring, and the number out of the middle of it
    s.cam(-54, -12, 0, (0, 0, 15), 1330, (800, 210)); q = .0415; ro, ri = [np.linalg.norm(mark('four1', q, which=(i,))[0], axis=1).mean() for i in (0, 3)]; z0, z1, z2 = -2.45, -.05, 1.85
    def draw(b):
        b.lathe([(0, z0), (ro, z0), (ro, z0 + .12), (ri, z0 + .12), (ri, z0 + .05), (0, z0 + .05)], rings=[(r, z0 + .052) for r in np.arange(.26, ri, .066)], kr=.38, rims=(1, 2, 3)); [b.lathe([(.05, z0 + .05), (.05, z0 + .13), (0, z0 + .13)], at(1.14 * math.cos(t), 1.14 * math.sin(t), .02), 1., .3, n=18) for t in np.arange(4) * TAU / 4 + TAU / 8]
        b.lathe([(.20, z0 + .05), (.20, z0 + .30), (.12, z0 + .30), (.12, z0 + .05)], k=1.4); b.axis((0, 0, z0 + .30), (0, 0, z1 - .2)); b.slab([circ(ro), circ(ri)], z1 - .16, z1 + .16, hatch=None, k=1.7, rule=.075); [b.path(np.column_stack([circ(r), np.full(160, z1 + .163)]), .5, 0, True) for r in np.linspace(ri, ro, 5)[1:-1]]
        b.axis((0, 0, z1), (0, 0, z2 - .2)); b.slab(mark('four1', q, which=(4, 5, 7)), z2 - .20, z2 + .14, k=2., wd=.8, hatch=(.045, .36, 0), shade=.26, rule=.07, kr=.42); b.axis((0, 0, z2 + .16), (0, 0, z2 + .75))
    lay(s, draw, (600, 18, 1150, 400), top=True)
def fury(s):   # the eyepatch: the leather, what it's padded with, and the strap it hangs on
    s.cam(-50, 11, 0, (0, 0, 16), 1330, (800, 210)); P = mark('fury8', .098, np.array(MK['fury8'][0]).mean(0)); zf = lambda x, y: .42 * (1 - (x / 1.35) ** 2 - (y / 1.35) ** 2); Zs = (-2.75, -.35, 1.85)
    def draw(b):
        a = np.linspace(0, TAU, 170); T = at(0, .10, Zs[0], rx=26, rz=6); rx, rz = 1.34, 1.42; Q = lambda e, o=0.: T(np.stack([(rx + o) * np.sin(a), 0 * a + e, (rz + o) * np.cos(a) - rz], 1)); G = np.array([Q(e) for e in (-.15, .15)]); b.mesh(G, .16); [b.path(g, 1.7, 0, False, None, .7) for g in G]; [b.path(Q(e, .003), .9, 0, False, (6, 5)) for e in (-.105, .105)]; b.line(G[0][::3], G[1][::3], .34)
        for t0 in (-44,): t = R(t0); U = lambda p, t=t, t0=t0: T(at(rx * math.sin(t), 0, rz * math.cos(t) - rz, ry=t0 * .95)(p)); b.slab([np.array([(-.22, -.24), (.22, -.24), (.22, .24), (-.22, .24)]), np.array([(-.13, -.16), (.13, -.16), (.13, .16), (-.13, .16)])], .02, .11, U, hatch=None, k=1.8, wd=.6); b.slab([np.array([(-.03, -.16), (.03, -.16), (.03, .16), (-.03, .16)])], .03, .12, U, hatch=None, k=1.5)
        b.axis((0, .1, Zs[0] + .12), (0, .1, Zs[1] - .1)); F = b.shell(grow(P, -.05), lambda x, y: zf(x, y) + Zs[1], .22, k=1.6, g=0, shade=.18); I = grow(P, -.19)[0]; c = [(x + (.07 if j % 2 else 0), y) for j, y in enumerate(np.arange(-1.2, 1.2, .122)) for x in np.arange(-1.3, 1.3, .14)]; [b.path(F(np.array(p) + circ(.037, 14), .004), .8, 0, True) for p in c if cv2.pointPolygonTest(I.astype(np.float32), (float(p[0]), float(p[1])), False) > 0]
        b.axis((0, .05, Zs[1] + .42), (0, 0, Zs[2] + .2)); F = b.shell(P, lambda x, y: zf(x, y) + Zs[2], .12, k=2., wd=.8, g=.050, kg=.36, grid='x', shade=.24); b.path(F(dense(grow(P, -.085)[0], .03), .006), 1.5, 1, True, (7, 6)); b.path(F(dense(grow(P, -.15)[0], .03), .006), .9, 0, True)
    lay(s, draw)
def ring3(b, T, r=1., k=1., t=.125, w=.30):   # one of the ten: a heavy band, ridged, rounded over at its edges
    b.lathe([(r, -w / 2 + .05), (r, w / 2 - .05), (r - .05, w / 2), (r - t, w / 2), (r - t, -w / 2), (r - .05, -w / 2), (r, -w / 2 + .05)], T, 1.35 * k, .4, rings=[(r + .001, z) for z in np.linspace(-w / 2 + .09, w / 2 - .09, 3)], kr=.45 * k, longs=30, kl=.24 * k, rims=(2, 3), n=72)
def shang(s):   # five for one arm, five for the other, each on a line of its own with what drives them running dead through the middle; the nearest of each is opened up
    s.cam(-58, -10, 0, (0, 0, 24), 1330, (800, 210)); off = ((-1.0, 1.24, .3), (1.25, -1.24, -.5)); L = 1.62
    def draw(b, lines=True):
        for x, y, z0 in off:
            for i in range(1, 5): ring3(b, at(x, y, z0 - i * L + .1), 1.0, .95, w=.34)
            z = z0 + .75; g = .16
            for i in range(6): t0, t1 = i * 60 + 8, i * 60 + 52; m = R(i * 60 + 30); P = np.vstack([circ(1.0, 20, a0=t0, a1=t1), circ(.875, 20, a0=t1, a1=t0)]) + np.array((math.cos(m), math.sin(m))) * g; b.slab([P + (x, y)], z - .19, z + .19, k=1.6, hatch=(.04, .4, i * 60), rule=.05, kr=.4, shade=.2)
            b.lathe([(.82, z - .11), (.82, z + .11), (.74, z + .11), (.74, z - .11), (.82, z - .11)], at(x, y), 2., .7, rings=[(.78, z + .112)], kr=1.4, longs=40, kl=.5, shade=.6)
    b = lay(s, draw, (600, 14, 1150, 336), top=True); c = Bench(s); c.D = b.D
    for x, y, z0 in off:
        for e in (-.024, -.012, 0, .012, .024): c.line([(x, y + e, z0 - 4 * L - .7)], [(x, y + e, z0 + 2.2)], 1.9, 0)
    c.done(0, 0)
def avengers(s):   # the badge: its ring, the A out in front, and the plate it was all bolted to
    s.cam(-52, -12, 0, (0, 0, 15), 1330, (800, 210)); q = .0445; P = mark('avengers1', q, (32, 32)); z0, z1, z2 = -2.60, -.05, 1.95; ro = max(np.linalg.norm(P[1], axis=1).max(), np.linalg.norm(P[2], axis=1).max())
    def draw(b):
        b.lathe([(0, z0), (ro, z0), (ro, z0 + .10), (0, z0 + .10)], rings=[(r, z0 + .102) for r in (.36, .40, .74, .78)], kr=.9, rims=(1, 2)); [b.line([(.40 * math.cos(t), .40 * math.sin(t), z0 + .102)], [(.74 * math.cos(t), .74 * math.sin(t), z0 + .102)], .7) for t in np.arange(12) * TAU / 12]
        for i in range(8): t = i * TAU / 8 + .2; b.lathe([(.06, z0 + .10), (.06, z0 + .17), (.0, z0 + .17)], at(.95 * math.cos(t), .95 * math.sin(t)), 1., .3, n=18)
        b.axis((0, 0, z0 + .10), (0, 0, z2 - .2)); [b.slab([P[i]], z1 - .15, z1 + .15, k=1.7, hatch=(.045, .34, 0), rule=.07, shade=.15) for i in (1, 2)]
        b.slab([P[3]], z2 - .17, z2 + .17, k=2., wd=.8, hatch=(.045, .38, 0), rule=.07, kr=.42, shade=.26); b.slab([P[0]], z2 - .17, z2 + .17, k=1.8, wd=.6, hatch=(.045, .40, 0), rule=.07, shade=.26)
    lay(s, draw, (668, 14, 1150, 400), top=True)
def star3(b, T, r=.6, h=.16, k=1.7, t=.06, hatch=.05):   # a star with a ridge down every point
    S = star(r); V = np.vstack([np.column_stack([S, np.zeros(10)]), [(0, 0, h)], np.column_stack([S, np.full(10, -t)]), [(0, 0, -t)]]); V = T(V)
    for i in range(10): j = (i + 1) % 10; b.face([V[[i, j, 10]]], .28); b.face([V[[i, j, 11 + j, 11 + i]]], .2); b.face([V[[11 + i, 11 + j, 21]]], .2); f = np.arange(1, int(r / hatch)) * hatch / r; b.line(V[i] + (V[10] - V[i]) * f[:, None], V[j] + (V[10] - V[j]) * f[:, None], .55 if i % 2 else .22)
    b.path(V[:10], k, 0, True, None, .7); b.path(V[11:21], k * .6, 0, True); b.line(V[:10], np.repeat(V[10:11], 10, 0), k * .7, 0, None, .3); b.line(V[:10:2], V[11:21:2], k * .8)
def cap(s):   # the shield, a band at a time: each one curved, each a size down from the last, the star off the front of it
    s.cam(-54, -10, 0, (0, 0, 16), 1330, (800, 210)); zf = lambda r: .50 * (1 - (r / 1.5) ** 2); B3 = ((1.5, 1.235, -3.1), (1.225, .89, -1.35), (.88, .605, .05), (.595, 0, 1.15))
    def draw(b):
        for i, (r1, r0, z) in enumerate(B3):
            r = np.linspace(r1, r0, 7 if r0 else 9); D = [(q, zf(q) + z) for q in r] + ([(q, zf(q) + z - .08) for q in r[::-1]]) + [(r1, zf(r1) + z)]; n = len(r)
            b.lathe(D, k=1.8, wd=.6, rings=[(q, zf(q) + z + .003) for q in np.arange(r0 + .03, r1 - .01, .034)], kr=.36, rims=(0, n - 1) if r0 else (0,), n=110, shade=.22 if i % 2 == 0 else .10)
        b.axis((0, 0, B3[0][2] + .3), (0, 0, B3[3][2])); star3(b, at(0, 0, 2.55), .60, .15); b.axis((0, 0, B3[3][2] + .52), (0, 0, 2.5))
    lay(s, draw, (590, 46, 1150, 420), top=True)
def thor(s):   # the hammer: the ends off the block, the grip out of the bottom of it, and what's burning inside
    s.cam(-30, 13, 0, (0, 0, 14), 1330, (800, 210)); Y0 = 1.0
    def rect(x, h, w): return [(x, Y0 - h, -w), (x, Y0 + h, -w), (x, Y0 + h, w), (x, Y0 - h, w)]
    F = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    def draw(b):
        poly3(b, rect(-.74, .62, .62) + rect(.74, .62, .62), F, 1.9, .7, .16, .062, .36)
        for q in (.50, .55): b.path(np.array([(-.62, Y0 - q, .622), (.62, Y0 - q, .622), (.62, Y0 + q, .622), (-.62, Y0 + q, .622)]), 1. if q > .5 else .6, 0, True); b.path(np.array([(-.62, Y0 + .622, -q), (.62, Y0 + .622, -q), (.62, Y0 + .622, q), (-.62, Y0 + .622, q)]), 1. if q > .5 else .6, 0, True)
        for g in (-1, 1):
            x = g * 1.20; poly3(b, rect(x, .62, .62) + rect(x + g * .12, .62, .62), F, 1.7, .6, .16, .062, .36); poly3(b, rect(x + g * .12, .62, .62) + rect(x + g * .42, .40, .40), F, 1.9, .7, .20, .062, .42); [b.path(np.array(rect(x + g * .421, q, q)), .7, 0, True) for q in (.32, .20)]
            for q in np.linspace(.50, .06, 8): b.path(np.array(rect(g * .742, q, q)), 3.6 - q * 5.2, 0, True, None, .6)   # the inside of the block, still hot
            b.axis((g * .78, Y0, 0), (g * 1.18, Y0, 0))
        q = .22; poly3(b, [(a * q, y, c * q) for y in (.06, .20) for a, c in ((-1, -1), (-1, 1), (1, 1), (1, -1))], F, 1.5, .5, .16, .05, .3); b.axis((0, .38, 0), (0, .20, 0)); b.axis((0, .06, 0), (0, -.10, 0))
        y = np.linspace(-.10, -1.22, 60); b.tube(np.stack([0 * y, y, 0 * y], 1), .135 + .012 * np.sin((y + .16) * 44) ** 2, 1.6, 22, .5, 0, twist=9., kt=.95, shade=.16); b.axis((0, -1.22, 0), (0, -1.36, 0))
        b.lathe([(.0, .0), (.17, .0), (.20, .05), (.20, .15), (.15, .21), (0, .21)], at(0, -1.36, 0, rx=90), 1.6, .5, rings=[(.201, .10)], kr=.8, n=48, shade=.18)
        t = np.linspace(0, TAU, 70); b.tube(np.stack([.17 * np.sin(t) + .02, -1.82 + .25 * np.cos(t), .06 * np.sin(t)], 1), .026, 1.1, 8, .2, shade=.14, caps=False)
    lay(s, draw, (600, 12, 1090, 410))
def carol(s):   # the star off her chest, point by point round what's lit in the middle, and the two bands that came after it
    s.cam(-42, -12, 0, (0, 0, 22), 1330, (800, 210)); n = [np.array((math.cos(R(67.5 + i * 45)), math.sin(R(67.5 + i * 45)))) * .56 for i in range(8)]; Zz = (-4.75, -2.5); z3 = 1.35
    def draw(b):
        for z in Zz:
            b.lathe([(.92, z - .46), (1.0, z - .38), (1.0, z - .22), (.93, z - .17), (.93, z + .17), (1.0, z + .22), (1.0, z + .38), (.92, z + .46), (.80, z + .46), (.80, z - .46), (.92, z - .46)], k=1.6, wd=.5, rims=(1, 2, 5, 6, 7, 8), n=96, shade=.16); a = np.linspace(0, TAU, 25); c = np.stack([.932 * np.cos(a), .932 * np.sin(a)], 1); [b.line(np.column_stack([c[:-1], np.full(24, z - u)]), np.column_stack([c[1:], np.full(24, z + u)]), .9) for u in (.17, -.17)]
        b.axis((0, 0, Zz[0]), (0, 0, z3 - .1)); g = .13; T = at(0, 0, z3, ry=24)
        for i in range(8):
            a = 90 + i * 45; u = np.array((math.cos(R(a)), math.sin(R(a)))); L = 1.46 if i % 2 == 0 else .98; V = T(np.array([(*(u * .16), .16), (*n[(i - 1) % 8], .03), (*(u * L), .02), (*n[i], .03), (*(u * .16), -.08), (*n[(i - 1) % 8], -.08), (*(u * L), -.05), (*n[i], -.08)]) + (*(u * g), 0))
            for f, h in (((0, 1, 2), .10), ((0, 2, 3), .34), ((4, 5, 6), .1), ((4, 6, 7), .1), ((0, 1, 5, 4), .12), ((1, 2, 6, 5), .14), ((2, 3, 7, 6), .14), ((3, 0, 4, 7), .12)): b.face([V[list(f)]], h)
            b.path(V[[0, 1, 2, 3]], 1.9, 0, True, None, .6); b.path(V[[4, 5, 6, 7]], .7, 0, True); b.line(V[[0]], V[[2]], 1.3, 0, None, .3); b.line(V[:4], V[4:], .8); t = np.linspace(.06, .94, 13)[:, None]; b.line(V[0] + (V[2] - V[0]) * t, V[3] + (V[2] - V[3]) * t, .50)
        b.lathe([(0, .16), (.09, .12), (.14, .0), (.09, -.12), (0, -.16)], T, 2.2, .8, longs=12, kl=1.2, n=48, shade=1.2, pale=.3)
    lay(s, draw, (600, 14, 1150, 400), top=True)
def spiderman(s):   # the spider off his chest: the body lifted out, the legs off either side of it, and the plate they were set in
    s.cam(-30, 10, 0, (0, 0, 22), 1330, (800, 210)); q = .046; P = mark('spider0', q, (32, 32))
    def draw(b):
        for i, dx, z in ((0, -.62, 0), (3, -.34, .0), (4, .34, .0), (1, .62, 0)): b.slab([P[i] + (dx, 0)], z - .10, z + .10, k=1.8, wd=.7, hatch=(.045, .36, 0), rule=.08, shade=.20)
        b.slab([P[2]], -.16, .20, k=2., wd=.8, hatch=(.045, .36, 0), rule=.07, shade=.24); [b.path(np.column_stack([g, np.full(len(g), .203)]), .8, 0, True) for g in grow([P[2]], -.09)]
        for x in (-1, 1):
            for y in (.20, -.02): b.axis((x * .30, y, .0), (x * .86, y, .0), 1., (5, 4))
    lay(s, draw, (640, 20, 1090, 400))
def bucky(s):   # both of theirs in one: the ring off the back, the wings a feather at a time, and the red star that was on the arm
    s.cam(-50, -12, 0, (0, 0, 15), 1330, (800, 210)); q = .0535; P = mark('redstar1', q, (32, 32)); z0, z1, z2 = -2.85, -.05, 1.75; ro = np.linalg.norm(P[0], axis=1).mean()
    def draw(b):
        b.slab([circ(ro), circ(ro * .90)], z0 - .12, z0 + .12, hatch=None, k=1.7, rule=.08); b.path(np.column_stack([circ(ro * .95), np.full(160, z0 + .123)]), .6, 0, True); b.axis((0, 0, z0), (0, 0, z2 - .1))
        for i in range(1, 10): c = P[i].mean(0); u = c / (np.linalg.norm(c) + 1e-9); b.slab([P[i] + (u * .13 if i != 2 else 0)], z1 - .09, z1 + (.09 if i != 2 else .13), k=1.6, wd=.5, hatch=(.045, .5, -24 * np.sign(c[0]) if 3 <= i <= 8 else 0), rule=.09, shade=.20)
        star3(b, at(0, 0, z2), .74, .20, 1.9)
    lay(s, draw, (600, 16, 1150, 400), top=True)
def loki(s):   # his, off the front of theirs: the horns, the glass, and the frame it all hung in
    s.cam(-44, -10, 0, (0, 0, 22), 1330, (800, 210)); P = mark('loki0', .056, (32, 30.5)); Q = mark('tva0', .050, (32, 32)); z0, z1, z2 = -3.0, -.35, 2.05
    def draw(b):
        b.slab([Q[0], Q[1]], z0 - .14, z0 + .14, k=1.8, hatch=None, rule=.12); E = dense(Q[0] * .925, .05); b.path(np.column_stack([E, np.full(len(E), z0 + .143)]), .6, 0, True); b.axis((0, 0, z0), (0, 0, z1 - .4)); b.axis((0, 0, z1 + .4), (0, 0, z2 - .1)); T = at(0, 0, z1, rx=-90); h = .88; r = .62
        for y in (h, -h - .12): b.lathe([(0, y), (.72, y), (.72, y + .12), (0, y + .12)], T, 1.8, .6, n=72, shade=.2, longs=40, kl=.4)
        b.lathe([(r, h), (.05, .03), (.05, -.03), (r, -h)], T, 1.7, .6, n=72, rims=(0, 3), rings=[(r * u + .05 * (1 - u), h * u) for u in np.linspace(.12, .9, 7)], kr=.35, shade=.10)
        for x in (-.012, 0, .012): b.line([T([(x, 0, .5)])[0]], [T([(x, 0, -.40)])[0]], 1.5)
        b.slab([P[2]], z2 - .13, z2 + .13, k=2., wd=.8, hatch=(.045, .38, 0), rule=.07, kr=.36, shade=.26); b.slab([P[1]], z2 + .0, z2 + .20, k=1.6, wd=.5, hatch=(.045, .40, 0), rule=.07, shade=.3); [b.slab([P[i]], z2 - .08, z2 + .10, k=1.3, wd=.4, hatch=None, rule=.07) for i in (3, 4)]
    lay(s, draw, (700, 14, 1150, 400), top=True)
def daredevil(s):   # the two letters, one off the other, each with its face lifted
    s.cam(-52, 9, 0, (0, 0, 20), 1330, (800, 210)); q = .058; A, B4 = mark('dd0', q, (27.5, 33)), mark('dd1', q, (39, 33))
    def draw(b):
        for P, z, dy in ((B4, -1.75, -.34), (A, 1.05, .16)):
            P = [p + (0, dy) for p in P]; b.slab(P, z - .20, z + .20, k=1.8, wd=.6, hatch=None, rule=.075, kr=.36, shade=.18); [b.path(np.column_stack([g, np.full(len(g), z + .202)]), .8, 0, True) for g in grow(P, -.07)]; I = grow(P, -.03); b.slab(I, z + .98, z + 1.05, k=2., wd=.7, hatch=(.045, .38, 0), rule=0, shade=.26); O = max(I, key=len); O = max(I, key=lambda p: abs(area(p)))
            for v in ((-1, 1), (-1, -1), (1, 0)): p = O[np.argmax(O @ np.array(v, float))]; b.axis((*p, z + .20), (*p, z + .98), .9, (5, 5))
    lay(s, draw, (600, 16, 1150, 404))
def tbolts(s):   # the mark they were given: six arms off one hub, and the bolt that held it all
    s.cam(-40, -11, 0, (0, 0, 22), 1330, (800, 210)); p = cv2.approxPolyDP(mark('bolt0', .050)[0].astype(np.float32), .035, True)[:, 0].astype(float); a = np.degrees(np.arctan2(p[:, 1], p[:, 0])); d = np.linalg.norm(p, axis=1); far = d > d.max() * .75
    def draw(b):
        for t in range(30, 390, 60):
            i = [j for j in range(len(p)) if abs((a[j] - t + 180) % 360 - 180) < (22 if far[j] else 45)]; i.sort(key=lambda j: (a[j] - t + 180) % 360); u = np.array((math.cos(R(t)), math.sin(R(t)))); b.slab([p[i] + u * .20], -.18, .18, k=2., wd=.8, hatch=(.045, .38, t - 90), rule=.08, kr=.36, shade=.24)
        b.slab([circ(.40, 6), circ(.17, 40)], -.30, .30, k=1.8, wd=.6, hatch=None, rule=.09, shade=.22)
        z = 2.35; b.slab([circ(.40, 6)], z, z + .26, k=2., wd=.7, hatch=(.05, .3, 0), rule=.09, shade=.24); b.lathe([(.15, z - 1.05), (.15, z)], k=1.6, wd=.5, rings=[(.151, v) for v in np.arange(z - 1.02, z, .07)], kr=1., n=40, rims=(0,)); b.lathe([(0, z - 1.05), (.15, z - 1.05)], k=1.4, n=40, rims=(1,)); b.axis((0, 0, .3), (0, 0, z - 1.05))
        z = -2.2; b.slab([circ(.40, 6), circ(.16, 40)], z - .14, z + .14, k=1.8, wd=.6, hatch=None, rule=.09, shade=.24); b.axis((0, 0, z), (0, 0, -.3))
    lay(s, draw, (640, 14, 1110, 396), top=True)
def moon(s):   # what he wears on his chest and throws: the blades, the moon behind them, the ring round it
    s.cam(-50, -12, 0, (0, 0, 15), 1330, (800, 210)); q = .050; P = mark('moon0', q, (32, 32)); z0, z1, z2 = -2.60, -.05, 1.90; ro, ri = [np.linalg.norm(P[i], axis=1).mean() for i in (0, 1)]; C2 = [P[2]]; U, L = cut(C2, -9, 9, .0, 9), cut(C2, -9, 9, -9, .0); r = np.random.default_rng(4)
    K = [((-.42, .30), .30), ((.34, .48), .20), ((.30, -.28), .34), ((-.36, -.50), .20), ((-.02, .02), .12), ((.74, .08), .13), ((-.82, -.10), .13), ((.02, .82), .11), ((.10, -.84), .13), ((.66, -.62), .10)]
    def draw(b):
        b.slab([circ(ro), circ(ri)], z0 - .13, z0 + .13, k=1.7, hatch=None, rule=.08); b.axis((0, 0, z0), (0, 0, z2)); R0 = ri * .97; D = [(0, z1 - .06), (R0, z1 - .06), (R0, z1 + .02)] + [(R0 * math.cos(t), z1 + .02 + .24 * math.sin(t)) for t in np.linspace(.1, math.pi / 2, 8)]; b.lathe(D, k=1.6, wd=.5, rims=(1, 2), n=100, shade=.18); zz = lambda x, y: z1 + .025 + .24 * np.sqrt(np.maximum(0, 1 - (x * x + y * y) / R0 ** 2))
        for c, w in K:
            for e, k in ((1., 1.3), (.80, .6), (.55, .35)): t = circ(w * e, 60, c); b.path(np.column_stack([t, zz(*t.T)]), k, 0, True)
        for y in np.arange(-R0, R0, .060): w = math.sqrt(max(0, R0 ** 2 - y * y)); x = np.linspace(-w, w, 160); o = np.all([(x - c[0]) ** 2 + (y - c[1]) ** 2 > e * e for c, e in K], 0); b.path(np.stack([x, 0 * x + y, zz(x, y)], 1), np.where(o, .30, 0))
        for Q, o in ((C2, 0),): b.slab([p + (-.02, o) for p in Q], z2 - .12, z2 + .12, k=2., wd=.8, hatch=(.045, .38, 0), rule=.07, kr=.42, shade=.28); [b.path(np.column_stack([g + (-.02, o), np.full(len(g), z2 + .123)]), .9, 0, True) for g in grow(Q, -.085)]
    lay(s, draw, (590, 14, 1150, 400), eps=.05, top=True)
def defenders(s):   # one mark, four of them: cut clean down the middle and across
    s.cam(-34, 9, 0, (0, 0, 22), 1330, (800, 210)); P = mark('defenders0', .050, (32.2, 32), (0, 3)); A = np.vstack(P); x0, x1, y0, y1 = *(A[:, 0].min(), A[:, 0].max()), *(A[:, 1].min() + .10, A[:, 1].max()); w, h = x1 - x0, y1 - y0; D = lambda e: np.vstack([[(x0 + e, y1 - e), (x0 + e, y0 + e)], np.array([(x1 - e - (.62 - e * .4) * (1 - math.cos(t)) if False else x1 - .62 + (.62 - e) * math.cos(t), (y0 + .62 if t < 0 else y1 - .62) + (.62 - e) * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 60)])]); hx0, hy1, hx1, hy0 = mark('defenders0', .050, (32.2, 32), (3,))[0].min(0)[0], mark('defenders0', .050, (32.2, 32), (3,))[0].max(0)[1], *(np.array(((0, 0), (0, 0)))[0]); hh = mark('defenders0', .050, (32.2, 32), (3,))[0]; hx1, hy0 = hh[:, 0].max(), hh[:, 1].min(); hole = np.vstack([[(hx0, hy1), (hx0, hy0)], [(hx1 - .30 + .30 * math.cos(t), (hy0 + .42 if t < 0 else hy1 - .42) + .42 * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 40)]]); P = [D(0), hole]; xm, ym = -.02, (y0 + y1) / 2
    def draw(b):
        for (a0, a1, b0, b1), o in (((-9, xm, ym, 9), (-1, 1)), ((xm, 9, ym, 9), (1, 1)), ((-9, xm, -9, ym), (-1, -1)), ((xm, 9, -9, ym), (1, -1))): z = 0; b.slab([p + np.array(o) * (.15, .13) for p in cut(P, a0, a1, b0, b1)], z - .26, z + .26, k=2., wd=.8, hatch=(.045, .38, 0), rule=.08, kr=.38, shade=.24)
        b.axis((xm, ym, -1.6), (xm, ym, 1.6))
    lay(s, draw, (640, 18, 1090, 402))
def watcher(s):   # nobody they could ever get on a bench, so it's the picture of him that's come apart: the stars, the cape, and what's looking back
    s.cam(-44, -11, 0, (0, 0, 22), 1330, (800, 210)); q = .046; P = {k: mark('watcher' + str(k), q, (32, 31)) for k in (0, 2, 4, 5, 7)}; z0, z1, z2 = -3.0, -.1, 2.5; r = np.random.default_rng(12)
    def draw(b):
        b.lathe([(0, z0 - .04), (1.28, z0 - .04), (1.28, z0 + .04), (0, z0 + .04)], k=1.7, wd=.6, n=110, shade=.10, rims=(1, 2)); b.path(np.column_stack([circ(1.20), np.full(160, z0 + .043)]), .5, 0, True); st = [v for v in r.uniform(-1.1, 1.1, (150, 2)) if np.hypot(*v) < 1.08][:70]
        for v in st: w = r.choice((.012, .018, .03), p=(.5, .35, .15)); [b.line([(v[0] - w * c, v[1] - w * e, z0 + .045)], [(v[0] + w * c, v[1] + w * e, z0 + .045)], 2.4, 1) for c, e in ((1, 0), (0, 1))]
        b.axis((0, 0, z0), (0, 0, z1)); b.slab(P[0], z1 - .07, z1 + .07, k=1.9, wd=.7, hatch=(.050, .26, 0), rule=.10, shade=.14); [b.path(np.column_stack([p, np.full(len(p), z1 + .075)]), .7, 0, True) for p in P[4]]; b.path(np.column_stack([P[2][0], np.full(len(P[2][0]), z1 + .075)]), .8, 0, True, (6, 5)); b.axis((0, 0, z1), (0, 0, z2 - .1))
        b.slab(P[2], z2 - .07, z2 + .03, k=1.9, wd=.7, hatch=(.055, .20, 0), rule=.08, shade=.16); [b.path(np.column_stack([p, np.full(len(p), z2 + .035)]), .85, 0, True) for p in P[5][2:]]; [b.slab([p], z2 + .03, z2 + .05, k=1.6, wd=.5, hatch=(.012, 1.2, 0), rule=0, shade=1.2, pale=.8) for p in P[7]]
    lay(s, draw, (596, 16, 1150, 400), top=True)
NEW = 'four fury shang avengers cap thor carol spiderman bucky loki daredevil tbolts moon defenders watcher'.split()
