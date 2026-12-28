# the emblem vote: every insignia in the app, large, small and in place, with Keep / Change it and a note. python3 build.py -> page/index.html (+ page/box/*.jpg from shots.js)
import json,re,sys
R='/home/user/mcu-tracker/'; L=open(R+'index.html').read().split('\n')
src=next(l for l in L if l.startswith('const EMBLEMS = ')); E=json.JSONDecoder().raw_decode(src[src.index('{'):])[0]
U={r['k']:r for r in json.load(open(sys.argv[1]))}
EGG={'avengers':['Everybody\'s home','Endgame'],'arc':['Assemble'],'shield':['Assemble','The shield'],'mjolnir':['Assemble','The ceiling'],'hourglass':['Assemble'],'hawkeye':['Assemble'],'gamma':['Assemble'],'eagle':['Level 7'],'skull':['Penny and dime']}
D=[]
for k,v in E.items():
    u=U[k]; n=len(u['files']); r=len(u['rep']); w=[u['bx'][0]+"'s page" if not u['bx'][0].endswith('s') else u['bx'][0]+"' page"]
    if n: w.append(f"{n} character file{'s' if n>1 else ''}")
    if r: w.append(f"{r} field report{'s' if r>1 else ''}")
    e=EGG.get(k,[]); 
    if e: w.append('egg'+('s' if len(e)>1 else '')+': '+', '.join(e))
    if k=='eagle': w.append('the opening')
    D.append(dict(k=k,n=u['bx'][0],w=w,g=v['g'],l=[{a:b for a,b in l.items()} for l in v['l']]))
H=open(R+'mockup-data/emblems/page.src.html').read().replace('/*DATA*/',json.dumps(D,separators=(',',':')).replace('</','<\\/')).replace('{{N}}',str(len(D)))
open(R+'mockup-data/emblems/page/index.html','w').write(H); print(len(D),len(H))
