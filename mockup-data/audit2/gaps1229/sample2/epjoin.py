# Live-action entries that may join two episodes under one number, for a read of that one question: python3 epjoin.py -> SAMPLE_epa.json, SAMPLE_epb.json (the cartoons were read whole)
import json, re, glob
S = '/tmp/claude-0/s/012384828940/scratchpad/'; A = json.load(open(S + 'at3.json')); NM = {f['k'] + ':' + f['id']: f['n'] for f in json.load(open(S + 'acc/dump.json'))['files']}
SIG = re.compile(r"\blater\b|, then\b|\. Then\b|\balso\b|\bafterwards?\b|\bEventually\b|\bmonths\b|\bWeeks\b", re.I); L = []
for k, v in A.items():
    for i, x in enumerate(v):
        m = re.match(r'In episode (\d+),', x[0])
        if not m or re.search('X-Men|Spider-Man|Unlimited|VisionQuest', x[1]): continue
        b = x[0][m.end():]
        if SIG.search(b) or re.search(r'[.!?] [A-Z]', b): L.append({'kind': 'record', 'file': k, 'name': NM.get(k, k), 'title': x[1], 'text': x[0], 'status': x[2], 'holder': x[3], **({'entry_before': v[i - 1][0], 'its_title': v[i - 1][1]} if i else {}), 'ep': int(m[1])})
big = [x for x in L if re.search('S.H.I.E.L.D|What If|Agent Carter|Agatha|Wanda|Zombies|Hulk|Falcon|Loki', x['title'])]; rest = [x for x in L if x not in big]
for f, B in (('epa', big), ('epb', rest)):
    B.sort(key=lambda x: (x['title'], x['ep'])); [x.__setitem__('n', i + 1) for i, x in enumerate(B)]; json.dump(B, open(f'SAMPLE_{f}.json', 'w'), ensure_ascii=False, indent=1); print(f, len(B), sorted({x['title'] for x in B}))
