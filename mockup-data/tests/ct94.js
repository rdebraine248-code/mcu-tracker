// A title ticked in an open box (owner, 1 January 2027: "checking and unchecking [...] is kind of jumpy and spazzy"; of Mystic Arts' circles: "how is that going to be adapted when boxes get more and more and more movies?").
// The rows that stay are never made again and nothing in the list jumps; what's out of sight waits until it's still; and a box's circle is the same circle however many titles it holds.
// node tests/ct94.js DIR/index.html [theme ...]
process.env.ROOT = process.env.ROOT || require('path').dirname(require('path').resolve(process.argv[2])); const L = require('../themes/check/lib.js'), T = process.argv.slice(3).length ? process.argv.slice(3) : ['shield', 'ff', 'mystic']; let bad = 0;
const ok = (n, v, x) => { console.log(v ? 'ok  ' : 'FAIL', n, x === undefined ? '' : JSON.stringify(x)); if (!v) bad++; };
const ID = 'cx-hulk', box = `[...DATA.chars, ...DATA.chapters].find(c => c.id === '${ID}')`, rows = `[...panel.querySelectorAll('li:not([inert]) .row')]`;
const start = async (t, done, more = 0) => { const x = await L.boot(t, { sat: 37, dpr: 1 }), p = x.p; await p.quiet(); await p.addStyleTag({ content: '#toast,#gate{display:none!important}' });
  await p.evaluate(`(() => { const c = ${box}; for (let i = 0; i < ${more}; i++) c.items.push({ ...c.items[0], t: 'A film yet to come ' + i }); c.items.forEach((i, k) => { if (k < ${done === 'all' ? 999 : done}) state.checks[ck(c, i.t)] = 1; else delete state.checks[ck(c, i.t)]; }); persist(); renderAll(); document.querySelectorAll('.modes button')[2].click(); })()`);
  await L.w(600); await p.evaluate(`openPanel(${box}, 'char', null)`); await L.w(3200); return x; };
(async () => {
  for (const t of T) { const x = await start(t, 5), p = x.p;
    const go = (i, ms) => p.evaluate(`new Promise(done => { const was = new Map(${rows}.map(r => [r.dataset.t, r])), at = new Map([...was].map(([t, r]) => [t, r.getBoundingClientRect().top])); let big = 0, busy = 0; const n0 = newDots; window.newDots = function () { busy++; return n0.apply(this, arguments); };
      ${rows}[${i}].click(); const t0 = performance.now(); (function f() { requestAnimationFrame(() => { ${rows}.forEach(r => { const y = r.getBoundingClientRect().top, a = at.get(r.dataset.t); if (a !== undefined) big = Math.max(big, Math.abs(y - a)); at.set(r.dataset.t, y); }); if (performance.now() - t0 < ${ms}) return f();
        window.newDots = n0; done({ big: Math.round(big), made: ${rows}.filter(r => was.has(r.dataset.t) && was.get(r.dataset.t) !== r).length, rows: ${rows}.map(r => r.dataset.t + (r.getAttribute('aria-pressed') === 'true' ? '+' : '')), busy }); }); })(); })`);
    let r = await go(5, 800); ok(t + ': a tick keeps every row and brings the next one', r.made === 0 && r.rows.length === 7 && r.rows[5].endsWith('+') && !r.rows[6].endsWith('+'), r.rows.length); ok(t + ': nothing out of sight is counted again while it moves', r.busy === 0, r.busy);
    r = await go(5, 800); ok(t + ': unticked, the next one goes again', r.made === 0 && r.rows.length === 6 && !r.rows[5].endsWith('+'), r.rows.length);
    r = await go(1, 800); ok(t + ': one higher up, unticked, is the only one left to watch', r.made === 0 && r.rows.length === 5 && !r.rows[1].endsWith('+'), r.rows);
    r = await go(1, 800); ok(t + ': ticked again, with its stars under it, and no row leaps', r.made === 0 && r.rows.length === 6 && r.big <= 16, r.big); ok(t + ': the stars are there', await p.evaluate(() => !!panel.querySelector('.ratecard.inbox')));
    await p.evaluate(`(() => { const c = i => ${rows}[i].click(); c(5); c(5); c(5); c(6); c(6); })()`); await L.w(900); ok(t + ': five taps in a blink end where they should', await p.evaluate(`panel.querySelectorAll('.list li').length === 7 && ${rows}.filter(r => r.getAttribute('aria-pressed') === 'true').length === 6`), await p.evaluate(`${rows}.map(r => r.getAttribute('aria-pressed'))`));
    await L.w(600); ok(t + ': no errors', !p.errs.length, p.errs); await x.close(); }
  if (T.includes('mystic')) { const pic = async (done, more) => { const x = await start('mystic', done, more), u = await x.p.evaluate(() => panel.querySelector('.mycirc').toDataURL()); await x.close(); return u; }, [a, b, c] = [await pic('all', 0), await pic('all', 40), await pic(5, 0)];
    ok('mystic: with 40 more films it is the same circle', a.length > 20000 && a === b, [a.length, b.length]); ok('mystic: and with fewer watched, less of it', c.length > 8000 && c.length < a.length, c.length); }
  console.log(bad ? 'FAIL ct94' : 'ct94 ok'); process.exit(bad ? 1 : 0); })();
