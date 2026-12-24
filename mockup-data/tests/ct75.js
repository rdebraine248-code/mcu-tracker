// no text is selectable anywhere in the app, while what you type in stays editable (owner, 28 November 2026); and the Expo model, once a
// hold on Howard's connections starts it, plays through after the finger lets go: it records the egg and folds back on its own
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs'), path = require('path'), sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const fails = [], ok = (c, m) => { if (!c) fails.push(m); };
  const ctx = await b.newContext({ viewport: { width: 384, height: 832 }, hasTouch: true });
  await ctx.route('**/*', r => { const u = r.request().url(); if (/\/data\.[0-9a-f]{12}\.js$/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), u.split('/').pop()), contentType: 'text/javascript' });
    if (/\/network\.html/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), 'network.html'), contentType: 'text/html; charset=utf-8' });
    return u === 'http://t/' ? r.fulfill({ body: fs.readFileSync(process.argv[2], 'utf8'), contentType: 'text/html; charset=utf-8' }) : r.continue(); });
  await ctx.addInitScript(s => { if (!sessionStorage.getItem('x')) { localStorage.setItem('mcu-watch-tracker-v1', s); sessionStorage.setItem('x', 1); } }, JSON.stringify({ entered: 1, booted: 1, orderPicked: 1, checks: {} }));
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://t/'); await sleep(1800);
  await p.evaluate(() => { const L = DATA.timeline.map(e => e.t), n = L.indexOf('Iron Man 2'); state.checks = {}; DATA.chapters.forEach(c => c.items.forEach(i => { const k = L.indexOf(i.t); if (k >= 0 && k <= n) state.checks[ck(c, i.t)] = true; }));
    state.eggs = { compound: 1, raft: 1, collector: 1 }; persist(); renderAll(); setInterval(() => { try { sayQ.length = 0; } catch (e) {} }, 50); }); await sleep(400);
  // nothing selectable: every element on Story, then a file; a text field still is
  const sel = () => p.evaluate(() => { const L = [...document.querySelectorAll('body *')].filter(e => e.offsetParent && !e.matches('input, textarea, select, [contenteditable="true"]') && !e.closest('[contenteditable="true"]'));
    return L.filter(e => getComputedStyle(e).userSelect !== 'none').map(e => e.tagName + '.' + e.className).slice(0, 3); });
  let bad = await sel(); ok(!bad.length, 'selectable text on Story: ' + bad.join(' '));
  await p.evaluate(() => openColl('cp')); await sleep(600); await p.evaluate(() => fileGo('A', 'howard-stark')); await sleep(900);
  bad = await sel(); ok(!bad.length, 'selectable text in a file: ' + bad.join(' '));
  ok(await p.evaluate(() => { const i = document.createElement('input'); document.body.appendChild(i); const v = getComputedStyle(i).userSelect; i.remove(); return v !== 'none'; }), 'a text field is not editable-selectable');
  // the Expo model: a hold starts it; letting go right after doesn't stop it: it builds, records the egg, and folds back on its own
  await p.evaluate(() => document.querySelector('#collView .to-net').scrollIntoView({ block: 'center' })); await sleep(300);
  const web = await p.evaluate(() => { const r = document.querySelector('#collView .to-net .npweb').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
  const model = () => p.evaluate(() => !!document.querySelector('#collView .np canvas'));
  await p.mouse.move(web[0], web[1]); await p.mouse.down(); await sleep(600); await p.mouse.up();
  await sleep(2500); ok(await model(), 'letting go stopped the Expo model');
  await sleep(3500); ok(await p.evaluate(() => !!state.eggs.expo), 'the Expo model played through but did not record the egg');
  await sleep(5500); ok(!(await model()) && await p.evaluate(() => getComputedStyle(document.querySelector('#collView .to-net .npweb')).opacity === '1'), 'the Expo model did not fold back on its own');
  // a short tap doesn't start it (it opens the Network, as a tap on the card always has)
  await p.evaluate(() => { delete state.eggs.expo; }); await p.mouse.move(web[0], web[1]); await p.mouse.down(); await sleep(150); await p.mouse.up(); await sleep(300);
  ok(!(await model()) && !(await p.evaluate(() => !!state.eggs.expo)), 'a short tap started the Expo model');
  ok(!errs.length, 'page errors: ' + errs.slice(0, 2).join(' | '));
  await b.close(); console.log(fails.length ? 'FAIL\n' + fails.join('\n') : 'ok: no text selectable; the Expo model plays through'); process.exit(fails.length ? 1 : 0); })();
