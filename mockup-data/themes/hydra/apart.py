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
def view(s): s.cam(-42, -11, 0, (0, 0, 20), 1330, (800, 210))   # every one of them on the same line at the same angle, the front of it top left, the rest running back to the lower right (owner, 31 December 2026: "They should all be oriented in the same direction and plane")
ENDS = dict(avengers=635, ironman=480, cap=630, thor=290, widow=655, hawkeye=402, hulk=255, fury=495, carrier=452, carol=638, antman=799, guardians=926, spiderman=483, panther=1060, strange=898, wanda=664, bucky=1007, loki=692, tbolts=715, four=763, daredevil=508, shang=863, champions=746, defenders=484, punisher=706, eternals=397, moon=738, werewolf=635, watcher=650, sony=843, foxmen=546, prunedch=737, twoearths=537)   # how far right each name runs
def put(s, draw, **o): import sys; return lay(s, draw, name=ENDS.get(sys._getframe(1).f_code.co_name, 0) + 14, **o)
def parts(polys, res=220, least=90):   # an outline's separate pieces, each with its own holes
    A = np.vstack(polys); lo, hi = A.min(0) - .05, A.max(0) + .05; m = np.zeros(np.ceil((hi - lo) * res).astype(int)[::-1] + 1, np.uint8); cv2.fillPoly(m, [np.round((p - lo) * res).astype(np.int32) for p in polys], 255); c, h = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE); f = lambda q: cv2.approxPolyDP(q, 1.1, True)[:, 0] / res + lo; return [[f(c[i])] + [f(c[j]) for j in range(len(c)) if h[0][j][3] == i and cv2.contourArea(c[j]) > least / 2] for i in range(len(c)) if h[0][i][3] < 0 and cv2.contourArea(c[i]) > least]
def ink(b, polys, z, k=.9, dash=None, wd=0.): [b.path(np.column_stack([p, np.full(len(p), z)]), k, 0, True, dash, wd) for p in polys]   # lines cut into a face
def disc(b, r, z0, z1, rings=(), kr=.4, k=1.7, shade=.12, T=at(), n=110): b.lathe([(0, z0), (r, z0), (r, z1), (0, z1)], T, k, .6, rings=[(q, z1 + .002) for q in rings], kr=kr, rims=(1, 2), n=n, shade=shade)
def four(s):   # the badge off the suit: what it's mounted on, its ring, and the number out of the middle of it
    view(s); q = .0415; ro, ri = [np.linalg.norm(mark('four1', q, which=(i,))[0], axis=1).mean() for i in (0, 3)]; z0, z1, z2 = -3.5, -.4, 2.5
    def draw(b):
        b.lathe([(0, z0), (ro, z0), (ro, z0 + .12), (ri, z0 + .12), (ri, z0 + .05), (0, z0 + .05)], rings=[(r, z0 + .052) for r in np.arange(.26, ri, .066)], kr=.38, rims=(1, 2, 3)); [b.lathe([(.05, z0 + .05), (.05, z0 + .13), (0, z0 + .13)], at(1.14 * math.cos(t), 1.14 * math.sin(t), .02), 1., .3, n=18) for t in np.arange(4) * TAU / 4 + TAU / 8]
        b.lathe([(.20, z0 + .05), (.20, z0 + .30), (.12, z0 + .30), (.12, z0 + .05)], k=1.4); b.axis((0, 0, z0 + .30), (0, 0, z1 - .2)); b.slab([circ(ro), circ(ri)], z1 - .16, z1 + .16, hatch=None, k=1.7, rule=.075); [b.path(np.column_stack([circ(r), np.full(160, z1 + .163)]), .5, 0, True) for r in np.linspace(ri, ro, 5)[1:-1]]
        b.axis((0, 0, z1), (0, 0, z2 - .2)); b.slab(mark('four1', q, which=(4, 5, 7)), z2 - .20, z2 + .14, k=2., wd=.8, hatch=(.045, .36, 0), shade=.26, rule=.07, kr=.42)
    put(s, draw)
def fury(s):   # the eyepatch: the leather, what it's padded with, and the strap it hangs on
    view(s); P = mark('fury8', .098, np.array(MK['fury8'][0]).mean(0)); zf = lambda x, y: .16 * (1 - (x / 1.35) ** 2 - (y / 1.35) ** 2); Zs = (-3.9, -.65, 2.35)
    def draw(b):
        a = np.linspace(0, TAU, 170); T = at(0, .10, Zs[0], rx=-24, rz=-5); rx, rz = 1.34, 1.42; Q = lambda e, o=0.: T(np.stack([(rx + o) * np.sin(a), 0 * a + e, (rz + o) * np.cos(a) - rz], 1)); G = np.array([Q(e) for e in (-.15, .15)]); b.mesh(G, .16); [b.path(g, 1.7, 0, False, None, .7) for g in G]; [b.path(Q(e, .003), .9, 0, False, (6, 5)) for e in (-.105, .105)]; b.line(G[0][::3], G[1][::3], .34)
        for t0 in (-44,): t = R(t0); U = lambda p, t=t, t0=t0: T(at(rx * math.sin(t), 0, rz * math.cos(t) - rz, ry=t0 * .95)(p)); b.slab([np.array([(-.22, -.24), (.22, -.24), (.22, .24), (-.22, .24)]), np.array([(-.13, -.16), (.13, -.16), (.13, .16), (-.13, .16)])], .02, .11, U, hatch=None, k=1.8, wd=.6); b.slab([np.array([(-.03, -.16), (.03, -.16), (.03, .16), (-.03, .16)])], .03, .12, U, hatch=None, k=1.5)
        b.axis((0, .1, Zs[0] + .12), (0, .1, Zs[1] - .1)); F = b.shell(grow(P, -.05), lambda x, y: zf(x, y) + Zs[1], .22, k=1.6, g=0, shade=.18); I = grow(P, -.19)[0]; c = [(x + (.07 if j % 2 else 0), y) for j, y in enumerate(np.arange(-1.2, 1.2, .122)) for x in np.arange(-1.3, 1.3, .14)]; [b.path(F(np.array(p) + circ(.037, 14), .004), .8, 0, True) for p in c if cv2.pointPolygonTest(I.astype(np.float32), (float(p[0]), float(p[1])), False) > 0]
        b.axis((0, .05, Zs[1] + .42), (0, 0, Zs[2] + .2)); F = b.shell(P, lambda x, y: zf(x, y) + Zs[2], .12, k=2., wd=.8, g=.050, kg=.36, grid='x', shade=.24); b.path(F(dense(grow(P, -.085)[0], .03), .006), 1.5, 1, True, (7, 6)); b.path(F(dense(grow(P, -.15)[0], .03), .006), .9, 0, True)
    put(s, draw)
def ring3(b, T, r=1., k=1., t=.125, w=.30):   # one of the ten: a heavy band, ridged, rounded over at its edges
    b.lathe([(r, -w / 2 + .05), (r, w / 2 - .05), (r - .05, w / 2), (r - t, w / 2), (r - t, -w / 2), (r - .05, -w / 2), (r, -w / 2 + .05)], T, 1.35 * k, .4, rings=[(r + .001, z) for z in np.linspace(-w / 2 + .09, w / 2 - .09, 3)], kr=.45 * k, longs=30, kl=.24 * k, rims=(2, 3), n=72)
def shang(s):   # five for one arm, five for the other, each on a line of its own with what drives them running dead through the middle; the nearest of each is opened up
    view(s); off = ((-1.0, 1.38, .3), (1.25, -1.38, -.5)); L = 1.85
    def draw(b, lines=True):
        for x, y, z0 in off:
            for i in range(1, 5): ring3(b, at(x, y, z0 - i * L + .1), 1.0, .95, w=.34)
            z = z0 + .75; g = .16
            for i in range(6): t0, t1 = i * 60 + 8, i * 60 + 52; m = R(i * 60 + 30); P = np.vstack([circ(1.0, 20, a0=t0, a1=t1), circ(.875, 20, a0=t1, a1=t0)]) + np.array((math.cos(m), math.sin(m))) * g; b.slab([P + (x, y)], z - .19, z + .19, k=1.6, hatch=(.04, .4, i * 60), rule=.05, kr=.4, shade=.2)
            b.lathe([(.82, z - .11), (.82, z + .11), (.74, z + .11), (.74, z - .11), (.82, z - .11)], at(x, y), 2., .7, rings=[(.78, z + .112)], kr=1.4, longs=40, kl=.5, shade=.6)
    b = put(s, draw); c = Bench(s); c.D = b.D
    for x, y, z0 in off:
        for e in (-.024, -.012, 0, .012, .024): c.line([(x, y + e, z0 - 4 * L - .7)], [(x, y + e, z0 + 2.2)], 1.9, 0)
    c.done(0, 0)
