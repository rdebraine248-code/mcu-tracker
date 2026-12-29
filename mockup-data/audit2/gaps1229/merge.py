# Folds the checked batches (final/*.json, the shape BRIEF.md gives) into the app's data. Safe to run again: it always starts from the data as it
# was before this work (commit BASE), so a changed batch just needs another run. Writes answers_fix.json (q "gaps1229"), ep_tags.json, at_case.json,
# network/rel/uni/newfiles/extra_gaps1229.json, network/rel/ep_tags.json, and index.html's STEP_AUDIT line (files whose steps an earlier audit replaced).
#   fixes.json  {"steps": [{"tg","id","old":[text,title],"new":[text,title,status(,holder)]}]}  wording corrections to entries that were there
#   tags.json   {"A|T:id|text": {"at":[place keys],"cases":[report ids]}}                      places for entries, by their text, so a later insert can't move them
import json, glob, os, re, subprocess
BASE = '33c1f7b'; H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = H + '../../../'; MD = R + 'mockup-data/'
def was(p): return subprocess.run(['git', 'show', f'{BASE}:{p}'], capture_output=True, cwd=R).stdout.decode('utf8')
af, et, at = (json.loads(was('mockup-data/' + f)) for f in ('answers_fix.json', 'ep_tags.json', 'at_case.json'))
rel = json.loads(was('mockup-data/network/rel/ep_tags.json')); SAl = next(l for l in was('index.html').split('\n') if l.startswith('const STEP_AUDIT = '))
SA = json.loads(SAl[len('const STEP_AUDIT = '):].rstrip().rstrip(';'))
HUB = json.load(open(MD + 'network/src/prof/hub.json')); SEAS = {k: v[0] for k, v in HUB['seas'].items()}
D = json.load(open(os.environ.get('DUMP', '/tmp/claude-0/s/012384828940/scratchpad/acc/dump.json'))); FILES = {(f['k'], f['id']): f for f in D['files']}   # every file as the app showed it at BASE
OUT = [json.load(open(p)) for p in sorted(glob.glob(H + 'final/*.json'))]; bad = []; n = dict(files=0, items=0, ties=0, steps=0, fixes=0, tags=0)
def nth(st, i): return sum(1 for s in st[:i] if s[1] == st[i][1])
STEPS = {}   # what each touched file's steps are now: [text, title, status, holder, old index]
def steps(tg, i):
    if (tg, i) not in STEPS: STEPS[tg, i] = [[s[1], s[0], s[2], s[3] if len(s) > 3 else '', k] for k, s in enumerate(FILES[tg, i]['steps'])]
    return STEPS[tg, i]
ops = {'T': [], 'A': [], 'C': []}
def edit(tg, i, old, new):   # one entry becomes several (or itself, reworded)
    key = f'{tg}:{i}'
    if key in SA:
        f = SA[key]; k = next((k for k, x in enumerate(f['st']) if x[0] == old[0] and x[1] == old[1]), None)
        if k is None: bad.append(f'{key}: no such entry in STEP_AUDIT: {old[0][:60]}'); return
        keep = next((q for q, x in enumerate(new) if x[1] == old[1] and (x[0] == old[0] or len(new) == 1)), 0)
        f['from'][k:k + 1] = [f['from'][k] if q == keep else None for q in range(len(new))]; f['st'][k:k + 1] = new
        f['ac'] = {str(int(a) + (len(new) - 1 if int(a) > k else keep if int(a) == k else 0)): v for a, v in f['ac'].items()}
    else: ops[tg].append({'q': 'gaps1229', 'id': i, 'steps': [[old, new]]})
def clean(s, tg): return s[:4] if tg == 'C' else s[:3]
fx = json.load(open(H + 'fixes.json'))['steps'] if os.path.exists(H + 'fixes.json') else []
for x in fx:
    st = steps(x['tg'], x['id']); k = next((k for k, s in enumerate(st) if s[0] == x['old'][0] and s[1] == x['old'][1]), None)
    if k is None: bad.append(f"fix: {x['tg']}:{x['id']} has no entry {x['old'][0][:60]}"); continue
    st[k][:4] = (clean(x['new'], x['tg']) + ['', '', ''])[:4]; edit(x['tg'], x['id'], x['old'], [clean(x['new'], x['tg'])]); n['fixes'] += 1
EPN = {}   # episodes for inserted entries, by (tg, id, text)
for b in OUT:
    for x in b.get('files', []) + b.get('items', []):
        tg = x.get('tg', 'C'); a = x['add']
        if (tg, a['id']) in FILES: bad.append(f"{tg}:{a['id']} is already in the app"); continue
        ops[tg].insert(sum('add' in o for o in ops[tg]), {'q': 'gaps1229', 'add': a}); n['items' if tg == 'C' else 'files'] += 1
        if x.get('ep') and tg != 'C': et['st'][f"{tg}:{a['id']}"] = {k: v for k, v in x['ep'].items() if v}
    for s in b.get('steps', []):
        tg, i, new = s['tg'], s['id'], s['add']
        if (tg, i) not in FILES: bad.append(f'{tg}:{i} is not a file'); continue
        st = steps(tg, i); af_ = s.get('after')
        k = 0 if not af_ else next((k + 1 for k, y in enumerate(st) if y[0] == af_[0] and y[1] == af_[1]), None)
        if k is None: bad.append(f'{tg}:{i}: no entry to follow: {af_[0][:60]}'); continue
        ref = st[k - 1] if k else st[0]; old = [ref[0], ref[1]]; r = [ref[0], ref[1], ref[2]] + ([ref[3]] if tg == 'C' else [])
        edit(tg, i, old, [r, new] if k else [new, r]); st.insert(k, (new + ['', ''])[:4] + [None]); n['steps'] += 1
        if s.get('ep'): EPN[tg, i, new[0]] = s['ep']
