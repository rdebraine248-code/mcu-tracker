# Tries for the bench (owner, 31 December 2026: "if the emblem is a face, it's hard to do that convincingly"): the thing they'd want off each of them, not the badge
from apart import *
import head
def watcher2(s):   # the one they've nothing of: he's the one looking
    s.cam(-7, -3, 0, (0, 0, 20), 1330, (860, 210)); r = np.random.default_rng(5)
    b = lay(s, lambda b: head.bust(b, 0), (700, 6, 1140, 446), name=0); head.glow(b, fill=.24)
def scepter(s):   # Loki's, and Strucker had it for years: the blade, the claw that held the stone, the stone, the neck, the staff
    view(s); V = [(-.10, 2.1), (.12, 2.75), (.62, 3.5), (.80, 4.5), (.42, 5.9), (-.30, 7.0), (.02, 5.7), (.10, 4.7), (-.02, 3.9), (-.42, 3.2), (-.55, 2.5)]
    side = lambda P: np.stack([P[:, 2], P[:, 0], P[:, 1]], 1)   # the blade stands edge-on to the staff: its width up and down
    def draw(b):
        b.slab([np.array(V)], -.07, .07, side, k=2., wd=.8, hatch=(.06, .45, 62), rule=.10, shade=.28); W = [(-.20, 2.5), (.02, 3.0), (.42, 3.7), (.52, 4.5), (.26, 5.5)]; b.path(side(np.column_stack([W, np.full(5, .075)])), 1.1, 0, False, None, .2)
        b.slab([np.array([(-.62, 2.3), (-.86, 2.9), (-1.02, 3.7), (-.92, 4.5), (-.80, 3.6), (-.62, 3.0), (-.44, 2.5)])], -.06, .06, side, k=1.8, wd=.6, hatch=(.06, .45, 62), rule=.10, shade=.24)
        z = .55; b.axis((0, 0, 2.2), (0, 0, z + .62)); b.lathe([(0, z + .62), (.34, z + .30), (.44, z), (.34, z - .30), (0, z - .62)], k=2., wd=.6, longs=8, kl=1.3, n=8, shade=1.1, pale=.35); b.limb(.70, z, 1.0, 0)
        b.axis((0, 0, z - .62), (0, 0, -.75)); z = -1.6
        for i in range(3): t = np.linspace(0, 1, 20); a = R(i * 120 + 90); q = .30 + .34 * np.sin(t * math.pi * .86); b.tube(np.stack([q * math.cos(a), q * math.sin(a), z + t * .95], 1), .085 * (1 - t * .75) + .01, 1.6, 12, .4, every=4, kr=.5, shade=.24)
        b.lathe([(0, z), (.36, z), (.40, z - .12), (.30, z - .34), (.22, z - .62), (0, z - .62)], k=1.8, wd=.6, rings=[(.36, z - .22)], kr=.8, n=60, shade=.2)
        b.axis((0, 0, z - .62), (0, 0, -3.0)); b.lathe([(0, -3.0), (.20, -3.0), (.20, -4.5), (.26, -4.6), (.26, -4.8), (.18, -4.9), (.18, -7.4), (.24, -7.5), (.10, -8.1), (0, -8.1)], k=1.7, wd=.5, rings=[(.202, v) for v in np.arange(-4.4, -3.0, .14)] + [(.182, v) for v in (-5.2, -5.3, -7.1, -7.2)], kr=.6, n=48, rims=(1, 2, 3, 4, 5, 6, 7, 8), shade=.2)
    put(s, draw, eps=.03)
def shooter(s):   # the thing on his wrist, opened: the nozzle and its dial, the fluid, the works, the cuff
    view(s)
    def draw(b):
        z = 3.3; b.lathe([(0, z + .72), (.16, z + .72), (.20, z + .34), (.50, z + .22), (.50, z - .10), (0, z - .10)], k=1.9, wd=.6, rings=[(.502, z + .06)], kr=.8, n=60, shade=.24); disc(b, .92, z - .34, z - .12, (.84, .62), .9, 1.9, .2); [b.line([(.64 * math.cos(t), .64 * math.sin(t), z - .117)], [(.82 * math.cos(t), .82 * math.sin(t), z - .117)], 1.) for t in np.arange(24) * TAU / 24]
        b.axis((0, 0, z - .34), (0, 0, 1.7)); z = .5   # six charges, standing in their ring
        for i in range(6): T = at(.66 * math.cos(i * TAU / 6 + .5), .66 * math.sin(i * TAU / 6 + .5), z); b.lathe([(0, .72), (.12, .72), (.12, .58), (.24, .50), (.24, -.50), (0, -.50)], T, 1.6, .4, rings=[(.242, v) for v in (.34, -.34)], kr=.8, n=30, shade=.42 if i % 2 else .22, pale=.06 if i % 2 else 0)
        b.lathe([(1.02, z - .16), (1.02, z + .06), (.94, z + .06), (.94, z - .16), (1.02, z - .16)], k=1.7, wd=.5, n=84, shade=.2)
        b.axis((0, 0, z - .5), (0, 0, -1.5)); z = -1.9; disc(b, 1.02, z - .12, z + .06, (.94, .30, .24), .8, 1.8, .16)
        for t, q, n in ((.6, .40, 14), (2.7, .30, 11), (4.6, .34, 12)): c = (.56 * math.cos(t), .56 * math.sin(t)); g = np.repeat(np.where(np.arange(n * 2) % 2, q, q * .82), 2); a = np.linspace(0, TAU, n * 4, endpoint=False); b.slab([np.column_stack([c[0] + g * np.cos(a), c[1] + g * np.sin(a)]), circ(q * .30, 24, c)], z + .06, z + .20, k=1.4, wd=.3, hatch=(.04, .5, 0), rule=0, shade=.24)
        b.axis((0, 0, z - .12), (0, 0, -3.6)); z = -4.6; t = np.linspace(R(-62), R(242), 90); O = np.stack([1.06 * np.cos(t), .92 * np.sin(t), 0 * t], 1); G = np.array([O + (0, 0, z + e) for e in (-.62, .62)]); b.mesh(G, .2); [b.path(g, 1.9, 0, False, None, .7) for g in G]; [b.path(O * 1.003 + (0, 0, z + e), .8) for e in (-.48, .48)]; [b.line(G[0][[k]], G[1][[k]], 1.8, 0, None, .6) for k in (0, -1)]; b.line(G[0][::3], G[1][::3], .45); [b.path(np.stack([(1.063) * np.cos(R(a)) + 0 * circ(.09, 20)[:, 0], .923 * np.sin(R(a)) + circ(.09, 20)[:, 1], z + circ(.09, 20)[:, 0]], 1), 1.) for a in (0, 180)]
    put(s, draw, eps=.03)
if __name__ == '__main__':
    import sys
    for i in sys.argv[2:]: s = Screen(sum(map(ord, i)) % 97); globals()[i](s); s.out(f'{sys.argv[1]}/{i}.png')