def avengers(s):   # the badge: its ring, the A out in front, and the plate it was all bolted to
    view(s); q = .0445; P = mark('avengers1', q, (32, 32)); z0, z1, z2 = -3.5, -.45, 2.45; ro = max(np.linalg.norm(P[1], axis=1).max(), np.linalg.norm(P[2], axis=1).max())
    def draw(b):
        b.lathe([(0, z0), (ro, z0), (ro, z0 + .10), (0, z0 + .10)], rings=[(r, z0 + .102) for r in (.36, .40, .74, .78)], kr=.9, rims=(1, 2)); [b.line([(.40 * math.cos(t), .40 * math.sin(t), z0 + .102)], [(.74 * math.cos(t), .74 * math.sin(t), z0 + .102)], .7) for t in np.arange(12) * TAU / 12]
        for i in range(8): t = i * TAU / 8 + .2; b.lathe([(.06, z0 + .10), (.06, z0 + .17), (.0, z0 + .17)], at(.95 * math.cos(t), .95 * math.sin(t)), 1., .3, n=18)
        b.axis((0, 0, z0 + .10), (0, 0, z2 - .2)); [b.slab([P[i]], z1 - .15, z1 + .15, k=1.7, hatch=(.045, .34, 0), rule=.07, shade=.15) for i in (1, 2)]
        b.slab([P[3]], z2 - .17, z2 + .17, k=2., wd=.8, hatch=(.045, .38, 0), rule=.07, kr=.42, shade=.26); b.slab([P[0]], z2 - .17, z2 + .17, k=1.8, wd=.6, hatch=(.045, .40, 0), rule=.07, shade=.26)
    put(s, draw)
def star3(b, T, r=.6, h=.16, k=1.7, t=.06, hatch=.05):   # a star with a ridge down every point
    S = star(r); V = np.vstack([np.column_stack([S, np.zeros(10)]), [(0, 0, h)], np.column_stack([S, np.full(10, -t)]), [(0, 0, -t)]]); V = T(V)
    for i in range(10): j = (i + 1) % 10; b.face([V[[i, j, 10]]], .28); b.face([V[[i, j, 11 + j, 11 + i]]], .2); b.face([V[[11 + i, 11 + j, 21]]], .2); f = np.arange(1, int(r / hatch)) * hatch / r; b.line(V[i] + (V[10] - V[i]) * f[:, None], V[j] + (V[10] - V[j]) * f[:, None], .55 if i % 2 else .22)
    b.path(V[:10], k, 0, True, None, .7); b.path(V[11:21], k * .6, 0, True); b.line(V[:10], np.repeat(V[10:11], 10, 0), k * .7, 0, None, .3); b.line(V[:10:2], V[11:21:2], k * .8)
def cap(s):   # the shield, a band at a time: each one curved, each a size down from the last, the star off the front of it
    view(s); zf = lambda r: .50 * (1 - (r / 1.5) ** 2); B3 = ((1.5, 1.235, -4.7), (1.225, .89, -2.2), (.88, .605, -.15), (.595, 0, 1.5))
    def draw(b):
        for i, (r1, r0, z) in enumerate(B3):
            r = np.linspace(r1, r0, 7 if r0 else 9); D = [(q, zf(q) + z) for q in r] + ([(q, zf(q) + z - .08) for q in r[::-1]]) + [(r1, zf(r1) + z)]; n = len(r)
            b.lathe(D, k=1.8, wd=.6, rings=[(q, zf(q) + z + .003) for q in np.arange(r0 + .03, r1 - .01, .034)], kr=.36, rims=(0, n - 1) if r0 else (0,), n=110, shade=.22 if i % 2 == 0 else .10)
        b.axis((0, 0, B3[0][2] + .3), (0, 0, B3[3][2])); star3(b, at(0, 0, 3.2), .62, .15); b.axis((0, 0, B3[3][2] + .52), (0, 0, 3.15))
    put(s, draw, box=(600, 30, 1144, 370))
def thor(s):   # the hammer, lying along the line: the ends off the block, what's burning inside it, the grip out of the bottom
    view(s); Y0 = .75; h = .74; D = 2.8
    def rect(z, q, w): return [(-w, Y0 - q, z), (-w, Y0 + q, z), (w, Y0 + q, z), (w, Y0 - q, z)]
    F = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
    def draw(b):
        poly3(b, rect(-.92, h, h) + rect(.92, h, h), F, 1.9, .7, .16, .070, .36)
        for q, k in ((h - .10, 1.), (h - .16, .6)): b.path(np.array([(-h - .003, Y0 - q, -.80), (-h - .003, Y0 - q, .80), (-h - .003, Y0 + q, .80), (-h - .003, Y0 + q, -.80)]), k, 0, True); b.path(np.array([(-q, Y0 + h + .003, -.80), (-q, Y0 + h + .003, .80), (q, Y0 + h + .003, .80), (q, Y0 + h + .003, -.80)]), k, 0, True)
        for g in (-1, 1):
            z = g * D; poly3(b, rect(z, h, h) + rect(z + g * .14, h, h), F, 1.7, .6, .16, .070, .36); poly3(b, rect(z + g * .14, h, h) + rect(z + g * .50, h * .64, h * .64), F, 1.9, .7, .20, .070, .42); [b.path(np.array(rect(z + g * .503, q, q)), k, 0, True) for q, k in ((h * .54, .9), (h * .44, .5), (h * .20, .9))]
            for q in np.linspace(h - .12, .07, 9): b.path(np.array(rect(g * .923, q, q)), 3.6 - q * 4.4, 0, True, None, .6)   # the inside of the block, still hot
            b.axis((0, Y0, g * .94), (0, Y0, g * (D - .03)))
        y0 = Y0 - h; q = .25; poly3(b, [(a * q, y, c * q) for y in (y0 - .30, y0 - .14) for a, c in ((-1, -1), (-1, 1), (1, 1), (1, -1))], F, 1.5, .5, .16, .05, .3); b.axis((0, y0, 0), (0, y0 - .14, 0)); b.axis((0, y0 - .30, 0), (0, y0 - .46, 0))
        y = np.linspace(y0 - .46, y0 - 1.42, 60); b.tube(np.stack([0 * y, y, 0 * y], 1), .16 + .014 * np.sin((y + .16) * 40) ** 2, 1.6, 22, .5, 0, twist=8., kt=.95, shade=.16); b.axis((0, y0 - 1.42, 0), (0, y0 - 1.56, 0))
        b.lathe([(.0, .0), (.20, .0), (.23, .05), (.23, .16), (.17, .22), (0, .22)], at(0, y0 - 1.56, 0, rx=90), 1.6, .5, rings=[(.231, .10)], kr=.8, n=48, shade=.18)
    put(s, draw)
def carol(s):   # the star off her chest, point by point round what's lit in the middle, and the two bands that came after it
    view(s); n = [np.array((math.cos(R(67.5 + i * 45)), math.sin(R(67.5 + i * 45)))) * .56 for i in range(8)]; Zz = (-4.75, -2.5); z3 = 1.35
    def draw(b):
        for z in Zz:
            b.lathe([(.92, z - .46), (1.0, z - .38), (1.0, z - .22), (.93, z - .17), (.93, z + .17), (1.0, z + .22), (1.0, z + .38), (.92, z + .46), (.80, z + .46), (.80, z - .46), (.92, z - .46)], k=1.6, wd=.5, rims=(1, 2, 5, 6, 7, 8), n=96, shade=.16); a = np.linspace(0, TAU, 25); c = np.stack([.932 * np.cos(a), .932 * np.sin(a)], 1); [b.line(np.column_stack([c[:-1], np.full(24, z - u)]), np.column_stack([c[1:], np.full(24, z + u)]), .9) for u in (.17, -.17)]
        b.axis((0, 0, Zz[0]), (0, 0, z3 - .1)); g = .13; T = at(0, 0, z3, ry=24)
        for i in range(8):
            a = 90 + i * 45; u = np.array((math.cos(R(a)), math.sin(R(a)))); L = 1.46 if i % 2 == 0 else .98; V = T(np.array([(*(u * .16), .16), (*n[(i - 1) % 8], .03), (*(u * L), .02), (*n[i], .03), (*(u * .16), -.08), (*n[(i - 1) % 8], -.08), (*(u * L), -.05), (*n[i], -.08)]) + (*(u * g), 0))
            for f, h in (((0, 1, 2), .10), ((0, 2, 3), .34), ((4, 5, 6), .1), ((4, 6, 7), .1), ((0, 1, 5, 4), .12), ((1, 2, 6, 5), .14), ((2, 3, 7, 6), .14), ((3, 0, 4, 7), .12)): b.face([V[list(f)]], h)
            b.path(V[[0, 1, 2, 3]], 1.9, 0, True, None, .6); b.path(V[[4, 5, 6, 7]], .7, 0, True); b.line(V[[0]], V[[2]], 1.3, 0, None, .3); b.line(V[:4], V[4:], .8); t = np.linspace(.06, .94, 13)[:, None]; b.line(V[0] + (V[2] - V[0]) * t, V[3] + (V[2] - V[3]) * t, .50)
        b.lathe([(0, .16), (.09, .12), (.14, .0), (.09, -.12), (0, -.16)], T, 2.2, .8, longs=12, kl=1.2, n=48, shade=1.2, pale=.3)
    put(s, draw)