# entries that moved take their episode and places with them
for (tg, i), st in STEPS.items():
    if tg == 'C': continue
    key = f'{tg}:{i}'; old = [[s[1], s[0]] for s in FILES[tg, i]['steps']]; E, N = et['st'].get(key, {}), {}
    for k, s in enumerate(st):
        t = f'{s[1]}|{nth(st, k)}'
        if s[4] is not None:
            v = E.get(f'{old[s[4]][1]}|{nth(old, s[4])}')
            if v: N[t] = v
        elif (tg, i, s[0]) in EPN: N[t] = EPN[tg, i, s[0]]
    left = {k: v for k, v in E.items() if k.rsplit('|', 1)[0] not in {o[1] for o in old}}   # a tag for a title the file spells another way stays
    if E or N: et['st'][key] = {**left, **N}
    if key not in SA:
        A = {int(k.rsplit(':', 1)[1]): at.pop(k) for k in [k for k in at if k.startswith(key + ':')]}
        for k, s in enumerate(st):
            if s[4] in A: at[f'{key}:{k}'] = A[s[4]]
# places, by the entry's own text
tg_ = json.load(open(H + 'tags.json')) if os.path.exists(H + 'tags.json') else {}
NEWST = {f"{x.get('tg', 'C')}:{x['add']['id']}": x['add']['st'] for b in OUT for x in b.get('files', [])}
for k, v in tg_.items():
    key, text = k.split('|', 1); tg, i = key.split(':', 1)
    st = NEWST.get(key) or [[s[0], s[1]] for s in steps(tg, i)] if key in NEWST or (tg, i) in FILES else []
    j = next((j for j, s in enumerate(st) if s[0] == text), None)
    if j is None: bad.append(f'tag: {key} has no entry {text[:60]}'); continue
    T = SA[key]['ac'] if key in SA else at; q = str(j) if key in SA else f'{key}:{j}'; o = T.setdefault(q, {})
    for w in ('at', 'cases'):
        if v.get(w): o[w] = list(dict.fromkeys(o.get(w, []) + v[w]))
    n['tags'] += 1
# Network ties, with the shows the Network splits by season under that season
def season(title, ep):
    if title in SEAS and ep and f'{title} S1' in HUB['titles']:
        k = 0
        for q, c in enumerate(SEAS[title]):
            if ep <= k + c: return f'{title} S{q + 1}', ep
            k += c
    return title, ep
uni = []; pair = {}
for b in OUT:
    for t in b.get('ties', []):
        p = tuple(sorted((t['a'], t['b']))); g = []
        for s in t['stages']:
            title, ep = season(s['title'], s.get('ep')); g.append(({q: v for q, v in s.items() if q != 'ep'} | {'title': title}, ep))
        if p in pair:   # two batches wrote the same pair: one connection, each title once
            o = pair[p]; flip = o['a'] != t['a']
            for s, ep in g:
                if any(x['title'] == s['title'] for x in o['stages']): continue
                if flip: s = {**s, 'whoA': s['whoB'], 'whoB': s['whoA']}
                o['stages'].append(s); o['_ep'].append(ep)
            continue
        pair[p] = {'a': t['a'], 'b': t['b'], 'stages': [s for s, _ in g], '_ep': [e for _, e in g]}; uni.append(pair[p])
BASET = {}   # stages a pair already has in a title come first in the count
for k in rel: pass
for t in uni:
    c = {}
    for s, ep in zip(t['stages'], t.pop('_ep')):
        q = c.get(s['title'], 0); c[s['title']] = q + 1
        if ep and '#' not in s['title']: rel['|'.join(sorted((t['a'], t['b']))) + f"|{s['title']}|{q}"] = ep
    n['ties'] += 1
for tg in 'TAC': af[tg] += ops[tg]
def put(p, o, i): open(MD + p, 'w', encoding='utf8').write(json.dumps(o, indent=i, ensure_ascii=False) + ('\n' if was('mockup-data/' + p).endswith('\n') else ''))
same = lambda p, i: json.dumps(json.loads(was('mockup-data/' + p)), indent=i, ensure_ascii=False).strip() == was('mockup-data/' + p).strip()
IND = {p: next((i for i in (0, 1, 2, None) if same(p, i)), 'x') for p in ('answers_fix.json', 'ep_tags.json', 'at_case.json', 'network/rel/ep_tags.json')}
assert 'x' not in IND.values(), ('a file is laid out in a way this can not keep', IND)
put('answers_fix.json', af, IND['answers_fix.json']); put('ep_tags.json', et, IND['ep_tags.json']); put('at_case.json', at, IND['at_case.json']); put('network/rel/ep_tags.json', rel, IND['network/rel/ep_tags.json'])
json.dump(uni, open(MD + 'network/rel/uni/newfiles/extra_gaps1229.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
L = open(R + 'index.html', encoding='utf8').read().split('\n'); k = next(k for k, l in enumerate(L) if l.startswith('const STEP_AUDIT = '))
L[k] = SAl if SA == json.loads(SAl[len('const STEP_AUDIT = '):].rstrip().rstrip(';')) else 'const STEP_AUDIT = ' + json.dumps(SA, ensure_ascii=False) + ';'
open(R + 'index.html', 'w', encoding='utf8').write('\n'.join(L))
print(n); print(len(bad), 'problems'); [print(' ', b) for b in bad]
