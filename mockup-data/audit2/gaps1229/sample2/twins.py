# Looks for the same mistake told elsewhere: for each correction, the words it took out, searched in every record entry, connection, report line, headline and map pin that also shares a name with it.
# python3 twins.py [FROM_INDEX]   (reads taken.json, taken_rec.json, text2.json; the texts come from the built app: index.html, dump.json and the Network's own data)
import json, re, sys, difflib, collections, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; MD = H + '../../../'
S = set('the a an and of to in on at for with by from as is are was be his her him he she they them their it its that who when then after before until into out up off but not only no all one two while which has have had back over again where there this for more than so each both every later'.split())
st = lambda w: re.sub(r"(?:ing|ed|es|s|e)$", '', w); words = lambda t: [st(w) for w in re.findall(r"[a-z0-9][a-z0-9'-]+", re.sub(r"'s\b", '', t.lower())) if w not in S]
T = {}   # text -> where
for f in json.load(open('/tmp/claude-0/s/012384828940/scratchpad/acc/dump.json'))['files']:
    for s in f['steps']: T.setdefault(s[1], set()).add(f['k'] + ':' + f['id'])
r = json.load(open(MD + 'network/src/prof/rel.json')); n = json.load(open(MD + 'network/src/prof/hub.json'))['nodes']
for a, b, L in r['ties']:
    for x in L:
        for t in x[2:5]: isinstance(t, str) and t and T.setdefault(t, set()).add(f'NET {n[a][11]}|{n[b][11]}')
s = open(MD + '../index.html', encoding='utf8').read()
for m in re.finditer(r'"((?:[^"\\\n]|\\.){25,900})"', s):
    t = m[1].replace("\\'", "'").replace('\\"', '"')
    if ' ' in t and not re.search(r'[<>{}=]', t): 
        for q in re.split(r'(?<=[.!?]) (?=[A-Z])', t): T.setdefault(q, set()).add('app@' + str(m.start()))
rp = [(m.start(), m.end()) for m in re.finditer(r'^  \{ id: "dc-.*$', s, re.M)]; REP = lambda p: any(a <= p < b for a, b in rp)
df = collections.Counter(w for t in T for w in set(words(t))); N = len(T); W = {t: set(words(t)) for t in T}
C = []
for x in json.load(open(H + 'taken.json')) + json.load(open(H + '../text2.json')):
    if x['in'] != 'out' and x.get('old') and isinstance(x.get('new'), str): C.append((x['old'], x['new'], x.get('at') or '|'.join(x.get('pair', []))))
for x in json.load(open(H + 'taken_rec.json')) + json.load(open(H + '../fixes.json'))['steps']: C.append((x['old'][0], x['new'][0], x['tg'] + ':' + x['id']))
done = {c[0] for c in C} | {q for c in C for q in re.split(r'(?<=[.!?]) (?=[A-Z])', c[0] + ' ' + c[1])} | {c[1] for c in C}; seen = set(); k = 0
for i, (o, w, where) in enumerate(C):
    a, b = words(o), words(w); gone = [z for z in a if z not in b]
    if not gone: continue
    rare = [z for z in gone if df[z] < N * .02]; name = {z for z in a if z in b and df[z] < N * .012}; out = []
    for t, ww in W.items():
        if t in done or any(t in d for d in (o, w)): continue
        h = [z for z in set(rare) if z in ww]; c = [z for z in name if z in ww]
        if len(h) >= 2 and c or (len(h) >= 1 and len(c) >= 2): out.append((len(h) * 2 + len(c), t))
    out = [z for z in out if not all(re.match(r'NET (?:fox-anim-|sv-[\w-]+-ssm)', p) or p.startswith('app@') and REP(int(p[4:])) for p in T[z[1]])]   # the two cartoons' connections and every report were read whole
    out.sort(reverse=True)
    if out and i >= int(sys.argv[1] if len(sys.argv) > 1 else 0):
        k += 1; print(f'\n#{i} {where} | {" ".join(gone)[:60]}\n  NEW {w[:200]}')
        for q, t in out[:3]: (t not in seen) and print('   ', q, sorted(T[t])[0], '|', t[:200]); seen.add(t)
print(len(C), 'corrections,', k, 'with something like it elsewhere')
