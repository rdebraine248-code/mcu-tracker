/* a draft, not in the app: the warning light round the whole screen while the last incursion runs (owner, 29 December 2026: "Should there be an app wide warning alert light while the incursion
   happens? Its kind if a shock when the whole thing breaks apart. Or is it fun?"). It comes up from nothing as the worlds run out, breathes less than once a second, and goes out with the break */
{ const W0 = bwWords; let el = null;
  bwWords = (S, g, t, map, nm) => { W0(S, g, t, map, nm);
    if (!el && t < BW_BOOM) { el = document.createElement("div"); el.style.cssText = "position:fixed;inset:0;z-index:400;pointer-events:none;opacity:0;box-shadow:inset 0 0 34px 6px rgba(255,54,40,.95),inset 0 0 120px 26px rgba(214,14,26,.72),inset 0 0 300px 40px rgba(150,4,18,.55)"; document.body.appendChild(el); }
    if (!el) return;
    if (t < BW_BOOM) { const up = clamp01((t - 500) / (BW_BOOM - 1100)); el.style.opacity = (up * (.42 + .58 * (.5 - .5 * Math.cos((t - 500) / 1000 * 6.2832 * .86)))).toFixed(3); }
    else { const e = el; el = null; e.animate([{ opacity: 1 }, { opacity: .8, offset: .35 }, { opacity: 0 }], { duration: 1500, easing: "ease-out", fill: "forwards" }).finished.then(() => e.remove(), () => e.remove()); } }; }
