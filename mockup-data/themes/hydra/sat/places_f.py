# Spider-Man: the ferry, built from the film's own overhead shots (Homecoming): python3 places_f.py OUT [q] ferry
import places_b; from places_b import *
P = places.P; P.clear(); run = places.run; moved = places.moved
U_, V_, Z_ = np.array([.9135, .4067, 0]), np.array([-.4067, .9135, 0]), np.array([0, 0, 1.])   # right, away, up, as the picture has them

def person(s, m, x, y, z, k=1.): s.lathe(m, [(.20 * k, 0), (.25 * k, .8 * k), (.31 * k, 1.36 * k), (.11 * k, 1.5 * k), (.16 * k, 1.62 * k), (.14 * k, 1.80 * k), (0, 1.86 * k)], x, y, z, 7)
def rail(s, k, P_, z, h=1.1, st=2.2):   # posts and two bars
    P_ = [np.array(p, float) for p in P_]; [s.tube(k, [(*a, z + f), (*b, z + f)], .09, 4) for a, b in zip(P_, P_[1:]) for f in (h, h * .55)]
    for a, b in zip(P_, P_[1:]): [s.tube(k, [(*(a + (b - a) * t), z), (*(a + (b - a) * t), z + h)], .07, 4, cap=False) for t in np.linspace(0, 1, max(2, int(np.hypot(*(b - a)) / st)))]

