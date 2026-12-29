# The second accuracy sample (29 December 2026): the owner asked whether the pages, the logs included, were checked twice with a different sample. Draws from the finished build, leaving out
# what the first sample had and what was written today (that was read line by line). SAMPLE_*.json, one batch a reader.
import json, random, re, os, collections
S = '/tmp/claude-0/s/012384828940/scratchpad/'; M = '/home/user/mcu-tracker/mockup-data/'; H = os.path.dirname(os.path.abspath(__file__)) + '/'; random.seed(20261229)
A = json.load(open(S + 'all.json')); AT = json.load(open(S + 'at3.json')); AT0 = json.load(open(S + 'at0.json')); af = json.load(open(M + 'answers_fix.json')); first = {x['x'] for x in json.load(open(S + 'acc/sample.json'))}
D = {(f['k'], f['id']): f for f in json.load(open(S + 'acc/dump.json'))['files']}
late = {(k, o['add']['id']) for k in 'TAC' for o in af[k] if 'add' in o and o.get('q') != 'gaps1229'}; print(len(late), 'files written since the November audit;', collections.Counter(o.get('q') for k in 'TAC' for o in af[k] if 'add' in o).most_common(6))
rec = []
for key, st in AT.items():
    tg, i = key.split(':', 1)
    if key not in AT0: continue
    was = {x[0] for x in AT0[key]}
    for x in st:
        if x[0] in was and x[0] not in first: rec.append({'kind': 'record', 'file': key, 'name': D[(tg, i)]['n'] if (tg, i) in D else i, 'title': x[1], 'text': x[0], 'status': x[2], 'holder': x[3], 'late': (tg, i) in late})
log = [{'kind': 'log', 'log': A['box'].get(k, k), 'title': t, 'text': x} for k, v in A['log'].items() for t, x, *_ in v.get('story', [])] 
row = [{'kind': 'log row', 'log': A['box'].get(k, k), 'row': r, 'from_title': t, 'text': x} for k, v in A['log'].items() for r, L in v.get('rows', {}).items() for x, t, *_ in [y for y in L if isinstance(y, list) and len(y) > 1]]
dc = [{'kind': 'report', **{k: v for k, v in x.items()}} for x in A['dc']]
pl = [{'kind': 'map', 'map': p, 'place': n, 'region': r, 'title': e[0], 'spot': e[1], 'text': e[2]} for p, i, n, r, L in A['places'] for e in L]
s = open(M + 'out/mainroot/network.html', encoding='utf8').read(); d = json.JSONDecoder(); i = s.find('"kinds":["family"'); R = d.raw_decode(s[s.rfind('{', 0, i):])[0]; N = d.raw_decode(s[s.find('"nodes":[[') + 8:])[0]
today = {o['add']['id'] for k in 'TA' for o in af[k] if 'add' in o and o.get('q') == 'gaps1229'}; lateid = {i for _, i in late}
net = [{'kind': 'connection', 'a': N[a][0], 'b': N[b][0], 'ids': [N[a][11], N[b][11]], 'tie': R['kinds'][x[0]], 'title': R['titles'][x[1]], 'text': x[2], 'a_card_says_of_b': x[3], 'b_card_says_of_a': x[4], 'late': N[a][11] in lateid or N[b][11] in lateid} for a, b, st in R['ties'] if N[a][11] not in today and N[b][11] not in today for x in st]
print({k: len(v) for k, v in dict(records=rec, late_records=[x for x in rec if x['late']], logs=log, rows=row, reports=dc, map=pl, connections=net, late_connections=[x for x in net if x['late']]).items()})
def two(L, n): a = [x for x in L if x['late']]; b = [x for x in L if not x['late']]; return random.sample(a, n // 2) + random.sample(b, n - n // 2)
pick = {'logs': random.sample(log, 60) + random.sample(row, 30), 'reports': random.sample(dc, 40), 'map': random.sample(pl, 60), 'net': two(net, 90), 'records': two(rec, 90)}
for k, L in pick.items():
    random.shuffle(L)
    for n, x in enumerate(L): x['n'] = n + 1
    json.dump(L, open(H + f'SAMPLE_{k}.json', 'w'), ensure_ascii=False, indent=1); print(k, len(L))
