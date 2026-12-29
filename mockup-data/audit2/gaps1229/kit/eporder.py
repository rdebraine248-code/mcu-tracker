# "In episode N," entries that run backwards inside one show on one file. python3 eporder.py ATLAS_DUMP.json [OLDER.json]: with an older dump, only the ones that are new
import json, re, sys
def back(p):
    o = set()
    for k, v in json.load(open(p)).items():
        last = {}
        for x in v:
            m = re.match(r'In episode (\d+)', x[0]); e = int(m[1]) if m else None
            if e is None: continue
            if e < last.get(x[1], 0): o.add((k, x[1], e, x[0][:90]))
            last[x[1]] = max(e, last.get(x[1], 0))
    return o
a = back(sys.argv[1]); b = back(sys.argv[2]) if len(sys.argv) > 2 else set(); print(len(a), 'run backwards,', len(a - b), 'new'); [print('  ', *x) for x in sorted(a - b)[:40]]
