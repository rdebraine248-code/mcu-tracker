# Every line of the logs that no reader has had, each once, the lines of one title together: python3 wholelogs.py PARTS -> SAMPLE_logsa.json, b ...
import json, sys, re
S = '/tmp/claude-0/s/012384828940/scratchpad/'; A = json.load(open(S + 'all.json')); parts = int(sys.argv[1]); had = {(x.get('title'), x['text']) for x in json.load(open('SAMPLE_logs.json'))}; o = {}
for k, v in A['log'].items():
    for t, x, *_ in v.get('story', []):
        if x and (t, x) not in had: o.setdefault((t, x), []).append(str(A['box'].get(k, k)))
s = open('../../../../index.html', encoding='utf8').read(); first = {}
for t, _ in o: first.setdefault(t, len(first))
L = [{'kind': 'log', 'logs': b, 'title': t, 'text': x} for (t, x), b in sorted(o.items(), key=lambda z: first[z[0][0]])]; tot = sum(len(x['text']) for x in L); print(len(L), 'lines of', len(first), 'titles')
B = [[]]; n = 0
for i, x in enumerate(L):
    if n > tot / parts and L[i - 1]['title'] != x['title'] and len(B) < parts: B.append([]); n = 0
    B[-1].append(x); n += len(x['text'])
for j, b in enumerate(B):
    for i, x in enumerate(b): x['n'] = i + 1
    json.dump(b, open(f'SAMPLE_logs{"abcdef"[j]}.json', 'w'), ensure_ascii=False, indent=1); print('logs' + 'abcdef'[j], len(b), 'lines,', len({x['title'] for x in b}), 'titles', '|', b[0]['title'], 'to', b[-1]['title'])
