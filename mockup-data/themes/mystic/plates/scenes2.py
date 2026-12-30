# The next ones: made the same way
from press import *
from scenes1 import warp
def ironman():
    q=11.6; w,h=292,58; K=dict(x=1390,y=1150,s=q,w=w,h=h); S,M=cutout('c1996.299',(140,290,2640,3390),fg=[((1360,400),(1360,1100),(1390,1700),(1390,2600),180),((700,1500),(500,2100),120),((2100,1500),(2350,2100),120)],bg=[((300,300),(900,1000),60),((2000,400),(2300,1000),60),((2480,1300),(2620,1700),50),((2640,1900),(2700,2600),30),((150,1300),(200,1800),40),((2420,1420),(2540,1720),(2600,2050),34),((2560,2300),(2600,2500),30)]); P,m=put(S,M,**K); m=m*(1-poly([(369,132),(376,96),(384,80),(384,134)],1.5)); L=lum(P); l=np.clip((L-.01)/np.percentile(L[m>.6],97.5),0,1); A=lambda x,y:(w+(x-1390)/q,h+(y-1150)/q)
    n,fl=warp(4); im=grad([(0,'#0A0306'),(.4,'#3A0A0E'),(.75,'#9A2416'),(1,'#FFB05A')],np.clip(.10+.42*glow(282,86,170,1.2)+.22*n*glow(282,80,170,1),0,1)); r=np.random.default_rng(4)
    for _ in range(70): x,y=r.uniform(170,382),r.uniform(0,132); im=add(im,glow(x,y,r.uniform(.7,1.7),1.6),'#FFB04A',r.uniform(.3,1.)*(1-.5*y/132+.4))
    red=grad([(0,'#0C0204'),(.22,'#4A0509'),(.5,'#B01218'),(.76,'#F0503A'),(1,'#FFE8D0')],np.power(l,.82)); gold=grad([(0,'#140A02'),(.25,'#5C3608'),(.55,'#D08E1E'),(.8,'#FFD468'),(1,'#FFFBE0')],np.power(l,.82))
    face=poly([A(*p) for p in [(1150,640),(1210,760),(1390,790),(1560,760),(1620,640),(1600,860),(1560,960),(1480,1060),(1330,1070),(1220,980),(1170,860)]],.8); bev=np.clip(sum(poly([A(*p) for p in Q],.8) for Q in ([(860,1300),(1010,1260),(1130,1400),(1140,1620),(1050,1800),(880,1900),(720,1860),(690,1760)],[(1650,1330),(1760,1260),(1930,1300),(2080,1480),(2110,1700),(2000,1900),(1820,1930),(1640,1740)],[(1080,1090),(1230,1050),(1390,1110),(1560,1050),(1700,1090),(1640,1180),(1390,1230),(1140,1190)])),0,1); el=np.clip(poly([A(330,1950),A(520,1880),A(640,2030),A(520,2200),A(330,2150)],1)+poly([A(2200,1930),A(2400,1950),A(2480,2150),A(2300,2230),A(2150,2080)],1),0,1)
    g=mix(red,gold,np.clip(face+el*.95,0,1)); g=mix(g,red*1.05,bev*.0); im=mix(mul(im,1-.5*blur(m,6)),g,m); im=add(im,rim(m,-1,-.4,1.3)*(.3+l),'#FF9A5A',.8); cx,cy=A(1390,1560); im=add(im,(glow(cx,cy,34,1.6))*m,'#7FE8FF',.95); im=add(im,glow(cx,cy,60,2.2),'#5AD0FF',.34); c=disc(cx,cy,4.6,.8); im=mix(im,np.ones_like(im)*lin(hexc('#EFFFFF'))*1.5,c); im=mix(im,np.ones_like(im)*lin(hexc('#2A6A80')),ring(cx,cy,5.6,1.1)*.9); im=add(im,ring(cx,cy,2.9,.5),'#6AD8F0',-.3)
    for a,b in (((1180,722),(1355,752)),((1425,752),(1590,722))): e=seg([A(*a),A(*b)],1.5,.25); im=mix(im,np.ones_like(im)*lin(hexc('#E8FFFF'))*1.4,e); im=add(im,blur(e,1.8)*1.6,'#7FE8FF',.8)
    fin(im,'cx-iron-man','#14060A',222,168)
