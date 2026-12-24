// one egg for each index page, started from the whole page (owner, 24 December 2026: "1 per index page is the only thing that would work especially
// if ... started from the entire page"): held anywhere, on a name or on the empty header, the Raft plays Smile (recorded once let go), the Collection
// plays Whatever I want and the Compound plays Avengers…, each letting the finger go early; each gives the page back as it was and opens nothing.
// A tap still opens a file, a drag still scrolls, a hold inside a file starts nothing, and no file has an egg of its own. And the archives sideways
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs'), path = require('path'), sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const fails = [], ok = (c, m) => { if (!c) fails.push(m); };
  const boot = async (w, h, few) => { const ctx = await b.newContext({ viewport: { width: w, height: h }, hasTouch: true });
    await ctx.route('**/*', r => { const u = r.request().url(); if (/\/data\.[0-9a-f]{12}\.js$/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), u.split('/').pop()), contentType: 'text/javascript' });
      if (/\/network\.html/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), 'network.html'), contentType: 'text/html; charset=utf-8' });
      return u === 'http://t/' ? r.fulfill({ body: fs.readFileSync(process.argv[2], 'utf8'), contentType: 'text/html; charset=utf-8' }) : r.continue(); });
    await ctx.addInitScript(s => { if (!sessionStorage.getItem('x')) { localStorage.setItem('mcu-watch-tracker-v1', s); sessionStorage.setItem('x', 1); } }, JSON.stringify({ entered: 1, booted: 1, orderPicked: 1, checks: {} }));
    const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); await p.goto('http://t/'); await sleep(1800);
    await p.evaluate(few => { DATA.chapters.forEach(c => c.items.forEach(i => { if (!few || i.t === 'Iron Man') state.checks[ck(c, i.t)] = true; })); state.eggs = { compound: 1, raft: 1, collector: 1 }; persist(); renderAll(); setInterval(() => { try { sayQ.length = 0; } catch (e) {} }, 50); }, few);
    await sleep(400); return p; };
  const E = (p, k) => p.evaluate(k => !!(state.eggs || {})[k], k), html = p => p.evaluate(() => document.getElementById('collView').innerHTML.replace(/ (style|class)=""/g, ''));
  const ID = { raft: 'kilgrave', coll: 'knowhere', cp: 'newteam' }, ROW = { raft: '.rf-row', coll: '.cx-case', cp: '.cp-card' };
  const open = async (p, m, y) => { await p.evaluate(([m, y]) => { openColl(m); document.getElementById('collPanel').scrollTop = 0; rfIntake = cpIntake = cxIntake = 0; renderColl(); document.getElementById('collPanel').scrollTop = y; }, [m, y]); await sleep(500); };
  const row = (p, m) => p.evaluate(s => { const e = [...document.querySelectorAll('#collView ' + s)].filter(e => { const r = e.getBoundingClientRect(); return r.top > 40 && r.bottom < innerHeight - 130; })[1], r = e.getBoundingClientRect(); return [r.left + 60, r.top + r.height / 2]; }, ROW[m]);
  const held = async (p, m, x, y, what) => { const id = ID[m], M = p.mouse, was = await html(p); await p.evaluate(id => { delete state.eggs[id]; }, id); await M.move(x, y); await M.down();
    if (m === 'raft') { await sleep(3200); for (const q of [[200, 260], [80, 380], [300, 420], [180, 300], [90, 240], [200, 170], [310, 260], [190, 380], [80, 260], [200, 160], [310, 270], [190, 390]]) await M.move(q[0], q[1], { steps: 8 }); ok(!await E(p, id), what + ': recorded while still held'); ok(await p.evaluate(() => document.querySelectorAll('.le-kg').length > 3), what + ': no names came'); }
    else { await sleep(800); ok(await p.evaluate(() => !!document.querySelector('.fx-lock')), what + ': the hold started nothing'); }
    await M.up(); for (let i = 0; i < 60 && !await E(p, id); i++) await sleep(250); await sleep(500);
    ok(await E(p, id), what + ' did not record'); ok(await p.evaluate(() => collOpen && !collRec), what + ': the hold opened something');
    ok(await p.evaluate(() => !document.querySelector('.fx-lock, .le-lay, .kw, .av, .av-cut') && !document.body.classList.contains('le-on')), what + ': something was left on the screen'); ok(await html(p) === was, what + ' left something on the page'); };
  const page = async m => { const p = await boot(390, 844), M = p.mouse; await open(p, m, m === 'raft' ? 260 : 220); let [x, y] = await row(p, m); await held(p, m, x, y, m + ', on a name'); await open(p, m, 0); await held(p, m, 330, 92, m + ', on the header');
    // a tap opens the file, and a hold in there starts nothing; a drag is a scroll
    await open(p, m, 220); await p.evaluate(id => { delete state.eggs[id]; }, ID[m]); [x, y] = await row(p, m); await p.touchscreen.tap(x, y); await sleep(700); ok(await p.evaluate(() => !!collRec), m + ': a tap on a name no longer opens its file');
    const [hx, hy] = await p.evaluate(() => { const r = document.querySelector('#collView .uf-who h3').getBoundingClientRect(); return [r.left + 20, r.top + r.height / 2]; }); await M.move(hx, hy); await M.down(); await sleep(900); ok(await p.evaluate(() => !document.querySelector('.fx-lock')), m + ': a hold inside a file started it'); await M.up(); await sleep(300);
    await p.evaluate(() => collGrid()); await sleep(500); [x, y] = await row(p, m); await M.move(x, y); await M.down(); await M.move(x, y + 60, { steps: 5 }); await sleep(700); ok(await p.evaluate(() => !document.querySelector('.fx-lock')), m + ': a drag started it'); await M.up(); ok(!await E(p, ID[m]), m + ': recorded without a hold');
    ok(!p.errs.length, m + ' page errors: ' + p.errs.slice(0, 2).join(' | ')); await p.context().close(); };
  // one egg an index page and none in a file; with one film watched, each still plays with what's on file
  const few = async () => { const p = await boot(390, 844, true); ok(await p.evaluate(() => ['compound', 'raft', 'collection'].every(k => Object.values(EGG_AT).filter(a => a[0] === k).length === 1) && !Object.values(EGG_AT).some(a => /'s file$/.test(a[1]))), 'an index page has more or less than its one egg, or a file has one');
    for (const m of ['cp', 'coll']) { await open(p, m, 0); await held(p, m, 330, 92, m + ' with one film watched'); } ok(!p.errs.length, 'one film, page errors: ' + p.errs.slice(0, 2).join(' | ')); };
  const land = async () => { const p = await boot(832, 384); for (const m of ['cp', 'raft', 'coll', 'dc']) { await p.evaluate(m => openColl(m), m); await sleep(500);
      const r = await p.evaluate(() => { const s = document.querySelector('#collView .rf-sec, #collView [class$="-body"] > :not(.rf-grp)'), q = document.querySelector('#collView .pg-q').getBoundingClientRect(), t = document.querySelector('#collView .rf-tabs').getBoundingClientRect(); return [s ? s.getBoundingClientRect().top : 999, Math.abs(q.top + q.height / 2 - t.top - t.height / 2), document.querySelector('#collPanel').scrollWidth - document.querySelector('#collPanel').clientWidth]; });
      ok(r[0] < 250, m + ' sideways: the list starts at ' + r[0]); ok(r[1] < 6, m + ' sideways: the search is not beside the universes'); ok(r[2] <= 0, m + ' sideways: the page scrolls across'); }
    // the connections' box is the drawing itself on every screen
    for (const [w, h] of [[832, 384], [430, 932], [820, 1180]]) { await p.setViewportSize({ width: w, height: h }); await p.evaluate(() => { openColl('raft'); collShow('ego'); }); await sleep(700);
      const d = await p.evaluate(() => { const s = document.querySelector('#collView .npweb'), r = s.getBoundingClientRect(), m = s.getScreenCTM(); return [Math.abs(r.left - m.e), Math.abs(r.top - m.f), Math.abs(r.width / 320 - m.a) * 320]; }); ok(d.every(x => x < 1.5), `the connections' box is off its drawing at ${w} x ${h}: ` + d); }
    ok(!p.errs.length, 'page errors: ' + p.errs.slice(0, 2).join(' | ')); };
  await Promise.all([page('raft'), page('cp')]); await Promise.all([page('coll'), few(), land()]);
  await b.close(); console.log(fails.length ? 'FAIL\n' + fails.join('\n') : 'ok: Smile, Whatever I want, Avengers…, one an index page from anywhere on it; the archives sideways'); process.exit(fails.length ? 1 : 0); })();
