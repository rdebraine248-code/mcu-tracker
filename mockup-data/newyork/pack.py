import json,glob,math,base64,zlib
import numpy as np
LA,LO=40.75333,-73.97666
R=[r for f in sorted(glob.glob('s*.json')) for r in json.load(open(f))]
def en(p): return ((p[0]-LO)*math.cos(math.radians(LA))*111320,(p[1]-LA)*111050)
# the grid's real bearing, from the walls themselves
H=np.zeros(900)
for r in R:
    c=[en(p) for p in r['the_geom']['coordinates'][0][0]]
    for a,b in zip(c,c[1:]):
        d=math.hypot(b[0]-a[0],b[1]-a[1])
        if d>8: H[int((math.degrees(math.atan2(b[0]-a[0],b[1]-a[1]))%90)*10)%900]+=d
B=(np.argmax(np.convolve(H,np.ones(5),'same')))/10; print('bearing',B)
s,c=math.sin(math.radians(B)),math.cos(math.radians(B))
def grid(p): x,y=en(p); return (x*c-y*s, x*s+y*c)   # v east, u uptown
def rdp(P,e):
    if len(P)<3: return P
    a,b=P[0],P[-1]; L=math.hypot(b[0]-a[0],b[1]-a[1]) or 1e-9
    ds=[abs((b[0]-a[0])*(a[1]-p[1])-(a[0]-p[0])*(b[1]-a[1]))/L if L>1e-6 else math.hypot(p[0]-a[0],p[1]-a[1]) for p in P[1:-1]]
    i=int(np.argmax(ds)); 
    if ds[i]<=e: return [a,b]
    return rdp(P[:i+2],e)[:-1]+rdp(P[i+1:],e)
def simp(P,e):
    P=P[:-1]; j=max(range(len(P)),key=lambda i:math.hypot(P[i][0]-P[0][0],P[i][1]-P[0][1])); return rdp(P[:j+1],e)[:-1]+rdp(P[j:]+[P[0]],e)[:-1]
def area(P): return sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))/2
OWN={'1036156':'chrysler','1015862':'esb'}   # drawn by hand, from references
out=[];own={};seen=set()
for r in R:
    if r.get('feature_code') not in ('2100','5100'): continue
    h=float(r.get('height_roof') or 0)*.3048; y=int(float(r.get('construction_year') or 1930))
    for poly in r['the_geom']['coordinates']:
        P=[grid(p) for p in poly[0]]; A=abs(area(P[:-1]))
        cx=sum(p[0] for p in P[:-1])/(len(P)-1); cy=sum(p[1] for p in P[:-1])/(len(P)-1)
        if not(-2200<cx<1350 and -1500<cy<1900) or h<7 or A<45: continue
        k=(round(cx),round(cy),round(h))
        if k in seen: continue
        seen.add(k)
        if r['bin'] in OWN: own[OWN[r['bin']]]=(cx,cy,h,A,min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P)); continue
        # 200 Park Avenue: Stark bought it
        if abs(cx)<45 and abs(cy)<40 and h>200: own['tower']=(cx,cy,h,A,min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P)); continue
        S=simp(P,1.6 if h>60 else 2.2)
        if len(S)<3: continue
        if area(S)<0: S=S[::-1]
        out.append((cx,cy,h,0 if y<1946 else 1 if y<1974 else 2,S))
print(len(out),'buildings',own); json.dump(own,open('own.json','w'))
out.sort(key=lambda b:(int(b[1]//80),b[0]))
D=bytearray()
def vi(n):
    n=int(round(n)); n=(n<<1)^(n>>31) if n<0 else n<<1
    while n>127: D.append(n&127|128); n>>=7
    D.append(n)
px=py=0; nv=0
for cx,cy,h,st,S in out:
    S=S[:62]; D.append(st<<6|len(S)); vi(h*2)
    for x,y in S:
        X,Y=round(x*2),round(y*2); vi(X-px); vi(Y-py); px,py=X,Y; nv+=1
z=zlib.compress(bytes(D),9); print('verts',nv,'raw',len(D),'deflated',len(z),'b64',len(z)*4//3)
open('city.bin','wb').write(D); open('city.b64','w').write(base64.b64encode(z).decode())
# streets: where nothing stands
from PIL import Image,ImageDraw
W,Hh=3550,3400; im=Image.new('L',(W,Hh)); d=ImageDraw.Draw(im)
for cx,cy,h,st,S in out: d.polygon([(x+2200,1900-y) for x,y in S],fill=min(255,int(40+h*.8)))
im.resize((W//3,Hh//3)).save('top.png'); A=np.array(im)>0
cov=A[700:2700].mean(0); av=[i-2200 for i in range(5,W-5) if cov[i]==cov[i-5:i+6].min() and cov[i]<.12]
g=[];
for a in av:
    if g and a-g[-1][-1]<8: g[-1].append(a)
    else: g.append([a])
print('avenues at v',[(round(np.mean(q)),len(q),round(float(cov[int(np.mean(q))+2200]),2)) for q in g])
cov=A[:,1400:3000].mean(1); st=[1900-i for i in range(5,Hh-5) if cov[i]==cov[i-5:i+6].min() and cov[i]<.35]
g=[]
for a in st:
    if g and abs(a-g[-1][-1])<8: g[-1].append(a)
    else: g.append([a])
print('streets at u',[round(np.mean(q)) for q in g])
