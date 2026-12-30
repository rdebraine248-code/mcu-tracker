# The last of the characters
from press import *
from scenes1 import warp
from scenes3 import K_,on,globe,blurred,trace,burn
def horn(B,r0,tip=.5,N=360,p=.8):
    """a horn along a curve: where it is, how far round it and how far along"""
    B=np.array(B,f); t=np.linspace(0,1,N,dtype=f)[:,None]; P=(1-t)**3*B[0]+3*(1-t)**2*t*B[1]+3*(1-t)*t*t*B[2]+t**3*B[3]; T=np.gradient(P,axis=0); T/=np.hypot(T[:,0],T[:,1])[:,None]; r=tip+(r0-tip)*(1-t[:,0])**p; best=np.full((H,W),9e9,f); bv=np.zeros((H,W),f); bt=np.zeros((H,W),f)
    for i in range(N): dx,dy=X-P[i,0],Y-P[i,1]; d=np.hypot(dx,dy); q=d-r[i]; k=q<best; best[k]=q[k]; bv[k]=((-dx*T[i,1]+dy*T[i,0])/r[i])[k]; bt[k]=t[i,0]
    return 1-ramp(best,-.35,.35),np.clip(bv,-1,1),bt
GOLD=[(0,'#0C0602'),(.22,'#4A2A08'),(.48,'#A8701A'),(.72,'#EFC04A'),(.9,'#FFEFA8'),(1,'#FFFFF0')]
def loki():
    n,fl=warp(81); q=6.5; w,h=276,96; S,M=cutout('a106314',(130,130,710,870),bg=[((300,880),(560,880),20)]); M=solid(M,2000,7); P,m=put(S,M,x=420,y=520,s=q,w=w,h=h); A=on(q,420,520,w,h); L=lum(P); lo,hi=np.percentile(L[m>.7],(1,98.5)); l=np.clip((L-lo)/(hi-lo),0,1)
    im=grad([(0,'#020805'),(.35,'#0A3A22'),(.7,'#2EA85A'),(1,'#D8FFD0')],np.clip(.05+.58*np.clip(n*.55+fl**2*.6,0,1)*glow(290,60,170,1.0),0,1)); im=add(im,fl**6*glow(290,60,150,1),'#8CFFB0',.55); HT=load('c1989.351')[1150:1500,900:2300]; ht=nrm(lum(HT))
    def hrn(im,B,r,dim=1.):
        mm,v,t=horn(B,r); z=np.sqrt(np.clip(1-v*v,0,1)); tx=cv2.remap(ht,(t*1380).astype(f),((v*.5+.5)*340).astype(f),cv2.INTER_LINEAR); k=np.clip((.10+.80*np.clip(-v*.62*np.sign(1)+z*.60,0,1)+.35*np.power(np.clip(-v*.5+z*.86,0,1),14))*(.72+.36*tx)*(.88+.12*np.cos(t*95)),0,1)*dim; im=mix(mul(im,1-.35*blur(mm,3)),grad(GOLD,k),mm); return add(im,rim(mm,.8,.2,.8)*dim,'#7CFFA8',.7)
    im=hrn(im,[(262,62),(232,44),(226,14),(262,-8)],6.6,.62); bd=round_(m,-.6,-.6,.5,10,1); im=mix(mul(im,1-.4*blur(m,4)),grad(GOLD,np.clip(np.power(l,1.05)*(.30+.95*bd),0,1)),m); im=add(im,rim(m,.9,-.1,1.4)*(.3+l),'#6CFF9C',.8); im=hrn(im,[(284,60),(316,54),(350,34),(338,-6)],8.0,1.)
    ex,ey=A(545,455); im=add(im,glow(ex,ey,5,1.5)*1.,'#8CFFB0',1.3); im=add(im,glow(ex+6,ey+.5,4,1.5),'#8CFFB0',.9); r=np.random.default_rng(8)
    for _ in range(46): im=add(im,glow(r.uniform(190,382),r.uniform(0,132),r.uniform(.6,1.6),1.5),'#A8FFC0',r.uniform(.3,1.))
    fin(im,'cx-loki-the-tva','#04100A',222,166)
