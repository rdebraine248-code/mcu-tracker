# fourth round (28 December 2026): the hammer put right, and Fury and the incursions as signs, no faces. Run: python3 signs.py -> signs.json
import sys,os,json,math; K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,K)
from trace import *
I={}; N=1280; yy,xx=np.mgrid[:N,:N]
E={k:v[0] for k,v in json.load(open('/tmp/claude-0/s/748672197122/scratchpad/e3/emb.json')).items()} if os.path.exists('/tmp/claude-0/s/748672197122/scratchpad/e3/emb.json') else {}
STEEL='linear-gradient(160deg,#FFFFFF 0%,#D5DCE4 42%,#7E8996 100%)'
def add(k,n,g,l,ref,why): I.setdefault(k,[]).append(dict(n=n,g=g,l=[dict(zip(('d','b','t','m'),x)) for x in l],ref=ref,why=why)); print(k,n,sum(len(x[0]) for x in l))
def curve(P,closed=False,n=24):   # a smooth line through the points
    P=[np.array(p,float) for p in P]; m=len(P); o=[]; g=lambda i:P[i%m] if closed else P[max(0,min(m-1,i))]
    for i in range(m if closed else m-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for s in range(n): t=s/n; o.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    if not closed: o.append(tuple(P[-1]))
    return o
def C(): return Canvas()
def clip(c,r,cx=32,cy=32): c.m[np.hypot(xx/20-cx,yy/20-cy)>r]=0; return c
def inside(c,o): c.m[o.m==0]=0; return c
def minus(c,o): c.m[o.m>0]=0; return c
def rect(x0,y0,x1,y1): return poly((x0,y0),(x1,y0),(x1,y1),(x0,y1))
# ---------- the hammer. Measured off the prop: the head is 1 wide and .55 high, the grip is as long as the head is wide, the strap is one long flat loop out of the pommel, the knotwork sits in the slanted ends
def knotpath(r,cx,cy):
    a=img('thor'); al=a[:,:,3]>128; wh=al&(hsv(a)[:,:,2]>128); n,l=cv2.connectedComponents(1-np.pad(al.astype(np.uint8),2),connectivity=4); sol=(l!=l[0,0])[2:-2,2:-2]; return path(wh,T(bbox(sol),r=r,c=(cx,cy)),turd=60,opt=1.2)
def hammer():
    x0,x1,y0,y1=15.4,48.6,.9,19.0; e=5.8; b=2.6; l=[]; cx=32
    lo=curve([(30.4,49.6),(29.7,50.2),(30.6,57.6),(33.4,61.2),(37.4,62.9),(40.6,61.6),(40.4,58.4),(37.8,55.2),(35.2,52.6),(33.6,49.6)])
    c=C(); c.line(lo,2.0); l.append((c.d(turd=5),'#5A3420')); c=C(); c.line(lo[len(lo)//2-14:],1.5); l.append((c.d(turd=5),'#8E5C3C'))
    l.append((poly((29.5,18.6),(34.5,18.6),(34.5,50.2),(29.5,50.2)),'#7A4A32')); l.append((poly((29.5,18.6),(31.1,18.6),(31.1,50.2),(29.5,50.2)),'#96644A'))
    c=C()
    for y in np.arange(19.9,46.4,2.6): c.line([(29.3,y),(32,y+1.7),(34.7,y)],.62)
    c.m[:, :int(29.5*20)]=0; c.m[:,int(34.5*20):]=0; l.append((c.d(turd=5,opt=1),'#2E1A10')); l.append((poly((29.1,47.4),(34.9,47.4),(34.9,50.6),(29.1,50.6)),'#5A3420')); l.append((rect(29.1,47.4,34.9,48),'#2E1A10'))
    H=[(x0+3.4,y0),(x1-3.4,y0),(x1,y0+3.2),(x1,y1-3.2),(x1-3.4,y1),(x0+3.4,y1),(x0,y1-3.2),(x0,y0+3.2)]; l.append((poly(*H),'#3E4854'))
    k=.5; fx0,fx1,fy0,fy1=x0+e,x1-e,y0+b,y1-b
    l.append((poly((x0+3.6,y0+k),(x1-3.6,y0+k),(fx1,fy0),(fx0,fy0)),'#EDF1F5')); l.append((poly((x0+3.6,y1-k),(x1-3.6,y1-k),(fx1,fy1),(fx0,fy1)),'#7D8894'))
    l.append((poly((x0+k,y0+3.4),(x0+3.4,y0+k),(fx0-.3,fy0),(fx0-.3,fy1),(x0+3.4,y1-k),(x0+k,y1-3.4)),'#AEB8C3')); l.append((poly((x1-k,y0+3.4),(x1-3.4,y0+k),(fx1+.3,fy0),(fx1+.3,fy1),(x1-3.4,y1-k),(x1-k,y1-3.4)),'#8D98A4'))
    l.append((rect(fx0,fy0,fx1,fy1),'#CDD5DD'))
    # knotwork, three strands plaited, in the dark panel at each end
    pan=C(); kn=C()
    for s in(-1,1):
        q=cx+s*((x1-x0)/2-e/2-.15); w=2.0; P=[(q-w,fy0+1.0),(q+w,fy0+1.0),(q+w,fy1-1.0),(q-w,fy1-1.0)]; pan.poly(P); ys=np.linspace(fy0+1.5,fy1-1.5,90)
        for ph in(0,2.094,4.189): kn.line([(q+1.35*math.sin((y-fy0)*1.62+ph),y) for y in ys],.42)
    l.append((pan.d(turd=5),'#1D242D')); l.append((kn.d(turd=5,opt=1),'#C3CCD6'))
    c=C(); c.line([(fx0,fy1-1.5),(25,fy1-1.5),(26.4,fy1-2.9),(37.6,fy1-2.9),(39,fy1-1.5),(fx1,fy1-1.5)],.38); l.append((c.d(turd=5),'#5C6773'))
    c=C(); r=np.random.RandomState(4)
    for _ in range(13): x,y=r.uniform(fx0+1,fx1-3.4),r.uniform(fy0+.8,fy1-3.6); d=r.uniform(1.2,3); c.line([(x,y),(x+d,y-d*.42)],.16)
    l.append((c.d(turd=1),'#AEB8C3')); l.append((knotpath(4.8,32,8.0),'#4A5663')); return l
add('mjolnir','The hammer, put right',"rgba(170,215,255,.7)",hammer(),'mjol,thor',"Measured off the real one. The grip is as long as the head is wide, the strap is one long loop out of the end, and the carving runs down both ends of the head.")
import re
def sc(d,k,cx,cy,ox=32,oy=32):
    o=[]
    for c,a in re.findall(r'([MLCZ])([^MLCZ]*)',d): n=[float(v) for v in re.findall(r'-?[\d.]+',a)]; o.append(c+' '.join(f(cx+(v-ox)*k) if i%2==0 else f(cy+(v-oy)*k) for i,v in enumerate(n)))
    return ''.join(o)
def mask(d):
    c=C(); P=[]; cur=None
    for q,a in re.findall(r'([MLCZ])([^MLCZ]*)',d):
        n=[float(v) for v in re.findall(r'-?[\d.]+',a)]; pts=list(zip(n[::2],n[1::2]))
        if q=='M': cur=list(pts); P.append(cur)
        elif q=='L': cur+=pts
        elif q=='C':
            for i in range(0,len(pts),3):
                a0,b0,c0,d0=cur[-1],*pts[i:i+3]; cur+=[tuple((1-t)**3*a0[z]+3*(1-t)**2*t*b0[z]+3*(1-t)*t*t*c0[z]+t**3*d0[z] for z in(0,1)) for t in np.linspace(.1,1,10)]
    cv2.fillPoly(c.m,[c.p(p) for p in P],1,cv2.LINE_8,4); return c
# ---------- Fury
eag=[x for x in E['eagle']['l']] if E else []
def eaglehead():
    R=26.6; G=clip(C().poly([(0,0),(64,0),(64,64),(0,64)]),R)
    H=curve([(13.5,40),(14.6,28),(19.2,18.6),(27,13.2),(35.5,12.6),(42.4,15.8)],n=20)+curve([(42.4,15.8),(48.6,18.0),(53.0,22.6),(54.4,28.6),(53.2,34.6)],n=20)+curve([(53.2,34.6),(50.4,30.6),(46.2,29.6),(42.6,31.4)],n=16)+[(40.2,35.2),(43.6,41.2),(39.6,41.8),(43.4,48.4),(38.8,48.6),(41.8,60),(8,60),(5,47)]
    h=C().poly(H); 
    for P in ([(3,46.4),(20.5,37.6),(21.8,39.4),(3,50.4)],[(6,55),(24.5,44.6),(25.6,46.6),(8,59)],[(15,62),(29.2,51.4),(30.4,53.2),(20,63)]): h.poly(P,0)
    inside(h,G); beak=C().poly(curve([(42.4,15.8),(48.6,18.0),(53.0,22.6),(54.4,28.6),(53.2,34.6)],n=20)+curve([(53.2,34.6),(50.4,30.6),(46.2,29.6),(42.6,31.4)],n=16)+[(40.4,24)]); inside(beak,h)
    s=C().line([(6,31.8),(34,22.0),(43,10.4)],2.5); inside(s,h); pt=curve([(28.8,20.0),(35.4,17.2),(42.2,18.2),(43.0,23.8),(39.4,29.4),(34.6,30.6),(30.2,27.0)],closed=True,n=14); pe=C().poly(pt); pe.line(pt,1.5,closed=True); 
    return [(circ(29.4),STEEL),(circ(R),'#0C121B'),(h.d(turd=5,opt=.8),'linear-gradient(150deg,#FFFFFF 0%,#D4DBE4 40%,#8D98A9 100%)'),(beak.d(turd=5,opt=.8),'linear-gradient(170deg,#C5CEDA 0%,#7C899B 100%)'),(s.d(turd=5),'#0C121B'),(pe.d(turd=5),'#E6EBF1'),(C().poly(pt).d(turd=5),'#0C121B')]
add('fury','The eagle, patched',"rgba(170,190,220,.5)",eaglehead(),'shieldlogo,furyposter',"S.H.I.E.L.D.'s eagle, wearing his patch. No face: the agency and the man in one sign.")
def split():   # the strap runs corner to corner; his first agency over it, the one he built after under it
    sb=json.load(open(K+'/ideas1.json'))['fury'][1]['l'][0]['d']; up=clip(C().poly([(0,0),(64,0),(64,6.2),(0,50.2)]),26.6); dn=clip(C().poly([(64,13.8),(64,64),(0,64),(0,57.8)]),26.6)
    e=inside(mask(sc(eag[1]['d'],.98,32,32)),up); q=inside(mask(sc(sb,1.0,32,32)),dn); s_=clip(C().poly([(0,48.4),(64,4.4),(64,15.6),(0,59.6)]),26.6); ed=C().line([(0,50),(64,6)],.4); ed.line([(0,58),(64,14)],.4); clip(ed,26.6)
    pt=[(32+(x-32)*.40,32.6+(y-32)*.40) for x,y in PT]; o=C().poly(pt); o.line(pt,1.5,closed=True)
    return [(circ(29.4),STEEL),(up.d(turd=5),'#131C2A'),(dn.d(turd=5),'#1A3150'),(e.d(turd=5,opt=.8),'linear-gradient(150deg,#FFFFFF 0%,#D4DBE4 40%,#8D98A9 100%)'),(q.d(turd=5,opt=.8),'linear-gradient(150deg,#EAF3FF 0%,#8FB4E6 100%)'),(s_.d(turd=5),'#0B1018'),(ed.d(turd=5),'#6E7C90'),(o.d(turd=5),STEEL),(C().poly(pt).d(turd=5),'#0B1018')]
PT=curve([(13.0,20.5),(22,15.6),(32,14.2),(42,15.6),(51.0,20.5),(51.4,30),(46.6,41.4),(38.6,49.8),(32,52.2),(25.4,49.8),(17.4,41.4),(12.6,30)],closed=True,n=12)
def patch():
    Z=lambda P:[(32+(x-32)*.94,33+(y-32)*.94) for x,y in P]; pt=Z(PT); st=C(); stl=C()
    for s in(0,1):
        X=lambda P:[(64-x if s else x,y) for x,y in P]; st.poly(X([(0,9),(17,19),(17,27.4),(0,18)])); stl.line(X([(0,10.5),(17,20.5)]),.35); stl.line(X([(0,16.5),(17,26)]),.35)
    clip(st,26.8); clip(stl,26.8); o=C().poly(pt); o.line(pt,2,closed=True); inn=[(32+(x-32)*.9,33+(y-33)*.9) for x,y in pt]; sw=C()
    for i in range(0,len(inn),5): sw.line([inn[i],inn[(i+2)%len(inn)]],.42)
    return [(circ(29.4),STEEL),(circ(26.8),'#1B2637'),(st.d(turd=5),'#0B1018'),(stl.d(turd=5),'#6E7C90'),(o.d(turd=5),STEEL),(C().poly(pt).d(turd=5),'radial-gradient(circle at 40% 30%,#232C39 0%,#0B1018 75%)'),(sw.d(turd=2),'#6E7C90'),(sc(eag[1]['d'],.5,32,31),'linear-gradient(150deg,#FFFFFF 0%,#D4DBE4 40%,#8D98A9 100%)')]
add('fury','The patch, with the eagle on it',"rgba(170,190,220,.5)",patch(),'shieldlogo,furyposter',"Only the patch, straps and all, with the eagle pressed into the leather. It reads from across a room.")
add('fury','S.H.I.E.L.D., then S.A.B.E.R.',"rgba(170,190,220,.5)",split(),'shieldlogo,saber,furyposter',"The two agencies he ran, one over the strap and one under it. The patch holds them together.")
# ---------- the incursions: Doom's own sign, off the clasp of his cloak
def sign(cx,cy,k,r):   # the post, the bars and the barred frame; r = how far they run
    X=lambda P:[(cx+x*k,cy+y*k) for x,y in P]; post=C().poly(X([(-2.7,-r),(2.7,-r),(2.7,r),(-2.7,r)])); rung=C()
    for y in np.arange(-r+1.2,r,1.9): rung.line(X([(-1.7,y),(1.7,y)]),.72*k)
    bar=C().poly(X([(-r,-6.6),(r,-6.6),(r,-4.4),(-r,-4.4)])); fr=C().poly(X([(-10.4,-12.6),(10.4,-12.6),(10.4,1.6),(-10.4,1.6)])); ed=C().poly(X([(-11.3,-13.5),(11.3,-13.5),(11.3,2.5),(-11.3,2.5)])); op=C().poly(X([(-7.6,-9.8),(7.6,-9.8),(7.6,-1.2),(-7.6,-1.2)])); pl=C().poly(X([(-6.4,-8.6),(-.6,-8.6),(-.6,-2.4),(-6.4,-2.4)])).poly(X([(.6,-8.6),(6.4,-8.6),(6.4,-2.4),(.6,-2.4)])); return post,rung,bar,ed,fr,op,pl
def clasp():
    R=22; post,rung,bar,ed,fr,op,pl=[clip(c,R) for c in sign(32,32,1,24)]; riv=C(); rs=C()
    for i in range(18): x,y=pol(i*20+10,25.9); rs.disc(x,y,1.35); riv.disc(x-.15,y-.2,.95)
    return [(circ(29.8),'linear-gradient(150deg,#F4F7F9 0%,#B9C2CB 45%,#6A7580 100%)'),(rs.d(turd=2),'#46505B'),(riv.d(turd=2),'#EDF1F4'),(circ(22.9),'#2A333C'),(circ(R),'repeating-linear-gradient(45deg,rgba(6,26,17,.5) 0 .45px,transparent .45px 2px),repeating-linear-gradient(-45deg,rgba(6,26,17,.5) 0 .45px,transparent .45px 2px),linear-gradient(160deg,#2F7A54 0%,#195038 55%,#0C2E20 100%)'),(bar.d(turd=5),'#AEB8C2'),(post.d(turd=5),'#C3CCD4'),(rung.d(turd=2),'#4B5661'),(ed.d(turd=5),'#0F2E21'),(fr.d(turd=5),'linear-gradient(160deg,#FFFFFF 0%,#D5DCE3 45%,#8E99A4 100%)'),(op.d(turd=5),'#1C262E'),(pl.d(turd=5),'linear-gradient(160deg,#C9D1D8,#8D98A3)')]
add('incursion',"Doom's sign","rgba(90,190,140,.5)",clasp(),'clasp',"The mark on his own cloak clasp, as he wears it on the Doomsday posters. Straightened and drawn flat, in his green.")
def globe(cx,cy,r,cut=None):
    g=C()
    for k in(.36,.74): 
        g.line([(cx+k*r*math.sin(t),cy-r*math.cos(t)) for t in np.linspace(0,2*math.pi,80)],.5)
    g.line([(cx,cy-r),(cx,cy+r)],.5)
    for h in(-.62,-.22,.22,.62): w=math.sqrt(1-h*h)*r; g.line([(cx-w,cy+h*r),(cx+w,cy+h*r)],.5)
    if cut is not None: g.m[np.hypot(xx/20-cut[0],yy/20-cut[1])<r+.9]=0
    return g
def worlds():
    r=18.4; A,B=(20.6,32),(43.4,32); a=C().disc(*A,r); b=C().disc(*B,r); lens=C(); lens.m=(a.m&b.m); ra=C().ring(*A,r,1.5); rb=C().ring(*B,r,1.5); ga=globe(*A,r,B); gb=globe(*B,r,A)
    post,rung,bar,ed,fr,op,pl=sign(32,34.6,.52,40); 
    for c in(post,rung,bar): inside(c,lens)
    return [(a.d(turd=5),'#0F2A22'),(b.d(turd=5),'#2B1013'),(ga.d(turd=2,opt=.8),'#3F8F72'),(gb.d(turd=2,opt=.8),'#B0463F'),(lens.d(turd=5),'#0A1512'),(post.d(turd=5),'#AEB8C2'),(rung.d(turd=2),'#3B4650'),(ra.d(turd=5),'linear-gradient(160deg,#A8E6CB,#4A9E7F)'),(rb.d(turd=5),'linear-gradient(200deg,#FF9C8C,#C8413A)'),(ed.d(turd=5),'#0A1512'),(fr.d(turd=5),STEEL),(op.d(turd=5),'#1C262E'),(pl.d(turd=5),'linear-gradient(160deg,#C9D1D8,#8D98A3)')]
add('incursion','Two worlds, his sign between',"rgba(120,200,170,.45)",worlds(),'tvainc,clasp',"The TVA's own incursion warning, two Earths in their rings. Where they cross stands Doom's sign.")
def emperor():
    ray=C(); 
    for i in range(24):
        a=i*15
        if min(a,360-a)<28 or abs(a-180)<48: continue
        ray.poly([pol(a-3.6,20),pol(a,30.6 if i%2==0 else 27.4),pol(a+3.6,20)])
    hood=curve([(32,3.4),(41.8,8.8),(47.6,19.6),(48.8,33),(52.6,47.6)],n=20); hood=hood+[(47,56),(32,61.4)]; hd=C().poly(hood+[(64-x,y) for x,y in hood[::-1]]); inr=curve([(32,10.6),(39.6,15.2),(43.4,24.6),(43.6,36),(41.2,46.6)],n=20)+[(32,55.4)]; ih=C().poly(inr+[(64-x,y) for x,y in inr[::-1]])
    M=[(32,15.4),(38.2,17.2),(41.2,23.8),(41.0,34.4),(39.2,42.8),(35.8,48.4),(32,49.8)]; L=C().poly([(64-x,y) for x,y in M]); Rr=C().poly(M); cutl=C()
    for s in(1,-1):
        X=lambda P:[(32+s*(x-32),y) for x,y in P]
        cutl.poly(X([(33.9,29.4),(40.0,26.6),(39.8,29.8),(35.6,31.0)])); cutl.poly(X([(32,41.4),(36.4,41.4),(37.4,43.2),(32,43.2)])); cutl.line(X([(33.8,31.6),(34.6,36.8),(33,38.2)]),.6); cutl.line(X([(41.4,33.4),(37.6,36.2),(37.8,45.6)]),.6); cutl.line(X([(33.2,16),(34.2,25.4),(41.2,22.6)]),.6)
    rv=C(); 
    for s in(1,-1):
        for x,y in((37.4,19.8),(39.6,35.8),(35.6,47)): rv.disc(32+s*(x-32),y,.62)
    return [(ray.d(turd=5),'linear-gradient(180deg,#FFE7A0,#C8923A)'),(ring(21.6,20.2),'#E0B04A'),(hd.d(turd=5),'linear-gradient(180deg,#FFFFFF 0%,#DDE3E8 60%,#A9B4BF 100%)'),(ih.d(turd=5),'#141A20'),(L.d(turd=5),'#E4E9EE'),(Rr.d(turd=5),'#AEB8C2'),(cutl.d(turd=5),'#141A20'),(rv.d(turd=1),'#56616C')]
add('incursion','God Emperor Doom',"rgba(255,220,140,.5)",emperor(),'doomface',"The plate only, cut flat like the Iron Man one, in his white hood with the gold behind it.")
# ---------- Hawkeye: the chevron he and Kate wear, on the target, with the h as the arrow in it
R3=json.load(open(K+'/round3.json')); PUR='linear-gradient(160deg,#C7AEFF 0%,#8A5FE6 45%,#4B2A9E 100%)'; GOLD='linear-gradient(160deg,#FFF4A8 0%,#FFE14D 50%,#D9A818 100%)'
def chev(k,cx=32,cy=32): return [(cx+(x-32)*k,cy+(y-32)*k) for x,y in [(16.9,18.2),(32,26.7),(47.1,18.2),(47.1,40.2),(32,51),(16.9,40.2)]]
hd=R3['hawkeye'][1]['l'][1]['d']; hx=mask(hd); ys,xs=np.where(hx.m>0); hc=((xs.min()+xs.max())/40,(ys.min()+ys.max())/40)
add('hawkeye','The chevron, on target',"rgba(150,110,240,.6)",[(circ(29.6),PUR),(circ(25.8),'#1B1230'),(ring(22.6,19.4),PUR),(circ(16.2),'#1B1230'),(poly(*chev(1.16,32,31)),'#1B1230'),(poly(*chev(1.02,32,31)),'linear-gradient(160deg,#FFFFFF 0%,#D9DDEA 100%)'),(poly(*chev(.9,32,31.1)),PUR)],'hawk,hawklogo',"Both. His real mark, sitting on the target from the other one.")
add('hawkeye','The chevron, with the h in it',"rgba(150,110,240,.6)",[(circ(29.6),PUR),(circ(26.2),'linear-gradient(160deg,#FFFFFF 0%,#D9DDEA 100%)'),(poly(*chev(1.18,32,30.6)),PUR),(sc(hd,.66,32.2,34.2,*hc),GOLD)],'hawk,hawklogo',"His real mark, with the gold h from the title shot up through it.")
# ---------- Wanda & Vision, as it is in the app: the gem a little smaller, a little cut into the gem and the crown
m=E['mind']['l']; g=lambda x,y,k=.84:(32+(x-32)*k,24.6+(y-24.6)*k); T_,R_,B_,L_=g(32,7),g(40.5,21.56),g(32,36.12),g(23.5,21.56); q=.46; ce=(32,(T_[1]+B_[1])/2); mid=lambda p:(ce[0]+(p[0]-ce[0])*q,ce[1]+(p[1]-ce[1])*q); t,r_,b_,l_=map(mid,(T_,R_,B_,L_))
cr=mask(m[1]['d']); ie=C(); ie.m=cv2.erode(cr.m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23))); ln=C(); ln.m=cv2.subtract(ie.m,cv2.erode(ie.m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))); gr=C(); rn=np.random.RandomState(7)
for _ in range(90): x,y=rn.uniform(18,46),rn.uniform(29,60); d=rn.uniform(1,3.2); gr.line([(x,y),(x+(x-32)*.05,y+d)],.2)
inside(gr,ie); lt=C(); lt.m=(cr.m&(xx/20<32)).astype(np.uint8)
add('mind','Yours, with a smaller gem',"%s"%E['mind']['g'],[(poly(T_,R_,B_,L_),m[0]['b']),(poly(T_,l_ if 0 else t,l_,L_),'rgba(255,255,255,.42)'),(poly(T_,t,r_,R_),'rgba(255,255,255,.14)'),(poly(R_,r_,b_,B_),'rgba(120,70,0,.34)'),(poly(L_,l_,b_,B_),'rgba(120,70,0,.14)'),(m[1]['d'],m[1]['b']),(gr.d(turd=2,opt=1),'rgba(60,4,2,.38)'),(ln.d(turd=5,opt=1),'rgba(255,170,150,.34)')],'wandas',"The one you have. The gem is a sixth smaller and cut like a stone, and the crown has a thin edge and a light grain.")
# ---------- the Watcher: two eyes with a glimmer in them, not beams. In the show's sky they are two small bright almonds, a soft glow round each, and a hair of light that fades out
W=json.load(open(K+'/ideas1.json'))['watcher'][1]; L=[(x['d'],x['b']) for x in W['l']]; ye=33.4; ep=''; sp=''; hl=[]
for x_,a in((26.9,.16),(37.1,-.16)):
    al=[(x_-2.5,0),(x_-.9,-.95),(x_+.9,-.95),(x_+2.5,0),(x_+.9,.95),(x_-.9,.95)]; ep+=poly(*[(x_+(x-x_)*math.cos(a)-y*math.sin(a),ye+(x-x_)*math.sin(a)+y*math.cos(a)) for x,y in curve([(x-0,y) for x,y in al],closed=True,n=8)]); hl.append(f'radial-gradient(ellipse 5.2px 3.6px at {x_}px {ye}px,rgba(120,205,255,.6) 0%,rgba(90,180,255,.22) 50%,rgba(80,170,255,0) 100%)')
