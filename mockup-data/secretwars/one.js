/* ---------- Secret Wars: the draft of what happens to the app once it's checked off (owner, 29 December 2026). The way it works is what's being tried; the look and the words wait for the film.
   Checked anywhere, a way through to Act III appears under Act II; nothing else changes until it's tapped. Unchecked, the way through goes, or, if you'd gone through, everything comes back.
   After it: Act III first; a saga you've finished stands on a shelf, one spine for each chapter; the other universes are gone, and one switch brings them back, everywhere at once.
   No tick is ever touched ---------- */
const SW_T = "Avengers: Secret Wars", swHas = () => Object.keys(state.checks).filter(k => state.checks[k] && k.endsWith("::" + SW_T)).length;
let swN = swHas();
const oneOn = () => !!state.one, mvGone = () => oneOn() && !state.mvBack, swDoor = () => !oneOn() && swHas() > 0;
{ const real = branched; branched = () => real() && !mvGone(); }
const swAlert = (h, l, go) => say(h, TVA, undefined, undefined, true, undefined, { label: l, go });

/* the moment it's checked or unchecked, in any list */
{ const real = persist; persist = function () { const n = swHas(), was = swN; swN = n; real();
    if (n > was) { if (!oneOn()) { swAlert("Multiverse Not Found", "One Timeline Remains", () => doorAt()); owSync(); } }
    else if (n < was) { if (oneOn() && !state.owKeep) { delete state.one; delete state.mvBack; delete state.sagaUp; real(); swAlert("Multiverse Detected", "All Timelines Restored", () => boxesAt("chapters", [DATA.chapters.find(c => !c.num).id])); owSync(); } else if (!n) owSync(); } }; }
// the page behind catches up: at once if it's in sight, or as the box over it closes
function owSync() { netMv(); if (atlOpen) renderAtlas(); if (openEntry) { revealChanged = true; return; } setTimeout(() => { const y = scrollY; if (state.mode === "timeline") { renderAll(); scrollTo(0, y); const r = document.querySelector(`.tl-row[data-tl="${SW_T}"]`); if (r) r.scrollIntoView({ block: "center" }); } else flip(() => renderAll()); }, 0); }
function doorAt() { haptic(10); closeAllOver(); if (state.mode !== "chapters") document.getElementById("btnChapters").click(); dockSync(); setTimeout(() => { const d = document.getElementById("owDoor"); if (!d) return; d.scrollIntoView({ block: "center", behavior: REDUCED ? "auto" : "smooth" }); setTimeout(() => { d.classList.remove("shake"); void d.offsetWidth; d.classList.add("shake"); }, 600); }, 200); }

/* ---------- the shelves ---------- */
const bgOf = s => String(s || "").split(";").filter(x => /^\s*(background[a-z-]*|border[a-z-]*|color)\s*:/.test(x)).join(";");
const SP_DECOR = /^(ch-2|ch-7|ch-the-spider-verse)$/;
function spine(e, kind) {
  const [n, t] = count(e), sealed = kind === "char" ? charHidden(e) : !state.unlocked[e.id], nm = sealed ? (kind === "char" && charNamed(e) ? boxName(e) : "Extras") : kind === "char" ? boxName(e) : e.title, cv = sealed && (kind === "char" ? (DATA.chapters.find(c => c.id === MV_CHAPTER[e.id]) || {}).cover : e.cover);
  const fg = cv ? cv.ink : e.fg || "currentColor", col = ((String(e.h2).match(/(?:^|;)\s*color:\s*([^;]+)/) || [])[1]) || fg;
  return `<div class="spine ${esc(e.cls || "")}" role="button" tabindex="0" data-sp="${esc(e.id)}" data-kind="${kind}" aria-label="${esc(nm)}" style="${esc(bgOf(cv ? cv.style : e.style))}"><h2 class="${nm.length > 18 ? "s" : ""}" style="${esc(e.h2)};color:${esc(cv ? fg : col)}">${esc(nm)}</h2><b style="color:${esc(fg)}">${n === t ? "&#10003;" : n + "/" + t}</b></div>`; }
