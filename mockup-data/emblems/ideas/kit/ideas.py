import sys,json; sys.path.insert(0,'/tmp/claude-0/s/748672197122/scratchpad/er')
from trace import *
STEEL='linear-gradient(160deg,#FFFFFF 0%,#D5DCE4 42%,#7E8996 100%)'
DSTEEL='linear-gradient(160deg,#9AA5B3 0%,#4E5967 55%,#262E39 100%)'
GOLD='linear-gradient(160deg,#FFE7A0 0%,#E0B04A 40%,#B07A22 75%,#7A5214 100%)'
RED='linear-gradient(160deg,#FF7468 0%,#D8231F 46%,#7E0910 100%)'
DARK='radial-gradient(circle at 45% 38%,#1D2533 0%,#0B0F16 80%)'
I={}
def pxx(P,t): return [t(*p) for p in P]
def add(k,n,g,l,ref,why): I.setdefault(k,[]).append(dict(n=n,g=g,l=[dict(zip(('d','b','t','m'),x)) for x in l],ref=ref,why=why)); print(k,n,sum(len(x[0]) for x in l))
def vis(a): return a[:,:,3]>128
def sat(a): return hsv(a)[:,:,1]
def val(a): return hsv(a)[:,:,2]
def rad(a,r0,r1,cx=.5,cy=.5):
    h,w=a.shape[:2]; y,x=np.ogrid[:h,:w]; d=np.hypot(x-w*cx,y-h*cy)/w; return (d>=r0)&(d<r1)
def comps(m):
    n,l,s,c=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=4); return sorted([(int(s[i][4]),l==i,s[i]) for i in range(1,n)],key=lambda t:-t[0])
def solid(m):
    m=np.pad(m.astype(np.uint8),2); inv=1-m; n,l=cv2.connectedComponents(inv,connectivity=4); return (l!=l[0,0]).astype(np.uint8)[2:-2,2:-2]
def grow(m,p): return cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*p+1,2*p+1)))
def shrink(m,p): return cv2.erode(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*p+1,2*p+1)))


def tr(m,t,**k): return path(m,t,**k)
def union(cs): 
    o=np.zeros(cs[0].shape,np.uint8)
    for c in cs: o|=c.astype(np.uint8)
    return o
# ---------- Ant-Man & the Wasp
a=img('ant'); C=comps(vis(a)&((sat(a)>70)|(val(a)<90)))[:9]; P=[c[1] for c in C]
ring1=[c for c in C if c[2][3]==906][0][1]; ring2=[c for c in C if c[2][1]==27][0][1]; crest=[c for c in C if c[2][1]==132][0][1]
rest=[c for c in C if c[1] is not ring1 and c[1] is not ring2 and c[1] is not crest]; helm=rest[0][1]; mouth=[c for c in rest if c[2][1]==810][0][1]; eyes=union([c[1] for c in rest if c[2][1]==489])
allA=union([helm,crest,mouth,eyes]); back=solid(cv2.morphologyEx(allA,cv2.MORPH_CLOSE,np.ones((61,61),np.uint8))); t=T(bbox(back),r=27.5,c=(32,32.4))
ANTM=[(tr(grow(back,7),t),'#0A0B0D'),(tr(helm,t),STEEL),(tr(union([crest]),t),RED),(tr(mouth,t),DSTEEL),(tr(eyes,t),'linear-gradient(160deg,#FF9C8A 0%,#FF3B2E 60%,#B3121A 100%)')]
A=img('wasp'); Cw=comps(vis(A)&((sat(A)>70)|(val(A)<90))); face=[c for c in Cw if c[2][0]==138][0][1]; lips=[c for c in Cw if c[2][1]==872][0][1]
HH,WW=face.shape; bw=solid(cv2.morphologyEx(face.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((41,41),np.uint8))); tw=T(bbox(bw),r=27.5,c=(32,32.4))
# both, side by side: his left half, hers on the right, one seam
def half(m,left,seam): 
    m=m.astype(np.uint8).copy(); 
    if left: m[:,seam:]=0
    else: m[:,:seam]=0
    return m
x0,y0,x1,y1=bbox(back); X0,Y0,X1,Y1=bbox(bw); sA=(x0+x1)//2; sW=(X0+X1)//2
kA=55/(y1-y0); kW=55/(Y1-Y0)
tA=lambda x,y:(31.2+(x-sA)*kA,4.5+(y-y0)*kA); tW=lambda x,y:(32.8+(x-sW)*kW,4.5+(y-Y0)*kW)
visor=(bw.astype(bool))&(~face.astype(bool)); vis2=[c for c in comps(visor) if c[0]>3000]; 
add('antman','Both helmets',"rgba(255,90,70,.55)",[(tr(half(grow(back,7),1,sA),tA),'#0A0B0D'),(tr(half(helm,1,sA),tA),STEEL),(tr(half(crest,1,sA),tA),RED),(tr(half(mouth,1,sA),tA),DSTEEL),(tr(half(eyes,1,sA),tA),'#FF3B2E'),(tr(half(bw,0,sW),tW),'#2A1C05'),(tr(half(union([face,lips]),0,sW),tW),GOLD)],'ant,wasp','His helmet and hers, one half each. The box is called Ant-Man & the Wasp, so both are in it.')
add('antman','His helmet',"rgba(255,90,70,.55)",ANTM,'ant','The helmet from his own mark, with the red crest and lenses.')
# Ant-thony: traced in three tones from the picture
q=img('antthony'); g=cv2.GaussianBlur(q[:,:,2],(0,0),7).astype(int); al=cv2.GaussianBlur(q[:,:,3],(0,0),2)>90; tq=T(bbox(al),r=34,c=(32,33))
wing=al&(val(q)>120)&(sat(q)<95); wing=drop(clean(cv2.GaussianBlur(wing.astype(np.uint8)*255,(0,0),4)>127,7,11),3000); body=drop(clean(al&(wing==0),0,5),500); hot=drop((g>92)&al&(wing==0),260)
add('antman','Ant-thony',"rgba(255,220,170,.5)",[(tr(clean(grow(body,4),7,9),tq,turd=300,opt=1),'linear-gradient(170deg,#C9372E 0%,#7A1712 60%,#3A0A08 100%)'),(tr(hot,tq,turd=300,opt=1),'#FFB8A2'),(tr(wing,tq,turd=300,opt=1),'linear-gradient(170deg,#FFFFFF 0%,#EFE3CC 60%,#B9A88C 100%)')],'antthony','The flying ant he rides, front on.')

# ---------- Captain Marvel
def star8(R1,R2,r,cx=32,cy=32,rot=0):  # long points up/down/sides R1, short diagonals R2, waist r
    pts=[]
    for i in range(16):
        ang=i*22.5+rot; rr=r if i%2 else (R1 if i%4==0 else R2); pts.append(pol(ang,rr,cx,cy))
    return pts
def facets(P,cx=32,cy=32):  # light half / dark half of every point
    li='';da=''
    n=len(P)
    for i in range(0,n,2):
        li+=poly((cx,cy),P[i-1],P[i]); da+=poly((cx,cy),P[i],P[(i+1)%n])
    return li,da
a=img('cm'); 
SP=star8(27,19.5,7.4); l1,d1=facets(SP)
def hsm(a,h0,h1,s0,v0): h=hsv(a); return vis(a)&(h[:,:,0]>=h0)&(h[:,:,0]<=h1)&(h[:,:,1]>=s0)&(h[:,:,2]>=v0)
# the bands: from the star out to both sides, tapering, as on the suit
def bands(col):
    c=Canvas(); return c
bL=poly((2.9,20.2),(4.6,16.4),(25,27.2),(23.6,31.2))+poly((61.1,20.2),(40.4,31.2),(39,27.2),(59.4,16.4))
bL2=poly((2.4,26.6),(2.7,22.2),(22.6,32.2),(21.4,35.2))+poly((61.6,26.6),(42.6,35.2),(41.4,32.2),(61.3,22.2))
add('hala','Her star, in gold',"rgba(255,190,80,.7)",[(ring(29.6,26.2),GOLD),(circ(26.2),'radial-gradient(circle at 45% 38%,#5A3A10 0%,#241505 85%)'),(bL+bL2,'linear-gradient(180deg,#FFE7A0 0%,#C8923A 60%,#8A5E1C 100%)'),(poly(*star8(28.4,20.8,8.3)),'#241505'),(l1,'linear-gradient(180deg,#FFF3C8 0%,#F0C25A 60%,#D99A2C 100%)'),(d1,'linear-gradient(180deg,#C8892B 0%,#8F5A14 100%)')],'cm','The actual one: the gold disc from the film, star on its two bands.')
RB='linear-gradient(180deg,#D8322E 0%,#9A1518 45%,#7E0910 100%)'
add('hala','The suit',"rgba(255,170,70,.65)",[(circ(29.4),'linear-gradient(180deg,#C9262A 0%,#8E1218 43%,#22417F 50%,#132552 100%)'),(bL,'linear-gradient(180deg,#FFF0BE 0%,#E0B04A 55%,#A8731F 100%)'),(bL2,'linear-gradient(180deg,#F2C868 0%,#B07A22 100%)'),(poly(*star8(28.6,21,8.4)),'#2A1206'),(l1,'linear-gradient(180deg,#FFF3C8 0%,#F0C25A 60%,#D99A2C 100%)'),(d1,'linear-gradient(180deg,#C8892B 0%,#8F5A14 100%)')],'cmsuit','Her chest: red over blue, gold bands, the star in the middle.')
SQ=star8(22.5,16.5,6.6); l2,d2=facets(SQ)
hexr=''
add('hala','Starforce',"rgba(90,220,215,.6)",[(ring(29.6,23.4),'linear-gradient(160deg,#9AA5B3 0%,#4E5967 55%,#262E39 100%)'),(ring(23.4,22),'#EAF6F6'),(ring(22,16.4),'linear-gradient(160deg,#1FB5B0 0%,#0C7C7C 70%)'),(ring(16.4,15.4),'#EAF6F6'),(circ(15.4),'#06403F'),(l2,'#FFFFFF'),(d2,'#A9BCC4')],'starforce','What she wore on Hala before she knew who she was.')

# ---------- Hulk
a=img('hulk'); C=comps(vis(a)&((sat(a)>70)|(val(a)<90))); 
fist=union([c[1] for c in C if c[0]!=267502][:5]); sil=solid(cv2.morphologyEx(fist,cv2.MORPH_CLOSE,np.ones((31,31),np.uint8)))
t=T(bbox(sil),r=26.5); GREEN='linear-gradient(160deg,#D9F2A0 0%,#86B84A 40%,#4C7E2A 75%,#27481A 100%)'
add('gamma','The fist',"rgba(140,200,80,.6)",[(tr(grow(sil,10),t),'#0D1608'),(tr(fist,t),GREEN)],'hulk',"There is an actual one: the fist from The Incredible Hulk's own mark.")
t2=T((46,46,1034,1033),r=29.4)
allh=union([c[1] for c in C][:6])
R0=[c for c in C if c[0]==267502][0][1]
add('gamma','The fist, breaking out',"rgba(140,200,80,.6)",[(circ(29.4),'radial-gradient(circle at 60% 45%,#1B2E10 0%,#0B1406 90%)'),(tr(R0,t2),GREEN),(tr(fist,t2),'linear-gradient(160deg,#F1FAD8 0%,#B7DB7C 45%,#6FA23C 100%)')],'hulk','The same mark whole, with the wall breaking at the edge of the ring.')