def half(s, g, r, W2):   # one half of the boat, cut down its middle: x along it, y out from the cut (g: which side), z up from the water
    jag = lambda seed, a=1.: (lambda n: (lambda x: .15 + a * abs(n(x * .55, seed)) + .5 * a * abs(n(x * 1.7, seed + 9))))(noise2(300 + seed, 5))
    def plan(xe, hw, ch, seed, a=1.):   # a deck: ragged where it was cut, its far corners taken off
        j = jag(seed, a); X = np.arange(-xe, xe + .01, .8); e = lambda x: hw - max(0, abs(x) - (xe - ch[0])) / ch[0] * ch[1]; return sg.Polygon([(x, g * j(x)) for x in X] + [(x, g * e(x)) for x in (xe, xe - ch[0], -xe + ch[0], -xe)]).buffer(0)
    hull = lambda x, k=1.: W2 * k * max(0., 1 - (max(0., abs(x) - 29) / 18.2) ** 2.5) ** .60
    X = np.r_[np.linspace(-47.2, -29, 26), np.linspace(-26, 26, 10), np.linspace(29, 47.2, 26)]; j0 = jag(1, .6); body = sg.Polygon([(x, g * j0(x)) for x in np.arange(-46.4, 46.5, .8)] + [(x, g * max(.1, hull(x))) for x in X[::-1]]).buffer(0)
    s.poly('hull', body, -3, 2.0); s.poly('deck', body.buffer(.35).intersection(sg.box(-60, min(0, g * 30), 60, max(0, g * 30))), 2.0, 2.45, wall='lip')
    # the car deck: a corrugated wall down the inside, the side saloon outside it, both ends open on posts
    s.poly('org', sg.box(-34, min(g * 9.9, g * 10.35), 34, max(g * 9.9, g * 10.35)), 2.4, 8.4); s.poly('inner', sg.box(-34, min(g * 5.5, g * 5.8), 34, max(g * 5.5, g * 5.8)), 2.4, 8.4); [s.box('rib', x, g * 5.45, 2.6, .16, .16, 5.6) for x in np.arange(-33.5, 34, 1.0)]
    for e in (-1, 1): s.poly('org', sg.box(min(e * 34, e * 34.4), min(g * 5.5, g * 10.3), max(e * 34, e * 34.4), max(g * 5.5, g * 10.3)), 2.4, 8.4); [s.tube('org', [(e * x, g * y, 2.4), (e * x, g * y, 8.4)], .24, 8) for x, y in ((41.8, 2.6), (41.2, 6.4), (37.6, 9.6))]; s.poly('org', sg.box(min(e * 34, e * 41), min(g * 10.0, g * 10.3), max(e * 34, e * 41), max(g * 10.0, g * 10.3)).intersection(body.buffer(1)), 2.4, 3.7); rail(s, 'org', [(e * 45.6, g * .8), (e * 45.0, g * 4.4), (e * 43.0, g * 7.4)], 2.45)
    [s.box('dark', x, g * 10.38, 4.9, 1.35, .14, 1.15) for x in np.arange(-30.5, 31, 2.05)]
    # the two saloon decks over it
    for z, xe, hw, ch, sd in ((8.4, 43.0, 10.7, (4.2, 2.6), 2), (11.8, 41.4, 10.7, (3.6, 2.2), 3)):
        G = plan(xe, hw, ch, sd, 1.3); s.poly('floor', G, z - .42, z, wall='edge'); O = [(xe, g * .9), (xe, g * (hw - ch[1])), (xe - ch[0], g * hw), (36, g * hw)]
        for e in (-1, 1): Q = [(e * a, b) for a, b in O]; [s.poly('org', sg.LineString([a, b]).buffer(.12), z - .75, z + .55) for a, b in zip(Q, Q[1:])]; rail(s, 'org', Q, z + .5, .75); [s.tube('org', [(e * (xe - .4), g * y, z), (e * (xe - .4), g * y, z + 3.3)], .16, 6) for y in (2.2, 7.6)]
        for e in (-1, 1):
            s.poly('org', sg.box(min(e * 35.8, e * 36.1), min(g * 1.2, g * 10.3), max(e * 35.8, e * 36.1), max(g * 1.2, g * 10.3)), z, z + 3.4); [s.box('dark', e * 36.2, g * y, z + 1.1, .2, 1.5, 1.2) for y in (3.2, 5.4, 7.6, 9.4)]
        mid = z > 10
        for x0, x1 in (((-36, -19), (19, 36)) if mid else ((-36, 36),)): s.poly('org', sg.box(x0, min(g * 10.0, g * 10.35), x1, max(g * 10.0, g * 10.35)), z, z + 3.4); [s.box('dark', x, g * 10.38, z + 1.35, 1.35, .14, 1.15) for x in np.arange(x0 + 2.2, x1 - 1, 2.05)]
        if mid: s.poly('org', sg.box(-19, min(g * 10.1, g * 10.35), 19, max(g * 10.1, g * 10.35)), z, z + 1.0); [s.box('org', x, g * 10.2, z, .3, .3, 3.4) for x in np.arange(-19, 19.1, 4.75)]; s.poly('inner', sg.box(-19, min(g * 7.6, g * 7.8), 19, max(g * 7.6, g * 7.8)), z, z + 3.4)
        for x in np.arange(-33, 34, 2.4):   # the benches people sat on
            for y in (3.4, 6.4, 8.8): (abs(abs(x) - 13) > 4) and not (mid and abs(x) < 19 and y > 7) and s.box('seat', x, g * y, z, .55, 1.7, .8)
        for x in np.arange(-33, 34, 5.5): s.box('org', x, g * 2.4, z, .26, .26, 3.0)
        s.poly('inner', plan(35.5, 10.2, (.5, .1), sd + 4, 1.7), z + 3.0, z + 3.08)   # its ceiling, hanging
        for x in np.arange(-34, 35, 3.4): s.m['bulb'].add(I1[0] * .27 + (x, g * 2.9, z + 2.85), I1[1])
    for x in np.arange(-33, 34, 3.4): s.m['bulb'].add(I1[0] * .30 + (x, g * 2.5, 7.75), I1[1])
    for x, d in ((-13, 1), (13, -1)):   # stairs from deck to deck
        for z0, z1 in ((2.4, 8.4), (8.4, 11.8)): L = (z1 - z0) * 1.05; s.side('edge', [(x - d * L / 2, z0), (x + d * L / 2, z1), (x + d * L / 2, z1 - .5), (x - d * L / 2 + d * .5, z0)], min(g * 1.6, g * 3.0), max(g * 1.6, g * 3.0))
    # the roof and what stands on it
    G = plan(41.6, 11.3, (4.6, 3.0), 5, 1.5); s.poly('roof', G, 15.25, 15.9, wall='blue'); s.poly('org', sg.box(-15, min(g * 1.0, g * 6.0), 15, max(g * 1.0, g * 6.0)), 15.9, 19.0); [s.box('dark', x, g * 6.05, 17.2, 2.2, .16, 1.0) for x in (-11, -7.6, -4.2, 4.2, 7.6, 11)]; s.poly('roof', sg.box(-15.6, min(g * .9, g * 6.6), 15.6, max(g * .9, g * 6.6)), 19.0, 19.3, wall='org'); rail(s, 'org', [(-15.4, g * 6.4), (15.4, g * 6.4)], 19.3); rail(s, 'org', [(-15.4, g * 1.2), (-15.4, g * 6.4)], 19.3); rail(s, 'org', [(15.4, g * 1.2), (15.4, g * 6.4)], 19.3)
    loft(s, 'fun', [[(-7.6, g * 1.1, 19.3), (7.6, g * 1.1, 19.3), (7.6, g * 3.8, 19.3), (-7.6, g * 3.8, 19.3)], [(-6.4, g * 1.1, 23.6), (6.4, g * 1.1, 23.6), (6.4, g * 3.3, 23.6), (-6.4, g * 3.3, 23.6)]]); [s.lathe('iron', [(.55, 0), (.55, 1.1), (.35, 1.1)], x, g * 2.2, 23.6, 12) for x in (-4, -1.3, 1.3, 4)]
    s.side('org', [(15.2, 15.9), (15.2, 19), (18.6, 15.9)], min(g * 1.4, g * 4.6), max(g * 1.4, g * 4.6)); s.side('org', [(-15.2, 15.9), (-15.2, 19), (-18.6, 15.9)], min(g * 1.4, g * 4.6), max(g * 1.4, g * 4.6))
    for e in (-1, 1): rail(s, 'org', [(e * 16, g * 10.6), (e * 36, g * 10.6)], 15.9); [s.tube('white', [(e * x - .8, g * 9.6, 16.5), (e * x + .8, g * 9.6, 16.5)], .5, 10) for x in (21, 23.2, 25.4)]
    rail(s, 'org', [(-16, g * 10.6), (16, g * 10.6)], 15.9)
    [s.box('seam', x, g * 7.6, 15.9, .22, 6.4, .05) for x in np.arange(-36, 37, 4.5)]; [s.box('seam', a, g * 7.4, 15.9, 21, .22, .05) for a in (-27, 27)]; [s.box('white', a, g * b, 15.9, 1.2, 1.2, .9) for a, b in ((19.5, 5.2), (26.6, 6.6), (-20.4, 5), (-26, 7.2))]
    for e in (-1, 1):   # the wheelhouses: round in front, glass all round, a dark cap
        c = e * 33.; W_ = lambda q_: sg.Polygon([(c - e * 3.2, g * .5), (c - e * 3.2, g * q_), *[(c + e * (q_ * .95) * math.sin(t), g * q_ * math.cos(t)) for t in np.linspace(0, math.pi / 2 - .12, 14)], (c + e * q_ * .95, g * .5)]).buffer(0)
        s.poly('white', W_(4.3), 15.9, 17.3); s.poly('dark', W_(4.1), 17.3, 18.6); s.poly('white', W_(4.3), 18.6, 18.9); s.poly('blue', W_(5.0), 18.9, 19.3); s.poly('white', W_(4.4).buffer(-.2), 19.3, 19.36)
        for t in np.linspace(0, 1.4, 6): s.tube('white', [(c + e * 4.15 * .95 * math.sin(t), g * 4.15 * math.cos(t), 17.2), (c + e * 4.15 * .95 * math.sin(t), g * 4.15 * math.cos(t), 18.7)], .11, 4)
        if e * g < 0:   # a mast stayed up on each half
            m = c - e * 5.2; s.tube('white', [(m, g * 1.7, 15.9), (m, g * 1.7, 26.5)], [.55, .3], 8); [s.box('white', m, g * 1.7, z, 2.4, 2.8, .22) for z in (21.4, 24.0)]; s.tube('white', [(m, g * .2, 25.4), (m, g * 3.4, 25.4)], .12, 5); s.box('white', m, g * 1.7, 26.4, 2.6, .35, .3); s.tube('white', [(m, g * 1.7, 26.5), (m, g * 1.7, 29.5)], .1, 4)
    for x in np.r_[np.arange(-40, 41, 1.7)]:   # what the cut left hanging: bent bars and torn plate, some of it burning
        for z in (8.0, 11.4, 15.3):
            if r.random() < .55: a = r.uniform(.5, 1.7); s.tube('edge', [(x, g * .5, z), (x + r.uniform(-.5, .5), g * (.5 - .5 * a), z - r.uniform(.1, .5)), (x + r.uniform(-.8, .8), g * (.5 - .7 * a), z - r.uniform(.4, 1.6))], [.10, .08, .04], 4, cap=False)
    for x, y, z, k in ((41.8, 3.4, 8.9, 1), (42, 6.2, 8.9, 1), (40.4, 4.6, 12.3, 1), (-42, 4, 8.9, 1), (-41.8, 6.8, 8.9, 1), (-40.3, 3, 12.3, 1), (-40.4, 6.2, 12.3, 1)): person(s, 'man', x, g * y, z - .5, 1.05)

