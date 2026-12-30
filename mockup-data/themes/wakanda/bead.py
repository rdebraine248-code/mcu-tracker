# the Kimoyo bead that brings up what the app has to say, after the film's own (owner, 30 December 2026: "i get the pill design but its not my favorite look it can be improved. Look up references on the bead comms thing they use").
# In the film a call comes out of one bead lying in the palm: dark metal, a ring cut round its top that lights, and on its side the sign of what it's for (for calls, a star of eight). python3 bead.py -> art/{call,callon}.webp (three pixels to one)
import os; import numpy as np, cv2; from PIL import Image
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art'); SZ = 44; R = 19.5; SS = 3; K = 3 * SS; N = SZ * K
def smooth(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
yy, xx = np.mgrid[0:N, 0:N].astype(np.float32); x = ((xx + .5) / K - SZ / 2) / R; y = ((yy + .5) / K - SZ / 2) / R; r = np.hypot(x, y); ins = r < 1; z = np.sqrt(np.clip(1 - r * r, 0, 1))
# seen from a little above: turn the ball so its top leans to us
T = np.radians(38); ux, uy, uz = x, -y, z; vy = uy * np.cos(T) + uz * np.sin(T); vz = -uy * np.sin(T) + uz * np.cos(T); vx = ux   # the bead's own axes: vy up through its ring
lat = np.degrees(np.arccos(np.clip(vy, -1, 1)))
# the ring round its mouth, and the hollow in it
ring = smooth(2.6, 1.2, np.abs(lat - 27)); bowl = smooth(24.5, 21.5, lat)
# the star, cut into its front
C = np.array([0, np.sin(np.radians(15)), np.cos(np.radians(15))]); U = np.array([1., 0, 0]); V = np.cross(C, U)
su = vx * U[0] + vy * U[1] + vz * U[2]; sv = vx * V[0] + vy * V[1] + vz * V[2]; fr = vx * C[0] + vy * C[1] + vz * C[2] > 0; sr = np.hypot(su, sv); sa = np.arctan2(sv, su); k = np.round(sa / (np.pi / 4)) * np.pi / 4
off = np.abs(sr * np.sin(sa - k)); star = smooth(.060, .032, off) * smooth(.36, .33, sr) * fr; star = np.maximum(star, 0)
# light: one soft window high on the left, a strip behind on the right, a violet floor; dark polished metal
def env(dx, dy, dz):
    lobe = lambda l, p: np.clip((dx * l[0] + dy * l[1] + dz * l[2]) / np.linalg.norm(l), 0, 1) ** p
    return .075 + 1.25 * lobe((-.62, .74, .52), 16) + .42 * lobe((-.5, .5, .7), 3) + .55 * lobe((.95, .12, .02), 11) + .10 * lobe((0, 1, .1), 2), .42 * lobe((.25, -1, .25), 3)
rx, ry, rz = 2 * uz * ux, 2 * uz * uy, 2 * uz * uz - 1; w, v = env(rx, ry, rz); rng = np.random.default_rng(4); grain = cv2.GaussianBlur(rng.normal(0, 1, (N, N)).astype(np.float32), (0, 0), K * .22); grain /= grain.std()
lum = w * .82 + .10 * np.clip(-ux * .5 + uy * .5 + uz * .6, 0, 1) + grain * .012; lum *= 1 - .35 * smooth(.72, 1, r); col = np.stack([lum * 214 + v * 128, lum * 208 + v * 66, lum * 226 + v * 190], -1) + np.array([12, 10, 16])
col *= (1 - .78 * bowl)[..., None]; col += (bowl * smooth(22, 8, lat) * .0)[..., None]
cut = np.clip(np.maximum(ring, star), 0, 1); lip = np.clip(np.roll(cut, K // 2, 0) - cut, 0, 1) * .5
off_ = col * (1 - cut * .82)[..., None] + (np.array([190, 180, 210.]) - 0) * lip[..., None] * .5
alpha = smooth(1.0, .975, r)
def save(rgb, a, n, q):
    im = Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.clip(a, 0, 1) * 255]).astype(np.uint8), 'RGBA').resize((SZ * 3, SZ * 3), Image.LANCZOS); im.save(f'{OUT}/{n}.webp', quality=q, method=6); print(n, im.size, os.path.getsize(f'{OUT}/{n}.webp'))
save(off_, alpha, 'call', 88)
# lit: only the light, laid over it: white in the cut, violet round it, a little of it down inside the ring
b1 = cv2.GaussianBlur(cut.astype(np.float32), (0, 0), K * .55); b2 = cv2.GaussianBlur(cut.astype(np.float32), (0, 0), K * 2.0); inn = bowl * smooth(2, 23, lat) * .55
a = np.clip(cut + b1 * .75 + b2 * .9 + inn, 0, 1); c = np.array([178, 104, 246.]) + (np.array([255, 250, 255.]) - np.array([178, 104, 246.])) * np.clip(cut * 1.0 + b1 * .35, 0, 1)[..., None]
save(c, a * smooth(1.12, 1.0, r), 'callon', 84)
