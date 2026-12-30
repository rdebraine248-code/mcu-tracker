# The rest of the characters
from press import *
from scenes1 import warp
from scenes3 import K_,on,globe,blurred,trace,burn,dew
HELM=dict(a112097=(150,280,1460,1730),a106355=(140,120,730,880),a111801=(290,150,1450,1790),a106314=(150,150,690,850),a112088=(170,110,730,1080),a112123=(260,240,1390,1570))
def helm(n,wide=0):
    x0,y0,x1,y1=HELM[n]; S,M=cutout(n,(x0-20,y0-20,x1+20,y1+20),bg=[((x0-12,y1+12),(x1,y1+12),10)]); return S,solid(M,9e9,9)
def avengers():
    n,fl=warp(41); im=grad([(0,'#04050A'),(.5,'#161D30'),(1,'#6A7AA8')],np.clip(.06+.5*n*glow(288,70,170,1),0,1)); T=[('a106355','#3AE060',212,36,9.6,1,.62),('a112088','#A45AF0',270,34,11.6,1,.62),('a112123','#FFC23A',327,34,17.6,0,.62),('a112097','#FF3A2A',354,84,16.2,1,1.),('a106314','#C8203A',232,86,8.6,1,1.),('a111801','#3A8CFF',293,84,17.4,0,1.)]
    for (n_,c,x,y,q,fp,z) in T:
        a,b,c1,d=HELM[n_]; S,M=helm(n_); P,m=put(S,M,x=(a+c1)/2,y=(b+d)/2,s=q,w=x,h=y,flip=bool(fp)); L=lum(P); lo,hi=np.percentile(L[m>.7],(1,99)); l=np.clip((L-lo)/(hi-lo),0,1); im=add(im,glow(x,y-6,50,1.5)*(1-m),c,.42*z); C=lin(hexc(c)); bd=round_(m,-.35,-.8,.5,9,1); w_=.2126*C[0]+.7152*C[1]+.0722*C[2]
        k=np.clip(np.power(l,1.25)*(.22+1.0*bd),0,1); st=grad([(0,'#030407'),(.3,'#1E222C'),(.62,'#737B8C'),(.85,'#CDD4E0'),(1,'#FFFFFF')],k); g=st*(.55+.45*C/max(C.max(),.01)*(.35/max(w_,.12))**.5); im=mix(mul(im,1-.72*np.clip(blur(m,3.6),0,1)),g*z,m); im=add(im,rim(m,-.7,-.7,2.2)*(.15+l),c,1.1*z)
    im=mul(im,1-.5*ramp(Y,116,134)); fin(im,'cx-the-avengers','#05060B',204,162,st=14)
def warpq(T,Q):
    """a square of real metal or leather, laid on a flat side"""
    h,w=T.shape[:2]; A=np.float32([[0,0],[w,0],[w,h],[0,h]]); B=np.float32([[x*Z,y*Z] for x,y in Q]); return cv2.warpPerspective(T,cv2.getPerspectiveTransform(A,B),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT),poly(Q,.3)
def knot(w,h,k=3):
    """a band of plaited cord, cut into metal: how deep, 0..1"""
    y,x=np.mgrid[0:h,0:w].astype(f); o=np.zeros((h,w),f); z=np.zeros((h,w),f); p=x/h*2*np.pi*.62
    for i in range(k): c=h/2+h*.33*np.sin(p+i*2*np.pi/k); s=np.cos(p*1.0+i*2*np.pi/k+1.2)*.5+.5; d=np.abs(y-c)/(h*.085); v=np.sqrt(np.clip(1-d*d*.5,0,1)); t=(d<1.35)&(s>=z); o=np.where(t,v,o); z=np.where(d<1.75,np.maximum(z,s*(d<1.75)),z)
    return cv2.GaussianBlur(o,(0,0),1.6)
