# Every live-action connection that tells more than one thing, less the 100 of SAMPLE_netep.json: python3 epjoin3.py PARTS [--write] -> SAMPLE_nea.json, neb ...  (whole shows stay together where they fit)
import json, re, sys, collections, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; P = H + '../../../network/src/prof/'; R = json.load(open(P + 'rel.json')); T = R['titles']; N = json.load(open(P + 'hub.json'))['nodes']; parts = int(sys.argv[1])
CART = r'X-Men: The|X-Men .97|Spider-Man \(1|Spectacular|Unlimited|Your Friendly|Marvel Zombies'
had = {(tuple(sorted(x['ids'])), x['title']) for x in json.load(open(H + 'SAMPLE_netep.json'))}; L = []; one = 0
for a, b, st in R['ties']:
    for i, x in enumerate(st):
        t = T[x[1]]
        if '#' not in t or re.search(CART, t) or (tuple(sorted((N[a][11], N[b][11]))), t) in had: continue
        if not (len(re.findall(r'[.!?](?: |$)', x[2])) > 1 or re.search(r', then | later | until |After ', x[2])): one += 1; continue
        L.append({'kind': 'connection', 'a': N[a][0], 'b': N[b][0], 'ids': [N[a][11], N[b][11]], 'title': t, 'text': x[2], 'a_card_says_of_b': x[3], 'b_card_says_of_a': x[4],
                  **({'stage_before': st[i - 1][2], 'its_title': T[st[i - 1][1]]} if i else {}), **({'stage_after': st[i + 1][2], 'after_title': T[st[i + 1][1]]} if i + 1 < len(st) else {})})
sh = lambda t: re.sub(r'( S[\d–S]+)?#.*', '', t); se = lambda t: t.split('#')[0]
L.sort(key=lambda x: (sh(x['title']), se(x['title']), int(x['title'].split('#')[1]))); c = collections.Counter(se(x['title']) for x in L); print(len(L), 'connections;', one, 'tell one thing'); [print('  ', n, t) for t, n in sorted(c.items())]
q = len(L) / parts; B = []; cum = 0
for t in sorted(c, key=lambda t: (sh(t), t)):   # seasons in order, cut where a part is full
    xs = [x for x in L if se(x['title']) == t]
    if not B or (len(B[-1]) + len(xs) / 2 > q and len(B) < parts): B.append([])
    B[-1] += xs
for j, b in enumerate(B):
    f = 'ne' + 'abcdefghijklmnop'[j]; print(f, len(b), list(dict.fromkeys(se(x['title']) for x in b)))
    if '--write' in sys.argv: [x.__setitem__('n', i + 1) for i, x in enumerate(b)]; json.dump(b, open(H + f'SAMPLE_{f}.json', 'w'), ensure_ascii=False, indent=1)
