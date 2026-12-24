// the four archive eggs that passed the owner's test on 24 December 2026, and the archives sideways: Wilson Fisk's file left alone for seven seconds
// snows over white (Rabbit in a Snowstorm), a touch brings it back, opens nothing and records it; the Aether dragged out of its mark and led across its file
// takes it, and let go leaves it (The Aether), while a tap or a short drag records nothing. Ego's name held plays the expansion in his connections; Kilgrave's name held and dragged leads his people about, recorded once let go. Each gives the file back as it was. Sideways, the list starts on the first screen
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs'), path = require('path'), sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const fails = [], ok = (c, m) => { if (!c) fails.push(m); };
  const boot = async (w, h) => { const ctx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: true });
    await ctx.route('**/*', r => { const u = r.request().url(); if (/\/data\.[0-9a-f]{12}\.js$/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), u.split('/').pop()), contentType: 'text/javascript' });
      if (/\/network\.html/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), 'network.html'), contentType: 'text/html; charset=utf-8' });
      return u === 'http://t/' ? r.fulfill({ body: fs.readFileSync(process.argv[2], 'utf8'), contentType: 'text/html; charset=utf-8' }) : r.continue(); });
    await ctx.addInitScript(s => { if (!sessionStorage.getItem('x')) { localStorage.setItem('mcu-watch-tracker-v1', s); sessionStorage.setItem('x', 1); } }, JSON.stringify({ entered: 1, booted: 1, orderPicked: 1, checks: {} }));
    const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); await p.goto('http://t/'); await sleep(1800);
    await p.evaluate(() => { DATA.chapters.forEach(c => c.items.forEach(i => { state.checks[ck(c, i.t)] = true; })); state.eggs = { compound: 1, raft: 1, collector: 1 }; persist(); renderAll(); setInterval(() => { try { sayQ.length = 0; } catch (e) {} }, 50); });
    await sleep(400); return p; };
  const E = (p, k) => p.evaluate(k => !!(state.eggs || {})[k], k), body = p => p.evaluate(() => document.querySelector('#collView .co-rec').innerHTML.replace(/ style=""/g, ''));   // an emptied style can stay as style="": nothing
  const fisk = async () => { const p = await boot(390, 844); await p.evaluate(() => { openColl('raft'); collShow('st-kingpin'); document.getElementById('collPanel').scrollTop = 0; }); await sleep(900); const was = await body(p);
    await sleep(3000); await p.touchscreen.tap(200, 420).catch(() => {}); await p.evaluate(() => { if (collRec !== 'st-kingpin') collShow('st-kingpin'); }); await sleep(5000);
    ok(await p.evaluate(() => !document.querySelector('.co-rec [style*="brightness"]')), 'the snow came within five seconds of a touch');
    await sleep(10500); ok(await p.evaluate(() => /brightness/.test((document.querySelector('.co-rec .uf-card') || { style: {} }).style.filter || '')), 'the file did not go white'); ok(!await E(p, 'fisk'), 'it recorded before the picture was over');
    const h = await p.evaluate(() => collRec); await p.touchscreen.tap(120, 520); await sleep(3200);
    ok(await E(p, 'fisk'), 'Rabbit in a Snowstorm did not record'); ok(await p.evaluate(() => collRec) === h, 'the touch that ended the snow opened something'); ok(await body(p) === was, 'the snow left something in the file'); ok(!p.errs.length, 'page errors: ' + p.errs.slice(0, 2).join(' | ')); };
  const aether = async () => { const p = await boot(390, 844), M = p.mouse; await p.evaluate(() => { openColl('coll'); collShow('aether'); document.getElementById('collPanel').scrollTop = 0; }); await sleep(900); const was = await body(p);
    const [x, y] = await p.evaluate(() => { const r = document.querySelector('#collView .uf-mark').getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; });
    await M.move(x, y); await M.down(); await sleep(80); await M.up(); await sleep(1800); ok(!await E(p, 'cx-aether'), 'a tap recorded the Aether');
    await M.move(x, y); await M.down(); await M.move(x + 60, y, { steps: 6 }); await M.up(); await sleep(2600); ok(!await E(p, 'cx-aether'), 'a short drag recorded the Aether');
    await M.move(x, y); await M.down(); for (const q of [[310, 190], [70, 250], [320, 310], [60, 390], [300, 450], [60, 560], [320, 640], [90, 700], [250, 420]]) { await M.move(q[0], q[1], { steps: 18 }); await sleep(260); }
    await sleep(300); await M.up(); for (let i = 0; i < 60 && !await E(p, 'cx-aether'); i++) await sleep(250); await sleep(400); ok(await E(p, 'cx-aether'), 'The Aether did not record'); ok(await body(p) === was, 'the Aether left something in the file'); ok(!p.errs.length, 'page errors: ' + p.errs.slice(0, 2).join(' | ')); };
  // hold a name in a Raft file; `drag` leads the finger about before letting go. A tap records nothing, and the file comes back as it was
  const hold = async (rec, id, name, drag) => { const p = await boot(390, 844), M = p.mouse; await p.evaluate(r => { openColl('raft'); collShow(r); document.getElementById('collPanel').scrollTop = 0; }, rec); await sleep(900); const was = await body(p);
    ok(await p.evaluate(() => !!document.querySelector('#collView .npweb')), name + ': the file has no connections'); ok(!await p.evaluate(() => /\b1 titles/i.test(document.querySelector('#collView .co-rec').innerText)), name + ': "1 titles"');
    const [x, y] = await p.evaluate(() => { const r = document.querySelector('#collView .uf-who h3').getBoundingClientRect(); return [r.left + Math.min(r.width / 2, 60), r.top + r.height / 2]; });
    await M.move(x, y); await M.down(); await sleep(80); await M.up(); await sleep(900); ok(!await E(p, id), name + ': a tap recorded it'); ok(await p.evaluate(r => collRec === r, rec), name + ': a tap left the file');
    await M.move(x, y); await M.down(); await sleep(drag ? 3600 : 1000); if (drag) { for (const q of [[200, 260], [80, 380], [300, 420], [180, 300]]) { await M.move(q[0], q[1], { steps: 16 }); await sleep(260); } ok(!await E(p, id), name + ': recorded while still held'); }
    await M.up(); for (let i = 0; i < 80 && !await E(p, id); i++) await sleep(250); await sleep(2600);
    ok(await E(p, id), name + ' did not record'); ok(await p.evaluate(r => collRec === r, rec), name + ': the hold opened something'); ok(await p.evaluate(() => !document.querySelector('.fx-lock')), name + ': the screen stayed locked'); ok(await body(p) === was, name + ' left something in the file'); ok(!p.errs.length, 'page errors: ' + p.errs.slice(0, 2).join(' | ')); };
  const land = async () => { const p = await boot(832, 384); for (const m of ['cp', 'raft', 'coll', 'dc']) { await p.evaluate(m => openColl(m), m); await sleep(500);
      const r = await p.evaluate(() => { const s = document.querySelector('#collView .rf-sec, #collView [class$="-body"] > :not(.rf-grp)'), q = document.querySelector('#collView .pg-q').getBoundingClientRect(), t = document.querySelector('#collView .rf-tabs').getBoundingClientRect(); return [s ? s.getBoundingClientRect().top : 999, Math.abs(q.top + q.height / 2 - t.top - t.height / 2), document.querySelector('#collPanel').scrollWidth - document.querySelector('#collPanel').clientWidth]; });
      ok(r[0] < 250, m + ' sideways: the list starts at ' + r[0]); ok(r[1] < 6, m + ' sideways: the search is not beside the universes'); ok(r[2] <= 0, m + ' sideways: the page scrolls across'); }
    // the eggs that play in a file's connections measure the drawing's box: on every screen the box has to be the drawing itself
    for (const [w, h] of [[832, 384], [430, 932], [820, 1180]]) { await p.setViewportSize({ width: w, height: h }); await p.evaluate(() => { openColl('raft'); collShow('ego'); }); await sleep(700);
      const d = await p.evaluate(() => { const s = document.querySelector('#collView .npweb'), r = s.getBoundingClientRect(), m = s.getScreenCTM(); return [Math.abs(r.left - m.e), Math.abs(r.top - m.f), Math.abs(r.width / 320 - m.a) * 320]; }); ok(d.every(x => x < 1.5), `the connections' box is off its drawing at ${w} x ${h}: ` + d); }
    ok(!p.errs.length, 'page errors: ' + p.errs.slice(0, 2).join(' | ')); };
  await Promise.all([fisk(), aether(), land()]); await Promise.all([hold('ego', 'ego', 'The expansion'), hold('st-kilgrave', 'kilgrave', 'Smile', true)]);
  await b.close(); console.log(fails.length ? 'FAIL\n' + fails.join('\n') : 'ok: Rabbit in a Snowstorm, the Aether, the expansion, Smile, the archives sideways'); process.exit(fails.length ? 1 : 0); })();