def spiderman(s):   # the spider off his chest: its body, its legs, and the plate they came out of
    view(s); q = .050; P = mark('spider0', q, (32, 32)); z0 = -5.0; z1 = -.05
    def draw(b):
        disc(b, 1.70, z0 - .10, z0 + .10, (1.62,), .6); [b.slab([p], z0 + .02, z0 + .102, k=1.5, wd=.5, hatch=(.045, .55, 0), rule=0, shade=.3) for p in grow(P, .04)]
        b.axis((0, 0, z0 + .1), (0, 0, 3.1)); [b.slab([P[k]], z1 - .13, z1 + .13, k=1.9, wd=.7, hatch=(.045, .40, 0), rule=.08, shade=.24) for k in (0, 1, 3, 4)]
        for y in (.20, -.04): b.axis((P[0][:, 0].max() - .3, y, z1), (P[1][:, 0].min() + .3, y, z1), .9, (5, 4))
        b.slab([P[2]], 3.1, 3.46, k=2., wd=.8, hatch=(.045, .36, 0), rule=.07, shade=.26); ink(b, grow([P[2]], -.09), 3.463, .8)
    put(s, draw)
def bucky(s):   # both of theirs in one: the ring off the back, the wings a feather at a time, and the red star that was on the arm
    view(s); q = .0535; P = mark('redstar1', q, (32, 32)); z0, z1, z2 = -3.6, -.35, 2.6; ro = np.linalg.norm(P[0], axis=1).mean()
    def draw(b):
        b.slab([circ(ro), circ(ro * .90)], z0 - .12, z0 + .12, hatch=None, k=1.7, rule=.08); b.path(np.column_stack([circ(ro * .95), np.full(160, z0 + .123)]), .6, 0, True); b.axis((0, 0, z0), (0, 0, z2 - .1))
        for i in range(1, 10): c = P[i].mean(0); u = c / (np.linalg.norm(c) + 1e-9); b.slab([P[i] + (u * .13 if i != 2 else 0)], z1 - .09, z1 + (.09 if i != 2 else .13), k=1.6, wd=.5, hatch=(.045, .5, -24 * np.sign(c[0]) if 3 <= i <= 8 else 0), rule=.09, shade=.20)
        star3(b, at(0, 0, z2), .74, .20, 1.9)
    put(s, draw)
def loki(s):   # his, off the front of theirs: the horns, the glass, and the frame it all hung in
    view(s); P = mark('loki0', .056, (32, 30.5)); Q = mark('tva0', .050, (32, 32)); z0, z1, z2 = -3.6, -.5, 2.3
    def draw(b):
        b.slab([Q[0], Q[1]], z0 - .14, z0 + .14, k=1.8, hatch=None, rule=.12); E = dense(Q[0] * .925, .05); b.path(np.column_stack([E, np.full(len(E), z0 + .143)]), .6, 0, True); b.axis((0, 0, z0), (0, 0, z1 - .4)); b.axis((0, 0, z1 + .4), (0, 0, z2 - .1)); T = at(0, 0, z1, rx=-90); h = .88; r = .62
        for y in (h, -h - .12): b.lathe([(0, y), (.72, y), (.72, y + .12), (0, y + .12)], T, 1.8, .6, n=72, shade=.2, longs=40, kl=.4)
        b.lathe([(r, h), (.05, .03), (.05, -.03), (r, -h)], T, 1.7, .6, n=72, rims=(0, 3), rings=[(r * u + .05 * (1 - u), h * u) for u in np.linspace(.12, .9, 7)], kr=.35, shade=.10)
        for x in (-.012, 0, .012): b.line([T([(x, 0, .5)])[0]], [T([(x, 0, -.40)])[0]], 1.5)
        b.slab([P[2]], z2 - .13, z2 + .13, k=2., wd=.8, hatch=(.045, .38, 0), rule=.07, kr=.36, shade=.26); b.slab([P[1]], z2 + .0, z2 + .20, k=1.6, wd=.5, hatch=(.045, .40, 0), rule=.07, shade=.3); [b.slab([P[i]], z2 - .08, z2 + .10, k=1.3, wd=.4, hatch=None, rule=.07) for i in (3, 4)]
    put(s, draw)
def daredevil(s):   # the two letters, one off the other, each with its face lifted
    view(s); q = .060; A, B4 = mark('dd0', q, (27.5, 33)), mark('dd1', q, (39, 33))
    def draw(b):
        for P, z, dy in ((B4, -2.5, -.12), (A, .75, .12)):
            P = [p + (0, dy) for p in P]; b.slab(P, z - .20, z + .20, k=1.8, wd=.6, hatch=None, rule=.075, kr=.36, shade=.18); ink(b, grow(P, -.07), z + .202, .8); I = grow(P, -.03); b.slab(I, z + 1.18, z + 1.26, k=2., wd=.7, hatch=(.045, .38, 0), rule=0, shade=.26); O = max(I, key=lambda p: abs(area(p)))
            for v in ((-1, 1), (-1, -1), (1, 0)): p = O[np.argmax(O @ np.array(v, float))]; b.axis((*p, z + .20), (*p, z + 1.18), .9, (5, 5))
    put(s, draw)
def tbolts(s):   # the mark they were given: six arms off one hub, and the bolt that held it all
    view(s); p = cv2.approxPolyDP(mark('bolt0', .050)[0].astype(np.float32), .035, True)[:, 0].astype(float); a = np.degrees(np.arctan2(p[:, 1], p[:, 0])); d = np.linalg.norm(p, axis=1); far = d > d.max() * .75
    def draw(b):
        for t in range(30, 390, 60):
            i = [j for j in range(len(p)) if abs((a[j] - t + 180) % 360 - 180) < (22 if far[j] else 45)]; i.sort(key=lambda j: (a[j] - t + 180) % 360); u = np.array((math.cos(R(t)), math.sin(R(t)))); b.slab([p[i] + u * .20], -.18, .18, k=2., wd=.8, hatch=(.045, .38, t - 90), rule=.08, kr=.36, shade=.24)
        b.slab([circ(.40, 6), circ(.17, 40)], -.30, .30, k=1.8, wd=.6, hatch=None, rule=.09, shade=.22)
        z = 2.7; b.slab([circ(.40, 6)], z, z + .26, k=2., wd=.7, hatch=(.05, .3, 0), rule=.09, shade=.24); b.lathe([(.15, z - 1.3), (.15, z)], k=1.6, wd=.5, rings=[(.151, v) for v in np.arange(z - 1.27, z, .07)], kr=1., n=40, rims=(0,)); b.lathe([(0, z - 1.3), (.15, z - 1.3)], k=1.4, n=40, rims=(1,)); b.axis((0, 0, .3), (0, 0, z - 1.3))
        z = -3.0; b.slab([circ(.40, 6), circ(.16, 40)], z - .14, z + .14, k=1.8, wd=.6, hatch=None, rule=.09, shade=.24); b.axis((0, 0, z), (0, 0, -.3))
    put(s, draw)
