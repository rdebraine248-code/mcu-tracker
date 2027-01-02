# The app's icon (owner, 2 January 2027: "I don't want this to be the Marvel app, right? I want this to be this app"): the datapad itself, its screen lit red, and MCU on it in white block letters.
#   node art.mjs ART; python3 icon.py ART OUT [q|m] name...   (PYTHONPATH as for doors/kit3d.py, with ../doors on it)   pad: wide, MCU · padm: tall, M · comic · movie
import sys, os, time, math, numpy as np, cv2; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'doors'))
from kit3d import *; import mitsuba as mi
lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
pic = lambda p: lin(cv2.imread(p)[..., ::-1].astype(np.float32) / 255.)
def rr(w, h, r, cx=0, cz=0, n=24): return sg.box(cx - w / 2 + r, cz - h / 2 + r, cx + w / 2 - r, cz + h / 2 - r).buffer(r, n)
def cham(w, h, c, r=.02): return sg.Polygon([(-w / 2 + c, -h / 2), (w / 2 - c, -h / 2), (w / 2, -h / 2 + c), (w / 2, h / 2 - c), (w / 2 - c, h / 2), (-w / 2 + c, h / 2), (-w / 2, h / 2 - c), (-w / 2, -h / 2 + c)]).buffer(-r).buffer(r, 16)
def lit(s, im, M, at, w, h, y, k=1., a=1.):   # a screen: a sheet w by h that shines with a picture
    im = im[::-1]; c = np.array([[w / 2, 0, 0, 0], [0, 0, -1, y], [0, h / 2, 0, 0], [0, 0, 0, 1.]]); T = np.eye(4); T[:3, :3] = M; T[:3, 3] = at; s.L.append({'type': 'rectangle', 'to_world': T4(T @ c), 'bsdf': {'type': 'diffuse', 'reflectance': {'type': 'rgb', 'value': [0, 0, 0]}}, 'emitter': {'type': 'area', 'radiance': {'type': 'bitmap', 'bitmap': mi.Bitmap(np.ascontiguousarray((im * k).astype(np.float32))), 'raw': True}}})
def metals(s):
    n1, n2 = noise(1024, 9, 3, 3, 3, .7), noise(1024, 9, 5, 24, .6, .8); s.mat('body', (.27, .28, .30), rough=.34, metal=.85, tex=np.clip(.8 + .5 * (n1 - .5), .2, 1.1), bump=n1, bs=.002); s.mat('edge', (.72, .73, .76), rough=.22, metal=1., tex=np.clip(.85 + .4 * (n2 - .5), .3, 1.1)); s.mat('rub', (.045, .046, .05), rough=.55); s.mat('blk', (.006, .006, .007), rough=.22, spec=.6); s.mat('hole', (.002, .002, .002), rough=.9); s.mat('lens', (.01, .012, .03), rough=.05, spec=1.); s.mat('red', (.9, .05, .04), emit=(5., .18, .14))