def cap():
    q=17.4; w,h=302,66; S=load('c1916.1615'); K=dict(x=1395,y=1790,s=q,w=w,h=h); P=place(S,**K); L=lum(P); R=1150/q; d=np.hypot(X-w,(Y-h)); m=1-ramp(d,R-.4,R+.4); l=np.clip((L-.06)/.74,0,1); bg,bl=scene('fjgcqdqk',1000,700,8.6,280,66); im=grad([(0,'#050A18'),(.4,'#132A54'),(.8,'#5A84C0'),(1,'#E8F2FF')],np.power(bl,1.6)*(.45+.5*glow(250,30,170,1.1)))
    im=mul(im,1-.75*np.clip(disc(w+7,h+9,R,9),0,1)); a=np.arctan2(Y-h,X-w); brush=.88+.12*np.clip(np.cos(a*2+.9)*1.1,-1,1); hl=np.clip(np.cos(a*2+1.05),0,1)**5; k=np.power(l,.8)*brush
    red=grad([(0,'#160305'),(.3,'#7A0D14'),(.62,'#CE2A2C'),(.86,'#FF8A72'),(1,'#FFF0E6')],k); wh=grad([(0,'#20222A'),(.35,'#8A8E98'),(.7,'#DDE0E6'),(1,'#FFFFFF')],k); bl_=grad([(0,'#030816'),(.3,'#0E2F6E'),(.62,'#2A6CC8'),(.86,'#8ABEF6'),(1,'#F0FAFF')],k)
    b=lambda r0,r1:ramp(d,r0*R-.35,r0*R+.35)*(1-ramp(d,r1*R-.35,r1*R+.35)); c=red*0; c=mix(c,red,b(-.1,1.1)); c=mix(c,wh,b(.62,.81)); c=mix(c,bl_,1-ramp(d,.43*R-.35,.43*R+.35)); st=poly([(w+(.40 if i%2==0 else .155)*R*np.sin(np.pi*i/5),h-(.40 if i%2==0 else .155)*R*np.cos(np.pi*i/5)) for i in range(10)],.3); c=mix(c,wh*1.04,st)
    for r0 in (.43,.62,.81,.955): c=mul(c,1-.45*ring(w,h,r0*R,.55)); c=add(c,ring(w+.35,h+.45,r0*R+.45,.4)*l,'#FFFFFF',.28)
    c=add(c,hl*(1-ramp(d,R-2,R))*.42*(.4+l),'#FFFFFF',.6); im=mix(im,c,m); im=add(im,ring(w,h,R-.4,.7)*np.clip(-(X-w)*.6-(Y-h)*.8,0,None)/R,'#EAF4FF',1.3)
    fin(im,'cx-captain-america','#080F22',224,160)
def widow():
    q=7.9; w,h=304,62; S0=load('pa8nbjb3'); S1=S0; m=dark(S0,.50,(480,640,1560,1720),3,5,2.); m[780:1000,900:1050]*=0; K=K_(1000,1180,q,w,h); G=1-lum(S1); G=np.clip(G-cv2.GaussianBlur(G,(0,0),14),0,1); off=np.zeros(G.shape,f); [cv2.rectangle(off,a,b,1.,-1) for a,b in (((925,800),(1030,975)),((1080,280),(1220,480)),((540,460),(700,680)),((1320,520),(1520,720)),((760,1660),(900,1810)),((1240,1770),(1480,2040)),((540,2050),(780,2340)))]; G=G*(1-cv2.GaussianBlur(off,(0,0),14)); web=np.clip((place(G,fill=0,**K)-.02)/.17,0,1)**1.4; P,m=put(S0,m,**K); A=lambda x,y:(w+(x-1000)/q,h+(y-1180)/q)
    L=lum(P); a,b=np.percentile(L[m>.7],(3,97)); l=np.clip((L-a)/(b-a),0,1); lit=glow(300,56,150,1.05); im=grad([(0,'#070203'),(.4,'#3A0508'),(.75,'#A30E14'),(1,'#F0483A')],np.clip(.08+.62*lit,0,1)); fr=ramp(X,186,214); im=add(im,web*(1-np.clip(blur(m,1.5)*1.6,0,1))*(.3+.9*lit)*fr,'#FFCFC0',.72)
    sh=np.roll(np.roll(blur(m,2.6),int(5*Z),1),int(6*Z),0); im=mul(im,1-.6*np.clip(sh,0,1)); bd=round_(m,-.5,-.7,.5,4,1); im=mix(im,grad([(0,'#050102'),(.4,'#260B0F'),(.72,'#8E3A38'),(1,'#FFE0D2')],np.clip(np.power(l,1.1)*(.4+.75*bd),0,1)),m); im=add(im,rim(m,-.8,-.7,.9)*(.3+l),'#FFA08C',.9)
    x,y=A(1000,1290); g=poly([(x-4.4,y-8.4),(x+4.4,y-8.4),(x+.7,y),(x+4.4,y+8.4),(x-4.4,y+8.4),(x-.7,y)],.4); im=mix(im,grad([(0,'#9A060E'),(1,'#FF6A54')],np.clip(.25+l*.75,0,1))*1.15,g*.97); im=add(im,blur(g,2.5),'#FF2A20',.6); dew(im,web*fr*(1-m),31); fin(im,'cx-black-widow','#120406',212,156)
def K_(x,y,s,w,h): return dict(x=x,y=y,s=s,w=w,h=h)
def dew(im,web,seed,n=26,c='#FFE6DC'):
    r=np.random.default_rng(seed); ys,xs=np.where(web[:,170*Z:]>.7)
    for i in r.integers(0,len(ys),n): x,y=(xs[i]+170*Z)/Z,ys[i]/Z; im+=(glow(x,y,1.5,1.4)*1.1)[...,None]*lin(hexc(c))