def four():
    n,fl=warp(91); im=grad([(0,'#040912'),(.45,'#10305A'),(.8,'#4A8AC8'),(1,'#E0F4FF')],np.clip(.05+.42*n*glow(290,40,170,1),0,1)); ty=111; y,x=np.mgrid[0:H,0:W].astype(f); r=np.random.default_rng(3); wn=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(f),(0,0),sigmaX=26,sigmaY=1.1); wn=nrm(wn,2,98); wd=grad([(0,'#090403'),(.45,'#4A2A16'),(.8,'#A8703E'),(1,'#F6D09A')],np.clip((.16+.62*wn)*(1-.65*ramp(Y,ty,136))*glow(290,ty,190,.8),0,1)); im=mix(im,wd,ramp(Y,ty-.5,ty+.5)); mo=load('moon') if os.path.exists(f'{SRC}/moon.jpg') else None
    R=18.5; F=[(208,'#3A8CFF'),(256,'#C8B8FF'),(304,'#FF8A2A'),(352,'#E89A5A')]
    for i,(cx,c) in enumerate(F):
        cy=ty-R+1.; u,v=(X-cx)/R,(Y-cy)/R; d=np.hypot(u,v); b=1-ramp(d,.985,1.015); nk=(1-ramp(np.abs(X-cx),5.2,5.8))*ramp(Y,cy-R-22,cy-R-21.4)*(1-ramp(Y,cy-R+2,cy-R+3)); sh=np.exp(-((X-cx-5)/(R*.95))**2-((Y-ty-3.2)/3.4)**2); im=mul(im,1-.7*np.clip(sh,0,1)); z=np.sqrt(np.clip(1-d*d,0,1))
        im=mix(im,im*.55,b); 
        if i==2:   # fire
            N=np.random.default_rng(77); q=cv2.GaussianBlur(N.normal(0,1,(H,W)).astype(f),(0,0),sigmaX=2.2*Z,sigmaY=5.5*Z); q=nrm(q,2,98); th=1-(v*.5+.5); fl_=np.clip(1.55-np.abs(u)*(1.0+th*2.1)-th*1.05+(q-.5)*1.5,0,1)*b; im=mix(im,grad([(0,'#1A0300'),(.35,'#C8300A'),(.62,'#FF8A1A'),(.85,'#FFE07A'),(1,'#FFFFF0')],fl_),np.clip(fl_*1.6,0,1)); im=add(im,blur(fl_,4)*.8+glow(cx,cy,64,1.8)*.55,'#FF7A1E',.75); tl=np.clip(1.1-np.abs(X-cx+(q-.5)*7)/3.4-(cy-R-Y)/20,0,1)*nk; im=add(im,tl,'#FFB04A',1.)
        if i==3:   # rock
            dd,mm=moon(cx,cy+2.6,14.2); im=mix(im,grad([(0,'#120603'),(.35,'#6A2E12'),(.7,'#D8813E'),(1,'#FFE4B8')],np.clip(np.power(dd,1.3)*(.25+.95*np.clip(-(X-cx)*.034-(Y-cy)*.045+.55,0,1)),0,1)),mm); cr=np.zeros((H,W),f); rr=np.random.default_rng(13)
            pt=[(cx+14*np.sqrt(rr.random())*np.cos(a),cy+2.6+14*np.sqrt(rr.random())*np.sin(a)) for a in rr.uniform(0,6.28,26)]; D=np.stack([np.hypot(X-a,Y-b_) for a,b_ in pt]); D.sort(0); ck=1-ramp(D[1]-D[0],.35,1.1); im=mul(im,1-.8*ck*mm); im=add(im,np.roll(ck,int(.5*Z),0)*(1-ck)*mm,'#FFD8A0',.25)
        if i==0:   # something that stretches
            for back in (1,0):
                t=np.linspace(0,1,700); a=t*2*np.pi*2.75; ry=cy+R*.70-t*R*1.45; rx=(R*.80)*np.sqrt(np.clip(1-((ry-cy)/R)**2,.05,1)); xx=cx+rx*np.cos(a); yy=ry+3.0*np.sin(a); dep=np.sin(a); mm=np.zeros((H,W),f); vv=np.zeros((H,W),f)
                for k in range(699):
                    if (dep[k]<0)!=bool(back): continue
                    cv2.line(mm,(int(xx[k]*Z*16),int(yy[k]*Z*16)),(int(xx[k+1]*Z*16),int(yy[k+1]*Z*16)),1.,int(4.4*Z),cv2.LINE_AA,4); cv2.line(vv,(int(xx[k]*Z*16),int(yy[k]*Z*16)),(int(xx[k+1]*Z*16),int(yy[k+1]*Z*16)),float(.5+.5*np.cos(a[k]+2.3)),int(4.4*Z),cv2.LINE_AA,4)
                bd=round_(mm,-.3,-.9,.5,1.4,.5); im=mix(im,grad([(0,'#040A24'),(.35,'#1444A8'),(.7,'#4A9AFF'),(1,'#F0F8FF')],np.clip((.25+.8*vv)*(.35+.9*bd)*(.5 if back else 1),0,1)),np.clip(mm,0,1)*b)
        if i==1:   # something there, just about
            for rr_,al in ((.72,.5),(.52,.32)): im=add(im,np.exp(-((d-rr_)/.05)**2)*(.35+.65*np.clip(-u*.6-v*.8,0,1)),'#D8C8FF',al*1.6); im=add(im,np.exp(-((d-rr_+.05)/.04)**2)*np.clip(u*.7+v*.6,0,1),'#8CE8FF',al*1.4)
        fr=np.power(np.clip(d,0,1),7)*b; im=add(im,fr*(.35+.65*np.clip(-u*.6-v*.7+.3,0,1)),'#E4F4FF',.75); im=add(im,np.exp(-((d-.80)/.05)**2)*np.clip(u*.66+v*.72-.45,0,1)*b,'#FFFFFF',1.1); hl=np.clip(poly([(cx-R*.62,cy-R*.46),(cx-R*.36,cy-R*.72),(cx-R*.20,cy-R*.55),(cx-R*.46,cy-R*.28)],.5),0,1); im=add(im,hl,'#FFFFFF',.8)
        ne=np.clip(np.abs(X-cx)/5.5,0,1); im=add(im,nk*np.power(ne,5),'#DCEFFF',.75); im=add(im,nk*np.exp(-((X-cx+2.7)/.7)**2),'#FFFFFF',.55); lip=np.exp(-(((np.hypot((X-cx)/7.0,(Y-(cy-R-22))/1.7)-1))/.22)**2); im=add(im,lip,'#EAF6FF',.9); im=add(im,np.exp(-((X-cx+3)/8)**2-((Y-ty-2.6)/1.1)**2),'#FFE8C8' if i!=0 else '#A8D0FF',.45)
    fin(im,'cx-the-fantastic-four','#060C18',196,160)
