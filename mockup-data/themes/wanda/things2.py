# The six before the house, each from its own pictures in the films (named beside it): python3 things2.py OUT [q|w] name…
from things import *
from shapely import affinity as af
def turn(T, R, at=(0, 0, 0)):   # the whole thing turned, once it's built
    A = np.eye(4)[:3]; A[:, :3] = R; A[:, 3] = at; T.P = {k: [m.transform(A) for m in v] for k, v in T.P.items()}
def loft(L):   # flat shapes one over the next, each hulled to the one after it: L: (shape seen from above, z)
    q = lambda g, z: np.c_[np.array(g.exterior.coords)[:-1], np.full(len(g.exterior.coords) - 1, z)]; return M.batch_boolean([M.hull_points(np.r_[q(*a), q(*b)]) for a, b in zip(L, L[1:])], m3.OpType.Add)
def panels(n, m, seed, s=512, lo=.72, gap=3):   # plating
    r = np.random.default_rng(seed); o = np.zeros((s, s)); a, b = s // n, s // m
    for i in range(n):
        for j in range(m): o[i * a + gap:(i + 1) * a, j * b + gap:(j + 1) * b] = r.uniform(lo, 1.08)
    return np.where(o == 0, .35, o)
def plating(seed, s=512, lo=.80, deep=5, line=.62, w=2):   # plates of every size, as they'd be cut to fit, never a grid
    r = np.random.default_rng(seed); o = np.ones((s, s))
    def cut(y0, y1, x0, x1, d):
        h, w_ = y1 - y0, x1 - x0
        if d == 0 or min(h, w_) < 34 or (d < deep - 2 and r.random() < .16): o[y0:y1, x0:x1] = r.uniform(lo, 1.04); o[y0:y0 + w, x0:x1] = line; o[y0:y1, x0:x0 + w] = line; return
        if h > w_ * r.uniform(.7, 1.3): m = y0 + int(h * r.uniform(.3, .7)); cut(y0, m, x0, x1, d - 1); cut(m, y1, x0, x1, d - 1)
        else: m = x0 + int(w_ * r.uniform(.3, .7)); cut(y0, y1, x0, m, d - 1); cut(y0, y1, m, x1, d - 1)
    cut(0, s, 0, s, deep + 1); return o
def tower(q):   # what's left of STARK on it is the A: the last minutes of The Avengers (Avengers tower.png)
    T = Thing(); n = noise(512, 8, 4); r = np.random.default_rng(2)
    T.mat('bronze', (.40, .285, .19), rough=.42, metal=.45, tex=.55 + .75 * n, bump=n, bs=.02, uv=1.4); T.mat('dark', (.045, .046, .055), rough=.4, tex=.7 + .5 * n, uv=2.); T.mat('glass', (.10, .16, .22), rough=.05, metal=.35, spec=.9); T.mat('steel', (.55, .57, .60), rough=.3, metal=.7); T.mat('sign', (.90, .91, .92), rough=.45); T.mat('floor', (.42, .39, .35), rough=.9, tex=.5 + .8 * n, uv=3.); T.mat('fin', (.17, .165, .17), rough=.38, metal=.4, tex=panels(24, 6, 3), uv=3.)
    c = lambda x, y, a, k=1.: af.scale(sg.Point(x, y).buffer(1, 24), a, a * k)
    B = lambda e, g=0.: sg.MultiPoint([*c(0, 0, 3.0 - g).exterior.coords, *c(e, -.35 * min(1, e / 3), max(.5, 3.0 - g - e * .27)).exterior.coords]).convex_hull   # the floor's outline, its nose e out to the right
    z0 = -4.6; Z = np.r_[np.linspace(-.45, -3.0, 11), z0]; ext = lambda z: 6.7 * max(0., (z + 3.0) / 2.55) ** .60 if z > -3 else 0.; ext2 = lambda z: 6.7 * np.clip((z + 3.4) / 2.95, 0, 1) ** 1.9
    body = loft([(B(ext2(z), .22), z) for z in Z]); T.put('dark', body)
    rim = np.array(B(6.7, .16).exterior.coords); L = sg.LineString(rim)
    for d in np.arange(0, L.length, .43):   # its ribs, each as far down as there's wall behind it
        x, y = L.interpolate(d).coords[0]; u = np.array(L.interpolate(min(L.length, d + .01)).coords[0]) - (x, y); a = math.degrees(math.atan2(u[1], u[0])); lo = [z for z in np.linspace(-.5, z0, 60) if B(ext2(z), .22).buffer(.16).contains(sg.Point(x, y))]; zz = min(lo) if lo else -.5; w = .145
        T.put('bronze', M.cube([w * 2, .16, -.42 - zz]).translate([-w, -.08, zz]), R=rot(a, 'z'), at=(x, y, 0))
    for i in range(44): a = i * 360 / 44; x, y = 2.80 * math.cos(math.radians(a)), 2.80 * math.sin(math.radians(a)); T.put('bronze', M.cube([.29, .16, -.42 - z0]).translate([-.145, -.08, z0]), R=rot(a + 90, 'z'), at=(x, y, 0))
    T.top('dark', B(6.9, .02), -.46, -.16); T.top('steel', B(6.95, -.04), -.17, -.06); T.top('floor', B(6.8, .10), -.07, .0)
    ring = B(6.95, -.10); T.top('steel', ring.difference(ring.buffer(-.09)), .50, .60); T.top('steel', ring.difference(ring.buffer(-.05)), .24, .28); R_ = sg.LineString(ring.buffer(-.045).exterior.coords)
    for d in np.arange(0, R_.length, .62): x, y = R_.interpolate(d).coords[0]; T.rod('steel', (x, y, -.1), (x, y, .56), .028, n=8)
    # the great fin, and what it holds up
    a = [(-2.05 + 1.95 * (1 - math.cos(t)), 5.0 - 4.7 * math.sin(t)) for t in np.linspace(0, math.pi / 2, 24)]; T.front('fin', sg.Polygon([(-3.0, -.1), (-3.0, 8.0), (-2.35, 8.25), (-2.12, 6.6), *a, (.25, -.1)]), .55, 1.35); T.front('dark', sg.Polygon([(-2.36, 8.25), (-2.12, 6.6), *a, (.25, .02), (.42, .30), *[(x + .16, z + .05) for x, z in a[::-1]], (-1.96, 6.6), (-2.2, 8.35)]), .38, 1.5)
    T.box('bronze', -2.1, -.55, 1.7, 2.6, 0, 7.2); T.box('fin', -1.95, -.68, 1.55, 1.75, 2.6, 6.95); 
    for i in range(6): T.box('dark', -1.9, -.72, 1.5, 1.6, 2.9 + i * .72, 2.95 + i * .72)
    for k, (x0, w, h, y) in enumerate(((-.60, 1.35, 6.4, 1.55), (.72, 1.30, 5.6, 1.45), (2.0, .62, 4.8, 1.5))):   # curved glass in bands, stepped down
        for i in range(int(h / .78)): z = i * .78 + .1; T.put('glass', M.cube([w, .5, .70]).translate([x0, y + .02 * i * i * .55, z])); T.put('steel', M.cube([w + .02, .56, .07]).translate([x0, y - .04 + .02 * i * i * .55, z + .70]))
    T.side('bronze', sg.Polygon([(1.2, 0), (1.2, 2.4), (1.75, 5.3), (2.5, 5.3), (2.5, 0)]), 2.6, 2.82); T.top('dark', sg.MultiPoint([*c(-1.2, .5, 1.5).exterior.coords, *c(1.0, .3, .55).exterior.coords]).convex_hull, 1.75, 1.95); T.top('steel', sg.MultiPoint([*c(-1.2, .5, 1.56).exterior.coords, *c(1.0, .3, .61).exterior.coords]).convex_hull.difference(sg.MultiPoint([*c(-1.2, .5, 1.45).exterior.coords, *c(1.0, .3, .5).exterior.coords]).convex_hull), 1.9, 2.15); T.box('dark', -1.6, .6, .7, 1.6, 0, 1.8)
    # the A
    A = sg.Polygon([(-1.05, -1.05), (-.45, -1.05), (-.17, -.52), (.45, -.52), (.45, -1.05), (1.0, -1.05), (1.0, 1.15), (.38, 1.15)]).difference(sg.Polygon([(.08, -.08), (.45, -.08), (.45, .66)])); T.front('sign', af.translate(A, 0, 0), 0, .3, R=rot(12, 'z'), at=(.75, -3.32, .08)); T.front('steel', af.translate(A.buffer(.05), 0, 0), .24, .36, R=rot(12, 'z'), at=(.75, -3.32, .08))
    for i in range(26):   # floors torn off under it
        a, d = r.uniform(0, 6.28), 2.7 * r.random() ** .5; w, h = r.uniform(.35, .8), r.uniform(.25, 1.35); T.put('dark' if i % 3 else 'floor', M.cube([w, w, h + .3], True), at=(d * math.cos(a), d * math.sin(a), z0 - h / 2 + .1), R=rot(r.uniform(0, 90), 'z'))
    T.sun = (-.55, -.72, .55), (3.4, 2.9, 2.3); return T, dict(cam=('eye', (3.6, -25, -3.0), (1.85, 0, 1.45), 32), w=860, h=800, n=0, blocks=(1.5, 1.6, 1.5), group=26, seed=5, cutuv=2.4, inner=9, sky=(.46, .54, .68), ex=.92)
