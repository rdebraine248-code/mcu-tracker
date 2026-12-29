import sys,json,collections,re; sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/acc')
from cmp import *
MCU=[t for t in SRC if not re.match(r'(X_Men|Blade|Spider_Man_(1994|1967|Unlim|2002|Beyond|Across|Into)|Elektra|Daredevil_2003|Deadpool$|Logan|Venom|The_Wolverine|Dark_Ph|The_New_M|Morbius|Madame|Kraven|Fantastic_Four_(2005|Rise)|The_Amazing|The_Spect|Spider_Noir|Avengers_Secret|Cloak|Inhumans$)',t)]
pages=[]
SHOWS=set(ep)-{'Helstrom','WHIH Newsfront'}
for f in MCU:
    if secs(SRC[f]): pages.append((f.replace('_',' '),secs(SRC[f])))
for k,x in ex.items():
    if secs(x): pages.append((k,secs(x)))
for s in SHOWS:
    for t,x in ep[s].items(): pages.append((s+': '+t,secs(x)))
json.dump(pages,open(S+'pages.json','w')); print(len(pages),'title and episode pages with lists')
seen={}
for n,p in pages: seen[n]=1
def gather(names):
    C=collections.defaultdict(lambda: [set(),set(),'',''])
    for n,p in pages:
        for k,L in p.items():
            if k in names:
                stack=[]
                for dep,nm,nm2,sm in L:
                    stack=stack[:dep-1]+[nm]; e=C[nm]; e[3]=' > '.join(stack[-3:-1]); e[2]=e[2] or nm2
                    (e[1] if SKIP.search(sm) else e[0]).add(n)
    return C
if __name__=='__main__':
    col=[f for f in d['files'] if f['k']=='C' and f['n']]; ctext=' | '.join(nz(' '.join([f['n'],f['id'].replace('-',' '),*f['al']])) for f in col); csteps=' | '.join(nz(s[1]) for f in d['files'] for s in f['steps'])
    ptext=' | '.join(nz(p['raw']) for p in d['pl'])
    def hit(nm,txt):
        a=nz(nm); 
        if not a: return True
        if a in txt: return True
        w=[x for x in a.split() if len(x)>2]; return False
    for kind,names,txt in [('ITEMS',('Items','Vehicles','Weapons'),ctext),('PLACES',('Locations',),ptext)]:
        C=gather(names); rows=[(len({n.split(':')[0] if ': ' in n else n for n in v[0]}),len(v[0]),k,v[3],sorted(v[0])[:3]) for k,v in C.items() if v[0]]
        miss=[r for r in rows if not hit(r[2],txt)]; print(f'\n=== {kind}: {len(rows)} really appear, {len(rows)-len(miss)} matched by name, {len(miss)} not'); miss.sort(reverse=True)
        json.dump(miss,open(S+kind+'.json','w'))
        for r in miss[:110]: print(r[0],r[1],r[2],'<',r[3][:50],'|', 'in a record' if hit(r[2],csteps) else '')
