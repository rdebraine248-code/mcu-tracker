// Mystic, worn by the app as it stands. First the ink: every color in the app's own styles is read and written again for vellum (or for the
// black pages, in gold), so whatever a page is made of, nothing on it is left speaking datapad. What has a design of its own is in skin.css.
const MYINK = (() => {
  const num = s => { s = s.trim(); let m;
    if (m = /^#([0-9a-f]{3,8})$/i.exec(s)) { let h = m[1]; if (h.length < 6) h = [...h].map(c => c + c).join(""); return [0, 2, 4].map(i => parseInt(h.substr(i, 2), 16)).concat(h.length > 6 ? parseInt(h.substr(6, 2), 16) / 255 : 1); }
    if (m = /^rgba?\(([^)]+)\)$/i.exec(s)) { const p = m[1].split(/[\s,\/]+/).filter(Boolean).map((x, i) => /%$/.test(x) ? parseFloat(x) / 100 * (i < 3 ? 255 : 1) : parseFloat(x)); if (p.length < 3 || p.some(isNaN)) return null; return p.length > 3 ? p : [...p, 1]; }
    return s === "white" ? [255, 255, 255, 1] : s === "black" ? [0, 0, 0, 1] : null; };
  const hsl = ([r, g, b]) => { r /= 255; g /= 255; b /= 255; const x = Math.max(r, g, b), n = Math.min(r, g, b), d = x - n, l = (x + n) / 2; return [d ? (x === r ? ((g - b) / d + 6) % 6 : x === g ? (b - r) / d + 2 : (r - g) / d + 4) * 60 : 0, d ? d / (1 - Math.abs(2 * l - 1) || 1) : 0, l, d]; };
  const css = (h, s, l, a = 1) => `hsla(${h.toFixed(0)},${(s * 100).toFixed(0)}%,${(l * 100).toFixed(0)}%,${+a.toFixed(3)})`, blue = h => h > 184 && h < 262;
  // day: ink on vellum
  const day = { text(c) { const [h, s, l, d] = hsl(c); if (l < .16) return css(43, .62, .86, c[3]); if (d < .2 || blue(h) && d < .62) return l > .78 ? css(21, .5, .1, c[3]) : l > .5 ? css(26, .44, .23, Math.max(.85, c[3])) : css(28, .36, .33, Math.max(.8, c[3]));
        if (blue(h)) return css(214, .5, .27, c[3]); return css(h > 30 && h < 62 ? 30 : h, Math.min(.72, s), h > 30 && h < 62 ? .29 : .3, c[3]); },
    fill(c) { const [h, s, l, d] = hsl(c); if (l > .72 && c[3] > .6) return css(20, .5, .11, c[3]); if (d < .28 || blue(h) && l < .5) return l < .3 ? css(42, .6, .8, c[3] * .3) : css(26, .5, .24, c[3] * .5); if (blue(h)) return css(18, .82, .47, c[3]); return css(h, Math.min(.7, s), Math.min(.4, l), c[3]); },
    line(c) { const [h, s, l, d] = hsl(c); if (d < .2 || blue(h) && l < .45) return css(26, .5, .2, c[3] * (l > .7 ? .9 : .38)); if (blue(h)) return css(26, .5, .2, .7 * c[3]); return css(h, Math.min(.65, s), .32, c[3]); } };
  // night: gold on a black page
  const night = { text(c) { const [h, s, l, d] = hsl(c); return blue(h) || d < .16 ? css(41, l > .85 ? .6 : .46, Math.max(.2, l * .94), c[3]) : css(h, s * .85, l, c[3]); }, fill(c) { const [h, s, l, d] = hsl(c); return l < .22 && (blue(h) || d < .1) ? css(24, .46, l * .8, c[3] * .8) : blue(h) || d < .16 ? css(41, .52, l * .92, c[3]) : css(h, s * .8, l, c[3]); }, line(c) { const [h, s, l, d] = hsl(c); return blue(h) || d < .16 ? css(40, .5, Math.max(.3, l * .9), c[3] * .8) : css(h, s * .8, l, c[3]); } };
  const COL = /#[0-9a-f]{3,8}\b|rgba?\([^()]*\)/gi, sub = (v, f) => v.replace(COL, x => { const c = num(x); return c ? f(c) : x; });
  // the hands it's written in: one for names, one for everything said, small capitals for labels
  const HAND = "Almendra, 'IM Fell DW Pica', serif", FSC = "'IM Fell English SC', 'IM Fell DW Pica', serif", face = v => /Share Tech|Courier|mono/i.test(v) ? [FSC, 1.24, 0] : /Anton|Impact/i.test(v) ? [HAND, 1.04, 1] : /IBM Plex|Arial Narrow|Helvetica/i.test(v) ? [HAND, 1.07, 2] : null;
  const px = (v, k) => v.replace(/([\d.]+)px/g, (m, n) => +(n * k).toFixed(1) + "px");
  // a datapad still (HYDRA's): its lettering, its capitals and spacing, its rules and glows stay where they are, and every color in them is the theme's
  const SH = ["background", "border", "border-top", "border-right", "border-bottom", "border-left", "outline"], has = v => /#[0-9a-f]{3,8}\b|rgba?\(|\b(?:white|black)\b/i.test(v), COLN = /#[0-9a-f]{3,8}\b|rgba?\([^()]*\)|\bwhite\b|\bblack\b/gi;
  function pad(st, M) { const o = [], f = k => /^(color|-webkit-text-fill-color|caret-color|text-decoration-color|-webkit-text-stroke-color)$/.test(k) ? M.text : /border|outline|stroke|column-rule/.test(k) ? M.line : /shadow/.test(k) ? M.glow || M.line : M.fill, one = (k, v, i) => { const w = v.replace(COLN, x => { const c = num(x); return c ? f(k)(c) : x; }); if (w !== v) o.push(k + ":" + w + (i ? " !important" : "")); };
    SH.forEach(k => { const v = st.getPropertyValue(k); if (/var\(/.test(v) && has(v)) one(k, v, st.getPropertyPriority(k)); }); for (const k of st) { const v = st.getPropertyValue(k); if (/radius$/.test(k)) { if (M.round) continue; if (/^[\d.]+px/.test(v) && parseFloat(v)) o.push(k + ":0" + (st.getPropertyPriority(k) ? " !important" : "")); continue; } if (v && has(v) && !/^url/.test(v)) one(k, v, st.getPropertyPriority(k)); }
    // a pad with a type of its own: M.face(family) -> [family, how much bigger, weight]
    const ff = M.face && st.getPropertyValue("font-family"), F = ff && M.face(ff); if (F) { const i = k => st.getPropertyPriority(k) ? " !important" : "", z = st.getPropertyValue("font-size"); o.push("font-family:" + F[0] + i("font-family")); if (F[2]) o.push("font-weight:" + F[2] + i("font-weight")); if (/px/.test(z)) o.push("font-size:" + px(z, F[1]) + i("font-size")); } return o.join(";"); }
  function rule(st, M) { const o = {}, put = (k, v) => { o[k] = v; }, imp = k => st.getPropertyPriority(k) ? " !important" : "", g = k => st.getPropertyValue(k); let k = 1;
    const ff = g("font-family"), F = ff && (M.face || face)(ff); if (F) { put("font-family", F[0] + imp("font-family")); k = F[1]; if (F[2] === 1) put("font-weight", "700"); if (g("letter-spacing")) put("letter-spacing", F[2] === 0 ? ".5px" : "0"); } const fs = g("font-size"); if (fs && F && /px/.test(fs)) put("font-size", px(fs, k) + imp("font-size"));
    if (g("text-transform") === "uppercase") put("text-transform", "none"); if (!F && /px/.test(g("letter-spacing")) && parseFloat(g("letter-spacing")) > .8) put("letter-spacing", ".4px");
    const c = g("color"); if (c && num(c)) put("color", M.text(num(c)) + imp("color"));
    const bi = g("background-image"), bc = g("background-color"); if (bi && /gradient/.test(bi)) put("background-image", /repeating|radial/.test(bi) ? "none" : sub(bi, M.fill)); if (bc && num(bc)) put("background-color", M.fill(num(bc)) + imp("background-color"));
    ["top", "right", "bottom", "left"].forEach(s => { const v = g("border-" + s + "-color"); if (v && num(v)) put("border-" + s + "-color", M.line(num(v)) + imp("border-" + s + "-color")); }); ["outline-color", "fill", "stroke", "caret-color", "text-decoration-color"].forEach(q => { const v = g(q); if (v && num(v)) put(q, (q === "fill" ? M.fill : M.line)(num(v)) + imp(q)); });
    if (g("text-shadow") && g("text-shadow") !== "none") put("text-shadow", "none"); if (/rgb|#/.test(g("box-shadow"))) put("box-shadow", "none");
    return Object.entries(o).map(([a, b]) => a + ":" + b).join(";"); }
  // every rule whose selector passes, in the same order as the app's own, one step more specific
  // S.H.I.E.L.D.'s own card reader (the Level 7 egg) is S.H.I.E.L.D.'s whatever you wear: only the card you swipe is yours (owner, 31 December 2026)
  const READER = /#kcReader|\.l7|\.kr-|^\.kcard$/;
  function write(doc, scope, ok, M) { const out = [], walk = (L, wrap) => { for (const r of L) { if (r.type === 1) { const S = r.selectorText.split(/,(?![^(]*\))/).map(x => x.trim()).filter(x => ok(x) && !/^(html|:root|\*)/.test(x) && !READER.test(x)); if (!S.length) continue; const d = M.pad ? pad(r.style, M) : rule(r.style, M); if (d) out.push(wrap[0] + S.map(x => /^body/.test(x) ? scope + " " + x : scope + " " + x).join(",") + "{" + d + "}" + wrap[1]); } else if (r.type === 4) walk(r.cssRules, [`@media ${r.conditionText}{`, "}"]); } };
    for (const s of doc.styleSheets) { if (s.ownerNode && s.ownerNode.dataset.my != null) continue; try { walk(s.cssRules, ["", ""]); } catch (e) {} } return out.join("\n"); }
  return { num, hsl, css, day, night, write, sub, COL, HAND, FSC };
})();
