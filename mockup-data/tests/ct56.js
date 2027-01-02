// the S.H.I.E.L.D. keycard (October 2026): a sideways swipe on the box's stripes brings up the reader with your own Agent ID; a swipe of the
// card through it reads your level: Level 7 (Top Secret) and up gets in, the doors part on one short scene and shut again by themselves, and
// that files the egg; a tap leaves early and still counts; below it you're turned away and told your level, whatever you've watched. No files
// behind it any more (owner, 26 December 2026). The box only pans up and down. Run it on the BUILT app
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs'), sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true });
  await ctx.addInitScript(s => { if (!sessionStorage.getItem('x')) { localStorage.setItem('mcu-watch-tracker-v1', s); sessionStorage.setItem('x', 1); } }, JSON.stringify({ entered: 1, booted: 1, orderPicked: 1, checks: {} }));
  await ctx.route('**/*', r => { const u = r.request().url(); if (/\/(data|kit|west|doors(?:-[a-z]+)?|t-[a-z]+)\.[0-9a-f]{12}\.js$/.test(u)) return r.fulfill({ path: require('path').join(require('path').dirname(process.argv[2]), u.split('/').pop()), contentType: 'text/javascript' });   /* a split main's files data (mainsplit.py) */ return u === 'http://t/' ? r.fulfill({ body: fs.readFileSync(process.argv[2], 'utf8'), contentType: 'text/html; charset=utf-8' }) : u.startsWith('http://t/') ? r.fulfill({ body: '<!doctype html><title>x</title>', contentType: 'text/html' }) : r.continue(); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto('http://t/'); await sleep(1200);
  const fails = [], ok = (c, m) => { if (!c) fails.push(m); };
  const cdp = await ctx.newCDPSession(p);
  const swipe = async (x0, x1, y, y1 = y + 2) => { await cdp.send('Input.dispatchTouchEvent', { type: 'touchStart', touchPoints: [{ x: x0, y }] }); for (let i = 1; i <= 12; i++) { await cdp.send('Input.dispatchTouchEvent', { type: 'touchMove', touchPoints: [{ x: x0 + (x1 - x0) * i / 12, y: y + (y1 - y) * i / 12 }] }); await sleep(16); } await cdp.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] }); };
  const run = async watched => {
    await p.evaluate(w => { const st = state; st.checks = {}; st.eggs = {}; const c = DATA.chars.find(c => c.id === SHIELD_BOX); (st.charOpen = st.charOpen || {})[c.id] = 1; (st.seen = st.seen || {})[c.id] = true; st.hush = {};   // (they've been met: no lock on any of them)
      c.items.forEach(i => { if (w !== 'all' && w.includes(i.t)) st.checks[ck(c, i.t)] = true; }); if (w === 'all') { DATA.chapters.forEach(c => c.items.forEach(i => { st.checks[ck(c, i.t)] = true; })); DATA.chars.forEach(c => c.items.forEach(i => { st.checks[ck(c, i.t)] = true; })); } st.mode = 'chars'; persist(); }, watched);
    await p.reload(); await sleep(2500);
    await p.evaluate(() => activate(document.querySelector(`.tile[data-id="${SHIELD_BOX}"]`))); await sleep(1500);
    ok(await p.evaluate(() => panel.style.touchAction === 'pan-y'), 'the S.H.I.E.L.D. box pans only up and down');
    const r = await p.evaluate(() => { const s = panel.firstElementChild.getBoundingClientRect(); return [s.left, s.top, s.width]; });
    await swipe(r[0] + 20, r[0] + r[2] - 20, r[1] + 6); await sleep(1000);
    ok(await p.evaluate(() => { const k = document.getElementById('kcReader'); return k && !k.hidden && !!k.querySelector('.kcard .hf-id'); }), 'the reader comes up with the Agent ID');
    const c = await p.evaluate(() => { const k = document.getElementById('kcard').getBoundingClientRect(); return [k.left, k.top, k.width, k.height]; });
    const g = await p.evaluate(() => { const k = document.querySelector('.l7-win').getBoundingClientRect(); return [k.left + k.width / 2, k.top + k.height / 2]; }); await swipe(c[0] + c[2] / 2, g[0], c[1] + c[3] / 2, g[1]);   // up under the glass (owner, 31 December 2026: "you swipe the card into the initialization screen ... it's actually like a scanning window")
    await p.waitForSelector('#kcReader .l7-scr.ok, #kcReader .l7-scr.no', { timeout: 20000 }).catch(() => {});
    return p.evaluate(() => { const s = document.querySelector('#kcReader .l7-scr'), A = achList(); return { lv: xpLevel(xpOf(A), A), ok: !!s && s.classList.contains('ok'), no: !!s && s.classList.contains('no'), says: s ? s.textContent : '', egg: !!(state.eggs || {}).level7, files: document.querySelectorAll('#kcReader .kfile, #kcReader [data-kf]').length }; });
  };
  // your own level decides (owner, 26 December 2026): Level 7, Top Secret, and up get in, everyone else is turned away, whatever they've watched; and there's no file behind the door, only the place
  let R = await run('all');
  ok(R.lv >= 7 && R.ok && !R.no, 'Level 7 and up is let in: ' + JSON.stringify(R));
  const gone = async ms => { for (let i = 0; i < ms / 200; i++) { if (await p.evaluate(() => document.getElementById('kcReader').hidden)) return true; await sleep(200); } return false; };
  ok(await p.waitForSelector('#kcReader .l7-room canvas', { timeout: 20000, state: 'attached' }).then(() => 1, () => 0), 'there is a place behind the doors');
  ok(await gone(40000) && await p.evaluate(() => !!(state.eggs || {}).level7 && !document.querySelector('#kcReader canvas') && !document.querySelector('#kcReader [data-kf]')), 'the doors shut by themselves, it is filed, and nothing is left behind');
  R = await run('all'); await p.waitForSelector('#kcReader .l7-room canvas', { timeout: 20000, state: 'attached' }).catch(() => {}); await sleep(2500); await p.evaluate(() => document.getElementById('kcReader').click());
  ok(await gone(3000) && await p.evaluate(() => !!(state.eggs || {}).level7), 'a tap leaves early, and it still counts');
  R = await run(['Captain Marvel', 'The Avengers', 'Agents of S.H.I.E.L.D. S1']);
  ok(R.lv < 7 && R.no && !R.ok && !R.egg && R.says.includes('Level ' + R.lv), 'below Level 7 the reader turns you away and says your level, even with the three old titles watched: ' + JSON.stringify(R));
  ok(await p.evaluate(() => EGGS.some(e => e[0] === 'level7') && EGGS.find(e => e[0] === 'fury')[1] === 'They were in his jacket'), 'the eggs list');
  console.log(fails.length ? 'FAIL\n' + fails.join('\n') : 'ok', errs.length ? 'errors ' + errs.join(' | ') : '');
  await b.close(); process.exit(fails.length || errs.length ? 1 : 0); })();
