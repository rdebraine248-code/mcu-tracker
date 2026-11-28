// Hela's ceiling (owner, 28 November 2026): after Thor: Ragnarok, her Raft file pulled down from its very top uncovers Odin's ceiling,
// pinned to the top of the screen; a short pull springs back with nothing found; a full pull held breaks the ceiling and uncovers the mural,
// which records the egg; letting go mid-break records nothing; another file, or her file scrolled down, does nothing; a finger does the same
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
  const upTo = async t => { await p.goto('http://t/'); await sleep(1800);
    await p.evaluate(t => { const L = DATA.timeline.map(e => e.t), n = L.indexOf(t); state.checks = {}; DATA.chapters.forEach(c => c.items.forEach(i => { const k = L.indexOf(i.t); if (k >= 0 && k <= n) state.checks[ck(c, i.t)] = true; }));
      state.eggs = Object.assign({}, { compound: 1, raft: 1, collector: 1 }); persist(); renderAll(); setInterval(() => { try { sayQ.length = 0; } catch (e) {} }, 50); }, t); await sleep(400); };
  const open = async id => { await p.evaluate(() => openColl('raft')); await sleep(600); await p.evaluate(id => fileGo('T', id), id); await sleep(900); };
  const look = () => p.evaluate(() => { const s = document.querySelector('.hc-sky'), v = document.getElementById('collView');
    return { sky: s && !s.hidden ? s.getBoundingClientRect().height : 0, top: s ? s.getBoundingClientRect().top : -1, moved: v.style.transform, mural: !!(s && s.classList.contains('hc-mural')), rec: collRec, egg: !!(state.eggs || {}).hela }; });
  const pullBy = async (d, hold) => { await p.mouse.move(190, 300); await p.mouse.down(); await p.mouse.move(190, 300 + d, { steps: 14 }); await sleep(hold); };

  await upTo('Thor: Ragnarok'); await open('hela');
  ok(await p.evaluate(() => collRec === 'hela' && collMode === 'raft'), 'Hela\'s Raft file did not open');
  // a short pull: the ceiling is uncovered at the top, the page follows; let go and it springs back, nothing found
  await pullBy(140, 300); let L = await look();
  ok(L.sky > 80 && L.top === 0 && Math.abs(parseFloat((L.moved.match(/translateY\(([\d.]+)/) || [])[1]) - L.sky) < 1, 'a short pull did not uncover the ceiling at the top ' + JSON.stringify(L));
  await p.mouse.up(); await sleep(800); L = await look();
  ok(!L.sky && !L.moved && !L.egg && L.rec === 'hela', 'a short pull did not spring back cleanly, or found the egg, or tapped through ' + JSON.stringify(L));
  // a full pull, let go while it cracks: nothing found
  await pullBy(600, 900); L = await look(); ok(L.sky > 200 && !L.egg, 'a full pull did not open the ceiling all the way ' + JSON.stringify(L));
  await p.mouse.up(); await sleep(900); L = await look(); ok(!L.sky && !L.egg, 'letting go mid-break did not close it, or found the egg ' + JSON.stringify(L));
  // a full pull held: it breaks and the mural is uncovered, which records the egg; letting go then springs the page back
  await pullBy(600, 7000); L = await look(); ok(L.mural && L.egg && L.sky > 200, 'holding a full pull did not uncover the mural and find the egg ' + JSON.stringify(L));
  ok(await p.evaluate(() => { const c = document.querySelector('.hc-sky canvas'), x = c.getContext('2d').getImageData(0, 0, c.width, c.height).data; for (let i = 3; i < x.length; i += 4) if (x[i]) return false; return true; }), 'plaster left on the mural');
  await p.mouse.up(); await sleep(900); L = await look(); ok(!L.sky && !L.moved && !L.mural, 'the page did not spring back after the mural ' + JSON.stringify(L));
  // scrolled down her file, a pull does nothing
  await p.evaluate(() => { delete state.eggs.hela; document.getElementById('collPanel').scrollTop = 300; }); await sleep(200);
  await pullBy(300, 300); L = await look(); ok(!L.sky, 'a pull from partway down the file uncovered the ceiling'); await p.mouse.up(); await sleep(300);
  // a finger, from the very top: the same pull (real touch events, so the scroll is held back)
  await p.evaluate(() => { document.getElementById('collPanel').scrollTop = 0; }); await sleep(200);
  const cdp = await ctx.newCDPSession(p), T = (type, y) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x: 190, y }] });
  await T('touchStart', 300); for (let y = 310; y <= 900; y += 20) { await T('touchMove', Math.min(y, 820)); await sleep(16); }
  await sleep(600); L = await look(); ok(L.sky > 200 && await p.evaluate(() => document.getElementById('collPanel').scrollTop === 0), 'a finger pull did not open the ceiling, or scrolled the file ' + JSON.stringify(L));
  await sleep(6500); L = await look(); ok(L.mural && L.egg, 'a finger pull held did not find the egg ' + JSON.stringify(L));
  await T('touchEnd'); await sleep(900); L = await look(); ok(!L.sky && !L.moved, 'the page did not spring back after the finger let go ' + JSON.stringify(L));
  // another Raft file: a pull does nothing
  await p.evaluate(() => { delete state.eggs.hela; }); const other = await p.evaluate(() => THREATS.find(o => o.id !== 'hela' && rfSteps(o).length).id); await open(other);
  await pullBy(600, 600); L = await look(); ok(!L.sky && !L.moved, 'a pull on another file (' + other + ') uncovered the ceiling'); await p.mouse.up(); await sleep(300);
  ok(await p.evaluate(() => EGGS.some(e => e[0] === 'hela') && EGG_AT.hela && EGG_AT.hela[0] === 'raft'), 'the Agent File is missing the egg, or its sector');
  ok(!errs.length, 'page errors: ' + errs.slice(0, 2).join(' | '));
  await b.close(); console.log(fails.length ? 'FAIL\n' + fails.join('\n') : 'ok: Hela\'s ceiling'); process.exit(fails.length ? 1 : 0); })();