const shelf = (L, kind, gone) => `<div class="shelf${gone ? " gone" : ""}">${L.map(e => spine(e, kind)).join("")}</div>`;
const WD = ["#9B6BD0", "#E0483E", "#4A8FE0", "#E8A33D", "#43B06A"];
const mvSwitch = () => `<button type="button" class="mvsw" role="switch" aria-checked="${!mvGone()}" data-mvsw="1"><span class="wd" aria-hidden="true">${WD.map((c, i) => `<u style="--c:${c};--i:${i}"></u>`).join("")}</span><span class="wt"><b>The Multiverse</b><small>${mvGone() ? "Gone since Secret Wars. Bring it back?" : "Back, as it was before Secret Wars"}</small></span><span class="kn" aria-hidden="true"></span></button>`;
const upSaga = k => !!(state.sagaUp || {})[k];

{ const real = renderView; renderView = function () { real(); if (state.mode === "chapters") owChapters(); else if (state.mode === "chars") owChars(); else owTimeline(); spFit(); }; }
// a long name steps down until it fits its spine
function spFit() { const R = document.createRange(); document.querySelectorAll(".spine h2").forEach(h => { R.selectNodeContents(h); for (let f = parseFloat(getComputedStyle(h).fontSize); f > 9 && R.getBoundingClientRect().height > h.clientHeight - 2; f -= .5) h.style.setProperty("font-size", f + "px", "important"); }); }
function owChapters() {
  const S = [...document.querySelectorAll("#view .saga")]; if (S.length < 3) return;
  if (swDoor()) S[1].insertAdjacentHTML("afterend", `<section class="saga" id="owAct"><h3>Act III</h3><div class="grid"><button type="button" class="door" id="owDoor"><span class="clabel">Act III</span><span class="ctap">Unlock</span></button></div></section>`);
  if (!oneOn()) return;
  const v = document.getElementById("view"), acts = [["The Infinity Saga", DATA.chapters.filter(c => c.num && c.num <= 6)], ["The Multiverse Saga", DATA.chapters.filter(c => c.num > 6)]];
  // what's next comes first, then what's finished, newest first. A saga with something left in it stays open
  const act3 = `<section class="saga" id="owAct"><h3>Act III</h3><div class="grid"><div class="nextch"><div class="cover csealed"><span class="clabel">Chapter 12</span><span class="ctap ccl">[ Classified ]</span></div></div></div></section>`;
  const one = i => { const [t, L] = acts[i], done = L.every(isDone); if (!done) { S[i].querySelector(".grid").insertAdjacentHTML("beforebegin", ""); return S[i].outerHTML; } const up = upSaga(i); return `<section class="saga" data-ow="${i}"><div class="shead${up ? " op" : ""}" role="button" tabindex="0" aria-expanded="${up}" data-owup="${i}"><h3>${t}</h3><span>${L.length} chapters<i></i></span></div>${up ? `<div class="grid">${L.map(c => tile(c, "chapter")).join("")}</div>` : shelf(L, "chapter")}</section>`; };
  const X = DATA.chapters.filter(c => !c.num), mv = `<section class="saga" data-ow="mv"><h3>The Marvel Multiverse</h3>${mvSwitch()}${mvGone() ? shelf(X, "chapter", 1) : `<div class="grid">${X.map(c => tile(c, "chapter")).join("")}</div>`}</section>`;
  v.innerHTML = act3 + one(1) + one(0) + mv; }