def thor():
    P,l=scene('x46u8mky',1000,700,6.6,286,60,lo=1,hi=98); im=grad([(0,'#04060F'),(.35,'#16254A'),(.7,'#5A7AB8'),(1,'#EAF2FF')],np.power(l,1.35)*(.55+.5*glow(292,20,170,1.1))); st=load('c1916.1615'); gy=112
    n,_=warp(51,(2,4,9,18)); R_=place(load('x46u8mky'),470,1180,4.3,286,120); rl=np.clip((lum(R_)-.05)/.62,0,1); top=108+3.5*np.sin(X/13)+2.2*np.sin(X/5.1+1)+5*ramp(np.abs(X-292),60,96); rk=ramp(Y,top-.5,top+.5)*ramp(X,204,246); im=mix(im,grad([(0,'#04060B'),(.4,'#232C40'),(.75,'#8496B8'),(1,'#F4F9FF')],np.power(rl,1.05)*(.45+.75*glow(262,100,96,1))),rk)
    def side(Q,box,lit,band=None):
        x0,y0,x1,y1=box; T=cv2.resize(st[y0:y1,x0:x1],(900,int(900*(y1-y0)/(x1-x0)))); t=lum(T); t=np.clip((t-np.percentile(t,2))/(np.percentile(t,98)-np.percentile(t,2)),0,1)*.55+.30
        if band is not None:
            h,w=t.shape; k=knot(w,int(h*band[1]),3); y=int(h*band[0]); hh=k.shape[0]; e=np.gradient(k,axis=0)*9-np.gradient(k,axis=1)*5; t[y:y+hh]=np.clip(t[y:y+hh]*(.62+.42*k)-e*.9,0,1); [cv2.line(t,(0,yy),(w,yy),v,4) for yy,v in ((y-6,.10),(y-1,.95),(y+hh+2,.10),(y+hh+7,.95))]
        A_,m=warpq(np.repeat(t[...,None],3,2),Q); return np.clip(A_[...,0]*lit,0,1.2),m
    # the head, seen from a little to the left and above: front, end and top, with the edges cut off
    F0=[(233,55),(322,60),(322,107),(233,113)]; E0=[(322,60),(352,49),(352,91),(322,107)]; T0=[(233,55),(266,46),(352,49),(322,60)]; mt=[(0,'#05070C'),(.28,'#2E3646'),(.55,'#79849A'),(.8,'#CDD8EA'),(1,'#FFFFFF')]
    sh=np.roll(np.roll(blur(poly([(236,108),(324,103),(354,90),(354,100),(326,117),(236,120)],1),3),0,0),0,1); im=mul(im,1-.8*np.clip(sh,0,1)); F,mf=side(F0,(900,1950,2300,2700),.74,(.30,.40)); E,me=side(E0,(500,1000,1000,1700),.40,(.30,.40)); T,mp=side(T0,(1700,900,2400,1300),1.12)
    F=F*(.72+.55*np.clip(1-(X-233)/90,0,1)); im=mix(im,grad(mt,T),mp); im=mix(im,grad(mt,E),me); im=mix(im,grad(mt,F),mf)
    for a,b,v,w_ in (((233,55),(322,60),1.,1.7),((322,60),(352,49),.9,1.3),((322,60),(322,107),.95,1.7),((233,55),(233,113),.9,1.2),((233,113),(322,107),.10,1.2),((322,107),(352,91),.06,1.2),((233,55),(266,46),.7,.8),((266,46),(352,49),.7,.8)): e=seg([a,b],w_*.7,.12); im=mix(im,np.ones_like(im)*lin(hexc('#DCE8F8'))*v,e*(.62 if v>.5 else .8)*(.55+.45*np.clip(1-(X-233)/130,0,1)))
    # the handle: leather wound round it, a ring at the end and its strap
    hx0,hy0,hx1,hy1=294,52,306,-14; L_=np.hypot(hx1-hx0,hy1-hy0); ux,uy=(hx1-hx0)/L_,(hy1-hy0)/L_; u=(X-hx0)*ux+(Y-hy0)*uy; v=-(X-hx0)*uy+(Y-hy0)*ux; wd=5.4; mh=(1-ramp(np.abs(v),wd-.4,wd+.4))*ramp(u,-1.5,-.8); cyl=np.sqrt(np.clip(1-(v/wd)**2,0,1)); wr=((u+v*.55)/5.2)%1; gr=np.clip(np.minimum(wr,1-wr)*9,0,1); lh=np.clip((.18+.85*np.clip(-(v/wd)*.62+cyl*.62,0,1))*(.35+.65*gr)*(.9+.25*n),0,1); im=mix(im,grad([(0,'#0A0504'),(.4,'#4A2A1A'),(.75,'#A8714A'),(1,'#F8DCB8')],lh),mh); col=(1-ramp(np.abs(v),7.4,8))*ramp(u,-2.4,-2)*(1-ramp(u,2.4,2.8)); im=mix(im,grad(mt,np.clip(.25+.8*np.clip(-(v/8)*.6+np.sqrt(np.clip(1-(v/8)**2,0,1))*.6,0,1),0,1)),col)
    b,g=bolt(214,-6,247,54,17,.12,1.3,4); im=add(im,g,'#8AB8FF',.75); im=add(im,b,'#FFFFFF',1.5); im=add(im,glow(247,55,30,1.8),'#BFE0FF',.95); arc=np.zeros((H,W),f)
    for i,(a,c) in enumerate((((247,55),(300,64)),((247,56),(262,104)),((300,64),(338,78)),((270,58),(318,98)))): bb,gg=bolt(*a,*c,60+i,.16,.5,1); im=add(im,gg*.6,'#7AB0FF',.6); im=add(im,bb,'#F0F8FF',.95)
    fin(im,'cx-thor','#070B18',222,160)