def milano(q):   # blue and orange, its nose down like a beak (Milano toy, Milano Infobox, Milano Gotg Concept Art)
    T = Thing(); n = noise(512, 8, 14); p = plating(5); g_ = noise(512, 7, 77); w = np.clip(p * (.70 + .42 * n) * np.where(g_ > .74, .62, 1), 0, 1.15); ut = dict(uv=4.2, rough=.36, spec=.6, bump=p, bs=.02)
    T.mat('blue', (.045, .28, .60), tex=w, **ut); T.mat('orange', (.86, .36, .035), tex=w, **ut); T.mat('white', (.72, .74, .76), tex=w, **ut); T.mat('grey', (.30, .32, .35), rough=.4, metal=.5, tex=p * (.55 + .7 * n), bump=p, bs=.03, uv=2.2); T.mat('glass', (.05, .13, .19), rough=.04, spec=1., metal=.2); T.mat('jet', (.2, .5, .7), emit=(2.2, 5.2, 7.5)); T.mat('dark', (.05, .05, .06), rough=.5)
    # sections out along one wing: how far out, where its front and back edges are (forward is -y), how high its front, crest and back stand, how deep below
    S_ = [(0, -5.4, 1.9, -1.25, .95, .55, 1.0), (.42, -4.6, 1.95, -1.0, .95, .55, 1.0), (1.05, -3.0, 1.8, -.28, .92, .55, .85), (1.9, -1.55, 1.7, .22, .98, .62, .6), (3.0, -.35, 1.85, .62, 1.14, .82, .42), (4.0, .35, 2.1, .88, 1.22, 1.0, .3), (4.7, 1.0, 2.2, .86, 1.05, .95, .2)]
    def sec(s, f, b, zf, zc, zb, d): return np.array([[s, f, zf], [s, f + (b - f) * .16, zf + (zc - zf) * .62], [s, f + (b - f) * .52, zc], [s, b, zb], [s, b, zb - .16], [s, f + (b - f) * .55, zc - .2 - d], [s, f + .22, zf - .14 - d * .18]])
    hw = [M.hull_points(np.r_[sec(*a), sec(*b)]) for a, b in zip(S_, S_[1:])]; W = M.batch_boolean(hw, m3.OpType.Add); W = W + W.mirror([1, 0, 0]); pr = lambda P: (lambda c: (lambda e: e + e.mirror([1, 0, 0]))(M.extrude(c, 8).translate([0, 0, -4])))(m3.CrossSection([np.array(sg.polygon.orient(sg.Polygon(P)).exterior.coords)[:-1]]))
    org = pr([(-.05, -5.0), (.30, -4.4), (1.02, -2.62), (1.95, -1.12), (3.0, .22), (3.55, .75), (3.55, 1.5), (2.7, 1.35), (1.6, .55), (.95, -.9), (.62, -2.4), (-.05, -3.7)]); lead = pr([(-.05, -5.6), (.42, -4.75), (1.05, -3.1), (1.9, -1.65), (3.0, -.45), (4.0, .25), (4.7, .95), (4.7, 1.25), (3.9, .72), (3.0, .02), (1.93, -1.24), (1.02, -2.72), (.32, -4.45), (-.05, -5.05)]); mid = pr([(-.05, -3.7), (.62, -2.4), (.95, -.9), (1.6, .55), (2.3, 1.15), (2.3, 2.4), (-.05, 2.4)]); top = M.cube([20, 20, 6]).translate([-10, -10, -.62])
    a = W ^ org; b_ = (W ^ mid) - org; T.put('orange', a); T.put('grey', b_); rest = W - org - mid; T.put('blue', rest - lead); T.put('blue', rest ^ lead)
    for s in (-1, 1):
        m = lambda P: [(s * x, y, z) for x, y, z in P]
        # three blades off the end of the wing, the upper one painted
        T.hull('blue', m([(4.35, .75, 1.0), (4.35, 2.1, 1.12), (4.75, 2.2, .95), (6.5, 2.0, 1.95), (6.75, 2.35, 2.0), (6.45, 2.65, 1.9), (4.8, 1.0, 1.18), (6.3, 1.95, 2.05)])); T.hull('orange', m([(5.35, 1.38, 1.62), (5.75, 1.58, 1.80), (5.8, 2.52, 1.70), (5.4, 2.42, 1.52), (5.35, 1.38, 1.50), (5.8, 2.52, 1.58)]))
        T.hull('white', m([(4.4, 1.0, .9), (4.4, 2.0, .92), (4.7, 1.9, .66), (7.4, 3.9, .95), (7.0, 4.05, .88), (4.9, 1.1, .82)])); T.hull('grey', m([(4.0, 1.1, .8), (4.0, 2.0, .8), (4.3, 1.9, .45), (6.3, 4.7, .05), (5.95, 4.7, 0), (4.5, 1.2, .58)]))
        T.put('grey', M.sphere(.42, 20).scale([1, 1.5, .8]), at=(s * 4.35, 1.5, .98)); T.put('grey', M.cylinder(.8, .36, .30, 24).rotate([-90, 0, 0]), at=(s * 2.75, 1.55, .62)); T.put('jet', M.cylinder(.05, .26, .26, 24).rotate([-90, 0, 0]), at=(s * 2.75, 2.34, .62)); T.put('grey', M.cylinder(.8, .42, .34, 24).rotate([-90, 0, 0]), at=(s * 1.15, 1.6, .55)); T.put('jet', M.cylinder(.05, .30, .30, 24).rotate([-90, 0, 0]), at=(s * 1.15, 2.39, .55))
        # the vanes and works behind the cockpit
        for x, y, z, l, h in ((.32, -.4, 1.05, 2.6, .55), (.72, -.1, .95, 2.4, .42), (1.12, .3, .92, 2.0, .34), (1.5, .6, .95, 1.7, .26)): T.hull('grey' if x != .72 else 'white', m([(x - .13, y, z), (x + .13, y, z), (x - .13, y + l * .7, z), (x + .13, y + l * .7, z), (x, y + .25, z + h * .8), (x + .02, y + l, z + h * 1.5), (x + .10, y + l * .95, z + h * 1.4)]))
    # the cockpit: a long bubble in its frame
    e = lambda k: M.sphere(1, 48).scale([.62 * k, 1.35 * k, .52 * k]); at = (0, -2.05, .55); T.put('glass', e(1) - M.cube([4, 4, 2]).translate([-2, -2, -2.12])); g = e(1.05) - e(.93); T.P['glass'][-1] = T.P['glass'][-1].translate(list(at))
    for y in (-.95, -.3, .4): T.put('white', g ^ M.cube([3, .10, 2]).translate([-1.5, y - .05, -.1]), at=at)
    T.put('white', g ^ M.cube([.10, 4, 2]).translate([-.05, -2, -.1]), at=at); T.put('white', g ^ M.cube([4, 4, .16]).translate([-2, -2, -.14]), at=at); T.hull('white', [(-.5, -.85, .9), (.5, -.85, .9), (-.42, .2, 1.0), (.42, .2, 1.0), (-.25, -.7, 1.32), (.25, -.7, 1.32), (0, .9, 1.45), (-.3, 1.6, .9), (.3, 1.6, .9)])
    turn(T, rot(-20, 'y') @ rot(22, 'x') @ rot(34, 'z')); T.sun = (-.35, -.6, .75), (3.2, 2.8, 2.5); return T, dict(cam=('eye', (0, -30, 5.5), (-.45, 0, .25), 31), w=960, h=600, n=0, blocks=(1.5, 1.3, 1.0), group=24, seed=6, cutuv=2., inner=6, sky=(.42, .46, .66), ex=1.)
