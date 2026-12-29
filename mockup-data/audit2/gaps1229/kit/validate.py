# the writing and format rules on a batch: python3 validate.py out/NAME.json   (people: {"files","ties","dropped"}; Collection: {"items","dropped"})
import json, re, sys, glob, os
MD = '/home/user/mcu-tracker/mockup-data/'; K = os.path.dirname(os.path.abspath(__file__)) + '/'
d = json.load(open(sys.argv[1])); TS = set(json.load(open(MD + 'alltitles.json'))); H = json.load(open(MD + 'network/src/prof/hub.json'))
D = json.load(open('/tmp/claude-0/s/012384828940/scratchpad/acc/dump.json')); HAVE = {f['id'] for f in D['files']}
TS |= {s[4] or s[0] for f in D['files'] for s in f['steps']}; NET = {n[11] for n in H['nodes']} | set(H.get('merged', {}))
ST = {'A': {'Active', 'Off-world', 'Retired', 'Fugitive', 'Imprisoned', 'Missing', 'Deceased'}, 'T': {'Active', 'In custody', 'Captive', 'At large', 'Missing', 'Allied', 'Deceased'}, 'C': {'In use', 'Secured', 'Lost', 'Destroyed'}}
CAT = {'stones', 'weapons', 'armor', 'tech', 'mystic', 'substances', 'vehicles', 'keepsakes'}
BAN = re.compile(r'\b(season|episode|finale|credits|flashback|flashbacks)\b|the film|the show|the movie|the series', re.I); errs = []; ids = set()
new = set()
for f in glob.glob(K + 'out/*.json') + glob.glob(K + '../final/*.json'):
    try: new |= {x['add']['id'] for x in json.load(open(f)).get('files', [])}
    except Exception: pass
def txt(w, s, mx):
    t = re.sub(r'^In season \d+, ', '', s)
    if '—' in s or '–' in s: errs.append(f'{w} dash: {s[:60]}')
    if BAN.search(t): errs.append(f'{w} banned word: {t[:80]}')
    if len(t) > mx: errs.append(f'{w} long {len(t)}: {t[:60]}')
def eps(w, st, ep):
    cnt = {}
    for s in st: cnt[s[1]] = cnt.get(s[1], 0) + 1
    for k in ep or {}:
        t, i = k.rsplit('|', 1)
        if t not in cnt or int(i) >= cnt[t]: errs.append(f'{w} ep key {k} matches no step')
def tcheck(w, t):
    if re.sub(r'#\d+$', '', t) not in TS: errs.append(f'{w} title not in the app: {t}')
for f in d.get('files', []) + d.get('items', []):
    a = f['add']; w = a['id']; tg = f.get('tg', 'C')
    if w in ids or w in HAVE: errs.append(w + ' id already used')
    ids.add(w)
    if not re.fullmatch(r'[a-z0-9-]+', w): errs.append(w + ' id format')
    for k in ('n', 'k', 'tm'):
        v = a.get(k)
        if v is None and not (tg == 'C' and k == 'tm'): errs.append(f'{w} no {k}')
        if isinstance(v, list): [tcheck(w, x[1]) for x in v]
    for v in ([a.get('k')] if isinstance(a.get('k'), str) else [x[0] for x in a.get('k') or []]): txt(w + ' k', v, 75)
    if not a['st']: errs.append(w + ' no steps')
    for s in a['st']:
        txt(w, s[0], 175 if tg == 'C' else 140); tcheck(w, s[1])
        if s[2] not in ST[tg]: errs.append(f'{w} status {s[2]}')
        if tg == 'C' and (len(s) != 4 or not s[3]): errs.append(f'{w} needs a holder: {s[0][:50]}')
    if tg == 'C' and a.get('c') not in CAT: errs.append(f"{w} category {a.get('c')}")
    if tg == 'T':
        if not all(a.get(k) for k in ('cl', 'op', 'opp')): errs.append(f'{w} raft fields cl, op, opp')
        for o in a.get('opp', []):
            if o[0] not in HAVE and o[0] not in new: errs.append(f'{w} opp id {o[0]}')
            tcheck(w, o[1])
    eps(w, a['st'], f.get('ep'))
for t in d.get('ties', []):
    w = f"tie {t['a']}|{t['b']}"
    for x in (t['a'], t['b']):
        if x not in NET and x not in new: errs.append(f'{w}: {x} is not a Network id (groups have none)')
    for g in t['stages']:
        if g['kind'] not in ('family', 'partner', 'friend', 'mentor', 'boss', 'ally', 'rival', 'enemy'): errs.append(f'{w} kind')
        tcheck(w, g['title']); txt(w, g['text'], 420); txt(w + ' whoA', g['whoA'], 75); txt(w + ' whoB', g['whoB'], 75)
tied = {x for t in d.get('ties', []) for x in (t['a'], t['b'])}
for i in ids:
    if d.get('files') and i not in tied: errs.append(i + ' has no tie')
print(len(d.get('files', [])), 'files', len(d.get('items', [])), 'items', len(d.get('ties', [])), 'ties', len(d.get('dropped', [])), 'dropped |', len(errs), 'problems'); [print(' ', e) for e in errs]