def torus(im,x,y,R,tb,sy,rot,T,fr=None,part=0):
    a=np.deg2rad(rot); u=(X-x)*np.cos(a)+(Y-y)*np.sin(a); v=(-(X-x)*np.sin(a)+(Y-y)*np.cos(a))/sy; rr=np.maximum(np.hypot(u,v),.05); k=(rr-R)/tb; g=np.maximum(np.sqrt((u/rr)**2+(v/rr/sy)**2),.2); k=np.clip(k/g,-9,9); m=1-ramp(np.abs(k),.86,1.05)
    if part: m=m*(v>0 if part>0 else v<=0)
    nx,ny=u/rr*k,v/rr*k; wx,wy=nx*np.cos(a)-ny*np.sin(a),nx*np.sin(a)+ny*np.cos(a); z=np.sqrt(np.clip(1-k*k,0,1)); s=np.clip(-wx*.55-wy*.62+z*.55,0,1); sp=np.power(np.clip(-wx*.42-wy*.5+z*.76,0,1),22); rf=.5+.5*np.sin(wy*5+wx*3); im=mix(im,grad(T,np.clip(.20+.72*s*(.70+.45*rf)+.9*sp,0,1)),m); return im,m
def rings():
    q=6.6; w,h=304,66; P,l=scene('c1985.134.1',2740,800,q,w,h,lo=1,hi=98.5); A=on(q,2740,800,w,h); im=grad([(0,'#0A0203'),(.28,'#4A0A0A'),(.55,'#B8341A'),(.78,'#F6A84A'),(1,'#FFF6D8')],np.clip(np.power(l,1.45)*(.62+.55*glow(w,h-6,150,1.05)),0,1)); im=add(im,glow(w-30,h-10,96,1.6)*(.1+l),'#FFB43A',.35)
    N=10; 
    for i in range(N):
        t=i/(N-1); x=212+t*160; y=112-86*np.sin(t*1.42)**1.35+6*np.sin(t*9); R=10.8-4.2*t; im=mul(im,1-.5*np.exp(-((np.hypot(X-x-2,Y-y-3)-R)/2.4)**2)); im=add(im,np.exp(-((np.hypot(X-x,Y-y)-R)/4)**2),'#FF9A2A',.16); im,_=torus(im,x,y,R,2.25-.8*t,.66+.2*np.sin(i*1.7),20+i*31,GOLD); 
        if i: im=add(im,glow(x-R*.5,y-R*.5,2.2,1.4),'#FFFBE0',.8)
    fin(im,'cx-shang-chi-the-ten-rings','#150505',226,168)
