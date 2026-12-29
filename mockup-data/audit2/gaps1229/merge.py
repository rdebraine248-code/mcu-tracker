# Folds the checked batches (final/*.json, the shape BRIEF.md gives) into the app's data. Safe to run again: it always starts from the data as it
# was before this work (commit BASE), so a changed batch just needs another run. Writes
#   answers_fix.json (q "gaps1229") + ep_tags.json            the new files and their episodes
#   step_add.json                                             entries added to files that were there, wording fixes, places (applied last in the app, by text)
#   network/rel/uni/newfiles/extra_gaps1229.json + network/rel/ep_tags.json     Network ties and their episodes
# Reads besides the batches:
#   fixes.json  {"steps": [{"tg","id","old":[text,title],"new":[text,title,status(,holder)](,"ep":N)}],
#               "drop": [{"tg","id","old":[text,title]}],  "files": [{"tg","id","set":{"tm":...}}]}  corrections to entries that were there (a new text, an episode it opens with), and to a file's own fields
#   tags.json   {"A|T:id|text": {"at":[place keys],"cases":[report ids]}}                      places for entries, by their text
import json, glob, os, re, subprocess
BASE = '33c1f7b'; H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = H + '../../../'; MD = R + 'mockup-data/'
SPELL = lambda t: re.sub(r'Jonathan Ohnn?\b', 'Johnathon Ohnn', re.sub(r'\bOhn\b', 'Ohnn', t.replace('Mjnari', 'MjNari')))   # one spelling of two names, in the old texts too
def was(p): return SPELL(subprocess.run(['git', 'show', f'{BASE}:mockup-data/{p}'], capture_output=True, cwd=R, check=True).stdout.decode('utf8'))
W = {p: was(p) for p in ('answers_fix.json', 'ep_tags.json', 'network/rel/ep_tags.json')}; af, et, rel = (json.loads(v) for v in W.values())
HUB = json.load(open(MD + 'network/src/prof/hub.json')); SEAS = {k: v[0] for k, v in HUB['seas'].items()}
D = json.loads(SPELL((open(os.environ['DUMP']).read() if os.environ.get('DUMP') else __import__('gzip').open(H + 'kit/dump_base.json.gz', 'rt', encoding='utf8').read()))); FILES = {(f['k'], f['id']): f for f in D['files']}   # every file as the app showed it at BASE (kit/dump.js)
OUT = [json.load(open(p)) for p in sorted(glob.glob(H + 'final/*.json'))]; bad = []; n = dict(files=0, items=0, ties=0, steps=0, fixes=0, tags=0)
nz = lambda t: re.sub(r'^In (?:season|episode) \d+, ', '', t or '').lower()
SAY = {(k, i): [[s[1], s[0] or s[4], s[4]] for s in f['steps']] for (k, i), f in FILES.items()}   # [text, title with its season, title as stored] of each entry
for b in OUT:
    for x in b.get('files', []) + b.get('items', []): SAY.setdefault((x.get('tg', 'C'), x['add']['id']), [[s[0], s[1]] for s in x['add']['st']])
def has(tg, i, t): return next((y for y in SAY.get((tg, i), []) if nz(y[0]) == nz(t[0]) and (len(t) < 2 or not t[1] or t[1] in y[1:])), None)
SA = {}; ops = {'T': [], 'A': [], 'C': []}
def lead(text, ep): return f"In episode {ep}, " + re.sub(r'^In (?:season|episode) \d+, ', '', text) if ep else text   # as the app opens an entry with its episode
for b in OUT:
    for x in b.get('files', []) + b.get('items', []):
        tg = x.get('tg', 'C'); a = x['add']
        if (tg, a['id']) in FILES: bad.append(f"{tg}:{a['id']} is already in the app"); continue
        ops[tg].append({'q': 'gaps1229', 'add': a}); n['items' if tg == 'C' else 'files'] += 1
        if x.get('ep') and tg != 'C': et['st'][f"{tg}:{a['id']}"] = {k: v for k, v in x['ep'].items() if v}
    for s in b.get('steps', []):
        tg, i, new, af_ = s['tg'], s['id'], s['add'], s.get('after')
        if (tg, i) not in SAY: bad.append(f'{tg}:{i} is not a file'); continue
        if af_ and not has(tg, i, af_): bad.append(f'{tg}:{i}: no entry to follow: {af_[0][:60]}'); continue
        SA.setdefault(f'{tg}:{i}', []).append({**({'after': af_} if af_ else {}), 'add': [lead(new[0], s.get('ep') if tg != 'C' else 0), *new[1:]]}); SAY[tg, i].append([new[0], new[1]]); n['steps'] += 1