def moon(s):   # what he wears on his chest and throws: the blades, the moon behind them, the ring round it
    view(s); q = .050; P = mark('moon0', q, (32, 32)); z0, z1, z2 = -3.6, -.4, 2.3; ro, ri = [np.linalg.norm(P[i], axis=1).mean() for i in (0, 1)]; C2 = [P[2]]; U, L = cut(C2, -9, 9, .0, 9), cut(C2, -9, 9, -9, .0); r = np.random.default_rng(4)
    K = [((-.42, .30), .30), ((.34, .48), .20), ((.30, -.28), .34), ((-.36, -.50), .20), ((-.02, .02), .12), ((.74, .08), .13), ((-.82, -.10), .13), ((.02, .82), .11), ((.10, -.84), .13), ((.66, -.62), .10)]
    def draw(b):
        b.slab([circ(ro), circ(ri)], z0 - .13, z0 + .13, k=1.7, hatch=None, rule=.08); b.axis((0, 0, z0), (0, 0, z2)); R0 = ri * .97; D = [(0, z1 - .06), (R0, z1 - .06), (R0, z1 + .02)] + [(R0 * math.cos(t), z1 + .02 + .24 * math.sin(t)) for t in np.linspace(.1, math.pi / 2, 8)]; b.lathe(D, k=1.6, wd=.5, rims=(1, 2), n=100, shade=.18); zz = lambda x, y: z1 + .025 + .24 * np.sqrt(np.maximum(0, 1 - (x * x + y * y) / R0 ** 2))
        for c, w in K:
            for e, k in ((1., 1.3), (.80, .6), (.55, .35)): t = circ(w * e, 60, c); b.path(np.column_stack([t, zz(*t.T)]), k, 0, True)
        for y in np.arange(-R0, R0, .060): w = math.sqrt(max(0, R0 ** 2 - y * y)); x = np.linspace(-w, w, 160); o = np.all([(x - c[0]) ** 2 + (y - c[1]) ** 2 > e * e for c, e in K], 0); b.path(np.stack([x, 0 * x + y, zz(x, y)], 1), np.where(o, .30, 0))
        for Q, o in ((C2, 0),): b.slab([p + (-.02, o) for p in Q], z2 - .12, z2 + .12, k=2., wd=.8, hatch=(.045, .38, 0), rule=.07, kr=.42, shade=.28); [b.path(np.column_stack([g + (-.02, o), np.full(len(g), z2 + .123)]), .9, 0, True) for g in grow(Q, -.085)]
    put(s, draw, eps=.05)
def defenders(s):   # one mark, four of them: cut clean down the middle and across
    view(s); P = mark('defenders0', .050, (32.2, 32), (0, 3)); A = np.vstack(P); x0, x1, y0, y1 = *(A[:, 0].min(), A[:, 0].max()), *(A[:, 1].min() + .10, A[:, 1].max()); w, h = x1 - x0, y1 - y0; D = lambda e: np.vstack([[(x0 + e, y1 - e), (x0 + e, y0 + e)], np.array([(x1 - e - (.62 - e * .4) * (1 - math.cos(t)) if False else x1 - .62 + (.62 - e) * math.cos(t), (y0 + .62 if t < 0 else y1 - .62) + (.62 - e) * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 60)])]); hx0, hy1, hx1, hy0 = mark('defenders0', .050, (32.2, 32), (3,))[0].min(0)[0], mark('defenders0', .050, (32.2, 32), (3,))[0].max(0)[1], *(np.array(((0, 0), (0, 0)))[0]); hh = mark('defenders0', .050, (32.2, 32), (3,))[0]; hx1, hy0 = hh[:, 0].max(), hh[:, 1].min(); hole = np.vstack([[(hx0, hy1), (hx0, hy0)], [(hx1 - .30 + .30 * math.cos(t), (hy0 + .42 if t < 0 else hy1 - .42) + .42 * math.sin(t)) for t in np.linspace(-math.pi / 2, math.pi / 2, 40)]]); P = [D(0), hole]; xm, ym = -.02, (y0 + y1) / 2
    def draw(b):
        b.slab(P, -2.15, -1.95, k=1.7, wd=.6, hatch=None, rule=.09, shade=.12); ink(b, grow(P, -.07), -1.947, .7)
        for (a0, a1, b0, b1), o in (((-9, xm, ym, 9), (-1, 1)), ((xm, 9, ym, 9), (1, 1)), ((-9, xm, -9, ym), (-1, -1)), ((xm, 9, -9, ym), (1, -1))):
            Q = [p + np.array(o) * (.17, .15) for p in cut(P, a0, a1, b0, b1)]; b.slab(Q, 1.0, 1.55, k=2., wd=.8, hatch=(.045, .38, 0), rule=.08, kr=.38, shade=.24); c = np.array((o[0] * (.40 if o[0] < 0 else .48), o[1] * 1.02)) + (xm, ym); b.axis((*c, 1.0), (*c, -1.95), .8, (6, 6))
    put(s, draw)
def watcher(s):   # nobody they could ever get on a bench, so it's his likeness, in slices: all of him in one piece, the light behind him, the stars behind that
    import head; view(s); z0, z1, z2 = -4.6, -1.45, 2.3; r = np.random.default_rng(12)
    def draw(b):
        disc(b, 1.42, z0 - .04, z0 + .04, shade=.10); ink(b, [circ(1.34)], z0 + .043, .5); st = [v for v in r.uniform(-1.3, 1.3, (170, 2)) if np.hypot(*v) < 1.26][:90]
        for v in st: w = r.choice((.012, .018, .03), p=(.5, .35, .15)); [b.line([(v[0] - w * c, v[1] - w * e, z0 + .045)], [(v[0] + w * c, v[1] + w * e, z0 + .045)], 2.4, 1) for c, e in ((1, 0), (0, 1))]
        b.axis((0, 0, z0), (0, 0, z2)); b.slab([circ(1.42), circ(1.30)], z1 - .07, z1 + .07, k=1.8, wd=.6, hatch=None, rule=.08, shade=.2); head.bust(b, z2)
    head.glow(put(s, draw, eps=.03))
def ironman(s):   # what he keeps in his chest: the case, the coils, the core
    view(s); Z0, Z1, Z2 = -4.0, -.45, 2.75; P = lambda q, t, z: np.stack([q * np.cos(t), q * np.sin(t), np.full(np.shape(t), z)], -1)
    def draw(b):
        disc(b, 1.34, Z0 - .12, Z0 + .10, (1.26, 1.06, 1.02, .36, .32), .8); t = np.arange(10) * TAU / 10; b.line(P(.36, t, Z0 + .103), P(1.02, t, Z0 + .103), .9); [b.lathe([(.05, Z0 + .10), (.05, Z0 + .16), (0, Z0 + .16)], at(1.16 * math.cos(u), 1.16 * math.sin(u)), 1., .3, n=18) for u in t + TAU / 20]
        b.axis((0, 0, Z0 + .1), (0, 0, Z2)); b.lathe([(1.10, Z1 - .10), (1.10, Z1 + .10), (.82, Z1 + .10), (.82, Z1 - .10), (1.10, Z1 - .10)], k=1.1, shade=.10)
        for i in range(10):   # the coils, wound round their ring
            a0, a1 = i * 36 + 5, i * 36 + 31; b.slab([np.vstack([circ(1.24, 16, a0=a0, a1=a1), circ(.70, 16, a0=a1, a1=a0)])], Z1 - .22, Z1 + .22, k=1.9, wd=.6, hatch=None, rule=0, shade=.22); u = np.radians(np.linspace(a0, a1, 14)); b.line(P(.70, u, Z1 + .223), P(1.24, u, Z1 + .223), .8); b.line(P(1.243, u, Z1 - .22), P(1.243, u, Z1 + .22), .8); b.line(P(.697, u, Z1 - .22), P(.697, u, Z1 + .22), .5)
        disc(b, .98, Z2 - .12, Z2 + .06, (.92, .86), .9, 2.); T = lambda q: np.array([(q * math.cos(R(a)), q * math.sin(R(a))) for a in (-90, 30, 150)]); b.slab([T(.82), T(.62)], Z2 + .06, Z2 + .16, k=2., wd=.7, hatch=None, rule=0, shade=.3); b.slab([T(.44)], Z2 + .06, Z2 + .20, k=1.8, wd=.6, hatch=(.03, 1.1, 0), rule=0, shade=.6, pale=.12)
    put(s, draw)
def strange(s):   # the window in the roof of his house: the bars, the panes, the frame
    view(s); q = .052; B4, G = mark('agamotto2', q), mark('agamotto1', q)
    def draw(b):
        b.slab([circ(1.62), circ(1.47)], -4.15, -3.75, k=1.8, wd=.6, hatch=None, rule=.08, shade=.18); ink(b, [circ(1.54)], -3.747, .7); b.lathe([(1.47, -3.90), (0, -3.90)], k=.8, rims=(0,), shade=.05); [b.line([(x, -math.sqrt(1.44 ** 2 - x * x), -3.898)], [(x, math.sqrt(1.44 ** 2 - x * x), -3.898)], .22) for x in np.arange(-1.4, 1.41, .10)]
        b.axis((0, 0, -3.8), (0, 0, 3.2)); [b.slab(p, -.45, -.36, k=1.5, wd=.4, hatch=None, rule=.12, shade=.2) for p in parts(G)]; b.slab([circ(1.62), circ(1.55)], -.47, -.34, k=1.5, wd=.4, hatch=None, rule=.12, shade=.2); [b.slab(p, 3.2, 3.5, k=2., wd=.8, hatch=(.045, .38, 0), rule=.08, shade=.26) for p in parts(B4)]
    put(s, draw)