def carrier(q):   # S.H.I.E.L.D.'s, seen from behind, its four fans and its two decks (Helicarrier Up view, Helicarrier aft)
    T = Thing(); n = noise(512, 8, 24); p = plating(8, deep=6); T.mat('hull', (.255, .275, .295), rough=.5, metal=.25, tex=p * (.6 + .6 * n), bump=p, bs=.04, uv=4.5); T.mat('deck', (.155, .15, .145), rough=.8, tex=.6 + .7 * n, uv=4.); T.mat('line', (.85, .83, .76), rough=.7); T.mat('ring', (.36, .38, .40), rough=.4, metal=.4, tex=p, uv=3.); T.mat('blade', (.10, .10, .115), rough=.35, metal=.5); T.mat('jet', (.8, .2, .05), emit=(3.4, .42, .07)); T.mat('glass', (.2, .3, .36), rough=.1, spec=.9); T.mat('plane', (.42, .44, .47), rough=.5)
    ax = np.array([955 - 795, 565 - 1100.]); L = np.linalg.norm(ax); ax /= L; k = 14 / L
    def P(x, y): d = np.array([x, y], float) - (875, 832); return np.array([-(d[0] * ax[1] * -1 + d[1] * ax[0]) * -1, 0]) if False else (float(d[0] * -ax[1] + d[1] * ax[0]) * k, float(d @ ax) * k)   # the picture from above, laid out: x to the right, y to the bow
    poly = lambda *Q: sg.Polygon([P(*q_) for q_ in Q])
    up = poly((942, 563), (1003, 568), (1022, 660), (1012, 790), (982, 836), (926, 832), (912, 780), (928, 640)); lo = poly((905, 735), (948, 770), (940, 850), (905, 935), (838, 1106), (748, 1088), (790, 960), (842, 830)); body = poly((920, 600), (1035, 640), (1040, 760), (975, 860), (925, 960), (850, 1085), (752, 1075), (790, 930), (850, 800), (880, 690))
    F = [((838, 655), 40), ((1065, 745), 41), ((755, 865), 40), ((958, 948), 43)]; near = [(915, 690), (985, 720), (840, 890), (890, 930)]
    T.put('hull', loft([(up.buffer(.10), .95), (up.buffer(.06), .55), (up.buffer(-.18), .05)])); T.top('deck', up.buffer(-.04), .95, 1.02); T.put('hull', loft([(lo.buffer(.08), .40), (lo.buffer(.02), .05), (lo.buffer(-.2), -.4)])); T.top('deck', lo.buffer(-.05), .40, .47); b2 = body.convex_hull; T.put('hull', loft([(b2.buffer(-.25), .3), (b2.buffer(-.55), -.35), (b2.buffer(-.95), -1.05)]))
    for (c, r), q_ in zip(F, near):
        c = np.array(P(*c)); r = r * k; o = np.array(P(*q_)); d = (c - o) / np.linalg.norm(c - o); s_ = np.array([-d[1], d[0]]); tip = [c + d * r * 1.62 + s_ * r * .42, c + d * r * 1.62 - s_ * r * .42, c + d * r * .4 + s_ * r * 1.30, c + d * r * .4 - s_ * r * 1.30, c - d * r * .9 + s_ * r * 1.22, c - d * r * .9 - s_ * r * 1.22, o + s_ * r * 1.05, o - s_ * r * 1.05]; pod = sg.MultiPoint(tip).convex_hull; well = M.cylinder(3, r * .98, r * .98, 64).translate([c[0], c[1], -1.5])
        T.put('hull', loft([(pod.buffer(-.05), .32), (pod, .18), (pod.buffer(-.10), -.12), (pod.buffer(-.34), -.42)]) - well); T.put('ring', (M.cylinder(.15, r * 1.14, r * 1.05, 64) - M.cylinder(.8, r * .96, r * .96, 64).translate([0, 0, -.2])).translate([c[0], c[1], .28])); T.put('ring', M.cylinder(.34, r * .24, r * .15, 24).translate([c[0], c[1], .10])); T.put('blade', M.cylinder(.05, r * .99, r * .99, 48).translate([c[0], c[1], -.34]))
        for i in range(8): T.put('ring' if i % 2 else 'blade', M.cube([r * .95, r * (.07 if i % 2 else .20), .07]).translate([0, -r * .04, 0]).rotate([14, 0, 0]), at=(c[0], c[1], .14), R=rot(i * 45 + 9, 'z'))
    def stripe(a, b, z, w=.045): a, b = np.array(P(*a)), np.array(P(*b)); T.top('line', sg.LineString([a, b]).buffer(w, cap_style=2), z, z + .012)
    for u in (0, .33, .66, 1): stripe((950 + 46 * u, 575), (942 + 40 * u, 826), 1.02, .035 if u in (0, 1) else .025)
    for u in (0, .4, .75, 1): stripe((902 + 34 * u, 800 + 14 * u), (764 + 66 * u, 1082 + 14 * u), .47, .035 if u in (0, 1) else .025)
    # the bridge, on the right of the deck, and its masts
    c = P(1000, 815); X = lambda k_, x0, x1, y0, y1, z0, z1: T.box(k_, c[0] + x0, c[0] + x1, c[1] + y0, c[1] + y1, z0, z1)
    X('hull', -.30, .42, -.95, .95, .6, 1.35); X('hull', -.24, .34, -.75, .65, 1.35, 1.75); X('glass', -.27, .37, -.78, .68, 1.56, 1.66); X('hull', -.36, .44, -.55, .35, 1.75, 2.0); X('hull', -.12, .24, -.3, .2, 2.0, 2.4); T.rod('hull', (c[0] + .05, c[1], 2.3), (c[0] + .05, c[1], 3.5), .05, .02, 10); T.box('hull', c[0] - .28, c[0] + .38, c[1] - .03, c[1] + .03, 2.85, 2.92); T.rod('hull', (c[0] - .2, c[1] + .4, 2.0), (c[0] - .2, c[1] + .4, 2.75), .03, .015, 8)
    r = np.random.default_rng(4)
    for x, y, a, z in ((970, 640, 20, 1.02), (985, 690, 200, 1.02), (955, 760, 10, 1.02), (880, 880, 40, .47), (850, 935, 20, .47), (822, 1000, 200, .47), (800, 1050, 15, .47), (905, 850, 60, .47)): x, y = P(x, y); T.put('plane', M.hull_points(np.array([[0, .42, .1], [-.05, -.2, .06], [.05, -.2, .06], [0, -.2, .15]])) + M.hull_points(np.array([[0, .15, .09], [-.28, -.16, .09], [.28, -.16, .09], [0, -.12, .12], [0, 0, .07]])), R=rot(a, 'z'), at=(x, y, z))
    # the two great engines at the back
    for x, z in ((-2.35, -.86), (1.30, -.94)):
        y = P(800, 1085)[1] + (.3 if x < 0 else .2); T.put('hull', M.hull_points(np.array([[x + sx * w, y + yy, z + zz] for yy, w, h0, h1 in ((0, .74, -.36, .30), (2.2, 1.0, -.25, .62)) for sx, zz in ((-1, h1), (1, h1), (-.72, h0), (.72, h0))])))
        for i in range(5):
            for j in range(2): T.put('jet', M.cylinder(.06, .105, .105, 14).rotate([90, 0, 0]), at=(x + (i - 2) * .245 * (1 - .10 * (1 - j)), y + .03, z - .17 + j * .26))
    turn(T, rot(-15, 'z')); T.sun = (-.6, -.25, .8), (3.0, 2.8, 2.5); return T, dict(cam=('eye', (1.2, -31, 11.5), (.05, 0, .15), 25.5), w=960, h=600, n=0, blocks=(1.9, 1.9, .95), group=26, seed=9, cutuv=2.6, inner=8, sky=(.50, .53, .58), ex=1.05)
