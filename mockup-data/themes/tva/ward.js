// What the TVA's done to an Extras box you can't open yet (ward.js): it's been pruned, and the burn stopped half way (owner, 2 January 2027: "Maybe TVA, it's a half pruned or half dusted"). Where it went there's nothing, not even the box's own edge; when its branch is let be, it grows back.
// Made of the screen's own squares, each one there or gone, so it's one of this theme's screens and not a picture of a fire
WARD.of.tva = (() => { const C = 2.5, F = new Map(), cl = v => v < 0 ? 0 : v > 1 ? 1 : v, HEAT = [[255, 244, 206], [255, 196, 96], [255, 140, 40], [214, 74, 18], [120, 30, 10], [46, 14, 7]];
  const heat = k => { const u = cl(k) * (HEAT.length - 1), a = HEAT[u | 0], b = HEAT[Math.min(HEAT.length - 1, (u | 0) + 1)], f = u % 1; return [0, 1, 2].map(i => a[i] + (b[i] - a[i]) * f); };
  // how long each spot holds: the left goes last, and the burn runs ahead along a few veins
  function field(W, H, n) { const k = [W, H, n].join(); if (F.has(k)) return F.get(k); const a = WARD.cloud(W, H, 34, 60 + n * 13, 4), b = WARD.cloud(W, H, 7, 7 + n * 31, 2), o = new Float32Array(W * H); for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < W; x++, i++) o[i] = 1 - x / W + (a[i] - .5) * .86 + (b[i] - .5) * .16 + Math.max(0, .5 - x / W) * 2.2; F.set(k, o); return o; }
  const S = document.createElement("canvas"), s = S.getContext("2d"), ASH = Float32Array.from({ length: 8192 }, WARD.rng(5));
  function draw(g, w, h, q, o) { const W = Math.ceil(w / C), H = Math.ceil(h / C), f = field(W, H, o.n), e = q * q * (3 - 2 * q), T = .5 - e * 1.06, im = s.createImageData(S.width = W, S.height = H), d = im.data, r = Math.random, lit = .05 + .1 * Math.sin(Math.PI * q), u0 = -.035;
    for (let i = 0, j = 0; i < f.length; i++, j += 4) { const u = T - f[i], x = i % W, y = i / W | 0;
      if (u > lit) { d[j] = 11; d[j + 1] = 6; d[j + 2] = 3; d[j + 3] = 255; const k = u - lit; if (k < .12 && ASH[i & 8191] > .94 + k * .5 && (!q || r() > .3)) { const c = heat(.3 + k * 2.2); d[j] = c[0]; d[j + 1] = c[1]; d[j + 2] = c[2]; } }
      else if (u > 0) { const c = heat(u / lit * (q ? .86 + r() * .2 : 1)); d[j] = c[0]; d[j + 1] = c[1]; d[j + 2] = c[2]; d[j + 3] = 255; }
      else if (u > u0) { d[j] = 30; d[j + 1] = 10; d[j + 2] = 3; d[j + 3] = 225 * (1 - u / u0); } }
    s.putImageData(im, 0, 0); g.save(); g.globalCompositeOperation = "source-over"; g.imageSmoothingEnabled = false; g.drawImage(S, 0, 0, W * C, H * C); g.imageSmoothingEnabled = true; g.globalCompositeOperation = "lighter"; g.filter = "blur(5px)"; g.globalAlpha = .55; for (let i = 0, j = 0; i < f.length; i++, j += 4) { const u = T - f[i]; if (!(u > 0 && u < lit)) d[j + 3] = 0; } s.putImageData(im, 0, 0); g.drawImage(S, 0, 0, W * C, H * C); g.restore();
    // what's left of its edge
    g.fillStyle = "#8A4C20"; for (let x = 0; x < W; x++) { if (f[x] > T) g.fillRect(x * C, 0, C, 1); if (f[(H - 1) * W + x] > T) g.fillRect(x * C, h - 1, C, 1); } for (let y = 0; y < H; y++) { if (f[y * W] > T) g.fillRect(0, y * C, 1, C); if (f[y * W + W - 1] > T) g.fillRect(w - 1, y * C, 1, C); } }
  return { ms: 1700, says: "[ Pruned ]", draw }; })();