function owChars() { if (!oneOn()) return; const S = [...document.querySelectorAll("#view .saga")], s = S[S.length - 1], h = s && s.querySelector("h3"); if (!h) return; const L = DATA.chars.filter(c => MV_BOXES[c.id] && !(state.dusted || {})[c.id]); h.insertAdjacentHTML("afterend", mvSwitch()); if (mvGone()) s.querySelector(".grid").outerHTML = shelf(L, "char", 1); }
function owTimeline() { if (!oneOn()) return; const tl = document.querySelector("#view .tl"); if (!tl) return; const lg = tl.querySelector(".legend"); (lg || tl.querySelector(".tl-head")).insertAdjacentHTML(lg ? "beforebegin" : "afterend", mvSwitch());
  // everything before Secret Wars folds away once it's all been watched; the line starts from there
  const row = tl.querySelector(`.tl-row[data-tl="${SW_T}"]`), li = row && row.closest("li"); if (!li || !mvGone()) return; const L = [...li.parentElement.children], i = L.indexOf(li), old = L.slice(0, i); if (!old.length || old.some(x => { const r = x.querySelector(".tl-row"); return r && r.getAttribute("aria-pressed") !== "true"; })) return;
  const up = upSaga("tl"); if (!up) old.forEach(x => { x.hidden = true; x.style.display = "none"; });
  li.insertAdjacentHTML("beforebegin", `<li class="tl-fold oneold"><span class="tl-lanes" aria-hidden="true"><svg viewBox="0 0 100 100" preserveAspectRatio="none"><line x1="50" y1="${up ? 0 : 60}" x2="50" y2="100" stroke="#FFB347" stroke-width="3" vector-effect="non-scaling-stroke"/></svg></span><button type="button" class="tl-foldbtn" data-owtl="1">${up ? "Hide" : old.filter(x => x.querySelector(".tl-row")).length + " titles before Secret Wars"} <span aria-hidden="true">${up ? "&#9652;" : "&#9662;"}</span></button></li>`); }
{ const real = renderMeter; renderMeter = function () { real(); if (!oneOn() || state.mode === "timeline") return; if (!mvGone()) return; const list = state.mode === "chapters" ? DATA.chapters.filter(c => c.num) : DATA.chars.filter(c => !MV_BOXES[c.id]), n = list.filter(isDone).length, t = list.length, pct = Math.round(n / t * 100);
    document.getElementById("meterNum").innerHTML = `${n} <small>of ${t} ${state.mode === "chapters" ? "chapters" : "characters"} complete</small>`; const b = document.getElementById("meterBar"); b.style.width = pct + "%"; b.classList.toggle("inf", n === t); document.getElementById("meterPct").textContent = pct + "%"; }; }
{ const real = setStatus; setStatus = function (h) { real(mvGone() ? h.replace(/<br>The Multiverse Remains/, "").replace("Multiverse Completed", "Sacred Timeline Completed") : h); }; }
{ const real = upNext; upNext = function () { const u = real(); return u && mvGone() && u.e && !u.e.num ? null : u; }; }

// the headings the app brings up to date by their place on the page: its own three, wherever they stand now
{ const real = refreshChapterChrome; refreshChapterChrome = function () { if (oneOn()) return; const a = document.getElementById("owAct"); if (a) a.classList.remove("saga"); try { real(); } finally { if (a) a.classList.add("saga"); } }; }
{ const real = revealHeads; revealHeads = function () { if (!oneOn() && !document.getElementById("owAct")) real(); }; }

/* ---------- boxes to spines and back: whatever's on the page before and after moves from one to the other ---------- */
function flip(draw, ms = 620) {
  const key = e => e.dataset.id || e.dataset.sp, V = innerHeight, was = new Map([...document.querySelectorAll("#view .tile[data-id], #view .spine")].map(e => [key(e), [e.getBoundingClientRect(), e.className]]));
  draw(); if (REDUCED) return;
  const S = [...document.querySelectorAll("#view .saga")];
  [...document.querySelectorAll("#view .tile[data-id], #view .spine")].forEach((e, i) => { const o = was.get(key(e)), b = e.getBoundingClientRect(); if (!o || (o[1].includes("spine")) === e.classList.contains("spine")) return; const a = o[0]; if ((a.bottom < -200 || a.top > V + 200) && (b.bottom < -200 || b.top > V + 200)) return;
    const k = `translate(${a.left - b.left}px,${a.top - b.top}px) scale(${a.width / b.width},${a.height / b.height})`; e.style.transformOrigin = "0 0"; e.style.zIndex = 3; e.animate([{ transform: k, opacity: .35 }, { opacity: 1, offset: .5 }, { transform: "none", opacity: 1 }], { duration: ms, delay: (i % 6) * 34, easing: "cubic-bezier(.3,.75,.2,1)", fill: "backwards" }).onfinish = () => { e.style.transformOrigin = e.style.zIndex = ""; }; });
}
const keepAt = (sel, f) => { const a = document.querySelector(sel), y = a && a.getBoundingClientRect().top; f(); const b = document.querySelector(sel); if (b) scrollBy(0, b.getBoundingClientRect().top - y); };
function mvFlip() { haptic([14, 40, 22]); const bring = mvGone(); if (bring) state.mvBack = 1; else delete state.mvBack; persist(); netMv();
  if (atlOpen) { renderAtlas(); return; }
  if (state.mode === "timeline") { if (bring) { state.sagaUp = Object.assign({}, state.sagaUp); growNext = true; } const y = scrollY; renderAll(); scrollTo(0, Math.min(y, document.documentElement.scrollHeight)); return; }
  flip(() => keepAt("[data-mvsw]", () => renderAll())); }
