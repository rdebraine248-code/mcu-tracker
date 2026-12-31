# Westview, for the hold on its dot in the Atlas: the empty lot with its concrete walls, the house Wanda builds on it, and the town the Hex makes round it. Drawn from the show's own frames:
# the lot from above with her car (episode 8), the green house with three small gables (episodes 8 and 9), the road into town with the water tower (episode 4), the square with the bank's dome (episodes 4 and 9).
# One unit is a metre here. The house's front looks down -y; the camera is up on a crane to its left. usage: west.py OUT [q] name…
import os, sys, math, time; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'doors'))
from kit3d import *
FOV = 56.; TAN = math.tan(math.radians(FOV / 2)); YAW = 23.; DIST, HIGH, PITCH = 36.5, 17.8, 16.
MID = np.array([.1, 3.6]); H_ = np.array([math.sin(math.radians(YAW)), math.cos(math.radians(YAW))]); R_ = np.array([H_[1], -H_[0]]); CAM = MID - H_ * DIST
CP = np.array([CAM[0], CAM[1], HIGH]); CD = np.array([H_[0] * math.cos(math.radians(PITCH)), H_[1] * math.cos(math.radians(PITCH)), -math.sin(math.radians(PITCH))])
W = lambda u, d: CAM + H_ * d + R_ * u   # u metres right of the view's middle, d metres off
Z = lambda a: rot(a, 'z')
def lin(h): h = h.lstrip('#'); return [((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 if int(h[i:i + 2], 16) > 10 else int(h[i:i + 2], 16) / 255 / 12.92 for i in (0, 2, 4)]
# ---- what things are made of: era 'lot' (the real, tired town under a grey sky) or 'hex' (hers) ----
def laps(n, k, d=.30, wear=0., seed=1):   # clapboard: k boards to a tile, a thin shadow under each
    v = (np.arange(n) / n * k) % 1; r = 1 - d * np.exp(-((1 - v) / .10) ** 2) - .06 * v; a = np.repeat(r[:, None], n, 1); return np.clip(a - wear * np.clip(noise(n, 7, seed, 1, 1) - .45, 0, 1), .1, 1.1).astype(np.float32)
def shingles(n, k, seed=2, d=.32, c=.22):   # rows of shingles, each its own shade
    r = rnd(seed); h = n // k; a = np.zeros((h * k, n), np.float32)   # whole rows only, or the tile's edge shows as a black line
    for i in range(k):
        x = r.integers(0, 12); w = r.integers(int(h * .9), int(h * 1.7), 200); s = np.repeat(r.uniform(1 - c, 1, 200), w)[x:x + n]; a[i * h:(i + 1) * h] = s * (1 - d * np.exp(-(np.linspace(1, 0, h)[:, None] / .16) ** 2)); j = np.cumsum(w) - x; j = j[(j > 0) & (j < n - 1)]; a[i * h:(i + 1) * h, j] *= .7
    return a
def brick(n, k, seed=3, m=.80):   # k rows
    r = rnd(seed); h = n // k; w = n // max(2, k // 3); a = np.full((n, n), m, np.float32)
    for i in range(k):
        for j in range(-1, n // w + 2): x = j * w + (i % 2) * w // 2; g = max(1, h // 9); a[i * h + g:(i + 1) * h, max(0, x + g):max(0, x + w)] = r.uniform(.50, .74)
    return a
def materials(s, era):
    hx = era == 'hex'; M = s.mat; tarmac = np.clip(.62 + .22 * noise(1024, 5, 5) + .45 * (noise(1024, 10, 25, 16, 16, .9) - .4), .2, 1.1); wa = noise(1024, 5, 26); cr = np.abs(noise(1024, 6, 27, 1, 1, .6) - .5); tarmac = np.where((cr < .0035 + .004 * (wa - .4)) & (wa > .45), tarmac * .55, tarmac).astype(np.float32); n5, n6 = noise(1024, 9, 5), noise(1024, 9, 6, 2, 2)
    M('side', lin('#a3ad97'), .55, tex=laps(512, 5, .34), uv=.9, bump=laps(512, 5, .6), bs=.02)                      # her house: sage green boards
    M('white', lin('#ece8de'), .45); M('roof', lin('#6b676d'), .8, tex=shingles(1024, 24), uv=4.2)
    M('stone', lin('#77716c'), .8, tex=.35 + .75 * noise(512, 6, 8, 3, 3, .7), uv=1.6); M('brick', lin('#b08472'), .75, tex=brick(512, 12) * 1.25, uv=.95); M('step', lin('#86564b'), .7, tex=brick(512, 8) * 1.3, uv=.9); M('door', lin('#4a2c20'), .35)
    M('glass', lin('#141a20'), .06, spec=.9); M('curt', lin('#b9b4a8'), .8); M('dark', lin('#1b1a1a'), .5); M('iron', lin('#22262a'), .4, .3)
    M('globe', lin('#f4f1ea'), .3); M('clay', lin('#a8573d'), .7)
    if hx:
        fine = noise(1024, 10, 12, 9, 9, .85); M('lawn', lin('#7b8c4e'), .95, tex=np.clip(.42 + .42 * n5 + .70 * (fine - .25), .15, 1.3), uv=7., bump=fine, bs=.05); M('walk', lin('#cbc6ba'), .8, tex=np.clip(.86 + .2 * n6, 0, 1.1), uv=5.); M('road', lin('#7f7f7b'), .85, tex=np.clip(tarmac * .55 + .42, 0, 1.1), uv=11.); M('field', lin('#7e8d54'), .95, tex=np.clip(.6 + .6 * n5, .2, 1.25), uv=60.)
    else:
        straw = np.clip(.35 + .9 * noise(1024, 10, 11, 3, 3, .75), .15, 1.3); M('lawn', lin('#8a765a'), .95, tex=straw, uv=6., bump=straw, bs=.06); M('walk', lin('#a19c92'), .85, tex=np.clip(.55 + .6 * n6, 0, 1.1), uv=5.); M('road', lin('#7c7a77'), .9, tex=tarmac, uv=11.); M('field', lin('#8b805e'), .95, tex=np.clip(.45 + .8 * n5, .2, 1.3), uv=60.)
        M('conc', lin('#a7a298'), .85, tex=np.clip(.45 + .75 * noise(512, 8, 13, 2, 1, .7), .2, 1.1), uv=1.7); M('fence', lin('#20252b'), .6); M('board', lin('#7d6355'), .8, tex=np.clip(.6 + .5 * noise(256, 6, 14, .5, 6), 0, 1.1), uv=1.4); M('gravel', lin('#a49a8c'), .95, tex=np.clip(.35 + .85 * noise(1024, 10, 15, 8, 8, .9), .1, 1.2), uv=5.)
        for i, c in enumerate(('#b0976a', '#94805a', '#84805a')): M(f'weed{i}', lin(c), .9)
    G = ('#55703a', '#6c8344', '#48633a', '#83934f') if hx else ('#47562f', '#5c6238', '#3a4a2c', '#7b6f40')
    for i, c in enumerate(G): M(f'leaf{i}', lin(c), .6, spec=.3)
    M('fir', lin('#4a6349' if hx else '#36493a'), .7, spec=.3); M('bark', lin('#6b5a49'), .9); M('hedge', lin('#4d6b3a' if hx else '#3c4a2a'), .7, spec=.3); M('rose', lin('#e58aa0'), .6)
    P = ('#f6f1e4', '#f3dc92', '#a9d3dd', '#f0b9a0', '#bcd8a8', '#e9e2d2', '#d8a1a6', '#b7c4e0') if hx else ('#b9b6ae', '#a9a79b', '#98a0a2', '#b0a79c', '#9ca193', '#bdb9b0', '#a49a94', '#a3a8ac')
    for i, c in enumerate(P): M(f'w{i}', lin(c), .6, tex=laps(256, 5, .30, 0 if hx else .5, 30 + i), uv=1.1)
    for i, c in enumerate(('#6b5f5c', '#5a6470', '#7a4f45', '#6d6a63') if hx else ('#565457', '#4d5257', '#5a4f4b', '#5d5b57')): M(f'r{i}', lin(c), .85, tex=shingles(512, 12, 40 + i), uv=3.4)
    M('trim', lin('#fbf8ef' if hx else '#c9c6bd'), .5); M('sand', lin('#e6d9bd' if hx else '#b4aa98'), .7, tex=np.clip(.82 + .25 * n6, 0, 1.1), uv=8.); M('dome', lin('#c9bfa4' if hx else '#9d978a'), .6); M('tar', lin('#8b8478' if hx else '#6a6762'), .9)
    for i, c in enumerate(('#b0604a', '#c58a68', '#96503f', '#d1b590') if hx else ('#7d5548', '#8c7462', '#6d4a40', '#978873')): M(f'b{i}', lin(c), .8, tex=brick(512, 16, 50 + i, .9) * 1.3, uv=1.6)
    M('aw0', lin('#d9544a' if hx else '#7c5a54'), .7); M('aw1', lin('#3f8f86' if hx else '#5a6b67'), .7); M('tank', lin('#eef0ea' if hx else '#b9b4a9'), .4); M('ink', lin('#c9443b' if hx else '#5d6a6c'), .5); M('cop', lin('#7fb09c' if hx else '#73867d'), .6); M('sign', lin('#f0c64f' if hx else '#7d8a5d'), .5)
    M('red', lin('#a3142a'), .22, .25, .8, clear=1.); M('tyre', lin('#16161a'), .7); M('chrome', lin('#c9ccd0'), .18, .9); M('lampw', lin('#f6f2e8'), .2); M('tail', lin('#7c0d14'), .2)
# ---- parts ----
def frame(s, k, x0, x1, z0, z1, w, y0, y1, bv=.012):   # a frame of four boards
    s.box(k, x0, x0 + w, y0, y1, z0, z1, bv); s.box(k, x1 - w, x1, y0, y1, z0, z1, bv); s.box(k, x0 + w, x1 - w, y0, y1, z0, z0 + w, bv); s.box(k, x0 + w, x1 - w, y0, y1, z1 - w, z1, bv)
def window(s, x0, x1, z0, z1, y, nx=3, nz=4, curtain=True, M=None, at=(0, 0, 0), sill=True):   # glass in a white frame on a wall at y, two sashes, bars, curtains drawn back behind it
    B = lambda k, *a, bv=.01: s.box(k, *a, bv, M, at); B('glass', x0, x1, y - .015, y + .02, z0, z1, bv=.002); w = .12
    for a in ((x0 - w, x0, z0 - w, z1 + w), (x1, x1 + w, z0 - w, z1 + w), (x0, x1, z1, z1 + w), (x0, x1, z0 - w, z0)): B('white', a[0], a[1], y - .07, y + .02, a[2], a[3])
    if sill: B('white', x0 - w - .05, x1 + w + .05, y - .15, y + .02, z0 - w - .05, z0 - w + .03)
    if curtain:
        e = (x1 - x0) * .36
        for a, b in ((x0, x0 + e), (x1 - e, x1)):
            for q in range(4): B('curt', a + (b - a) * q / 4 + .004, a + (b - a) * (q + .97) / 4, y - .022 - .006 * (q % 2), y - .010, z0, z1, bv=.004)
        B('curt', x0, x1, y - .026, y - .012, z1 - (z1 - z0) * .13, z1, bv=.004)
    m = (z0 + z1) / 2; B('white', x0, x1, y - .055, y, m - .03, m + .03); [B('white', x0 + (x1 - x0) * i / nx - .014, x0 + (x1 - x0) * i / nx + .014, y - .040, y, z0, z1, bv=.004) for i in range(1, nx)]; [B('white', x0, x1, y - .040, y, z0 + (z1 - z0) * i / nz - .014, z0 + (z1 - z0) * i / nz + .014, bv=.004) for i in range(1, nz) if i * 2 != nz]
def slab(s, k, P, t, M=None, at=(0, 0, 0)):   # a flat board with corners P (going round), t thick, standing out along its own face
    P = np.asarray(P, float); n = np.cross(P[1] - P[0], P[2] - P[0]); n = n / np.linalg.norm(n) * t; V = np.r_[P, P + n]; m = len(P); F = [(0, i, i + 1) for i in range(1, m - 1)] + [(m, m + i + 1, m + i) for i in range(1, m - 1)]
    for i in range(m): j = (i + 1) % m; F += [(i, i + m, j + m), (i, j + m, j)]
    s.add(k, V, F, M, at)
X0, X1, DEEP, F0, F1, EV = -6.8, 6.8, 8.4, .45, 3.05, 5.55; fx = lambda f: X0 + (X1 - X0) * f; RY, RZ = 4.2, 8.35
def walls(s, full=True):   # her house. full: closed up. Otherwise what's standing before the front and the roof are on: floors, back and side walls, the stairs
    B = s.box; o = .0
    B('stone', X0, X1, 0, DEEP, -.1, F0, .02)
    if full:
        px0, px1 = fx(.262), fx(.622); d = 1.7   # the porch is cut into the ground floor
        for a, b in ((X0, px0), (px1, X1)): B('side', a, b, 0, DEEP, F0, F1, .01); B('stone', a - .02, b + .02, -.05, .3, 0, F0 + .32, .03); B('white', a - .02, b + .02, -.08, .1, F0 + .32, F0 + .40, .01)
        B('stone', px0, px1, d, d + .3, F0, F1, .01); B('white', px0, px1, -.02, d, F1 - .12, F1, .01); B('step', px0 - .1, px1 + .1, -.25, d, 0, F0, .02); B('step', px0 + .5, px1 - .6, -.65, 0, 0, F0 * .66, .02); B('step', px0 + .3, px1 - .4, -1.05, 0, 0, F0 * .33, .02)
        for f in (.262, .345, .515, .622): c = fx(f); B('white', c - .10, c + .10, -.10, .10, F0, F1, .015); B('white', c - .15, c + .15, -.15, .15, F0, F0 + .16, .015); B('white', c - .15, c + .15, -.15, .15, F1 - .34, F1 - .2, .015)
        c = fx(.43); B('door', c - .52, c + .52, d - .06, d, F0, F0 + 2.12, .01); frame(s, 'white', c - .66, c + .66, F0, F0 + 2.26, .13, d - .08, d); s.plate('glass', sg.Point(c, F0 + 1.45).buffer(.24), d - .075, d - .05, 0); [B('glass', c + q - .15, c + q + .15, d - .05, d - .02, F0 + .5, F0 + 2.1, .004) for q in (-.95, .95)]
        window(s, fx(.10), fx(.187), F0 + .72, F0 + 2.22, 0); window(s, fx(.905), fx(.975), F0 + .72, F0 + 2.22, 0)
        bx0, bx1, by = fx(.672), fx(.832), -.62   # the bay
        for k, z0, z1 in (('stone', 0, F0 + .35), ('white', F0 + .35, F0 + .62), ('white', F0 + 2.25, F1)): s.add(k, [(bx0, 0, z0), (bx0 + .5, by, z0), (bx1 - .5, by, z0), (bx1, 0, z0), (bx0, 0, z1), (bx0 + .5, by, z1), (bx1 - .5, by, z1), (bx1, 0, z1)], [(0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5), (2, 3, 7), (2, 7, 6), (4, 5, 6), (4, 6, 7)])
        window(s, bx0 + .62, bx1 - .62, F0 + .74, F0 + 2.13, by, 2, 2); q = math.degrees(math.atan2(-by, .5)); L = math.hypot(.5, by)
        window(s, .13, L - .13, F0 + .74, F0 + 2.13, 0, 1, 4, False, Z(-q), (bx0, 0, 0), False); window(s, .13, L - .13, F0 + .74, F0 + 2.13, 0, 1, 4, False, Z(q), (bx1 - .5, by, 0), False)
        B('side', X0, X1, 0, DEEP, F1, EV - .10, .01)
        for f, w, z in ((.055, .92, 1.42), (.265, .92, 1.42), (.435, .86, .86), (.685, .92, 1.42), (.935, .92, 1.42)): c = fx(f); window(s, c - w / 2, c + w / 2, EV - .42 - z, EV - .42, 0, 3, 4 if z > 1 else 2)
        e = 1.25; lo, hi = F1 - .12, F1 + .52   # the lower roof, right along the front
        slab(s, 'roof', [(X0 - .35, -e, lo), (X1 + .7, -e, lo), (X1 + .7, 0, hi), (X0 - .35, 0, hi)], .09); B('white', X0 - .37, X1 + .72, -e - .06, -e + .05, lo - .14, lo + .05, .01); B('white', X0 - .3, X1 + .6, -e, 0, lo - .12, lo - .07, .01); [slab(s, 'white', [(x, -e, lo - .1), (x, 0, lo - .1), (x, 0, hi)], .05) for x in (X0 - .36, X1 + .66)]
        oh = .42; T = RZ; m = (T - EV) / RY; ez = EV - oh * m * .5   # the big roof
        slab(s, 'roof', [(X0 - .4, -oh, ez), (X1 + .4, -oh, ez), (X1 + .4, RY, T), (X0 - .4, RY, T)], .10); slab(s, 'roof', [(X1 + .4, DEEP + oh, ez), (X0 - .4, DEEP + oh, ez), (X0 - .4, RY, T), (X1 + .4, RY, T)], .10); B('white', X0 - .42, X1 + .42, -oh - .06, -oh + .06, ez - .17, ez + .06, .01); B('white', X0 - .35, X1 + .35, -oh, .02, ez - .13, ez - .05, .01)
        for x in (X0, X1): s.add('side', [(x, 0, EV), (x, DEEP, EV), (x, RY, T - .02)], [(0, 1, 2)]); q = .42 if x > 0 else -.42; [slab(s, 'white', [(x + q, a, ez - .14), (x + q, RY, T - .16), (x + q, RY, T + .08), (x + q, a, ez + .08)], .05 if x > 0 else -.05) for a in ((-oh, DEEP + oh) if x > 0 else (-oh,))]
        for y in (2.0, 6.4): [window(s, -.5, .5, z, z + 1.4, 0, 3, 4, True, Z(-90), (X0, y, 0)) for z in (F0 + .75, F1 + .8)]
        for f in (.055, .265, .685):   # the three small gables, each with a round ornament
            c, w, t, y = fx(f) + (.35 if f < .1 else 0), .78, EV + 1.62, -.18; b = EV + .08; yb = (t - ez) / m
            s.plate('side', sg.Polygon([(c - w, b), (c + w, b), (c, t - .12)]), y, y + .1, 0); s.ring('white', .17, .035, 40, 10, at=(c, y - .01, b + .52)); s.plate('curt', sg.Point(c, b + .52).buffer(.16), y - .02, y, 0); [s.box('white', -.015, .015, y - .035, y - .015, -.16, .16, .002, rot(a, 'y'), (c, 0, b + .52)) for a in (0, 45, 90, 135)]
            for sx in (-1, 1):
                a, z = np.array([c + sx * (w + .16), b - .14]), np.array([c, t + .10]); slab(s, 'roof', [(a[0], y - .14, a[1]), (z[0], y - .14, z[1]), (z[0], yb, z[1]), (a[0], (a[1] - ez) / m, a[1])][::sx], .06); s.plate('white', sg.LineString([(a[0], a[1] - .05), (z[0], z[1] - .08)]).buffer(.085, cap_style='flat'), y - .15, y - .02, .01)
            B('white', c - w - .1, c + w + .1, y - .1, y + .02, b - .10, b + .02, .01)
        cx, cy = X0 - .42, 3.1; B('brick', cx - .46, cx + .40, cy - .7, cy + .7, -.1, 4.4, .02); B('brick', cx - .40, cx + .36, cy - .5, cy + .5, 4.3, 9.9, .02); [B('brick', cx - .40 - q, cx + .36 + q, cy - .5 - q, cy + .5 + q, z, z + .16, .02) for q, z in ((.06, 9.0), (.07, 9.62), (.13, 9.78))]; [s.turn('clay', [(0, 0), (.13, 0), (.15, .06), (.12, .1), (.12, .5), (.15, .52), (.15, .62), (.10, .62), (.09, .2), (0, .2)], 24, rot(-90, 'x') @ np.diag([1, -1, 1.]) if False else np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), (cx - .02, cy + q, 9.9)) for q in (-.24, .24)]
        B('side', X1, X1 + 6.2, 1.6, 8.0, 0, 2.75, .01); gm = .42; slab(s, 'roof', [(X1, .9, 2.62), (X1 + 6.7, .9, 2.62), (X1 + 6.7, 4.8, 4.4), (X1, 4.8, 4.4)], .09); slab(s, 'roof', [(X1 + 6.7, 8.6, 2.62), (X1, 8.6, 2.62), (X1, 4.8, 4.4), (X1 + 6.7, 4.8, 4.4)], .09); B('white', X1, X1 + 6.75, .84, .95, 2.44, 2.66, .01); s.add('side', [(X1 + 6.2, 1.6, 2.7), (X1 + 6.2, 8, 2.7), (X1 + 6.2, 4.8, 4.3)], [(0, 1, 2)])
        g0, g1 = X1 + .8, X1 + 5.6; B('white', g0, g1, 1.52, 1.62, .02, 2.3, .01); frame(s, 'white', g0 - .16, g1 + .16, -.05, 2.46, .16, 1.46, 1.62)
        for i in range(8):
            for j in range(4): a = g0 + .06 + (g1 - g0 - .06) * i / 8; frame(s, 'white', a, a + (g1 - g0) / 8 - .06, .08 + j * .55, .08 + j * .55 + .49, .05, 1.49, 1.53, .006); j == 3 and B('glass', a + .06, a + (g1 - g0) / 8 - .12, 1.50, 1.525, .08 + j * .55 + .08, .08 + j * .55 + .41, .002)
    else:
        t = .18; B('floor', X0 + .05, X1 - .05, .05, DEEP - .05, F0, F0 + .05, .005); B('floor', X0 + .05, X1 - .05, 3.6, DEEP - .05, F1, F1 + .12, .01); B('white', X0 + .05, X1 - .05, 3.5, 3.62, F1 - .16, F1 + .14, .01)
        for x in (X0, X1 - t): B('side' if x < 0 else 'pap', x, x + t, .1, DEEP, F0, EV, .01)
        B('pap', X0 + t, X0 + t + .03, .1, DEEP, F0 + .06, F1 - .1, .004); B('pap2', X0 + t, X0 + t + .03, 3.6, DEEP, F1 + .12, EV, .004); B('pap', X0, X1, DEEP - t, DEEP, F0, F1, .01); B('pap2', X0, X1, DEEP - t, DEEP, F1 + .12, EV, .01)
        for x in (fx(.33), fx(.66)): B('pap', x - .06, x + .06, 3.6, DEEP - t, F0, F1, .01); B('pap2', x - .06, x + .06, 3.6, DEEP - t, F1 + .12, EV, .01); B('white', x - .08, x + .08, 3.52, 3.66, F0, EV, .01)
        for f in (.14, .47, .82):
            c = fx(f); window(s, c - .6, c + .6, F0 + .85, F0 + 2.2, DEEP - t - .02); window(s, c - .5, c + .5, F1 + .85, EV - .45, DEEP - t - .02)
        for z, y in ((F0, 3.6), (F1 + .12, 3.6)): pass
        sx, n = fx(.44), 13; h = (F1 + .12 - F0 - .05) / n   # the stairs, up to the landing
        for i in range(n): B('white', sx - .5, sx + .5, 3.7 - (n - i) * .25 + .9, 3.7 - (n - i) * .25 + 1.2, F0 + .05, F0 + .05 + h * (i + 1) - .04, .006); B('floor', sx - .54, sx + .54, 3.7 - (n - i) * .25 + .86, 3.7 - (n - i) * .25 + 1.2, F0 + .05 + h * (i + 1) - .04, F0 + .05 + h * (i + 1), .006)
        for q in (-.52, .52):
            a, b = np.array([sx + q, 3.7 - n * .25 + 1.0, F0 + .05 + h]), np.array([sx + q, 4.7, F1 + .1]); s.pipe('floor', a + (0, 0, .92), b + (0, 0, .92), .04, 12); [s.pipe('white', a + (b - a) * i / 16, a + (b - a) * i / 16 + (0, 0, .9), .018, 8) for i in range(17)]; s.box('floor', a[0] - .07, a[0] + .07, a[1] - .07, a[1] + .07, F0, a[2] + 1.15, .015)
        [s.pipe('white', (x, 3.62, F1 + .12), (x, 3.62, F1 + 1.02), .02, 8) for x in np.arange(X0 + .3, X1 - .2, .22) if abs(x - sx) > .6]; [B('floor', a, b, 3.58, 3.66, F1 + 1.0, F1 + 1.07, .01) for a, b in ((X0 + .2, sx - .55), (sx + .55, X1 - .2))]
        c = fx(.17); B('sofa', c - 1.15, c + 1.15, 5.6, 6.5, F0 + .2, F0 + .5, .06); B('sofa', c - 1.15, c + 1.15, 6.3, 6.65, F0 + .3, F0 + 1.05, .08); [B('sofa', c + q - .13, c + q + .13, 5.6, 6.6, F0 + .2, F0 + .75, .06) for q in (-1.15, 1.15)]; B('door', c - .6, c + .6, 4.3, 4.9, F0 + .36, F0 + .42, .01); [B('door', c + i, c + i + .06, 4.35, 4.42, F0 + .05, F0 + .38, .01) for i in (-.55, .5)]
        c = fx(.86); s.turn('door', [(0, .72), (.75, .72), (.75, .78), (0, .78)], 48, np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), (c, 5.6, F0)); s.pipe('door', (c, 5.6, F0), (c, 5.6, F0 + .74), .07, 16); [(B('door', c + x - .22, c + x + .22, 5.6 + y - .22, 5.6 + y + .22, F0 + .42, F0 + .47, .01), B('door', c + x - .22, c + x + .22, 5.6 + y * 1.25 - .03, 5.6 + y * 1.25 + .03, F0 + .47, F0 + 1.0, .01) if x == 0 else B('door', c + x * 1.22 - .03, c + x * 1.22 + .03, 5.38, 5.82, F0 + .47, F0 + 1.0, .01)) for x, y in ((0, 1.), (1., 0), (-1., 0))]
        for x, y, z in ((fx(.31), 6.6, F0), (fx(.70), 7.3, F0), (fx(.12), 7.2, F1 + .12), (fx(.8), 7.2, F1 + .12)): s.pipe('door', (x, y, z), (x, y, z + 1.35), .025, 10); s.turn('shade', [(.22, 1.3), (.13, 1.66)], 32, np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]]), (x, y, z))
        for f in (.16, .84): c = fx(f); B('white', c - .75, c + .75, 5.7, 7.9, F1 + .4, F1 + .75, .06); B('sofa', c - .78, c + .78, 5.65, 7.2, F1 + .5, F1 + .8, .06); B('door', c - .8, c + .8, 7.95, 8.05, F1 + .12, F1 + 1.5, .02)