def boat(s, x, y, a, L, kind=0, z=-.2):   # a rescue boat: 0 a fast open-backed one, 1 a tug, 2 the coastguard's cutter
    B = L * (.29 if kind == 0 else .33 if kind == 1 else .19)
    with turned(s, x, y, z, a):
        w = lambda t: B / 2 * (1 - max(0, (t - .55) / .45) ** 2.2) * (.90 + .10 * min(1, t * 3)); T = np.linspace(0, 1, 26); H_ = L * (.10 if kind == 0 else .13 if kind == 1 else .095); sh = lambda t: H_ * (1 + .55 * max(0, t - .5) ** 1.5 * 2)
        R = [[(L * (t - .5), -max(.05, w(t)) * f, zz) for f, zz in ((1., sh(t)), (.80, -.3))] + [(L * (t - .5), max(.05, w(t)) * f, zz) for f, zz in ((.80, -.3), (1., sh(t)))] for t in T]; loft(s, 'hullr' if kind < 2 else 'white', R)
        dk = sg.Polygon([(L * (t - .5), -w(t) * .88) for t in T] + [(L * (t - .5), w(t) * .88) for t in T[::-1]]); s.poly('deckb', dk.buffer(0), H_ * .8, H_ + .06)
        [s.tube('hullr' if kind < 2 else 'white', [(L * (t - .5), g * w(t), sh(t) + .1) for t in T], L * .012, 5) for g in (-1, 1)]
        if kind == 0: s.box('white', L * .06, 0, H_, L * .28, B * .56, L * .15); s.box('dark', L * .06, 0, H_ + L * .085, L * .29, B * .58, L * .045); s.box('white', L * .05, 0, H_ + L * .15, L * .31, B * .62, .2); s.tube('white', [(0, 0, H_ + L * .15), (0, 0, H_ + L * .30)], .10, 5); s.box('dark', -L * .42, 0, H_ * .8, L * .10, B * .5, L * .07); s.m['bulb'].add(I1[0] * .32 + (0, 0, H_ + L * .32), I1[1])
        if kind == 1: s.box('hullr', L * .04, 0, H_, L * .42, B * .62, L * .12); s.box('white', L * .10, 0, H_ + L * .12, L * .22, B * .46, L * .12); s.box('dark', L * .10, 0, H_ + L * .17, L * .23, B * .48, L * .04); s.lathe('dark', [(L * .045, 0), (L * .04, L * .16), (L * .03, L * .16)], -L * .10, 0, H_ + L * .12, 14); s.tube('white', [(L * .04, 0, H_ + L * .24), (L * .04, 0, H_ + L * .44)], .14, 5); s.m['bulb'].add(I1[0] * .34 + (L * .04, 0, H_ + L * .45), I1[1])
        if kind == 2:
            s.box('white', L * .10, 0, H_, L * .30, B * .66, L * .062); s.box('white', L * .13, 0, H_ + L * .062, L * .17, B * .58, L * .062); s.box('dark', L * .13, 0, H_ + L * .092, L * .175, B * .60, L * .020); s.box('white', L * .13, 0, H_ + L * .124, L * .19, B * .66, .2); s.box('white', -L * .13, 0, H_, L * .10, B * .44, L * .055); s.box('hullr', -L * .27, 0, H_ + L * .02, L * .15, B * .34, L * .03); m = L * .07; s.tube('white', [(m - 1.2, 0, H_ + L * .12), (m, 0, H_ + L * .33)], .12, 4); s.tube('white', [(m + 1.2, .9, H_ + L * .12), (m, 0, H_ + L * .33)], .12, 4); s.tube('white', [(m + 1.2, -.9, H_ + L * .12), (m, 0, H_ + L * .33)], .12, 4); [s.box('white', m, 0, H_ + L * f, 1.6, 2.2, .16) for f in (.22, .28)]; rail(s, 'white', [(L * .28, -B * .30), (L * .47, -B * .05), (L * .28, B * .30)], H_ + L * .012); rail(s, 'white', [(-L * .49, -B * .40), (-L * .1, -B * .44)], H_); s.lathe('white', [(.5, 0), (.4, .9), (0, 1.1)], L * .33, 0, H_, 10)