document.addEventListener("click", ev => {
  const sw = ev.target.closest("[data-mvsw]"); if (sw) { ev.stopPropagation(); sw.setAttribute("aria-checked", mvGone()); setTimeout(mvFlip, REDUCED ? 0 : 260); return; }
  const up = ev.target.closest("[data-owup]"); if (up) { ev.stopPropagation(); const k = up.dataset.owup, U = state.sagaUp = state.sagaUp || {}; if (U[k]) delete U[k]; else U[k] = 1; haptic(8); persist(); flip(() => keepAt(`[data-owup="${k}"]`, () => renderView())); return; }
  const tf = ev.target.closest("[data-owtl]"); if (tf) { ev.stopPropagation(); const U = state.sagaUp = state.sagaUp || {}; if (U.tl) delete U.tl; else U.tl = 1; haptic(10); persist(); keepAt(`.tl-row[data-tl="${SW_T}"]`, () => renderView()); return; }
  const sp = ev.target.closest(".spine"); if (sp) { ev.stopPropagation(); spOpen(sp); return; }
  const dr = ev.target.closest("#owDoor"); if (dr) { ev.stopPropagation(); crossOver(); }
}, true);
document.addEventListener("keydown", ev => { if ((ev.key === "Enter" || ev.key === " ") && ev.target.closest && ev.target.closest(".spine, [data-owup]")) { ev.preventDefault(); ev.target.click(); } }, true);
// a spine opens its box, sealed ones the way they always do
function spOpen(sp) { const id = sp.dataset.sp, kind = sp.dataset.kind, e = (kind === "char" ? DATA.chars : DATA.chapters).find(x => x.id === id); haptic(HAPTIC.tap); if (kind === "char" ? charHidden(e) : !state.unlocked[id]) { if (kind === "char") (state.charOpen = state.charOpen || {})[id] = true; else state.unlocked[id] = true; persist(); renderView(); return; } if (kind === "char") { state.lastChar = id; (state.seen = state.seen || {})[id] = true; persist(); } openPanel(e, kind, sp); }
{ const real = closePanel; closePanel = function () { if (openEntry && !document.querySelector(`.tile[data-id="${CSS.escape(openEntry.id)}"]`)) openFrom = document.querySelector(`.spine[data-sp="${CSS.escape(openEntry.id)}"]`) || openFrom; const id = openEntry && openEntry.id; real(); setTimeout(() => { const s = id && document.querySelector(`.spine[data-sp="${CSS.escape(id)}"]`); if (s && oneOn()) { const y = scrollY; renderView(); scrollTo(0, y); } }, 480); }; }
{ const real = boxesAt; boxesAt = function (mode, ids) { if (oneOn()) { const X = ids.some(id => MV_BOXES[id] || (DATA.chapters.find(c => c.id === id) || { num: 1 }).num == null); if (X && mvGone()) { state.mvBack = 1; persist(); netMv(); } ids.forEach(id => { const c = DATA.chapters.find(z => z.id === id); if (c && c.num) (state.sagaUp = state.sagaUp || {})[c.num <= 6 ? 0 : 1] = 1; }); } real(mode, ids); }; }