def cup():
    q=6.3; w,h=292,98; S,M=cutout('a217494',(190,170,650,1260),fg=[((300,300),(520,300),60),((320,480),(520,480),60),((410,700),(420,1100),40)],bg=[((230,760),(300,1000),40),((560,760),(640,1000),40)]); P,m=put(S,solid(M,3000,7),x=418,y=560,s=q,w=w,h=h); L=lum(P); lo,hi=np.percentile(L[m>.7],(1,98.5)); l=np.clip((L-lo)/(hi-lo),0,1); A=on(q,418,560,w,h); n,fl=warp(101); im=grad([(0,'#070414'),(.4,'#2A1258'),(.75,'#8A3AA8'),(1,'#FFC0E0')],np.clip(.08+.78*n*glow(w,50,170,.9),0,1)); tx,ty=A(418,215)
    beam=np.clip(1-np.abs(X-tx)/(14+np.clip(ty-Y,0,None)*.75),0,1)**1.2*(1-ramp(Y,ty-2,ty+3)); im=add(im,beam*(.5+.7*n),'#FFD27A',.75); im=add(im,glow(tx,ty,60,1.7),'#FFB84A',.6); bd=round_(m,-.5,-.5,.6,9,1); im=mix(mul(im,1-.5*blur(m,5)),grad(GOLD,np.clip(np.power(l,1.1)*(.42+.80*bd),0,1)),m); im=add(im,rim(m,-.9,-.2,1.2)*(.3+l),'#FF9AE0',.8); im=add(im,rim(m,.9,-.2,1.2)*(.3+l),'#8CB4FF',.8); im=add(im,glow(tx,ty+1.5,17,1.1,1.0,.24),'#FFF6D0',1.5)
    r=np.random.default_rng(5); C=['#FF6AB0','#6AB8FF','#FFD24A','#FF5A4A','#8CFF9A','#C88CFF','#FFFFFF']
    for i in range(38):
        t=r.random(); x=tx+r.normal(0,8+t*34); y=ty-4-t*44; s=r.uniform(1.8,5.6); c=C[i%7]; st=np.maximum(np.exp(-np.abs(X-x)/(s*.55))*np.exp(-(np.abs(Y-y)/(.42))**1.2),np.exp(-np.abs(Y-y)/(s*.55))*np.exp(-(np.abs(X-x)/(.42))**1.2)); im=add(im,st,'#FFFFFF',1.2); im=add(im,glow(x,y,s*1.5,1.6),c,.9)
    fin(im,'cx-the-champions','#0B0618',220,162,st=20)