EAGLE=[(52,178),(90,189),(150,208),(235,206),(300,180),(370,166),(410,180),(455,212),(480,202),(520,198),(555,215),(570,185),(600,165),(640,163),(690,172),(770,194),(840,193),(910,178),(905,190),(868,213),(872,218),(930,207),(890,228),(864,240),(868,272),(845,278),(824,318),(927,323),(915,335),(875,345),(870,355),(840,370),(835,376),(800,380),(800,390),(768,394),(770,403),(735,402),(690,402),(620,385),(610,384),(602,420),(693,452),(692,463),(598,434),(560,434),(545,455),(521,454),(500,477),(474,470),(462,455),(435,455),(432,434),(400,434),(306,464),(303,450),(398,422),(400,395),(388,388),(340,402),(290,405),(240,398),(195,370),(165,320),(145,290),(128,280),(122,258),(102,255),(54,232),(60,230),(125,242),(176,263),(136,241),(205,242),(180,235),(100,215),(60,190)]
def shield():
    q=5.5; w,h=292,66; S=load('a74432'); K=K_(850,540,q,w,h); P=place(S,**K); L=lum(P); l=np.clip((L-.04)/.80,0,1); A=on(q,850,540,w,h); m=trace(A,EAGLE,.5896,0,0,0,14,.4); n,_=warp(61); im=grad([(0,'#03060C'),(.4,'#0E2038'),(.75,'#3A6490'),(1,'#D8ECFF')],np.clip(.05+.62*glow(w,18,150,1.1)*(.55+.6*n),0,1)); ray=np.zeros((H,W),f); a=np.arctan2(X-w,Y+46)
    for t,wt,v in ((-.62,.05,.7),(-.34,.07,1),(-.08,.05,.8),(.17,.08,1),(.44,.05,.7)): ray=np.maximum(ray,np.exp(-((a-t)/wt)**2)*v)
    im=add(im,ray*(1-ramp(Y,10,132))*ramp(X,170,210),'#9CCBFF',.26); c=lin(np.clip(P,0,1)); bd=round_(m,-.2,-.9,.55,5,1); cool=mix(c*1.05,grad([(0,'#05070C'),(.4,'#4A5464'),(.75,'#C4CCD8'),(1,'#FFFFFF')],np.power(l,1.1)),np.full((H,W),.30,f)); im=mix(mul(im,1-.6*np.clip(np.roll(blur(m,4),int(4*Z),0),0,1)),mul(cool,.42+.85*bd),m); im=add(im,rim(m,-.1,-1,1.2)*(.3+l),'#DCEEFF',.9); return fin(im,'cx-s-h-i-e-l-d','#060B14',216,166)
