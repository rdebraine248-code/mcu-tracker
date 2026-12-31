// Damage Control's incidents (October 2026), part of the field reports since 28 December 2026: each on its own title's report; the search finds
// them; names link into the indexes you've found, plain before; back steps through every file you opened; case numbers; the replays' file button
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const fs = require('fs'), sleep = ms => new Promise(r => setTimeout(r, ms));
(async () => { const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
  const ctx = await b.newContext({ viewport: { width: 412, height: 900 } });
  await ctx.addInitScript(s => { if (!sessionStorage.getItem('x')) { localStorage.setItem('mcu-watch-tracker-v1', s); sessionStorage.setItem('x', 1); } }, JSON.stringify({ entered: 1, booted: 1, orderPicked: 1, checks: {} }));
  await ctx.route('**/*', r => { const u = r.request().url(); if (/\/(data|kit|west|doors(?:-[a-z]+)?|t-[a-z]+)\.[0-9a-f]{12}\.js$/.test(u)) return r.fulfill({ path: require('path').join(require('path').dirname(process.argv[2]), u.split('/').pop()), contentType: 'text/javascript' });   /* a split main's files data (mainsplit.py) */ return u === 'http://t/' ? r.fulfill({ body: fs.readFileSync(process.argv[2], 'utf8'), contentType: 'text/html; charset=utf-8' }) : u.startsWith('http://t/') ? r.fulfill({ body: '<!doctype html><title>x</title>', contentType: 'text/html' }) : r.continue(); });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message)); await p.goto('http://t/'); await sleep(1200);
  await p.evaluate(() => { const st = state; st.checks = {}; DATA.chapters.forEach(c => { st.unlocked[c.id] = true; c.items.forEach(i => st.checks[ck(c, i.t)] = true); }); DATA.timeline.forEach(e => st.checks['tl::' + e.t] = true);
    st.mvEver = 1; st.incEver = 1; st.charOpen = {}; st.seen = {}; DATA.chars.forEach(c => { st.charOpen[c.id] = 1; st.seen[c.id] = true; c.items.forEach(i => st.checks[ck(c, i.t)] = true); }); st.raftIn = 0; st.cpIn = 1; st.collIn = 0; persist(); });
  await p.reload(); await sleep(9000); await p.evaluate(() => { const g = [...document.querySelectorAll('button')].find(b => /got it/i.test(b.textContent)); if (g) g.click(); }); await sleep(400);
  const fails = [], ok = (c, m) => { if (!c) fails.push(m); };
  const where = () => p.evaluate(() => ({ open: collOpen, mode: collMode, rec: collRec, atl: atlOpen }));
  const back = async () => { await p.goBack().catch(() => {}); await sleep(700); };
  await p.evaluate(() => openAtlas()); await sleep(800);
  await p.evaluate(() => openColl('rep')); await sleep(500);
  // every incident belongs to exactly one report, and that report lists it
  const own = await p.evaluate(() => { const L = msList(), bad = []; DC.forEach(d => { const R = L.filter(T => msOfT(dcT(d), '', T)); if (R.length !== 1) bad.push(d.id + ' on ' + R.length); }); const shown = L.filter(atlSeenT).flatMap(T => { const e = document.createElement('div'); msSide = 1; e.innerHTML = msHTML(T); return [...e.querySelectorAll('.ms-inc [data-dcr]')].map(x => x.dataset.dcr); }); return { bad, n: shown.length, all: DC.length, uniq: new Set(shown).size }; });
  ok(!own.bad.length && own.n === own.all && own.uniq === own.all, 'every incident is on one report: ' + JSON.stringify(own).slice(0, 300));
  await p.evaluate(() => collShow('dc-bny')); await sleep(500);
  const ch = await p.evaluate(() => ({ btnA: document.querySelectorAll('.dc-chips button[data-dcp^="A:"]').length, spanT: document.querySelectorAll('.dc-chips span.v').length, btnT: document.querySelectorAll('.dc-chips button.v').length, spanO: document.querySelectorAll('.dc-chips span.o').length, btnO: document.querySelectorAll('.dc-chips button.o').length }));
  ok(ch.btnA > 0 && ch.spanT > 0 && !ch.btnT && ch.spanO > 0 && !ch.btnO, 'Compound found: hero links; Raft and Collection not found: plain names: ' + JSON.stringify(ch));
  await p.evaluate(() => document.querySelector('.dc-chips button[data-dcp^="A:"]').click()); await sleep(600);
  let w = await where(); ok(w.mode === 'cp' && w.rec, 'a hero file opens: ' + JSON.stringify(w));
  await back(); w = await where(); ok(w.mode === 'rep' && w.rec === 'dc-bny' && await p.evaluate(() => !!document.querySelector('.dc-head')), 'back returns to the report: ' + JSON.stringify(w));
  await back(); w = await where(); ok(w.mode === 'rep' && !w.rec, 'then to the list: ' + JSON.stringify(w));
  await back(); w = await where(); ok(!w.open && w.atl, 'then out to the Atlas: ' + JSON.stringify(w));
  await p.evaluate(() => openColl('rep')); await sleep(500);
  const typ = async q => { await p.fill('#repQ', q); await sleep(300); return p.evaluate(() => [...document.querySelectorAll('.dc-row b')].map(x => x.textContent)); };
  let F = await typ('harlem'); ok(F.length >= 3 && F.some(x => /Harlem Rampage/.test(x)), 'search by place: ' + F);
  F = await typ('wakanda'); ok(F.some(x => /Battle of Wakanda/.test(x)), 'search by name');
  F = await typ('dora milaje'); ok(F.some(x => /Mount Bashenga/.test(x)), 'search by team: ' + F.length);
  F = await typ('natasha'); ok(F.some(x => /Battle of New York/.test(x)), 'search by who: ' + F.length);
  F = await typ('2016'); ok(F.some(x => /Lagos/.test(x)), 'search by year'); F = await typ('captain america'); ok(F.some(x => /Battle of New York/.test(x)) && F.some(x => /Celestial Island/.test(x)), 'search by alias: ' + F.length);
  F = await typ('zzzz'); ok(await p.evaluate(() => !!document.querySelector('.rep-body .sr-empty')), 'nothing found says so');
  await p.evaluate(() => document.querySelector('.pg-qx').click()); await sleep(300);
  // one register a tab, its own letters, numbered in release order: no case number anywhere twice, none skipped, never back in release
  const reg = await p.evaluate(() => { const rk = d => REL_IX[d.t] ?? REL_IX[d.t + " S1"];
    const per = RF_UNI.map(([u]) => { const L = DC.filter(d => dcU(d) === u).sort((a, b) => DC_NO[a.id].localeCompare(DC_NO[b.id])), nums = L.map(d => +DC_NO[d.id].slice(-3)), R = L.map(rk);
      return [u, L.length, nums.every((n, i) => n === i + 1), R.every((r, i) => r != null && (!i || r >= R[i - 1])), L.every(d => DC_NO[d.id].startsWith(DC_TAB[u] + '-'))]; });
    return { per, unique: new Set(Object.values(DC_NO)).size === DC.length }; });
  ok(reg.unique && reg.per.every(r => r[2] && r[3] && r[4]), 'each tab numbers its cases with its own letters, 001 onward in release order, none repeated: ' + JSON.stringify(reg));
  await p.evaluate(() => collShow('dc-bny')); await sleep(400);
  const tm = await p.evaluate(() => { const h = [...document.querySelectorAll('.co-h')].find(x => x.textContent === 'Teams'); return h ? [...h.nextElementSibling.children].map(x => x.textContent + ':' + x.tagName) : null; });
  ok(tm && tm.includes('The Avengers:BUTTON') && tm.some(x => /Chitauri:SPAN/.test(x)), 'teams on the report, linked where the index is found: ' + tm);
  // no door to find: the field reports stand in the Agent File from the first title watched (owner, 28 December 2026)
  await p.evaluate(() => { closeColl(); }); await sleep(500); await p.evaluate(() => { atlSub('city', 'ny'); }); await sleep(700); await p.evaluate(() => atlSelect(document.getElementById('atlMap'), 'Midtown', true)); await sleep(800);
  ok(await p.evaluate(() => !document.querySelector('.atl-dc') && !EGGS.some(e => e[0] === 'damagecontrol')), 'Midtown still has a Damage Control door');
  await p.evaluate(() => { state.eggs = {}; openFile(); }); await sleep(900); ok(await p.evaluate(() => !!document.querySelector('.hf-arch [data-arch="rep"]')), 'the Agent File lists the field reports with nothing found');
  // a battle replay's file button follows the same rule as the report's names: never into an index you haven't found
  const tr = async () => p.evaluate(() => { const out = { A: [0, 0], T: [0, 0] };   // [shown, hidden] per index, over every replay's every unit with a file
    for (const id of Object.keys(TR)) { if (!DC.some(d => d.id === id && dcSeen(d))) continue; openColl('rep', true, true); collShow(id); trOpen[id] = true;
      const sec = document.querySelector(`.tr[data-tr="${id}"]`); if (sec) sec.outerHTML = trHTML(id); else continue;
      TR[id].units.forEach((u, i) => { if (!u.f) return; trPick = i; trWho(id); const tg = u.f.split(':')[0], fb = document.querySelector(`.tr[data-tr="${id}"] [data-trf]`); out[tg][fb.hidden ? 1 : 0]++; }); trPick = null; }
    return out; });
  let t1 = await tr(); ok(t1.T[0] === 0 && t1.T[1] > 0 && t1.A[0] > 0, 'Raft not found: no replay opens a villain file; Compound found: hero files open: ' + JSON.stringify(t1));
  await p.evaluate(() => { state.raftIn = 1; state.cpIn = 0; }); let t2 = await tr();
  ok(t2.A[0] === 0 && t2.A[1] > 0 && t2.T[0] > 0, 'and the other way round: ' + JSON.stringify(t2));
  await p.evaluate(() => { state.cpIn = 0; state.raftIn = 0; const fb = document.createElement('button'); fb.dataset.trf = 'T:' + THREATS.find(o => rfSteps(o).length).id; document.querySelector('.tr').appendChild(fb); fb.click(); });
  await sleep(300); ok(await p.evaluate(() => collMode === 'rep'), 'a forced click on a hidden file button still goes nowhere');
  console.log(fails.length ? 'FAIL\n' + fails.join('\n') : 'ok', errs.length ? 'errors ' + errs.join(' | ') : '');
  await b.close(); process.exit(fails.length || errs.length ? 1 : 0); })();