@place
def ferry(q):
    # Homecoming: the Staten Island Ferry cut from end to end by a weapon that got away, the halves going over, and every web he has across the gap. Boats from all over the harbour round it, cars in the water. The Spirit of America: 310 feet long, 70 wide
    s = Scene(); common(s); r = rnd(818); hd = math.radians(53.); D0 = 385.
    for k, a in (('hull', dict(refl=.20)), ('lip', dict(refl=.62)), ('deck', dict(refl=.34)), ('floor', dict(refl=.42)), ('edge', dict(refl=.95, emit=.20)), ('org', dict(refl=.66)), ('inner', dict(refl=.40)), ('rib', dict(refl=.62)), ('dark', dict(refl=.03)), ('seat', dict(refl=.75)), ('roof', dict(refl=.40)), ('blue', dict(refl=.14)), ('seam', dict(refl=.24)), ('white', dict(refl=.97)), ('fun', dict(refl=.07)), ('bulb', dict(refl=1, emit=3.4)), ('man', dict(refl=.85)), ('hullr', dict(refl=.50)), ('deckb', dict(refl=.30)), ('web', dict(refl=1, emit=1.5)), ('web2', dict(refl=1, emit=.75)), ('ember', dict(refl=1, emit=1.5))): s.mat_(k, **a)
    A = U_ * math.sin(hd) + V_ * math.cos(hd); B = -(U_ * math.cos(hd) - V_ * math.sin(hd)); M0 = np.stack([A, B, Z_], 1); TH = 16.; W2 = 10.6
    def M(g, x=(0, 0, 0)):   # where a half has gone: over by TH, apart at the foot, a little wider at the near end
        t = math.radians(TH + (1.5 if g > 0 else 0)); L = np.array([[1, 0, 0], [0, math.cos(t), g * math.sin(t)], [0, -g * math.sin(t), math.cos(t)]]); y = Rz(-g * 2.7); p = Rz(0) if g > 0 else np.array([[math.cos(.022), 0, -math.sin(.022)], [0, 1, 0], [math.sin(.022), 0, math.cos(.022)]]); m = M0 @ y @ p @ L; return m, M0 @ np.array([0, g * 2.9, -1.1]) + m @ np.array([0, 0, 3.])
    at_ = lambda g, x, y, z: M(g)[0] @ np.array([x, g * y, z], float) + M(g)[1]
    for g in (1, -1):
        with moved(s, *M(g)): half(s, g, r, W2)
    for x in np.arange(-32, 33, 8.): s.lamp(*at_(1, x, 1.0, 6.6), 9); s.lamp(*at_(1, x, 1.6, 10.6), 6); s.lamp(*at_(1, x, 1.6, 14.2), 6)
    for x in (-38, 38): s.lamp(*at_(1, x, 4, 7.4), 40); s.lamp(*at_(-1, x, 4, 7.4), 60); s.lamp(*at_(-1, x, 4, 11.2), 30); s.lamp(*at_(1, x, 4, 11.2), 30)
    fire = [(1, -29, 8.4), (1, -9, 11.6), (1, 9, 8.2), (1, 27, 11.8), (-1, -20, 15.6), (-1, 20, 15.6)]
    for g, x, z in fire: s.lamp(*at_(g, x, -1.2, z + 1), 34); [s.m['ember'].add(I1[0] * r.uniform(.06, .17) * (1, 1, 2.2) + at_(g, x + r.normal(0, 2.4), r.uniform(-.2, .7), z + abs(r.normal(0, .45))), I1[1]) for _ in range(16)]
    # the webs: from deck edge to deck edge, each end fanned out where it caught hold
    def web(a, b, R=.13, k='web', fan=5):
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); d = (b - a) / L; s.tube(k, [a + (b - a) * t - Z_ * .012 * L * math.sin(math.pi * t) for t in np.linspace(0, 1, 7)], R, 5, cap=False)
        for e, f in ((a, d), (b, -d)):
            for i in range(fan): j = (i - (fan - 1) / 2) / fan; s.tube(k, [e + f * (.13 + .04 * abs(j)) * L, e + A * j * 2.2 + Z_ * r.normal(0, .25) - f * .3], [R * .75, R * .5], 4, cap=False)
    for x0, x1, k in ((-39, -34, 0), (-35.5, -39.5, 1), (-31, -24, 0), (-27.5, -31.5, 0), (-23, -25.5, 1), (-19.5, -12, 0), (-16, -20.5, 0), (-11.5, -14, 2), (-8, -6.5, 0), (7.5, 9.5, 0), (11, 5.5, 1), (15.5, 21, 0), (19, 15, 0), (23, 25.5, 2), (26, 32.5, 0), (30.5, 27.5, 0), (34, 37.5, 1), (38.5, 34, 0)):   # from roof to roof, or from a lower deck up to a roof, wherever he could get one
        web(at_(1, x0, .5, (15.9, 12.0, 8.6)[k]), at_(-1, x1, .5, 15.9), .105 if k else .125, 'web2' if k else 'web', 3 if k else 4)
    C = (at_(1, 0, 0, 14.6) + at_(-1, 0, 0, 14.6)) / 2   # and him, holding the last of them
    for g in (1, -1):
        h_ = C + B * g * 1.25 + Z_ * .75
        for i in range(4): e = at_(g, (i - 1.5) * 4.4, .5, 15.9); s.tube('web', [h_, e], [.13, .10], 5, cap=False); [s.tube('web', [e + (h_ - e) * .16, e + A * j * 1.1 + Z_ * r.normal(0, .3)], .07, 4, cap=False) for j in (-1, 0, 1)]
    # the harbour: dark swell, and white water where the boat's being swallowed
    n = 1100 if q else 1700; u0, u1, v0, v1 = -190, 120, -110, 210; uu, vv = np.meshgrid(np.linspace(u0, u1, n), np.linspace(v0, v1, n)); XX, YY = uu * U_[0] + vv * V_[0], uu * U_[1] + vv * V_[1]; xl, yl = XX * A[0] + YY * A[1], XX * B[0] + YY * B[1]; w1, w2, w3, w4 = noise2(41, 6), noise2(42, 6), noise2(43, 6), noise2(44, 5)
    dh = np.hypot(np.maximum(np.abs(xl) - 34, 0) * .9, np.maximum(np.abs(yl) - 12.5, 0)); ins = (np.abs(yl) < 5) & (np.abs(xl) < 47); lace = (1 - np.abs(w1(xl * .16 + .9 * w4(xl * .05, yl * .05), yl * .19)) * 1.9) * .62 + (1 - np.abs(w2(xl * .42, yl * .46)) * 1.7) * .38; near = np.exp(-dh / 11.) * (.85 + .5 * w3(xl * .05, yl * .06)); foam = sm(.46, .98, lace * .72 + near * .78) * sm(.03, .22, near) + .80 * near ** 2 * sm(.2, 1.1, lace) + .85 * ins * sm(.0, .8, lace)
    boats = [(-62, 26, -14, 14, 0), (-28, 56, -52, 23, 1), (-60, -24, 22, 14, 0), (37, -27.5, 149, 30, 2)]; BB = []
    for u, v, a, L, kind in boats:   # where each has come from
        x, y = UV(u, v); a_ = a + 24; f = np.array([math.cos(math.radians(a_)), math.sin(math.radians(a_))]); BB.append((x, y, a_, L, kind)); dx, dy = XX - x, YY - y; bk = -(dx * f[0] + dy * f[1]) - L * .3; cv = (18. if kind == 0 else 34.); sd = dx * -f[1] + dy * f[0] - .0026 * np.maximum(bk, 0) ** 2 * (1 if v < 0 else -1); wd = L * .13 + .05 * np.maximum(bk, 0); t = np.where(bk > 0, np.exp(-bk / (L * 2.6)), 0) * (np.exp(-((np.abs(sd) - wd) / (.45 + .018 * np.maximum(bk, 0))) ** 2) + .55 * np.exp(-(sd / wd) ** 2) * sm(.3, .95, lace)); side = np.exp(-(np.maximum(np.abs(dx * f[0] + dy * f[1]) - L * .46, 0) ** 2 + np.maximum(np.abs(dx * -f[1] + dy * f[0]) - L * .15, 0) ** 2) / 1.6); foam = np.maximum(foam, .85 * t * (.6 + .5 * lace)); foam = np.maximum(foam, .55 * side * sm(.2, .9, lace))
    foam = np.clip(foam + .10 * sm(.93, 1.12, lace + .1 * w3(xl * .03, yl * .03)), 0, 1); hgt = -.15 + .34 * w1(xl * .11, yl * .15) + .26 * w2(xl * .33, yl * .42) + .15 * w3(xl * .8, yl * 1.05) + .35 * foam * near
    s.mat_('sea', tex=(.075 + .85 * foam).astype(np.float32), spec=.16, smooth=True); i = (np.arange(n - 1)[:, None] * n + np.arange(n - 1)).reshape(-1); s.m['sea'].add(np.stack([XX, YY, hgt], 2).reshape(-1, 3), np.concatenate([np.c_[i, i + 1, i + n + 1], np.c_[i, i + n + 1, i + n]]), np.stack(np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, n)), 2).reshape(-1, 2))
    for b in BB: boat(s, *b)
    for x, y, a, z, tp in ((-53, 6, 20, -.5, 12), (-55, -9, -40, -.7, -18), (-46, 0, 70, -.9, 25)):   # cars that went in at the near end
        p = M0 @ np.array([x, y, 0]); car(s, p[0], p[1], z, a, r)
    lit, hot, z = s.shoot(C, D0, spp=14 if q else 100, key=4.6, sky=.30, sun=(.16, -.84, .50))
    pl = [(*at_(1, 33, -2, 9), 3.4, 17., 52., 34, 30, 2.6, .46, .8), (*at_(1, 8, -2, 10), 1.8, 6., 26., 9, 6, .28, .62, .5), (*at_(1, -28, -2, 9), 1.5, 5., 22., 7, 6, .26, .62, .5)]
    lit = smoke(s, lit, z, pl, 77, L=150.); v = grade(lit, hot, z, 1.25, .45)
    F_ = hero(s.px(C - Z_ * .1), 24 * v.shape[1] / W, *v.shape); v = v * (1 - .55 * np.clip(blur(F_, 3.) * 2.2, 0, 1)); v = v * (1 - F_) + F_ * 1.0
    return ring(finish(v))
