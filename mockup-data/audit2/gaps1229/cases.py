# Puts the new people and objects on the case reports they belong to (cases.json: {"dc-id": {"who": [[id, "A"|"T"]...], "obj": [ids], "tm": [[id, "A"|"T"]...]}}).
# Safe to run again: each report's lists start from how they stood before this work (commit BASE). Run after merge.py (it checks every id).
import json, os, re, subprocess
BASE = '33c1f7b'; H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = H + '../../../'; P = R + 'index.html'
was = subprocess.run(['git', 'show', f'{BASE}:index.html'], capture_output=True, cwd=R, check=True).stdout.decode('utf8'); s = open(P, encoding='utf8').read()
C = json.load(open(H + 'cases.json')); D = json.load(open(os.environ['DUMP']) if os.environ.get('DUMP') else __import__('gzip').open(os.path.dirname(os.path.abspath(__file__)) + '/kit/dump_base.json.gz', 'rt', encoding='utf8')); have = {(f['k'], f['id']) for f in D['files']}
af = json.load(open(R + 'mockup-data/answers_fix.json')); have |= {(k, x['add']['id']) for k in 'ATC' for x in af[k] if x.get('q') == 'gaps1229'}
row = lambda t, i: re.search(r'^  \{ id: "' + re.escape(i) + r'",.*$', t, re.M); bad = []; n = 0
def tail(line):   # the three lists that close a report
    m = re.search(r'who: (\[.*?\]), tm: (\[.*?\]), obj: (\[[^\]]*\])', line); return m, [json.loads(m[k]) for k in (1, 2, 3)]
for i in re.findall(r'^  \{ id: "(dc-[^"]+)"', was, re.M):
    a, b = row(was, i), row(s, i)
    if not b: bad.append(f'{i} is gone'); continue
    m0, L = tail(a[0]); m1, _ = tail(b[0]); new = C.get(i, {})
    for j, k in enumerate(('who', 'tm', 'obj')):
        for x in new.get(k, []):
            key = ('C', x) if k == 'obj' else (x[1], x[0])
            if key not in have: bad.append(f'{i}: no file {key}')
            elif x not in L[j]: L[j].append(x); n += 1
    t = 'who: %s, tm: %s, obj: %s' % tuple(json.dumps(x, ensure_ascii=False) for x in L)
    if t != m1[0]: s = s[:b.start()] + b[0][:m1.start()] + t + b[0][m1.end():] + s[b.end():]
bad += [f'no report {i}' for i in C if not row(was, i)]
open(P, 'w', encoding='utf8').write(s); print(n, 'added to', len(C), 'reports;', len(bad), 'problems'); [print(' ', b) for b in bad]
