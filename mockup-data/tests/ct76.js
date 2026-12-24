// the Raft's first villains (owner, 18 December 2026: "Go on step 1"): in Obadiah Stane's file, hold Tony and drag him toward Stane (The reactor);
// in Ivan Vanko's file, swipe across it in one straight stroke (The whips), while a stroke straight down is only a scroll; in Killmonger's file, hold T'Challa
// (Is this your king?). Each plays through, records its egg and gives the file back as it was; a short tap still does what it always did
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs'), path = require('path'), sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const fails = [], ok = (c, m) => { if (!c) fails.push(m); };
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true });
  await ctx.route('**/*', r => { const u = r.request().url(); if (/\/data\.[0-9a-f]{12}\.js$/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), u.split('/').pop()), contentType: 'text/javascript' });
    if (/\/network\.html/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), 'network.html'), contentType: 'text/html; charset=utf-8' });
    return u === 'http://t/' ? r.fulfill({ body: fs.readFileSync(process.argv[2], 'utf8'), contentType: 'text/html; charset=utf-8' }) : r.continue(); });
  await ctx.addInitScript(s => { if (!sessionStorage.getItem('x')) { localStorage.setItem('mcu-watch-tracker-v1', s); sessionStorage.setItem('x', 1); } }, JSON.stringify({ entered: 1, booted: 1, orderPicked: 1, checks: {} }));
  const p = await ctx.newPage(), errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://t/'); await sleep(1800);
  await p.evaluate(() => { DATA.chapters.forEach(c => c.items.forEach(i => { state.checks[ck(c, i.t)] = true; })); state.eggs = { compound: 1, raft: 1, collector: 1 }; persist(); renderAll(); setInterval(() => { try { sayQ.length = 0; } catch (e) {} }, 50); });
  await sleep(500);
  const E = k => p.evaluate(k => !!(state.eggs || {})[k], k), M = p.mouse;
  const open = async id => { await p.evaluate(id => { if (!collOpen) openColl('raft'); else if (collMode !== 'raft') openColl('raft'); collShow(id); document.getElementById('collPanel').scrollTop = 0; }, id); await sleep(1300); };
  const web = async name => { await p.evaluate(() => { const s = document.querySelector('#collView .npweb'); s.scrollIntoView({ block: 'center' }); }); await sleep(400);
    return p.evaluate(name => { const s = document.querySelector('#collView .npweb'), r = s.getBoundingClientRect(), k = r.width / 320; const T = [...s.querySelectorAll(':scope > text.npn')].find(t => t.textContent === name || t.textContent.startsWith(name)); if (!T) return null;
      return [r.left + +T.getAttribute('x') * k, r.top + (+T.getAttribute('y') - 21) * k]; }, name); };
  const card = () => p.evaluate(() => document.querySelector('#collView .co-rec').outerHTML.length);
  const clean = () => p.evaluate(() => !document.querySelector('.fx-lock, .fx-canvas'));
  // The reactor
  await open('obadiah-stane'); const t = await web('Tony'); ok(t, 'no Tony in Stane\'s connections');
  if (t) { const c = await p.evaluate(() => { const s = document.querySelector('#collView .npweb'), r = s.getBoundingClientRect(), k = r.width / 320; return [r.left + 160 * k, r.top + 92 * k]; });
    await M.move(t[0], t[1]); await M.down(); await sleep(900);
    for (let i = 1; i <= 30; i++) { await M.move(t[0] + (c[0] - t[0]) * i / 30, t[1] + (c[1] - t[1]) * i / 30); await sleep(40); }
    await sleep(300); await M.up(); await sleep(11000);
    ok(await E('stane'), 'The reactor did not record'); ok(await clean(), 'The reactor left something over the file'); }
  // The whips
  await open('ivan-vanko');
  // a stroke straight down is a scroll, not a whip
  await M.move(200, 300); await M.down(); for (let i = 1; i <= 10; i++) { await M.move(200, 300 + 30 * i); await sleep(14); } await M.up(); await sleep(800);
  ok(!(await E('vanko')), 'a stroke straight down cut Vanko\'s file');
  // one straight stroke across it: the whip lashes in along the line and cuts the file in two
  await M.move(40, 330); await M.down(); for (let i = 1; i <= 12; i++) { await M.move(40 + 26 * i, 330 + 9 * i); await sleep(16); } await M.up(); await sleep(9000);
  ok(await E('vanko'), 'The whips did not record'); ok(await clean(), 'The whips left something over the file');
  ok(await p.evaluate(() => ![...document.querySelectorAll('#collView .co-rec *')].some(e => e.style.clipPath)), 'Vanko\'s file stayed cut');
  // Is this your king?
  await open('killmonger'); const k0 = await card(); const k = await web("T'Challa"); ok(k, 'no T\'Challa in Killmonger\'s connections');
  if (k) { await M.move(k[0], k[1]); await M.down(); await sleep(750); await M.up(); await sleep(13500);
    ok(await E('killmonger'), 'Is this your king? did not record'); ok(await clean(), 'Is this your king? left something over the file');
    ok(await card() === k0, 'Killmonger\'s file did not come back as it was');
    // a short tap: what it always did (the Network), not the scene again
    await p.evaluate(() => { delete state.eggs.killmonger; }); await M.move(k[0], k[1]); await M.down(); await sleep(110); await M.up(); await sleep(900);
    ok(!(await E('killmonger')), 'a short tap on T\'Challa played the scene'); }
  // The one you admire: its file wears the face of the hero you've watched most; hold the ID card and it shows what it is, then wears the face again
  await open('supreme-intelligence'); await sleep(400);
  const who = () => p.evaluate(() => { const c = document.querySelector('#collView .uf-card'); return c ? [c.querySelector('.uf-who h3').textContent, !!c._si] : null; });
  const s0 = await who(); ok(s0 && s0[1] && !/Supreme/.test(s0[0]), 'the Supreme Intelligence\'s file is not wearing a face ' + JSON.stringify(s0));
  const sc = await p.evaluate(() => { const r = document.querySelector('#collView .uf-card').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
  await M.move(sc[0], sc[1]); await M.down(); await sleep(750); await M.up(); await sleep(2000);
  const s1 = await who(); ok(s1 && /Supreme/.test(s1[0]), 'the reveal did not show the Supreme Intelligence ' + JSON.stringify(s1));
  await sleep(3000); ok(await E('supreme'), 'The one you admire did not record'); ok(await p.evaluate(() => !document.querySelector('.fx-lock')), 'The one you admire left something over the file');
  await p.evaluate(() => { closeColl(true); }); await sleep(300); await open('supreme-intelligence'); await sleep(400);
  const s2 = await who(); ok(s2 && s2[1] && s2[0] === s0[0], 'reopened, the file is not wearing the face again ' + JSON.stringify(s2));
  ok(await p.evaluate(() => ['stane', 'vanko', 'killmonger', 'supreme'].every(id => EGG_AT[id] && EGG_AT[id][0] === 'raft')), 'the three are not in the Raft');
  ok(!errs.filter(e => !/cross-origin frame/.test(e)).length, 'page errors: ' + errs.slice(0, 2).join(' | '));
  await b.close(); console.log(fails.length ? 'FAIL\n' + fails.join('\n') : 'ok: The reactor, The whips, Is this your king?, The one you admire'); process.exit(fails.length ? 1 : 0); })();
