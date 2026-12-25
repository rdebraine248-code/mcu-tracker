// the file eggs the owner kept, each where it belongs now, and Battleworld (owner, 24 December 2026). Each does nothing before its film, and after it plays
// through from one hold, records itself and leaves nothing behind: the Expo model on Flushing Meadows, nothing on Monaco any more (the whips are cut),
// the Mandarin on his headline in Comms, the dance and the falls on the two names in the Network. In the Multiverse, any world dropped on any other
// plays Battleworld, whichever is dragged (the plain incursion is gone), and every world is back in its place after
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs'), path = require('path'), sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const fails = [], ok = (c, m) => { if (!c) fails.push(m); };
  const boot = async calm => { const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, reducedMotion: calm ? 'reduce' : 'no-preference' });
    await ctx.route('**/*', r => { const u = r.request().url(); if (/\/data\.[0-9a-f]{12}\.js$/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), u.split('/').pop()), contentType: 'text/javascript' });
      if (/\/network\.html/.test(u)) return r.fulfill({ path: path.join(path.dirname(process.argv[2]), 'network.html'), contentType: 'text/html; charset=utf-8' });
      return u === 'http://t/' ? r.fulfill({ body: fs.readFileSync(process.argv[2], 'utf8'), contentType: 'text/html; charset=utf-8' }) : r.continue(); });
    await ctx.addInitScript(s => { if (!sessionStorage.getItem('x')) { localStorage.setItem('mcu-watch-tracker-v1', s); sessionStorage.setItem('x', 1); } }, JSON.stringify({ entered: 1, booted: 1, onLeftSeen: 1, orderPicked: 1, checks: {} }));
    const p = await ctx.newPage(); p.errs = []; p.on('pageerror', e => p.errs.push(e.message)); await p.goto('http://t/'); await sleep(1800);
    await p.evaluate(() => { state.eggs = { compound: 1, raft: 1, collector: 1 }; setInterval(() => { try { sayQ.length = 0; } catch (e) {} }, 50); }); return p; };
  // everything watched but the one film, or everything
  const seen = (p, not) => p.evaluate(not => { state.checks = {}; DATA.chapters.forEach(c => c.items.forEach(i => { if (i.t !== not) state.checks[ck(c, i.t)] = true; })); if (window.newsKey || typeof newsKey === 'function') Object.keys(NEWS).forEach(t => (NEWS[t] || []).forEach((_, i) => { state.news[newsKey(t, i)] = 1; })); persist(); renderAll(); }, not);
  const E = (p, k) => p.evaluate(k => !!(state.eggs || {})[k], k), hold = async (p, q, ms, to) => { await p.mouse.move(q[0], q[1]); await p.mouse.down(); await sleep(ms); if (to) for (const t of to) await p.mouse.move(t[0], t[1], { steps: 6 }); await p.mouse.up(); };
  const got = async (p, k, s) => { for (let i = 0; i < s * 4 && !await E(p, k); i++) await sleep(250); return E(p, k); };
  const clean = async (p, what) => { let l = 1; for (let i = 0; i < 24 && l; i++) { l = await p.evaluate(() => document.querySelectorAll('.fx-lock, .vk-c, .expo-on, .atl-holo').length + (atlFxOn ? 1 : 0)); if (l) await sleep(250); } ok(!l, what + ' left something behind'); ok(!p.errs.length, what + ', page errors: ' + p.errs.slice(0, 2).join(' | ')); };
  const pin = (p, id) => p.evaluate(id => { const e = [...document.querySelectorAll('#atlView .atl-pins [data-p]')].find(e => e.dataset.p === id), r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }, id);

  const expo = async () => { const p = await boot(); const go = async () => { await p.evaluate(() => { openAtlas(); atlSub('city', 'ny'); }); await sleep(1500); await hold(p, await pin(p, 'Flushing Meadows, Queens'), 760); };
    await seen(p, 'Iron Man 2'); if (await p.evaluate(() => { openAtlas(); atlSub('city', 'ny'); return !![...document.querySelectorAll('#atlView .atl-pins [data-p]')].find(e => e.dataset.p === 'Flushing Meadows, Queens'); })) { await go(); ok(!await p.evaluate(() => atlFxOn), 'the Expo played before Iron Man 2'); }
    await seen(p); await go(); ok(await p.evaluate(() => atlFxOn), 'the Expo did not start on Flushing Meadows'); const k = await p.evaluate(() => atlHome(document.querySelector('#atlView .atl-map')).k); ok(await got(p, 'expo', 14), 'the Expo did not record'); await sleep(700); ok(Math.abs(await p.evaluate(() => atlT.k) - k) < k * .02, 'the map did not go back to where it was'); await clean(p, 'the Expo'); await p.context().close(); };
  // the whips are cut (owner, 25 December 2026): a hold on Monaco does nothing now, and there's no file for them
  const monaco = async () => { const p = await boot(); await seen(p); await p.evaluate(() => { openAtlas(); atlSub('earth'); }); await sleep(900); const q = await pin(p, 'monaco'); await hold(p, q, 1000); await sleep(300); ok(!await p.evaluate(() => atlFxOn || EGGS.some(e => e[0] === 'vanko') || !!EGG_AT.vanko), 'the whips are still there'); await clean(p, 'Monaco'); };
  const mand = async () => { const p = await boot(), on = () => p.evaluate(() => !!document.querySelector('.fx-lock')); await seen(p); const open = async t => { await p.evaluate(t => openComms(t), t); await sleep(900); };
    await open('news'); await hold(p, [200, 420], 120); await sleep(300); ok(!await on(), 'a tap on the news started the broadcast'); await p.mouse.move(200, 420); await p.mouse.down(); await sleep(120); await p.mouse.move(200, 340, { steps: 5 }); await sleep(700); ok(!await on(), 'a scroll started the broadcast'); await p.mouse.up();
    await open('msg'); await hold(p, [200, 420], 700); ok(!await on(), 'a hold on the messages started the broadcast'); await open('news');
    // anywhere on the News page, not only the headline about him: two places far apart
    for (const q of [[200, 420], [60, 640]]) { await p.evaluate(() => { delete state.eggs.mandarin; }); await hold(p, q, 700); ok(await on(), 'a hold on the News page at ' + q + ' started nothing'); ok(await got(p, 'mandarin', 11), 'the Mandarin did not record from ' + q); await clean(p, 'the Mandarin'); ok(await p.evaluate(() => commsOpen && commsTab === 'news'), 'Comms is not as it was'); }
    await p.evaluate(() => { delete state.eggs.mandarin; }); await seen(p, 'Iron Man 3'); await open('news'); await hold(p, [200, 420], 700); ok(!await on(), 'the Mandarin played before Iron Man 3'); await p.context().close(); };
  const net = async (a, c, film, id, s) => { const p = await boot(); const go = async () => { await p.evaluate(() => openNet()); await sleep(2200); const f = p.frames().find(f => /network/.test(f.url())); await f.evaluate(([a, b]) => { lockOn(N.find(p => p.id === a)); showLink(N.find(p => p.id === b)); }, [a, c]); await sleep(1200);
      const o = await p.evaluate(() => { const r = document.getElementById('netFrame').getBoundingClientRect(); return [r.left, r.top]; }), q = await f.evaluate(() => { const r = document.getElementById('lName').getBoundingClientRect(); return [r.left + 40, r.top + r.height / 2]; }); await hold(p, [q[0] + o[0], q[1] + o[1]], 950); return f; };
    await seen(p); let f = await go(); ok(await f.evaluate(() => !!PAIR && !!document.getElementById('prFx')), id + ' did not start from the two names'); ok(await got(p, id, s), id + ' did not record');
    ok(await f.evaluate(() => !PAIR && !document.getElementById('prFx') && !cv.style.opacity && card.classList.contains('on') && !!link), id + ': the room is not as it was'); ok(!p.errs.length, id + ', page errors: ' + p.errs.slice(0, 2).join(' | '));
    // before its film
    await p.evaluate(id => { delete state.eggs[id]; }, id); await seen(p, film); await p.evaluate(() => netSync()); f = await go(); ok(await f.evaluate(() => !PAIR), id + ' played before ' + film); await p.context().close(); };
  const worlds = async () => { const p = await boot(true); await seen(p); await p.evaluate(() => { openAtlas(); atlSub('multi'); }); await sleep(1200);
    for (const [a, c] of [['battleworld', 'u-fox'], ['u-fox', 'battleworld'], ['e828', 'u-fox'], ['u-fox', 'carter'], ['zombies', 'hela']]) { await p.evaluate(() => { delete state.eggs.battleworld; });
      await p.evaluate(() => { const m = document.querySelector('#atlView .atl-map'); atlT = atlHome(m); atlDraw(); }); const q = await pin(p, a), r = await pin(p, c); await hold(p, q, 900, [r]); await sleep(400);
      const z = await pin(p, a); ok(await E(p, 'battleworld'), a + ' on ' + c + ' did not play Battleworld'); ok(Math.hypot(z[0] - q[0], z[1] - q[1]) < 1, a + ' did not go back to its place'); }
    ok(await p.evaluate(() => EGGS.filter(e => /^(incursion|battleworld)$/.test(e[0])).length === 1), 'more than one egg for the same drop');
    ok(!p.errs.length, 'the Multiverse, page errors: ' + p.errs.slice(0, 2).join(' | ')); await p.context().close(); };
  const L = { expo, monaco, mand, dance: () => net('steve-rogers', 'peggy-carter', 'Avengers: Endgame', 'lastdance', 14), falls: () => net('tchalla', 'killmonger', 'Black Panther', 'killmonger', 16), worlds };
  const pick = process.argv[3] ? process.argv[3].split(',') : Object.keys(L); for (let i = 0; i < pick.length; i += 3) await Promise.all(pick.slice(i, i + 3).map(k => L[k]().catch(e => fails.push(k + ': ' + e.message.slice(0, 200)))));
  await b.close(); console.log(fails.length ? 'FAIL\n' + fails.join('\n') : 'ok: the moved eggs where they belong, and Battleworld from any two worlds'); process.exit(fails.length ? 1 : 0); })();