def datapad(s, im, w, h, M, at, land=True):   # a machined slab with its corners cut, rubber on them, and the glass let into it
    f = lambda *a, **k: s.plate(*a, M=M, at=at, **k); B = .088; W, H = w + 2 * B, h + 2 * B; c = .11; out = cham(W, H, c); inn = rr(w + .012, h + .012, .030)
    f('body', out.difference(inn), -.035, .060, bv=.014); f('edge', cham(W + .020, H + .020, c + .004).difference(cham(W - .004, H - .004, c)), -.006, .050, bv=.006); f('blk', inn.buffer(.004), -.012, .02, bv=0); f('hole', inn.buffer(.004).difference(rr(w - .002, h - .002, .024)), -.014, -.01, bv=0)
    f('edge', inn.buffer(.010).difference(inn), -.0385, -.02, bv=.003)
    for gx in (-1, 1):   # the grips on its corners, and a screw in each
        for gz in (-1, 1):
            q = cham(W + .050, H + .050, c + .012).difference(cham(W - .030, H - .030, c - .006)).intersection(sg.box(*sorted((gx * (W / 2 - .17), gx * (W / 2 + .1)))[:1], *sorted((gz * (H / 2 - .17), gz * (H / 2 + .1)))[:1], sorted((gx * (W / 2 - .17), gx * (W / 2 + .1)))[1], sorted((gz * (H / 2 - .17), gz * (H / 2 + .1)))[1])); f('rub', q, -.050, .070, bv=.012)
            x, z = gx * (W / 2 - .072), gz * (H / 2 - .072); s.turn('edge', [(0, -.041), (.011, -.041), (.014, -.037), (.014, -.02)], 40, M, np.asarray(at) + np.asarray(M) @ (x, 0, z)); f('hole', sg.box(x - .009, z - .0016, x + .009, z + .0016), -.0415, -.040, bv=0)
    # the long sides: a camera, a light, and ribs to hold it by
    L = lambda u, v: (u, v) if land else (v, u); E = (H if land else W) / 2 - B / 2
    x, z = L(0, E) if land else (0, H / 2 - B / 2); s.turn('hole', [(0, -.0360), (.013, -.0362), (.015, -.0355)], 40, M, np.asarray(at) + np.asarray(M) @ (x, 0, z)); s.turn('lens', [(0, -.040), (.006, -.039), (.009, -.0365)], 40, M, np.asarray(at) + np.asarray(M) @ (x, 0, z)); f('red', sg.Point(x + .05, z).buffer(.0055), -.0365, -.03, bv=0)
    for g in (-1, 1):
        for i in range(-4, 5): X = g * (W / 2 - B / 2 + .006); f('hole', rr(.040, .008, .0035, X, i * .026), -.0362, -.03, bv=0)
    lit(s, im, np.asarray(M), at, w, h, -.0142, 1.)
def shot(s, out, name, q, cam, ex=1.05, bloom=.10, sky=(.012, .012, .014)):
    n = [1536, 512, 1024][q]; im = s.shoot(cam, n, n, [384, 48, 144][q], sky=sky, depth=8); save(f'{out}/{name}.png', film(im, ex, bloom)); return im
def table(s, c=(.020, .016, .017), y=.30): s.mat('back', c, rough=.55, tex=np.clip(.8 + .5 * (noise(1024, 8, 11, 2, 2) - .5), .2, 1.2)); s.plate('back', sg.box(-5, -5, 5, 5), y, y + .1, 0)
def light(s): s.lamp((-1.7, -2.3, 2.6), (0, 0, .1), 2.2, 1.1, (13., 13.6, 15.)); s.lamp((2.3, -1.1, 1.3), (.3, 0, 0), .5, 1.8, (9., 8.2, 8.)); s.lamp((0, -2.2, -2.6), (0, 0, -.2), 2.4, .5, (4., 2.6, 2.4)); s.lamp((-2.6, -.9, -.4), (0, 0, 0), .4, 1.6, (4., 4.4, 5.2))
def pad(art, out, q, name='pad', fov=23.0):
    s = Set(); metals(s); table(s, (.050, .046, .050), .34); M = rot(-7, 'x') @ rot(-9, 'z') @ rot(-6, 'y'); datapad(s, pic(art + '/mcu.png'), 1.30, .93, M, (0, 0, .0)); light(s); shot(s, out, name, q, ('eye', (.030, -4.4, .008), (.030, 0, .008), fov), .95)
def padw(art, out, q): pad(art, out, q, 'padw', 35.0)   # the Android app's own: a phone cuts two thirds out of the middle
def padm(art, out, q):
    s = Set(); metals(s); table(s, (.050, .046, .050), .34); M = rot(-7, 'x') @ rot(-10, 'z') @ rot(-7, 'y'); datapad(s, pic(art + '/m.png'), .98, 1.247, M, (0, 0, 0), False); light(s); shot(s, out, 'padm', q, ('eye', (0, -4.4, 0), (0, 0, 0), 22.6), .95)