def foxmen(s):   # what's on the door of that room, and the door: the two bars of the X, the ring, the works
    view(s); q = .054; P = mark('xmen0', q); ro, ri = [np.linalg.norm(p, axis=1).mean() for p in P[:2]]; z0 = -3.9
    def draw(b):
        g = np.vstack([np.vstack([circ(1.50, 5, a0=i * 15 - 3.6, a1=i * 15 + 3.6), circ(1.36, 5, a0=i * 15 + 5, a1=i * 15 + 10)]) for i in range(24)]); b.slab([g], z0 - .16, z0 + .16, k=1.7, wd=.5, hatch=None, rule=.05, shade=.14); ink(b, [circ(1.26), circ(1.20), circ(.40), circ(.34)], z0 + .163, .8)
        for i in range(8): u = np.array((math.cos(i * TAU / 8 + .2), math.sin(i * TAU / 8 + .2))); v = np.array((-u[1], u[0])); b.slab([np.array([u * .46 - v * .05, u * 1.12 - v * .05, u * 1.12 + v * .05, u * .46 + v * .05])], z0 + .16, z0 + .24, k=1.3, wd=.3, hatch=None, rule=0, shade=.2)
        disc(b, .28, z0 + .16, z0 + .34, (.18, .12), .9, 1.5); b.axis((0, 0, z0 + .3), (0, 0, 2.3)); b.slab([circ(ro), circ(ri)], -1.05, -.73, k=1.8, wd=.6, hatch=None, rule=.075, shade=.18); ink(b, [circ((ro + ri) / 2)], -.727, .6)
        for p, z in ((P[2], 1.62), (P[3], 2.06)): b.slab([p], z - .15, z + .15, k=2., wd=.8, hatch=(.045, .38, 45 if p is P[2] else -45), rule=.08, shade=.26)
    put(s, draw)
def werewolf(s):   # what he turns into, the stone that turned him, and the moon, clawed through
    view(s); q = .056; A = parts(mark('bloodstone0', q, (32, 30)), 300, 160); z0 = -3.4; r = np.random.default_rng(5)
    def draw(b):
        m = [circ(1.44)]; n = lambda x, w: np.array([(x + .62, 1.7), (x + .62 + w * .3, 1.7), (x + .10 + w, .2), (x - .52 + w * .4, -1.7), (x - .60, -1.7), (x + .02, .1)]); D = m[0]
        import cv2 as _c; R0 = 300; M = np.zeros((960, 960), np.uint8); _c.fillPoly(M, [np.round(D * R0 + 480).astype(np.int32)], 255)
        for x in (-.72, -.24, .24, .72): t = np.linspace(-1.5, 1.5, 40); c = x + .52 * t / 1.5; w = .058 * np.clip(1.15 - (t / 1.5) ** 2, .15, 1) + r.normal(0, .007, 40); _c.fillPoly(M, [np.round(np.vstack([np.stack([c - w, t], 1), np.stack([c + w, t], 1)[::-1]]) * R0 + 480).astype(np.int32)], 0)
        for c in _c.findContours(M, _c.RETR_EXTERNAL, _c.CHAIN_APPROX_NONE)[0]:
            if _c.contourArea(c) > 900: b.slab([(_c.approxPolyDP(c, 1.6, True)[:, 0] - 480) / R0], z0 - .10, z0 + .10, k=1.6, wd=.5, hatch=(.045, .30, 0), rule=.09, shade=.16)
        b.axis((0, 0, z0), (0, 0, 2.0)); g = np.array([(-.30, .62), (.24, .66), (.46, .22), (.38, -.36), (.02, -.72), (-.36, -.42), (-.46, .12)]); f = g * .52 + (.02, .03); z1 = -.55; V = np.vstack([np.column_stack([g, np.full(7, z1)]), np.column_stack([f, np.full(7, z1 + .30)]), np.column_stack([f, np.full(7, z1 - .30)])]); N = 7
        for i in range(N): j = (i + 1) % N; [b.face([V[[i, j, k + j]]], h, pale=.12) or b.face([V[[i, k + j, k + i]]], h * .7, pale=.12) for k, h in ((7, .8), (14, .3))]; [b.line(V[[i]], V[[k + i]], 1.6, 0, None, .4) for k in (7, 14)]; b.line(V[[i]], V[[7 + j]], .8); w = np.linspace(.1, .9, 7)[:, None]; b.line(V[i] + (V[7 + i] - V[i]) * w, V[j] + (V[7 + j] - V[j]) * w, .5)
        for o in (0, 7, 14): b.path(V[o:o + 7], 2., 0, True, None, .6)
        b.face([V[7:14]], .9, pale=.15); [b.path(np.column_stack([f * k, np.full(7, z1 + .303)]), .7, 0, True) for k in (.75, .5, .25)]
        for p in A: b.slab(p, 2.1, 2.2, k=.9, wd=.1, hatch=(.024, .60, 0), rule=0, back=.0, shade=.34)
        [b.slab(p, 2.24, 2.28, k=1., wd=0, hatch=(.024, .8, 0), rule=0, back=0, shade=.5, pale=.3) for p in parts(mark('bloodstone1', q, (32, 30)), 300, 40)]
    put(s, draw, eps=.02)
def widow(s):   # her buckle and what's under her sleeve: the hourglass, the ring it sat in, a wrist of charges
    view(s); q = .054; P = mark('hourglass0', q); ro, ri = [np.linalg.norm(p, axis=1).mean() for p in P[:2]]; z0 = -4.0
    def draw(b):
        b.lathe([(1.10, z0 - .62), (1.16, z0 - .56), (1.16, z0 + .56), (1.10, z0 + .62), (1.0, z0 + .62), (1.0, z0 - .62), (1.10, z0 - .62)], k=1.6, wd=.5, rings=[(1.162, z0 + v) for v in (-.47, .47)], kr=.8, rims=(1, 2, 4), n=96, shade=.16)
        for i in range(16): t = i * TAU / 16 + .1; b.lathe([(0, z0 - .36), (.125, z0 - .36), (.125, z0 + .30), (.085, z0 + .40), (0, z0 + .40)], at(1.27 * math.cos(t), 1.27 * math.sin(t)), 1.3, .3, rings=[(.126, z0 - .22), (.126, z0 + .14)], kr=.7, n=20, rims=(1, 2, 3), shade=.24)
        b.axis((0, 0, z0), (0, 0, 1.9)); b.slab([circ(ro), circ(ri)], -.75, -.45, k=1.8, wd=.6, hatch=None, rule=.075, shade=.18); ink(b, [circ((ro + ri) / 2)], -.447, .6)
        h = P[2]; b.slab([h], 2.0, 2.3, k=2., wd=.8, hatch=(.032, .8, 0), rule=.06, kr=.5, shade=.5, pale=.05); ink(b, grow([h], -.10), 2.303, 1.)
    put(s, draw)