FX = json.load(open(H + 'fixes.json')) if os.path.exists(H + 'fixes.json') else {}
TK = json.load(open(H + 'sample2/taken_rec.json')) if os.path.exists(H + 'sample2/taken_rec.json') else []; REN = {}   # the second accuracy sample's corrections (sample2/take.py); REN: a tag written on the old words follows them
for x in FX.get('steps', []) + TK:
    if not has(x['tg'], x['id'], x['old']): bad.append(f"fix: {x['tg']}:{x['id']} has no entry {x['old'][0][:60]}"); continue
    SA.setdefault(f"{x['tg']}:{x['id']}", []).append({'now': x['old'], 'set': [lead(x['new'][0], x.get('ep')), *x['new'][1:]]}); L = SAY[x['tg'], x['id']]; L.remove(has(x['tg'], x['id'], x['old'])); L.append(x['new'][:2]); REN[x['tg'], x['id'], nz(x['old'][0])] = x['new'][0]; n['fixes'] += 1   # the old words are gone: a tag must use the new ones
for x in FX.get('drop', []):   # an entry that isn't true of this file at all
    y = has(x['tg'], x['id'], x['old'])
    if not y: bad.append(f"drop: {x['tg']}:{x['id']} has no entry {x['old'][0][:60]}"); continue
    SA.setdefault(f"{x['tg']}:{x['id']}", []).append({'now': x['old'], 'drop': 1}); SAY[x['tg'], x['id']].remove(y); n['fixes'] += 1
for x in FX.get('files', []):
    if (x['tg'], x['id']) not in FILES: bad.append(f"fix: no file {x['tg']}:{x['id']}"); continue
    SA.setdefault(f"{x['tg']}:{x['id']}", []).append({'file': x['set']}); n['fixes'] += 1
for k, v in (json.load(open(H + 'tags.json')) if os.path.exists(H + 'tags.json') else {}).items():
    key, text = k.split('|', 1); tg, i = key.split(':', 1)
    while (tg, i, nz(text)) in REN and nz(REN[tg, i, nz(text)]) != nz(text): text = REN[tg, i, nz(text)]
    y = has(tg, i, [text])
    if not y: bad.append(f'tag: {key} has no entry {text[:60]}'); continue
    SA.setdefault(key, []).append({'now': [text], **{w: v[w] for w in ('at', 'cases') if v.get(w)}}); n['tags'] += 1
# Network ties, with the shows the Network splits by season under that season
def season(title, ep):
    if title in SEAS and ep and f'{title} S1' in HUB['titles']:
        k = 0
        for q, c in enumerate(SEAS[title]):
            if ep <= k + c: return f'{title} S{q + 1}', ep - k   # the Network counts inside the season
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
for t in uni:
    c = {}
    for s, ep in zip(t['stages'], t.pop('_ep')):
        q = c.get(s['title'], 0); c[s['title']] = q + 1
        if ep and '#' not in s['title']: rel['|'.join(sorted((t['a'], t['b']))) + f"|{s['title']}|{q}"] = ep
    n['ties'] += 1
for tg in 'TAC': af[tg] += ops[tg]
def put(p, o):   # laid out as it was
    ind = next(i for i in (0, 1, 2, None) if json.dumps(json.loads(W[p]), indent=i, ensure_ascii=False).strip() == W[p].strip())
    open(MD + p, 'w', encoding='utf8').write(json.dumps(o, indent=ind, ensure_ascii=False) + ('\n' if W[p].endswith('\n') else ''))
put('answers_fix.json', af); put('ep_tags.json', et); put('network/rel/ep_tags.json', rel)
json.dump(SA, open(MD + 'step_add.json', 'w', encoding='utf8'), indent=0, ensure_ascii=False)
json.dump(uni, open(MD + 'network/rel/uni/newfiles/extra_gaps1229.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
print(n); print(len(bad), 'problems'); [print(' ', b) for b in bad]
