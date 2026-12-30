// the dock: the Panther's necklace. Six claws hang from one woven collar and curve in to the middle, small ones between them, a drop of vibranium at the heart; each big claw has its page's sign cut into it, and the one you're on is lit from inside. The claws are made by claw.py.
// owner, 30 December 2026: "Wakanda dock i feel like should be the necklace?", then of its signs and words "theyre kind of confusing", then of a dock without the hanging claws "No i liked the necklace designed although it needed a bit of refocus and improvement"
const WKDOCK = (() => {
  // i the ink cut into the metal, v the violet down in the cut: colours from the style sheet, gaps are real gaps. 48 x 48
  const P = (d, c = "i", x = "") => `<path d='${d}' class='${c}' fill-rule='evenodd'${x}/>`, C = (x, y, r, c = "i") => `<circle cx='${x}' cy='${y}' r='${r}' class='${c}'/>`;
  const ring = [0, 1, 2, 3, 4, 5].map(i => { const a = -Math.PI / 2 + i * Math.PI / 3; return [24 + 17.4 * Math.cos(a), 24 + 17.4 * Math.sin(a)].map(n => +n.toFixed(2)); }), flip = " transform='matrix(-1 0 0 1 48 0)'";
  const ICON = {
    // an acacia under the moon: where stories are told
    story: C(40.4, 8.4, 5.4, "v") + P("M4.8 15.8C5.8 8.6 13 4.6 20.6 5.8C27.6 4.4 34 8.4 35 15.2C27 17.6 12.6 18 4.8 15.8ZM.8 26.8C1.8 21.6 7 19.6 11.6 20.6C15.6 19.8 19 21.6 19.8 25.4C14.4 28 6 28.6 .8 26.8ZM28.4 24.8C29.4 20.6 33.8 19 38 20C42.6 19.2 46.6 21.8 47.2 26C41.8 28.2 33.6 27.8 28.4 24.8Z") + P("M20.8 46C21.8 39.6 21.4 36 19.6 33.2L10 27.6L12 24.4L20.4 29.4L19.4 17H23.6L25.4 28.6L36 22.6L37.8 25.8L27.4 32.6C26.6 36.6 27.4 41 29.6 46Z"),
    // a slab, stepped at its corners, written on
    log: P("M12 2.4H36V6.4H40.4V41.6H36V45.6H12V41.6H7.6V6.4H12ZM13.6 21.4V25H34.4V21.4ZM13.6 28.8V32.4H34.4V28.8ZM13.6 36.2V39.8H26.4V36.2ZM12.4 17.4H23L17.7 8.4ZM25 17.4H35.6L30.3 8.4Z"),
    // the sand table: the land standing up out of it
    atlas: P("M27.4 2.8L42.4 32C37 35 30.6 36.2 24 36.2S11 35 5.6 32L15.4 15.4L19.4 21.4ZM27.8 11.4L22.4 24.2L25.4 28.2L28.6 22.6L32.2 25.4Z") + P("M2.4 33.4C4.6 37.6 13.4 40.6 24 40.6S43.4 37.6 45.6 33.4V37.4C45.6 42.4 36 46.2 24 46.2S2.4 42.4 2.4 37.4Z", "v"),
    // everyone round one fire
    net: `<path d='M${ring.map(a => a.join(" ")).join("L")}Z${ring.map(([x, y]) => `M${(24 + (x - 24) * .66).toFixed(2)} ${(24 + (y - 24) * .66).toFixed(2)}L${x} ${y}`).join("")}' class='s'/>` + ring.map(([x, y]) => C(x, y, 6.2)).join("") + C(24, 24, 7.6, "v"),
    // a bead off the bracelet, and the call coming up out of it
    comms: P("M24 20.8A12.6 12.6 0 1 1 24 46A12.6 12.6 0 1 1 24 20.8ZM24 25.4L17.6 33.4L24 41.4L30.4 33.4Z") + C(4.8, 37.4, 4.6) + C(43.2, 37.4, 4.6) + `<path d='M12 15.4A17.4 17.4 0 0 1 36 15.4' class='a'/><path d='M5.4 7.4A27.6 27.6 0 0 1 42.6 7.4' class='a'/>`,
    // the Panther
    file: (() => { const H = "M24.3 9.6C20.8 9.2 17.6 9.8 15 11.4L7.6 2C4.8 7.8 4.2 13.4 5.4 18.6C4.8 24.6 6.2 30 9.6 34.4C12.4 40 17.4 44.6 24.3 47V38.4L19.6 35.6L21.6 33.4L24.3 34.6ZM8.6 20.4L22 27.4C19.4 31.8 10.4 30.4 8.6 20.4Z", E = "M11.6 24.4L20 28.6C17.8 30 13.6 28.8 11.6 24.4Z"; return P(H) + P(H, "i", flip) + P(E, "v") + P(E, "v", flip); })() };
  const NAMES = { story: "Stories", log: "Journal", atlas: "Sand Map", net: "Tribes", comms: "Kimoyo", file: "Warrior" };
  // the collar, 432 across: a woven band between two silver edges, hanging a little in the middle
  const COLLAR = () => { const y = (x, d) => 4.6 + d + 10 * (1 - ((x - 216) / 216) ** 2), run = (d, st = 12) => { let o = ""; for (let x = -12; x <= 444; x += st) o += `${o ? "L" : "M"}${x} ${y(x, d).toFixed(2)}`; return o; }, zig = (a, b) => { let o = ""; for (let x = -12, k = 0; x <= 444; x += 4, k++) o += `${o ? "L" : "M"}${x} ${y(x, k % 2 ? a : b).toFixed(2)}`; return o; };
    const L = (d, c, w, e = "") => `<path d='${d}' fill='none' stroke='${c}' stroke-width='${w}'${e}/>`; return `<defs><linearGradient id='c'><stop offset='0' stop-color='#8F88A6'/><stop offset='.22' stop-color='#E9E6F2'/><stop offset='.5' stop-color='#FFFFFF'/><stop offset='.78' stop-color='#E9E6F2'/><stop offset='1' stop-color='#8F88A6'/></linearGradient></defs>` + L(run(1.4), "#000", 11.6, " opacity='.45'") + L(run(0), "#0A070F", 10.4) + L(run(0), "url(#c)", 9) + L(run(.5), "#6B647F", 7.6) + L(run(0), "#130D1C", 6.5) + L(zig(-2.1, 2.1), "#A766DB", 1.15, " stroke-linejoin='round'"); };
  // the drop at the heart of it, and the stud each claw hangs by
  const DROP = `<path d='M7 1L12.4 9L7 21L1.6 9Z' fill='#7A3DB8'/><path d='M7 1L12.4 9L7 11Z' fill='#C48CF7'/><path d='M7 11L12.4 9L7 21Z' fill='#4C1D7C'/><path d='M7 1L1.6 9L7 11Z' fill='#EBD6FF'/><path d='M7 1L12.4 9L7 21L1.6 9Z' fill='none' stroke='#F1EEF8' stroke-width='.9' stroke-linejoin='round'/>`;
  return { NAMES, ICON, COLLAR, DROP, key: (k, n) => `<span class="wkk"><i class="wkn"></i><span class="wkb"><svg class="wkic" viewBox="0 0 48 48" aria-hidden="true">${ICON[k]}</svg></span><span class="kl">${n}</span></span>` };
})();
if (typeof module !== "undefined") module.exports = WKDOCK;