def comic(art, out, q):   # lying a little turned, its pages showing down the side, two staples in its back
    s = Set(); table(s, (.016, .017, .020), .05); im = np.power(np.clip(pic(art + '/cover.png'), 0, 1), 1); w, h = 1.02, 1.54; M = rot(-7, 'y'); s.mat('page', (.80, .76, .68), rough=.9); s.mat('edge', (.5, .5, .52), rough=.3, metal=1.); r = rnd(5)
    for i in range(14): s.plate('page', sg.box(-w / 2 + .004, -h / 2 + .006, w / 2 - .004 + .0012 * i, h / 2 - .006), -.012 + i * .0042, -.0095 + i * .0042, 0, rot(-7 - .05 * i, 'y'))
    U = np.linspace(0, 1, 60); V = np.array([(-w / 2 + w * u, -.016 - .020 * (1 - math.exp(-u * 30)) * (1 - u) ** 2 - .03 * max(0, u - .80) ** 2 * 25 * 1, z) for u in U for z in (-h / 2, h / 2)]); F = [t for i in range(59) for t in ((2 * i, 2 * i + 2, 2 * i + 3), (2 * i, 2 * i + 3, 2 * i + 1))]
    s.mat('cover', (1, 1, 1), rough=.25, spec=.5); s.b['cover'] = {'type': 'twosided', 'bsdf': {'type': 'principled', 'base_color': {'type': 'bitmap', 'bitmap': mi.Bitmap(np.ascontiguousarray(np.roll(np.roll(im, im.shape[0] // 2, 0), im.shape[1] // 2, 1)[::-1].astype(np.float32))), 'raw': True, 'wrap_mode': 'repeat'}, 'roughness': .24, 'specular': .45}}; s.uv['cover'] = np.array([w, h]); s.add('cover', V, F)
    Q = T4().rotate([0, 1, 0], -7); s.lamp((-1.5, -2.4, 2.1), (0, 0, 0), 1.9, 1.1, (9.5, 9.3, 9.)); s.lamp((1.9, -1.6, .2), (0, 0, 0), .5, 1.6, (2.4, 2.5, 2.8)); shot(s, out, 'comic', q, ('eye', (0, -4.4, 0), (0, 0, 0), 23.5, (-.12, 0, 1)), 1.1, .05)
def movie(art, out, q):   # the dark, the screen, its light on the seats and the walls
    s = Set(); w, h = 2.7, 1.856; I = np.eye(3); s.mat('wall', (.06, .05, .05), rough=.9); s.mat('seat', (.30, .035, .035), rough=.75, bump=noise(1024, 8, 9), bs=.01); s.mat('cloth', (.34, .02, .022), rough=.85); s.mat('blk', (.01, .01, .01), rough=.8); s.mat('step', (.05, .045, .045), rough=.6); lit(s, pic(art + '/mcu.png'), I, (0, 6, .62), w, h, 0, 1.35); s.plate('blk', sg.box(-3.2, -1.4, 3.2, 2.2), 6.01, 6.1, 0)
    for g in (-1, 1):
        x = np.linspace(0, 1, 90); z = [(g * (w / 2 + .03 + .9 * u), 5.9 + .07 * math.sin(u * 50) + .03 * math.sin(u * 23 + 1)) for u in x]; V = [(a, b, c) for a, b in z for c in (-.75, 2.)]; F = [t for i in range(89) for t in ((2 * i, 2 * i + 2, 2 * i + 3), (2 * i, 2 * i + 3, 2 * i + 1))]; s.add('cloth', V, F); s.box('wall', *sorted((g * 2.3, g * 2.4)), 0, 6, -2, 3, 0)
    s.box('step', -3, 3, 0, 6.2, -1.3, -1.2, 0); s.box('wall', -3, 3, 0, 6.2, 2.1, 2.2, 0)
    for r, y in enumerate((2.5, 3.2, 3.9, 4.6)):
        for i in range(-5, 6): X = (i + (r % 2) * .5) * .46; s.plate('seat', rr(.40, .62, .11, X, -.86 - .02 * r), y, y + .12, .035)
    shot(s, out, 'movie', q, ('eye', (0, -1.6, .30), (0, 6, .36), 25), 1.25, .16)
if __name__ == '__main__':
    art, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True); q = 1 if 'q' in sys.argv[3:] else 2 if 'm' in sys.argv[3:] else 0
    for n in sys.argv[3:]:
        if n not in ('q', 'm'): t0 = time.time(); globals()[n](art, out, q); print(n, round(time.time() - t0, 1), 's', flush=True)