def inner(s): s.mat('floor', lin('#9a6a43'), .4, tex=np.clip(.75 + .3 * np.repeat(rnd(9).uniform(0, 1, (16, 1)).astype(np.float32), 32, 0).repeat(512, 1) * noise(512, 7, 9, .4, 4), 0, 1.1), uv=1.6); s.mat('pap', lin('#cdbd97'), .8); s.mat('pap2', lin('#b9c3bd'), .8); s.mat('sofa', lin('#5f8a84'), .8); s.mat('shade', lin('#fff0d0'), .6, emit=(3.2, 2.3, 1.2))
UPZ = np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]])   # stands a turned shape on its end
def loft(s, k, S_, M=None, at=(0, 0, 0), cap=True):   # a skin over rings of points, each the same number, one behind another
    n = len(S_[0]); V = np.concatenate(S_); m = len(S_); i = (np.arange(m - 1)[:, None] * n + np.arange(n)).ravel(); j = (np.arange(m - 1)[:, None] * n + (np.arange(n) + 1) % n).ravel(); F = [np.c_[i, j, j + n], np.c_[i, j + n, i + n]]
    if cap: F += [np.array([(0, a, a + 1) for a in range(1, n - 1)]), np.array([((m - 1) * n, (m - 1) * n + a + 1, (m - 1) * n + a) for a in range(1, n - 1)])]
    s.add(k, V, np.concatenate(F), M, at)
