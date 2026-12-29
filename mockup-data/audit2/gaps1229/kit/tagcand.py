import json,re,collections,sys
MD='/home/user/mcu-tracker/mockup-data/'; D=json.load(open('dump.json')); ET=json.load(open(MD+'ep_tags.json'))['st']; at=json.load(open(MD+'at_case.json'))
sys.path.insert(0,MD+'audit2/gaps1229/places')
src=open(MD+'audit2/gaps1229/places/places.py',encoding='utf8').read().split('\nJ = lambda')[0]; g={'__file__':MD+'audit2/gaps1229/places/places.py'}; exec(src,g)
E=[]
for m,i,n,r,a,e in g['N']:
    for x in e: E.append((f'{i}|{m}|' if m in('earth','multi') else f'{i}|uni|{m}',x))
for m,i,e in g['A']:
    if i.startswith('EARTH'): i={'EARTH-65B':'u-e65','EARTH-828':'e828'}[i]
    for x in e: E.append((f'{i}|{m}|' if m in('earth','multi') else f'{i}|uni|{m}',x))
for w,(k,M) in {**g['W'],'f':('noir-fr',g['FR']['noir-fr'])}.items():
    for q in M['places']:
        if isinstance(q[4],str): continue
        for x in q[4]:
            if len(x)>1: E.append((f'{q[0]}|uni|{k}',x))
S=collections.defaultdict(list)
for f in D['files']:
    if f['k'] not in 'AT': continue
    n=collections.Counter(); T=ET.get(f['k']+':'+f['id'],{})
    for j,s in enumerate(f['steps']):
        t=s[4] or ''; i=n[t]; n[t]+=1; S[t].append((T.get(f'{t}|{i}',0) or 0,f"{f['k']}:{f['id']}:{j}",s[1],f['n']))
def fam(t): return [u for u in S if u==t or re.sub(r' S\d.*','',u)==t]
if __name__=='__main__':
    n=0
    for key,x in E:
        t,_,ep=x[0].partition('#'); ep=int(ep or 0)
        L=[s for u in fam(t) for s in S[u] if (not ep or s[0]==ep or (s[0]==0))]
        W={w for w in re.findall(r"[A-Z][a-z]+",x[2]+' '+x[1]) if w not in('The','And','In','On','At','With')}
        L=[s for s in L if s[0]==ep and ep or len(W&set(re.findall(r"[A-Z][a-z]+",s[2]+' '+s[3])))>=2]
        print(f'## {key} {x[0]}: {x[2][:90]}'); n+=len(L)
        for s in L[:14]: print('  ',s[1],'T' if s[1] in at and at[s[1]].get('at') else '',s[2][:130])
    print(n)
