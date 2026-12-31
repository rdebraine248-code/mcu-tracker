# The Watcher's insignia (owner, 31 December 2026: "We can improve him a little bit"), drawn from how What If...? has him: the tall bald head with its small, low face, and the cape's collar standing out behind it in two pairs of points.
# python watcher_emblem.py [--write]  (numpy and scipy; writes EMBLEMS.watcher and its EM_FIT into ../index.html, else prints them)
import sys, re, json, math, os, numpy as np
from scipy.interpolate import splprep, splev
C, Kx, Ky = 453., .0716, .0716; U = lambda P: np.array([(32 + (x - C) * Kx, 1.6 + (y - 50) * Ky) for x, y in P], float); M = lambda P: np.array([(64 - x, y) for x, y in P])
def cur(P, n=22): P = np.array(P, float); t, _ = splprep(P.T, s=0, k=min(3, len(P) - 1)); return np.array(splev(np.linspace(0, 1, n), t)).T
f = lambda v: re.sub(r'(?<![\d])0\.', '.', ('%.2f' % (round(float(v), 2) + 0.0))).rstrip('0').rstrip('.') or '0'
def d(P, shut=True):
    P = np.round(np.asarray(P), 2); o = f'M{f(P[0][0])} {f(P[0][1])}'; q = P[0]; first = True
    for p in P[1:]: e = np.round(p - q, 2); q = q + e; a, b = f(e[0]), f(e[1]); a, b = ('0' if a in ('-0', '') else a), ('0' if b in ('-0', '') else b); o += ('l' if first else ('' if a[0] == '-' else ' ')) + a + ('' if b[0] == '-' else ' ') + b; first = False
    return o + ('Z' if shut else '')
def stroke(P, w0, w1=None, w2=None):   # a line with a body: thin at both ends unless told
    P = np.asarray(P, float); w1 = w0 if w1 is None else w1; w2 = w0 if w2 is None else w2; t = np.linspace(0, 1, len(P)); w = np.interp(t, (0, .5, 1), (w0, w1, w2)) / 2; T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None] + 1e-9; N = np.stack([-T[:, 1], T[:, 0]], 1); return np.vstack([P + N * w[:, None], (P - N * w[:, None])[::-1]])
both = lambda *S: ''.join(d(q) for s in S for q in (s, M(s)))
# left half, from the top of the head round the collar and down the shoulder
top = cur(U([(453, 138), (395, 145), (338, 180)]), 10); coll = np.vstack([cur(U([(338, 180), (232, 140), (128, 46)]), 14), cur(U([(128, 46), (142, 170), (176, 305)]), 12)[1:], cur(U([(176, 305), (112, 290), (50, 244)]), 9)[1:], cur(U([(50, 244), (96, 400), (190, 545), (262, 618)]), 16)[1:]]); sh = np.vstack([cur(U([(262, 618), (205, 588), (142, 574)]), 8)[1:], cur(U([(142, 574), (72, 632), (28, 730), (14, 903)]), 14)[1:]])
half = np.vstack([top, coll[1:], sh]); sil = np.vstack([half, M(half)[::-1]])
def inset(P, q):   # drawn in by q all the way round
    n = np.gradient(P, axis=0); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9; n = np.stack([n[:, 1], -n[:, 0]], 1); A = .5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]); return P - n * q * (1 if A > 0 else -1)
