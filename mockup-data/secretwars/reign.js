/* ---------- Battleworld takes the app (owner, 29 December 2026: "an app-wide egg that erases everything into Battleworld"). The egg starts where it always has: a world dropped on another in the Atlas,
   and the count running down to the last two. But when they go, the app goes with them: the page breaks right through, the blocks turn over in the air, and they slam together into the new world.
   The page it leaves is the planet itself (globe.js), until you take hold of a region and pull it out. Every tick still counts. No face on it, no mask (owner: "don't like the doom design or mask or that it's there") ---------- */
/* ---------- everything it was made of goes back where it came from: the making, run the other way ---------- */
function reignEnd(pull) {
  const swap = () => { delete state.reign; persist(); renderAll(); scrollTo(0, 0); }; if (REDUCED || !pull) { if (bwP) { bwP.free(); bwP = bwMk = null; } bwG.held = null; bwG.over = false; swap(); return; }
  const mk = bwMk, P = bwP, W = innerWidth, H = innerHeight, at0 = bwAt(), turn = bwG.turn, lean0 = bwG.lean, lock = document.createElement("div"), sc = document.createElement("div"); lock.className = "fx-lock"; sc.className = "bwscene"; sc.innerHTML = '<div class="night"></div>'; const night = sc.firstChild; P.cv.className = ""; sc.appendChild(P.cv); document.body.append(sc, lock); let swapped = 0, thud = 0; haptic([90, 30, 160]);
  const T0 = mk.LAST + 420, D = 3000, HOLD = 300; bwP = bwMk = null; bwG.held = null;
  fxRun(HOLD + D + 60, t => { const u = clamp01((t - HOLD) / D), e = u < .5 ? 1.55 * u - .55 * u * u * 1.0 : 1 - (1 - u) * (1 - u) * 1.55 - 0, m = clamp01(e), T = T0 * (1 - (m * m * (3 - 2 * m) * .45 + m * .55)), g = easeIO(clamp01((t - 80) / 900)), at = [lerp(at0[0], mk.C0[0], g), lerp(at0[1], mk.C0[1], g)], R = lerp(at0[2], mk.R, g); night.style.opacity = clamp01(t / 240);
    const burst = t < HOLD ? Math.pow(t / HOLD, .6) : 1; pull.k = 1 + burst * 1.6 * (1 - u); pull.z = 34 + burst * 260; const go = 1 + burst * .7;
    mk.frame(t < HOLD ? T0 + 1400 : T, at, R, { turn: turn - (1 - T / T0) * .5, lean: lerp(lean0, mk.LEAN, g), sun: v3.n(BW_DAY.map((x, j) => lerp(x, BW_SUN[j], g))), flat: .9 * (1 - g), pull: { ...pull, x: pull.x * go, y: pull.y * go }, green: 1.9 * (1 - clamp01((t - 200) / 1000)), jn: .8 });
    if (!swapped && t > 250) { swapped = 1; swap(); sheetOf = document.body; sc.style.display = lock.style.display = "none"; try { mk.ch.pic(pageSheet(W, H, Math.min(2, devicePixelRatio || 1), false)); } finally { sheetOf = null; sc.style.display = lock.style.display = ""; } }
    if (!thud && T < 330) { thud = 1; haptic([40, 30, 90]); } }, () => { sc.remove(); lock.remove(); bwG.over = false; bwG.z = 1; bwG.lean = BW_LEAN; bwG.turn = 0; bwG.drift = 1; mk.free(); P.free(); if (!swapped) swap(); swAlert("Multiverse Detected", "All Timelines Restored", () => scrollTo({ top: 0, behavior: "smooth" })); });
}

