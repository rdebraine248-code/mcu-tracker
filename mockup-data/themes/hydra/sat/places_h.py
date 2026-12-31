# The Defenders, the chapter: python3 places_h.py OUT [q] ch5
import places; from places import *
CH = {}; place = lambda f: CH.setdefault(f.__name__, f)

@place
def ch5(q):
    # Manhattan at night from over the Hudson, every building of it from the city's own records: Central Park, the towers along its foot, the rivers, Queens and the Bronx behind; and four rings on four real addresses from the shows:
    # Harlem's Paradise (199 Malcolm X Boulevard), Jessica's building (217 West 101st Street), Hell's Kitchen, Rand Enterprises (58 Vanderbilt Avenue)
    s = Scene(); common(s); r = rnd(8); lat, lon = 40.7785, -73.9700; kx, ky = 111320 * math.cos(math.radians(lat)), 110950; A = math.radians(108 - YAW); R_ = np.array([[math.cos(A), -math.sin(A)], [math.sin(A), math.cos(A)]])   # the picture looks across the Hudson, uptown to the left
    P = lambda a: (np.asarray(a, float)[..., :2] - (lon, lat)) * (kx, ky) @ R_.T; K = lambda n: json.load(open(f'{DATA}/{n}.json')); ring_ = lambda g: [sg.Polygon(P(p[0]), [P(h) for h in p[1:]]).buffer(0) for p in g['coordinates']]
    s.mat_('sea', .05, spec=.12, smooth=True); s.mat_('land', .10); s.mat_('park', .10); s.mat_('leaf3', .20); s.mat_('lake', .03, spec=.06); s.mat_('path', .5, emit=.45); s.mat_('st', .3, emit=.34); s.mat_('av', .4, emit=1.2); s.mat_('hot', 1, emit=6.); s.mat_('steel', .7, emit=.25); s.mat_('deck', .4, emit=1.2)
    for i, (rf, l) in enumerate(((.17, .16), (.24, .14), (.50, .34), (.95, .46))): R0, E0 = windows(40 + i, l, .5, .12, .3, .3, .7, (.3, 1.5)); s.mat_(f'w{i}', tex=R0, etex=E0); s.mat_(f'r{i}', rf * .8)
    s.m['sea'].quad((-60000, -60000, -3), (60000, -60000, -3), (60000, 60000, -3), (-60000, 60000, -3)); box_ = sg.Point(0, 0).buffer(14000)
    land = so.unary_union([g for b in K('boro') if b['boroname'] != 'Staten Island' for g in ring_(b['the_geom'])]); land = land.intersection(box_).simplify(6); s.poly('land', land, -3, 0)
    PK = {p['signname']: ring_(p['multipolygon']) for p in K('parks') if 'signname' in p and 'multipolygon' in p}; cp = max(PK['Central Park'], key=lambda g: g.area); parks = so.unary_union([g for v in PK.values() for g in v]); s.poly('park', parks.intersection(land), .2, 1.)
    # streets: thin lines of light, the avenues brighter
    def way(L, w, k, z):
        L = P(L); d = np.diff(L, axis=0); n = np.linalg.norm(d, axis=1); ok = n > 1; d, a, b, n = d[ok], L[:-1][ok], L[1:][ok], n[ok]
        if len(d): o = np.c_[-d[:, 1], d[:, 0]] / n[:, None] * w / 2; e = d / n[:, None] * w * .3; m = len(d); V = np.concatenate([a - o - e, b - o + e, b + o + e, a + o - e]); s.m[k].add(np.c_[V, np.full(4 * m, z)], np.concatenate([np.c_[np.arange(m), np.arange(m) + m, np.arange(m) + 2 * m], np.c_[np.arange(m), np.arange(m) + 2 * m, np.arange(m) + 3 * m]]))
    for e in K('cl'):
        w = float(e.get('streetwidth') or 30) * .3048; t = e.get('rw_type'); nm = e.get('full_street_name', '')
        for L in e['the_geom']['coordinates']:
            m = sg.Point(*P(L[0])); inp = cp.contains(m); wide = w > 17 or ' AVE' in nm and w > 13 or 'BROADWAY' in nm or t in ('2', '9')
            if t in ('14', '6', '13'): continue
            way(L, 13 if inp else max(w * .8, 17) if wide else 8, 'path' if inp else 'av' if wide else 'st', 2.4 if wide else 1.6)
    # the buildings
    n_ = 0; U = lambda p: (p[0] * .9135 + p[1] * .4067, -p[0] * .4067 + p[1] * .9135)
    for nme in ('man1', 'man2', 'man3', 'man4', 'qns', 'bx'):
        for e in K(nme):
            h = float(e.get('height_roof') or 0) * .3048
            for c in e['the_geom']['coordinates']:
                a = P(c[0]); u, v = U(a.mean(0))
                if not (-7800 < u < 7200 and -5600 < v < 9500): continue
                g = sg.Polygon(a); g = g if g.is_valid else g.buffer(0); g = g.simplify(2.5 if h < 60 else 1.)
                if g.is_empty or g.geom_type != 'Polygon' or g.area < 60: continue
                k = 3 if h > 105 else 2 if h > 58 else int(r.integers(0, 2)); s.prism(f'w{k}', f'r{k}', np.array(g.exterior.coords), 0, h * (1.15 if h < 60 else 1.3), uv=(7., 7.) if h < 60 else (6., 6.), off=(int(r.integers(0, 32)), int(r.integers(0, 32)))); n_ += 1
    # the park: its trees, the reservoir and the lakes, the meadows left open, lamps round its edge
    ll = lambda la, lo: P([lo, la]); W_ = [sg.Polygon([ll(*c) for c in C]).buffer(18).buffer(-6) for C in (((40.7885, -73.9640), (40.7878, -73.9583), (40.7846, -73.9583), (40.7826, -73.9600), (40.7834, -73.9652), (40.7862, -73.9662)), ((40.7776, -73.9735), (40.7780, -73.9705), (40.7762, -73.9690), (40.7745, -73.9715), (40.7750, -73.9745)), ((40.7970, -73.9525), (40.7972, -73.9500), (40.7955, -73.9505), (40.7955, -73.9530)), ((40.7662, -73.9742), (40.7655, -73.9730), (40.7645, -73.9742), (40.7655, -73.9752)))]
    M_ = [sg.Polygon([ll(*c) for c in C]).buffer(10) for C in (((40.7735, -73.9762), (40.7730, -73.9732), (40.7705, -73.9740), (40.7705, -73.9765)), ((40.7826, -73.9676), (40.7826, -73.9655), (40.7803, -73.9660), (40.7803, -73.9680)), ((40.7915, -73.9600), (40.7912, -73.9565), (40.7893, -73.9570), (40.7895, -73.9605)))]
    [s.poly('lake', w, 1., 2.4) for w in W_]; [s.poly('park', m, 1., 2.) for m in M_]; no = so.unary_union(W_ + M_); x0, y0, x1, y1 = cp.bounds
    for x, y in np.c_[r.uniform(x0, x1, 9000), r.uniform(y0, y1, 9000)]: p = sg.Point(x, y); (cp.contains(p) and not no.contains(p)) and s.m['leaf3'].add(I1[0] * (r.uniform(9, 16), r.uniform(9, 16), r.uniform(7, 12)) + (x, y, 9), I1[1])
    for d in np.arange(0, cp.exterior.length, 62): p = cp.exterior.interpolate(d); s.m['hot'].add(I1[0] * 6.5 + (p.x, p.y, 10), I1[1])
    # bridges over the East River: the Queensboro, its towers and spans; the footbridge and the Triborough's arch and towers
    def bridge(a, b, n, hh, w=22): a, b = ll(*a), ll(*b); d = b - a; L = np.linalg.norm(d); e = d / L; o = np.array([-e[1], e[0]]); at = lambda t, z, m=0: (*(a + d * t + o * m), z); s.tube('deck', [at(0, 34), at(1, 34)], w * .5, 6); T = [(i + 1) / (n + 1) for i in range(n)]; [s.tube('steel', [at(t, 0, m), at(t, hh, m)], 6, 5) for t in T for m in (-w * .6, w * .6)]; X = [0] + T + [1]; [s.tube('steel', [at(t, 40 + (hh - 40) * (abs(2 * (t - c) / (d_ - c) - 1) ** 2 if (c and d_ < 1) else ((t - c) / (d_ - c)) ** 1.6 if not c else ((d_ - t) / (d_ - c)) ** 1.6), m) for t in np.linspace(c, d_, 15)], 3.4, 5) for c, d_ in zip(X[:-1], X[1:]) for m in (-w * .6, w * .6)]
    bridge((40.7592, -73.9620), (40.7540, -73.9455), 4, 106); bridge((40.7990, -73.9290), (40.8005, -73.9200), 2, 60)
    F = [((40.8037, -73.9487), 12), ((40.7974, -73.9698), 20), ((40.7655, -73.9925), 16), ((40.7543, -73.9771), 200)]
    lit, hot, z = s.shoot((*ll(40.7734, -73.981), 0), 27000, spp=24 if q else 144, key=4.8, sky=.18, sun=(-.80, -.30, .42), pitch=27, scale=.5 if q else 1); im = finish(grade(lit, hot, z, 1.5, .6, (30000, 6000), .02)); k = W / im.shape[1]; print(n_, 'buildings', [tuple(round(c * k) for c in s.px((*ll(*c), h))) for c, h in F])
    for c, h in F: x, y = s.px((*ll(*c), h)); im = ring(im, r=23, at=(x * k, y * k))
    return im

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); q = 'q' in sys.argv[2:]
    for n in sys.argv[2:]:
        if n != 'q': t0 = time.time(); save(CH[n](q), f'{out}/{n}.png'); print(n, round(time.time() - t0, 1), 's', flush=True)
