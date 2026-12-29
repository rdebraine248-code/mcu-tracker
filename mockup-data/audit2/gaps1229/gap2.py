import sys; sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/acc')
from gap import *
col=[f for f in d['files'] if f['k']=='C' and f['n']]
STOP=set('iron man captain america the and new york city of tony stark steve rogers thor asgardian vibranium suit armor armour armors uniform mark universe building house apartment residence office headquarters facility base station'.split())
def st(w): return w[:-1] if len(w)>4 and w.endswith('s') else w
cols=[(f['n'],set(st(w) for w in nz(' '.join([f['n'],f['id'].replace('-',' '),*f['al']])).split())) for f in col]
allc=' '.join(nz(json.dumps(f,ensure_ascii=False)) for f in col)
def near(nm):
    a=set(st(w) for w in nz(nm).split())
    if not a: return None
    b=None
    for n,ws in cols:
        i=a&ws; sc=len(i)/len(a) if (i-STOP) else 0
        if sc>=.5 and (not b or sc>b[0]): b=(sc,n)
    return b
for kind,names in [('ITEMS',('Items','Weapons')),('VEH',('Vehicles',))]:
    C=gather(names); out=[]
    for k,v in C.items():
        if not v[0] or 'WPS' in k or k.startswith('{{'): continue
        t={n.split(':')[0] if ': ' in n else n for n in v[0]}
        if near(k): continue
        inn=nz(k) in allc
        out.append((len(t),len(v[0]),k,'~' if inn else '',sorted(t)[0][:22]))
    out.sort(key=lambda r:(-r[0],-r[1])); print(kind,len(out)); json.dump(out,open(S+kind+'2.json','w'))
    print('; '.join(f'{r[2]}{r[3]} {r[0]}/{r[1]}'+(f' [{r[4]}]' if r[0]==1 else '') for r in out if r[0]>1 or r[1]>2))
