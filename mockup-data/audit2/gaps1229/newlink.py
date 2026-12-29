# for every entry of the new people and objects (final/*.json): the map pins and case reports whose own entries are about the same moment (same title,
# same or unknown episode, words shared). Prints them numbered; the hand-picked ones go in pick3.py. Usage: python3 newlink.py [DIR] [batch name]
import json, re, os, sys, glob
sys.argv, av = [sys.argv[0]], sys.argv[1:]
exec(open(os.path.dirname(os.path.abspath(__file__)) + '/placelink.py').read().split("if __name__")[0])
ix = open(H + '../../../index.html', encoding='utf8').read(); CS = [(m[1], m[2], m[0]) for m in re.finditer(r'^  \{ id: "(dc-[^"]+)".*? n: "([^"]+)".*$', ix, re.M)]
city = {}   # New York's and London's own spots
W = lambda t: {w.lower() for w in re.findall(r"[A-Za-z][a-z']{3,}", t)} - set('with from that them they their then into after until when who his her him has have than while about before back over takes tells helps kills fights where which this were what more also only just gets goes makes finds first years'.split())
for p in sorted(glob.glob(os.path.join(av[0] if av else H + 'final', '*.json'))):
    if len(av) > 1 and av[1] not in p: continue
    d = json.load(open(p)); print('=====', os.path.basename(p))
    ST = {}
    for q in d.get('steps', []): e = ST.setdefault((q['tg'], q['id']), {'tg': q['tg'], 'add': {'id': q['id'], 'n': '', 'st': []}, 'ep': {}, 'c': collections.Counter()}); t = q['add'][1]; e['ep'][f"{t}|{e['c'][t]}"] = q.get('ep') or 0; e['c'][t] += 1; e['add']['st'].append(q['add'])
    for x in d.get('files', []) + d.get('items', []) + list(ST.values()):
        a, tg = x['add'], x.get('tg', 'C'); c = collections.Counter(); print(f"* {tg}:{a['id']}")
        for s in a['st']:
            t = s[1]; i = c[t]; c[t] += 1; ep = (x.get('ep') or {}).get(f'{t}|{i}', 0) or 0; w = W(s[0] + ' ' + str(a['n'])); L = []
            m = re.match(r'In season (\d+), ', s[0])
            for k, n, r, e in bt.get(base(t), []):
                q = re.search(r'#(\d+)$', e[0]); xe = int(q[1]) if q else 0; o = len(w & W(' '.join(map(str, e[1:])) + ' ' + n))
                if (xe and xe == ep and o >= 1) or ((not xe or not ep) and o >= 3) or o >= 4: L.append((-(o + 3 * (xe == ep and xe > 0)), f'{k} [{n}] {e[0].split("#")[-1][:30]}: {str(e[2] if len(e) > 2 else e[1])[:110]}'))
            K = [(i2, n2) for i2, n2, l in CS if f'"{base(t)}' in l and re.search(r't: "' + re.escape(base(t)), l) and len(w & W(l)) >= 3]
            print(f'  {ep or "-"} | {t} | {s[0]}'); [print('       @', y) for _, y in sorted(L)[:5]]; [print('       #', *y) for y in K]