/* ---------- the taking: from the blast on ---------- */
{ const real = bwSetup; bwSetup = function (...a) { const S = real(...a); if (!REDUCED) S.T = BW_BOOM + 640; return S; }; }
{ const real = bwFront; bwFront = function (S, g, t, dt, map) { if (t < BW_BOOM) return real(S, g, t, dt, map); if (!S.gone) { S.gone = 1; const m = map.getBoundingClientRect(); reignRise([m.left + (S.a.sx + S.b.sx) / 2, m.top + (S.a.sy + S.b.sy) / 2]); } S.GATHER = 1e9; real(S, g, t, dt, map); }; }
{ const real = atlBattleworld; atlBattleworld = function (...a) { if (reignOn()) return; real(...a); if (!REDUCED && atlFxOn) { setTimeout(() => { if (!bwP) bwP = bwPlanet(innerWidth, innerHeight, Math.min(1.25, devicePixelRatio || 1)); }, 500); [900, 1500, 1900, 2400].forEach((ms, i) => setTimeout(() => { const P = bwP; if (!P || P.gone) return; [() => P.edge, () => P.wedD || (P.wedD = bwWedges(P.edge)), () => bwMk || (bwMk = null), () => 0][i](); }, ms)); }   /* got ready, a step at a time, while the count runs down */ if (REDUCED) { state.reign = 1; persist(); atlasShut(); state.mode = "chapters"; renderAll(); } }; }
function atlasShut() { try { closeAllOver(); } catch (e) {} try { if (atlOpen) closeAtlas(true); } catch (e) {} dockSync(); }
let bwLand = 1e9;
function reignRise([hx, hy]) {
  bwLand = 1e9;
  const W = innerWidth, H = innerHeight, dp = Math.min(2, devicePixelRatio || 1), lock = document.createElement("div"); lock.className = "fx-lock"; document.body.appendChild(lock); sheetOf = document.body; let pic; try { pic = pageSheet(W, H, dp, false); } finally { sheetOf = null; }
  const P = bwP || bwPlanet(W, H, dp); if (!P) { lock.remove(); state.reign = 1; persist(); atlasShut(); state.mode = "chapters"; renderAll(); return; } bwP = P; P.cv.className = ""; P.cv.style.cssText = ""; P.cv.width = Math.round(W * dp); P.cv.height = Math.round(H * dp);
  const sc = document.createElement("div"); sc.className = "bwscene"; sc.innerHTML = '<div class="night" style="opacity:1"></div>'; sc.append(P.cv); const night = sc.firstChild, mk = bwMaking(P, pic, W, H, hx, hy), SET = mk.LAST + 1150, END = SET + 1300, E = easeIO; let HA = [...mk.C0, mk.R], page = 0, slow = 0, seen = 0, hit = 0;
  mk.frame(0, mk.C0, mk.R); document.body.appendChild(sc); haptic([110, 40, 70]);
  fxRun(END, (t, dt) => {
    if (t > 300 && t < SET) { seen++; slow += dt; if (seen === 14) { if (slow / seen > .030 && P.cv.width > W * .9) { P.cv.width = Math.round(P.cv.width * .72); P.cv.height = Math.round(P.cv.height * .72); } seen = slow = 0; } }
    const up = E(clamp01((t - SET) / 950)), at = [lerp(mk.C0[0], HA[0], up), lerp(mk.C0[1], HA[1], up)], R = lerp(mk.R, HA[2], up), ball = clamp01((t - mk.LAST - 350) / 650), cool = E(clamp01((t - mk.LAST - 200) / 1500));
    if (ball < 1) mk.frame(t, at, R, { flat: E(clamp01((t - mk.LAST + 500) / 900)), air: 0 }); if (ball > 0) P.draw({ W, H, at: [...at, R], turn: mk.spin(t), lean: mk.LEAN, sun: v3.n(BW_SUN.map((x, j) => lerp(x, BW_DAY[j], up))), lines: page ? clamp01((t - bwLand) / 700) : 0, over: ball < 1, alpha: ball, heat: .55 * (1 - cool), green: cool, air: E(clamp01((t - mk.LAST - 250) / 1100)), lights: cool, t: t / 1000 }); bwG.turn = mk.spin(t);
    while (hit < mk.hits.length && t > mk.hits[hit]) { haptic(12 + 30 * Math.pow(hit / mk.hits.length, 2) | 0); hit++; if (hit === mk.hits.length) haptic([90, 40, 180]); }
    if (t > SET - 260 && !page) { page = 1; state.reign = 1; atlasShut(); state.mode = "chapters"; persist(); bwG.over = true; bwG.z = 1; bwG.lean = BW_LEAN; bwG.p = []; bwG.born = 1e15; const put = bwPut; bwPut = () => {}; renderAll(); bwPut = put; scrollTo(0, 0); bwTop(); HA = bwAt(1); bwG.stage.style.visibility = "hidden"; }
    if (t > SET + 60 && page === 1) { page = 2; bwLand = t; reignLand(night); }
  }, () => { mk.free(); if (page < 1) { state.reign = 1; persist(); renderAll(); } bwP = P; bwG.over = false; bwG.stage.style.visibility = ""; bwG.drift = 1; bwPut(); bwRun(); sc.remove(); lock.remove(); });
}
// the last step: the scene lets go of the page, while each country rises to its place
// the last step: the scene lets go of the page, the outlines run round every region, and the names come up from the middle out
function reignLand(night) {
  const s = bwG.stage; s.style.visibility = ""; s.classList.add("up"); setTimeout(() => s.classList.remove("up"), 2600); bwG.born = performance.now(); night.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 420, fill: "both" });
  [document.getElementById("mainTitle"), document.querySelector(".meter"), document.querySelector(".modes")].forEach((x, i) => x && x.animate([{ opacity: 0, transform: "translateY(16px)" }, { opacity: 1, transform: "none" }], { duration: 520, delay: 260 + i * 90, easing: "ease-out", fill: "backwards" }));
}

/* ---------- the Atlas, while it's his: one world ---------- */
{ const real = renderAtlas; renderAtlas = function () { real(); if (!reignOn() || atlView !== "multi" || atlFxOn) return; const map = document.getElementById("atlMap"); if (!map) return; map.classList.add("bwonly"); const b = document.createElement("button"); b.type = "button"; b.className = "bwpin"; b.setAttribute("aria-label", "Battleworld"); const c = document.createElement("canvas"); c.width = c.height = 460; if (bwP) { const o = [bwP.cv.width, bwP.cv.height]; bwP.cv.width = bwP.cv.height = 460; bwP.draw({ W: 230, H: 230, at: [115, 115, 92], turn: bwG.turn, sun: BW_DAY }); c.getContext("2d").drawImage(bwP.cv, 0, 0); bwP.cv.width = o[0]; bwP.cv.height = o[1]; bwG.dirty = 1; } b.append(c); b.insertAdjacentHTML("beforeend", "<span>Battleworld</span>"); b.addEventListener("click", ev => { ev.stopPropagation(); haptic(10); atlSelect(map, "battleworld"); }); map.appendChild(b); }; }
if (reignOn()) renderAll();
