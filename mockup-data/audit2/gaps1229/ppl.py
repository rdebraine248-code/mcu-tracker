import sys; sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/acc')
from cmp import *
names=collections.defaultdict(set)
F=[f for f in d['files'] if f['k'] in 'AT']
allw=[set(nz(' '.join([f['n'] or '',f['id'].replace('-',' '),*f['al']])).split()) for f in F]
def castof(x):
    m=re.search(r'\n==\s*Cast\s*==(.*?)(\n==[^=]|\Z)',x,re.S); out=[]
    if not m: return out
    for l in m[1].split('\n'):
        if not l.startswith('*'): continue
        l=re.sub(r'<ref.*?(</ref>|/>)','',l); a=re.split(r'\bas\b',l,maxsplit=1)
        if len(a)<2: continue
        sm=' '.join(re.findall(r'<small>(.*?)</small>',a[1])); 
        for t,s in re.findall(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]',a[1]): out.append((t,s or t,sm))
    return out
def known(t,s):
    for q in (t.split('/')[0],s):
        w=set(nz(q).split())-{'mr','mrs','ms','dr','agent','doctor','officer','detective','captain','sergeant','general','professor'}
        if w and any(w<=a for a in allw): return True
    return False
def title_pages():
    for t in [x['t'] for x in d['T']]:
        f=re.sub(r'[^\w]+','_',t)
        yield t, SRC.get(f,'')
if __name__=='__main__':
    P={t:x for t,x in title_pages()}
    alias={'Spider-Man: Brand New Day':ex.get('Spider-Man: Brand New Day'),'The Punisher: One Last Kill':ex.get('The Punisher: One Last Kill'),'Avengers: Doomsday':ex.get('Avengers: Doomsday')}
    P.update({k:v for k,v in alias.items() if v})
    show=collections.defaultdict(lambda: collections.Counter())
    for t,x in P.items():
        for a in castof(x): show[t][a]+=1
    for s,E in ep.items():
        for n,x in E.items():
            for a in castof(x): show['['+s+']'][a]+=1
    tot=0
    for t,C in show.items():
        L=[a for a in C if not SKIP.search(a[2])]; m=[a for a in L if not known(a[0],a[1])]; tot+=len(m); print(f'{t}: {len(L)} cast, {len(m)} not found by name')
    json.dump({t:[[a[0],a[1],a[2],n] for a,n in C.items()] for t,C in show.items()},open(S+'cast.json','w')); print(tot)
