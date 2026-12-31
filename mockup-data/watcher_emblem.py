# The Watcher's insignia (owner, 31 December 2026: "We can improve him a little bit" and "The Watcher's default emblem needs to be edited"), drawn from how What If...? has him: the tall bald head, the heavy scowl,
# the cape's collar standing out behind it in two pairs of points and its folds wrapped round his shoulders. Built from planes of light and shade, not lines; his body is the night sky.
# python watcher_emblem.py [--write]  (writes EMBLEMS.watcher and its EM_FIT into ../index.html, else prints their size)
import sys, re, json, os, numpy as np
C, K, Y0 = 645., .0368, 50.; T = lambda p: (32 + (p[0] - C) * K, 1.4 + (p[1] - Y0) * K)
f = lambda v: re.sub(r'(?<!\d)0\.', '.', '%.2f' % (round(float(v), 2) + 0.0)).rstrip('0').rstrip('.') or '0'
mi = lambda P: [(2 * C - x, y) for x, y in P]
def path(*segs, shut=True):   # smooth through each run of points, a corner where one run ends and the next starts
    P0 = np.array(T(segs[0][0])); o = 'M%s %s' % (f(P0[0]), f(P0[1])); at = np.round(P0, 2)
    num = lambda *v: ''.join((s if s[0] == '-' or i == 0 else ' ' + s) for i, s in enumerate(f(x) for x in v))
    for g in segs:
        P = np.array([T(p) for p in g]); n = len(P)
        if n == 2: d = np.round(P[1] - at, 2); o += 'l' + num(*d); at = at + d; continue
        for i in range(n - 1):
            a, b = P[i], P[i + 1]; l = np.linalg.norm(b - a); t0 = (b - P[i - 1]) / (np.linalg.norm(b - P[i - 1]) + 1e-9) if i else None; t1 = (P[i + 2] - a) / (np.linalg.norm(P[i + 2] - a) + 1e-9) if i + 2 < n else None
            c2 = b - (t1 if t1 is not None else 0) * l * .36 if t1 is not None else None; c1 = a + t0 * l * .36 if t0 is not None else None
            if c1 is None: c1 = a + ((c2 if c2 is not None else b) - a) * .4
            if c2 is None: c2 = b - (b - c1) * .4
            v = np.round(np.r_[c1 - at, c2 - at, b - at], 2); o += 'c' + num(*v); at = at + v[4:]
    return o + ('Z' if shut else '')