def hero(c, H_, h, w):   # him from the front, arms out to both sides, hung in the middle of it all. One outline, a hundred high
    O = [(0, 100), (6, 98), (9, 91), (7, 84), (4, 80), (14, 77), (27, 75), (42, 70), (57, 63), (58, 58), (43, 62), (28, 66), (16, 66), (12, 57), (10, 46), (13, 34), (13, 20), (15, 3), (12, -1), (8, 1), (6, 18), (2, 34), (0, 41), (-3, 33), (-7, 19), (-9, 3), (-13, 0), (-16, 4), (-14, 20), (-13, 34), (-10, 46), (-12, 57), (-16, 67), (-28, 73), (-43, 80), (-57, 88), (-58, 93), (-42, 87), (-27, 81), (-14, 79), (-4, 81), (-7, 84), (-9, 91), (-6, 98)]
    p = np.array(O, float); m = len(p); t = np.linspace(0, m, m * 8, endpoint=False); i = t.astype(int); f = (t - i)[:, None]; a, b, c_, d = (p[(i + j) % m] for j in (-1, 0, 1, 2)); q = .5 * (2 * b + (c_ - a) * f + (2 * a - 5 * b + 4 * c_ - d) * f ** 2 + (3 * b - a - 3 * c_ + d) * f ** 3); q = np.c_[c[0] + q[:, 0] / 100 * H_, c[1] - (q[:, 1] - 60) / 100 * H_]
    M = np.zeros((h * 4, w * 4), np.uint8); cv2.fillPoly(M, [np.round(q * 4 * 16).astype(np.int32)], 255, cv2.LINE_AA, 4); return cv2.resize(M, (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
if __name__ == '__main__': run()
