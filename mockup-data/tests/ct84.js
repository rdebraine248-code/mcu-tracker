// a pill takes a touch exactly where it's drawn, at every moment of rising, opening, folding and dropping, and the page takes the rest (owner, 28 December 2026: "touches interact only with
// pills that are on screen"). Real finger touches. ct84 <main's index.html> [map touch]: map = a grid of points against what's drawn, frame by frame; touch = tap, swipe and scroll, on it and beside it
const { chromium } = require('playwright'), fs = require('fs'), path = require('path'), sleep = ms => new Promise(r => setTimeout(r, ms));
const html = process.argv[2] || process.env.ROOT + '/index.html', want = process.argv.slice(3), fails = [], ok = (c, m) => { if (!c) fails.push(m); };
(async () => {
  const b = await chromium.launch();
  const boot = async () => { const ctx = await b.newContext({ viewport: { width: 432, height: 892 }, hasTouch: true, isMobile: true, deviceScaleFactor: 1, reducedMotion: 'no-preference' });
    await ctx.route('http://t/**', r => { const f = path.join(path.dirname(html), new URL(r.request().url()).pathname.slice(1) || path.basename(html)); return fs.existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' }); });
    await ctx.addInitScript(s => localStorage.setItem('mcu-watch-tracker-v1', s), JSON.stringify({ entered: 1, booted: 1, orderPicked: 1, checks: {} }));
    const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); await p.goto('http://t/'); await sleep(1800); await p.waitForFunction(() => document.getElementById('gate').hidden); await sleep(300);   // the start screen first: on a busy machine it is still up at 1.8 s, and its button lies over the pill
    
    await p.evaluate(() => { document.getElementById('whih').style.display = 'none'; const t = document.getElementById('toast'); window.opened = 0; fileAt = () => { opened++; }; window.pageGot = [];
      // what the page itself gets: a click is counted and goes no further, so nothing opens under the test
      document.getElementById('app').addEventListener('click', e => { pageGot.push('click'); e.stopPropagation(); e.preventDefault(); }, true);
      window.L = 'A line long enough to fill the panel and to wrap';
      window.drawn = () => { const R = [...t.querySelectorAll('.cn')].map(e => e.getBoundingClientRect()); return t.classList.contains('show') && R.length === 2 && +getComputedStyle(t).opacity > .05 ? { l: R[0].left, t: R[0].top, r: R[1].right, b: R[1].bottom } : null; };
      window.pill = () => { clearTimeout(toastTimer); clearTimeout(sayTm); hudRun++; hudGone(t); sayQ.length = 0; sayBusy = sayOwn = false; t.removeAttribute('style'); opened = 0; pageGot.length = 0; window.scrollTo(0, 400); window.t0 = performance.now(); say(L, null, 'Agent File · New Asgard', 1200, false, undefined, undefined, true); }; });
    return p; };
  const D = {
    map: async () => { const p = await boot();
      const r = await p.evaluate(() => new Promise(done => { pill(); const t = document.getElementById('toast'), end = hudOpenMs(L) + 2400, out = { frames: 0, over: 0, under: 0, worst: 0, when: [], small: 0 };
        const f = () => { const now = performance.now() - t0, d = drawn(); if (d) { out.frames++; if (d.r - d.l < 40) out.small++;
            for (let x = 6; x < innerWidth; x += 14) for (let y = innerHeight - 290; y < innerHeight - 4; y += 11) { const e = document.elementFromPoint(x, y), h = !!e && t.contains(e), g = Math.max(d.l - x, x - d.r, d.t - y, y - d.b);
              if (h && g > 10) { out.over++; out.worst = Math.max(out.worst, g); out.when.push(Math.round(now)); } if (!h && g < -2) { out.under++; out.when.push(-Math.round(now)); } } }
          now < end ? requestAnimationFrame(f) : done(out); }; f(); }));
      ok(r.frames > 40 && r.small > 6, 'the pill was not watched long enough ' + JSON.stringify(r).slice(0, 120)); ok(!r.over, `it takes touches where it isn't drawn: ${r.over} points, up to ${Math.round(r.worst)}px off, at ${[...new Set(r.when)].slice(0, 12)} ms`); ok(!r.under, `it misses touches where it is drawn: ${r.under} points, at ${[...new Set(r.when)].slice(0, 12)} ms`); ok(!p.errs.length, 'page errors ' + p.errs[0]); await p.context().close(); },
    touch: async () => { const p = await boot(), c = await p.context().newCDPSession(p), T = (type, q) => c.send('Input.dispatchTouchEvent', { type, touchPoints: q ? [{ x: q[0], y: q[1] }] : [] }), open = await p.evaluate(() => hudOpenMs(L) + 1200);
      for (const [ms, ph] of [[200, 'rising'], [540, 'closed'], [800, 'opening'], [open + 400, 'folding'], [open + 600, 'closed again'], [open + 850, 'dropping']]) for (const [where, act] of [['on', 'tap'], ['on', 'swipe'], ['beside', 'tap'], ['beside', 'scroll']]) {
        await p.evaluate(ms => new Promise(r => { pill(); const f = () => performance.now() - t0 >= ms ? r() : requestAnimationFrame(f); f(); }), ms);
        const d = await p.evaluate(() => drawn()), n = `${ph}, ${act} ${where} it: `; if (!d) { fails.push(n + 'no pill'); continue; } const q = where === 'on' ? [(d.l + d.r) / 2, (d.t + d.b) / 2] : [Math.max(8, d.l - 34), (d.t + d.b) / 2 - 6];
        const y = await p.evaluate(() => scrollY); await T('touchStart', q); if (act !== 'tap') for (let k = 1; k <= 8; k++) { await T('touchMove', act === 'swipe' ? [q[0] + k * 14, q[1]] : [q[0], q[1] - k * 16]); await sleep(8); } await T('touchEnd'); await sleep(320);
        const s = await p.evaluate(() => ({ gone: !document.getElementById('toast').classList.contains('show') || document.getElementById('toast')._closing, opened, got: pageGot.length, y: scrollY }));
        if (where === 'on') { ok(act === 'tap' ? s.opened === 1 : s.gone && !s.opened, n + JSON.stringify(s)); ok(!s.got && s.y === y, n + 'the page got it too'); }
        else { ok(!s.opened, n + 'the pill took it'); ok(act === 'tap' ? s.got === 1 : s.y - y > 60, n + 'the page did not get it ' + (s.y - y)); } }
      // a tap that starts on the page and ends with the pill under the finger is still the page's
      await sleep(1500);   // the page has stopped gliding from the scroll before: a tap that stops a glide is the browser's own
      await p.evaluate(() => { pill(); });   // where the closed frame comes to rest, touched before it gets there
      const b0 = await p.evaluate(() => { const t = document.getElementById('toast'), r = t.getBoundingClientRect(), bot = parseFloat(getComputedStyle(t).bottom); return [innerWidth / 2, innerHeight - bot - t.offsetHeight / 2]; });
      await T('touchStart', b0); await sleep(300); const on = await p.evaluate(q => { const d = drawn(); return !!d && q[1] > d.t - 6 && q[1] < d.b + 6; }, b0); await T('touchEnd'); await sleep(200); const e = await p.evaluate(() => ({ opened, got: pageGot.length }));
      ok(on, 'the pill did not slide under the finger, nothing was tried ' + b0); ok(!e.opened && e.got === 1, 'a tap on the page went to the pill that slid under it ' + JSON.stringify(e));
      // and right after a pill is swiped off, the next tap on the page counts
      await p.evaluate(() => new Promise(r => { pill(); setTimeout(r, 1900); })); const d = await p.evaluate(() => drawn()), m = [(d.l + d.r) / 2, (d.t + d.b) / 2]; await T('touchStart', m); for (let k = 1; k <= 6; k++) { await T('touchMove', [m[0] + k * 18, m[1]]); await sleep(8); } await sleep(120); await T('touchEnd'); await sleep(60);   // the finger rests before it lifts: after a flick the browser itself swallows a quick tap, as it does to stop any fling
      await T('touchStart', m); await sleep(20); await T('touchEnd'); await sleep(200);
      ok(await p.evaluate(() => pageGot.length === 1 && !opened), 'the tap right after a swipe was lost'); ok(!p.errs.length, 'page errors ' + p.errs[0]); await p.context().close(); }
  };
  for (const k of want.length ? want : Object.keys(D)) try { await D[k](); } catch (e) { fails.push(k + ' ' + e.message.split('\n')[0]); }
  await b.close(); console.log(fails.length ? 'FAIL ct84\n- ' + fails.join('\n- ') : 'PASS ct84 ' + want.join(' ')); process.exit(fails.length ? 1 : 0);
})();
