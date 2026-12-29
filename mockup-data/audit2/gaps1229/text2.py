# The second sample's corrections (29 December 2026). text2.json: [{"in", "old", "new", "why"}], rerunnable (a sentence already corrected is left alone).
#   in "app": a sentence in index.html (logs, reports, the Atlas), wherever it stands whole between quotes. With "at": "dc-..." only inside that report; "title": [old, new] moves the line to another title.
#   "field": "yr" with "at" sets a report's year.
#   in "out": a person or object taken out of a report: "at": "dc-...", "old": the id.
#   in "net": a connection's text or card line, for one pair: "pair": [a, b] by id, "title" as shown there (no "#N"), through network/rel/pair_text.json, read last by relbake.js;
#   "kind", "ep" and "drop" change the kind of tie, the episode, or take the stage out; "side" (an id) names the person whose page the card line is on.
# Order: merge.py, earths.py, cases.py (which writes the reports' people afresh), then text2.py: must print 0 problems, then rebuild.
import json, re, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; ROOT = '/home/user/mcu-tracker/'; T = json.load(open(H + 'text2.json')) + (json.load(open(H + 'sample2/taken.json')) if os.path.exists(H + 'sample2/taken.json') else []); s = open(ROOT + 'index.html', encoding='utf8').read(); bad = []; n = 0; net = []
q = lambda x: json.dumps(x, ensure_ascii=False)
def report(i): m = re.search(r'^  \{ id: "' + re.escape(i) + r'",.*$', s, re.M); return m.span() if m else None
INS = [(q(x['old'])[1:-1], q(x['new'])[1:-1]) for x in T if x['in'] == 'app' and x.get('within')]
def ins(t):   # a whole paragraph corrected by one line may also hold a sentence corrected by another
    for o, w in INS: t = t.replace(o, w)
    return t
for x in T:
    if x['in'] == 'net': net.append({k: x[k] for k in ('pair', 'title', 'old', 'new', 'kind', 'ep', 'drop', 'side') if k in x}); continue
    a, b = (report(x['at']) or (0, 0)) if x.get('at') else (0, len(s)); part = s[a:b]
    if x.get('at') and not part: bad.append(('no such report', x['at'])); continue
    if x['in'] == 'out':
        e = r'(?:\["' + re.escape(x['old']) + r'", "[AT]"\]|"' + re.escape(x['old']) + r'")'; p = re.sub(r', ' + e + r'(?=[,\]])|(?<=\[)' + e + r'(?:, )?(?=["\[\]])', '', part, count=1); n += p != part
    elif x.get('field') == 'yr':
        p = re.sub(r'\byr: \d+', 'yr: ' + str(x['new']), part, count=1); n += p != part
    else:
        o, w = q(x['old']), q(x['new'])
        if x.get('within'): o, w = o[1:-1], w[1:-1]   # a sentence inside a longer text
        if x.get('title'): o, w = f"{o}, {q(x['title'][0])}", f"{w}, {q(x['title'][1])}"   # a loss or fallout line that belongs to another title
        if o not in part and not x.get('within') and ins(o) in part: o = ins(o)
        c = part.count(o); n += c if o != w else 0; p = part.replace(o, w)
        if not c and w not in part and ins(w) not in part: bad.append(('no such sentence', x['old'][:90]))
    s = s[:a] + p + s[b:]
open(ROOT + 'index.html', 'w', encoding='utf8').write(s); json.dump(net, open(ROOT + 'mockup-data/network/rel/pair_text.json', 'w'), ensure_ascii=False, indent=1)
print(n, 'changed in the app,', len(net), 'for the Network'); print(len(bad), 'problems'); [print('  ', *b) for b in bad]
