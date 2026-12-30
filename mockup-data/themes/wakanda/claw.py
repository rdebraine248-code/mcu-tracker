# the dock's claws: the Panther's necklace, each one a horn of polished vibranium worked out as a real curved solid and lit from up on the left, so it reads as metal and not as a flag.
# owner, 30 December 2026: "i liked the necklace designed although it needed a bit of refocus and improvement". python3 claw.py -> art/{claw,clawon,nub}.webp (three pixels to one)
import os, sys; import numpy as np, cv2; from PIL import Image, ImageFilter
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art'); SS = 2; K = 3 * SS
def smooth(a, b, x): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def ramp(l, stops):
    xs = [s[0] for s in stops]; return np.stack([np.interp(l, xs, [int(s[1][i:i + 2], 16) for s in stops]) for i in (1, 3, 5)], -1)
SILVER = [(0, '#0D0913'), (.16, '#2C2539'), (.36, '#6D6681'), (.56, '#A9A3BB'), (.74, '#D6D2E1'), (.9, '#F3F1F8'), (1, '#FFFFFF')]
VIOLET = [(0, '#16052A'), (.16, '#38125F'), (.36, '#6A2BA6'), (.56, '#9A52DC'), (.74, '#BF85F6'), (.9, '#E6CCFF'), (1, '#FFFFFF')]
def claw(W, H, w0, length, hook, on=False, plain=False, x0=None):
    w, h = W * K, H * K; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); xx = (xx + .5) / K; yy = (yy + .5) / K; x0 = w0 / 2 + 2 if x0 is None else x0
    n = 900; t = np.linspace(0, 1, n); cx = x0 + hook * t ** 2.1 - hook * .20 * np.sin(np.pi * np.clip(t * 1.15, 0, 1)); cy = length * t; wd = w0 * np.clip(1 - t ** 1.34, 0, 1) ** .92
    tx, ty = np.gradient(cx), np.gradient(cy); L = np.hypot(tx, ty); tx /= L; ty /= L; ds = np.gradient(np.cumsum(L)); P = np.stack([xx.ravel(), yy.ravel()], 1); best = np.full(len(P), 1e9, np.float32); idx = np.zeros(len(P), int)
    for i in range(0, n, 2):   # the slice of the horn each point lies in
        dx, dy = P[:, 0] - cx[i], P[:, 1] - cy[i]; d = np.abs(dx * tx[i] + dy * ty[i]) + np.where(np.abs(dy * tx[i] - dx * ty[i]) > w0 * .7, 9, 0); m = d < best; best[m] = d[m]; idx[m] = i
    dx, dy = P[:, 0] - cx[idx], P[:, 1] - cy[idx]; f = np.clip(idx + (dx * tx[idx] + dy * ty[idx]) / L[idx], -40, n - 1); I = lambda v: np.interp(f, np.arange(n), v)
    T = np.clip(f / (n - 1), 0, 1).reshape(h, w); half = (I(wd) / 2).reshape(h, w); lat = (P[:, 0] - I(cx)) * I(ty) - (P[:, 1] - I(cy)) * I(tx); u = lat.reshape(h, w) / np.maximum(half, .05); inside = (np.abs(u) < 1) & (best.reshape(h, w) < .6)
    U = np.clip(np.abs(u), 0, 1); keel = smooth(.30, .95, T) * .30; z = np.where(np.abs(u) < 1, half * ((1 - U ** 2.3) ** .5 + keel * (1 - U)), 0).astype(np.float32); Z = cv2.GaussianBlur(z, (0, 0), K * .30)
    gy, gx = np.gradient(Z, 1 / K); g = np.hypot(gx, gy); s = np.minimum(1, 3.2 / np.maximum(g, 1e-6)); gx *= s; gy *= s; nz = 1 / np.sqrt(1 + gx * gx + gy * gy); nx, ny = -gx * nz, -gy * nz
    def lobe(l, p):
        l = np.array(l, float); l /= np.linalg.norm(l); r = np.stack([2 * nz * nx, 2 * nz * ny, 2 * nz * nz - 1]); return np.clip(r[0] * l[0] + r[1] * l[1] + r[2] * l[2], 0, 1) ** p
    d = np.clip(nx * -.52 + ny * -.42 + nz * .74, 0, 1)
    lum = .27 + .54 * d + .26 * lobe((-.55, -.35, .75), 5) + .75 * lobe((-.90, -.14, .40), 40) - .14 * smooth(-.1, .75, u) - .06 * smooth(.5, 1, T)
    lum += .75 * lobe((.90, .04, -.12), 7)   # the light come round behind the inner side
    lum -= .34 * np.exp(-(T / .13) ** 2)     # the collar's shadow on the root
    if on: lum = lum * .80 + .22 * (1 - U ** 2) * (1 - T * .45)
    col = ramp(np.clip(lum, 0, 1), VIOLET if on else SILVER)
    vio = np.array([190, 122, 246.]) if not on else np.array([255, 240, 255.]); edge = lobe((.92, .30, .22), 14) * (.55 if not on else .35); col = col * (1 - edge[..., None] * .6) + vio * edge[..., None] * .6
    def cut(m, a=1.0):   # a line engraved: dark in the cut, violet light down in it, a bright lip under
        nonlocal col; m = np.clip(m, 0, 1)[..., None] * a; lip = np.roll(np.roll(m, K // 2, 0), K // 3, 1); col = col + (np.array([255, 255, 255.]) - col) * np.clip(lip - m, 0, 1) * .55; col = col * (1 - m) + (np.array([70, 28, 116.]) if not on else np.array([255, 246, 255.])) * m
    if not plain:
        fade = smooth(.05, .13, T) * (1 - smooth(.72, .84, T)); line = lambda c, wpx: np.clip(1.3 - np.abs((u - c) * half) / wpx * 1.3, 0, 1)
        cut(line(-.80, .62) * fade, .9)
        for t0, a in ((.735, 1), (.80, .8)): cut(np.clip(1.4 - np.abs((T - t0) * length + np.abs(u) * half * .75 - 1.6) / .62, 0, 1) * (np.abs(u) < .6), a * .92)
    a = inside.astype(np.float32) * 255; im = Image.fromarray(np.dstack([np.clip(col, 0, 255), a]).astype(np.uint8), 'RGBA')
    return im.resize((W * 3, H * 3), Image.LANCZOS)
if __name__ == '__main__':
    q = int(sys.argv[1]) if len(sys.argv) > 1 else 66
    for n, im in (('claw', claw(66, 66, 46, 64, 22)), ('clawon', claw(66, 66, 46, 64, 22, on=True)), ('nub', claw(26, 34, 15, 32, 8, plain=True))):
        im.save(f'{OUT}/{n}.webp', quality=q + 18, method=6)
        print(n, im.size, os.path.getsize(f'{OUT}/{n}.webp'))