def leipzig(q):   # the airport's own control tower, as it comes down and she catches it (its stairs are behind her in ScarletWitchCW1; Flugsicherungsturm, Leipzig/Halle)
    T = Thing(); n = noise(512, 8, 34); y = np.linspace(0, 1, 512); cor = np.tile((.86 + .14 * np.sin(y * 6.283 * 40))[None], (512, 1)); T.mat('panel', (.58, .62, .66), rough=.5, metal=.2, tex=cor * (.8 + .3 * n) * np.where((y * 6 % 1) < .03, .55, 1)[:, None], uv=1.2); T.mat('white', (.76, .78, .80), rough=.5, tex=panels(6, 6, 2, lo=.88, gap=4), uv=1.6); T.mat('dark', (.075, .085, .10), rough=.5); T.mat('glass', (.09, .17, .20), rough=.05, metal=.3, spec=.9); T.mat('steel', (.24, .26, .29), rough=.45, metal=.4); T.mat('room', (.55, .5, .42), rough=.9); T.mat('red', (.7, .03, .02), rough=.4, emit=(1.6, .05, .03)); T.mat('conc', (.40, .39, .37), rough=.95, tex=.5 + .7 * n, uv=1.); T.mat('bar', (.20, .10, .06), rough=.8)
    oc = lambda r, z0, z1, r2=None: M.cylinder(z1 - z0, r, r2 or r, 8).rotate([0, 0, 22.5]).translate([0, 0, z0]); z0 = -4.4
    T.put('panel', oc(.92, z0, 5.0) - oc(.80, z0 - 1, 4.9)); T.put('conc', oc(.80, z0 + .15, 4.95) - oc(.62, z0 - 1, 4.8))
    for z in (-3.4, -1.6, .2, 2.0): T.put('steel', oc(1.06, z, z + .10)); T.put('steel', oc(.96, z + .82, z + .87))
    # the stairs up its right side, there and back
    N_ = 9; h_ = 1.0
    for i in range(N_):
        z = z0 + .35 + i * h_; x0, x1 = (1.0, 2.15) if i % 2 == 0 else (2.15, 1.0); T.box('steel', min(x0, 1.95) - .06 if x0 > 1.5 else .85, 2.45 if x0 > 1.5 else 1.22, -.62, .62, z - .04, z + .04); d = x1 - x0; y_ = -.34 if i % 2 == 0 else .34; T.hull('steel', [(x0 + a_, y_ + c_, z + b_) for a_, b_ in ((0, -.06), (0, .06)) for c_ in (-.24, .24)] + [(x1 + a_, y_ + c_, z + h_ + b_) for a_, b_ in ((0, -.06), (0, .06)) for c_ in (-.24, .24)])
        for c_ in (-.24, .24): T.rod('steel', (x0, y_ + c_, z + .48), (x1, y_ + c_, z + h_ + .48), .03, n=6); [T.rod('steel', (x0 + d * u, y_ + c_, z + h_ * u), (x0 + d * u, y_ + c_, z + h_ * u + .48), .022, n=6) for u in (.05, .5, .95)]
        if x0 > 1.5: T.rod('steel', (2.42, -.6, z), (2.42, -.6, z + .5), .025, n=6); T.rod('steel', (2.42, .6, z), (2.42, .6, z + .5), .025, n=6); T.rod('steel', (2.42, -.6, z + .5), (2.42, .6, z + .5), .028, n=6)
    # the head of it: dark works, the long room out to one side on its strut, the glass
    T.put('dark', oc(1.12, 4.6, 6.0)); 
    for i in range(9): T.put('steel', oc(1.16, 4.72 + i * .14, 4.77 + i * .14))
    T.box('white', -3.9, 1.55, -1.25, 1.25, 5.9, 7.35); T.box('room', -3.7, 1.35, -1.05, 1.05, 6.05, 7.2); T.box('steel', -4.0, 1.65, -1.35, 1.35, 5.78, 5.92); T.box('steel', -3.95, 1.6, -1.3, 1.3, 7.33, 7.42)
    for x in np.arange(-3.65, -.3, .62): T.box('glass', x, x + .50, -1.29, -1.2, 6.78, 7.08)
    T.box('dark', .05, 1.2, -1.30, -1.2, 6.05, 7.2); [T.box('steel', .05, 1.2, -1.33, -1.2, 6.12 + i * .16, 6.17 + i * .16) for i in range(7)]
    T.rod('steel', (-3.0, -.7, 5.8), (-.7, -.5, 3.6), .10, n=10); T.rod('steel', (-3.0, .7, 5.8), (-.7, .5, 3.6), .10, n=10)
    T.put('steel', oc(1.25, 7.4, 7.75)); T.put('steel', oc(1.95, 7.75, 7.86)); T.put('dark', oc(1.28, 7.86, 8.25, 1.42)); T.put('glass', oc(1.42, 8.25, 9.25, 1.72)); T.put('steel', oc(1.80, 9.25, 9.55, 1.74)); T.put('steel', oc(1.5, 9.55, 9.62))
    for i in range(8): a = math.radians(i * 45 + 22.5); T.rod('steel', (1.43 * math.cos(a), 1.43 * math.sin(a), 8.2), (1.74 * math.cos(a), 1.74 * math.sin(a), 9.3), .055, n=8); b = math.radians(i * 45 + 67.5); T.rod('steel', (1.9 * math.cos(a), 1.9 * math.sin(a), 8.25), (1.9 * math.cos(b), 1.9 * math.sin(b), 8.25), .03, n=6); T.rod('steel', (1.9 * math.cos(a), 1.9 * math.sin(a), 7.8), (1.9 * math.cos(a), 1.9 * math.sin(a), 8.25), .025, n=6); T.rod('steel', (1.6 * math.cos(a), 1.6 * math.sin(a), 9.95), (1.6 * math.cos(b), 1.6 * math.sin(b), 9.95), .025, n=6); T.rod('steel', (1.6 * math.cos(a), 1.6 * math.sin(a), 9.5), (1.6 * math.cos(a), 1.6 * math.sin(a), 9.95), .025, n=6)
    T.box('steel', -.45, .45, -.45, .45, 9.55, 10.15); T.rod('steel', (0, 0, 10), (0, 0, 10.9), .07, n=8); T.put('red', M.sphere(.15, 16), at=(0, 0, 10.98)); [T.rod('steel', (x, y_, 9.5), (x, y_, h), .03, .012, 6) for x, y_, h in ((-1.4, -.6, 11.1), (1.4, -.6, 11.3), (1.2, .8, 10.8), (-1.1, .9, 10.7))]
    r = np.random.default_rng(3)
    for i in range(16): a = r.uniform(0, 6.28); d = r.uniform(.64, .78); T.rod('bar', (d * math.cos(a), d * math.sin(a), z0 + .4), (d * 1.1 * math.cos(a) + r.normal(0, .06), d * 1.1 * math.sin(a), z0 - r.uniform(.2, .75)), .028, n=6)
    turn(T, rot(56, 'y')); T.sun = (-.35, -.7, .72), (3.0, 2.8, 2.5); return T, dict(cam=('eye', (-3, -34, 5), (2.75, 0, 2.5), 28), w=960, h=720, n=0, blocks=(1.9, 2.6, 1.5), group=24, seed=8, cutuv=2.4, inner=8, sky=(.55, .60, .68), ex=.95)