/* ---------- the Atlas and the Network ---------- */
{ const real = renderAtlas; renderAtlas = function () { real(); if (!oneOn() || atlView !== "multi") return; const map = document.getElementById("atlMap"), res = document.querySelector("#atlView .atl-res"); if (!map) return; if (res) res.insertAdjacentHTML("afterbegin", mvSwitch()); if (!mvGone()) return; map.classList.add("mvgone"); if (res) [...res.children].forEach(c => { if (!c.matches(".mvsw")) c.style.opacity = ".45"; });
    const b = document.createElement("button"); b.type = "button"; b.className = "oneearth"; b.setAttribute("aria-label", "Earth"); b.innerHTML = "<span>Earth</span>"; b.addEventListener("click", ev => { ev.stopPropagation(); haptic(10); atlSwitch("earth"); }); map.appendChild(b); }; }
// people from the other universes leave the Network's page with them, the way the lost do in the Snap
function netMv() { try { netSync(); const w = document.getElementById("netFrame").contentWindow; if (mvGone() && w && w.netHome) w.netHome(); } catch (e) {} }
netSync = function () { const w = document.getElementById("netFrame").contentWindow; if (w && w.netSeen) w.netSeen(t => atlSeenT(t), u => { if (u === "mcu") return true; if (mvGone()) return false; const x = RF_UNI.find(x => x[0] === u); return !!x && rfUniName(x) !== "[ Classified ]"; }, netSat(), JSON.stringify(state.eps || {}) + (mvGone() ? "one" : ""), Object.keys(state.netKnown || {})); };
document.getElementById("netFrame").addEventListener("load", () => setTimeout(netMv, 60));

