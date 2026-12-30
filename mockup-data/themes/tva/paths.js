// Paths on the TVA's timeline monitor: the app's own lines, thin and lit, each still in its own color but seen through the amber glass. What's new since last time is played back:
// a dashed rule runs along the map with the year on it, and every line grows behind it with a hot point at its end, the way a timeline grows on their screens.
TPAD.parts.push(() => { const NS = "http://www.w3.org/2000/svg", el = (n, a) => { const e = document.createElementNS(NS, n); for (const k in a) e.setAttribute(k, a[k]); return e; };
  // each line's color, left where the theme's own styles can reach it (nothing changes for the other themes)
  const b0 = window.buildMap; window.buildMap = function () { const r = b0.apply(this, arguments); document.querySelectorAll("#mapG .lane, #mapG .rname").forEach(e => e.style.setProperty("--c", (MAP.rows[+e.dataset.r] || {}).c || "#FFB24E")); return r; };
  // the rule runs along with the year on it and every line chases it, each with a short bright end of its own (owner, 30 December 2026: "Paths in tva bug a bit when drawn": where a line drops, the whole drop used to light up at once)
  GROW(() => TPAD.off(), { tail: 13, make: GROW.sweep(h => `<path d="M0 38V${h}"/><rect x="-25" y="11" width="50" height="24"/>`) }); });
