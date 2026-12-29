# The rest of the live-action "In episode N," entries that tell more than one thing (epjoin.py took the likeliest; so many were wrong that all are read): python3 epjoin2.py PARTS -> SAMPLE_epc.json, epd ...
import json, re, sys, collections
S = '/tmp/claude-0/s/012384828940/scratchpad/'; A = json.load(open(S + 'at6.json')); NM = {f['k'] + ':' + f['id']: f['n'] for f in json.load(open(S + 'acc/dump.json'))['files']}; parts = int(sys.argv[1])
had = {(x['file'], x['text']) for k in 'ab' for x in json.load(open(f'SAMPLE_ep{k}.json'))} | {(x['file'], x['text']) for x in json.load(open('SAMPLE_records.json'))}
one = 0; L = []
for k, v in A.items():
    for i, x in enumerate(v):
        m = re.match(r'In episode (\d+),', x[0])
        if not m or re.search('X-Men|Spider-Man|Unlimited|Marvel Zombies|WHIH|I Am Groot|VisionQuest', x[1]) or (k, x[0]) in had: continue
        b = x[0][m.end():]
        if not re.search(r', (?:and|but|then|until|who|whom|where|while|when)\b| and (?:\w+ )?(?:\w+s|is|has)\b| until | but | when | while |, \w+s\b', b): one += 1; continue
        L.append({'kind': 'record', 'file': k, 'name': NM.get(k, k), 'title': x[1], 'text': x[0], 'status': x[2], 'holder': x[3], **({'entry_before': v[i - 1][0], 'its_title': v[i - 1][1]} if i else {}), 'ep': int(m[1])})
L.sort(key=lambda x: (x['title'], x['ep'])); c = collections.Counter(x['title'] for x in L); print(len(L), 'entries;', one, 'tell one thing;', c.most_common())
if '--write' in sys.argv:
    q = -(-len(L) // parts)
    B = [[]]
    for i, x in enumerate(L):
        if len(B[-1]) >= q and (L[i - 1]['title'] != x['title'] or L[i - 1]['ep'] != x['ep']) and len(B) < parts: B.append([])
        B[-1].append(x)
    for j, b in enumerate(B):
        f = 'ep' + 'cdefgh'[j]; [x.__setitem__('n', i + 1) for i, x in enumerate(b)]; json.dump(b, open(f'SAMPLE_{f}.json', 'w'), ensure_ascii=False, indent=1); print(f, len(b), list(dict.fromkeys(x['title'] for x in b)), 'ends at', b[-1]['ep'])