def hawkeye(s):   # one of the clever ones, along its own line: the blades, what it's carrying, the shaft, the feathers
    view(s); vane = [(.20, 1.10), (.98, .10), (1.10, -.86), (.84, -.58), (.20, -.46)]
    def draw(b):
        z = 2.35; b.lathe([(0, z + 2.05), (.20, z + 1.42), (.24, z + .16), (.42, z + .02), (.42, z - .22), (0, z - .22)], k=1.7, wd=.5, n=48, rims=(1, 3, 4), rings=[(.421, z - .10)], kr=.8, shade=.2)
        for i in range(4):   # four blades round a spike
            T = at(0, 0, z, rz=i * 90 + 45); V = [(.20, .16), (1.12, -.20), (.92, .34), (.20, 1.62)]; F = lambda e: T(np.array([(x, e, y) for x, y in V])); a, c = F(-.045), F(.045); b.face([a], .26); b.face([c], .26); b.path(a, 1.9, 0, True, None, .6); b.path(c, 1.9, 0, True, None, .6); [b.face([np.array((a[j], a[(j + 1) % 4], c[(j + 1) % 4], c[j]))], .26) for j in range(4)]; w = np.linspace(.08, .92, 13)[:, None]; [b.line(g[0] + (g[3] - g[0]) * w, g[1] + (np.where(w < .4, g[1] + (g[2] - g[1]) * w / .4, g[2] + (g[3] - g[2]) * (w - .4) / .6) - g[1]), .5) for g in (a, c)]
        b.axis((0, 0, 2.1), (0, 0, 1.55)); b.lathe([(0, 1.50), (.30, 1.50), (.30, 1.32), (.68, 1.10), (.68, -.25), (.46, -.45), (0, -.45)], k=1.9, wd=.7, rings=[(.682, v) for v in (.92, .84, .02, -.06)], kr=.9, n=80, rims=(1, 2, 3, 4, 5), shade=.2)
        for i in range(8): t = R(i * 45); b.slab([np.array([(-.12, .10), (.12, .10), (.12, .74), (-.12, .74)])], .66, .72, lambda P, t=t: np.stack([P[:, 2] * math.cos(t) - P[:, 0] * math.sin(t), P[:, 2] * math.sin(t) + P[:, 0] * math.cos(t), P[:, 1]], 1), k=1.5, wd=.4, hatch=(.03, .9, 0), rule=0, shade=.5)
        b.axis((0, 0, -.45), (0, 0, -1.0)); b.lathe([(0, -1.0), (.20, -1.0), (.20, -2.75), (0, -2.75)], k=1.7, wd=.5, rings=[(.202, v) for v in np.arange(-2.65, -1.0, .13)], kr=.5, n=48, rims=(1, 2), shade=.2); b.axis((0, 0, -2.75), (0, 0, -3.2))
        z = -4.3; b.lathe([(0, z + 1.1), (.20, z + 1.1), (.20, z - .62), (.27, z - .70), (.27, z - .98), (0, z - .98)], k=1.7, wd=.5, rings=[(.202, z + .98), (.202, z - .52)], kr=.8, n=48, rims=(1, 3, 4), shade=.2)
        for i in range(3):
            T = at(0, 0, z, rz=i * 120 + 30); F = lambda e: T(np.array([(x, e, y) for x, y in vane])); a, c = F(-.02), F(.02); [b.face([g], .24) or b.path(g, 1.9, 0, True, None, .6) for g in (a, c)]
            for w in np.linspace(.05, .95, 20): u = c[0] + (c[4] - c[0]) * w; e = (c[0] + (c[1] - c[0]) * w / .55) if w < .55 else (c[1] + (c[2] - c[1]) * (w - .55) / .45); b.line([u], [e], .55); b.line([u + a[0] - c[0]], [e + a[0] - c[0]], .55)
    put(s, draw, eps=.03, box=(560, 20, 1108, 370))
def hulk(s):   # what they'd want it for: the fist, the ring it's coming through, and what did it to him
    view(s); q = .052; P = [cv2.approxPolyDP(p.astype(np.float32), .022, True)[:, 0].astype(float) for p in mark('gamma2', q)]; Rg = parts(mark('gamma1', q)); z0 = -3.6
    def draw(b):
        disc(b, 1.52, z0 - .12, z0 + .06, (1.44,), .7)
        for i in range(3): a = 90 + i * 120; b.slab([np.vstack([circ(1.30, 30, a0=a - 30, a1=a + 30), circ(.46, 30, a0=a + 30, a1=a - 30)])], z0 + .06, z0 + .20, k=0, hatch=(.030, 1.2, 0), rule=0, shade=.0, ch=2); g = np.column_stack([np.vstack([circ(1.30, 30, a0=a - 30, a1=a + 30), circ(.46, 30, a0=a + 30, a1=a - 30)]), np.full(60, z0 + .203)]); b.path(g, 2.4, 2, True, None, .8)
        b.path(np.column_stack([circ(.26, 60), np.full(60, z0 + .07)]), 2.4, 2, True, None, .8); [b.path(np.column_stack([circ(v, 50), np.full(50, z0 + .07)]), 1.1, 2, True) for v in (.20, .14, .08)]
        b.axis((0, 0, z0 + .1), (0, 0, 2.6)); [b.slab(p, -.85, -.55, k=1.8, wd=.6, hatch=(.05, .26, 0), rule=.08, shade=.16) for p in Rg]
        for i, p in enumerate(P): c = p.mean(0); b.slab([p + (np.sign(c[0]) * .035 if i else 0, (c[1] - .1) * .05)], 2.6, 3.05 if area(p) ** 2 > 1e-4 and i == max(range(len(P)), key=lambda j: abs(area(P[j]))) else 3.18, k=2., wd=.7, hatch=(.040, .42, 0), rule=.08, shade=.26)
    put(s, draw)
    return dict(tint=((1., .055, .035), (.80, 1., .80), GREEN))
def carrier(s):   # the badge every one of them wears: the bird, its feathers, the ring, the plate
    view(s); q = .054; P = [p for p in mark('eagle1', q)]; P.sort(key=lambda p: -abs(area(p))); ring, body = P[:2], P[2]; rest = P[3:]; z0 = -3.6
    def draw(b):
        ro = np.linalg.norm(ring[0], axis=1).mean(); disc(b, ro, z0 - .10, z0 + .10, (ro * .94, ro * .62, ro * .58, .30), .7); [b.line([(ro * .62 * math.cos(t), ro * .62 * math.sin(t), z0 + .103)], [(ro * .94 * math.cos(t), ro * .94 * math.sin(t), z0 + .103)], .5) for t in np.arange(48) * TAU / 48]; [b.lathe([(.05, z0 + .10), (.05, z0 + .16), (0, z0 + .16)], at(.76 * math.cos(u), .76 * math.sin(u)), 1., .3, n=18) for u in np.arange(6) * TAU / 6]
        b.axis((0, 0, z0 + .1), (0, 0, 2.6)); b.slab(ring, -.70, -.42, k=1.8, wd=.6, hatch=None, rule=.075, shade=.18)
        for p in rest: b.slab([p * 1.0 + (np.sign(p.mean(0)[0]) * (abs(p.mean(0)[0]) > .2) * .12, -.05 if abs(p.mean(0)[0]) > .2 else -.13)], 2.6, 2.84, k=1.8, wd=.6, hatch=(.045, .36, 0), rule=.08, shade=.22)
        b.slab([body], 2.67, 3.05, k=2., wd=.8, hatch=(.045, .40, 0), rule=.07, kr=.42, shade=.28)
    put(s, draw)
def antman(s):   # his and hers, whole: the helmets, and what goes round in the belt
    view(s); q = .054; both = lambda k, flip: [p for p in mark('antman' + str(k), q)] + [p * (-1, 1) for p in mark('antman' + str(k), q)]; z0 = -3.9
    join = lambda P: parts([p * 1. for p in P] + [np.array([(-.03, a), (.03, a), (.03, c), (-.03, c)]) for a, c in ()], 220, 60)
    def union(P): A = np.vstack(P); lo, hi = A.min(0) - .05, A.max(0) + .05; m = np.zeros(np.ceil((hi - lo) * 220).astype(int)[::-1] + 1, np.uint8); [cv2.fillPoly(m, [np.round((p - lo) * 220).astype(np.int32)], 255) for p in P]; m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((19, 19), np.uint8)); return [max([cv2.approxPolyDP(c, 1.1, True)[:, 0] / 220 + lo for c in cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0]], key=lambda p: abs(area(p)))]
    dome = lambda x, y: .70 * np.sqrt(np.clip(1 - (x / 1.5) ** 2 - (y / 2.2) ** 2, .02, 1)) - .5
    def helm(b, z, base, plates, lens):
        b.shell(union(both(base, 1)), lambda x, y: dome(x, y) + z, .20, k=1.9, wd=.7, g=.050, kg=.30, shade=.15, step=.055, grid='x')
        for k in plates:
            for p in both(k, 1): F = b.shell([p], lambda x, y: dome(x, y) + z + .10, .10, k=1.6, wd=.5, g=.036, kg=.5, shade=.28, step=.05, grid='x') if abs(area(p)) > .012 else None
        for k in lens: [b.shell([p], lambda x, y: dome(x, y) + z + .09, .06, k=1.9, wd=.6, g=.022, kg=1.1, shade=.7, step=.04, grid='x', pale=.2) for p in both(k, 1)]
    def draw(b):
        b.slab([circ(1.36, 6)], z0 - .12, z0 + .12, k=1.8, wd=.6, hatch=None, rule=.09, shade=.14); ink(b, [circ(1.20, 6)], z0 + .123, .7); disc(b, .92, z0 + .12, z0 + .26, (.84, .78, .40, .34), .9, 1.7)
        for i in range(6): c = np.array((math.cos(i * TAU / 6 + .5), math.sin(i * TAU / 6 + .5))) * .59; b.lathe([(.13, z0 + .26), (.13, z0 + .36), (0, z0 + .36)], at(*c), 1.5, .4, n=24, shade=.4)
        b.lathe([(0, .20), (.16, .13), (.21, 0), (.21, -.1)], at(0, 0, z0 + .30), 1.8, .6, n=36, shade=1.1, pale=.25); b.axis((0, 0, z0 + .4), (0, 0, 2.2)); helm(b, -.72, 5, (6,), ()); helm(b, 2.9, 0, (1, 2, 3), (4,))
    put(s, draw, eps=.02, box=(600, 42, 1108, 370))