def roof(q):   # a Hell's Kitchen rooftop and the water tower on it (Daredevil on a rooftop)
    T = Thing(); r = np.random.default_rng(9); n = noise(512, 8, 44); br = np.full((512, 512), .52)
    for i in range(32):
        for j in range(-1, 9): x = j * 64 + (i % 2) * 32; br[i * 16 + 2:i * 16 + 16, max(0, x + 2):max(0, x + 62)] = r.uniform(.72, 1.15)
    pl = np.zeros((512, 512)); x = 0
    while x < 512: w = r.integers(20, 34); pl[:, x:x + w] = r.uniform(.62, 1.1); pl[:, x:x + 2] = .3; x += w
    pl *= .75 + .5 * noise(512, 8, 45, sx=1, sy=.15); T.mat('brick', (.40, .155, .10), rough=.9, tex=br * (.7 + .5 * n), bump=br, bs=.03, uv=1.5); T.mat('wood', (.43, .27, .16), rough=.85, tex=pl, bump=pl, bs=.05, uv=2.2); T.mat('cone', (.32, .25, .20), rough=.9, tex=pl, uv=1.6); T.mat('iron', (.055, .05, .055), rough=.5, metal=.3); T.mat('steel', (.20, .13, .105), rough=.7, tex=.6 + .7 * n, uv=1.); T.mat('stone', (.52, .46, .39), rough=.85, tex=.7 + .5 * n, uv=1.5); T.mat('tar', (.085, .08, .085), rough=.95, tex=.6 + .8 * n, uv=2.); T.mat('glass', (.10, .13, .19), rough=.07, spec=.9); T.mat('lit', (.9, .6, .25), emit=(2.6, 1.45, .45)); T.mat('room', (.50, .42, .33), rough=.9); T.mat('tin', (.40, .42, .44), rough=.4, metal=.6)
    W, D, H = 5.0, 5.2, 4.4; shell(T, 'brick', 'room', -W, W, 0, D, -H, .0, .34); T.box('tar', -W + .1, W - .1, .1, D - .1, -.28, -.02); T.box('room', -W + .1, W - .1, .1, D - .1, -2.9, -2.7)
    for a in ((-W - .02, W + .02, -.02, .32), (-W - .02, W + .02, D - .32, D + .02), (-W - .02, -W + .30, 0, D), (W - .30, W + .02, 0, D)): T.box('brick', *a, -.05, .62); T.box('stone', a[0] - .06, a[1] + .06, a[2] - .06, a[3] + .06, .60, .74)
    # the cornice, the windows, the fire escape
    T.box('stone', -W - .10, W + .10, -.30, .02, -.62, -.40); T.box('stone', -W - .06, W + .06, -.20, .02, -.78, -.62); [T.box('stone', x, x + .22, -.26, .02, -.98, -.62) for x in np.arange(-W + .1, W - .2, .82)]
    for j, z in enumerate((-2.55, -4.95)):
        for i, x in enumerate((-3.75, -1.55, 1.10, 3.45)):
            if j and i == 3: pass
            zt, zb = z + 1.32, max(z - .25, -H + .05); T.box('stone', x - .62, x + .62, -.10, .1, zt, zt + .20); T.box('stone', x - .60, x + .60, -.16, .1, zb - .12, zb) if not j else None; T.box('iron', x - .5, x + .5, -.03, .36, zb, zt); T.box('lit' if (j, i) in ((0, 1), (0, 3)) else 'glass', x - .42, x + .42, -.05, .0, zb + .07, zt - .07); T.box('iron', x - .44, x + .44, -.075, 0, (zb + zt) / 2 - .04, (zb + zt) / 2 + .04); T.box('iron', x - .02, x + .02, -.07, 0, zb, zt)
    for z in (-2.95, ):
        T.box('iron', .3, 4.5, -1.05, -.05, z, z + .05)
        for zz in (.42, .85): T.box('iron', .3, 4.5, -1.07, -1.02, z + zz, z + zz + .045); T.box('iron', .28, .33, -1.05, -.05, z + zz, z + zz + .045); T.box('iron', 4.47, 4.52, -1.05, -.05, z + zz, z + zz + .045)
        for x in np.arange(.3, 4.55, .30): T.box('iron', x - .015, x + .015, -1.06, -1.03, z, z + .87)
        for x in (.4, 2.4, 4.4): T.rod('iron', (x, -.05, z - .8), (x, -1.0, z), .035, n=6)
    s = [(2.0, -.55, -2.9), (3.6, -.55, -.35)]; 
    for y in (-.85, -.32): T.rod('iron', (1.9, y, -2.9), (3.55, y, .1), .035, n=6); T.rod('iron', (1.9, y, -2.2), (3.4, y, .5), .022, n=6)
    for i in range(12): t = (i + .5) / 12; T.box('iron', 1.9 + 1.65 * t - .11, 1.9 + 1.65 * t + .11, -.85, -.32, -2.9 + 3.0 * t - .015, -2.9 + 3.0 * t + .015)
    # the tower
    cx, cy, R = -1.35, 2.5, 2.05; zb = 2.65
    for a in (45, 135, 225, 315): x, y = cx + 1.75 * math.cos(math.radians(a)), cy + 1.75 * math.sin(math.radians(a)); T.box('steel', x - .10, x + .10, y - .10, y + .10, -.1, zb - .2); T.box('stone', x - .24, x + .24, y - .24, y + .24, -.1, .16)
    k = 1.75 * math.cos(math.pi / 4)
    for z in (.95, zb - .32): [T.box('steel', cx - k - .06, cx + k + .06, cy + s_ * k - .05, cy + s_ * k + .05, z, z + .12) for s_ in (-1, 1)]; [T.box('steel', cx + s_ * k - .05, cx + s_ * k + .05, cy - k, cy + k, z, z + .12) for s_ in (-1, 1)]
    for s_ in (-1, 1): T.rod('steel', (cx - k, cy + s_ * k, 1.0), (cx + k, cy + s_ * k, zb - .3), .04, n=6); T.rod('steel', (cx + k, cy + s_ * k, 1.0), (cx - k, cy + s_ * k, zb - .3), .04, n=6); T.rod('steel', (cx + s_ * k, cy - k, 1.0), (cx + s_ * k, cy + k, zb - .3), .04, n=6); T.rod('steel', (cx + s_ * k, cy + k, .15), (cx + s_ * k, cy - k, 1.0), .04, n=6)
    for i in range(6): x = cx - 1.7 + i * .68; T.box('wood', x - .10, x + .10, cy - 2.1, cy + 2.1, zb - .2, zb)
    T.put('wood', (M.cylinder(3.3, R, R * .95, 96) - M.cylinder(4, R - .22, R * .95 - .22, 96).translate([0, 0, .2])), at=(cx, cy, zb)); T.put('tin', M.cylinder(1.9, R - .22, R - .3, 64), at=(cx, cy, zb + .2))
    for i in range(8): z = .15 + 2.95 * (i / 7) ** 1.25; rr = R - .05 * R * z / 3.3; T.put('iron', M.cylinder(.055, rr + .035, rr + .035, 96) - M.cylinder(.1, rr - .06, rr - .06, 96).translate([0, 0, -.02]), at=(cx, cy, zb + z))
    T.put('cone', M.cylinder(1.25, R * 1.08, .06, 14), at=(cx, cy, zb + 3.28)); T.put('iron', M.cylinder(.05, R * 1.10, R * 1.10, 14), at=(cx, cy, zb + 3.24)); T.put('tin', M.sphere(.13, 16), at=(cx, cy, zb + 4.55))
    for s_ in (-1, 1): T.rod('iron', (cx + .75 + s_ * .17, cy - R * .96, .1), (cx + .75 + s_ * .17, cy - R * .92, zb + 3.3), .028, n=6)
    for i in range(18): z = .35 + i * .32; T.rod('iron', (cx + .58, cy - R * .955, z), (cx + .92, cy - R * .955, z), .02, n=6)
    T.rod('steel', (cx, cy, 0), (cx, cy, zb), .13, n=16)
    # the stair head, a vent, a chimney
    T.box('brick', 1.75, 4.1, 2.3, 4.6, -.1, 2.0); T.side('tar', sg.Polygon([(2.15, 1.98), (2.15, 2.12), (4.75, 2.42), (4.75, 2.28), (4.6, 1.98)]), 1.62, 4.25); T.box('iron', 2.35, 3.2, 2.24, 2.4, 0, 1.65); T.box('lit', 2.60, 2.95, 2.20, 2.3, .95, 1.4); T.put('tin', M.cylinder(.8, .17, .17, 20), at=(3.4, 1.15, -.1)); T.put('tin', M.sphere(.33, 24).scale([1, 1, .8]), at=(3.4, 1.15, .85)); T.box('brick', -4.6, -3.95, 4.2, 4.9, -.1, 1.8)
    for i in range(30):   # the floor under it, torn
        x, y, w, h = r.uniform(-W + .6, W - .6), r.uniform(.5, D - .5), r.uniform(.4, 1.0), r.uniform(.2, 1.1); T.put('brick' if i % 2 else 'room', M.cube([w, w * .8, h + .4], True), at=(x, y, -H - h / 2 + .15), R=rot(r.uniform(-20, 20), 'y'))
    T.sun = (.80, -.45, .38), (5.6, 2.9, 1.5); return T, dict(cam=('eye', (-9.5, -26, 7.5), (-.05, 1.5, 1.35), 30.5), w=820, h=780, n=0, blocks=(1.9, 1.9, 1.35), group=26, seed=7, cutuv=2.4, inner=9, sky=(.36, .33, .56), ex=1.05)