# ---------- Black Panther
a=img('bp'); C=comps(vis(a)&(val(a)<90)); msk=[c[1] for c in C if c[2][1]!=32][:2]; hd=union(msk); sil=solid(cv2.morphologyEx(hd,cv2.MORPH_CLOSE,np.ones((45,45),np.uint8))); t=T(bbox(sil),r=27,c=(32,32.5))
PUR='linear-gradient(165deg,#F4EEFF 0%,#C3A6F5 30%,#8455D6 65%,#4A2A96 100%)'
add('claws','The mask',"rgba(150,100,255,.65)",[(tr(grow(sil,9),t),'#0B0716'),(tr(hd,t),STEEL)],'bp','The actual one: the mask from the Black Panther mark, in vibranium silver.')
# the necklace: fangs hung along a curve, drawn over the suit picture's proportions
def fang(cx,cy,ang,ln,w):
    ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang)); f_=lambda x,y:(cx+x*ca-y*sa,cy+x*sa+y*ca)
    return f_(-w,0),f_(w,0),f_(w*.55,ln*.55),f_(0,ln),f_(-w*.55,ln*.55),f_
fl='';fd='';bd=''
for i in range(-4,5):
    th=i*17.5; r=22; cx=32+r*math.sin(math.radians(th))*1.22; cy=11+r*math.cos(math.radians(th))-1.5
    ln=[24,21.5,18.5,15.5,12.5][abs(i)]; w=[4,3.7,3.4,3,2.6][abs(i)]; p=fang(cx,cy,-th*.8,ln,w); F_=p[5]
    fl+=poly(F_(-w,0),F_(0,-.8),F_(0,ln),F_(-w*.62,ln*.5)); fd+=poly(F_(0,-.8),F_(w,0),F_(w*.62,ln*.5),F_(0,ln))
cv=Canvas(); pts=[(32+22*math.sin(math.radians(v))*1.22,11+22*math.cos(math.radians(v))-2.8) for v in range(-86,87,4)]; cv.line(pts,3.2)
add('claws','The necklace',"rgba(150,100,255,.75)",[(cv.d(),'linear-gradient(90deg,#4A2A96,#C3A6F5 50%,#4A2A96)'),(fl,'linear-gradient(180deg,#FFFFFF 0%,#D5DCE4 60%,#B9A6EE 100%)'),(fd,'linear-gradient(180deg,#8C96A6 0%,#5B5F86 60%,#6B45C4 100%)')],'suitn,neck','The one his suit folds into.')

# ---------- Iron Man
def arcp(a0,a1,R,r,cx=32,cy=32):
    p=[pol(a0,R,cx,cy),pol(a1,R,cx,cy),pol(a1,r,cx,cy),pol(a0,r,cx,cy)]; big=1 if a1-a0>180 else 0
    return 'M%s %sA%s %s 0 %d 1 %s %sL%s %sA%s %s 0 %d 0 %s %sZ'%(*map(f,p[0]),f(R),f(R),big,*map(f,p[1]),*map(f,p[2]),f(r),f(r),big,*map(f,p[3]))
def segs(n,R,r,gap,off=0): return ''.join(arcp(off+i*360/n+gap/2,off+(i+1)*360/n-gap/2,R,r) for i in range(n))
BEZ='linear-gradient(135deg,rgba(255,255,255,.4) 0%,rgba(255,255,255,0) 42%,rgba(0,0,0,.3) 100%),linear-gradient(160deg,#FBFCFD 0%,#C3CAD2 34%,#6F7883 60%,#D2D8DE 100%)'
coil=''.join('M'+'L'.join('%s %s'%tuple(map(f,q_)) for q_ in [pol(i*36-6.6,24.2),pol(i*36+6.6,24.2),pol(i*36+8.8,17.6),pol(i*36-8.8,17.6)])+'Z' for i in range(10))
coilw=''.join(arcp(i*36-5.2,i*36+5.2,rr+.55,rr-.55) for i in range(10) for rr in (22.7,20.9,19.1))
add('arc','The one in his chest',"rgba(80,215,255,.85)",[(ring(29.4,25.4),BEZ),(circ(25.4),'#071A24'),(ring(24.4,17.4),'radial-gradient(circle at 32px 32px,#F2FFFF 0 17.4px,#9BEBFF 20px,#3FC0EE 24px)'),(coil,'#101820'),(coilw,'#7E8996'),(segs(20,15.6,12.4,5),'#DFFBFF'),(ring(11,9.8),'#5FD2F5'),(circ(8.6),'radial-gradient(circle at 32px 32px,#FFFFFF 0 4px,#CFF8FF 6.5px,#7FE0FB 8.6px)')],'arcpal,tonyH','Same idea, drawn from the real one: ten coils round a bright core in a steel rim.')
tri=lambda R:[pol(180,R,32,31),pol(300,R,32,31),pol(60,R,32,31)]
TR=lambda R,r:poly(*tri(R))+poly(*tri(r)[::-1])
add('arc','The new element',"rgba(80,215,255,.85)",[(ring(29.4,24.6),BEZ),(circ(24.6),'radial-gradient(circle at 32px 32px,#2A86B8 0%,#0D3A5C 70%,#06202F 100%)'),(segs(3,23.6,18.4,34,30),'#0B2536'),(poly(*tri(23.4)),'#0A2C42'),(TR(21.4,11.6),'linear-gradient(180deg,#FFFFFF 0%,#BDF3FF 55%,#5FD2F5 100%)'),(TR(9.6,7.6),'#7FE0FB')],'im2arc','The triangle from Iron Man 2 onward, the one he built himself.')
a=img('im3'); h=hsv(a); inside=rad(a,0,.395); redm=vis(a)&inside&(h[:,:,0]<9)|vis(a)&inside&(h[:,:,0]>172); goldm=vis(a)&inside&(h[:,:,0]>=9)&(h[:,:,0]<40); 
Rg=comps(goldm); 
v=np.zeros((*goldm.shape,3),np.uint8); rng=np.random.RandomState(5)
for i,c in enumerate(Rg[:14]): v[c[1]]=rng.randint(60,255,3); cv2.putText(v,str(i),(int(c[2][0]+c[2][2]/2),int(c[2][1]+c[2][3]/2)),0,1.2,(255,255,255),2)


# ---------- Guardians
a=img('gotg1'); al=vis(a); gold=al&(val(a)>120)&(sat(a)>60); t=T(bbox(al),r=28.5,c=(32,32)); body=solid(al)
G1=comps(gold)
add('starlord','The badge',"rgba(255,190,90,.6)",[(tr(body,t),'#0B0E14'),(tr(union([c[1] for c in G1]),t),GOLD)],'gotg1','The mark they earned: the Ravagers flame, made their own.')
a=img('gotg2'); al=solid(vis(a)); b_=cv2.GaussianBlur(a[:,:,:3],(0,0),2.5); hh=cv2.cvtColor(b_,cv2.COLOR_BGR2HSV); gold=(al>0)&(hh[:,:,2]>105)&(hh[:,:,0]>8)&(hh[:,:,0]<40); gold=drop(holes(clean(gold,5,7),900),900); t=T(bbox(al),r=28.6)
add('starlord','The crest',"rgba(255,190,90,.6)",[(tr(al,t),'linear-gradient(170deg,#1B2140 0%,#0A0D18 100%)'),(tr(gold,t,turd=300),GOLD)],'gotg2','From Vol. 2: the flame and the star on a shield. Reads best small.')
a=img('gotg3'); al=solid(vis(a)); b_=cv2.GaussianBlur(a[:,:,:3],(0,0),3); vv=cv2.cvtColor(b_,cv2.COLOR_BGR2GRAY); 

# ---------- Eternals
a=img('eter2'); b_=cv2.GaussianBlur(a[:,:,:3],(0,0),1.6); hh=cv2.cvtColor(b_,cv2.COLOR_BGR2HSV); al=solid(vis(a)); t=T(bbox(al),r=29.4)
bl=(al>0)&(hh[:,:,0]>95)&(hh[:,:,0]<130)&(hh[:,:,1]>120)&(hh[:,:,2]>45)&rad(a,0,.40); bl=drop(holes(clean(bl,3,5),120),160); E=tr(bl,t,turd=120,opt=.8); Eo=tr(grow(bl,7),t,turd=120,opt=.8)
BL='linear-gradient(160deg,#4F8FE0 0%,#1F54A6 50%,#0C2558 100%)'
fine=ring(9.6,9.1)+''.join(poly((x0,y0),(x1,y0),(x1,y1),(x0,y1)) for x0,y0,x1,y1 in ((38.5,31.75,56,32.25),(31.75,36,32.25,52),(31.75,12,32.25,28)))
add('eternals','Their mark',"rgba(255,205,100,.6)",[(circ(29.4),BL),(ring(29.4,28.4)+circ(24.9),'linear-gradient(160deg,#FFF0BE 0%,#F2C868 45%,#C08A30 100%)'),(fine,'rgba(110,70,15,.55)'),(E,BL)],'eter','There is an actual one: the ring with the E inside it.')
add('eternals','Their mark, at night',"rgba(120,170,255,.55)",[(circ(29.4),BL),(ring(29.4,28.7)+ring(25.4,24.8),GOLD),(circ(24.8),'radial-gradient(circle at 45% 38%,#1C2230 0%,#07090F 85%)'),(fine,'rgba(240,195,100,.75)'),(Eo,GOLD),(E,BL)],'eter2','The dark version from their untold tales, lined in gold.')
TH='linear-gradient(160deg,#FFF6D6 0%,#F2C868 45%,#C08A30 100%)'
c=Canvas(); 
for r,w in ((28.6,.9),(19.6,.5),(9.8,1.5),(6.2,.6)): c.ring(32,32,r,w)
for i in range(6): x,y=pol(i*60,14.2); c.ring(x,y,14.2,.62)
for i in range(6): x,y=pol(i*60,28.4); c.disc(x,y,1.5)
c.line([(32,3.6),(32,60.4)],.5)
yy,xx=np.mgrid[:c.N,:c.N]
add('eternals','Your rings, redrawn',"rgba(255,205,100,.7)",[(c.d(turd=5),TH),(circ(3),'#FFF6D6')],'eterAR','The idea you have now, drawn from the real pattern: the circles behind the title and in their powers.')

# ---------- Defenders
a=img('defD'); al=vis(a); lum=cv2.GaussianBlur(cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2GRAY),(0,0),1.5); full=clean(cv2.morphologyEx((al&(lum>40)).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)),0,0); lit=al&(lum>120); full=drop(full,20000)

D_=drop(holes(al&(lum>60),260),900); t=T(bbox(solid(al)),r=28.5)
add('defenders','The D',"rgba(230,235,245,.5)",[(tr(D_,t,turd=120,opt=.8),'linear-gradient(170deg,#FFFFFF 0%,#E3E6EA 55%,#AEB4BC 100%)')],'defD',"There is an actual one: the worn D off the show's own title.")
P_=holes(clean(full,9,15),4000); y0,y1=bbox(P_)[1],bbox(P_)[3]; 
cols=[('linear-gradient(160deg,#FF7468,#C41C1A)',),('linear-gradient(160deg,#B79BFF,#6A3FD0)',),('linear-gradient(160deg,#FFDF7A,#D99A1C)',),('linear-gradient(160deg,#8FE0A0,#2C9150)',)]
q4=[]; h_,w_=P_.shape
for i in range(4):
    m=P_.copy(); yy,xx=np.mgrid[:h_,:w_]; u=(yy-y0)/(y1-y0)+(xx-bbox(P_)[0])/(bbox(P_)[2]-bbox(P_)[0])*.22-.11
    m[(u<i/4+(.008 if i else -9))|(u>=(i+1)/4-(.008 if i<3 else -9))]=0; q4.append((tr(m,t,turd=200),cols[i][0]))