def car(s, M, at):   # her red sedan, nose down +y: a skin over its own cross-sections, glass set in, four wheels
    t = np.linspace(0, 2 * np.pi, 48, endpoint=False); f = lambda c, p: np.sign(c) * np.abs(c) ** p
    ys = np.array([-2.46, -2.40, -2.2, -1.7, -1.2, -.6, 0, .6, 1.2, 1.7, 2.1, 2.36, 2.46]); w = np.interp(ys, [-2.46, -2.40, -2.1, -1, 1, 2.0, 2.36, 2.46], [.62, .74, .88, .93, .93, .87, .72, .52]); top = np.interp(ys, [-2.46, -2.3, -1.6, -.9, .9, 1.3, 2.1, 2.46], [.92, 1.04, 1.08, 1.0, .98, .97, .86, .66]); bot = np.interp(ys, [-2.46, -2.2, -1.5, 1.6, 2.2, 2.46], [.42, .28, .22, .22, .24, .34])
    loft(s, 'red', [np.c_[a * f(np.cos(t), .55), np.full(48, y), (u + b) / 2 + (u - b) / 2 * f(np.sin(t), .62)] for y, a, u, b in zip(ys, w, top, bot)], M, at)
    yr = np.array([-1.85, -1.42, -.98, -.35, .22, .72, 1.12]); hr = np.array([1.0, 1.33, 1.49, 1.53, 1.48, 1.24, 1.0]); wr = np.array([.74, .76, .77, .77, .77, .79, .82])
    q = lambda g: [np.c_[(a + g - (0 if h < 1.1 else .0)) * f(np.cos(t), .7) * np.interp(np.sin(t), [-1, 0, 1], [1.12, 1.06, .86]), np.full(48, y), .92 + (h - .92 + g) * np.clip(f(np.sin(t), .7), -.2, 1)] for y, h, a in zip(yr, hr, wr)]
    loft(s, 'glass', q(0), M, at); R = q(.012)
    loft(s, 'red', [r[(t > .16 * np.pi) & (t < .84 * np.pi)] for r in R[2:5]], M, at)   # the roof, then its posts
    for i, y0, y1 in ((0, -1.88, -.96), (1, .20, 1.15)):
        for sx in (-1, 1):
            a = [np.interp(np.linspace(0, 1, 9), [0, 1], [y0, y1]), None]; P = [np.array([sx * np.interp(y, yr, wr) * np.interp(z, [0, 1], [1.03, .90]), y, np.interp(y, yr, hr) - .01]) for y, z in zip(a[0], np.linspace(1, 0, 9) if i else np.linspace(0, 1, 9))]; V = np.array([p + d for p in P for d in ((-.07 * sx, 0, .04), (.06 * sx, 0, -.08))]); s.add('red', V, [(2 * j, 2 * j + 1, 2 * j + 3) for j in range(8)] + [(2 * j, 2 * j + 3, 2 * j + 2) for j in range(8)], M, at)
    for y in (-1.42, 1.46):
        for sx in (-1, 1): T = M @ np.array([[0, -sx, 0], [1, 0, 0], [0, 0, 1.]]); o = np.asarray(at) + M @ np.array([sx * .93, y, .335]); s.turn('tyre', [(0, -.02), (.24, -.02), (.33, .0), (.335, .20), (0, .2)], 40, T, o); s.turn('chrome', [(0, -.045), (.05, -.045), (.07, -.03), (.21, -.028), (.225, -.02)], 40, T, o); [s.box('tyre', -.028, .028, -.034, -.02, .09, .20, .004, T @ rot(a, 'y'), o) for a in range(0, 360, 36)]
    for sx in (-1, 1): s.box('lampw', sx * .42, sx * .78, 2.26, 2.40, .62, .74, .03, M, at); s.box('tail', sx * .46, sx * .80, -2.46, -2.32, .74, .88, .03, M, at)
    s.box('dark', -.42, .42, 2.36, 2.475, .46, .62, .02, M, at); s.box('lampw', -.26, .26, -2.485, -2.43, .60, .74, .006, M, at)
