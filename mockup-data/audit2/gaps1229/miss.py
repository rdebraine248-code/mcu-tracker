import sys,json,re; sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/acc')
from ppl import *
c=json.load(open(S+'cast.json')); base=lambda t: re.sub(r'(?: S\d.*|#.*| \(One-Shot\))$','',re.sub(r'#.*','',t))
idx=collections.defaultdict(list)
for f in F:
    if f['grp'] or not f['n']: continue
    for w in {nz(x) for x in [f['n'],*f['al']]}: 
        if w: idx[w].append(f)
ALLT={base(t['t']) for t in d['T']}
tl={}
for t in c:
    b=base(t.strip('[]')); C=tl.setdefault(b,collections.Counter())
    for a in c[t]:
        if SKIP.search(a[2]) or re.search('voice|archive|disguis|uncredit|young|deleted|past|corpse|body',a[2],re.I) or '/' in a[0] or 'List of' in a[0] or '(' in a[0]: continue
        C[(a[0],a[1])]+=a[3]
out=[]
for b,C in tl.items():
    if b not in ALLT or b in('Spider-Man 2','Spider-Man 3','Blade','Helstrom'): continue
    for (p,s),n in C.items():
        fs=[]
        for q in [p,*s.split('/')]: fs+=idx.get(nz(q),[])
        if not fs: continue
        T={base(str(x[0])) for f in fs for x in f['steps']}
        if b not in T: out.append((b,p,n))
print(len(out)); print('; '.join(f'{p} | {b} ({n})' for b,p,n in out))