def gauntlet(q):   # (Infinity Gauntlet HT 1, Hot Toys 6)
    T = Thing(); n = noise(512, 8, 54); T.mat('gold', (.53, .30, .105), rough=.38, metal=.85, tex=.55 + .65 * n, bump=n, bs=.035, uv=1.1); T.mat('deep', (.27, .155, .06), rough=.5, metal=.7, tex=.6 + .6 * n, bump=n, bs=.03, uv=1.); T.mat('black', (.03, .022, .02), rough=.7)
    G = {'power': ((.55, .10, .75), (1.5, .16, 2.3)), 'space': ((.05, .35, .85), (.10, .85, 2.7)), 'reality': ((.8, .04, .05), (2.6, .08, .10)), 'soul': ((.95, .40, .03), (3.0, .95, .06)), 'mind': ((.95, .75, .06), (3.0, 1.9, .10)), 'time': ((.05, .75, .28), (.10, 2.3, .55))}
    for k, (c, e) in G.items(): T.mat(k, c, rough=.08, spec=.9, emit=tuple(v * .42 for v in e))
    H = lambda *S_: M.batch_hull([M.sphere(r_, 28).scale([1, d, 1]).translate([x, y, z]) for x, y, z, r_, d in S_])
    # the hand: broad at the knuckles, its back a little arched
    T.put('gold', H((-1.68, .1, 1.72, .58, .95), (1.65, .1, 1.82, .58, .95), (-.5, -.12, 2.0, .62, .95), (.55, -.12, 2.05, .62, .95), (-1.25, .15, -.6, .62, .95), (1.25, .15, -.5, .66, .95), (0, -.10, -.7, .85, .9))); T.put('gold', H((1.1, .1, .3, .7, .9), (1.75, .05, -.35, .55, .95), (1.0, .1, -1.1, .7, .9), (-1.0, .1, -1.1, .7, .9)))
    def seg(P, R, k='gold', lip=1):   # an armoured joint: narrowing, with a turned edge where the next slides in
        P = np.array(P, float); 
        for i in range(len(P) - 1):
            a, b = P[i], P[i + 1]; d = (b - a) / np.linalg.norm(b - a); T.rod(k, a, b, R[i] * 1.0, R[i + 1] * .90, 28); T.rod(k, a - d * .04, a + d * .17, R[i] * 1.12, R[i] * 1.07, 28); T.rod('black', b - d * .12, b + d * .10, R[i + 1] * .80, R[i + 1] * .80, 20)
        T.put(k, M.sphere(R[-1] * .92, 28), at=P[-1])
    for x, z, l, s_, b in ((-1.72, 2.0, .80, -.10, .42), (-.60, 2.25, .96, -.03, .34), (.55, 2.30, 1.0, .04, .30), (1.70, 2.1, .92, .16, .36)):
        P = [(x, .02, z), (x + s_ * .9, .06, z + .95 * l), (x + s_ * 1.6, .06 + b * 1.0, z + 1.72 * l), (x + s_ * 2.1, .06 + b * 2.4, z + 2.22 * l)]; seg(P, [.60, .56, .51, .43]); a, c = np.array(P[0]), np.array(P[1])
        for i in range(6): p_ = a + (c - a) * (.34 + i * .105); T.box('black', p_[0] - .10, p_[0] + .10, p_[1] - .63 + .012 * i, p_[1] - .30, p_[2] - .022, p_[2] + .022)
    seg([(1.95, .0, -.35), (2.62, -.10, .55), (2.95, -.02, 1.35), (2.98, .12, 1.98)], [.70, .60, .55, .45]); T.put('gold', H((1.75, -.25, -.65, .55, .8), (2.5, -.45, .15, .42, .8), (2.05, -.55, -.35, .45, .8)))
    def gem(k, x, z, rx, rz, y, R=None, sq=0, at=None):   # a stone in its setting
        R = np.eye(3) if R is None else R; o = (x, y, z); e = lambda a, b, d: M.sphere(1, 40).scale([a, d, b]); f = (M.cylinder(.34, 1, .86, 40 if not sq else 6).rotate([90, 0, 0]).scale([rx * 1.52, 1, rz * 1.45])) - M.cylinder(1, 1, 1, 40).rotate([90, 0, 0]).scale([rx * 1.06, 1, rz * 1.06]).translate([0, .4, 0]); T.put('gold', f, R=R, at=o); T.put('deep', M.cylinder(.2, 1, 1, 40).rotate([90, 0, 0]).scale([rx * 1.12, 1, rz * 1.12]), R=R, at=o); T.put(k, e(rx, rz, .20), R=R, at=(np.array(o) + R @ np.array([0, -.21, 0])).tolist())
    for k, x, z, y in (('soul', -1.66, 1.52, -.38), ('reality', -.60, 1.72, -.62), ('space', .52, 1.74, -.62), ('power', 1.62, 1.58, -.40)): gem(k, x, z, .25, .30, y, rot(-x * 9, 'z'))
    gem('mind', -.05, .22, .52, .64, -.80); gem('time', 2.22, -.28, .21, .27, -.86, rot(-22, 'z') @ rot(8, 'x'))
    ell = lambda a, b, c=(-.05, .22): af.translate(af.scale(sg.Point(0, 0).buffer(1, 48), a, b), *c); y0 = -.86
    ringy = lambda a, b, w: ell(a, b).difference(ell(a - w, b - w)); wedge = lambda a, d: sg.Polygon([(-.05, .22), *[(-.05 + 4 * math.cos(math.radians(t)), .22 + 4 * math.sin(math.radians(t))) for t in np.linspace(a - d, a + d, 9)]])
    for a, d in ((180, 40), (0, 40)): T.front('gold', ringy(1.12, 1.16, .13).intersection(wedge(a, d)), y0, -.3); T.front('gold', ringy(1.40, 1.42, .12).intersection(wedge(a, d * .72)), y0 + .10, -.2)
    for a in (150, 210, 30, 330): p_ = lambda r_, da=0: (-.05 + r_ * math.cos(math.radians(a + da)), .22 + r_ * 1.05 * math.sin(math.radians(a + da))); T.front('gold', sg.Polygon([p_(.86, -7), p_(1.55, -4), p_(1.68, 0), p_(1.55, 4), p_(.86, 7)]), y0 + .02, -.2)
    # the wrist and the cuff, plates one over another, widening to the arm
    ov = lambda z0, z1, r0, r1, d=.80: M.cylinder(z1 - z0, r0, r1, 56).scale([1, d, 1]).translate([0, .12, z0]); T.put('deep', ov(-2.3, -1.0, 1.30, 1.38)); T.put('gold', ov(-2.05, -1.75, 1.46, 1.42)); T.put('gold', ov(-1.55, -1.25, 1.44, 1.52)); T.put('gold', ov(-5.6, -2.15, 2.15, 1.42) - ov(-5.7, -2.6, 1.98, 1.2)); T.put('gold', ov(-5.72, -5.42, 2.30, 2.24) - ov(-5.8, -5.3, 1.98, 1.98)); T.put('deep', ov(-5.3, -5.0, 1.96, 1.90)); T.put('gold', ov(-2.45, -2.15, 1.60, 1.50))
    def on(g, z=.0, k='gold', h=.12):   # a raised plate lying on the cuff
        T.put(k, (M.extrude(m3.CrossSection([np.array(sg.polygon.orient(g).exterior.coords)[:-1]]), 4).transform(np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0]], float))) ^ (ov(-5.62, -2.1, 2.15 + h, 1.42 + h)))
    on(sg.Polygon([(-1.0, -2.3), (1.0, -2.3), (.62, -4.2), (.80, -5.4), (-.80, -5.4), (-.62, -4.2)]), h=.10); on(sg.Polygon([(-.34, -2.5), (.34, -2.5), (.30, -5.2), (-.30, -5.2)]), k='deep', h=.13)
    for i in range(8): z = -2.75 - i * .31; on(sg.Polygon([(-.26, z), (0, z - .14), (.26, z), (.26, z - .10), (0, z - .24), (-.26, z - .10)]), h=.19)
    for s_ in (-1, 1):
        on(sg.Polygon([(s_ * 1.12, -2.4), (s_ * 1.45, -2.4), (s_ * 1.95, -4.9), (s_ * 1.25, -4.4)]), h=.08); T.hull('gold', [(s_ * .55, -.98, -1.62), (s_ * 1.45, -.62, -1.35), (s_ * 1.62, -.40, -2.05), (s_ * .85, -1.0, -2.35), (s_ * 1.0, -.6, -1.9), (s_ * 1.2, -.3, -1.7), (s_ * .1, -1.12, -1.95)])
    T.hull('gold', [(-1.15, -.72, -.62), (1.15, -.72, -.62), (0, -1.06, -1.72), (-.72, -.86, -1.2), (.72, -.86, -1.2), (0, -.55, -.9)])
    turn(T, rot(17, 'x') @ rot(-10, 'z')); turn(T, rot(58, 'y')); T.sun = (-.42, -.62, .75), (3.6, 2.7, 1.7); return T, dict(cam=('eye', (0, -34, 3.0), (-.95, 0, -.35), 24), w=960, h=640, n=0, blocks=(1.15, 1.4, 1.15), group=24, seed=11, cutuv=2.2, inner=6, sky=(.55, .42, .36), ex=1.15)
ALL = {'ch-1': tower, 'ch-2': milano, 'ch-3': carrier, 'ch-4': leipzig, 'ch-5': roof, 'ch-6': gauntlet}
if __name__ == '__main__':
    a = sys.argv[2:]; q = 'q' in a; O = sys.argv[1]
    for k in [x for x in a if x not in 'qw'] or ALL: T, o = ALL[k](q); w = o.pop('w'); h = o.pop('h'); shoot(T, k, O, o.pop('cam'), w, h, spp=24 if q else 96, only='w' in a, **o); print(k, flush=True)