def lampost(s, x, y, h=3.4): s.turn('iron', [(0, 0), (.16, 0), (.15, .25), (.08, .4), (.055, .9), (.045, h - .3), (.09, h - .22), (.09, h - .12), (.05, h - .1), (0, h - .1)], 20, UPZ, (x, y, 0)); s.blobs('globe', [(x, y, h + .12)], [(.24, .24, .25)], 10)
def bush(s, k, C, R, m, size, seed): s.leaves(k, C, R, m, size, seed); s.blobs('bark' if k != 'hedge' else 'hedge', C, np.asarray(R) * .74, 7)
def trees(s):   # crowns to stand about by the hundred: near ones close-leaved, far ones coarser
    r = rnd(71)
    for i in range(5):
        for nm, n, m, z in (('tree', 15, 700, .175), ('near', 44, 1500, .12)):
            g = s.group(f'{nm}{i}'); h = 8.5; u = r.normal(size=(n, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True); C = np.array([0, 0, h * .62]) + u * np.array([2.5, 2.5, 2.7]) * r.uniform(.45, 1.05, (n, 1)); a = (1.55 if nm == 'tree' else 1.08) * r.uniform(.75, 1.25, (n, 1)); R = a * np.array([1, 1, .82]); q = r.integers(0, 2, n)
            for k in (0, 1): (q == k).any() and bush(g, f'leaf{(i + k) % 4}', C[q == k], R[q == k], m, z, 80 + i * 7 + k)
            g.pipe('bark', (0, 0, -.3), (0, 0, h * .5), .22, 12, .13)
    for i in range(3):   # firs: branches at every height, each its own length, hanging a little
        g = s.group(f'fir{i}'); h = 12.5; n = 260; z = 1.0 + (h - 1.3) * r.uniform(0, 1, n) ** 1.35; w = (2.75 * (1 - z / h) ** .85 + .12) * r.uniform(.72, 1.12, n); a = np.arange(n) * 2.39996 + r.uniform(-.3, .3, n); C, R = [], []
        for zz, ww, aa in zip(z, w, a):
            for f in (.35, .62, .86) if ww > .8 else (.6,): C.append((ww * f * math.cos(aa), ww * f * math.sin(aa), zz - .22 * ww * f * f)); R.append((.17 * ww + .12, .17 * ww + .12, .07 * ww + .09))
        g.leaves('fir', C, R, 46, .17, 90 + i, .1); g.blobs('fir', [(0, 0, q) for q in np.arange(1.4, h - .6, .5)], [(1.25 * (1 - q / h) + .05,) * 2 + (.5,) for q in np.arange(1.4, h - .6, .5)], 6); g.pipe('bark', (0, 0, -.3), (0, 0, h - .3), .20, 10, .03)
def home(s, nm, w, d, fl, col, rf, porch, hip=False, cross=False):   # one of the town's own houses
    g = s.group(nm); E = 2.75 * fl + .4; B = g.box; k = f'w{col}'; T = E + d * .36; B(k, -w / 2, w / 2, 0, d, 0, E, .02); B('trim', -w / 2 - .03, w / 2 + .03, -.03, d + .03, -.1, .4, .02); q = .45; b = E - .12
    if hip: a = d / 2; P = [(-w / 2 - q, -q, b), (w / 2 + q, -q, b), (w / 2 + q, d + q, b), (-w / 2 - q, d + q, b), (-w / 2 + a, d / 2, T), (w / 2 - a, d / 2, T)]; g.add(f'r{rf}', P, [(0, 1, 5), (0, 5, 4), (1, 2, 5), (2, 3, 4), (2, 4, 5), (3, 0, 4)])
    else:
        slab(g, f'r{rf}', [(-w / 2 - q, -q, b), (w / 2 + q, -q, b), (w / 2 + q, d / 2, T), (-w / 2 - q, d / 2, T)], .1); slab(g, f'r{rf}', [(w / 2 + q, d + q, b), (-w / 2 - q, d + q, b), (-w / 2 - q, d / 2, T), (w / 2 + q, d / 2, T)], .1); [g.add(k, [(x, 0, E), (x, d, E), (x, d / 2, T)], [(0, 1, 2)]) for x in (-w / 2, w / 2)]
    B('trim', -w / 2 - q, w / 2 + q, -q - .06, -q + .04, b - .2, b + .05, .01); B('trim', -w / 2 - q, w / 2 + q, d + q - .04, d + q + .06, b - .2, b + .05, .01)
    if cross: c, v = -w * .22, w * .24; t = E + v * .95; g.plate(k, sg.Polygon([(c - v, E - .1), (c + v, E - .1), (c, t)]), -.12, .1, 0); [slab(g, f'r{rf}', [(c + x * (v + .3), -.5, E - .22), (c, -.5, t + .1), (c, d / 2, t + .1), (c + x * (v + .3), d / 2 * .4, E - .22)][::x], .08) for x in (-1, 1)]; B('glass', c - .35, c + .35, -.16, -.1, E + .15, E + .95, .003); frame(g, 'trim', c - .45, c + .45, E + .05, E + 1.05, .1, -.2, -.1)
    n = max(2, int(w / 2.6))
    for f in range(fl):
        for i in range(n):
            x = -w / 2 + w * (i + .5) / n; z = .4 + 2.75 * f + .85
            if f == 0 and i == n // 2: B('door', x - .5, x + .5, -.05, .02, .4, 2.5, .01); frame(g, 'trim', x - .62, x + .62, .4, 2.62, .12, -.07, .02); continue
            B('glass', x - .45, x + .45, -.03, .02, z, z + 1.4, .003); frame(g, 'trim', x - .57, x + .57, z - .12, z + 1.52, .12, -.07, .02); B('trim', x - .45, x + .45, -.05, 0, z + .67, z + .73, .005)
        for y in (d * .28, d * .72):
            for x, a in ((-w / 2, -90), (w / 2, 90)): z = .4 + 2.75 * f + .85; M = Z(a); g.box('glass', -.45, .45, -.03, .02, z, z + 1.4, .003, M, (x, y, 0)); frame_(g, M, (x, y, 0), z)
    if porch:
        p = 1.9; slab(g, f'r{rf}', [(-w / 2 - .2, -p, 2.75), (w / 2 + .2, -p, 2.75), (w / 2 + .2, .0, 3.25), (-w / 2 - .2, .0, 3.25)], .08); B('trim', -w / 2 - .2, w / 2 + .2, -p - .05, -p + .05, 2.58, 2.8, .01); B('trim', -w / 2, w / 2, -p, 0, .1, .4, .01); [B('trim', x - .08, x + .08, -p + .02, -p + .18, .4, 2.7, .01) for x in np.linspace(-w / 2 + .1, w / 2 - .1, n + 1)]; B('trim', -w / 2, w / 2, -p + .04, -p + .1, 1.15, 1.22, .005); [B('trim', x - .015, x + .015, -p + .05, -p + .08, .4, 1.16, .002) for x in np.arange(-w / 2 + .1, w / 2, .2)]
    B('brick', w * .28, w * .28 + .7, d * .6, d * .6 + .7, E, T + 1.1, .02)
def frame_(g, M, at, z): [g.box('trim', *a, -.07, .02, *b, .01, M, at) for a, b in (((-.57, -.45), (z - .12, z + 1.52)), ((.45, .57), (z - .12, z + 1.52)), ((-.45, .45), (z - .12, z)), ((-.45, .45), (z + 1.4, z + 1.52)), ((-.45, .45), (z + .67, z + .73)))]
def shop(s, nm, w, d, fl, col, aw, sand=False):   # a block on the square: shop windows under an awning, storeys above, a cornice
    g = s.group(nm); B = g.box; H = 4.2 + 3.5 * fl; k = 'sand' if sand else f'b{col}'; B(k, -w / 2, w / 2, 0, d, 0, H, .04); B('tar', -w / 2 + .3, w / 2 - .3, .3, d - .3, H, H + .05, .01)
    for a in ((-w / 2, w / 2, 0, .3), (-w / 2, w / 2, d - .3, d), (-w / 2, -w / 2 + .3, 0, d), (w / 2 - .3, w / 2, 0, d)): B(k, *a, H, H + .8, .02)
    B('trim', -w / 2 - .2, w / 2 + .2, -.35, .1, H - .1, H + .3, .04); B('trim', -w / 2 - .1, w / 2 + .1, -.2, .1, 4.0, 4.4, .03); n = int(w / 3.2)
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n; B('glass', x - 1.2, x + 1.2, -.05, .02, .5, 3.1, .005); B('trim', x - .05, x + .05, -.1, .02, .5, 3.1, .01); slab(g, f'aw{(aw + i // 2) % 2}', [(x - 1.5, -1.7, 2.7), (x + 1.5, -1.7, 2.7), (x + 1.5, 0, 3.5), (x - 1.5, 0, 3.5)], .05)
        for f in range(fl): z = 5.2 + 3.5 * f; B('glass', x - .6, x + .6, -.03, .02, z, z + 1.9, .003); frame(g, 'trim', x - .75, x + .75, z - .15, z + 2.05, .15, -.1, .02); B('trim', x - .6, x + .6, -.06, 0, z + .92, z + 1.0, .005)
    for f in range(fl):
        for y in np.arange(2.2, d - 1, 3.4):
            for x, a in ((-w / 2, -90), (w / 2, 90)): z = 5.2 + 3.5 * f; M = Z(a); g.box('glass', -.6, .6, -.03, .02, z, z + 1.9, .003, M, (x, y, 0)); [g.box('trim', *q, -.1, .02, *v, .01, M, (x, y, 0)) for q, v in (((-.75, -.6), (z - .15, z + 2.05)), ((.6, .75), (z - .15, z + 2.05)), ((-.6, .6), (z - .15, z)), ((-.6, .6), (z + 1.9, z + 2.05)))]
def bank(s, nm):   # the bank on the square: tall arched windows between columns, a stepped dome
    g = s.group(nm); B = g.box; w, d, H = 26, 20, 11.5; B('sand', -w / 2, w / 2, 0, d, 0, H, .05); B('sand', -w / 2 - .4, w / 2 + .4, -.8, d + .4, -.1, 1.2, .05); B('sand', -w / 2 - .5, w / 2 + .5, -1.1, d + .5, H - 1.9, H - .6, .05); B('sand', -w / 2 - .9, w / 2 + .9, -1.5, d + .9, H - .6, H, .06); B('sand', -w / 2, w / 2, -.6, d, H, H + 1.0, .05)
    for i in range(6): x = -w / 2 + 1.1 + (w - 2.2) * i / 5; g.turn('sand', [(0, 0), (.75, 0), (.75, .3), (.55, .45), (.48, 7.2), (.62, 7.4), (.8, 8.1), (0, 8.1)], 20, UPZ, (x, -.5, 1.2))
    for i in range(5): x = -w / 2 + 1.1 + (w - 2.2) * (i + .5) / 5; g.plate('glass', so.unary_union([sg.box(x - 1.15, 1.8, x + 1.15, 6.4), sg.Point(x, 6.4).buffer(1.15)]), -.06, .02, 0); [B('trim', x + q - .06, x + q + .06, -.12, 0, 1.8, 7.3, .01) for q in (-.4, .4)]; B('trim', x - 1.15, x + 1.15, -.12, 0, 4.4, 4.65, .01)
    g.turn('dome', [(0, 0), (9.4, 0), (9.4, 1.4), (8.6, 1.4), (8.6, 2.1), (8.1, 2.2), (7.5, 3.3), (6.5, 4.3), (5.2, 5.1), (3.6, 5.7), (2.2, 6.0), (2.2, 6.9), (1.9, 7.0), (0, 7.2)], 64, UPZ, (0, d / 2, H + 1.0)); [g.box('dome', -.16, .16, 2.2, 8.2, 2.2, 2.6, .02, Z(a), (0, d / 2, H + 1.0)) for a in ()]
def glyphs(t, size, font=None):   # letters as shapes, from a font
    from PIL import Image, ImageDraw, ImageFont; f = ImageFont.truetype(font or '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 200); w = int(f.getlength(t)) + 20; im = Image.new('L', (w, 280)); ImageDraw.Draw(im).text((10, 20), t, 255, f); a = np.array(im); c, h = cv2.findContours(a, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_TC89_L1); P = []
    for i, q in enumerate(c):
        if h[0][i][3] < 0 and len(q) > 3: o = [c[j][:, 0] for j in range(len(c)) if h[0][j][3] == i and len(c[j]) > 3]; P.append(sg.Polygon(q[:, 0], o).buffer(0))
    from shapely import affinity as af; return af.scale(af.translate(so.unary_union(P), -w / 2, -140), size / 150, -size / 150, origin=(0, 0))
def tower(s, at, a0):   # the town's water tower, its name round the tank
    x, y = at; h, R = 27, 5.4; s.turn('tank', [(0, h - 2.6), (1.2, h - 2.6), (3.4, h - 1.7), (4.9, h - .4), (R, h + 1.0), (R, h + 4.4), (5.0, h + 5.6), (3.6, h + 6.7), (1.8, h + 7.4), (.5, h + 7.7), (.5, h + 8.3), (0, h + 8.4)], 64, UPZ, (x, y, 0)); s.ring('tank', R + .55, .08, 64, 8, UPZ, (x, y, h + .4)); s.turn('tank', [(R, h + .2), (R + .6, h + .2), (R + .6, h + .3), (R, h + .3)], 64, UPZ, (x, y, 0)); s.pipe('tank', (x, y, 0), (x, y, h - 2.4), .8, 20)
    for i in range(6):
        a = math.radians(60 * i + 12); p, q = np.array([x + 5.3 * math.cos(a), y + 5.3 * math.sin(a), h]), np.array([x + 6.6 * math.cos(a), y + 6.6 * math.sin(a), 0]); s.pipe('tank', q, p, .24, 12); b = math.radians(60 * i + 72); p2, q2 = np.array([x + 5.3 * math.cos(b), y + 5.3 * math.sin(b), h]), np.array([x + 6.6 * math.cos(b), y + 6.6 * math.sin(b), 0]); [s.pipe('tank', q + (p - q) * f, q2 + (p2 - q2) * f, .12, 8) for f in (.34, .67)]; [s.pipe('tank', q + (p - q) * f, q2 + (p2 - q2) * (f + .33), .05, 6) for f in (0, .34, .67)]
    G = glyphs('WESTVIEW', 1.2); L = G.bounds[2]
    for g in getattr(G, 'geoms', [G]):
        g = so.unary_union([sg.Polygon(g.exterior, [i for i in g.interiors])]).segmentize(.4); T = ec.triangulate_float64(*[(np.concatenate(R_c), np.cumsum([len(q) for q in R_c]).astype(np.uint32)) for R_c in [[np.array(r.coords)[:-1] for r in [g.exterior, *g.interiors]]]][0]).reshape(-1, 3); p = np.concatenate([np.array(r.coords)[:-1] for r in [g.exterior, *g.interiors]]); an = a0 + p[:, 0] / (R + .06); V = np.c_[x + (R + .06) * np.cos(an), y + (R + .06) * np.sin(an), h + 2.72 + p[:, 1]]; s.add('ink', V, T)
def steeple(s, at):
    x, y = at; B = lambda k, *a: s.box(k, *a, .05, Z(-YAW), (x, y, 0)); B('w0', -3.2, 3.2, -3.2, 3.2, 0, 17); B('trim', -3.5, 3.5, -3.5, 3.5, 16.6, 17.3); B('w0', -2.4, 2.4, -2.4, 2.4, 17, 22); B('trim', -2.8, 2.8, -2.8, 2.8, 21.7, 22.3); s.turn('r1', [(3.1, 22.2), (.12, 35), (0, 35)], 8, UPZ, (x, y, 0)); s.pipe('trim', (x, y, 34.5), (x, y, 37), .10, 8); s.box('w0', -6, 6, 0, 22, 0, 8, .05, Z(-YAW), (x, y, 0)); a = Z(-YAW); slab(s, 'r1', [(-6.4, -.3, 7.8), (-6.4, 22.3, 7.8), (0, 22.3, 13.5), (0, -.3, 13.5)][::-1], .15, a, (x, y, 0)); slab(s, 'r1', [(6.4, 22.3, 7.8), (6.4, -.3, 7.8), (0, -.3, 13.5), (0, 22.3, 13.5)][::-1], .15, a, (x, y, 0)); s.box('dark', -.8, .8, -2.5, -2.3, 18, 21, .02, a, (x, y, 0))
# ---- the place ----
def strip(s, k, a, b, w, z, h=.05):   # a road from a to b on the ground
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; L = np.linalg.norm(d); d /= L; n = np.array([-d[1], d[0]]) * w / 2; s.add(k, [(*(a + n), z), (*(a - n), z), (*(b - n), z), (*(b + n), z)], [(0, 1, 2), (0, 2, 3)])
def lot(s):   # what was there: concrete walls to knee height, weeds, a torn fence, boards, her car on the gravel
    r = rnd(5); C = lambda *a: s.box('conc', *a, .02)
    def run(a, b, h, t=.27):   # a wall in poured lengths, some lower, none quite level
        a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); q = 0; d = (b - a) / L; M = Z(math.degrees(math.atan2(d[1], d[0])))
        while q < L - .2: w = min(L - q, r.uniform(1.6, 2.9)); z = h * r.uniform(.86, 1.08); s.box('conc', 0, w - .012, -t / 2, t / 2, -.1, z, .025, M @ rot(r.uniform(-.8, .8), 'y'), (*(a + d * q), 0)); q += w
    run((X0, 0), (-3.2, 0), .52); run((-1.9, 0), (X1, 0), .55); run((X0, 0), (X0, 3.4), .5); run((X0, 4.6), (X0, DEEP), .46); run((X1, 0), (X1, DEEP), .5); run((X0, DEEP), (.6, DEEP), .45); run((2.2, DEEP), (X1, DEEP), .5); run((.9, 2.6), (.9, DEEP), .4); run((-3.2, 0), (-3.2, -1.3), .5); run((-1.9, 0), (-1.9, -1.3), .5); run((X1, 3.6), (X1 + 5.8, 3.6), .36); run((X1 + 5.8, 3.6), (X1 + 5.8, DEEP), .36)
    for x, y in ((-5.4, -1.0), (-4.2, 4.0), (3.6, -.9), (5.2, 5.2), (2.6, 3.1), (-1.0, 6.6), (4.6, -2.7), (8.6, .4)): s.pipe('iron', (x, y, 0), (x + r.uniform(-.1, .1), y + r.uniform(-.1, .1), r.uniform(.5, .95)), .022, 8)
    P = [(-9.2, 1.4), (-9.6, 3.6), (-9.3, 5.8), (-9.9, 8.2), (-9.5, 10.4), (-7.2, 11.2), (-4.8, 11.0), (-2.6, 11.5), (-.4, 11.1)]   # the torn black fence
    for i, (a, b) in enumerate(zip(P, P[1:])):
        a, b = np.array(a), np.array(b); s.box('board', a[0] - .03, a[0] + .03, a[1] - .03, a[1] + .03, 0, 1.0, .008, None, (0, 0, 0)); n = 26; f = np.linspace(0, 1, n); q = a + (b - a) * f[:, None]; o = np.array([-(b - a)[1], (b - a)[0]]) / np.linalg.norm(b - a); sag = r.uniform(.12, .5); top = .92 - sag * 4 * f * (1 - f) + .05 * np.sin(f * 21 + i); row = lambda z, m: np.c_[q + o * (m * np.sin(f * 17 + i * 2) + .12 * (1 - z / 1.))[:, None], np.full(n, 0.) + z]
        G = [np.c_[q + o * ((.07 + .06 * j) * np.sin(f * (13 + 3 * j) + i * 2 + j))[:, None], top * j / 5] for j in range(6)]; V = np.concatenate(G); I = (np.arange(5)[:, None] * n + np.arange(n - 1)).ravel(); s.add('fence', V, np.r_[np.c_[I, I + 1, I + n + 1], np.c_[I, I + n + 1, I + n]])
    for i in range(17): a = r.uniform(-35, 35) + (90 if i % 3 == 0 else 0); s.box('board', -r.uniform(.9, 1.5), r.uniform(.9, 1.5), -.08, .08, -.025, .025, .006, Z(a) @ rot(r.uniform(-24, 24), 'y') @ rot(r.uniform(-14, 14), 'x'), (-8.3 + r.normal() * .42, 1.0 + r.normal() * .42, .16 + i * .05))
    for i in range(20): s.box('conc', -.2, .2, -.1, .1, -.1, .1, .01, Z(r.uniform(0, 180)), (8.9 + r.normal() * .5, 10.2 + r.normal() * .4, .1 + .2 * (i // 9)))
    strip(s, 'gravel', (-8.6, -10.4), (-8.6, 0.2), 4.6, .012); car(s, Z(158), (-8.0, -4.2, 0))
    for i in range(3):   # dry weeds
        for v in range(3):
            g = s.group(f'wd{i}{v}'); n = 46; a = r.uniform(0, 6.283, n); lean = r.uniform(.05, .55, n); h = r.uniform(.25, .62, n); b = np.c_[np.cos(a), np.sin(a)] * r.uniform(0, .16, (n, 1)); d = np.c_[np.cos(a), np.sin(a)]; p = np.c_[-np.sin(a), np.cos(a)] * .009; z = np.zeros(n)
            V = np.stack([np.c_[b - p, z], np.c_[b + p, z], np.c_[b + d * (lean * h * .4)[:, None] + p, h * .6], np.c_[b + d * (lean * h * .4)[:, None] - p, h * .6], np.c_[b + d * (lean * h)[:, None], h]], 1).reshape(-1, 3); q = np.arange(n)[:, None] * 5; g.add(f'weed{i}', V, np.concatenate([q + f for f in ((0, 1, 2), (0, 2, 3), (3, 2, 4))]))
    N = noise(256, 6, 77, 3, 3)
    for _ in range(11000):
        x, y = r.uniform(-17, 17), r.uniform(-8.4, 14); k = N[int((y + 8.4) / 23 * 255), int((x + 17) / 34 * 255)]
        near = min(abs(y) if X0 < x < X1 else 9, abs(x - X0) if 0 < y < DEEP else 9, abs(x - X1) if 0 < y < DEEP else 9, abs(y - DEEP) if X0 < x < X1 else 9)
        if r.random() > np.clip((k - .47) * 3.0, 0.03, 1) + (.45 if .16 < near < .5 else 0) or near < .15 or (-11 < x < -6 and y < .5): continue
        yield_ = (x, y); WEEDS.append(yield_); s.put(f'wd{r.integers(0, 3)}{r.integers(0, 3)}', Z(r.uniform(0, 360)) @ np.diag([1, 1, 1.]) * r.uniform(.6, 1.45), (x, y, 0))
WEEDS = []
def yard(s):   # what she makes of it: a lawn, a walk, a picket fence, roses, the lamp and the mailbox
    r = rnd(8); c = fx(.43); P = [np.array([c + .9 * math.sin(f * 1.5) * f, -1.0 - f * 6.6]) for f in np.linspace(0, 1, 14)]
    for a, b in zip(P, P[1:]): strip(s, 'walk', a, b + (b - a) * .06, 1.35, .03)
    strip(s, 'walk', (X1 + 3.2, -10.4), (X1 + 3.2, 1.5), 5.2, .028)
    gx = P[-1][0]
    for x0, x1 in ((-15, gx - .85), (gx + .85, X1 + .2)):
        s.box('trim', x0, x1, -7.02, -6.98, .30, .37, .005); s.box('trim', x0, x1, -7.02, -6.98, .72, .79, .005)
        for x in np.arange(x0, x1, .15): s.plate('trim', sg.Polygon([(x - .04, .06), (x + .04, .06), (x + .04, .95), (x, 1.03), (x - .04, .95)]), -7.055, -7.02, 0)
        for x in np.arange(x0, x1 + .1, (x1 - x0) / round((x1 - x0) / 2.4)): s.box('trim', x - .06, x + .06, -7.0, -6.88, 0, 1.12, .015)
    for a, b in ((X0 + .2, fx(.25)), (fx(.64), X1 - .1)):
        n = int((b - a) / .52); X = np.linspace(a + .3, b - .3, n); C = np.c_[X, -.85 + r.normal(0, .06, n), r.uniform(.30, .40, n)]; C[:, 1] -= np.where((X > fx(.66)) & (X < fx(.84)), .55, 0); R = np.c_[np.full(n, .42), np.full(n, .40), r.uniform(.34, .50, n)]; bush(s, 'hedge', C, R, 420, .055, 21)
        m = n * 2; X = np.linspace(a, b, m); s.leaves('rose', np.c_[X, -1.55 + r.normal(0, .08, m) - np.where((X > fx(.66)) & (X < fx(.84)), .5, 0), np.full(m, .14)], np.full((m, 3), .17), 60, .05, 22)
    h = 4.4; C, R = [], []   # the tall clipped evergreen at the corner
    for z in np.arange(.3, h, .24): w = 1.02 * math.sin(math.pi * min(.98, (z + .5) / (h + .75)) ** .8) + .08; n = max(3, int(w * 7)); a = np.arange(n) / n * 6.283 + z * 3; C += [(X0 - .7 + w * .66 * math.cos(b), -1.1 + w * .66 * math.sin(b), z) for b in a]; R += [(w * .36 + .09, w * .36 + .09, .26)] * n
    bush(s, 'hedge', C, R, 130, .06, 23); lampost(s, 4.6, -9.6, 3.3); s.box('trim', gx + 1.25, gx + 1.35, -9.3, -9.2, 0, 1.12, .01); s.plate('trim', so.unary_union([sg.box(gx + 1.18, 1.12, gx + 1.42, 1.28), sg.Point(gx + 1.30, 1.28).buffer(.12)]), -9.55, -9.02, .01); s.box('aw0', gx + 1.42, gx + 1.44, -9.2, -9.06, 1.26, 1.44, .003)
    s.turn('aw0', [(0, 0), (.15, 0), (.15, .06), (.10, .1), (.10, .5), (.13, .53), (.12, .62), (.05, .70), (.03, .76), (0, .76)], 20, UPZ, (6.3, -9.6, 0)); s.pipe('aw0', (6.12, -9.6, .38), (6.48, -9.6, .38), .055, 12); car(s, Z(4), (X1 + 3.1, -4.4, 0))
def patch(s, hx):   # the lot's own ground, its edge ragged where nobody mows
    if hx: s.add('lawn', [(-90, -8.9, 0), (90, -8.9, 0), (90, 26, 0), (-90, 26, 0)], [(0, 1, 2), (0, 2, 3)]); return
    a = np.linspace(0, 2 * np.pi, 400, endpoint=False); r = rnd(3); w = sum(r.uniform(.3, 1.) / k * np.sin(k * a + r.uniform(0, 6)) for k in range(3, 40)) * .55; c = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .5; d = np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .5; V = np.c_[c * (17 + w), np.maximum(3 + d * (12 + w), -8.9), np.zeros(400)]; s.add('lawn', np.r_[V, [(0, 3, 0)]], [(i, (i + 1) % 400, 400) for i in range(400)])
def place(s, era):   # the ground, the streets and everybody else's houses, the same in both; only what they're made of changes
    hx = era == 'hex'; r = rnd(17); s.add('field', [(-3000, -200, -.06), (3000, -200, -.06), (3000, 5000, -.06), (-3000, 5000, -.06)], [(0, 1, 2), (0, 2, 3)]); patch(s, hx)
    s.box('walk', -140, 140, -8.9, -7.5, -.1, .035, .01); s.box('walk', -140, 140, -10.55, -10.35, -.1, .10, .02); s.add('lawn', [(-140, -10.4, .02), (140, -10.4, .02), (140, -8.9, .02), (-140, -8.9, .02)], [(0, 1, 2), (0, 2, 3)]); s.add('road', [(-140, -19, 0), (140, -19, 0), (140, -10.5, 0), (-140, -10.5, 0)], [(0, 1, 2), (0, 2, 3)]); [s.box('walk', x, x + .02, -8.9, -7.5, .03, .037, .001) for x in ()]
    trees(s); KD = [('hA', 8.5, 8, 2, 0, 0, 1, 0, 1), ('hB', 11, 8, 1, 1, 1, 1, 0, 0), ('hC', 9, 9, 2, 2, 2, 0, 1, 0), ('hD', 9.5, 8, 2, 3, 3, 1, 0, 0), ('hE', 10, 8, 1, 4, 0, 0, 0, 1), ('hF', 9, 8.5, 2, 5, 1, 1, 0, 1), ('hG', 8.5, 8, 2, 6, 3, 1, 1, 0), ('hH', 10.5, 8, 1, 7, 2, 1, 0, 1)]
    for n, w, d, fl, c, rf, po, hi, cr in KD: home(s, n, w, d, fl, c, rf, po, hi, cr)
    for i, (w, d, fl, c, sd) in enumerate(((15, 14, 2, 0, 0), (13, 14, 1, 1, 0), (17, 15, 2, 2, 0), (12, 14, 3, 3, 0), (18, 15, 2, 0, 1), (14, 13, 2, 3, 0))): shop(s, f'sh{i}', w, d, fl, c, i, bool(sd))
    bank(s, 'bank'); HOLD = []; UV = lambda u, d: (*W(u, d), 0)
    def stand(g, u, d, a, rad): HOLD.append((u, d, rad)); s.put(g, Z(-YAW + a), UV(u, d))
    N = lambda i: KD[i % 8][0]
    # next door on both sides, on the lot's own street (the left one far enough over that its shadow isn't in the picture)
    for g, x, y in (('hC', -25, 1), ('hF', 27, 1), ('hB', -44, 1.5), ('hD', 46, 1), ('hA', 65, 1), ('hG', -63, 1)): s.put(g, None, (x - 9 * (x < 0), y, 0)); q = np.array([x, y + 4]) - CAM; HOLD.append((q @ R_, q @ H_, 8.5))
    q = np.array([.5, 5.]) - CAM; HOLD.append((q @ R_, q @ H_, 12.5)); q = np.array([10, 5.]) - CAM; HOLD.append((q @ R_, q @ H_, 8))
    S1, road = 88, lambda d: 5 + (d - 88) * .085   # the next street over, and the one that runs from it into town
    strip(s, 'walk', W(-190, S1), W(190, S1), 11.6, -.02); strip(s, 'road', W(-190, S1), W(190, S1), 8.4, .0); strip(s, 'walk', W(road(S1), S1), W(road(226), 226), 12.4, -.015); strip(s, 'road', W(road(S1 + 3), S1 + 3), W(road(226), 226), 8.8, .01)
    for i in range(18): strip(s, 'sign', W(road(98 + i * 7), 98 + i * 7), W(road(101 + i * 7), 101 + i * 7), .22, .03)
    for i, u in enumerate((-90, -73, -56, -39.5, -23.5, -8.5, 20.5, 36.5, 53, 70, 87)): stand(N(i * 3 + 1), u, S1 + 13 + (i % 3) * 1.2, 0, 8.5)
    for i, u in enumerate((-66, -49, -32, 38, 55, 72)): stand(N(i * 5 + 2), u, S1 - 12, 180, 8.5)
    for i in range(5): d = 118 + i * 17.5; stand(N(i * 3 + 4), road(d) - 13.5, d, 90, 8); stand(N(i * 5 + 1), road(d) + 13.5, d + 4, -90, 8)
    for i in range(26): stand(N(int(r.integers(0, 8))), *(lambda u, d: (u, d))(float(np.array([-1, 1])[i % 2] * r.uniform(42, 150)), float(118 + (i // 2) * 11 + r.uniform(-2, 2))), float(r.choice([0, 90, -90, 180])), 9)
    QD = 250; qu = road(226) + 2; s.add('walk', [UV(qu - 34, 226)[:2] + (.0,), UV(qu + 34, 226)[:2] + (.0,), UV(qu + 34, 282)[:2] + (.0,), UV(qu - 34, 282)[:2] + (.0,)], [(0, 1, 2), (0, 2, 3)]); s.add('lawn', [UV(qu - 11, 238)[:2] + (.05,), UV(qu + 11, 238)[:2] + (.05,), UV(qu + 11, 262)[:2] + (.05,), UV(qu - 11, 262)[:2] + (.05,)], [(0, 1, 2), (0, 2, 3)]); HOLD.append((qu, 254, 30))
    s.put('bank', Z(-YAW + 62), UV(qu - 27, 252)); HOLD.append((qu - 36, 252, 18))
    for g, u, d, a in (('sh0', 25, 232, -90), ('sh2', 26, 249, -90), ('sh4', 26, 268, -90), ('sh5', -19, 288, 0), ('sh3', -4, 288, 0), ('sh1', 10, 288, 0), ('sh4', 27, 290, 0), ('sh2', -30, 278, 45), ('sh1', -26, 226, 90)): stand(g, qu + u, d, a, 11)
    x, y, _ = UV(qu, 248); G = rot(0); [s.box('trim', *(lambda p: (p[0] - .12, p[0] + .12, p[1] - .12, p[1] + .12))((x + 3.6 * math.cos(a), y + 3.6 * math.sin(a))), 1.0, 4.2, .02) for a in np.arange(8) * math.pi / 4]; s.turn('trim', [(0, 0), (4.1, 0), (4.1, 1.0), (0, 1.0)], 8, UPZ, (x, y, 0)); s.turn('trim', [(4.4, 4.2), (4.4, 4.5), (0, 4.5)], 8, UPZ, (x, y, 0)); s.turn('r1', [(4.7, 4.45), (1.3, 6.4), (1.1, 6.4), (1.1, 7.0), (1.6, 7.0), (0, 8.3)], 8, UPZ, (x, y, 0))   # the gazebo
    tw = W(-33, 205); q = CAM - tw; tower(s, tw, math.atan2(q[1], q[0])); HOLD.append((-33, 205, 9)); steeple(s, W(44, 262)); HOLD.append((44, 262, 11))
    for d in np.arange(100, 226, 21): [lampost(s, *W(road(d) + q, d), 4.2) for q in (-5.6, 5.6)]
    for x in (-18.5, 21): lampost(s, x, -9.7, 3.4)
    H = np.array(HOLD); far = lambda u, d: 1 / (1 + math.exp(-(d - 640) / 120))
    n = 150; U = np.linspace(-1, 1, n); D_ = np.geomspace(330, 4200, 90); hz = noise(256, 5, 31, 3, 3, .5); up = lambda u, d: (float(hz[int(np.clip(np.log(d / 300) / 2.8, 0, .99) * 255), int((np.clip(u / d, -.99, .99) * .5 + .5) * 255)]) * .072 + .010) * max(0, d - 330) * (1 / (1 + ((d - 330) / 2600) ** 2)); s.add('hill', [(*W(u * d * 1.0, d), up(u * d, d) - .05) for d in D_ for u in U], [t for j in range(89) for i in range(n - 1) for t in ((j * n + i, j * n + i + 1, (j + 1) * n + i + 1), (j * n + i, (j + 1) * n + i + 1, (j + 1) * n + i))])
    def tree(u, d, k, sc): s.put(k, Z(r.uniform(0, 360)) @ np.diag([1, 1, r.uniform(.88, 1.15)]) * sc, (*W(u, d), up(u, d) if d > 335 else 0))
    for x, y, sc, k in ((-15.2, 9.5, 1.05, 'near0'), (-12.5, 16.5, 1.25, 'near1'), (-5, 19.5, 1.1, 'near2'), (3.5, 20.5, 1.2, 'near3'), (10.5, 18.0, 1.15, 'near4'), (17, 13.5, 1.2, 'near0'), (15.2, -3.4, .92, 'near1'), (-19.5, 17, 1.2, 'near3'), (24, 20, 1.2, 'near2')): s.put(k, Z(x * 40) * sc, (x, y, 0)); q = np.array([x, y]) - CAM; H = np.vstack([H, (q @ R_, q @ H_, 3.4)])
    s.put('fir0', Z(20) * 1.25, (-8.2, 15.6, 0)); s.put('fir1', Z(80) * 1.05, (13.6, 11.2, 0)); P = np.zeros((0, 3))
    clear = lambda u, d, q: abs(d - S1) > 7.5 and not (S1 - 4 < d < 232 and abs(u - road(d)) < 7.6) and (np.hypot(H[:, 0] - u, H[:, 1] - d) > H[:, 2] * .92 + q).all() and not (d < 60 and abs(u) < 26) and (len(P) == 0 or (np.hypot(P[:, 0] - u, P[:, 1] - d) > P[:, 2] + q).all())
    for _ in range(2600):
        d = r.uniform(44, 335); u = r.uniform(-.62, .62) * d; q = r.uniform(1.6, 2.5)
        if clear(u, d, q): P = np.vstack([P, (u, d, q)]); tree(u, d, f'fir{r.integers(0, 3)}' if r.random() < .13 else f'tree{r.integers(0, 5)}', q / 2.5 * r.uniform(.8, 1.15) + .12)
    for _ in range(5200): d = 335 * math.exp(r.uniform(0, 1.25)); u = r.uniform(-.62, .62) * d; tree(u, d, f'fir{r.integers(0, 3)}' if r.random() < .16 else f'tree{r.integers(0, 5)}', r.uniform(.9, 1.5) * (1 + (d - 335) / 900))
    if not hx:   # poles and wires along the road in, before she tidies them away
        for d in np.arange(94, 232, 23): p = W(road(d) - 6.6, d); s.pipe('bark', (*p, 0), (*p, 10.5), .15, 8, .10); a = R_ * 1.3; s.pipe('bark', (*(p - a), 9.7), (*(p + a), 9.7), .07, 6)
def sun(s, era):
    d = R_ * .42 + H_ * .62 if era == 'hex' else R_ * .3 + H_ * .8; v = [float(d[0]), float(d[1]), -.80 if era == 'hex' else -1.3]; s.L.append({'type': 'directional', 'direction': v, 'irradiance': {'type': 'rgb', 'value': [4.3, 3.75, 2.95] if era == 'hex' else [.34, .34, .36]}})
SKY = dict(hex=(.62, .82, 1.15), lot=(.86, .90, .96))
def sky(era, n):   # painted by hand: hers is a clear studio blue with a few thin clouds, the real one a flat grey lid
    y = (np.arange(n) + .5) / n * 2 - 1; x = (np.arange(n) + .5) / n * 2 - 1; X, Y = np.meshgrid(x * TAN, -y * TAN); p = math.radians(PITCH); fw = math.cos(p) + Y * math.sin(p); el = np.clip((-math.sin(p) + Y * math.cos(p)) / np.sqrt(1 + X * X + Y * Y), 0, 1); q = 1 / np.maximum(el, .02); u, v = X * q, fw * q
    f = np.zeros_like(el)
    for i, (a, s_) in enumerate(((.9, 1), (.55, 2.1), (.3, 4.6), (.17, 9.5))): t = noise(1024, 6, 90 + i); f += a * cv2.remap(t, ((u * .035 * s_ * 1024) % 1024).astype(np.float32), ((v * .022 * s_ * 1024) % 1024).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    f /= 1.92; k = np.clip(el / .30, 0, 1)[..., None]
    if era == 'hex': c = np.array(lin('#bcd8e8')) * (1 - k ** .7) + np.array(lin('#2f7cc0')) * k ** .6; m = np.clip((f - .50) * 3.2, 0, 1)[..., None] * np.clip(el / .05, 0, 1)[..., None]; c = c * (1 - .75 * m) + .95 * .75 * m
    else: c = np.array(lin('#cfd3d2')) * (1 - k) + np.array(lin('#a4abb0')) * k; c = c * (1 + (f[..., None] - .5) * .5 * np.clip(el / .06, 0, 1)[..., None])
    return c.astype(np.float32)
def look(out, q, name, era, house=None, junk=True):
    t = time.time(); n = 620 if q else 1800; s = Set(); materials(s, era); s.mat('hill', lin('#5d7f42' if era == 'hex' else '#5a5f44'), .95, tex=np.clip(.5 + .7 * noise(512, 8, 61, 6, 6, .8), .2, 1.2), uv=90.); inner(s); place(s, era); sun(s, era)
    if era == 'hex': yard(s)
    else: lot(s)
    if house is not None: walls(s, house); s.I = [i for i in s.I if not (i[0].startswith('wd') and X0 - .2 < i[1][0, 3] < X1 + 6.3 and -1.2 < i[1][1, 3] < DEEP + .1)]
    im, a = s.shoot(('eye', CP, CP + CD, FOV), n, n, int(os.environ.get('SPP', 0)) or (40 if q else 96), sky=SKY[era], depth=5, alpha=True, far=9000.); b = np.maximum(a, .02); D = np.where(a < .02, 1e5, s.depth / b); im = im / b[..., None]; hz = np.array(lin('#bcd6e4' if era == 'hex' else '#b9bebf')); f = (1 - np.exp(-np.maximum(0, D - 60) / (2600 if era == 'hex' else 1300)))[..., None]; im = im * (1 - f) + hz * .85 * f; e = .72 if era == 'hex' else .82
    im = im * a[..., None] + sky(era, n) / e * (1 - a[..., None]); np.save(os.path.join(out, name + '.npy'), np.where(a > .5, D, 1e5).astype(np.float32)); im = film(im, e, .06, (1.03, 1., .95) if era == 'hex' else (.97, 1., 1.02)); g = im @ [.3, .59, .11]; im = np.clip(g[..., None] + (im - g[..., None]) * (.92 if era == 'hex' else .82), 0, 1) + (rnd(4).normal(0, .006, (n, n, 1))); save(os.path.join(out, name + '.webp'), im, q=90 if q else 84); print(name, round(time.time() - t, 1), 's', flush=True)
def close(out, q, name, cam, full=True):   # the house by itself, from where the show stood, to hold beside its frames
    s = Set(); materials(s, 'lot'); inner(s); walls(s, full); s.add('lawn', [(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)], [(0, 1, 2), (0, 2, 3)]); sun(s, 'lot'); im = s.shoot(cam, 1100, 620, 48, sky=SKY['lot'], depth=5, far=900.); save(os.path.join(out, name + '.webp'), film(im, .86, .05), q=90)
SETS = dict(lot=lambda o, q: look(o, q, 'lot', 'lot'), inside=lambda o, q: look(o, q, 'inside', 'lot', False), house=lambda o, q: look(o, q, 'house', 'lot', True), town=lambda o, q: look(o, q, 'town', 'hex', True),
    c1=lambda o, q: close(o, q, 'c1', ('eye', (-2.5, -22, 3.2), (.3, 0, 4.0), 46)), c2=lambda o, q: close(o, q, 'c2', ('eye', (-8, -20, 9), (0, 3, 2.6), 42), False), c3=lambda o, q: close(o, q, 'c3', ('eye', (-11, -24, 12), (0, 3, 3.6), 32)))
if __name__ == '__main__':
    a = sys.argv[1:]; o = a.pop(0); os.makedirs(o, exist_ok=True); q = a and a[0] == 'q' and bool(a.pop(0))
    for n in a: SETS[n](o, q)