def fury():
    q=2.5; w,h=296,64; P=place(load('ak59gyb4'),582,1672,q,w,h); L=lum(P); l=np.clip((L-.12)/.78,0,1); A=lambda x,y:(w+(x-582)/q,h+(y-1672)/q); im=grad([(0,'#040304'),(.3,'#2A1710'),(.6,'#7E4C2E'),(.85,'#D79A68'),(1,'#FFE6C4')],np.power(l,1.35)*(.35+.85*glow(312,44,112,1.05)))
    lid=np.clip(poly([A(*p) for p in [(432,1692),(470,1650),(520,1616),(585,1600),(640,1608),(690,1636),(745,1682),(700,1712),(640,1742),(585,1752),(520,1740),(470,1714)]],.6),0,1); ex,ey=A(590,1674); R=29.5; u,v=(X-ex)/R,(Y-ey)/R; d=np.hypot(u,v); a=np.arctan2(v,u); r=np.random.default_rng(6); N=720; F=[cv2.GaussianBlur(r.normal(0,1,(1,N)).astype(f),(0,0),s) for s in (1.1,2.6,7)]; ang=((a/(2*np.pi)+.5)*(N-1)); pick=lambda T,k:cv2.remap(np.repeat(T/T.std(),2,0),(ang+k*d*6).astype(f),np.zeros_like(ang,f),cv2.INTER_LINEAR)
    fib=np.clip(.5+.20*pick(F[0],1)+.16*pick(F[1],-1)+.10*pick(F[2],1),0,1); k=np.clip(fib*.75+.35*np.exp(-((d-.52)/.17)**2)-.55*ramp(d,.80,1.)+.42*np.clip(.1+(-u*.3+v*.9),0,1)*(1-ramp(d,.85,1)),0,1); ir=grad([(0,'#0A0302'),(.3,'#4A1E08'),(.6,'#A8581A'),(.85,'#F0B054'),(1,'#FFF0C0')],k); ir=mul(ir,1-.98*(1-ramp(d,.36,.42))); ir=mul(ir,1-.6*np.exp(-np.clip(v+1.0,0,None)*2.2))
    wh=grad([(0,'#1A0E0C'),(.5,'#9A8076'),(1,'#F6E8DC')],np.clip(l*1.05,0,1))*(.55+.5*glow(ex+16,ey,60,1.2))[...,None]; e=mix(wh,ir,1-ramp(d,.965,1.03)); im=mix(im,e,lid*(1-np.clip((.42-L)/.12,0,1)*ramp(d,1.02,1.08))); win=poly([(ex-12.5,ey-13.5),(ex-4.5,ey-15.5),(ex-4,ey-7),(ex-11.5,ey-5.5)],.5); im=add(im,win*lid,'#FFFFFF',1.0); im=mul(im,1-.8*seg([(ex-8.3,ey-15.5),(ex-7.6,ey-5.5)],.7)*win-.8*seg([(ex-13,ey-10),(ex-3.5,ey-11.6)],.7)*win*0)
    im=mul(im,1-.62*ramp(np.hypot((X-ex)/1.5,Y-ey),44,92)); fin(im,'cx-nick-fury','#080506',230,172)
def shield():
    q=8.1; w,h=268,60; S=load('a74432'); K=K_(880,470,q,w,h); P,l=scene('a74432',880,470,q,w,h); return P,l
def wasp():
    P,l=scene('mc5e89uk',980,2170,4.6,326,62,lo=4,hi=60); return
def ff():
    return
def thunderbolts():
    q=6.9; w,h=286,62; P,l=scene('fjgcqdqk',1020,690,q,w,h,lo=1,hi=99.4); A=lambda x,y:(w+(x-1020)/q,h+(y-690)/q); im=grad([(0,'#03050E'),(.35,'#141C42'),(.66,'#4C5CA6'),(.88,'#C4CCF8'),(1,'#FFFFFF')],np.power(l,1.6)*(.60+.4*glow(300,20,170,1.1))); bx,by=A(465,590); im=add(im,glow(bx,by,84,1.8)*(.12+l),'#FF8A2A',1.0); im=add(im,glow(bx,by,26,1.4)*l,'#FFE2A0',.8)
    for (a,b,c,d,s,w_) in ((236,-6,252,92,11,1.3),(330,-6,300,64,27,1.0),(268,-6,366,40,5,.7)): m,g=bolt(a,b,c,d,s,.12,w_,5); im=add(im,g*(.25+l),'#FFD24A',.75); im=add(im,g,'#FFC03A',.16); im=add(im,m,'#FFFBE8',1.6)
    fin(im,'cx-the-thunderbolts','#070A18',224,160)
G={'cx-iron-man':ironman,'cx-captain-america':cap,'cx-black-widow':widow,'cx-nick-fury':fury,'cx-the-thunderbolts':thunderbolts}
if __name__=='__main__': run(G)
