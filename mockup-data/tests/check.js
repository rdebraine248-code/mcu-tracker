const fs = require('fs'); const s = fs.readFileSync('/home/user/mcu-tracker/index.html', 'utf8');
const re = /<script>([\s\S]*?)<\/script>/g; let m, n = 0, bad = 0;
while ((m = re.exec(s))) { n++; try { new Function(m[1]); } catch (e) { bad++; console.log('SYNTAX', e.message); } }
const em = (s.match(/—/g) || []).length; console.log('scripts', n, 'bad', bad, 'emdash', em);
// two functions with one name: the second quietly takes the first one's place everywhere
const at = {}; s.split('\n').forEach((l, i) => { const f = /^(?:async )?function\*? ([\w$]+)\s*\(/.exec(l); if (f) (at[f[1]] = at[f[1]] || []).push(i + 1); });
const two = Object.entries(at).filter(([, v]) => v.length > 1); two.forEach(([k, v]) => console.log('TWICE', k, 'lines', v.join(', '))); if (bad || two.length) process.exitCode = 1;
