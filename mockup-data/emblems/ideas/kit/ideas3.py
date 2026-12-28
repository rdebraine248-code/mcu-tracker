# third round: five put right, four started over (28 December 2026). Run: python3 ideas3.py -> ideas3.json
import sys,os,json,math; K=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,K)
import cv2,numpy as np
from trace import *
import fury3 as F3
STEEL='linear-gradient(160deg,#FFFFFF 0%,#D5DCE4 42%,#7E8996 100%)'; GOLD='linear-gradient(160deg,#FFE7A0 0%,#E0B04A 40%,#B07A22 75%,#7A5214 100%)'; RED='linear-gradient(160deg,#FF7468 0%,#D8231F 46%,#7E0910 100%)'; PURP='linear-gradient(160deg,#C7AEFF 0%,#8A5FE6 45%,#4B2A9E 100%)'
I={}
def add(k,n,g,l,ref,why): I.setdefault(k,[]).append(dict(n=n,g=g,l=[dict(zip(('d','b','t','m'),x)) for x in l],ref=ref,why=why)); print(k,n,sum(len(x[0]) for x in l))
vis=lambda a:a[:,:,3]>128
sat=lambda a:hsv(a)[:,:,1]
val=lambda a:hsv(a)[:,:,2]
def comps(m): n,l,s,c=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=4); return sorted([(int(s[i][4]),l==i,s[i]) for i in range(1,n)],key=lambda t:-t[0])
def solid(m): m=np.pad(m.astype(np.uint8),2); n,l=cv2.connectedComponents(1-m,connectivity=4); return (l!=l[0,0]).astype(np.uint8)[2:-2,2:-2]
def grow(m,p): return cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*p+1,2*p+1)))
def shrink(m,p): return cv2.erode(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*p+1,2*p+1)))
N=1280; yy,xx=np.mgrid[:N,:N]; U=lambda x,y:(x/20,y/20)
def clipc(c,r,cx=32,cy=32): c.m[np.hypot(xx/20-cx,yy/20-cy)>r]=0; return c
def mirror(c): c.m=np.maximum(c.m,c.m[:,::-1]); return c
# ---------- the D: its own worn edge all the way down, and the four colours as light across it, the way their poster is lit, with no hard stripes
a=img('defD'); al=vis(a); lum=cv2.GaussianBlur(cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2GRAY),(0,0),1.5); t=T(bbox(solid(al)),r=28.8)
D_=drop(holes(al&(lum>60),260),700); dp=path(D_,t,turd=90,opt=.8)
LIT='radial-gradient(circle at 18px 6px,#FF5A4E 0px,rgba(226,45,40,.95) 9px,rgba(200,30,34,0) 26px),radial-gradient(circle at 47px 13px,#B08CFF 0px,rgba(122,72,222,.95) 9px,rgba(106,63,208,0) 26px),radial-gradient(circle at 17px 46px,#FFD75E 0px,rgba(232,168,36,.95) 10px,rgba(217,154,28,0) 27px),radial-gradient(circle at 46px 49px,#7ED492 0px,rgba(52,158,88,.95) 9px,rgba(44,145,80,0) 26px),linear-gradient(#8A6A7A,#8A6A7A)'
add('defenders','The D, lit by all four',"rgba(230,235,245,.45)",[(dp,LIT)],'defD,defp2',"The real D now, worn away at the bottom like the title. The colours fall across it like the lights on their poster, so there are no stripes.")
# four torn pieces instead: the same letter ripped along jagged lines
h_,w_=D_.shape; Y,X=np.mgrid[:h_,:w_]; bx=bbox(D_); vx=(X-bx[0])/(bx[2]-bx[0]); vy=(Y-bx[1])/(bx[3]-bx[1]); rng=np.random.RandomState(11)
def rip(seed,amp):
    r=np.random.RandomState(seed); k=np.linspace(-.2,1.2,15); v=r.uniform(-amp,amp,15); v2=r.uniform(-amp*.3,amp*.3,60); return lambda s:np.interp(s,k,v)+np.interp(s,np.linspace(-.2,1.2,60),v2)
