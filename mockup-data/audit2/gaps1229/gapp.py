import sys; sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/acc')
from gap import *
ptext=nz(' '.join(p['raw']+' '+p['n'] for p in d['pl'])+json.dumps(d['dc'],ensure_ascii=False)+json.dumps(d.get('uni'),ensure_ascii=False)); stx=nz(' '.join(s[1] for f in d['files'] for s in f['steps']))
W=set(ptext.split()); G=set('new york city house apartment residence office headquarters building facility base station street avenue room center park bridge school hospital club bar restaurant universe county island north south east west town tower lab laboratory store shop'.split())
C=gather(('Locations',)); out=[]
for k,v in C.items():
    if not v[0] or 'WPS' in k: continue
    n=nz(k)
    if not n or n in ptext: continue
    w=[x for x in n.split() if x not in G]
    if w and all(x in W for x in w) and len(w)>1: continue
    t={x.split(':')[0] if ': ' in x else x for x in v[0]}
    out.append((len(t),len(v[0]),k,'~' if n in stx else '',v[3].split(' > ')[-1],sorted(t)[0][:16]))
out.sort(key=lambda r:(-r[0],-r[1])); print(len(C),'places,',len(out),'not in the Atlas text'); json.dump(out,open(S+'PLACES2.json','w'))
print('; '.join(f'{r[2]}{r[3]} <{r[4]} {r[0]}/{r[1]}' for r in out if r[0]>2 or r[1]>5))
