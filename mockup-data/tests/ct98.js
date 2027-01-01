// "Hide should hide, and reveal should reveal" (owner, 1 January 2027): folded, nothing at all stands under Reveal, branches and their key included, wherever you are on the line; Reveal brings
// every row out with the button under your finger, Hide puts them all away. Both orders. node tests/ct98.js ROOT [theme ...]
process.env.ROOT = require('path').resolve(process.argv[2] || 'out/mainroot'); const L = require('../themes/check/lib.js'), T = process.argv.slice(3);
(async () => { let bad = 0; const ok = (c, m, x) => { console.log((c ? 'ok   ' : 'FAIL ') + m, c || x === undefined ? '' : JSON.stringify(x).slice(0, 400)); if (!c) bad++; };
  for (const th of T.length ? T : ['shield']) { const x = await L.boot(th, { sat: 0, dpr: 1, none: 1 }), p = x.p, S = (f, a) => p.evaluate(f, a); await p.quiet();
    await S(() => { window.LOOK = () => { const fold = document.querySelector('.tl-fold'), rows = [...document.querySelectorAll('.tl-list > li')], X = TLX(), F = tlFoldAt(true), ln = fold ? [...fold.querySelectorAll('line')] : [];
      const faint = rows.filter(r => r.querySelector('.tl-row') && (+getComputedStyle(r.querySelector('.tl-text')).opacity < .2 || r.querySelector('.tl-lanes').style.clipPath)).length;
      return { btn: fold ? fold.querySelector('button').dataset.tlfold : '', under: fold ? rows.length - 1 - rows.indexOf(fold) : -1, n: rows.filter(r => r.querySelector('.tl-row')).length, upto: F + 1, all: X.length, br: rows.filter(r => r.classList.contains('br')).length, brAll: X.filter(e => e.lane !== 'main').length, key: !!document.querySelector('.legend'),
        ends: [...new Set(ln.map(l => l.getAttribute('y2')))].join(), lines: ln.length, faint, top: fold ? Math.round(fold.getBoundingClientRect().top) : 0 }; }; });
    const btn = p.locator('.tl-foldbtn'), set = (m, k, loki) => S(([m, k, loki]) => { state.checks = {}; delete state.tlOpen; delete state.trOpen; delete state.mvEver; state.tlMode = m; state.mode = 'timeline'; const M = TLX().filter(e => e.lane === 'main'), at = M.findIndex(e => e.t === 'Loki S1'); M.slice(0, k < 0 ? at + 1 : k).forEach(e => setAll(e.t, true)); if (loki) setAll('Loki S1', true); persist(); renderAll(); }, [m, k, loki]);
    for (const m of ['universe', 'release']) { const n = `${th} ${m}: `; let a, b;
      for (const [what, k, loki, key] of [['three watched', 3, 0, 0], ['three watched and Loki S1 out of turn', 3, 1, 0], ['watched up to Loki S1', -1, 0, 1]]) {
        await set(m, k, loki); await L.w(500); a = await S(() => LOOK()); ok(a.btn === 'open' && a.under === 0 && a.n === a.upto && a.key === !!key && a.ends === '34' && a.lines === (key ? 5 : 1), n + what + ': nothing under Reveal', a);
        await S(() => scrollBy(0, document.querySelector('.tl-fold').getBoundingClientRect().top - 430)); await L.w(300); a = await S(() => LOOK()); await btn.tap(); await L.w(60); b = await S(() => LOOK()); ok(Math.abs(b.top - a.top) < 2, n + what + ': the button stays under the finger', [a.top, b.top]);
        await L.w(1700); b = await S(() => LOOK()); ok(b.btn === 'close' && b.n === (loki || key ? b.all : b.all - b.brAll) && !b.faint && b.key === !!(loki || key), n + what + ': Reveal shows all of it', b);
        await btn.tap(); await L.w(2300); b = await S(() => LOOK()); ok(b.btn === 'open' && b.under === 0 && b.n === b.upto && !b.faint && b.key === !!key && Math.abs(b.top - a.top) < 2, n + what + ': Hide puts it all away, the button where it was', [a.top, b]); }
      // a branch in focus while it's out: folded away, the count goes back to all of it
      await set(m, 3, 1); await L.w(300); await S(() => { state[TL_OPEN()] = true; renderAll(); }); await p.locator('[data-focus-lane="fox"]').tap(); await L.w(200); const f1 = await S(() => focusLane()); await btn.scrollIntoViewIfNeeded(); await btn.tap(); await L.w(2300);
      ok(f1 === 'fox' && await S(() => !focusLane() && !document.querySelector('.tl[data-focus]')), n + 'the focus goes with the branch', f1);
      // double tap on Sacred Timeline, and Jump to, still find a title that's folded away
      await S(() => jumpToNexus()); await L.w(900); ok(await S(() => !!document.querySelector('.tl-row[data-tl="Loki S1"]')), n + 'the way to Loki S1 lets the line down'); }
    ok(!p.errs.length, th + ': no errors', p.errs.slice(0, 2)); await x.close(); }
  console.log(bad ? 'FAIL ct98 ' + bad : 'ct98 ok'); process.exit(bad ? 1 : 0); })();