vr,hr=rip(3,.05),rip(8,.045); left=vx<.5+vr(vy)-.012+(.5-vy)*.16; right=vx>.5+vr(vy)+.012+(.5-vy)*.16; top=vy<.49+hr(vx)-.009+(vx-.5)*.18; bot=vy>.49+hr(vx)+.009+(vx-.5)*.18
P4=[(left&top,'linear-gradient(160deg,#FF7468,#C41C1A)'),(right&top,'linear-gradient(200deg,#B79BFF,#6A3FD0)'),(left&bot,'linear-gradient(160deg,#FFDF7A,#D99A1C)'),(right&bot,'linear-gradient(160deg,#8FE0A0,#2C9150)')]
add('defenders','The D, torn in four',"rgba(230,235,245,.45)",[(path(D_&m,t,turd=90,opt=.8),b) for m,b in P4],'defD,defp2',"Four pieces, torn, not cut: Matt and Jessica over Luke and Danny.")
# ---------- her star, measured off the suit: long arms 285, short arms 212, waist 137
cen=(1980,365); LA,SA,WA=285,212,137
def star(R): 
    k=R/LA; return [pol(i*22.5,(WA if i%2 else (LA if i%4==0 else SA))*k) for i in range(16)]
def fac(P,c=(32,32)):
    li=da=''
    for i in range(0,16,2): li+=poly(c,P[i-1],P[i]); da+=poly(c,P[i],P[(i+1)%16])
    return li,da
def suit(back,ringed,n,why,ref,glow):
    R=28.4; c1=Canvas(); c2=Canvas(); g=Canvas()
    B=lambda y0,y1:[(-2,y0),(12,y0+4.6),(32,y0+15.4),(32,y1+15.4),(12,y1+4.6),(-2,y1)]
    for C,(y0,y1) in ((c1,(13.2,18.6)),(c2,(20.4,25.2))): C.poly(B(y0,y1)); mirror(C); clipc(C,R)
    g.poly(B(11.8,26.6)); mirror(g); clipc(g,R)
    S=star(24.2); S2=star(26.4); li,da=fac(S); l=[(circ(29.6),'linear-gradient(160deg,#FFE7A0 0%,#C8923A 45%,#7A5214 100%)'),(circ(R),back),(g.d(turd=5),'#2A0A0C'),(c1.d(turd=5),'linear-gradient(180deg,#FFF0BE 0%,#E0B04A 55%,#A8731F 100%)'),(c2.d(turd=5),'linear-gradient(180deg,#F2C868 0%,#B07A22 100%)'),(poly(*S2),'#2A1206'),(poly(*star(25.3)),'#F6D58A'),(li,'linear-gradient(180deg,#FFF3C8 0%,#F0C25A 60%,#D99A2C 100%)'),(da,'linear-gradient(180deg,#C8892B 0%,#8F5A14 100%)')]
    add('hala',n,glow,l,ref,why)