def guardians(s):   # the pin off his coat: the flame, its rim, the back of it with the clasp
    view(s); q = .052; P = parts(mark('starlord1', q)); B0 = mark('starlord0', q); P.sort(key=lambda p: -abs(area(p[0]))); z0 = -3.4
    def draw(b):
        b.slab(B0, z0 - .09, z0 + .09, k=1.7, wd=.6, hatch=(.05, .24, 0), rule=.09, shade=.14); ink(b, grow(B0, -.10), z0 + .093, .7); y = .30; b.lathe([(0, -.78), (.09, -.78), (.09, -.58), (0, -.58)], at(0, y, z0 + .22, ry=90), 1.4, .4, n=24, shade=.3); b.lathe([(0, .58), (.09, .58), (.09, .78), (0, .78)], at(0, y, z0 + .22, ry=90), 1.4, .4, n=24, shade=.3); b.tube(np.array([(-.6, y, z0 + .24), (0, y + .03, z0 + .28), (.66, y, z0 + .24)]), .028, 1.8, 10, .4, shade=.4)
        b.axis((0, 0, z0 + .1), (0, 0, 1.9)); b.slab(P[0], -.55, -.27, k=1.9, wd=.7, hatch=None, rule=.07, shade=.2); [b.slab(p, 2.2, 2.48, k=2., wd=.8, hatch=(.045, .42, 0), rule=.07, shade=.28) for p in P[1:]]
    put(s, draw)
def panther(s):   # the mask a plate at a time, what it's worn over, and the necklace it all comes out of
    view(s); q = .050; P = parts(mark('claws1', q, (32, 33)), 260, 60); B0 = mark('claws0', q, (32, 33)); z0 = -4.0; dome = lambda x, y: .46 * np.sqrt(np.clip(1 - (x / 1.55) ** 2 - (y / 2.2) ** 2, .02, 1)) - .4
    def draw(b):
        t = np.radians(np.linspace(128, 412, 120)); rr = 1.12; C = np.stack([rr * np.cos(t), rr * np.sin(t) * 1.0 + .16, np.full(120, z0)], 1); b.tube(C, .055, 1.7, 14, .5, every=5, kr=.7, shade=.2)
        for a in np.linspace(168, 372, 13):
            u = np.array((math.cos(R(a)), math.sin(R(a)))); L = .52 + .20 * math.cos(R(a - 270)); v = np.linspace(0, 1, 16); b.tube(np.column_stack([np.outer(rr + .06 + v * L, u) + (0, .16), z0 + .10 * np.sin(v * 2.4)]), .092 * np.power(1 - v, .7) * (1 + .3 * np.sin(v * 3)) + .004, 1.5, 12, .4, every=3, kr=.5, shade=.28)
        b.axis((0, 0, z0), (0, 0, 2.0)); b.shell(B0, lambda x, y: dome(x, y) - .55, .12, k=1.8, wd=.6, g=.055, kg=.34, shade=.15, step=.06, grid='x'); [b.shell([x + p[0].mean(0) * .05 for x in p], lambda x, y: dome(x, y) + 2.5, .10, k=1.7, wd=.5, g=.036, kg=.55, shade=.28, step=.05, grid='x') for p in P]
    put(s, draw, box=(600, 28, 1150, 370))
def wanda(s):   # his and hers: the stone, opened round what's burning in it, her crown, and the band that holds it on
    view(s); M = mark('mind5', .098, (32, 45.5)); E = mark('mind7', .098, (32, 45.5)); z0 = -3.5; z1 = 2.5
    def draw(b):
        t = np.radians(np.linspace(28, 332, 90)) - math.pi / 2 + math.pi; r = 1.30; O = np.stack([r * np.sin(t), 0 * t, r * np.cos(t)], 1); T = at(0, .10, z0, rx=0)
        G = np.array([T(O + (0, e, 0)) for e in (-.17, .17)]); b.mesh(G, .2); [b.path(g, 1.9, 0, False, None, .7) for g in G]; b.line(G[0][::2], G[1][::2], .5); [b.line(G[0][[k]], G[1][[k]], 1.8, 0, None, .6) for k in (0, -1)]; b.path(T(O * 1.002), .8, 0, False, (8, 5))
        b.axis((0, .1, z0 + .9), (0, .1, z1 - .4)); b.slab(M, -.12, .12, k=2., wd=.8, hatch=(.045, .38, 0), rule=.08, shade=.24); ink(b, grow(M, -.07), .123, .9)
        w, h = .66, 1.12; core = np.array([(0, h, 0), (w, 0, 0), (0, -h, 0), (-w, 0, 0)]) * .46; Tz = at(0, .08, z1); V = Tz(np.vstack([core, [(0, 0, .26), (0, 0, -.26)]]))
        for i in range(4): j = (i + 1) % 4; b.face([V[[i, j, 4]]], 1.1, pale=.35); b.face([V[[i, j, 5]]], .8, pale=.3); b.line(V[[i]], V[[4]], 2.2, 1, None, .5); b.line(V[[i]], V[[j]], 2.2, 1, None, .5)
        for i in range(4):   # the four faces of it, lifted off
            j = (i + 1) % 4; o = np.array([(0, h), (w, 0), (0, -h), (-w, 0)]); n = (o[i] + o[j]) * .20; V = Tz(np.array([(*(o[i] + n), 0), (*(o[j] + n), 0), (*(o[j] * .42 + n), .30), (*(o[i] * .42 + n), .30), (*(o[i] + n), -.10), (*(o[j] + n), -.10), (*(o[j] * .42 + n), .18), (*(o[i] * .42 + n), .18)])); [b.face([V[list(f)]], sh) for f, sh in (((0, 1, 2, 3), .34), ((4, 5, 6, 7), .2), ((0, 1, 5, 4), .2), ((1, 2, 6, 5), .2), ((2, 3, 7, 6), .2), ((3, 0, 4, 7), .2))]; b.path(V[:4], 2., 0, True, None, .7); b.path(V[4:], .8, 0, True); b.line(V[:4], V[4:], .9); u = np.linspace(.12, .88, 8)[:, None]; b.line(V[0] + (V[3] - V[0]) * u, V[1] + (V[2] - V[1]) * u, .55)
    put(s, draw)
def champions(s):   # their C off the front of what they call each other on
    view(s); q = .050; A, I = parts(mark('kamala0', q)), parts(mark('kamala1', q)); z0 = -3.4
    def draw(b):
        b.slab([circ(1.50, 8, a0=22.5, a1=382.5)], z0 - .14, z0 + .14, k=1.8, wd=.6, hatch=None, rule=.09, shade=.14); b.slab([circ(1.30), circ(1.18)], z0 + .14, z0 + .22, k=1.5, wd=.5, hatch=None, rule=.08, shade=.2); [ink(b, [circ(v)], z0 + .143, .55) for v in np.arange(.14, 1.1, .12)]; [b.lathe([(.055, z0 + .14), (.055, z0 + .22), (0, z0 + .22)], at(1.42 * math.cos(u), 1.42 * math.sin(u)), 1.2, .3, n=18) for u in np.arange(8) * TAU / 8]
        b.axis((0, 0, z0 + .2), (0, 0, 2.2))
        for p in A: c = p[0].mean(0); b.slab([x + (0, np.sign(c[1]) * .08) for x in p], -.55, -.19, k=2., wd=.8, hatch=(.045, .38, 0), rule=.08, shade=.24)
        for p in I: c = p[0].mean(0); b.slab([x + (0, np.sign(c[1]) * .08) for x in p], 2.0, 2.12, k=1.9, wd=.7, hatch=(.028, .95, 0), rule=.08, shade=.5, pale=.10)
    put(s, draw)