def lamps():
    q=4.05; w,h=296,66; P=place(load('a66258'),480,330,q,w,h); L=lum(P); l=np.clip((L-.03)/(np.percentile(L[:,190*Z:],99.3)-.03),0,1); im=grad([(0,'#03060B'),(.3,'#14263A'),(.62,'#4A6E8C'),(.88,'#C8DCE8'),(1,'#FFFFFF')],np.power(l,1.15)*.92); A=on(q,480,330,w,h); hz=88
    for x,y,s,c in ((220,70,1.2,'#FF2A2A'),(263,80,.85,'#B06AFF'),(309,79,1.0,'#FFC22A'),(354,72,1.2,'#3AF08A')):
        im=add(im,glow(x,y,60*s,1.6)*(.22+l),c,1.05); im=add(im,glow(x,y,17*s,1.9),c,1.25); im=add(im,glow(x,y,4.2*s,1.2),'#FFFFFF',1.5); sn=np.exp(-((X-x)/(9*s+np.clip(Y-hz,0,None)*.42))**2)*ramp(Y,hz-2,hz+12)*(1-ramp(Y,118,140)); im=add(im,sn*(.25+l),c,1.1)
    fin(im,'cx-the-defenders','#05080E',266,172)
def skull():
    q=8.6; w,h=286,64; P=place(load('c1965.235'),2160,1030,q,w,h); L=lum(P); l=np.clip((L-.01)/(np.percentile(L[:,190*Z:],99.4)-.01),0,1); A=on(q,2160,1030,w,h); sk=np.clip(poly([A(*p) for p in [(1810,960),(1850,800),(1960,700),(2120,660),(2290,690),(2400,780),(2460,920),(2470,1080),(2440,1200),(2470,1290),(2400,1400),(2300,1410),(2190,1380),(2140,1290),(2000,1290),(1880,1220),(1820,1110)]],2.),0,1); c=lin(np.clip(P,0,1)); im=c*1.9*(.35+.8*glow(w,h,130,1))[...,None]; im=mix(im,grad([(0,'#030406'),(.25,'#1C222C'),(.55,'#7E8894'),(.8,'#DDE4EA'),(1,'#FFFFFF')],np.power(l,.88)*1.05),sk*.92); im=add(im,glow(330,40,90,1.6)*(1-sk)*(.1+l),'#D83A2A',.9); im=add(im,rim(sk*(l>.08),1,-.2,2.2)*(.2+l),'#FF5A3A',.55); fin(im,'cx-the-punisher','#060608',220,160)
