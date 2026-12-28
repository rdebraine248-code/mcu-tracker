# python3 build.py [3|4]: 3 is the third vote (nine of them again), its page in page3/; 4 the fourth (six, as signs)
# the second vote: three redrawn ideas for each emblem marked "Change it", beside the one now and its references. python3 build.py -> index.html (with ref/ and box/ beside it)
import json,os,sys
RN=(sys.argv[1:] or [''])[0]; R3=RN in('3','4'); PG='page'+RN+'/'
H=os.path.dirname(os.path.abspath(__file__))+'/'; R='/home/user/mcu-tracker/'
L=open(R+'index.html').read().split('\n'); src=next(l for l in L if l.startswith('const EMBLEMS = ')); E=json.JSONDecoder().raw_decode(src[src.index('{'):])[0]
I=json.load(open(H+({'3':'kit/round3.json','4':'kit/signs.json'}.get(RN,'kit/ideas1.json'))))
SAID=json.load(open(H+('said'+RN+'.json'))); CAP=json.load(open(H+'captions.json'))
lay=lambda v:[{a:b for a,b in l.items()} for l in v]
D=[]
for k,(n,s) in SAID.items():
    now=dict(g=E[k]['g'],l=lay(E[k]['l']))
    if k=='xmen': now.update(why='Yes, it is the real one: the yellow ring and the X, from the films\' own mark.',ref=['foxl'])
    D.append(dict(k=k,n=n,s=s,o=[now]+[dict(n=e['n'],g=e['g'],l=lay(e['l']),why=e['why'],ref=[r for r in e['ref'].split(',') if r!='bwseal']) for e in I.get(k,[])]))
U=sorted({r for d in D for o in d['o'] for r in o.get('ref',[])}); miss=[u for u in U if u not in CAP or not os.path.exists(H+'ref/'+u+'.jpg')]; assert not miss,miss
N=sum(len(d['o'])>1 for d in D)
t=open(H+'page.src.html').read().replace('/*DATA*/',json.dumps(dict(D=D,R={u:CAP[u] for u in U}),separators=(',',':'),ensure_ascii=False).replace('</','<\\/')).replace('{{N}}',str(N))
t=t.replace("'emblem-ideas-1'","'emblem-ideas-"+RN+"'").replace('Three redrawn ideas for each emblem',{'3':'A third round of ideas for the last nine emblems','4':'The last six emblems, drawn as signs'}[RN]) if R3 else t
assert '\u2014' not in t; os.makedirs(H+PG,exist_ok=True); open(H+PG+'index.html','w').write(t); print(len(D),N,len(t)//1024,'KB')

import base64,glob,io
from PIL import Image
for f,q in (('ref',78),('box',72)):
    o={}
    for p in sorted(glob.glob(H+f+(RN if f=='box' else '')+'/*.jpg')):
        k=os.path.basename(p)[:-4]
        if f=='ref' and k not in U: continue
        z=io.BytesIO(); im=Image.open(p); im.thumbnail((760,380) if f=='box' else (420,300)); im.save(z,'WEBP',quality=q,method=6); o[k]=base64.b64encode(z.getvalue()).decode()
    open(H+PG+f+'.js','w').write('(window.IM=window.IM||{}).'+f+'='+json.dumps(o,separators=(',',':'))+';window.gotPics&&gotPics("'+f+'");'); print(f,len(o),os.path.getsize(H+PG+f+'.js')//1024,'KB')