def line(P, w, a=0., b=0.):   # a stroke of ink: full in the middle, a and b of that at its ends
    P = np.array(P, float); t = np.linspace(0, 1, 9); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s /= s[-1]
    from numpy import interp
    if len(P) > 2: q = np.polyfit(s, P, min(3, len(P) - 1)); Q = np.array([sum(q[k] * u ** (len(q) - 1 - k) for k in range(len(q))) for u in t]); Q[0], Q[-1] = P[0], P[-1]
    else: Q = np.outer(1 - t, P[0]) + np.outer(t, P[1])
    d = np.gradient(Q, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; n = np.stack([-d[:, 1], d[:, 0]], 1); r = np.where(t < .5, a + (1 - a) * np.sin(t * np.pi), b + (1 - b) * np.sin(t * np.pi)) * w / 2
    return path([tuple(p) for p in Q + n * r[:, None]], [tuple(p) for p in (Q - n * r[:, None])[::-1]])
two = lambda *A: ''.join(path(*s) + path(*[mi(g) for g in s]) for s in A)
twol = lambda P, *w: line(P, *w) + line(mi(P), *w)
# the outline: collar, shoulders, and the hem of the wrap
HL = [(645, 243), (530, 262), (430, 315), (355, 400), (320, 500), (318, 620), (322, 700)]; EAR = [(322, 712), (292, 704), (284, 740), (300, 815), (322, 872), (342, 890)]; JAW = [(342, 890), (372, 950), (412, 1020), (452, 1080), (502, 1140), (570, 1194), (645, 1212)]
COL = ([(448, 303), (330, 268), (200, 190), (62, 60)], [(62, 60), (86, 230), (116, 400), (152, 548)], [(152, 548), (60, 524), (-30, 482), (-120, 420)], [(-120, 420), (-66, 590), (44, 760), (180, 930), (262, 1046)])
SHO = ([(262, 1046), (180, 1016), (100, 1030), (-10, 1110), (-100, 1236), (-150, 1390), (-166, 1560)],); HEM = [(-166, 1560), (110, 1652), (380, 1700), (645, 1714), (910, 1700), (1180, 1652), (1456, 1560)]
rev = lambda G: [mi(g)[::-1] for g in G[::-1]]
sil = path([(645, 330), (448, 303)], *COL, *SHO, HEM, *rev(SHO), *rev(COL), [(842, 303), (645, 330)])
# the same, a step in: what's inside its lit edge
IC = ([(450, 330), (330, 296), (214, 226), (92, 118)], [(92, 118), (112, 250), (142, 410), (184, 586)], [(184, 586), (90, 568), (0, 532), (-76, 484)], [(-76, 484), (-28, 596), (72, 746), (206, 914), (300, 1040), (340, 1090)])
IS = ([(340, 1090), (250, 1050), (176, 1044), (110, 1060), (16, 1132), (-66, 1250), (-112, 1392), (-130, 1540)],); IH = [(-130, 1540), (120, 1620), (384, 1667), (645, 1681), (906, 1667), (1170, 1620), (1420, 1540)]
inn = path([(645, 356), (450, 330)], *IC, *IS, IH, *rev(IS), *rev(IC), [(840, 330), (645, 356)])
head = path(HL, [HL[-1], EAR[0]], EAR, JAW, mi(JAW)[::-1], mi(EAR)[::-1], [mi(EAR)[0], mi(HL)[-1]], mi(HL)[::-1]) + path([(352, 1010), (420, 1110), (500, 1180), (580, 1216), (645, 1224), (710, 1216), (790, 1180), (870, 1110), (938, 1010)], [(938, 1010), (946, 1096)], [(946, 1096), (880, 1196), (780, 1276), (645, 1306), (510, 1276), (410, 1196), (344, 1096)], [(344, 1096), (352, 1010)])
# folds: shade first, then where they catch the light
fold_d = two(([(344, 380), (306, 520), (300, 690), (330, 900)], [(330, 900), (340, 1090)], [(340, 1090), (262, 960), (222, 780), (232, 560), (300, 420)], [(300, 420), (344, 380)]),
    ([(270, 1052), (390, 1224), (510, 1316), (645, 1346)], [(645, 1346), (645, 1388)], [(645, 1388), (492, 1358), (358, 1258), (270, 1052)]),
    ([(112, 1064), (214, 1256), (398, 1438), (645, 1508)], [(645, 1508), (645, 1562)], [(645, 1562), (380, 1494), (184, 1318), (112, 1064)]),
    ([(-24, 1176), (0, 1326), (84, 1470), (236, 1640)], [(236, 1640), (30, 1510), (-50, 1350), (-24, 1176)])) + twol([(280, 1480), (330, 1560), (410, 1660)], 22, .1, .6)
fold_l = two(([(92, 118), (112, 250), (142, 410), (184, 586)], [(184, 586), (196, 560)], [(196, 560), (184, 420), (166, 290), (140, 170)], [(140, 170), (92, 118)]), ([(-76, 484), (-28, 596), (72, 746), (206, 914)], [(206, 914), (120, 770), (52, 640), (20, 548)], [(20, 548), (-76, 484)]),
    ([(268, 1056), (358, 1258), (492, 1358), (645, 1388)], [(645, 1388), (645, 1420)], [(645, 1420), (476, 1392), (330, 1284), (268, 1056)]),
    ([(110, 1066), (184, 1318), (380, 1494), (645, 1562)], [(645, 1562), (645, 1590)], [(645, 1590), (366, 1524), (156, 1344), (110, 1066)]))
# the face: one side in shade, the brow over the eyes, the nose, the mouth pulled down
lid = ([(664, 806), (700, 834), (752, 818), (808, 794), (846, 792), (872, 836)], [(872, 836), (842, 822), (818, 830)], [(818, 830), (766, 830), (704, 856)], [(704, 856), (680, 850), (664, 806)]); bag = ([(672, 846), (706, 876), (762, 880), (824, 850)], [(824, 850), (800, 888), (756, 902), (706, 896), (672, 846)])
face_d = path([(343, 500), (376, 600), (402, 700), (428, 780), (432, 850)], [(432, 850), (408, 896), (478, 916)], [(478, 916), (424, 934), (446, 1010), (492, 1092), (556, 1126), (610, 1128)], [(610, 1128), (566, 1158), (590, 1190), (645, 1212)], [(645, 1212), (560, 1190), (492, 1130), (446, 1060), (404, 970), (384, 890), (372, 800), (378, 690), (354, 590), (343, 500)])
face_d += two(lid, bag) + path([(560, 962), (582, 960), (608, 990), (645, 1006), (682, 990), (708, 960), (730, 962)], [(730, 962), (722, 992), (690, 1008), (645, 1024), (600, 1008), (568, 992), (560, 962)])
face_d += line([(560, 930), (516, 968), (490, 1024), (482, 1080)], 14) + line([(730, 930), (774, 968), (800, 1024), (808, 1080)], 14) + line([(560, 930), (546, 958), (560, 984)], 9) + line([(730, 930), (744, 958), (730, 984)], 9) + line([(622, 744), (634, 790), (630, 836)], 14) + line([(664, 762), (656, 800), (660, 836)], 11) + line([(546, 742), (590, 756), (614, 772)], 9) + line([(744, 742), (700, 756), (676, 772)], 9)
face_d += path([(510, 1102), (536, 1066), (592, 1056), (645, 1066), (698, 1056), (754, 1066), (780, 1102)], [(780, 1102), (738, 1084), (692, 1078), (645, 1086), (598, 1078), (552, 1084), (510, 1102)]) + path([(566, 1112), (645, 1124), (724, 1112)], [(724, 1112), (690, 1142), (645, 1136), (600, 1142), (566, 1112)]) + path([(420, 1110), (500, 1180), (580, 1216), (645, 1224), (710, 1216), (790, 1180), (870, 1110)], [(870, 1110), (800, 1216), (645, 1262), (490, 1216), (420, 1110)])
face_d += path([(306, 736), (324, 762), (318, 800), (326, 846)], [(326, 846), (304, 790), (306, 736)]) + path([(984, 736), (966, 762), (972, 800), (964, 846)], [(964, 846), (986, 790), (984, 736)])
face_l = path([(690, 247), (780, 268), (870, 326), (936, 402), (970, 500), (972, 620), (968, 704)], [(968, 704), (958, 800), (948, 888)], [(948, 888), (918, 950), (878, 1020), (838, 1080), (786, 1142)], [(786, 1142), (822, 1064), (862, 990), (884, 930)], [(884, 930), (874, 850), (846, 742)], [(846, 742), (880, 650), (902, 560), (896, 460), (850, 364), (780, 296), (690, 247)])
face_l += path([(424, 322), (355, 400), (320, 500), (318, 620), (322, 704)], [(322, 704), (334, 800), (342, 888)], [(342, 888), (372, 950), (412, 1020), (470, 1102)], [(470, 1102), (420, 1006), (388, 910), (368, 800)], [(368, 800), (366, 700), (346, 600), (338, 500), (366, 402), (424, 322)]) + path([(398, 686), (420, 740), (432, 826)], [(432, 826), (408, 806), (400, 750), (398, 686)])
face_l += path([(660, 860), (674, 910), (700, 946)], [(700, 946), (676, 966), (654, 950), (650, 900), (660, 860)]) + path([(640, 1160), (690, 1158), (730, 1140)], [(730, 1140), (706, 1182), (652, 1196)], [(652, 1196), (640, 1160)]) + path([(690, 806), (752, 790), (820, 764), (846, 770)], [(846, 770), (808, 782), (752, 806), (704, 822)], [(704, 822), (690, 806)])
eyes = two(([(710, 858), (762, 836), (820, 834)], [(820, 834), (802, 860), (764, 872), (710, 858)]))
# the night in him
import cv2
px = lambda P: np.float32([P]).reshape(-1, 1, 2); ov = [(645, 243), (440, 300), (330, 420), (318, 620), (330, 880), (500, 1140), (645, 1212)]; HP = px(ov + mi(ov)[::-1][1:]); B = [q for g in IC for q in g] + IS[0] + IH + [(x, y) for g in rev(IS) + rev(IC) for x, y in g]; BP = px(B); IN = lambda P, p: cv2.pointPolygonTest(P, (float(p[0]), float(p[1])), True)
r = np.random.default_rng(23); st = []; tries = 0
while len(st) < 62 and tries < 9000:
    tries += 1; p = r.uniform((-130, 60), (1420, 1690)); h = IN(HP, p)
    if IN(BP, p) < 22 or (h > -44 and not (h > 60 and p[1] < 700)) or any(np.hypot(*(p - q[0])) < 74 for q in st): continue
    st.append((p, r.choice((5.5, 7.5, 11), p=(.5, .35, .15)) * (.8 if h > 0 else 1)))
stars = ''
for p, q in st: x, y = T(p); q *= K; stars += f'M{f(x - q)} {f(y)}a{f(q)} {f(q)} 0 1 0 {f(2 * q)} 0a{f(q)} {f(q)} 0 1 0 {f(-2 * q)} 0'
for x, y, q in ((236, 330, 36), (1076, 690, 28), (20, 1420, 36), (1290, 1330, 44), (560, 400, 26), (828, 1610, 30)): x, y = T((x, y)); q *= K; s = q * .14; stars += f'M{f(x)} {f(y - q)}L{f(x + s)} {f(y - s)}L{f(x + q)} {f(y)}L{f(x + s)} {f(y + s)}L{f(x)} {f(y + q)}L{f(x - s)} {f(y + s)}L{f(x - q)} {f(y)}L{f(x - s)} {f(y - s)}Z'
ex, ey = T((764, 854)); fx = 64 - ex; g = lambda x: f'radial-gradient(ellipse 4.6px 3.2px at {f(x)}px {f(ey)}px,rgba(170,235,255,.85) 0%,rgba(90,180,255,.32) 46%,rgba(80,170,255,0) 100%)'
glow = path([(480, 770), (810, 770)], [(810, 770), (930, 850)], [(930, 850), (810, 950)], [(810, 950), (480, 950)], [(480, 950), (360, 850)], [(360, 850), (480, 770)])
L = [dict(d=sil, b='linear-gradient(100deg,#A06BFF 0%,#4C8DFF 38%,#8FE3FF 74%,#E6FBFF 100%)'), dict(d=inn, b='radial-gradient(circle at 16% 88%,#9A3FD0 0%,rgba(80,40,160,0) 40%),radial-gradient(circle at 86% 84%,#1C9FC0 0%,rgba(20,90,140,0) 42%),radial-gradient(circle at 50% 30%,#1B2A86 0%,#141C62 42%,#0B0F3C 100%)'),
    dict(d=fold_d, b='rgba(5,6,34,.62)'), dict(d=fold_l, b='linear-gradient(100deg,rgba(176,120,255,.55) 0%,rgba(80,130,255,.5) 45%,rgba(140,230,255,.75) 100%)'), dict(d=head, b='radial-gradient(circle at 60% 24%,#5D86F0 0%,rgba(70,104,220,0) 34%),linear-gradient(98deg,#3A3AA8 0%,#3F5FD0 46%,#4F8BE6 100%)'), dict(d=stars, b='#EAF6FF'),
    dict(d=face_d, b='linear-gradient(98deg,#160F4C 0%,#101A5C 100%)'), dict(d=face_l, b='linear-gradient(90deg,#C08CFF 0%,#B9A2FF 40%,#C9F1FF 56%,#F4FEFF 74%)'), dict(d=glow, b=g(fx) + ',' + g(ex)), dict(d=eyes, b='#FBFFFF')]
xs = [T(p) for p in B]; R = max(np.hypot(x - 32, y - 32) for x, y in [T(p) for G in (COL, SHO) for g in G for p in g] + [T(p) for p in HEM]); fit = round(30 / R, 2); out = dict(g='rgba(110,190,255,.85)', l=L)
print('fit', fit, 'bytes', len(json.dumps(out)), 'y', T((0, 60)), T((0, 1714)), T((-166, 0)))
if '--write' in sys.argv:
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html'); s = open(p, encoding='utf8').read(); i = s.index('const EMBLEMS = ') + 16; k = s.index('"watcher": ', i) + 11; o, e = json.JSONDecoder().raw_decode(s, k); s = s[:k] + json.dumps(out) + s[e:]
    m = re.search(r'const EM_FIT = [^\n]*?"?watcher"?: ?([.\d]+)', s); s = s[:m.start(1)] + f(fit) + s[m.end(1):]; open(p, 'w', encoding='utf8').write(s); print('written')
