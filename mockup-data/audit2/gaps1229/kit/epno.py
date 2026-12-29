# the app's own number for an episode: python3 epno.py "part of the title" [...]
import json, re, sys
M = '/home/user/mcu-tracker/mockup-data/'; V = json.load(open(M + 'episodes_verified.json'))['names']; B = json.load(open(M + 'episodes_b.json'))
S = {**{k: v for k, v in B.items()}, **V}; sq = lambda x: re.sub(r'[^a-z0-9]', '', re.sub(r'\bpart\s+(i{1,3}v?|iv|v)\b', lambda m: 'part' + str({'i': 1, 'ii': 2, 'iii': 3, 'iv': 4, 'v': 5}[m[1]]), str(x).lower().replace('&', 'and')))
for q in sys.argv[1:]:
    for t, L in S.items():
        if not isinstance(L, list): continue
        n = 0
        for s, E in enumerate(L if L and isinstance(L[0], list) else [L]):
            for e, x in enumerate(E):
                n += 1
                if isinstance(x, str) and sq(q) in sq(x): print(f'{t}: {x} = {n}' + (f' (season {s + 1}, {e + 1})' if len(L) > 1 and isinstance(L[0], list) else ''))
