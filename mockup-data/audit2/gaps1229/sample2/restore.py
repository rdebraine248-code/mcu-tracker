# The readers' corrections put only its own episode's events in an entry; what the old entry told of an earlier episode gets an entry of its own. python3 restore.py: RESTORE.json
# [[file, show, episode of the entry it goes before, its own episode, text, status(, holder)]] -> ../final/zz_restored.json (merge.py reads it; run this before merge.py)
import json, re, os, glob
H = os.path.dirname(os.path.abspath(__file__)) + '/'; S = '/tmp/claude-0/s/012384828940/scratchpad/'; A0 = json.load(open(S + 'at0.json')); A3 = json.load(open(S + 'at3.json')); A6 = json.load(open(S + 'at6.json')); out = []; bad = []; last = {}
nz = lambda t: re.sub(r'^In (?:season|episode) \d+, ', '', t); ep = lambda t: int((re.match(r'In (?:episode|season) (\d+)', t) or [0, 0])[1])
RS = json.load(open(H + 'RESTORE.json'))
# "earlier" in a reader's finding: the part that belongs to an episode of its own
for p in sorted(glob.glob(H + 'OUT_*.json')):
    Y = json.load(open(p)); SM = {x['n']: x for x in json.load(open(p.replace('OUT_', 'SAMPLE_')))}
    for y in Y:
        x = SM.get(y['n']); q = y.get('earlier')
        if q and x['kind'] == 'record': RS += [[x['file'], x['title'], ep(x['text']), int(z['ep']), z['text'], z['status'], *([z['holder']] if z.get('holder') else [])] for z in (q if isinstance(q, list) else [q])]
for f, show, before, e, text, status, *h in RS:
    text = nz(text); text = text[0].upper() + text[1:]
    for L in (A0.get(f) or [], A3.get(f) or [], A6.get(f) or []):   # main's entries first, then the ones added since
        i = next((n for n, x in enumerate(L) if x[1] == show and ep(x[0]) == before and re.match('In episode', x[0])), None)
        if i is not None: break
    if before == 0: i = len(L)
    if i is None: bad.append((f, before, text[:50])); continue
    k = (f, before); af = last.get(k) or ([nz(L[i - 1][0]), L[i - 1][1]] if i else None); out.append({'tg': f[0], 'id': f[2:], **({'after': af} if af else {}), 'add': [text, show, status, *h], 'ep': e, 'src': 'told by the entry that followed it until the second accuracy sample'}); last[k] = [text, show]
json.dump({'files': [], 'items': [], 'steps': out, 'ties': []}, open(H + '../final/zz_restored.json', 'w'), ensure_ascii=False, indent=1); print(len(out), 'entries put back;', len(bad), 'problems'); [print('  ', *b) for b in bad]
