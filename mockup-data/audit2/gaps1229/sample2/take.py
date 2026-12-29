# Turns the readers' findings into corrections. python3 take.py: reads every OUT_*.json (dc*, tas*, spec*, more*), leaves out what review.json says no to, changes what it says otherwise, and writes
#   taken.json (reports and connections: text2.py reads it after text2.json) and taken_rec.json (records: merge.py reads it after fixes.json). Prints what it could not place.
# review.json: {"dc2:9:0": {"no": "why"} or {"now": "...", "why": "..."}} (file:n:line)
import json, glob, os, re
H = os.path.dirname(os.path.abspath(__file__)) + '/'; RV = json.load(open(H + 'review.json')) if os.path.exists(H + 'review.json') else {}
T = []; REC = []; bad = []; used = set()
MOVED = {'A:sv-alfred-morris-noir': ('T:sv-alfred-morris-noir', {'Active': 'At large'})}   # files that changed index after they were read, and what their statuses became
for f in sorted(glob.glob(H + 'OUT_*.json')):
    k = os.path.basename(f)[4:-5]
    if k in ('logs', 'net', 'records', 'reports', 'map'): continue   # the first sample files: their fixes are in text2.json and fixes.json
    S = {x['n']: x for x in json.load(open(H + f'SAMPLE_{k}.json'))}; cnt = {}
    for y in json.load(open(f)):
        if y['verdict'] == 'ok': continue
        for l in y.get('lines') or y.get('fields') or [y]:
            i = cnt[y['n']] = cnt.get(y['n'], -1) + 1; key = f"{k}:{y['n']}:{i}"; r = RV.get(key, {}); x = S[y['n']]
            if r: used.add(key)
            if 'no' in r or (y['verdict'] == 'unclear' and 'now' not in r): continue
            fld = r.get('field') or l.get('field'); old = r.get('old') or l.get('old'); now = r.get('now') or l.get('now'); why = (r.get('why') or l.get('problem') or y.get('problem') or '')[:260]
            if not old and x['kind'] != 'report': old = x['text']; fld = fld or 'text'
            if not now: bad.append((key, 'no new text')); continue
            if x['kind'] == 'report':
                if fld in ('who', 'obj', 'tm'): T += [{'in': 'out', 'at': x['id'], 'old': o, 'why': why} for o in re.findall(r'[a-z0-9][a-z0-9-]+', re.sub(r':[AT]\b', '', old))]; continue
                if fld == 'yr': T.append({'in': 'app', 'at': x['id'], 'field': 'yr', 'old': x['yr'], 'new': int(now), 'why': why}); continue
                full = [t for t in ([x[fld]] if fld in ('cause', 'out', 'where') else [a if isinstance(a, str) else a[0] for a in x['loss'] + x['fall']]) if old in t]
                if len(full) != 1: bad.append((key, x['id'], fld, 'old text found', len(full), old[:70])); continue
                T.append({'in': 'app', 'at': x['id'], 'old': full[0], 'new': full[0].replace(old, now), 'sub': (old, now), 'why': why})
            elif x['kind'] == 'connection':
                b = {'in': 'net', 'pair': x['ids'], 'title': x['title'], 'why': why}
                if fld == 'title': T.append({**b, 'old': x['text'], 'ep': int(re.search(r'#(\d+)', now)[1])}); continue
                if fld == 'tie': T.append({**b, 'old': x['text'], 'kind': now}); continue
                c = {'text': x['text'], 'a_card': x['a_card_says_of_b'], 'b_card': x['b_card_says_of_a']}.get(fld)
                if c is None or old not in c: bad.append((key, x['ids'], fld, 'old text not there', old[:70])); continue
                T.append({**b, 'old': c, 'new': c.replace(old, now), 'sub': (old, now), **({'side': x['ids'][fld == 'b_card']} if fld != 'text' else {})})   # side: whose page the card is on, so two swapped cards can change places
            elif x['kind'] in ('log', 'log row'): T.append({'in': 'app', 'old': x['text'], 'new': x['text'].replace(old, now), 'sub': (old, now), 'why': why}) if fld == 'text' and old in x['text'] else bad.append((key, 'log', fld, old, now))
            elif x['kind'] == 'map': T.append({'in': 'app', 'old': x['text'], 'new': x['text'].replace(old, now), 'sub': (old, now), 'why': why}) if fld == 'text' and old in x['text'] else bad.append((key, 'map', fld, old, now))
            else: mv = MOVED.get(x['file'], (x['file'], {})); REC.append({'key': key, 'file': mv[0], 'title': x['title'], 'text': x['text'], 'status': mv[1].get(x['status'], x['status']), 'holder': x['holder'], 'field': fld, 'old': old, 'now': now, 'why': why})
# several lines on one text are one correction
ONE = {}; T2 = []
for t in T:
    k = (t['in'], t.get('at'), tuple(t.get('pair', [])), t.get('title'), t['old'], t.get('side')) if 'sub' in t else None; sub = t.pop('sub', None)
    if k in ONE:
        o = ONE[k]
        if sub[0] in o['new']: o['new'] = o['new'].replace(*sub); o['why'] += ' ' + t['why']
        else: bad.append(('second line on one text', sub[0][:80]))
    else:
        T2.append(t)
        if k: ONE[k] = t
T = T2
# a text and its episode or kind of tie are one stage: the ones found by the old text go before the text itself is changed
T.sort(key=lambda t: t['in'] == 'net' and 'new' in t)
# several lines on one entry are one fix, in the shape of fixes.json's "steps"
G = {}
for r in REC:
    g = G.setdefault((r['file'], r['title'], r['text']), {'tg': r['file'][0], 'id': r['file'][2:], 'old': [re.sub(r'^In (?:season|episode) \d+, ', '', r['text']), r['title']], 'new': [r['text'], r['title'], r['status'], r['holder']], 'why': ''}); g['why'] = (g['why'] + ' ' + r['why']).strip()[:400]
    j = {'text': 0, 'status': 2, 'holder': 3}.get(r['field'])
    if r['field'] in ('title', 'ep', 'episode'):
        m = re.search(r'#(\d+)|[Ee]pisode (\d+)|^(\d+)$', str(r['now']))
        if not m: bad.append((r['key'], r['field'], r['now'])); continue
        g['ep'] = int(m[1] or m[2] or m[3])
    elif j is None or (r['old'] and r['old'] not in (g['new'][j] or '')): bad.append((r['key'], r['file'], r['field'], 'old text not there', str(r['old'])[:70]))
    else: g['new'][j] = g['new'][j].replace(r['old'], r['now']) if r['old'] else r['now']
for g in G.values():
    if not g['new'][3]: g['new'].pop()
REC = list(G.values())
json.dump(T, open(H + 'taken.json', 'w'), ensure_ascii=False, indent=1); json.dump(REC, open(H + 'taken_rec.json', 'w'), ensure_ascii=False, indent=1)
print(len(T), 'for reports and connections,', len(REC), 'for records;', len(bad), 'could not be placed'); [print('  ', *b) for b in bad]; [print('   review.json names nothing:', q) for q in RV if q not in used]