/* ---------- going through: the page pulls back until all of it is in sight, the other universes fall into one light, and what's left takes its place ---------- */
function crossOver() {
  const commit = () => { state.one = 1; delete state.mvBack; delete state.sagaUp; delete state.sagaShut; persist(); netMv(); renderAll(); };
  haptic([20, 60, 30]); if (REDUCED) { commit(); scrollTo(0, 0); return; }
  const lock = document.createElement("div"); lock.className = "fx-lock"; document.body.appendChild(lock);
  const W = innerWidth, H = innerHeight, ow = document.createElement("div"); ow.className = "ow"; ow.innerHTML = '<div class="wash"></div>'; const wash = ow.firstChild, door = document.getElementById("owDoor").getBoundingClientRect(), E = "cubic-bezier(.45,.05,.2,1)";
  const T = DATA.chapters.map(c => { const e = document.querySelector(`#view .tile[data-id="${c.id}"]`), b = e.getBoundingClientRect(), k = e.cloneNode(true); k.removeAttribute("data-id"); k.style.width = b.width + "px"; k.style.height = b.height + "px"; return { c, k, b }; });
  document.body.appendChild(ow); const orb = document.createElement("div"); orb.className = "orb"; orb.style.transform = `translate(${W / 2}px,${H * .47}px) scale(0)`;
  const cols = 2, rows = Math.ceil(T.length / cols), top = Math.max(20, netSat() + 16), gap = 9, cw = (W - 34 - gap) / 2, ch = Math.min((H - top - 24 - gap * (rows - 1)) / rows, 200);
  T.forEach((o, i) => { const s = Math.min(cw / o.b.width, ch / o.b.height), w = o.b.width * s, h = o.b.height * s, gx = W / 2 + (i % 2 ? gap / 2 : -gap / 2 - w), gy = top + Math.floor(i / 2) * (h + gap) + Math.max(0, (H - top - 24 - rows * (h + gap)) / 2); o.g = [gx, gy, s, w, h]; ow.appendChild(o.k); });
  ow.appendChild(orb); document.body.classList.add("owgo"); const at = (x, y, s) => `translate(${x}px,${y}px) scale(${s})`, A = 1050, M = 1250, HIT = [], cx = W / 2, cy = H * .47;
  T.forEach(o => { o.k.animate([{ transform: at(o.b.left, o.b.top, 1) }, { transform: at(o.g[0], o.g[1], o.g[2]) }], { duration: A, easing: E, fill: "both" }); });
  // the five that go: each shrinks to its own light and falls into the middle
  const X = T.filter(o => !o.c.num), N = T.filter(o => o.c.num); X.forEach((o, i) => { const t0 = M + i * 230, [x, y, s, w, h] = o.g, ex = cx - w * .04, ey = cy - h * .04; HIT.push(t0 + 640);
    setTimeout(() => { o.k.style.zIndex = 5; o.k.animate([{ transform: at(x, y, s), filter: "brightness(1)" }, { transform: at(x + (cx - x) * .12 - w * .03, y - 16, s * 1.06), filter: "brightness(1.5)", offset: .28 }, { transform: at(ex, ey, s * .08), filter: "brightness(5) saturate(.4)" }], { duration: 640, easing: "cubic-bezier(.55,0,.75,.4)", fill: "both" }).onfinish = () => { o.k.remove(); haptic(16 + i * 8);
      orb.animate([{ transform: `translate(${cx}px,${cy}px) scale(${.25 + i * .22})` }, { transform: `translate(${cx}px,${cy}px) scale(${.62 + i * .3})`, offset: .35 }, { transform: `translate(${cx}px,${cy}px) scale(${.47 + i * .22})` }], { duration: 330, fill: "both", easing: "ease-out" }); }; }, t0); });
  N.forEach(o => { const [x, y, s, w, h] = o.g; o.k.animate([{ filter: "brightness(1)" }, { filter: "brightness(.42)" }], { duration: 900, delay: M, fill: "both" }); o.k.animate([{ transform: at(x, y, s) }, { transform: at(x + (cx - x - w / 2) * .045, y + (cy - y - h / 2) * .06, s * .97) }], { duration: 1500, delay: M + 60, fill: "forwards", easing: "ease-in-out" }); });
  const WH = M + 5 * 230 + 700; wash.style.zIndex = 9; wash.animate([{ opacity: 0 }, { opacity: .94, offset: .30 }, { opacity: .94, offset: .42 }, { opacity: 0 }], { duration: 1350, delay: WH, fill: "both", easing: "ease-in-out" }); setTimeout(() => haptic([60, 30, 120]), WH + 200);
  setTimeout(() => {   // all white: the page behind is the new one
    commit(); scrollTo(0, 0); orb.remove(); document.body.classList.remove("owgo");
    const v = document.getElementById("view"), act = document.getElementById("owAct"), hd = act.querySelector("h3"), nx = act.querySelector(".nextch"), nb = nx.getBoundingClientRect();
    N.forEach((o, i) => { const sp = document.querySelector(`.spine[data-sp="${o.c.id}"]`), [x, y, s, w, h] = o.g; o.k.getAnimations().forEach(a => a.cancel()); if (!sp) { o.k.remove(); return; } const r = sp.getBoundingClientRect(), d = 560 + (N.length - i) * 55, from = `translate(${x - r.left}px,${y - r.top}px) scale(${w / r.width},${h / r.height})`; sp.style.transformOrigin = "0 0"; sp.style.zIndex = 4;
      o.k.animate([{ transform: at(x, y, s), opacity: 1 }, { opacity: 0, offset: .5 }, { transform: `translate(${r.left}px,${r.top}px) scale(${r.width / o.b.width},${r.height / o.b.height})`, opacity: 0 }], { duration: 760, delay: d, easing: E, fill: "both" }).onfinish = () => o.k.remove();
      sp.animate([{ transform: from, opacity: 0 }, { opacity: 1, offset: .5 }, { transform: "none", opacity: 1 }], { duration: 760, delay: d, easing: E, fill: "backwards" }).onfinish = () => { sp.style.transformOrigin = sp.style.zIndex = ""; haptic(7); }; });
    [...document.querySelectorAll("#view .shead, #view [data-ow='mv'] > h3, #view .mvsw, #view .shelf.gone")].forEach((e, i) => e.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 600, delay: 1500 + i * 90, fill: "backwards" }));
    nx.animate([{ clipPath: "inset(0 50% 0 50%)" }, { clipPath: "inset(0 0 0 0)" }], { duration: 900, delay: 700, easing: E, fill: "backwards" }); hd.animate([{ opacity: 0, letterSpacing: "9px" }, { opacity: 1, letterSpacing: "1px" }], { duration: 1100, delay: 800, easing: "ease-out", fill: "backwards" });
    setTimeout(() => { ow.remove(); lock.remove(); }, 2300);
  }, WH + 470);
}
if (oneOn()) { renderAll(); }
else if (swDoor() && state.mode === "chapters") renderAll();
