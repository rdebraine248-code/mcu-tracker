# places and case reports for the new entries (hand-picked from newlink.py's candidates), added to tags.json; run after pick.py and pick2.py, safe to run again.
# "place or case": "KEY start of the entry; KEY start of the entry; ..." (KEY = A|T|C:id; a start can be short, as long as it fits one entry of that file)
import json, glob, os, re
H = os.path.dirname(os.path.abspath(__file__)) + '/'; T = json.load(open(H + 'tags.json')); bad = []
E = {}
for p in sorted(glob.glob(H + 'final/*.json')):
    d = json.load(open(p))
    for x in d.get('files', []) + d.get('items', []): E.setdefault(f"{x.get('tg', 'C')}:{x['add']['id']}", []).extend(s[0] for s in x['add']['st'])
    for s in d.get('steps', []): E.setdefault(f"{s['tg']}:{s['id']}", []).append(s['add'][0])
FX = json.load(open(H + 'fixes.json'))['steps']
for f in FX: E.setdefault(f"{f['tg']}:{f['id']}", []).append(f['new'][0])
# an entry whose words were corrected keeps its places under the new words
for f in FX:
    o, n = (f"{f['tg']}:{f['id']}|{f[w][0]}" for w in ('old', 'new'))
    if o in T and o != n: T[n] = {**T.pop(o), **T.get(n, {})}
# Wolverine's second visit to a Weapon X lab is in the Arctic
for k, v in T.items():
    if v.get('at') == ['ax-alberta|uni|animx'] and re.search(r'Brood|Weapon X lab|3960|ruined lab', k): v['at'] = ['ax-arctic|uni|animx']
P = {}
exec(open(H + 'picks.txt', encoding='utf8').read())
for place, L in P.items():
    w = 'cases' if place.startswith('dc-') else 'at'
    for q in filter(None, (x.strip() for x in L.replace('\n', ' ').split(';'))):
        k, _, t = q.partition(' '); hit = [s for s in E.get(k, []) if s.lower().startswith(t.lower().strip())]
        if len(hit) != 1: bad.append(f'{place}: {q} fits {len(hit)}'); continue
        v = T.setdefault(f'{k}|{hit[0]}', {}).setdefault(w, []); v.append(place) if place not in v else 0
json.dump(T, open(H + 'tags.json', 'w'), ensure_ascii=False, indent=0); print(len(T), 'entries with places or cases;', len(bad), 'problems'); [print(' ', b) for b in bad]