add('defenders','The D, four ways',"rgba(230,235,245,.45)",q4,'defD,defp2',"One letter, four colours: Daredevil's red, Jessica's violet, Luke's yellow, Danny's green.")
# the bridge under four colours of smoke, as on their poster
c=Canvas(); 
for x in (17.5,46.5): c.poly([(x-4.4,64),(x-3.8,20),(x+3.8,20),(x+4.4,64)]); c.poly([(x-4.8,20.6),(x-4.8,18.2),(x+4.8,18.2),(x+4.8,20.6)])
c.poly([(0,45),(64,45),(64,48.4),(0,48.4)])
for x in (17.5,46.5):
    for dx in (-1.75,1.75):
        c.poly([(x+dx-1.05,44),(x+dx-1.05,31),(x+dx,28.4),(x+dx+1.05,31),(x+dx+1.05,44)],0); c.poly([(x+dx-1.05,64),(x+dx-1.05,53.4),(x+dx,51),(x+dx+1.05,53.4),(x+dx+1.05,64)],0)
def cat(x0,y0,x1,y1,sag): return [(x0+(x1-x0)*i/16,y0+(y1-y0)*i/16+sag*4*(i/16)*(1-i/16)) for i in range(17)]
for p in (cat(17.5,19.4,46.5,19.4,21),cat(-6,46,17.5,19.4,4.5),cat(46.5,19.4,70,46,4.5)): c.line(p,1.1)
for x in range(22,44,3): 
    u=(x-17.5)/29; c.line([(x,19.4+21*4*u*(1-u)),(x,45)],.5)
for i in range(1,5): 
    c.line([(17.5-i*3.6-1.5,19.4+i*5.2),(17.5-i*3.6-1.5,45)],.5); c.line([(46.5+i*3.6+1.5,19.4+i*5.2),(46.5+i*3.6+1.5,45)],.5)
yy,xx=np.mgrid[:c.N,:c.N]; c.m[np.hypot(xx/20-32,yy/20-32)>27.6]=0
add('defenders','The bridge',"rgba(230,235,245,.45)",[(circ(27.6),'linear-gradient(100deg,#C41C1A 0%,#D83A30 20%,#7A45D8 42%,#6A3FD0 52%,#E9B12E 72%,#2C9150 96%)'),(circ(27.6),'linear-gradient(180deg,rgba(255,255,255,.18) 0%,rgba(255,255,255,0) 40%,rgba(5,8,14,.7) 100%)'),(c.d(turd=10),'#070A12'),(ring(29.4,27.4),STEEL)],'defp2','Your idea of the skyline kept, but it is Brooklyn Bridge in their four colours, off the poster.')

# ---------- Hawkeye
PURP='linear-gradient(160deg,#C7AEFF 0%,#8A5FE6 45%,#4B2A9E 100%)'
a=img('hawk'); C=comps(vis(a)&(sat(a)>60)); chev=[c[1] for c in C if c[2][1]>100 or c[2][0]>200][0]; t=T((32,32,1048,1048),r=29.2)
add('hawkeye','The chevron',"rgba(150,105,255,.65)",[(circ(29.2),PURP),(circ(23.6),'linear-gradient(160deg,#FFFFFF 0%,#D9DDEA 100%)'),(tr(chev,t),PURP)],'hawk','The actual one: the purple arrowhead he and Kate both wear.')
# the bow and arrow, properly built: limbs, string drawn back, arrow on the string
def rot(P,a,cx=32,cy=32): a=math.radians(a); return [(cx+(x-cx)*math.cos(a)-(y-cy)*math.sin(a),cy+(x-cx)*math.sin(a)+(y-cy)*math.cos(a)) for x,y in P]
A_=-45
def bez(p0,p1,p2,p3,n=24): return [tuple((1-u)**3*a+3*(1-u)**2*u*b+3*(1-u)*u*u*c_+u**3*d for a,b,c_,d in zip(p0,p1,p2,p3)) for u in [i/n for i in range(n+1)]]
def taper(c,pts,w0,w1):
    n=len(pts)
    for i in range(n-1): c.line([pts[i],pts[i+1]],w0+(w1-w0)*i/(n-1))
cb=Canvas(); 
for sg in (1,-1):
    top=bez((42,32),(43,32-9*sg),(38,32-19*sg),(27.5,32-23.5*sg)); taper(cb,rot(top,A_),4.2,1.8); tip=bez((27.5,32-23.5*sg),(24.5,32-25*sg),(22.6,32-27.4*sg),(24.6,32-28.6*sg)); taper(cb,rot(tip,A_),1.8,1.3)
cs=Canvas(); cs.line(rot([(25.5,3.9),(12,32)],A_),.7); cs.line(rot([(25.5,60.1),(12,32)],A_),.7)
ar=Canvas(); ar.line(rot([(12,32),(55,32)],A_),1.7); ar.poly(rot([(61.5,32),(53,27.6),(55.4,32),(53,36.4)],A_))
fe=''.join(poly(*rot(p,A_)) for p in ([(13,31.2),(16.4,27.6),(22.6,27.6),(20,31.2)],[(13,32.8),(16.4,36.4),(22.6,36.4),(20,32.8)]))
gr=poly(*rot([(40.2,27.6),(44.4,27.6),(44.4,36.4),(40.2,36.4)],A_))
add('hawkeye','The bow, drawn',"rgba(150,105,255,.65)",[(cs.d(turd=5),'#C9CFDA'),(cb.d(),PURP),(gr,'#2B1A57'),(ar.d(),STEEL),(fe,'linear-gradient(160deg,#FFFFFF,#B79BFF)')],'kbow,hawk','Bow, string and arrow at full draw. No target behind it to muddy it.')
a=img('hawklogo'); y_=vis(a)&(hsv(a)[:,:,0]>20)&(hsv(a)[:,:,0]<35)&(sat(a)>120); C=[c for c in comps(y_) if c[0]>500]; C.sort(key=lambda c:c[2][0]); hh_=C[0][1]
x0,y0,x1,y1=bbox(hh_); t=T((x0,y0,x1,y1),r=22.5,c=(31,31))
add('hawkeye','The h with the arrow',"rgba(255,225,90,.5)",[(ring(29.4,28.2)+ring(23,21.9)+ring(16.6,15.6),'rgba(170,140,255,.55)'),(tr(hh_,t),'linear-gradient(160deg,#FFF4A8 0%,#FFE14D 50%,#D9A818 100%)'),(circ(4.2,45.5,41.5),PURP)],'hawklogo',"From his own show's title: the h whose stem is an arrow, over a target.")

# ---------- The Champions
a=img('champ'); al=vis(a); hh=hsv(a); goldc=al&(hh[:,:,0]>8)&(hh[:,:,0]<38)&(hh[:,:,1]>60)&(hh[:,:,2]>110); C=[c for c in comps(clean(goldc,5,5)) if c[0]>300]; 

def spline(P,n=8,closed=True):
    P=[np.array(p[:2],float) for p in P]; N_=len(P); o=[]
    for i in range(N_ if closed else N_-1):
        p0,p1,p2,p3=(P[(i-1)%N_],P[i],P[(i+1)%N_],P[(i+2)%N_]) if closed else (P[max(i-1,0)],P[i],P[i+1],P[min(i+2,N_-1)])
        for j in range(n):
            u=j/n; o.append(tuple(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3)))
    if not closed: o.append(tuple(P[-1]))
    return o
tc=T((70,60,506,534),r=28.4,c=(32,32))
top_=spline([(78,196),(130,138),(200,92),(290,64),(380,60),(440,78),(470,118),(476,170)],closed=False)+spline([(476,170),(430,142),(370,134),(300,152),(236,184)],closed=False)+[(206,182),(212,230),(112,312),(160,192)]
bot_=spline([(206,276),(150,308),(98,352),(72,412),(80,468),(126,508),(210,532),(310,530),(410,500),(504,424)],closed=False)+[(424,436),(500,338)]+spline([(500,338),(420,394),(340,424),(270,428),(214,400),(184,356),(184,312),(206,276)],closed=False)
ti=spline([(150,150),(220,104),(300,80),(380,76),(430,92),(456,124)],closed=False)+spline([(456,124),(400,112),(330,116),(262,142),(206,166)],closed=False)
bi=spline([(150,330),(110,372),(94,420),(104,462),(150,492),(230,508),(320,500),(392,470)],closed=False)+spline([(392,470),(300,470),(220,448),(170,404),(150,360),(150,330)],closed=False)
add('kamala','The C',"rgba(255,200,90,.65)",[(poly(*pxx(top_,tc))+poly(*pxx(bot_,tc)),'linear-gradient(200deg,#FFE28A 0%,#C27A12 45%,#6E3E08 100%)'),(poly(*pxx(ti,tc))+poly(*pxx(bi,tc)),'linear-gradient(170deg,#FFF9DC 0%,#FFD84A 45%,#F0A81E 100%)')],'champ',"There is an actual one: the winged C from the Champions' own title.")
a=img('msm'); al=vis(a); hh=hsv(cv2.GaussianBlur(a[:,:,:3],(0,0),1.5)); warm=al&((hh[:,:,0]<28)|(hh[:,:,0]>172))&(hh[:,:,1]>60); 
disc_=al&~warm&rad(a,0,.6); disc_=clean(disc_,9,0); t=T(bbox(al),r=30.4,c=(32,32))
MS=[(tr(solid(al),t),'#1A0F05'),(tr(drop(disc_,20000),t),'radial-gradient(circle at 45% 32%,#8FD0FF 0%,#2F78C4 45%,#123A78 100%)'),(tr(warm,t,turd=80,opt=.8),'linear-gradient(200deg,#FFF0C0 0%,#F5B04A 40%,#C26A22 75%,#7A3A10 100%)')]
add('kamala',"Kamala's bolt","rgba(255,190,90,.65)",MS,'msm','Hers, off the suit. She is the one going round signing people up.')
bow=T((0,0,64,64),r=1)
c=Canvas(); c.line([(6,50),(53,17)],1.7); AW=c.d(turd=5)
ux,uy=(53-6),(17-50); L_=math.hypot(ux,uy); ux/=L_; uy/=L_; nx,ny=-uy,ux; Q=lambda u,v:(6+u*ux+v*nx,50+u*uy+v*uy*0+v*ny)
tipA=poly(Q(63.5,0),Q(54,-4.2),Q(56,0),Q(54,4.2)); fl_=poly(Q(-1.5,-.9),Q(2.5,-4.6),Q(9.5,-4.6),Q(6,-.9))+poly(Q(-1.5,.9),Q(6,.9),Q(9.5,4.6),Q(2.5,4.6))
add('kamala','Bolt and arrow',"rgba(255,190,90,.65)",[MS[0],MS[1],(AW,'linear-gradient(160deg,#E9DEFF,#8A5FE6)'),MS[2],(tipA+fl_,'linear-gradient(160deg,#F4EEFF 0%,#A67CF5 60%,#5B34B8 100%)')],'msm,hawk',"Kamala's bolt with Kate's arrow through it: the two who start the team.")

# ---------- Spider-Man
a=img('smh'); al=vis(a)&(val(a)>40); t=T(bbox(al),r=27.5)
add('spider','The Stark suit',"rgba(255,60,50,.6)",[(tr(al,t),RED)],'smh','The Homecoming spider: straight cut legs, small and exact.')
a=img('ffh'); b_=cv2.GaussianBlur(a[:,:,:3],(0,0),2); hh=cv2.cvtColor(b_,cv2.COLOR_BGR2HSV); dk=((hh[:,:,1]<95))&(np.indices(hh.shape[:2])[1]>540)&(np.indices(hh.shape[:2])[1]<1370); dk=drop(holes(clean(dk,5,7),30000),2500)
def mirror(m,cx,left=True):
    h_,w_=m.shape; o=np.zeros_like(m); hw=min(cx,w_-cx); L=m[:,cx-hw:cx] if left else m[:,cx:cx+hw][:,::-1]; o[:,cx-hw:cx]=L; o[:,cx:cx+hw]=L[:,::-1]; return o