def giant():
    q=4.4; w,h=318,66; P=place(load('a121416'),430,470,q,w,h,flip=True); L=lum(P); l=np.clip((L-.16)/.70,0,1); A=on(q,430,470,w,h,-1); im=grad([(0,'#030A10'),(.35,'#0E3442'),(.7,'#4E8E94'),(1,'#F4F6D8')],np.power(l,1.5)*(.55+.6*glow(312,50,150,1))); gx,gy=A(470,430); im=add(im,glow(gx,gy,90,1.4)*(.12+l),'#FFB43A',.75); g=np.zeros((H,W),f)
    for r_,w_ in ((37,.8),(39.5,.35),(55,.55),(74,.4)): g=np.maximum(g,ring(gx,gy,r_,w_)*(1 if r_<60 else .7))
    for i in range(24):
        t=np.deg2rad(15*i); g=np.maximum(g,seg([(gx+39.5*np.cos(t),gy+39.5*np.sin(t)),(gx+(55 if i%2 else 46)*np.cos(t),gy+(55 if i%2 else 46)*np.sin(t))],.4)*.85); g=np.maximum(g,ring(gx+(55 if i%2 else 47.6)*np.cos(t),gy+(55 if i%2 else 47.6)*np.sin(t),2.4 if i%2 else 1.4,.45))
    im=add(im,blur(g,1.3)*1.5+blur(g,4)*1.6,'#FFA82A',.8); im=add(im,g,'#FFF0B0',1.0); fin(im,'cx-eternals','#050C12',214,152)
def watcher():
    q=13.6; w,h=298,68; S,M=cutout('c1929.998',(330,340,1900,3040),fg=[((800,600),(1300,600),200),((900,1400),(1300,1900),200),((1100,2300),(1100,2700),200),((1790,1300),(1760,1500),40)]); P,m=put(S,solid(M,9e5,9),x=1130,y=1330,s=q,w=w,h=h); L=lum(P); lo,hi=np.percentile(L[m>.7],(1,99)); l=np.clip((L-lo)/(hi-lo),0,1); A=on(q,1130,1330,w,h); n,fl=warp(111); n2,f2=warp(112); im=grad([(0,'#03040C'),(.35,'#1A1450'),(.65,'#5A3AA8'),(.85,'#E08AC0'),(1,'#FFF0E0')],np.clip(.03+.62*np.clip(n*.5+fl**2*.5,0,1)*glow(286,66,190,.9),0,1)); im=add(im,f2**6*glow(290,60,160,1),'#6AD0FF',.4); im=add(im,stars(260,9,(140,0,382,132),1.)*(1-m),'#FFFFFF',1.)
    bd=round_(m,-.5,-.5,.55,14,2); g=grad([(0,'#04040E'),(.35,'#1E2250'),(.65,'#6A7CC0'),(.88,'#D8E4FF'),(1,'#FFFFFF')],np.clip(np.power(l,1.35)*(.34+.85*bd),0,1)); fade=1-.35*ramp(Y,92,132); im=mix(im,g,m*fade); im=add(im,stars(90,14,(200,0,382,132),.9)*m*(1-l),'#CFE0FF',.7); im=add(im,rim(m,.9,-.3,1.8),'#C88CFF',.55)
    for x,y in ((1235,1262),(786,1312)): a,b=A(x,y); e=np.exp(-((X-a)/5.6)**2-((Y-b)/1.35)**2); im=add(im,e,'#F4FBFF',1.6); im=add(im,glow(a,b,15,1.7),'#8CC8FF',.95)
    fin(im,'cx-the-watcher','#060614',214,154,st=30)
