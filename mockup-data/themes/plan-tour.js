// one take through a theme, the whole screen, from its opening on: PLANF=plan-tour.js node film-plan.js HTML OUTDIR FROM TO (works for any theme)
[[0, 'eval', `atlReadInit(); state.atlMap = {}; ATLAS.earth.forEach((p, i) => { const k = atlRKey('earth', null, p); if (i % 9 !== 2 || !atlLit(p)) state.atlMap[k] = atlEvN(p); });
  state.pathT = state.pathT || {}; DATA.map.cols.forEach(c => { if (atlSeenT(c.t)) state.pathT[c.t] = 1; }); { const L = DATA.map.cols.filter(c => atlSeenT(c.t)), k = L.findIndex(c => c.t === 'The Avengers'); L.slice(k).forEach(c => { delete state.pathT[c.t]; }); } showBoot(); 1`],
 [4300, 'scroll', 620, 1500], [6100, 'scroll', 0, 1000],
 [7400, 'eval', "say('The Raft', null, 'Agent File', undefined, true, undefined, { label: 'Archive Opened' })"],
 [11400, 'tap', `document.querySelectorAll('.tile')[0]`], [13600, 'tap', q('#panel .pclose')],
 [14800, 'tap', q('#btnTimeline')], [16100, 'scroll', 620, 1300], [17600, 'scroll', 0, 700],
 [18600, 'tap', q('#btnChars')],
 [20400, 'tap', dk('log')], [21300, 'tap', q('[data-slc]')], [28600, 'tap', q('[data-logt="paths"]')],
 [33800, 'tap', dk('atlas')],
 [38600, 'tap', dk('net')], [41600, 'eval', "document.getElementById('netFrame').contentWindow.eval(`(() => { const L = N.filter(p => p.vis).sort((a, b) => b.d - a.d), q0 = L[0]; cam.x = q0.hx; cam.y = q0.hy; setZoom(1.15); const pk = L.filter(p => Math.hypot(p.hx - q0.hx, p.hy - q0.hy) < 330).filter((p, i) => i % 4 === 0).slice(0, 7); pk.forEach(p => { KNOWN.delete(p.id); p.inAt = 0; }); reveal(); })()`)"],
 [47000, 'tap', dk('comms')], [48400, 'tap', q('[data-cmt="msg"]')],
 [50200, 'tap', dk('file')], [51600, 'scroll', 520, 1300, 0, H]]
