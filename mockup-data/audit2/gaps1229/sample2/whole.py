# One show's every entry that no reader has had yet, for a full read: python3 whole.py "SHOW" NAME PARTS   ->  SAMPLE_NAMEa.json, b ...   (files, objects and map pins first, then connections)
import json, re, sys, glob
S = '/tmp/claude-0/s/012384828940/scratchpad/'; show, name, parts = sys.argv[1], sys.argv[2], int(sys.argv[3]); isit = lambda t: re.sub(r'(#\d+| S\d.*)$', '', t) == show
had = {(x.get('file') or x.get('map') or tuple(x.get('ids', [])), x['text']) for p in glob.glob('SAMPLE_*.json') for x in json.load(open(p)) if 'text' in x}
NM = {f['k'] + ':' + f['id']: f['n'] for f in json.load(open(S + 'acc/dump.json'))['files']}; A = json.load(open(S + 'at3.json')); P = json.load(open(S + 'all.json'))['places']
R = json.load(open('../../../network/src/prof/rel.json')); N = json.load(open('../../../network/src/prof/hub.json'))['nodes']; rec = []; net = []
for k, v in A.items():
    for x in v:
        if isit(x[1]) and (k, x[0]) not in had: rec.append({'kind': 'record', 'file': k, 'name': NM.get(k, k), 'title': x[1], 'text': x[0], 'status': x[2], 'holder': x[3]})
for p, i, n, r, L in P:
    for e in L:
        if isit(e[0]) and (p, e[2]) not in had: rec.append({'kind': 'map', 'map': p, 'place': n, 'region': r, 'title': e[0], 'spot': e[1], 'text': e[2]})
for a, b, st in R['ties']:
    for x in st:
        t = R['titles'][x[1]]; ids = [N[a][11], N[b][11]]
        if isit(t) and (tuple(ids), x[2]) not in had: net.append({'kind': 'connection', 'a': N[a][0], 'b': N[b][0], 'ids': ids, 'tie': R['kinds'][x[0]], 'title': t, 'text': x[2], 'a_card_says_of_b': x[3], 'b_card_says_of_a': x[4]})
ep = lambda x: int((re.search(r'#(\d+)$', x['title']) or re.match(r'In episode (\d+)', x['text']) or [0, 0])[1])
rec.sort(key=ep); net.sort(key=ep); L = sorted(rec + net, key=ep); q = -(-len(L) // parts); print(show, len(rec), 'files, objects, map;', len(net), 'connections')
for j in range(parts):
    B = L[j * q:(j + 1) * q]; [x.__setitem__('n', i + 1) for i, x in enumerate(B)]; f = f'SAMPLE_{name}{"abcdef"[j] if parts > 1 else ""}.json'; json.dump(B, open(f, 'w'), ensure_ascii=False, indent=1); print(f, len(B), 'episodes', ep(B[0]), 'to', ep(B[-1]))