def three():
    n,fl=warp(121); im=grad([(0,'#040307'),(.4,'#1C1230'),(.75,'#5A3A7A'),(1,'#E0C0F0')],np.clip(.04+.5*n*glow(290,60,170,1),0,1)); q=(('xts93bse',800,580,(170,80,1460,1060),14.6,222,84,'#F2F4FA','#5A6478',180,.52),('pa8nbjb3',1010,1180,(480,640,1560,1720),12.6,346,92,'#FFC04A','#7A3A10',0,.50),('vjmk9e73',1000,1230,(230,310,1790,2150),16.4,285,52,'#FF4A3A','#7A0A14',0,.42))
    for (k,x0,y0,b,s,x,y,c,c2,rot,th) in q:
        S=load(k); m0=dark(S,th,b,4,9,2.); mm=np.zeros_like(m0); mm[b[1]:b[3],b[0]:b[2]]=1; m0=solid((m0*mm).astype(f),2600 if k!='vjmk9e73' else 40000,7 if k!='vjmk9e73' else 25); Q,m=put(S,m0.astype(f),x=x0,y=y0,s=s,w=x,h=y,rot=rot); L=lum(Q); a,b_=np.percentile(L[m>.7],(3,98)); l=np.clip((L-a)/(b_-a),0,1); im=add(im,glow(x,y,96,2.6),c,.34); im=add(im,seg([(x,-4),(x,y-16)],.5,.2),'#FFFFFF',.85); im=mul(im,1-.5*np.clip(np.roll(np.roll(blur(m,2.4),int(4*Z),1),int(4*Z),0),0,1)); bd=round_(m,-.4,-.8,.5,3.4,1); im=mix(im,grad([(0,'#040205'),(.35,c2),(.72,c),(1,'#FFFFFF')],np.clip(np.power(l,.95)*(.35+.9*bd),0,1)),m); im=add(im,rim(m,-.5,-.8,.9)*(.3+l),c,.8)
    fin(im,'cx-the-sony-spider-men','#08060C',198,160,st=16)
def reynard():
    q=5.3; w,h=290,66; P,l=scene('kkyqtq6d',650,850,q,w,h,lo=1,hi=98); A=on(q,650,850,w,h); im=grad([(0,'#040812'),(.35,'#1A3364'),(.7,'#6E96CC'),(1,'#F4F8FF')],np.power(l,1.35)*(.66+.5*glow(300,20,170,1))); k=.5783; T=lambda px,py:A((px)/k+100,(py-14)/k+400); fx=poly([T(*p) for p in [(277,175),(300,190),(340,188),(346,168),(362,188),(380,215),(384,245),(352,268),(340,272),(330,262),(300,270),(285,245),(280,210)]],.6); im=mix(im,grad([(0,'#120402'),(.22,'#7A2606'),(.5,'#E86A1A'),(.78,'#FFBE6A'),(1,'#FFF6E0')],np.power(l,.8)*1.05),fx*(.82-ramp(l,.93,1)*.4)); rb=poly([T(*p) for p in [(384,246),(410,265),(440,310),(449,360),(440,412),(450,534),(290,534),(300,410),(258,402),(258,350),(285,300),(300,272),(330,262),(352,268)]],.8); im=mix(im,grad([(0,'#0A0703'),(.3,'#4A3206'),(.62,'#D8A01A'),(.9,'#FFE68A'),(1,'#FFFBE0')],np.power(l,.75)*1.05),rb*.9); x,y=T(306,232); x2,y2=T(343,230); [im.__iadd__((glow(a,b,3.,1.6)*1.0)[...,None]*lin(hexc('#FFE08A'))) for a,b in ((x,y),(x2,y2))]; fin(im,'cx-the-fox-men','#060A16',246,170)