def antwasp():
    q=3.6; P=place(load('a69533'),330,840,q,276,70); L=lum(P); l=np.clip(L/np.percentile(L[:,180*Z:],99),0,1); c=lin(np.clip(P,0,1)); im=blurx(mix(c*1.6,grad([(0,'#060302'),(.35,'#4A160C'),(.7,'#C0682A'),(1,'#FFE8A8')],np.power(l,.85)),np.full((H,W),.62,f)),1.1)*(.35+1.0*glow(300,40,140,1))[...,None]; im=add(im,glow(330,26,110,1.6),'#FFB04A',.25)
    # a branch from the snow, warmed, for the ants to walk on
    r=np.random.default_rng(2); br=lambda x:101+4.5*np.sin(x/34)+.02*(x-280); n,_=warp(71,(1.5,3,7,16)); y0=br(X)+(n-.5)*3; t=9.5; v=(Y-y0)/t; mb=(1-ramp(np.abs(v),.95,1.05))*ramp(X,176,214); bark=np.clip(np.sqrt(np.clip(1-v*v,0,1))*.55-v*.42,0,1)*(.45+.9*n); im=mul(im,1-.5*np.clip(np.roll(blur(mb,4),int(6*Z),0),0,1)); im=mix(im,grad([(0,'#070302'),(.4,'#3A2012'),(.75,'#9A6A3C'),(1,'#FFE6B0')],bark),mb)
    S=load('mc5e89uk'); wm=np.zeros(S.shape[:2],f); D=1-lum(S); bgm=cv2.GaussianBlur(D,(0,0),60); wm=np.clip((D-bgm-.10)/.10,0,1); sat=S.max(2)-S.min(2); sat=sat-cv2.GaussianBlur(sat,(0,0),60)*.8; wm=np.maximum(wm,np.clip((sat-.10)/.10,0,1)); bx=np.zeros_like(wm); bx[1780:2480,560:1420]=1; wm=(wm*bx).astype(f); lab,st_=cv2.connectedComponentsWithStats((cv2.GaussianBlur(wm,(0,0),2)>.35).astype(np.uint8))[1:3]; wm=wm*cv2.dilate((lab==1+int(np.argmax(st_[1:,4]))).astype(np.uint8),np.ones((9,9))); wm=solid(wm.astype(f),1500,7)*bx; K=dict(x=980,y=2110,s=6.4,w=318,h=48,rot=-24); W_,m=put(S,wm.astype(f),**K); lw=lum(W_); cw=lin(np.clip(W_,0,1)); im=mul(im,1-.35*np.clip(np.roll(blur(m,5),int(8*Z),0),0,1)); im=mix(im,np.clip(cw*1.55*(.55+.65*round_(m,-.4,-.7,.55,6,1))[...,None],0,1.4),np.clip(m*(.62+.5*(1-lw)),0,1)); im=add(im,rim(m,-.4,-.9,1.),'#FFE9B8',.45)
    A_=load('tnxyxsw3'); D=1-lum(A_); am=np.clip((D-.42)/.16,0,1); bx=np.zeros_like(am); bx[530:760,230:600]=1; am=solid((am*bx).astype(f),3000,5)*bx
    for x,y,s,fp in ((228,86,6.6,False),(268,90.5,8.2,False),(300,92.5,9.6,False)): Q,m=put(A_,am.astype(f),x=415,y=690,s=s,w=x,h=br(x)-9.5,flip=fp,rot=0); k=1-np.clip(D.mean()*0+lum(Q),0,1); im=mul(im,1-.5*np.clip(np.roll(blur(m,1.4),int(1.6*Z),0),0,1)); im=mix(im,grad([(0,'#050202'),(.5,'#4A120C'),(.85,'#E05A34'),(1,'#FFE0C0')],np.clip(lum(Q)*1.05*(.6+.6*round_(m,-.3,-.9,.5,2,.7)),0,1)),m); im=add(im,rim(m,-.2,-1,.6),'#FFC89A',.8)
    fin(im,'cx-ant-man-the-wasp','#120604',214,158)
def blurx(im,s): return cv2.GaussianBlur(im,(0,0),s*Z)
def spiderman():
    q=6.6; P,l=scene('a35477',930,560,7.5,291,66,lo=1,hi=97); im=grad([(0,'#040818'),(.35,'#122A5C'),(.68,'#4E7CC0'),(.88,'#F0B0A0'),(1,'#FFF0DC')],np.power(l,1.25)*(.6+.5*glow(250,30,170,1))); im=add(im,glow(300,132,130,1.4,1.6,.7)*(.2+l),'#FF4A3A',.6)
    S=load('xts93bse'); D=1-lum(S); m0=dark(S,.52,(180,90,1450,1060),3,9,2.); m0=solid(m0,2600,7); mm=np.zeros_like(m0); mm[80:1060,170:1460]=1; m0=m0*mm; x,y,q2=338,72,10.4; Q,m=put(S,m0.astype(f),x=800,y=640,s=q2,w=x,h=y,rot=180); th=seg([(x,-4),(x,y-34)],.55,.2); im=add(im,th,'#FFFFFF',1.); L=lum(Q); a,b=np.percentile(L[m>.7],(3,98)); k=np.clip((L-a)/(b-a),0,1); im=mul(im,1-.55*np.clip(np.roll(np.roll(blur(m,3),int(6*Z),1),int(4*Z),0),0,1)); bd=round_(m,-.6,-.6,.5,4,1)
    red=grad([(0,'#0C0104'),(.35,'#7A0A16'),(.68,'#EC2F2F'),(.9,'#FFA08A'),(1,'#FFF2EA')],np.clip(np.power(k,.8)*(.42+.8*bd),0,1)); im=mix(im,red,m); im=add(im,rim(m,-.8,-.5,.9)*(.3+k),'#FFD0C0',.8); return fin(im,'cx-spider-man','#060A1A',224,182)
G={'cx-the-avengers':avengers,'cx-thor':thor,'cx-s-h-i-e-l-d':shield,'cx-ant-man-the-wasp':antwasp,'cx-spider-man':spiderman}
if __name__=='__main__': run(G)