streak=poly((17.5,ye),(32,ye-.3),(46.5,ye),(32,ye+.3))
add('watcher','In the stars, a glimmer',W['g'],L[:4]+[('M19 28L45 28L45 39L19 39Z',','.join(hl)),(streak,'linear-gradient(90deg,rgba(190,235,255,0) 27%,rgba(190,235,255,.5) 42%,rgba(190,235,255,.12) 50%,rgba(190,235,255,.5) 58%,rgba(190,235,255,0) 73%)'),(ep,'#F2FBFF')],'uatu4,uatu',"Two eyes again, small and apart, with a soft glow round each. The beams are gone.")
# ---------- Fury, after the vote: "Original one but spruce it up a bit with a bit more texture". Everything in it stays where it is; the patch turns to stitched leather, the strap gets a weave, the scars an edge, the ring a brushed grain
def furytex():
    F=[(x['d'],x['b']) for x in E['fury']['l']]; PO=[(28.17,23.21),(34.95,19.82),(47.15,18.69),(52.8,21.86),(55.06,30.67),(50.77,41.29),(40.6,44.23),(32.46,42.87),(27.49,33.61)]
    bz=lambda a,b,c,d:[tuple((1-t)**3*a[i]+3*(1-t)**2*t*b[i]+3*(1-t)*t*t*c[i]+t**3*d[i] for i in(0,1)) for t in np.linspace(0,1,40)]
    inn=bz((29.6,24.2),(35.6,21.2),(46.4,20.2),(51.4,23))+bz((51.4,23),(53.4,30.8),(49.6,40.2),(40.6,42.8))[1:]+bz((40.6,42.8),(33.4,41.6),(29,33.4),(29.6,24.2))[1:]; pc=C().poly(inn); cx,cy=40.7,31.6
    sh=[(cx+(x-cx)*.86,cy+(y-cy)*.86) for x,y in inn]; L_=np.r_[0,np.cumsum([math.dist(sh[i],sh[i+1]) for i in range(len(sh)-1)])]; at=lambda q:(np.interp(q,L_,[p[0] for p in sh]),np.interp(q,L_,[p[1] for p in sh])); st=C(); n=int(L_[-1]/1.75); u=L_[-1]/n
    for i in range(n): st.line([at(i*u),at(i*u+u*.58)],.34)
    r=np.random.RandomState(5); core=C().poly([(cx+(x-cx)*.80,cy+(y-cy)*.80) for x,y in inn])
    # leather: uneven little cells with a crease between them, a touch longer one way
    sd=cv2.Subdiv2D((0,0,1280,1280)); g=1.75
    for a in np.arange(26,56,g):
        for b_ in np.arange(17,46,g*.86): sd.insert((float((a+r.uniform(-.75,.75))*20),float((b_+r.uniform(-.62,.62))*20)))
    cells=''; pk=C().poly([(cx+(x-cx)*.93,cy+(y-cy)*.93) for x,y in inn])
    for q in sd.getVoronoiFacetList([])[0]:
        o=q/20; m_=o.mean(0); X,Y=int(m_[0]*20),int(m_[1]*20)
        if 0<=X<1280 and 0<=Y<1280 and pk.m[Y,X]: cells+=poly(*[(round(float(v[0]),1),round(float(v[1]),1)) for v in m_+(o-m_)*.80])
    cr=C()
    for P_ in ([(31.6,30.5),(34.6,31.8),(38.2,31.4)],[(49.8,28.6),(46.4,30.4),(43.2,30.2)],[(38.4,40.6),(39.4,37.2),(41.6,35.0)]): cr.line(curve(P_),.34)
    inside(cr,core); wv=C(); k=np.array([54.18-6.46,18.06-26.18]); k=k/np.linalg.norm(k); 
    for i in np.arange(0,50,.95): x,y=6.2+k[0]*i,28.15+k[1]*i; wv.line([(x-.75,y-1.9),(x+.75,y+1.9)],.2)
    inside(wv,mask2([(6.46,26.18),(54.18,18.06),(56.05,21.6),(5.87,30.13)])); wv.m[C().poly(PO).m>0]=0; ed=C(); ed.line([(6.4,26.9),(54.4,18.75)],.22); ed.line([(5.9,29.4),(55.9,20.9)],.22); inside(ed,mask2([(6.46,26.18),(54.18,18.06),(56.05,21.6),(5.87,30.13)])); ed.m[C().poly(PO).m>0]=0
    br=C(); 
    for _ in range(46): a=r.uniform(0,360); q=r.uniform(24.9,27.4); br.line([pol(a+t,q) for t in np.linspace(0,r.uniform(6,20),7)],.1)
    sc_=C(); 
    for x0,x1,y0,y1 in ((36.6,34.6,13.4,19.6),(41.8,39.8,13.2,18.6),(47.0,45.4,13.2,18.2),(31.3,31.1,37.6,50.6),(36.4,36.2,44.6,50.8),(41.9,41.7,45.0,50.6)): sc_.line(curve([(x0,y0),((x0+x1)/2-.15,(y0+y1)/2),(x1,y1)]),.24)
    base,scar,strap,rim,edge,lea,shine,gl=F
    return [base,scar,(sc_.d(turd=2,opt=1),'rgba(240,246,255,.6)'),strap,(wv.d(turd=1,opt=1),'rgba(40,50,66,.34)'),(ed.d(turd=1),'rgba(40,50,66,.5)'),rim,(br.d(turd=1,opt=2),'rgba(50,62,80,.24)'),edge,(lea[0],'radial-gradient(ellipse at 36% 26%,#444B56 0%,#171A20 48%,#050607 100%)'),(cells,'linear-gradient(150deg,rgba(214,222,234,.2) 0%,rgba(190,200,214,.1) 45%,rgba(170,180,196,.05) 100%)'),(cr.d(turd=1),'rgba(0,0,0,.6)'),(st.d(turd=2),'#93A0B2'),(shine[0],'linear-gradient(90deg,rgba(255,255,255,.34),rgba(255,255,255,0))'),gl]
def mask2(P): return C().poly(P)
I['fury'].append(dict(n='Yours, in leather',g=E['fury']['g'],l=[dict(d=d,b=b) for d,b in furytex()],ref='furyposter',why='The one you have. The patch is stitched leather now, the strap is woven, and the scars and the ring have a little grain.')); print('fury tex',sum(len(x['d']) for x in I['fury'][-1]['l']))
O=['mjolnir','fury','incursion','hawkeye','mind','watcher']; I['hawkeye']=I['hawkeye'][1:]; I={k:I[k] for k in O}
json.dump(I,open(K+'/signs.json','w'),separators=(',',':'))