def cards():
    n,fl=warp(131); im=grad([(0,'#070303'),(.4,'#2E1006'),(.75,'#9A4212'),(1,'#FFC06A')],np.clip(.05+.52*n*glow(290,90,170,1),0,1)); T=[('c1924.432.1',(500,280,2090,3130),211,66,-17),('c1924.432.6',(500,250,2060,3130),248,58,-8),('c1924.432.8',(440,260,2030,3170),287,55,0),('c1924.432.28',(350,270,1950,3110),326,58,8),('c1924.432.15',(480,320,1990,3090),362,67,17)]; r=np.random.default_rng(9)
    for i,(k,b,x,y,rot) in enumerate(T):
        S=load(k)[b[1]:b[3],b[0]:b[2]]; hh,ww=S.shape[:2]; q=ww/49.; ch,cw=hh/q,49; P=place(S,ww/2,hh/2,q,x,y,rot=rot); a=np.deg2rad(rot); u=(X-x)*np.cos(a)+(Y-y)*np.sin(a); v=-(X-x)*np.sin(a)+(Y-y)*np.cos(a); m=np.minimum(cw/2-np.abs(u),ch/2-np.abs(v)); box=ramp(m,-.3,.3); nn,_=warp(140+i,(2,5,11)); D=(np.hypot(u/1.0,(v+ch*.16)/1.35)-(25+17*(nn-.5)*2)); 
        if i==2: D=D-7
        keep=box*(1-ramp(D,-.5,.5)); im=mul(im,1-.6*np.clip(np.roll(np.roll(blur(keep,3),int(3*Z),0),int(-2*Z if rot<=0 else 2*Z),1),0,1)); L=lum(P); l=np.clip((L-.18)/.66,0,1); cc=grad([(0,'#0E0603'),(.3,'#5A3216'),(.68,'#D8B078'),(1,'#FFF2D0')],np.power(l,1.35)*(.62+.45*glow(290,30,150,1))); ch_=np.exp(-np.clip(-D,0,None)/4.5); cc=mul(cc,1-.86*ch_); im=mix(im,cc,keep); e=box*np.exp(-(np.clip(np.abs(D+.4),0,None)/.85)**2); im=add(im,box*np.exp(-(np.abs(D)/3.2)**1.4),'#FF6A12',.75); im=add(im,blur(e,2.6)*2.2,'#FF9A2E',.7); im=mix(im,np.ones_like(im)*lin(hexc('#FFE8A0'))*1.3,e)
        ys,xs=np.where(e>.7)
        for j in r.integers(0,max(1,len(ys)),26): im=add(im,glow(xs[j]/Z+r.normal(0,3),ys[j]/Z-abs(r.exponential(9)),r.uniform(.5,1.3),1.4),'#FFB04A',r.uniform(.4,1.1))
    fin(im,'cx-pruned-characters','#0F0604',200,152)
def deluge():
    q=8.2; w,h=292,70; P,l=scene('vbb8cs7z',960,790,q,w,h,lo=1,hi=98.5); A=on(q,960,790,w,h); im=grad([(0,'#03060E'),(.3,'#12244A'),(.6,'#3E6AA4'),(.85,'#C0D8EA'),(1,'#FFFFFF')],np.clip(np.power(l,.85)*(.5+.65*glow(280,60,170,1)),0,1)); S=blurred('yqkjbykv',1.4); x,y,R=262,14,46; im=add(im,np.exp(-np.clip(np.hypot(X-x,Y-y)-R,0,None)/13),'#FF4A2A',.6); im,m,_,_=globe(im,S,480,720,455,x,y,R,[(0,'#120306'),(.3,'#5A1418'),(.62,'#D8582E'),(.86,'#FFD09A'),(1,'#FFFFFF')],.45,.35,.06); im=add(im,ring(x,y,R,1.1,soft=.8)*np.clip(.3+(X-x)/R*.5+(Y-y)/R*.6,0,1),'#FFD0A0',1.2)
    for a,b,c,d,s in ((301,34,330,72,5),(280,54,272,96,9)): bb,g=bolt(a,b,c,d,s,.13,.9,3); im=add(im,g,'#FF8A6A',.5); im=add(im,bb,'#FFF4EA',1.3)
    im=add(im,glow(292,112,96,1.4,1.5,.5)*l,'#FF7A4A',.6); fin(im,'cx-incursions','#060912',256,180)
G={'cx-loki-the-tva':loki,'cx-the-fantastic-four':four,'cx-shang-chi-the-ten-rings':rings,'cx-the-champions':cup,'cx-the-defenders':lamps,'cx-the-punisher':skull,'cx-eternals':giant,'cx-the-watcher':watcher,'cx-the-sony-spider-men':three,'cx-the-fox-men':reynard,'cx-pruned-characters':cards,'cx-incursions':deluge}
if __name__=='__main__': run(G)
