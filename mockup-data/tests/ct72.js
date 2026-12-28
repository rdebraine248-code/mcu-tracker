// the Agent File's Classified by sector (owner, 16 November 2026): a tile for each part of the datapad that has eggs, each egg in exactly one;
// a tile opens a full-size pop-up of its eggs: found ones with where they were found, the rest [ Classified ] with no lead, ten taps for the
// hint; back closes the pop-up and leaves the Agent File; a notification opens the egg's sector, glowing on it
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
  await p.evaluate(() => { state.eggs = { compound: 1, ironhud: 1, webs: 1, groot: 1, knowhere: 1 }; persist(); renderAll(); setInterval(() => { try { sayQ.length = 0; } catch (e) {} }, 50); });
  ok(await p.evaluate(() => EGGS.every(e => EGG_AT[e[0]] && (EGG_ARCH[EGG_AT[e[0]][0]] || EGG_SECS.some(s => s[0] === EGG_AT[e[0]][0])) && EGG_AT[e[0]][1]) && Object.keys(EGG_AT).length === EGGS.length), 'an egg with no sector or place, or a place for no egg');
  await p.evaluate(() => openFile()); await sleep(600);
  const t = await p.evaluate(() => [...document.querySelectorAll('#fileView .af-s')].map(e => [e.dataset.afs, e.querySelector('.n').textContent, !!e.querySelector('.stamp')]));
  ok(t.reduce((n, x) => n + +x[1].split('/')[1], 0) === await p.evaluate(() => EGGS.length), 'the sectors don\'t add up to every egg ' + JSON.stringify(t));
  // the Compound, the Raft and the Collection share one tile, Archives (owner, 24 December 2026), and no tile has a line over its name
  const nA = await p.evaluate(() => EGGS.filter(e => EGG_ARCH[EGG_AT[e[0]][0]]).length);
  ok(t.map(x => x[0]).join() === 'archives,story,atlas,logs,netcomms,else' && t[0][1] === '1/' + nA && t[1][1].startsWith('3/') && t.every((x, i) => x[2] === (!i && nA === 1)), 'the tiles, their counts or cleared stamps wrong ' + JSON.stringify(t));
  ok(await p.evaluate(() => !document.querySelector('#fileView .af-s small') && [...document.querySelectorAll('#fileView .af-s')].every(e => e.scrollWidth <= e.clientWidth && e.querySelector('b').getClientRects().length === 1 && e.querySelector('b').offsetHeight < 26)), 'a label over a tile\'s name, or a name on two lines');
  await p.tap('#fileView [data-afs=archives]'); await sleep(700);
  const c = await p.evaluate(() => [...document.querySelectorAll('.afp .cd')].map(e => [...e.childNodes].filter(n => !(n.classList && n.classList.contains('chp'))).map(n => n.textContent).join('').trim()));   // the archives' cards open with their chapter's name
  ok(await p.evaluate(() => [...document.querySelectorAll('.afp .cd')].every(e => e.querySelector('.chp') && e.querySelector('.chp').textContent)), 'an archive card without its chapter');
  ok(await p.evaluate(() => { const n = [...document.querySelectorAll('.afp .cd .chp')].map(e => DATA.chapters.findIndex(c => c.title === e.textContent)); return n.every((x, i) => !i || x >= n[i - 1]); }), 'the archive cards are not in story order');
  ok(await p.evaluate(() => { const v = [...document.querySelectorAll('.afp .cd')].map(e => [EGG_ARCH[EGG_AT[e.dataset.ach.slice(4)][0]][1], e.style.getPropertyValue('--c').trim()]); return v.every(x => x[0] === x[1]); }), 'an archive card without its archive\'s colour');
  ok(c.length === nA && c.filter(x => /^Recovered/.test(x)).length === 1 && c.filter(x => x === '[ Classified ]').length === nA - 1 && c.some(x => /Anywhere in the Collection/.test(x)), 'the Archives pop-up ' + JSON.stringify(c));
  await p.goBack(); await sleep(600); ok(await p.evaluate(() => !document.querySelector('.afp') && fileOpen), 'back did not close just the pop-up');
  // the cards keep the dots' order: a found egg stays where its dot is
  await p.tap('#fileView [data-afs=story]'); await sleep(700);
  ok(await p.evaluate(() => { const d = [...document.querySelectorAll('.afp .top .af-tk i')].map(i => i.classList.contains('on')), c = [...document.querySelectorAll('.afp .cd')].map(e => e.classList.contains('f')); return d.length === c.length && d.every((x, i) => x === c[i]) && c.some((x, i) => x && c.slice(0, i).includes(false)); }), 'the cards are not in the dots\' order');
  ok(await p.evaluate(() => ![...document.querySelectorAll('.afp .cd')].some(c => c.scrollHeight > c.clientHeight + 1)), 'a card\'s text spills out of it');
  await p.goBack(); await sleep(600);
  await p.tap('#fileView [data-afs=story]'); await sleep(700);
  ok(await p.evaluate(() => [...document.querySelectorAll('.afp .cd.lk')].every(e => e.textContent.trim() === '[ Classified ]')), 'a locked egg shows something besides [ Classified ]');
  for (let i = 0; i < 10; i++) { await p.tap('.afp .cd.lk >> nth=0'); await sleep(40); }
  ok(await p.evaluate(() => { const e = document.querySelector('.afp .cd.lk small'), a = achList().find(x => x.id === document.querySelector('.afp .cd.lk').dataset.ach); return e && a && e.textContent === a.h; }), 'ten taps gave no hint');
  await p.waitForFunction(() => !document.querySelector('.toast.show'), null, { timeout: 25000 });   // a pill may pass over it: that's what pills do
  ok(await p.evaluate(() => { const r = document.querySelector('.afp').getBoundingClientRect(), d = document.querySelector('.dock').getBoundingClientRect(), e = document.elementFromPoint(r.left + 30, r.bottom - 8); return !!e.closest('.afp'); }), 'something sits over the pop-up');
  await p.evaluate(() => closeFile()); await sleep(900); ok(await p.evaluate(() => !fileOpen && !document.querySelector('.afp, .afp-bd')), 'closing the Agent File left the pop-up');
  await p.evaluate(() => fileAt(['Whatever I want'])); await sleep(1200);
  ok(await p.evaluate(() => { const g = document.querySelector('.afp .cd.hf-glow'); return fileOpen && g && /Whatever I want/.test(g.textContent); }), 'a notification did not open the egg\'s sector on it');
  ok(!errs.length, 'page errors: ' + errs.slice(0, 2).join(' | '));
  await b.close(); console.log(fails.length ? 'FAIL\n' + fails.join('\n') : 'ok: Classified by sector'); process.exit(fails.length ? 1 : 0); })();