def punisher(s):   # what's painted on his chest, and what's behind it: the plate that stops it, the weave under that
    view(s); P = parts(mark('skull0', .064, (32, 31))); z0 = -3.6; dome = lambda x, y: .50 * np.sqrt(np.clip(1 - (x / 1.12) ** 2 - ((y - .25) / 1.9) ** 2, .02, 1)) - .4; bow = lambda x, y: .16 * np.cos(x * 1.0)
    V = np.array([(-.78, 1.52), (.78, 1.52), (1.22, .86), (1.22, -1.50), (-1.22, -1.50), (-1.22, .86)])
    def draw(b):
        F = b.shell([V], lambda x, y: bow(x, y) + z0, .12, k=1.7, wd=.6, g=0, shade=.14); I = grow([V], -.09)[0].astype(np.float32)
        for y in np.arange(-1.5, 1.5, .105):
            for x in np.arange(-1.3, 1.3, .21):   # over and under
                o = .105 if round(y / .105) % 2 else 0; p = np.array([(x + o, y), (x + o + .165, y), (x + o + .165, y + .062), (x + o, y + .062)]); all(cv2.pointPolygonTest(I, (float(u), float(v)), False) > 0 for u, v in p) and b.path(F(p, .004), .55, 0, True)
        b.axis((0, 0, z0 + .3), (0, 0, 2.0)); F = b.shell([V * .94], lambda x, y: bow(x, y) - .8, .26, k=2., wd=.7, g=.06, kg=.26, shade=.18, grid='x'); b.path(F(dense(V * .84, .05), .004), 1.1, 0, True); [b.path(F(circ(.05, 20, c), .004), 1.1, 0, True) for c in ((-.66, 1.24), (.66, 1.24), (-.98, -1.24), (.98, -1.24))]
        [b.shell(p, lambda x, y: dome(x, y) + 2.0, .14, k=2., wd=.8, g=.036, kg=.55, shade=.28, step=.05, grid='x') for p in P]
    put(s, draw)
def eternals(s):   # the sphere one of them carried, opened: its mark, the works, and the gold it was shut in
    view(s); q = .050; A, C = parts(mark('eternals3', q)), parts(mark('eternals2', q)); z0 = -2.9; r0 = 1.42
    def draw(b):
        a = np.radians(np.linspace(0, 90, 13)); b.lathe([(r0 * math.sin(v), z0 - r0 * math.cos(v) * 1.) for v in a] + [(r0 * .93, z0)] + [(r0 * .93 * math.sin(v), z0 - r0 * .93 * math.cos(v) * 1.) for v in a[::-1]], k=1.8, wd=.6, rims=(12, 13), rings=[(r0 * .93 * math.sin(R(v)) - .003, z0 - r0 * .93 * math.cos(R(v)) * 1. + .003) for v in (75, 60, 45, 30, 15)], kr=.55, n=96, shade=.2, sil=False); b.limb(r0, z0, half=True)
        for t in np.arange(12) * TAU / 12: v = np.radians(np.linspace(15, 90, 20)); b.path(np.stack([(r0 * .93 * np.sin(v) - .003) * math.cos(t), (r0 * .93 * np.sin(v) - .003) * math.sin(t), z0 - r0 * .93 * np.cos(v) + .003], 1), .5)
        b.axis((0, 0, z0), (0, 0, 2.0)); b.slab([circ(1.36), circ(1.27)], -.75, -.61, k=1.7, wd=.5, hatch=None, rule=.08, shade=.2); [b.slab(p, -.73, -.63, k=1.7, wd=.5, hatch=None, rule=.1, shade=.3) for p in C]; [b.lathe([(0, .16), (.11, .11), (.16, .0), (.11, -.11), (0, -.16)], at(0, 0, -.68), 1.8, .6, longs=10, kl=.8, n=40, shade=1., pale=.25)]
        [b.slab(p, 2.1, 2.4, k=2., wd=.8, hatch=(.045, .42, 0), rule=.07, shade=.28) for p in A]
    put(s, draw, eps=.05)
def sony(s):   # two of them, one off the other, and the web they came down on
    view(s); q = .052; A, C = mark('verse1', q, (32, 32)), mark('verse0', q, (32, 32)); z0 = -3.7
    def draw(b):
        n = 10; a = np.arange(n) * TAU / n + .2; o = np.stack([np.cos(a), np.sin(a)], 1); b.lathe([(1.56, z0 - .07), (1.62, z0), (1.56, z0 + .07), (1.50, z0), (1.56, z0 - .07)], k=1.7, wd=.5, rims=(1, 3), n=90, shade=.2); [b.tube(np.array([(0, 0, z0), (*(u * .8), z0), (*(u * 1.52), z0)]), .018, 1.2, 8, .3, shade=.2, caps=False) for u in o]
        for v in np.arange(.22, 1.5, .21): b.path(np.vstack([np.array([(*((o[i] * (1 - t) + o[(i + 1) % n] * t) * v * (1 - .20 * math.sin(math.pi * t))), z0 + .02) for t in np.linspace(0, 1, 9)[:-1]]) for i in range(n)]), 1.0, 0, True, None, .2)
        b.axis((0, 0, z0), (0, 0, 2.0)); b.slab(C, -.80, -.56, k=1.9, wd=.7, hatch=(.040, .44, 0), rule=.09, shade=.24); b.slab(A, 2.5, 2.74, k=2., wd=.7, hatch=(.040, .50, 0), rule=.09, shade=.30)
    put(s, draw)
def prunedch(s):   # what's left of them: the glass, the frame, and what the frame was full of, going
    view(s); q = .052; P = mark('tva0', q); r = np.random.default_rng(7); z0 = -3.3; g = .145
    def draw(b):
        H6 = grow([P[1]], .02)[0].astype(np.float32); inn = lambda x, y: cv2.pointPolygonTest(H6, (float(x), float(y)), False) > 0
        for i, y in enumerate(np.arange(-1.7, 1.7, g)):
            for x in np.arange(-1.6, 1.6, g):
                if not inn(x, y): continue
                k = np.clip((x + .35 * y + .55 + r.normal(0, .22)) / 1.7, 0, 1); d = k * k * np.array((1.1, .55, -.9)) * r.uniform(.3, 1.3); e = g * .43 * (1 - .75 * k); T = at(x + d[0], y + d[1], z0 + d[2], *(r.uniform(-90, 90, 3) * k)); b.slab([np.array([(-e, -e), (e, -e), (e, e), (-e, e)])], -.05 * (1 - .6 * k), .05 * (1 - .6 * k), T, k=1.35 - .5 * k, wd=.2, hatch=None, rule=0, shade=.26 * (1 - .4 * k))
        b.axis((0, 0, z0 + .1), (0, 0, 1.9)); b.slab([P[0], P[1]], -.70, -.40, k=1.9, wd=.7, hatch=None, rule=.09, shade=.18); ink(b, [dense(P[0] * .925)], -.397, .6)
        for p in P[2:]: b.slab([p], 2.2, 2.5, k=2., wd=.8, hatch=(.040, .44, 0), rule=.07, shade=.28)
    put(s, draw)
def twoearths(s):   # the one that hit, and what it did: a world opened down to what's burning in the middle of it
    view(s); U = lambda z: at(0, 0, z, rx=-90); hem = lambda r, a0, a1, n: [(r * math.sin(R(v)), r * math.cos(R(v))) for v in np.linspace(a0, a1, n)]
    def ball(b, r, z, k, sh, pale=0.): b.lathe(hem(r, 0, 180, 37), U(z), k=k, wd=.6, rims=(), rings=[(p + .003, c) for p, c in hem(r, 15, 165, 11)], kr=.65, longs=24, kl=.55, n=120, shade=sh, pale=pale, sil=False); b.limb(r, z, k)
    def half(b, r, z, t, sh):   # half a hollow ball, open toward us: its rim, and the lines of a globe on the inside of it
        a = np.linspace(180, 90, 14); b.lathe([(r * math.sin(R(v)), z + r * math.cos(R(v))) for v in a] + [((r - t) * math.sin(R(v)), z + (r - t) * math.cos(R(v))) for v in a[::-1]], k=1.9, wd=.7, rims=(13, 14), n=110, shade=sh, sil=False); b.limb(r, z, half=True); q = r - t - .004; ph = np.linspace(-math.pi / 2, math.pi / 2, 60)
        for la in np.arange(-75, 76, 15): c = q * math.cos(R(la)); b.path(np.stack([c * np.sin(ph), np.full(60, q * math.sin(R(la))), z - c * np.cos(ph)], 1), .55)
        for lo in np.arange(-75, 76, 15): b.path(np.stack([q * np.cos(ph) * math.sin(R(lo)), q * np.sin(ph), z - q * np.cos(ph) * math.cos(R(lo))], 1), .55)
    def draw(b): half(b, 1.50, -3.3, .15, .18); half(b, 1.12, -1.65, .20, .22); ball(b, .60, .05, 1.6, .9, .10); b.axis((0, 0, -3.3), (0, 0, 1.5)); ball(b, 1.15, 2.7, 1.9, .22)
    put(s, draw, eps=.05)
from files import GREEN
NEW = [k for k in ENDS if k in globals()]
