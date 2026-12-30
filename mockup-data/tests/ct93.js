// the agent number and the Recruited date (December 2026, owner: "Is your ai number always 00265?"): an older save with no start kept gets one,
// once, and both stay the same from then on; two such saves don't share a number; a start already kept is left alone
const { chromium } = require('/opt/node22/lib/node_modules/playwright'), fs = require('fs'), path = require('path'), ROOT = path.resolve(process.env.ROOT || 'out/mainroot'); let bad = 0; const ok = (c, m) => { console.log((c ? 'ok   ' : 'FAIL ') + m); if (!c) bad++; };
(async () => { const b = await chromium.launch();
  const open = async (seed, n) => { const c = await b.newContext({ viewport: { width: 412, height: 915 }, reducedMotion: 'reduce' }), p = await c.newPage(); p.on('pageerror', e => ok(0, 'no errors: ' + e.message)); const out = [];
    await c.route('http://t/**', r => { const u = new URL(r.request().url()).pathname, f = path.join(ROOT, u === '/' ? 'index.html' : u); fs.existsSync(f) ? r.fulfill({ path: f }) : r.fulfill({ status: 404, body: '' }); });
    await p.addInitScript(s => { if (!localStorage.length) localStorage.setItem('mcu-watch-tracker-v1', s); }, JSON.stringify(seed));
    for (let i = 0; i < n; i++) { await p.goto('http://t/'); await p.waitForFunction(() => typeof agentNo === 'function' && document.querySelector('.tile')); out.push(await p.evaluate(() => [agentNo(), state.since, JSON.parse(localStorage.getItem(KEY)).since, recruitDate()])); await p.waitForTimeout(40 + i * 23); } await c.close(); return out; };
  const old = { checks: {}, unlocked: {}, seen: {}, mode: 'chapters', entered: true, booted: true }, kept = { ...old, since: '2026-03-04T10:11:12.345Z' };
  const [A, B2, K] = await Promise.all([open(old, 2), open(old, 1), open(kept, 2)]);
  ok(A[0][0] !== 'AI-000265' && /^AI-\d{6}$/.test(A[0][0]), 'an older save gets a number of its own: ' + A[0][0]); ok(A[0][1] && A[0][1] === A[0][2], 'its start is saved');
  ok(A[1][0] === A[0][0] && A[1][1] === A[0][1], 'and stays the same the next time'); ok(B2[0][0] !== A[0][0], 'another has a different one: ' + B2[0][0]);
  ok(K.every(k => k[1] === kept.since && k[0] === K[0][0]) && /2026/.test(K[0][3]) && /4/.test(K[0][3]), 'a start already kept is left alone: ' + K[0][0] + ', ' + K[0][3]);
  await b.close(); console.log(bad ? bad + ' FAILED' : 'ALL PASS'); process.exit(bad ? 1 : 0); })();
