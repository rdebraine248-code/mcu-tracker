# python3 atdiff.py before.json after.json: what changed in the files' entries between two builds (nothing that was there may lose its place, case, order or words)
import json, sys, collections
a, b = (json.load(open(p)) for p in sys.argv[1:3]); c = collections.Counter(); bad = []
for k, L in a.items():
    M = b.get(k)
    if M is None: bad.append('file gone: ' + k); continue
    i = 0
    for x in L:
        j = next((j for j in range(i, len(M)) if M[j][0] == x[0] and M[j][1] == x[1]), None)
        if j is None: c['reworded or moved'] += 1; print('  not as it was:', k, '|', x[0][:110]); continue
        c['added entry'] += j - i; i = j + 1; y = M[j]
        if x[2:4] != y[2:4]: bad.append(f'{k}: status {x[2:4]} -> {y[2:4]} | {x[0][:60]}')
        if set(x[4]) - set(y[4]) or set(x[5]) - set(y[5]): bad.append(f'{k}: lost {set(x[4])-set(y[4])} {set(x[5])-set(y[5])} | {x[0][:60]}')
        c['new place'] += len(set(y[4]) - set(x[4])); c['new case'] += len(set(y[5]) - set(x[5])); c['same entry'] += 1
    c['added entry'] += len(M) - i
c['new file'] = len(set(b) - set(a)); print(dict(c)); print(len(bad), 'problems'); [print(' ', x) for x in bad[:30]]
