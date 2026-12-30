// The third watch order's own name in each theme, and how it looks there (owner, 30 December 2026: "if we're doing tva then we need to cut tva stuff from the main one and redo the sacred timeline part of shield ... Amd have sacred timelike bw the tva version?").
// S.H.I.E.L.D. files it as History, on the datapad's own blue; Mystic Arts keeps it as the Study of Time; only the TVA calls it the Sacred Timeline, in amber. "Sacred Timeline" stays the name of the universe itself, everywhere, in all of them.
const STORY = (() => {
  const root = document.documentElement, N = { shield: ["History", "Story Order", "Follow the blue line."], mystic: ["Study of Time", "Story Order", "Follow the gold line."], tva: ["Sacred Timeline", "Sacred Timeline", "Follow the amber line."], hydra: ["Sequence", "Story Order", "Follow the red line."], wakanda: ["Ancestral Line", "Story Order", "Follow the violet line."], ff: ["Flight Plan", "Story Order", "Follow the blue line."] }, on = () => ["tva", "mystic", "hydra", "wakanda", "ff"].find(k => root.classList.contains(k)) || "shield", me = () => N[on()];
  const set = (el, v) => { if (el && el.textContent !== v) el.textContent = v; };
  function names() { const [page, sw] = me(); set(document.getElementById("btnTimeline"), page); if (state.mode === "timeline") set(document.getElementById("modeSub"), page); set(document.querySelector('.tl-switch [data-tlmode="universe"]'), sw); }
  const r0 = window.renderAll; window.renderAll = function () { if (on() === "shield") LANES.main.c = "#5FD0FF"; const r = r0.apply(this, arguments); names(); return r; };
  const t0 = window.renderTimeline; window.renderTimeline = function () { const r = t0.apply(this, arguments); names(); return r; };
  const o0 = window.orderPick; window.orderPick = function () { const r = o0.apply(this, arguments), b = document.querySelector('#ordPick [data-op="timeline"]'); if (b) { set(b.querySelector("b"), me()[0]); if (on() === "shield") b.style.setProperty("--opc", "#5FD0FF"); } return r; };
  const a0 = window.achList; window.achList = function () { const A = a0.apply(this, arguments), q = A.find(z => z.id === "sacred"); if (q) q.h = me()[2]; return A; };
  // the one alert about it, as each of them would put it; and only the TVA's own come in the TVA's colors with its name on them
  const SAYS = { shield: "Timeline Anomaly Detected", mystic: "The Multiverse Has Opened", hydra: "History Has Been Changed", wakanda: "The Sky Has Opened", ff: "Parallel Earths Detected" }, p0 = window.pillSet;
  window.pillSet = function (el, msg, e, cover, foot, o, fresh) { const k = on(); if (e !== TVA || k === "tva") return p0.apply(this, arguments); return p0.call(this, el, msg === "Nexus Event Detected" ? SAYS[k] : msg, null, cover, foot, { ...o, full: 1, hd: "System · Alert" }, fresh); };
  return { names, on };
})();