import cv2
def shrink(P, q, k=40): m = np.zeros((66 * k, 66 * k), np.uint8); cv2.fillPoly(m, [np.round((P + 1) * k).astype(np.int32)], 255); e = cv2.erode(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(2 * q * k) | 1,) * 2)); c = max(cv2.findContours(e, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len); return cv2.approxPolyDP(c, 1.6, True)[:, 0] / k - 1
inn = shrink(sil, .62)
head = cur(U([(453, 138), (372, 154), (306, 214), (272, 300), (268, 385), (284, 462), (306, 545), (346, 615), (402, 666), (453, 684)]), 40); full = np.vstack([head, M(head)[::-1][1:]])
face = both(stroke(cur(U([(276, 392), (252, 398), (254, 446), (278, 498), (296, 520)])), .3, .62, .3), stroke(cur(U([(318, 470), (354, 452), (400, 453), (438, 474)])), .2, .78, .5),
    stroke(cur(U([(436, 500), (420, 546), (427, 564), (442, 561)])), .25, .6, .3), stroke(cur(U([(398, 562), (381, 588), (376, 612)])), .15, .42, .15), stroke(cur(U([(350, 506), (376, 511), (404, 506)]), 12), .15, .34, .15), stroke(cur(U([(312, 486), (323, 532), (346, 580)]), 14), .15, .4, .15))
face += d(stroke(cur(np.vstack([U([(390, 621), (420, 612), (453, 615)]), M(U([(420, 612), (390, 621)]))]), 26), .2, .8, .2)) + d(stroke(cur(np.vstack([U([(428, 640), (453, 636)]), M(U([(428, 640)]))]), 14), .15, .4, .15))
rim = d(np.vstack([full, full[:1]]), False)[0:0] + d(full) + d(shrink(full, .42)[::-1])
fold = both(stroke(cur(U([(262, 618), (320, 690), (392, 734), (453, 748)]), 18), .5, .7, .6), stroke(cur(U([(176, 598), (262, 730), (352, 806), (453, 838)]), 20), .3, .62, .5), stroke(cur(U([(112, 620), (150, 760), (206, 900)]), 14), .3, .5, .3), stroke(cur(U([(372, 818), (366, 860), (366, 902)]), 8), .3, .5, .4), stroke(cur(U([(262, 618), (214, 480), (190, 330), (240, 205), (330, 190)]), 20), .2, .42, .2) if False else stroke(cur(U([(150, 88), (196, 260), (232, 420), (268, 560)]), 18), .15, .40, .15))
eye = np.vstack([cur(U([(342, 480), (374, 466), (410, 470), (438, 487)]), 12), cur(U([(438, 487), (410, 497), (372, 496), (342, 480)]), 12)[1:-1]]); ec = eye.mean(0)
r = np.random.default_rng(9); stars = []; inp = lambda P, p: cv2.pointPolygonTest(np.float32(P), (float(p[0]), float(p[1])), True)
while len(stars) < 58:
    p = r.uniform((1, 3), (63, 62)); g = inp(full, p)
    if inp(inn, p) < .8 or g > -.6 and (g < 1.4 or p[1] > 27) or any(np.hypot(*(p - q[0])) < 2.3 for q in stars): continue
    stars.append((p, r.choice((.22, .3, .42), p=(.5, .35, .15))))
st = ''.join(f'M{f(p[0] - q)} {f(p[1])}a{f(q)} {f(q)} 0 1 0 {f(2 * q)} 0a{f(q)} {f(q)} 0 1 0 {f(-2 * q)} 0' for p, q in stars)
for x, y, q in ((11.2, 12.5, 1.5), (53.4, 20.5, 1.2), (10.4, 53.5, 1.3), (41.5, 13.5, 1.1), (54.6, 55.2, 1.6)): st += f'M{f(x)} {f(y - q)}L{f(x + q * .16)} {f(y - q * .16)}L{f(x + q)} {f(y)}L{f(x + q * .16)} {f(y + q * .16)}L{f(x)} {f(y + q)}L{f(x - q * .16)} {f(y + q * .16)}L{f(x - q)} {f(y)}L{f(x - q * .16)} {f(y - q * .16)}Z'
ex, ey = f(ec[0]), f(ec[1]); fx = f(64 - ec[0]); g = lambda x: f'radial-gradient(ellipse 5.6px 4px at {x}px {ey}px,rgba(150,225,255,.75) 0%,rgba(90,180,255,.26) 48%,rgba(80,170,255,0) 100%)'
L = [dict(d=d(sil), b='linear-gradient(200deg,#D8F4FF 0%,#5FC0FF 40%,#2F6BE0 100%)'), dict(d=d(inn), b='radial-gradient(circle at 24% 86%,#8B3FC8 0%,rgba(80,40,160,0) 36%),radial-gradient(circle at 80% 80%,#1FA7B8 0%,rgba(20,90,140,0) 38%),radial-gradient(circle at 50% 46%,#0A0F30 0%,rgba(10,15,48,0) 52%),linear-gradient(180deg,#1C2F86 0%,#16226E 50%,#1E1C66 100%)'),
    dict(d=d(full), b='linear-gradient(105deg,rgba(150,215,255,.34) 0%,rgba(60,110,200,.20) 22%,rgba(20,40,110,.35) 60%,rgba(170,120,255,.26) 100%)'), dict(d=st, b='#EAF6FF'), dict(d=fold, b='rgba(120,190,255,.62)'), dict(d=rim + face, b='#8FD6FF'), dict(d=d(cur(U([(300, 440), (300, 540), (453, 545), (606, 540), (606, 440), (453, 430), (300, 440)]), 30)), b=g(ex) + ',' + g(fx)), dict(d=both(eye), b='#F6FDFF')]
R = np.hypot(*(sil - 32).T).max(); fit = round(30 / R, 2); out = dict(g='rgba(110,200,255,.9)', l=L)
print('fit', fit, 'bytes', len(json.dumps(out)))
if '--write' in sys.argv:
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'index.html'); s = open(p, encoding='utf8').read(); i = s.index('const EMBLEMS = ') + 16; k = s.index('"watcher": ', i) + 11; o, e = json.JSONDecoder().raw_decode(s, k); s = s[:k] + json.dumps(out) + s[e:]; s, n = re.subn(r'(const EM_FIT = \{[^}]*watcher: )[\d.]+', lambda m: m[1] + f(fit), s); assert n == 1; open(p, 'w', encoding='utf8').write(s); print('written; it was', len(json.dumps(o)), 'bytes')
