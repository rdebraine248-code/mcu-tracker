// The branches never start from nothing (owner, 1 January 2027: "That doesn't make sense, does it?"): watched out of turn, Loki S1 stays in sight just below Reveal and they
// split off there, in both orders; Reveal and Hide leave it be; unchecked, they go with it. node tests/ct98.js ROOT [theme ...]
process.env.ROOT = require('path').resolve(process.argv[2] || 'out/mainroot'); const L = require('../themes/check/lib.js'), T = process.argv.slice(3);
(async () => { let bad = 0; const ok = (c, m, x) => { console.log((c ? 'ok   ' : 'FAIL ') + m, c || x === undefined ? '' : JSON.stringify(x)); if (!c) bad++; };
  for (const th of T.length ? T : ['shield']) { const x = await L.boot(th, { sat: 0, dpr: 1, none: 1 }), p = x.p, S = (f, a) => p.evaluate(f, a); await p.quiet();
    await S(() => { window.LOOK = () => { const q = s => document.querySelector(s), fold = q('.tl-fold'), rows = [...document.querySelectorAll('.tl-list > li')], sp = q('.tl-row[data-tl="Loki S1"]'), li = sp && sp.closest('li');
        const drawn = rows.filter(r => r.querySelector('.tl-br, .tl-fold [data-ln="fox"]') || r.matches('.tl-fold') && r.querySelector('[data-ln="fox"]')), one = drawn[0];
        const y2 = e => e ? +e.getAttribute('y2') : null, main = l => l && y2(l.querySelector('.tl-lanes > svg:not(.tl-br) [data-ln="main"]'));
        return { btn: fold ? fold.innerText.trim().split('\n')[0].toLowerCase() : '', after: !!(fold && li && fold.nextElementSibling === li), first: one ? (one === li ? 'Loki S1' : one.innerText.slice(0, 30)) : '', paths: li ? li.querySelectorAll('.tl-br path').length : 0, foldTo: fold ? main(fold) : 0, lokiTo: main(li), on: sp && sp.getAttribute('aria-pressed'), br: document.querySelectorAll('.tl-list > li.br').length,
          show: li ? +getComputedStyle(li.querySelector('.tl-text')).opacity * +getComputedStyle(li).opacity : 0, gap: fold && li ? Math.round(li.getBoundingClientRect().top - fold.getBoundingClientRect().bottom) : 0, y: Math.round(scrollY) }; }; });
    for (const m of ['universe', 'release']) { const n = `${th} ${m}: `;
      await S(m => { state.checks = {}; delete state.tlOpen; delete state.trOpen; delete state.mvEver; state.tlMode = m; state.mode = 'timeline'; const M = TLX().filter(e => e.lane === 'main'); M.slice(0, 3).forEach(e => setAll(e.t, true)); persist(); renderAll(); }, m); await L.w(500);
      let a = await S(() => LOOK()); ok(a.btn === 'reveal' && !a.br && !a.first, n + 'before Loki S1, one line and Reveal', a);
      await S(() => { setAll('Loki S1', true); persist(); renderAll(); }); await L.w(700); a = await S(() => LOOK());
      ok(a.btn === 'reveal' && a.after && a.first === 'Loki S1' && a.paths === 4 && a.on === 'true' && a.br > 20 && !a.gap, n + 'Loki S1 out of turn: it stands below Reveal, and all four split off it', a); ok(a.foldTo === 100 && a.lokiTo === 50, n + 'the line runs into it and stops there', a);
      const btn = p.locator('.tl-foldbtn'); await btn.scrollIntoViewIfNeeded(); await L.w(200);
      const watch = () => S(() => { window.LOW = 1; const t0 = performance.now(), f = () => { const r = document.querySelector('.tl-row[data-tl="Loki S1"]'); LOW = Math.min(LOW, r ? +getComputedStyle(r.querySelector('.tl-text')).opacity : 0); if (performance.now() - t0 < 1500) requestAnimationFrame(f); }; f(); });
      await watch(); await btn.tap(); await L.w(1700); a = await S(() => LOOK()); ok(a.btn === 'hide' && a.lokiTo === 100 && a.first === 'Loki S1' && await S(() => LOW) === 1, n + 'Reveal: the whole line, Loki S1 never goes out', [a, await S(() => LOW)]);
      ok(await S(() => document.querySelectorAll('.tl-list > li[data-lane="main"]').length === TLX().filter(e => e.lane === 'main').length), n + 'every title is there');
      await watch(); await btn.tap(); await L.w(2400); a = await S(() => LOOK()); ok(a.btn === 'reveal' && a.after && a.first === 'Loki S1' && a.foldTo === 100 && a.lokiTo === 50 && await S(() => LOW) === 1, n + 'Hide: as it was, Loki S1 never goes out', [a, await S(() => LOW)]);
      await p.locator('.tl-row[data-tl="Loki S1"] .tl-node').tap(); await L.w(900); a = await S(() => LOOK()); ok(a.btn === 'reveal' && !a.br && !a.first, n + 'unchecked: the branches go with it', a);
      await S(() => { const M = TLX().filter(e => e.lane === 'main'), k = M.findIndex(e => e.t === 'Loki S1'); M.slice(0, k + 1).forEach(e => setAll(e.t, true)); persist(); renderAll(); }); await L.w(500); a = await S(() => LOOK());
      ok(a.btn === 'reveal' && !a.after && a.first === 'Loki S1' && a.lokiTo === 100 && a.foldTo === 34, n + 'watched in turn: as before', a); }
    ok(!p.errs.length, th + ': no errors', p.errs.slice(0, 2)); await x.close(); }
  console.log(bad ? 'FAIL ct98 ' + bad : 'ct98 ok'); process.exit(bad ? 1 : 0); })();
