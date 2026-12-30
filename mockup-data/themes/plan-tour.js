// one take through a theme, the whole screen, from its opening on: PLANF=plan-tour.js node film-plan.js HTML OUTDIR FROM TO (works for any theme)
[[0, 'eval', `atlReadInit(); state.atlMap = {}; ATLAS.earth.forEach((p, i) => { const k = atlRKey('earth', null, p); if (i % 9 !== 2 || !atlLit(p)) state.atlMap[k] = atlEvN(p); });
  state.pathT = state.pathT || {}; DATA.map.cols.forEach(c => { if (atlSeenT(c.t)) state.pathT[c.t] = 1; }); { const L = DATA.map.cols.filter(c => atlSeenT(c.t)), k = L.findIndex(c => c.t === 'The Avengers'); L.slice(k).forEach(c => { delete state.pathT[c.t]; }); } showBoot(); 1`],
 [4300, 'scroll', 620, 1500], [6100, 'scroll', 0, 1000],
 [7400, 'eval', "say('The Raft', null, 'Agent File', undefined, true, undefined, { label: 'Archive Opened' })"],
 [11400, 'tap', `document.querySelectorAll('.tile')[0]`], [13600, 'tap', q('#panel .pclose')],
 [14800, 'tap', q('#btnTimeline')], [16000, 'tap', q('.tl-foldbtn')], [17300, 'scroll', 1500, 2400], [20000, 'scroll', 0, 900],
 [21200, 'tap', q('#btnChars')],
 [23000, 'tap', dk('log')], [23900, 'tap', q('[data-slc]')], [31200, 'tap', q('[data-logt="paths"]')],
 [36400, 'tap', dk('atlas')],
 [41200, 'tap', dk('net')], [44200, 'eval', "document.getElementById('netFrame').contentWindow.eval(`(() => { const L = N.filter(p => p.vis).sort((a, b) => b.d - a.d), q0 = L[0]; cam.x = q0.hx; cam.y = q0.hy; setZoom(1.15); const pk = L.filter(p => Math.hypot(p.hx - q0.hx, p.hy - q0.hy) < 330).filter((p, i) => i % 4 === 0).slice(0, 7); pk.forEach(p => { KNOWN.delete(p.id); p.inAt = 0; }); reveal(); })()`)"],
 [49600, 'tap', dk('comms')], [51000, 'tap', q('[data-cmt="msg"]')],
 [52800, 'tap', dk('file')], [54200, 'scroll', 520, 1300, 0, H]]