suit('linear-gradient(180deg,#C9262A 0%,#8E1218 48%,#22417F 52%,#132552 100%)',1,'The suit, put right',"The bands stop at the circle now. The star is measured from her chest: thicker arms, shorter corners.",'cmsuit,cm',"rgba(255,170,70,.65)")
# ---------- the h: rings and dot sit on the middle of its lower half, exactly as they sit on the a in the title
a=img('hawklogo'); y_=vis(a)&(hsv(a)[:,:,0]>20)&(hsv(a)[:,:,0]<35)&(sat(a)>120); C=[c for c in comps(y_) if c[0]>500]; C.sort(key=lambda c:c[2][0]); hh_=C[0][1]
x0,y0,x1,y1=bbox(hh_); sk=(y1-y0)/(665-242); hx,hy=(x0+(153.5-2)*sk),(y0+(545-242)*sk); k=29.3/347/sk; th=lambda x,y:(32+(x-hx)*k,32+(y-hy)*k)
rk=29.3/347; add('hawkeye','The h, on target',"rgba(255,225,90,.5)",[(ring(29.3,28.1)+ring(265*rk,265*rk-1.1)+ring(177*rk,177*rk-1.1),'rgba(176,146,255,.75)'),(path(hh_,th,turd=60),'linear-gradient(160deg,#FFF4A8 0%,#FFE14D 50%,#D9A818 100%)'),(circ(3.3),PURP)],'hawklogo',"Raised. The lower half sits inside the smallest ring, the dot in the middle of it, and the arrow goes up through the rest.")
# ---------- the show's mark, star in the middle of the triangle
a=img('tfatwsI'); al=vis(a); h=hsv(cv2.GaussianBlur(a[:,:,:3],(0,0),5)); wt=al&(h[:,:,1]<70)&(h[:,:,2]>120); t=T(bbox(al),r=29.4); wt=drop(clean(wt,3,5),900)
inn=(1-wt)&solid(wt); tri=[c for c in comps(inn)][0:6]; mid=(bbox(al)[0]+bbox(al)[2])//2; tr_=[c[1] for c in tri if c[1][:,mid].any()]; dt=[cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5) for m in tr_]; b=max(dt,key=lambda d:d[:,mid].max() if d[:,mid].argmax()>300 else 0); cyp=int(b[:,mid].argmax()); rad=b[cyp,mid]*t.k; cy_=t(0,cyp)[1]; print('triangle',cy_,rad)
def st5(R,cy): return poly(*[pol(i*36,R if i%2==0 else R*.4,32,cy) for i in range(10)])
R5=rad*1.3
add('redstar','The star in the middle',"rgba(255,70,60,.6)",[(path(solid(al),t),RED),(path(wt,t,turd=200,opt=1.2),'linear-gradient(160deg,#FFFFFF 0%,#D9DDE2 55%,#AEB4BC 100%)'),(st5(R5,cy_+R5*.06),'#FFFFFF')],'tfatwsI',"Lower, centred in the triangle and bigger, so Bucky's star holds its own against Sam's wings.")
# ---------- the Watcher: the light comes out of his eyes
W=json.load(open(K+'/ideas1.json'))['watcher'][1]; L=[(x['d'],x['b']) for x in W['l']]; ex,ey=26.45,33.45
def gleam(cx,cy,w,hh): return 'M%s %sQ%s %s %s %sQ%s %s %s %sQ%s %s %s %sQ%s %s %s %sZ'%tuple(map(f,(cx-w,cy,cx-.6,cy-.35,cx,cy-hh,cx+.6,cy-.35,cx+w,cy,cx+.6,cy+.35,cx,cy+hh,cx-.6,cy+.35,cx-w,cy)))
GL=gleam(ex,ey,13.5,3.6)+gleam(64-ex,ey,13.5,3.6)
halo='radial-gradient(ellipse 9px 4.6px at %spx %spx,rgba(150,225,255,.95) 0%%,rgba(90,190,255,.45) 45%%,rgba(80,180,255,0) 100%%),radial-gradient(ellipse 9px 4.6px at %spx %spx,rgba(150,225,255,.95) 0%%,rgba(90,190,255,.45) 45%%,rgba(80,180,255,0) 100%%)'%(ex,ey,64-ex,ey)
add('watcher','In the stars, eyes lit',W['g'],L[:4]+[('M8 24L56 24L56 43L8 43Z',halo),(GL,'#C9F1FF'),L[5]],'uatu4',"The gleam starts in each eye now and runs out from it, the way it does in the show's sky.")
exec(open(K+'/ideas3b.py').read())
json.dump(I,open(K+'/ideas3.json','w'))