ab=[c for c in comps(dk) if c[0]>30000]; x0,_,x1,_=bbox(ab[0][1]); dk2=mirror(dk,int((x0+x1)//2)); dk2=clean(cv2.GaussianBlur(dk2*255,(0,0),3)>127,0,0); t=T(bbox(dk2),r=23.8,c=(32,32))
FFS=tr(dk2,t,opt=.9,turd=200); ed=tr(grow(dk2,5),t,opt=.9,turd=200)
web=Canvas()
for i in range(12): web.line([pol(i*30+15,3),pol(i*30+15,29)],.28)
for r_ in (10,17,24): web.poly([(0,0)]*3) ; web.line([pol(i*30+15,r_-(0)) for i in range(12)],.28,closed=True)
WB=web.d(turd=5)
RD='radial-gradient(circle at 42% 34%,#F0413C 0%,#C41C22 50%,#7A0A12 100%)'
a=img('nwh'); b_=cv2.GaussianBlur(a[:,:,:3],(0,0),2); hh=cv2.cvtColor(b_,cv2.COLOR_BGR2HSV); go=vis(a)&(hh[:,:,0]>9)&(hh[:,:,0]<32)&(hh[:,:,1]>45)&(hh[:,:,2]>105)&rad(a,0,.475); go=drop(holes(clean(go,5,9),600),2500)
ab=comps(go)[0]; x0,_,x1,_=bbox(ab[1]); g2=mirror(go,int((x0+x1)//2)); g2=clean(cv2.GaussianBlur(g2*255,(0,0),3.5)>127,0,0); t=T((32,32,1048,1048),r=28.6); 
g2=np.roll(g2,540-int((x0+x1)//2),axis=1); NW=tr(g2,t,opt=.9,turd=300); NE=tr(grow(g2,11),t,opt=.9,turd=300)
add('spider','Gold on red',"rgba(255,90,60,.6)",[(ring(29.4,27),'linear-gradient(160deg,#3A4A66 0%,#141C2A 60%,#060A12 100%)'),(circ(27.2),RD),(WB,'rgba(40,0,6,.5)'),(NE,'#16080A'),(NW,'linear-gradient(160deg,#FFEFC0 0%,#E8B653 45%,#A8701E 100%)')],'nwh','From No Way Home, the suit the gold spider spreads across.')
add('spider','The one he makes on the jet',"rgba(255,60,50,.6)",[(circ(29.4),RD),(WB,'rgba(40,0,6,.55)'),(ed,'#F1F4F8'),(FFS,'linear-gradient(160deg,#3B4452 0%,#14181F 60%,#05070A 100%)')],'ffh','From Far From Home: black with a white edge, on the red.')
# ---------- The Sony Spider-Men
a=img('spt'); al=vis(a); t=T(bbox(al),r=28,c=(32,32)); RAI=tr(al,t,opt=.6)
G='rgba(255,255,255,.25)'
add('verse',"Tobey's","rgba(255,255,255,.25)",[(RAI,'#00E5FF','translate(-1.8px,-1px)','screen'),(RAI,'#FF2DA0','translate(1.8px,1px)','screen')],'spt','The long-legged spider from the first films, with the same split shadow it has now.')
a=img('asm2w'); al=cv2.GaussianBlur((vis(a)&(sat(a)>80)).astype(np.uint8)*255,(0,0),2.2)>118; t=T(bbox(al),r=29.5,c=(32,32)); ASM=tr(al,t,opt=1.2,turd=200)
add('verse',"Andrew's","rgba(255,255,255,.25)",[(ASM,'#00E5FF','translate(-1.8px,-1px)','screen'),(ASM,'#FF2DA0','translate(1.8px,1px)','screen')],'asm2w','The Amazing one: legs that run almost to the ground. Same split shadow.')
a2=img('asm2w'); 
add('verse',"Both of them","rgba(255,255,255,.25)",[(RAI,'#00E5FF','','screen'),(ASM,'#FF2DA0','','screen')],'spt,asm2w',"Tobey's in blue, Andrew's in pink, white where they meet.")

# ---------- Thor
S0=T((0,0,1000,1000),r=1,c=(0,0))
def px(P,t): return [t(*p) for p in P]
HD=dict(
 sil=[(365,22),(398,30),(605,152),(615,168),(617,240),(626,262),(585,350),(447,662),(425,678),(358,735),(285,776),(248,768),(36,660),(22,640),(24,548),(17,540),(95,385),(118,305),(165,235),(205,150),(290,72)],
 face=[(358,84),(590,212),(404,628),(165,498)], lbev=[(290,74),(354,82),(165,496),(100,484)],
 lside=[(205,150),(290,74),(100,484),(24,545),(17,540),(95,385),(118,305),(165,235)], notch=[(186,222),(202,226),(178,300),(120,388),(100,388),(104,376),(150,310)],
 rbev=[(598,218),(620,258),(585,350),(447,662),(440,662),(408,628)], tband=[(398,34),(594,152),(586,206),(368,84)], tcor=[(365,22),(398,30),(362,84),(352,82),(290,74)], tr=[(605,152),(615,168),(617,250),(592,214),(596,154)],
 bband=[(166,506),(400,638),(345,712),(138,598)], sband=[(26,552),(96,494),(92,590),(26,632)], cor=[(100,487),(166,502),(137,600),(95,592)],
 bot=[(95,594),(137,601),(345,714),(360,735),(285,776),(248,768),(36,660),(24,638)], bcor=[(406,632),(440,664),(425,678),(360,735),(347,712)], crack=[(583,212),(590,216),(538,336),(510,356),(464,462),(466,500),(412,622),(404,620),(456,500),(456,458),(502,350),(530,330)])
a=img('mjol'); lum=cv2.GaussianBlur(cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2GRAY),(0,0),1.6)
kn=np.zeros(lum.shape,np.uint8); 
for k_ in ('tband','bband','sband'): 
    z=np.zeros(lum.shape,np.uint8); cv2.fillPoly(z,[np.array(HD[k_],np.int32)],1); z=shrink(z,7); kn|=(z&(lum>112)).astype(np.uint8)
kn=drop(kn,40)
def hammer(t,glow,hl=1.0,rot_=0):
    # handle along its own axis, shortened so the head stays big
    ux,uy=.8890,.4579; ox,oy=505,512; H=lambda u,v:(ox+u*ux-v*uy,oy+u*uy+v*ux)
    L=430*hl
    lay=[(poly(*px([H(-10,-52),H(L,-44),H(L,44),H(-10,52)],t)),'linear-gradient(180deg,#9A6A54 0%,#6B4334 55%,#3C241B 100%)')]
    wr='' 
    n=int(L//62)
    for i in range(n): 
        u=26+i*62; wr+=poly(*px([H(u-16,-52),H(u+6,-52),H(u+40,0),H(u+6,52),H(u-16,52),H(u+22,0)],t))
    lay.append((wr,'rgba(24,12,8,.72)'))
    lay.append((poly(*px([H(L-6,-52),H(L+44,-48),H(L+44,48),H(L-6,52)],t)),'linear-gradient(160deg,#E9EEF4,#8C96A6)'))
    c=[H(L+44,-16),H(L+120,-58),H(L+190,-30),H(L+190,34),H(L+118,54),H(L+44,20)]; ci=[H(L+44,2),H(L+112,34),H(L+168,20),H(L+168,-16),H(L+116,-36),H(L+44,-4)]
    lay.append((poly(*px(c,t))+poly(*px(ci,t)),'linear-gradient(180deg,#9A6A54,#4E2F24)'))
    q_=lambda k_:poly(*px(HD[k_],t))
    lay+=[(q_('sil'),'#1A1F27'),(q_('lside'),'linear-gradient(160deg,#AEB6C0,#6C7682)'),(q_('notch'),'#1A1F27'),(q_('lbev')+q_('tcor')+q_('cor')+q_('bcor'),'linear-gradient(160deg,#FFFFFF 0%,#E8ECF1 60%,#C4CBD4 100%)'),(q_('face'),'linear-gradient(150deg,#DDE2E8 0%,#B4BCC6 45%,#8A94A0 100%)'),(q_('rbev')+q_('tr'),'linear-gradient(160deg,#C2C9D2,#7D8793)'),(q_('bot'),'linear-gradient(160deg,#8E98A4,#4C5561)'),(q_('tband')+q_('bband')+q_('sband'),'#14181E'),(tr(kn,t,turd=40,opt=.8),'#AEB6C0'),(q_('crack'),'rgba(20,24,30,.7)')]
    return lay
t=T((17,22,1010,860),r=31.5,c=(33,31.5),fit='circ')
add('mjolnir','The hammer',"rgba(170,215,255,.7)",hammer(t,0),'mjol','Traced off the prop: the cut corners, the knotwork bands, the wrapped grip and the strap.')
def rt(ang,k_,cx,cy,ox=32,oy=32):
    A=math.radians(ang); return lambda x,y:(ox+((x-cx)*math.cos(A)-(y-cy)*math.sin(A))*k_,oy+((x-cx)*math.sin(A)+(y-cy)*math.cos(A))*k_)
t=rt(62.7,.0535,560,540,32,30)
def boltp(P,w):  # a jagged streak tapering to a point
    c=Canvas(); 
    for i in range(len(P)-1): c.line([P[i],P[i+1]],w*(1-i/len(P))+.35)
    return c
BL1=Canvas(); 
for P,w in (([(8,2),(12,9),(9.5,12),(15,19),(12.6,22),(19,29)],1.7),([(56,3),(51,9),(54,13),(48,18.5),(50.5,22),(45,28)],1.7),([(12,9),(5,16),(7,20),(3.6,27)],.9),([(54,13),(60,20),(57.6,24),(61,31)],.9),([(15,38),(9,43),(12,47),(7,54)],1),([(49,37),(55,43),(52,47),(57,55)],1)):
    for i in range(len(P)-1): BL1.line([P[i],P[i+1]],w*(1-.7*i/len(P)))
hl=hammer(t,0,hl=.98)
add('mjolnir','Raised, in the storm',"rgba(120,190,255,.95)",[(BL1.d(turd=5),'linear-gradient(180deg,#FFFFFF,#8FD0FF)')]+hl,'mjol,thorA','The same hammer held up, with the lightning coming in.')
a=img('thor'); al=vis(a); wh=al&(val(a)>128); bk=al&(val(a)<=128); t=T(bbox(al),r=29,c=(32,30.6))
add('mjolnir','The knot',"rgba(170,215,255,.6)",[(tr(solid(al)&al.astype(np.uint8),t,turd=60),'#10151D'),(tr(wh,t,turd=60),STEEL)],'thor',"The first film's own mark, the one on the side of the hammer. No hammer at all.")

# ---------- third ones
a=img('gotg3'); al=solid(vis(a)); g=cv2.cvtColor(cv2.GaussianBlur(a[:,:,:3],(0,0),2),cv2.COLOR_BGR2GRAY).astype(np.float32); lm=cv2.GaussianBlur(g,(0,0),22); d=(((g-lm)>-3)&(al>0)).astype(np.uint8)
inn=shrink(al,14); d=(d|((al>0)&(inn==0)&0)).astype(np.uint8); d=holes(d,1400); d=drop(d,1500); d=cv2.GaussianBlur(d*255,(0,0),3)>127; d=mirror(d.astype(np.uint8),540); t=T(bbox(al),r=28.8)
star=rad(a,0,.21,.5,.6)
add('starlord','The last crest',"rgba(255,180,90,.6)",[(tr(al,t),'linear-gradient(170deg,#3A2A12 0%,#150E05 100%)'),(tr(d,t,turd=300,opt=.9),'radial-gradient(circle at 32px 37px,#FFE2B0 0%,#E9A256 17px,#D9A640 19px,#F2D080 30px,#A8782A 42px)')],'gotg3','From Vol. 3: star, ring and flame in one piece of metal.')
a=img('im3'); h=hsv(a); inside=rad(a,0,.395); goldm=vis(a)&inside&(h[:,:,0]>=9)&(h[:,:,0]<40); Rg=comps(goldm); face=union([c[1] for c in Rg[1:3]+Rg[3:6]]); eyes=union([c[1] for c in Rg[6:8]]); 
al=(vis(a)&inside&(goldm==0)).astype(np.uint8); red=[c for c in comps(al)][0][1]; sil=solid(union([red]))
print('im3',[(c[0],c[2][:4].tolist()) for c in Rg[:9]])
t=T(bbox(sil),r=28.8,c=(32,32)); fc=[c for c in Rg if c[0]<200000][:6]; ey=[c for c in Rg if c[2][1]>480 and c[2][3]<90 and c[2][2]<160][:2]
fm=union([c[1] for c in fc if not any(c[1] is e[1] for e in ey)])
add('arc','The faceplate',"rgba(255,120,80,.6)",[(tr(grow(sil,8),t),'#120405'),(tr(sil,t),RED),(tr(fm,t),GOLD),(tr(union([e[1] for e in ey]),t),'radial-gradient(circle at 32px 34px,#FFFFFF 0%,#BDF3FF 60%,#5FD2F5 100%)')],'im3','The helmet from his own mark, eyes lit. No reactor.')
a=img('bpwf'); al=vis(a); g=cv2.cvtColor(cv2.GaussianBlur(a[:,:,:3],(0,0),3.2),cv2.COLOR_BGR2GRAY).astype(np.float32); lm=cv2.GaussianBlur(g,(0,0),34); e=((g-lm)>-5)&al
e=drop(holes(e,260),500); t=T(bbox(solid(al)),r=29,c=(32,32)); e=mirror(e,int((bbox(solid(al))[0]+bbox(solid(al))[2])//2))
add('claws','The shield',"rgba(150,100,255,.65)",[(tr(solid(al),t),'linear-gradient(170deg,#2A1C52 0%,#0B0716 100%)'),(tr(e,t,turd=300,opt=1.2),STEEL)],'bpwf',"Wakanda Forever's mark: the panther's face carved into a shield.")

# ---------- Werewolf by Night
a=img('wbn'); al=vis(a); rd=al&(sat(a)>120); gr_=al&~rd; gr_=drop(clean(gr_,0,3),260); rd=drop(clean(rd,0,3),400); t=T(bbox(al),r=30,c=(32,32),fit='box')
add('bloodstone','The wolf',"rgba(255,60,50,.6)",[(tr(gr_,t,turd=200,opt=1),'linear-gradient(170deg,#FFFFFF 0%,#C9CFD8 50%,#7E8996 100%)'),(tr(rd,t,turd=200,opt=1),'linear-gradient(160deg,#FF8A7A,#F0201C 60%,#A80A10)')],'wbn',"There is an actual one: the wolf from the special's own art, with the man in its brow.")
hh_,ww_=al.shape; yy,xx=np.mgrid[:hh_,:ww_]; teeth=gr_.copy(); teeth[~((yy>690)&(yy<1080)&(xx>300)&(xx<780))]=0
eyr=rd.copy(); z=(np.abs(xx-540)<330)&(yy>70)&(yy<560)

eyr2=rd.copy(); 
# in the dark: only his eyes, his nose line and his teeth
c=Canvas()
BIG=T(bbox((teeth|rd)>0),r=29,c=(32,32))
add('bloodstone','In the dark',"rgba(255,50,40,.75)",[(tr(teeth,BIG,turd=120,opt=1),'linear-gradient(170deg,#FFFFFF 0%,#D5DCE4 60%,#8C96A6 100%)'),(tr(rd,BIG,turd=200,opt=1),'linear-gradient(160deg,#FFB0A0,#FF2A1E 50%,#B00A10)')],'wbn','The same wolf, only what you would see at night: the eyes and the teeth.')
# the stone as it is on screen: rough, red, lit from inside, held in dark twisted metal
def mir(P): return [(64-x,y) for x,y in P]
ST=[(32,9.5),(42,13),(48.5,21),(49.6,33),(45,45.5),(35.5,54),(26,52.6),(17.4,44),(14.2,31),(17,19),(24,12)]
IN=[(33,20),(40,24.5),(41.6,33),(36.5,41.5),(28,41),(22.8,33),(25,24)]
FC=[]; n_=len(ST); 
import random; random.seed(7)
shade=['#FF8A78','#FF5545','#E8241E','#C41418','#9A0C14','#7A0710','#8E0A12','#B51217','#D8201D','#F04438','#FF7262']
for i in range(n_):
    a_,b__=ST[i],ST[(i+1)%n_]; ia=IN[int(i*7/n_)%7]; ib=IN[int((i+1)*7/n_)%7]
    FC.append((poly(a_,b__,ib,ia) if ia!=ib else poly(a_,b__,ia),shade[i]))
cv_=Canvas()
random.seed(11)
def vine(a0,a1,r0,r1,w,wob):
    pts=[]; k_=26
    for i in range(k_+1):
        u=i/k_; an=a0+(a1-a0)*u; r_=r0+(r1-r0)*u+wob*math.sin(u*math.pi*3.2+a0); pts.append(pol(an,r_))
    for i in range(k_): cv_.line([pts[i],pts[i+1]],w*(1-.55*abs(2*i/k_-1))+.3)
for a0_,a1_,r0,r1,w,wo in ((-40,120,27.4,22.4,2.6,1.1),(80,240,23,27.6,2.6,1.1),(200,350,27.6,22.8,2.6,1.1),(20,170,22.4,27.4,1.7,1.5),(150,300,27,22.6,1.7,1.5),(260,420,22.6,27.2,1.7,1.5)): vine(a0_,a1_,r0,r1,w,wo)
for an in (14,86,158,230,302): 
    p=[pol(an,24),pol(an+7,20.5),pol(an+16,17.4),pol(an+27,16.4)]
    for i in range(3): cv_.line([p[i],p[i+1]],1.9-i*.55)
    q__=[pol(an,24),pol(an-6,28),pol(an-13,30.4)]
    for i in range(2): cv_.line([q__[i],q__[i+1]],1.5-i*.5)
add('bloodstone','The stone, corrected',"rgba(255,50,40,.85)",FC+[(poly(*IN),'radial-gradient(circle at 32px 30px,#FFF1D8 0%,#FFB27A 35%,#FF4A34 100%)'),(cv_.d(turd=5),'linear-gradient(160deg,#8E7470 0%,#4A3436 40%,#1C1012 100%)')],'bs,veru','On screen it is a rough red stone caught in dark twisted metal, lit from inside. No gold, no pendant.')

# ---------- Hulk, third: his own Avengers A, in cracked stone
EM=json.load(open('emblems.json')); AV=EM['avengers']['l']
random.seed(5); c=Canvas(); rows=[]
br=Canvas(); y=3.5; k_=0
while y<61:
    x=-6+(k_%2)*4.2
    while x<68:
        w_=random.uniform(7,9.6); d_=max(math.hypot(px_-32,py_-32) for px_,py_ in ((x,y),(x+w_,y),(x,y+4.6),(x+w_,y+4.6)))
        mid=math.hypot(x+w_/2-32,y+2.3-32)
        if d_<30.5 and mid>16.5: br.poly([(x+.35,y+.35),(x+w_-.35,y+.35),(x+w_-.35,y+4.35),(x+.35,y+4.35)])
        x+=w_
    y+=4.9; k_+=1
cr2=Canvas()
for P_ in ([(44,16),(41,21),(43,25),(39,30),(41,34)],[(27,33),(30,37),(28,41),(32,45),(29,49)],[(37,37),(34,34),(35,30)],[(20,52),(23,49),(22,46)],[(46,26),(43,28)],[(33,40),(37,41),(40,45)]):
    for i in range(len(P_)-1): cr2.line([P_[i],P_[i+1]],.95-.12*i)
add('gamma','His A, in stone',"rgba(140,220,80,.7)",[(circ(24),'radial-gradient(circle at 32px 32px,#F3FFD0 0%,#A6E05A 35%,#4C8A24 75%,rgba(39,72,26,0) 100%)'),(br.d(turd=5),'linear-gradient(160deg,#A9B59A 0%,#66735A 50%,#343D2C 100%)'),(AV[0]['d'],'#0D1608'),(AV[1]['d'],'linear-gradient(160deg,#E3F0C8 0%,#9DB87C 45%,#5F7A44 100%)'),(cr2.d(turd=3),'#1C2A12')],'hulkA','From Age of Ultron: every Avenger had their own A, and his was cracked stone with gamma light behind it.')

# ---------- Doctor Strange & Wong
OR='radial-gradient(circle at 32px 32px,#FFF6D8 0px,#FFD27A 10px,#FF9A2E 22px,#F0660E 30px)'
def sq(r,rot_,w,c): c.line([pol(rot_+i*90,r) for i in range(4)],w,closed=True)
def gon(n,step,r,rot_,w,c):
    for i in range(n): c.line([pol(rot_+i*360/n,r),pol(rot_+(i+step)*360/n,r)],w)
c=Canvas(); sq(29.6,0,.95,c); sq(29.6,45,.95,c); c.ring(32,32,17.4,1.5); c.ring(32,32,15.4,.45); gon(12,5,15.4,0,.42,c); gon(12,4,15.4,15,.42,c); gon(6,1,8.2,0,.5,c); c.ring(32,32,8.2,.5); c.ring(32,32,3.4,.7)
for i in range(8): x,y=pol(i*45,22.2) if i%2 else pol(i*45,22.2); c.ring(x,y,3.7,.5); c.disc(x,y,.9)
add('agamotto','The shield he casts',"rgba(255,140,40,.95)",[(circ(17.4),'rgba(255,120,30,.18)'),(c.d(turd=5),OR)],'mandala,mandala2','Eldritch light, drawn from the film\'s own design sheet: two squares, the wheel inside, a small ring at every crossing.')
random.seed(4); c=Canvas(); hot=Canvas(); 
for i in range(64): c.line([pol(i*5.625,22.6+random.uniform(-.5,.5)),pol(i*5.625+7,22.6+random.uniform(-.5,.5))],random.uniform(1.6,3))
for i in range(120): c.line([pol(i*3,22),pol(i*3+3.4,22)],1.4)
for i in range(74):
    an=random.uniform(0,360); r0=random.uniform(21,24); ln=random.choice([5,8,11,15]); out=random.uniform(1.5,6.6); 
    p=[pol(an+ln*2*u,r0+out*u*u*1.0) for u in (0,.25,.5,.75,1)]
    for j in range(4): c.line([p[j],p[j+1]],max(.28,1.15*(1-j/4)))
for i in range(120): hot.line([pol(i*3,22.4),pol(i*3+3.4,22.4)],.9)
add('agamotto','The gateway',"rgba(255,140,40,.95)",[(circ(21.6),'radial-gradient(circle at 32px 40px,#FFF3D0 0%,#F2B25E 22%,#A8571E 52%,#3A1A0C 100%)'),(c.d(turd=5),OR),(hot.d(turd=5),'#FFF6D8')],'ringport,mandala2','What the sling ring opens: a circle of spinning sparks, light coming through from the other side.')
a=img('sanc'); al=solid(vis(a)); g=cv2.GaussianBlur(cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2GRAY),(0,0),5); dk_=(g<88)&(al>0); dk_=drop(holes(clean(dk_,9,9),900),4000); t=T(bbox(al),r=29.4)
c=Canvas(); 
for r_ in (5.2,11.5,18.5,24.6): c.ring(32,32,r_,.32)
for i in range(24): c.line([pol(i*15,5.2),pol(i*15,29)],.28)
add('agamotto','The Sanctum window',"rgba(255,170,70,.8)",[(circ(29.4),'radial-gradient(circle at 32px 32px,#FFF9E8 0%,#FFE0A0 35%,#FFAE4A 75%,#D9741C 100%)'),(c.d(turd=5),'rgba(120,60,10,.55)'),(tr(dk_,t,turd=300,opt=1),'linear-gradient(160deg,#2B2019 0%,#0F0A08 100%)')],'sanc','The Seal of the Vishanti, the round window at 177A Bleecker Street. The film uses it as his mark.')

# ---------- Nick Fury
a=img('fury1'); h_,w_=a.shape[:2]; cr_=a[:int(h_*.3),int(w_*.34):int(w_*.72)][:,:,:3]; cr_=cv2.resize(cr_,(1200,int(1200*cr_.shape[0]/cr_.shape[1])),interpolation=cv2.INTER_CUBIC); L=cv2.cvtColor(cr_,cv2.COLOR_BGR2GRAY); print('fury',cr_.shape)

fx=T((6,16,436,512),r=28.6,c=(32,32),fit='box'); Z=lambda P,smooth=True,n=6: poly(*pxx(spline(P,n=n) if smooth else P,fx))
HEAD=[(200,20),(142,36),(96,72),(62,122),(46,182),(40,234),(46,274),(56,318),(66,352),(84,384),(100,404),(122,424),(140,448),(148,474),(168,500),(214,516),(262,500),(312,462),(356,412),(392,344),(420,300),(432,250),(432,200),(412,164),(388,150),(372,126),(346,92),(306,54),(256,28)]
SH=[(312,58),(346,92),(372,126),(388,150),(412,164),(432,200),(432,250),(420,300),(392,344),(356,412),(312,462),(262,500),(236,508),(262,470),(290,430),(292,372),(276,330),(284,280),(276,220),(284,160),(316,110)]
HI=[(196,30),(150,46),(108,80),(78,126),(60,184),(54,232),(90,262),(120,262),(150,236),(196,216),(236,206),(262,150),(276,104),(258,54),(228,34)]
CH=[(208,350),(250,330),(274,316),(270,360),(250,396),(222,404),(204,388),(196,368)]; NOSE=[(118,330),(136,350),(150,364),(176,372),(190,384),(176,398),(150,402),(126,414),(112,396),(110,366)]
PATCH=[(118,284),(132,252),(162,231),(198,222),(232,228),(254,250),(256,286),(244,316),(218,338),(186,346),(156,334),(132,310)]
SH2=[(150,250),(176,238),(204,236),(214,246),(190,254),(160,268),(144,280),(140,270)]
S1=[(40,232),(80,252),(122,266),(120,288),(76,272),(42,252)]; S2=[(252,278),(300,284),(350,284),(398,272),(400,286),(352,298),(300,298),(254,292)]
EAR=[(386,162),(410,170),(424,202),(424,248),(410,276),(388,284),(372,270),(362,236),(364,192)]; EARI=[(390,180),(408,190),(414,216),(410,244),(396,262),(386,250),(394,226),(382,206)]
BROW=[(50,318),(74,318),(118,326),(120,336),(78,332),(54,334)]; EYE=[(74,348),(92,338),(116,346),(118,362),(98,366),(80,362)]; WH=[(82,350),(94,343),(110,349),(108,358),(94,360)]
MU=[(136,430),(168,418),(208,402),(244,404),(268,424),(276,450),(258,452),(240,432),(204,430),(170,446),(156,468),(146,456)]; LIP=[(168,462),(204,446),(244,440),(236,456),(200,472),(170,482)]
GO=[(158,486),(196,480),(238,464),(258,456),(270,462),(262,490),(228,512),(188,510)]
COL=[(228,520),(262,486),(280,452),(344,418),(396,372),(426,304),(452,320),(452,520)]
add('fury','The face',"rgba(170,195,230,.6)",[(Z(HEAD),'linear-gradient(150deg,#B5794F 0%,#8A5233 45%,#4A2817 100%)'),(Z(SH),'rgba(38,18,12,.72)'),(Z(HI),'linear-gradient(150deg,#EBB98C 0%,#C98C60 60%,rgba(201,140,96,.3) 100%)'),(Z(CH)+Z(NOSE),'linear-gradient(150deg,#E2AC80,#B5794F)'),(Z(EAR),'#8A5233'),(Z(EARI),'#3A1E12'),(Z(BROW)+Z(EYE)+Z(MU)+Z(GO),'#150D0B'),(Z(WH),'#E9E2D8'),(poly(*pxx([(94,346),(104,348),(104,358),(94,358)],fx)),'#150D0B'),(Z(LIP),'#7A4636'),(Z(S1)+Z(S2),'#10131A'),(Z(COL,False),'linear-gradient(160deg,#2B3342 0%,#0D1119 70%)'),(Z(PATCH),'linear-gradient(150deg,#3E4858 0%,#141922 45%,#05070B 100%)'),(Z(SH2),'rgba(190,205,230,.55)')],'fury1',"Now the patch is on him. Drawn over the Avengers poster.")
a=img('saber'); al=vis(a); t=T(bbox(al),r=29.4,c=(32,32))
add('fury','S.A.B.E.R.',"rgba(130,185,255,.65)",[(tr(al,t),'linear-gradient(160deg,#FFFFFF 0%,#C6D6EC 40%,#6E8DB8 100%)')],'saber','The mark of the station he runs up in orbit, from The Marvels and Secret Invasion.')
def rr(x0,y0,x1,y1,r): return 'M%s %sL%s %sQ%s %s %s %sL%s %sQ%s %s %s %sL%s %sQ%s %s %s %sL%s %sQ%s %s %s %sZ'%tuple(map(f,(x0+r,y0,x1-r,y0,x1,y0,x1,y0+r,x1,y1-r,x1,y1,x1-r,y1,x0+r,y1,x0,y1,x0,y1-r,x0,y0+r,x0,y0,x0+r,y0)))
S8=star8(11.2,7.8,3.3,32,23); l8,d8=facets(S8,32,23)
arrow=lambda x,y,a_:poly(*[(x+1.5*math.cos(math.radians(a_+k)),y+1.5*math.sin(math.radians(a_+k))) for k in (0,130,230)])
add('fury','The pager',"rgba(255,170,90,.6)",[(rr(22,1.6,42,6,1.6),'#1B212C'),(rr(10,4,54,60.4,6.5),'linear-gradient(150deg,#C9BFAE 0%,#8A8172 35%,#4E483F 70%,#8A8172 100%)'),(rr(13.2,7.2,50.8,57.2,4.4),'#0D0F13'),(rr(15.6,9.6,48.4,37.4,2),'linear-gradient(180deg,#8E1218 14%,#D02A2C 30%,#C9262A 36%,#5A1A48 41%,#24488C 46%,#132552 60%)'),(poly((15.6,17.5),(26.2,23.3),(25.2,25.8),(15.6,21.4))+poly((48.4,17.5),(48.4,21.4),(38.8,25.8),(37.8,23.3)),'#E0B04A'),(l8,'#FFF0BE'),(d8,'#C8892B'),(rr(16,40.4,25.2,54.4,1.6)+rr(27.4,40.4,36.6,54.4,1.6)+rr(38.8,40.4,48,54.4,1.6),'linear-gradient(180deg,#A79D8C,#5E574C)'),(arrow(20.6,47.4,180)+arrow(43.4,47.4,0)+ring(1.9,1.2,32,47.4),'#1B1812')],'pager,cm','What he drops in the street at the end of Infinity War, her star on the screen.')

# ---------- The Watcher (grid2 px, mirrored about x=467)
mx=lambda P:[(934-x,y) for x,y in P]
def sym(P): return P+mx(P)[::-1]     # a left outline from top to bottom, closed with its mirror
W_=T((92,0,842,760),r=29.4,c=(32,32.5),fit='box')
WZ=lambda P,sm=False,n=6: poly(*pxx(spline(P,n=n) if sm else P,W_))
c1=spline([(170,2),(212,54),(270,92),(330,108),(400,112)],closed=False); c2=spline([(400,540),(300,528),(268,478),(214,400),(156,330),(118,254),(100,180)],closed=False); c3=spline([(100,180),(140,212),(208,242)],closed=False)
cl_=c1+[(467,112),(467,560)]+c2+c3+[(208,242),(196,150)]
COLL=WZ(cl_)+WZ(mx(cl_)[::-1])
ci_=spline([(196,60),(250,104),(320,130),(330,300),(320,480),(284,470),(226,392),(176,326),(142,250)],closed=False)+[(224,262),(214,170)]
COLI=WZ(ci_)+WZ(mx(ci_)[::-1])
hd=spline([(467,86),(400,94),(345,126),(312,180),(299,250),(300,320),(306,380),(318,440),(340,494),(376,546),(420,574),(467,580)],closed=False)
HD_=WZ(sym(hd)); ear=[(300,330),(282,322),(280,346),(292,394),(308,430),(322,430),(312,370)]; ER=WZ(ear,True)+WZ(mx(ear)[::-1],True)
rim=spline([(345,126),(312,180),(299,250),(300,320),(306,380),(318,440),(340,494),(376,546)],closed=False)+spline([(376,546),(356,480),(346,420),(346,380),(332,330),(318,260),(326,190),(345,126)],closed=False)
rimL=WZ(rim); rimR=WZ(mx(rim)[::-1])
eyL=[(366,386),(384,378),(408,384),(430,397),(410,404),(384,402)]; EYE_=WZ(eyL)+WZ(mx(eyL)[::-1])
br=[(340,366),(362,358),(396,368),(432,388),(448,396),(440,408),(424,408),(438,398),(408,378),(384,370),(360,378),(364,394),(350,392)]
nb=[(424,440),(414,458),(424,474),(444,466),(450,480),(467,484),(467,472),(452,462),(438,456)]
fo=[(400,430),(388,464),(378,500),(388,492),(400,462)]; mo=[(400,512),(430,502),(467,508),(467,516),(430,512),(404,520)]; ch_=[(424,540),(446,534),(467,536),(467,543),(446,541),(428,546)]
LN=''.join(WZ(P)+WZ(mx(P)[::-1]) for P in (br,nb,fo,mo,ch_))
nk=WZ(sym([(400,540),(330,520),(300,560),(300,640),(467,690)]))
dr=spline([(467,622),(400,600),(330,548),(270,512),(196,484),(130,540),(98,640),(92,764)],closed=False); DRP=WZ(sym(dr))
fold=[ [(250,520),(300,590),(376,660),(467,690),(467,700),(372,674),(290,606),(238,528)],[(150,560),(210,650),(300,722),(400,758),(414,768),(300,740),(196,666),(140,574)] ]
FO=''.join(WZ(P,)+WZ(mx(P)[::-1]) for P in fold)
BLU='linear-gradient(180deg,#3E63C8 0%,#1F3D94 50%,#0C1C52 100%)'
add('watcher','His face',"rgba(130,190,255,.75)",[(COLL,BLU),(COLI,'rgba(6,14,48,.6)'),(nk,'#5E3216'),(DRP,'linear-gradient(180deg,#4A72DA 0%,#24459F 60%,#0C1C52 100%)'),(FO,'rgba(6,14,48,.65)'),(ER,'#7A421E'),(HD_,'linear-gradient(170deg,#C47A44 0%,#96541F 50%,#5E3216 100%)'),(rimL,'linear-gradient(180deg,#FFE27A,#F0B93A)'),(rimR,'linear-gradient(180deg,#FFFFFF,#BFD8FF)'),(LN,'#2E1608'),(EYE_,'#FFFFFF')],'uatu2','Uatu himself, collar and all. Nobody has to know the symbol first.')
# as he shows in the sky: a shape full of stars
random.seed(9); c=Canvas(); 
SIL=[COLL,DRP,HD_]
stars=Canvas(); inside_=Canvas()
for P in (cl_,mx(cl_)): inside_.poly(pxx(P,W_))
inside_.poly(pxx(sym(hd),W_)); inside_.poly(pxx(sym(dr),W_)); inside_.poly(pxx(sym([(400,540),(330,520),(300,560),(300,640),(467,690)]),W_))
n_=0
while n_<74:
    x,y=random.uniform(4,60),random.uniform(4,61)
    if inside_.m[int(y*20),int(x*20)] and not (18<x<46 and 27<y<35): stars.disc(x,y,random.choice([.22,.3,.3,.42,.6])); n_+=1
for x,y,r_ in ((14.5,44,1.7),(49.5,50,2),(38,15,1.5)): stars.poly([(x,y-r_),(x+.3,y-.3),(x+r_,y),(x+.3,y+.3),(x,y+r_),(x-.3,y+.3),(x-r_,y),(x-.3,y-.3)])
SILm=inside_.m; big=grow(SILm,7); 
ey2=WZ([(352,392),(380,374),(412,382),(438,400),(410,408),(378,406)])+WZ(mx([(352,392),(380,374),(412,382),(438,400),(410,408),(378,406)])[::-1])
fl2=poly((13,32.35),(32,31.6),(51,32.35),(32,33.1))
sz=lambda x,y:(x/20,y/20)
add('watcher','In the stars',"rgba(110,200,255,.9)",[(path(big,sz),'linear-gradient(200deg,#D8F4FF 0%,#5FC0FF 40%,#2F6BE0 100%)'),(path(SILm,sz),'radial-gradient(circle at 30% 82%,#8B3FC8 0%,rgba(80,40,160,0) 34%),radial-gradient(circle at 74% 74%,#1FA7B8 0%,rgba(20,90,140,0) 36%),linear-gradient(180deg,#0B1236 0%,#0D1640 50%,#1A1D5E 100%)'),(stars.d(turd=2),'#EAF6FF'),(poly(*pxx(sym(hd),W_))+poly(*pxx(sym([(467,94),(402,101),(351,132),(319,184),(306,251),(307,320),(313,379),(325,437),(346,489),(380,540),(422,567),(467,573)]),W_)[::-1]),'rgba(120,205,255,.7)'),(fl2,'rgba(140,220,255,.5)'),(ey2,'#FFFFFF')],'uatu4','How he shows himself in the sky: a shape cut out of space, two lit eyes.')
# through the broken glass
random.seed(21); C0=(32,32); ang=[8,47,83,128,171,214,252,291,330]; R1=[random.uniform(9.5,13) for _ in ang]; R2=[29.4]*len(ang)
SHD=[]; tone=['#17306E','#1E4696','#2A5FBE','#16508C','#1F7FA8','#3A3FA8','#5A3FB0','#2B2F86','#1A5FA0']
g_=.55
def shard(P,g=.55):
    cx=sum(p[0] for p in P)/len(P); cy=sum(p[1] for p in P)/len(P); o=[]
    for x,y in P: d=math.hypot(x-cx,y-cy); k=max(0,(d-g))/d; o.append((cx+(x-cx)*k,cy+(y-cy)*k))
    return o
for i in range(len(ang)):
    a0_,a1_=ang[i],ang[(i+1)%len(ang)]+(360 if i==len(ang)-1 else 0); p0,p1=pol(a0_,R1[i]),pol(a1_,R1[(i+1)%len(ang)])
    mid=(a0_+a1_)/2+random.uniform(-7,7); rm=random.uniform(19,23); q=pol(mid,rm)
    o0,o1=pol(a0_,29.4),pol(a1_,29.4); arc_=[pol(a0_+(a1_-a0_)*u/6,29.4) for u in range(7)]
    SHD.append((poly(*shard([p0,q]+[o0])),'linear-gradient(160deg,%s,#0A1540)'%tone[i])); SHD.append((poly(*shard([p1,o1,q])),'linear-gradient(200deg,%s,#0A1540)'%tone[(i+3)%9])); SHD.append((poly(*shard([q]+arc_)),'linear-gradient(180deg,%s,#0E1B52)'%tone[(i+5)%9]))
    SHD.append((poly(*shard([p0,q,p1])),'linear-gradient(180deg,%s,#0E1B52)'%tone[(i+1)%9]))
core=[pol(ang[i],R1[i]) for i in range(len(ang))]
eyb=lambda s_:[(32+s_*x,y) for x,y in ((3.4,32.9),(6.6,30.2),(11,29.1),(15.2,30.5),(12.2,33),(7.6,33.9))]
add('watcher','Behind the glass',"rgba(110,190,255,.85)",[(circ(29.8),'#9FD8FF')]+SHD+[(poly(*shard(core,.4)),'radial-gradient(circle at 32px 32px,#2F6BE0,#12245E)'),(poly(*eyb(1))+poly(*eyb(-1)[::-1]),'linear-gradient(180deg,#FFFFFF,#CFEFFF)')],'uatu4,uatu','The cracked worlds from the opening, with his eyes on all of them.')

# ---------- Incursions: Doom (grid3 px, squared up about x=455)
D_x=lambda P:[(910-x,y) for x,y in P]
def syd(P): return P+D_x(P)[::-1]
DT=T((60,88,850,920),r=29.2,c=(32,32),fit='box'); DZ=lambda P,sm=False: poly(*pxx(spline(P,n=6) if sm else P,DT)); D2=lambda P,sm=False: DZ(P,sm)+DZ(D_x(P)[::-1],sm)
ho=spline([(455,90),(380,94),(334,120),(300,164),(232,216),(180,290),(148,380),(126,490),(106,610),(92,740),(74,850),(60,930)],closed=False)
HOOD=DZ(syd(ho)); hi_=spline([(455,140),(380,146),(300,206),(232,286),(196,380),(178,500),(168,640),(170,780),(196,900),(230,930)],closed=False); HIN=DZ(syd(hi_))
fold_=[(334,120),(300,164),(232,216),(180,290),(148,380),(126,490),(106,610),(92,740),(118,744),(132,620),(154,500),(178,392),(212,304),(262,236),(320,184),(350,140)]
fc=[(455,236),(372,246),(312,284),(268,342),(242,404),(228,470),(224,560),(228,660),(240,770),(272,836),(340,884),(400,902),(455,906)]
FAC=DZ(syd(fc)); 
brw=[(436,440),(442,398),(420,372),(330,352),(268,372),(246,414),(300,412),(352,430),(392,446)]
fram=[(258,452),(252,508),(280,524),(410,506),(424,456),(380,444)]; hole=[(270,462),(266,500),(288,510),(400,494),(410,464),(376,456)]
gl=[(284,484),(306,470),(352,466),(396,474),(390,490),(340,500),(300,498)]
nL=[(455,452),(438,456),(432,508),(398,580),(404,600),(455,606)]
ck=[(404,520),(330,628),(300,650),(312,664),(338,644),(414,536)]
plate=[(240,612),(278,604),(308,632),(320,680),(322,860),(300,850),(296,690),(284,646),(262,630),(240,636)]
pl2=[(244,680),(262,684),(274,720),(284,836),(266,820),(254,730),(243,704)]
mth=[(455,664),(400,668),(376,694),(368,740),(330,764),(340,776),(386,756),(396,712),(420,700),(455,698)]
mhole=[(455,674),(404,680),(388,712),(455,704)]
grl=[(455,682),(420,684),(414,702),(455,698)]
chn=spline([(455,790),(400,800),(372,830),(360,872)],closed=False)+[(388,892),(455,900)]
chl=spline([(455,756),(396,766),(356,800),(338,860)],closed=False)+spline([(350,866),(368,816),(402,782),(455,772)],closed=False)
fhd=[(400,300),(420,356),(436,372),(430,376),(410,358),(392,306)]
METAL='linear-gradient(160deg,#F2F5F8 0%,#B4BCC6 35%,#6C7682 70%,#3A424D 100%)'
def doom(hood,inn,edge,eye,met=METAL,dk='#12161C'):
    return [(HOOD,hood),(D2(fold_),edge),(HIN,inn),(FAC,met),(poly(*pxx([(455,236)]+[(910-x,y) for x,y in fc]+[(455,906)],DT)),'rgba(10,14,20,.26)'),(D2(fhd)+D2(ck)+D2(plate)+D2(pl2)+D2(chl),dk),(D2(brw),'linear-gradient(170deg,#FFFFFF 0%,#C2C9D2 50%,#7D8793 100%)'),(D2(fram),dk),(D2(hole),'#05070A'),(D2(gl),eye),(DZ(nL),'#EDF1F5'),(DZ(D_x(nL)[::-1]),'#7A8490'),(D2(mth),dk),(D2(grl),'#8C96A6'),(D2(chn),'rgba(255,255,255,.28)')]
add('incursion','Doom',"rgba(70,170,95,.6)",doom('linear-gradient(170deg,#4E8F62 0%,#24603A 45%,#0C2C18 100%)','radial-gradient(circle at 50% 45%,#0C1510 0%,#050907 100%)','linear-gradient(200deg,rgba(190,235,200,.55),rgba(70,130,90,.25))','radial-gradient(circle at 32px 30px,#F4FFF4 0%,#A6F2B4 60%,#58C878 100%)'),'doom,popc','The mask off his portrait. This box only opens after Doomsday, so he spoils nothing.')
halo=''.join(poly(pol(i*15-3.4,25.5),pol(i*15,30.6 if i%2==0 else 28),pol(i*15+3.4,25.5)) for i in range(24))
def scaled(l,k=.86,dy=2.6):
    import re
    def fx_(d):
        out=[]; toks=re.findall(r'[A-Za-z]|-?\d*\.?\d+',d); i=0; xy=0
        for t_ in toks:
            if t_.isalpha(): out.append(t_); xy=0
            else: v=float(t_); out.append(f(32+(v-32)*k) if xy%2==0 else f(32+(v-32)*k+dy)); xy+=1
        s_='' 
        for a_ in out: s_+=(a_ if a_.isalpha() else (a_ if (s_ and s_[-1].isalpha()) else ' '+a_))
        return s_
    return [(fx_(x[0]),)+tuple(x[1:]) for x in l]
add('incursion','God Emperor Doom',"rgba(255,220,130,.75)",[(halo+ring(26.4,24.8),GOLD),(circ(24.8),'radial-gradient(circle at 50% 40%,#5A4618 0%,#1D1405 100%)')]+scaled(doom('linear-gradient(170deg,#FFFFFF 0%,#E4E2DA 45%,#A7A290 100%)','radial-gradient(circle at 50% 45%,#2A2618 0%,#0E0C06 100%)','rgba(150,138,100,.45)','radial-gradient(circle at 32px 30px,#FFFFFF 0%,#FFF2C0 60%,#FFD35A 100%)')),'doomface,doom','The same mask in the white hood, a gold sun behind it. The white and the halo are from the comics.')

# two Earths meeting, from the real coastline
TJ=json.load(open('/tmp/claude-0/s/748672197122/scratchpad/wa/x_world-atlas-2.0.2.tgz/package/land-110m.json')); sc_,tr_=TJ['transform']['scale'],TJ['transform']['translate']
arcs=[]
for a_ in TJ['arcs']:
    x=y=0; o=[]
    for dx,dy in a_: x+=dx; y+=dy; o.append((x*sc_[0]+tr_[0],y*sc_[1]+tr_[1]))
    arcs.append(o)
POL=[]
for g_ in TJ['objects']['land']['geometries']:
    for pg in (g_['arcs'] if g_['type']=='MultiPolygon' else [g_['arcs']]):
        ringp=[]
        for ai in pg[0]: a_=arcs[ai] if ai>=0 else arcs[~ai][::-1]; ringp+=a_[1:] if ringp else a_
        POL.append(ringp)
def globe(cx,cy,R,lon0,lat0,tilt=0):
    m=np.zeros((1280,1280),np.uint8); l0,p0=math.radians(lon0),math.radians(lat0); T_=math.radians(tilt)
    for P in POL:
        Q_=[]; any_=False
        # densify, and push what is round the back out to the edge
        for (x0,y0),(x1,y1) in zip(P,P[1:]+P[:1]):
            for u in (0,.5):
                lo,la=math.radians(x0+(x1-x0)*u),math.radians(y0+(y1-y0)*u); cosc=math.sin(p0)*math.sin(la)+math.cos(p0)*math.cos(la)*math.cos(lo-l0)
                x=math.cos(la)*math.sin(lo-l0); y=-(math.cos(p0)*math.sin(la)-math.sin(p0)*math.cos(la)*math.cos(lo-l0))
                if cosc<0: d=math.hypot(x,y) or 1; x,y=x/d*1.0,y/d*1.0
                else: any_=True
                x,y=x*math.cos(T_)-y*math.sin(T_),x*math.sin(T_)+y*math.cos(T_); Q_.append((cx+x*R,cy+y*R))
        if any_: z=np.zeros_like(m); cv2.fillPoly(z,[np.array([[int(px_*20*16),int(py_*20*16)] for px_,py_ in Q_],np.int32)],1,cv2.LINE_8,4); m^=z if False else (z&~m&1)
    yy,xx=np.mgrid[:1280,:1280]; m[np.hypot(xx/20-cx,yy/20-cy)>R*.985]=0
    return clean(m,3,3)
sz=lambda x,y:(x/20,y/20)
A_=(20.6,21.2,18.2); B_=(44.6,43.6,17.4)
def lens_cut(m,o): yy,xx=np.mgrid[:1280,:1280]; m=m.copy(); m[np.hypot(xx/20-o[0],yy/20-o[1])<o[2]+.0]=0; return m
gA=globe(*A_,-95,28,-12); gB=globe(*B_,18,8,14)
def ball(c_,lit): return 'radial-gradient(circle at %spx %spx,%s)'%(f(c_[0]+lit[0]),f(c_[1]+lit[1]),'#BFE6FF 0px,#4C9BE0 6px,#1C4E9E 15px,#08163A 27px')
def lnd(c_,lit): return 'radial-gradient(circle at %spx %spx,%s)'%(f(c_[0]+lit[0]),f(c_[1]+lit[1]),'#E9F5CF 0px,#8DB86A 7px,#3F6B3C 16px,#10241A 27px')
random.seed(3); vx,vy=B_[0]-A_[0],B_[1]-A_[1]; dv=math.hypot(vx,vy); vx/=dv; vy/=dv; cxm,cym=A_[0]+vx*(dv+A_[2]-B_[2])/2,A_[1]+vy*(dv+A_[2]-B_[2])/2
fire=Canvas(); hot=Canvas()
for i in range(90):
    u=random.gauss(0,1)*6.2; w_=random.uniform(-1,1)*(5.2-abs(u)*.34); L_=random.uniform(1.5,6)*(1-abs(u)/22)
    x,y=cxm-vy*u+vx*w_*.35,cym+vx*u+vy*w_*.35; an=math.atan2(vy,vx)+random.choice([0,math.pi])+random.uniform(-.9,.9)
    p1=(x+math.cos(an)*L_,y+math.sin(an)*L_); q1=(-math.sin(an)*L_*.17,math.cos(an)*L_*.17); fire.poly([(x+q1[0],y+q1[1]),p1,(x-q1[0],y-q1[1])]); 
    if i%2: hot.poly([(x+q1[0]*.6,y+q1[1]*.6),(x+math.cos(an)*L_*.55,y+math.sin(an)*L_*.55),(x-q1[0]*.6,y-q1[1]*.6)])
fire.poly([(cxm-vy*13,cym+vx*13),(cxm+vx*2.4,cym+vy*2.4),(cxm+vy*13,cym-vx*13),(cxm-vx*2.4,cym-vy*2.4)]); hot.poly([(cxm-vy*10,cym+vx*10),(cxm+vx*1.3,cym+vy*1.3),(cxm+vy*10,cym-vx*10),(cxm-vx*1.3,cym-vy*1.3)])
add('incursion','Two Earths',"rgba(255,130,50,.75)",[(circ(A_[2],A_[0],A_[1]),ball(A_,(-7,-7))),(path(gA,sz,turd=60,opt=.8),lnd(A_,(-7,-7))),(circ(B_[2],B_[0],B_[1]),ball(B_,(7,8))),(path(gB,sz,turd=60,opt=.8),lnd(B_,(7,8))),(circ(16,cxm,cym),'radial-gradient(circle at %spx %spx,rgba(255,190,90,.85) 0px,rgba(255,90,20,.4) 7px,rgba(255,60,0,0) 15px)'%(f(cxm),f(cym))),(fire.d(turd=5),'radial-gradient(circle at %spx %spx,#FFE9A8 0px,#FF9A2E 5px,#E8380C 13px)'%(f(cxm),f(cym))),(hot.d(turd=5),'#FFF8DC')],'inc1,inc2',"The idea you have now, but they are really Earths, and they are really burning where they touch.")

# ================= kept, with a question: one better version each =================
KN='keep_'
a=img('fft'); 
if a[:,:,3].min()<200: al=vis(a)
else: al=np.ones(a.shape[:2],bool)
teal=al&(sat(a)>90); t=T(bbox(teal),r=29.4); whole=solid(teal); inn_=(whole>0)&~teal
add('four','The real one',"rgba(90,190,235,.7)",[(tr(whole,t),'linear-gradient(160deg,#FFFFFF 0%,#DDE9F2 100%)'),(tr(teal.astype(np.uint8),t,turd=60),'linear-gradient(160deg,#6CC4E8 0%,#1E84B4 50%,#0E4E74 100%)')],'fft',"You're right, it sits off. This is the real mark from First Steps, placed the way they place it.")
def chain(R,r,w): 
    c=Canvas(); 
    for i in range(10): x,y=pol(i*36,R); c.ring(x,y,r,w)
    return c
a=img('ahk'); gl_=vis(a)&(val(a)>60); t=T(bbox(gl_),r=29.4); 
add('rings','The real chain',"rgba(255,140,40,.75)",[(tr(gl_,t,turd=60,opt=.8),'radial-gradient(circle at 40% 35%,#FFE0A8 0%,#FFA040 45%,#D9620E 100%)')],'ahk,sc2','Not quite accurate now: ten loose rings. On their flag they overlap like a chain, with writing in each.')
a=img('bwicon'); al=vis(a)&(sat(a)>100); t=T(bbox(al),r=29.2)
add('hourglass','With its ring',"rgba(255,60,50,.6)",[(tr(al,t),RED)],'bwicon,bwseal','The one now is close, but too thin. Hers is wider, straight to the waist, and comes in a ring.')
a=img('tfatwsI'); al=vis(a); h=hsv(cv2.GaussianBlur(a[:,:,:3],(0,0),5)); rd_=al&(h[:,:,1]>120); wt=al&(h[:,:,1]<70)&(h[:,:,2]>120); t=T(bbox(al),r=29.4)
wt=drop(clean(wt,3,5),900); st5=[]
for i in range(10): st5.append(pol(i*36,6.1 if i%2==0 else 2.45,32,26.6))
add('redstar',"The show's mark","rgba(255,70,60,.6)",[(tr(solid(al),t),RED),(tr(wt,t,turd=200,opt=1.2),'linear-gradient(160deg,#FFFFFF 0%,#D9DDE2 55%,#AEB4BC 100%)'),(poly(*st5),'#FFFFFF')],'tfatwsI,falcL',"The star is right for Bucky, but those wings are not Sam\'s. These are, from the show\'s own mark, with the star set in it.")
a=img('tb'); al=vis(a); t=T(bbox(al),r=28.2)
add('bolt','The asterisk',"rgba(255,215,110,.7)",[(tr(al,t),'radial-gradient(circle at 32px 32px,#FFF6CC 0%,#F0CE5E 35%,#C89A34 75%,#8A6418 100%)')],'tb',"The film's own mark isn't a bolt. It is the asterisk, in gold.")
a=img('wandas'); al=vis(a)&(sat(a)>80); C=comps(al); print('wanda',[(c[0],c[2][:4].tolist()) for c in C[:12]])
v=np.zeros((*al.shape,3),np.uint8); rng=np.random.RandomState(5)
for i,c in enumerate(C[:14]): v[c[1]]=rng.randint(60,255,3)
crn=[c for c in C if c[2][1]==66][0][1]; gem=[c for c in C if c[2][2]==56][0][1]; t=T(bbox(crn),r=28.6,c=(32,33.5))
add('mind','Her crown, his stone',"rgba(255,90,60,.65)",[(tr(solid(union([crn,gem]))&grow(union([crn,gem]),12),t),'#1A0406'),(tr(crn,t),RED),(tr(grow(gem,9),t),'#3A0A06'),(tr(grow(gem,5),t),'radial-gradient(circle at 32px 30px,#FFFFFF 0px,#FFF3A8 2.4px,#FFD21E 5px,#F0A000 8px)')],'wandas,crown','The same thought, drawn from her real crown, with the Mind Stone set where the gem goes.')
def rgi(R,r): return ring(R,r)
s5=[pol(i*36,11.6 if i%2==0 else 4.43) for i in range(10)]; sl=''.join(poly((32,32),s5[i-1],s5[i]) for i in range(0,10,2)); sd=''.join(poly((32,32),s5[i],s5[(i+1)%10]) for i in range(0,10,2))
SHINE='linear-gradient(135deg,rgba(255,255,255,.45) 0%,rgba(255,255,255,0) 30%,rgba(0,0,0,.28) 50%,rgba(255,255,255,.22) 70%,rgba(0,0,0,.25) 100%)'
RR='linear-gradient(160deg,#D8322E 0%,#A81A1E 50%,#6E0A10 100%)'
add('shield','To the inch',"rgba(255,80,80,.55)",[(ring(29.4,24.2),RR),(ring(24.2,17.4),'linear-gradient(160deg,#FFFFFF 0%,#C6CDD6 45%,#8C96A6 75%,#E8ECF1 100%)'),(ring(17.4,11.7),RR),(circ(11.7),'linear-gradient(160deg,#3F78D0 0%,#1D4798 55%,#0D2560 100%)'),(sl,'#FFFFFF'),(sd,'#B4BCC6'),(ring(29.4,24.2)+ring(17.4,11.7),SHINE)],'caps','The colors are right now, the widths are not. Measured off the real one, with the ridges on the star.')
json.dump(I,open('ideas1.json','w'))
