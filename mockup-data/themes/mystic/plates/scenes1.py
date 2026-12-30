# Ten of the boxes, each a short recipe: which old picture, where it sits, its colours and its light
from press import *
def seal(x,y,R,rot=0):
    """a circle of light, drawn in the air"""
    m=ring(x,y,R,.9)+ring(x,y,R*.90,.45)*.8+ring(x,y,R*.62,.6)+ring(x,y,R*.30,.6)
    for k in range(2): m+=seg([(x+R*.62*np.cos(np.deg2rad(rot+45*k+90*i+45)),y+R*.62*np.sin(np.deg2rad(rot+45*k+90*i+45))) for i in range(5)],.42)*.9
    for i in range(8): t=np.deg2rad(rot+45*i); m+=ring(x+R*.76*np.cos(t),y+R*.76*np.sin(t),R*.10,.4)*.9+seg([(x+R*.30*np.cos(t),y+R*.30*np.sin(t)),(x+R*.44*np.cos(t),y+R*.44*np.sin(t))],.4)*.7
    for i in range(48): t=np.deg2rad(rot+7.5*i); m+=seg([(x+R*.92*np.cos(t),y+R*.92*np.sin(t)),(x+R*.97*np.cos(t),y+R*.97*np.sin(t))],.33)*.6
    return np.clip(m,0,1)
def strange():
    P,l=scene('c1961.317',1720,1500,9.7,298,62,lo=1,hi=97); cx,cy=298,62; lit=glow(cx,cy,150,1.25)
    im=grad([(0,'#070309'),(.3,'#2A1418'),(.62,'#8E4A22'),(.85,'#E9A24A'),(1,'#FFE9B8')],np.clip(np.power(l,.92)*(.30+.95*lit),0,1)); win=glow(300,8,62,1.2,1.3,1)*ramp(l,.35,.9); im=mix(im,grad([(0,'#070309'),(.5,'#3E4A78'),(1,'#C3D2F2')],l),win*.75)
    im=mul(im,1-.82*np.clip(disc(cx,cy,31,5),0,1)); s=seal(cx,cy,33,11); im=add(im,blur(s,1.6)*1.7+blur(s,5)*1.6,'#FF7A1E'); im=add(im,s,'#FFD98A',1.15); im=add(im,glow(cx,cy,62,2.2),'#FF8A2A',.42)
    r=np.random.default_rng(5); 
    for _ in range(46): t=r.uniform(0,6.28); d=33+abs(r.normal(0,7)); im=add(im,glow(cx+d*np.cos(t),cy+d*np.sin(t),r.uniform(.8,1.9),1.5),'#FFC060',1.1)
    fin(im,'cx-doctor-strange-wong','#12070C',232,168)
def daredevil():
    P,l=scene('c1941.298',2330,1420,11.6,382,68,lo=2,hi=96); q=11.6; ex=382-(2330-1325)/q; ey=68+(1600-1420)/q; o=ramp(np.hypot((X-ex)/(1085/q),(Y-ey)/(1390/q)),.975,1.0)
    sky=1-ramp(Y,14,58); im=grad([(0,'#0A0204'),(.28,'#3A070B'),(.6,'#A5161A'),(.86,'#F0543A'),(1,'#FFC9A0')],np.power(l,1.12)*(.62+.5*glow(250,26,150,1.1)))
    A=lambda x,y: (382-(2330-x)/q,68+(y-1420)/q); g=poly([A(*p) for p in [(1450,1010),(1560,930),(1530,840),(1600,720),(1760,690),(1980,700),(2170,820),(2300,1000),(2330,1100),(2420,1300),(2440,1700),(2400,2050),(2330,2230),(1620,2230),(1580,2080),(1650,1960),(1600,1780),(1480,1650),(1560,1500),(1420,1380),(1390,1240),(1450,1160)]],.5)
    st=grad([(0,'#060103'),(.3,'#3C0408'),(.62,'#B01116'),(.9,'#FF5A3E'),(1,'#FFD9B8')],np.clip(np.power(l,1.0)*1.12,0,1)); im=mix(im*.78,st,g); im=add(im,blur(rim(g,-1,-.6,2.2),.8)*(.25+l),'#FF8A5A',.45)
    im=mix(im,np.broadcast_to(lin(hexc('#1A0306')),im.shape),o); im=add(im,glow(255,22,64,1.7,1.5,.8)*(1-g),'#FF5A34',.42); r=np.random.default_rng(3)
    for _ in range(34): x,y=r.uniform(205,300),r.uniform(74,126); im=mix(im,np.ones_like(im)*lin(hexc('#FFD27A'))*1.1,poly([(x,y),(x+1.1,y),(x+1.1,y+1.7),(x,y+1.7)],.22)*(1-g)*.8)
    fin(im,'cx-daredevil','#1A0306',250,186)
def hulk():
    q=7.3; K=dict(x=1300,y=640,s=q,w=292,h=66); S,M=cutout('c2022.137',(480,170,2040,2300),fg=[((1100,320),(1100,700),(1000,900),(1300,900),(1500,620),(1250,1250),70),((1700,760),(1900,900),(1700,1080),(1500,1120),40),((780,900),(700,1300),(820,1600),50),((600,1000),(560,1200),20)],bg=[((300,300),(500,1200),30),((2150,400),(2200,1300),40),((1640,860),(1700,900),16),((1500,250),(1900,420),25)]); P,m=put(S,M,**K); L=lum(P); sk=nrm(L[:,170*Z:]); l=np.clip((L-np.percentile(L,3))/(np.percentile(L,92)-np.percentile(L,3)),0,1)
    im=grad([(0,'#04100A'),(.4,'#123A2A'),(.75,'#3E7A54'),(1,'#A8D9A0')],np.power(l,1.5)*(.5+.6*glow(240,30,170,1.2))); b,h=bolt(196,-6,214,100,4,.17,1.0,6); im=add(im,h*(1-m),'#8CFF9A',.55); im=add(im,b*(1-m),'#F2FFE8',1.3)
    u=lambda x,y:(292+(x-1300)/q,66+(y-640)/q); cloak=poly([u(*p) for p in [(1000,560),(1080,640),(1010,900),(1090,1400),(1050,2400),(300,2400),(480,1300),(520,1000),(700,640),(900,540)]],.5)*m; bd=round_(m,-.55,-.6,.62,20,2)
    g=grad([(0,'#03140A'),(.3,'#0F4A1E'),(.6,'#2E9A34'),(.84,'#8FE45E'),(1,'#F0FFC4')],np.clip(np.power(l,1.05)*(.42+.85*bd),0,1)); pu=grad([(0,'#0C0414'),(.4,'#3A1A5C'),(.75,'#8A55B8'),(1,'#E6C9FF')],np.clip(l*(.5+.6*bd),0,1)); g=mix(g,pu,cloak); hair=poly([u(*p) for p in [(930,340),(960,230),(1080,190),(1200,240),(1240,350),(1200,410),(1040,380),(960,410)]],.8)*m; g=mix(g,grad([(0,'#020503'),(1,'#3C5A44')],l),hair*.9)
    im=mix(mul(im,1-.35*blur(m,4)),g,m); im=add(im,rim(m,-1,-.35,1.7)*(.35+l),'#D8FFB0',.95); fin(im,'cx-hulk','#07180F',232,176)
def hawkeye():
    s=15.3; K=dict(x=1700,y=1310,s=s,w=288,h=68); S=load('c1939.62'); L0=S.max(2) if S.ndim==3 else S; L0=cv2.GaussianBlur(L0,(0,0),1.5); row=np.median(np.concatenate([L0[:,60:380],L0[:,3080:3340]],1),1); row=cv2.GaussianBlur(row[:,None],(1,0) if False else (1,81),0)[:,0]; m=(L0<row[:,None]*np.where(np.arange(L0.shape[0])<1250,.80,.66)[:,None]).astype(np.uint8); m[:,:420]=0; m[:,3010:]=0; m[:320]=0; m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9))); cs,hi=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); o=np.zeros_like(m); big=[k for k,c in enumerate(cs) if hi[0][k][3]<0 and cv2.contourArea(c)>25000]; [cv2.drawContours(o,cs,k,1,-1) for k in big]; [cv2.drawContours(o,cs,k,0,-1) for k,c in enumerate(cs) if hi[0][k][3] in big and cv2.contourArea(c)>16000]; m=cv2.GaussianBlur(cv2.erode(o,np.ones((5,5))).astype(f),(0,0),3); P,m=put(S,m.astype(f),**K); l=np.clip((lum(P)-.03)/.42,0,1); A=lambda x,y:(288+(x-1700)/s,68+(y-1310)/s)
    sun=(318,58); im=grad([(0,'#1A0B2E'),(.35,'#472069'),(.65,'#A24E9C'),(.85,'#F0967A'),(1,'#FFE3A8')],np.clip(1-np.hypot((X-sun[0])/1.7,(Y-sun[1]-26))/150,0,1)**1.15); d,md=moon(sun[0]-6,sun[1],44); im=mix(im,grad([(0,'#C86A78'),(.5,'#F6B48C'),(1,'#FFF0C8')],d)*1.05,md); im=add(im,glow(sun[0]-6,sun[1],92,2.2),'#FFB070',.4)
    cl_,ll=scene('uzvs753q',1300,330,7,300,40); im=mul(im,1-.22*(1-ll)*(1-ramp(Y,20,70))*(1-md*.8))
    # the arrow: a real crossbow bolt, on the string, along the line of his arms
    h=A(500,1625); g=A(2035,1000); an=np.rad2deg(np.arctan2(g[1]-h[1],g[0]-h[0])); BL=load('c1916.1758'); bm=dark(1-BL,.0,None) if False else None
    top,bot=A(1140,460),A(1580,2150); st=seg([top,h,bot],.33); im=mix(im,np.ones_like(im)*lin(hexc('#2A1030')),st*.9)
    L=np.hypot(g[0]-h[0],g[1]-h[1])+16; ux,uy=(g[0]-h[0])/(L-16),(g[1]-h[1])/(L-16); e=(h[0]+ux*L,h[1]+uy*L); im=mix(im,np.ones_like(im)*lin(hexc('#1B0A20')),seg([h,e],.75)); P2=lambda a,b:(h[0]+ux*a-uy*b,h[1]+uy*a+ux*b); hd=poly([P2(L-1,-2.2),P2(L+7,0),P2(L-1,2.2),P2(L+.6,0)],.2); fl=poly([P2(2,0),P2(4,-1.7),P2(13,-1.7),P2(16,0),P2(13,1.7),P2(4,1.7)],.25)
    br=grad([(0,'#0C0514'),(.35,'#2A1238'),(.68,'#7A3F7E'),(.9,'#F0A884'),(1,'#FFE9C8')],np.clip(np.power(l,.9)*(.55+.6*round_(m,.5,-.6,.6,8,.8)),0,1)); im=mix(im,br,m); im=add(im,rim(m,.8,-.6,1.),'#FFD0A0',.9)
    im=mix(im,np.ones_like(im)*lin(hexc('#8A3FD0')),fl*.95); im=mix(im,np.ones_like(im)*lin(hexc('#FFE9C8')),hd); im=add(im,glow(e[0]+ux*5,e[1]+uy*5,9,2.5),'#FFD9A0',.7); fin(im,'cx-hawkeye','#1A0B2E',206,150,st=20)
def moonknight():
    P,l=scene('c2012.155',2230,860,9.2,296,50,lo=1,hi=99); im=grad([(0,'#04060C'),(.35,'#1C2638'),(.7,'#6E7F98'),(1,'#F2F5FA')],np.power(l,1.35)); sky=1-ramp(Y,66,92); sk=grad([(0,'#03050A'),(1,'#1A2438')],ramp(Y,0,96)*.8+.2*l); 
    A=lambda x,y:(296+(x-2230)/9.2,50+(y-860)/9.2); py=poly([A(2230,850),A(2770,1390),A(1700,1390)],.25)+poly([A(690,860),A(1190,1380),A(180,1380)],.25); land=np.clip(ramp(Y,A(0,1385)[1]-1,A(0,1385)[1]+1)+py,0,1); im=mix(sk,im,land)
    mx,my,mr=226,42,29; d,md=moon(mx,my,mr); cres=md*(1-disc(mx+12.5,my-5,mr-2.2,1.6)); im=mix(im,sk+.012*d[...,None],md*(1-land)); im=add(im,stars(90,12,(150,0,382,84),.9)*(1-md)*(1-land),'#DCE6FF',.9); im=mix(im,grad([(0,'#8FA2BE'),(.5,'#E6EDF6'),(1,'#FFFFFF')],d)*1.1,cres*(1-land)); im=add(im,(glow(mx-14,my+6,86,2.1)+blur(cres,2.6)*.9)*(1-.55*land),'#B9CCF0',.42)
    im=mul(im,1-.5*land*ramp(X-296,-4,3)*(1-ramp(X-296,0,60))*py*.9); im=add(im,np.clip(py,0,1)*(1-ramp(X-296,-2,1))*ramp(X,238,296)*l,'#E8F0FF',.5); im=mul(im,1-.5*ramp(Y,104,132)); fin(im,'cx-moon-knight','#05070E',214,132,st=26)
def marvel():
    P,l=scene('yxvbu6s7',1650,1020,6.6,336,95,lo=2,hi=97); hx,hy=336,95; hor=ramp(Y,96,101); im=grad([(0,'#060B26'),(.45,'#1D3178'),(.8,'#6E86D8'),(1,'#F0F2FF')],np.power(l,1.5)*(.75+.4*ramp(Y,20,96))); low=glow(300,112,170,1.5,1.5,.62)*(1-hor); im=add(im,low,'#E0402C',.75); im=add(im,low**2.4,'#FFB04A',.5)
    # the tail: gold at its heart, red at its edges
    ax,ay=hx-1650/6.6,hy-(1020-600)/6.6; tx,ty=hx-ax,hy-ay; TL=np.hypot(tx,ty); tx/=TL; ty/=TL; u=(hx-X)*tx+(hy-Y)*ty; v=np.abs(-(hx-X)*ty+(hy-Y)*tx); wd=1.1+np.clip(u,0,None)*.082; T=np.clip(1-v/wd,0,1)*(u>0)*(1-np.clip(u/250,0,1))**.7
    im=add(im,np.power(T,1.2)*(.55+.7*l),'#FF6A2E',.85); im=add(im,np.power(T,2.6)*(.6+.6*l),'#FFE08A',1.5); im=add(im,glow(hx,hy,64,2.6),'#FFC060',.95); st=np.zeros((H,W),f)
    for i in range(8): t=np.deg2rad(45*i+22.5*0); R=19 if i%2==0 else 10; dx,dy=X-hx,Y-hy; a=dx*np.cos(t)+dy*np.sin(t); b=np.abs(-dx*np.sin(t)+dy*np.cos(t)); st=np.maximum(st,np.clip(1-a/R,0,1)**1.4*np.clip(1-b/(1.7*np.clip(1-a/R,0.02,1)),0,1)*(a>0))
    im=add(im,st,'#FFF6D8',1.7); im=add(im,glow(hx,hy,6,1.2),'#FFFFFF',1.5); gl=hor*l; im=mix(im,grad([(0,'#03050F'),(.5,'#24284E'),(1,'#F0A870')],np.clip(l*(.4+.9*glow(hx,100,110,1.2,1.4,1)),0,1)),hor); fin(im,'cx-captain-marvel','#070C28',204,128,st=20)
def warp(seed,k=(4,9,20,44)):
    """gas and dust: noise pulled along by more noise"""
    r=np.random.default_rng(seed); N=lambda K:nrm(sum(blur(r.normal(0,1,(H,W)),q)*q**1.15 for q in K),1,99); dx,dy=N((14,34)),N((14,34)); n=N(k); g=lambda n,a:cv2.remap(n,((X*Z)+(dx-.5)*a*Z).astype(f),((Y*Z)+(dy-.5)*a*Z).astype(f),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    return g(n,90),g(1-np.abs(2*g(n,60)-1),40)
def guardians():
    q=7.2; w,h=314.5,60; P,l=scene('uzvs753q',1430,640,q,w,h,lo=1,hi=98); A=lambda x,y:(w+(x-1430)/q,h+(y-640)/q); sea=ramp(Y,A(0,925)[1]-1,A(0,925)[1]+2); n,fl=warp(8); sx,sy=A(1130,740)
    gx,gy=A(1500,760); k=np.clip(n*.34+fl**3*.16+1.0*glow(gx-4,gy,150,1.05)-.12,0,1); sky=grad([(0,'#0B0622'),(.28,'#2C1160'),(.52,'#8C2C86'),(.74,'#EC6E4C'),(1,'#FFE6A8')],k); im=sky*(.22+1.05*np.power(l,1.1))[...,None]; im=add(im,fl**5*n*(1-sea),'#7FE0E8',.20); im=add(im,stars(190,8,(140,0,382,104),1.)*(1-sea)*ramp(l,.35,.6),'#FFF6E0',1.)
    d,md=moon(222,30,15,40); im=mix(im,grad([(0,'#103248'),(.45,'#3FA3A4'),(1,'#F0FFE0')],d*np.clip(.75+(X-222)*.035+(Y-30)*.0,.12,1.1)),md); t=np.deg2rad(-18); rg=np.clip(ring(222,30,23.5,2.4,.26,-18)+ring(222,30,28,1.,.26,-18)*.7,0,1); fr=1-md*((-(X-222)*np.sin(t)+(Y-30)*np.cos(t))<0); im=mix(im,np.ones_like(im)*lin(hexc('#F6D9A0')),rg*fr*.85)
    im=mix(im,grad([(0,'#08041A'),(.4,'#3A1A66'),(.75,'#D8647A'),(1,'#FFE8B8')],np.power(l,1.1)*(.5+.75*glow(sx,104,110,1.1,1.1,.8))),sea); im=add(im,glow(gx-6,gy,70,1.7)*np.power(l,1.2)*(1-sea),'#FFE0A0',1.1); sp=np.clip(poly([A(*p) for p in [(1150,960),(1230,780),(1370,690),(1380,580),(1420,470),(1480,440),(1560,510),(1640,560),(1800,960),(1790,1010),(1690,1100),(1200,1100)]],2),0,1); im=mix(im,grad([(0,'#0A0416'),(.5,'#4A1838'),(1,'#FFB070')],np.clip(l*.9,0,1)),sp*(1-ramp(l,.30,.62))*.92)
    fin(im,'cx-guardians-of-the-galaxy','#110A2C',214,146,st=24)
def ashes():
    q=7.7; w,h=268,66; P=place(load('a129639'),760,1290,q,w,h); L=lum(P); l=np.clip((L-.03)/(np.percentile(L[:,190*Z:],99.2)-.03),0,1); A=lambda x,y:(w+(x-760)/q,h+(y-1290)/q); im=lin(np.clip(P,0,1))*1.5; im=mix(im,grad([(0,'#08060C'),(.3,'#33283A'),(.6,'#A9763C'),(.85,'#F6D08A'),(1,'#FFF8E2')],np.power(l,.80)),np.full((H,W),.72,f)); im=add(im,glow(300,20,130,1.2,1.6,.8)*(.35+l),'#8E7AA8',.42)
    r=np.random.default_rng(9); ash=np.zeros((H,W),f); hot=np.zeros((H,W),f); x0,y0=A(840,900)
    for _ in range(760):
        t=r.random()**1.5; x=x0+6+t*118+r.normal(0,5+t*12); y=y0+8-t*32+r.normal(0,5+t*17); s=r.uniform(.35,1.5)*(1.15-t*.6); an=r.uniform(0,3.1); ys=slice(max(0,int((y-3)*Z)),max(0,int((y+3)*Z))); xs=slice(max(0,int((x-3)*Z)),max(0,int((x+3)*Z))); dx,dy=(X-x)[ys,xs],(Y-y)[ys,xs]; v=np.clip(1.4-(np.abs(dx*np.cos(an)+dy*np.sin(an))/s+np.abs(-dx*np.sin(an)+dy*np.cos(an))/(s*.55)),0,1); (hot if t<.16 and r.random()<.6 else ash)[ys,xs]=np.maximum((hot if t<.16 else ash)[ys,xs],v*r.uniform(.35,1))
    im=mix(im,np.ones_like(im)*lin(hexc('#D9C9BC')),ash*.9); im=mix(im,np.ones_like(im)*lin(hexc('#FFC878'))*1.2,hot); im=add(im,blur(hot,2),'#FF9A40',.8); fin(im,'ch-7','#0D0A10',220,160)
def gods():
    q=10.6; w,h=292,60; P,l=scene('c1967.236',1280,900,q,w,h,lo=1,hi=97); A=lambda x,y:(w+(x-1280)/q,h+(y-900)/q); cx,cy=A(1230,1080); im=grad([(0,'#060818'),(.35,'#1C2850'),(.7,'#6A82BC'),(1,'#E6EDFF')],np.power(l,1.35)*(.60+.3*glow(330,10,170,1.1)))
    cella=poly([A(590,690),A(1200,590),A(1860,640),A(1850,1430),A(1500,1480),A(600,1520)],3); w_=np.clip(glow(cx,cy,88,.8,1.15,1)*1.25,0,1)*cella; fire=grad([(0,'#1C0A06'),(.22,'#6A2C0E'),(.5,'#E08A2C'),(.8,'#FFD278'),(1,'#FFF8DC')],np.power(l,.85)*(.35+.95*glow(cx,cy,70,1.1,1.2,1))); im=mix(im,fire,w_); im=add(im,glow(cx,cy,120,2)*(.25+l),'#FF9A3A',.24)
    im=add(im,glow(cx,A(0,1500)[1],70,1.6,1.4,.4)*l,'#FFB45A',.8); im=add(im,stars(80,31,(190,0,382,40),.8)*(1-cella)*ramp(l,.5,.8),'#FFF4DC',1.); fin(im,'ch-8','#0A0D22',262,178,st=18)
def split():
    P,l=scene('a110663',740,640,7.0,284,64,lo=1,hi=99); c=lin(np.clip(P*1.18,0,1)); L=X-(290+(Y-60)*.05); red=1-ramp(L,-34,20); k=np.power(l,.95); warm=grad([(0,'#0E0406'),(.35,'#5E1414'),(.7,'#D8542E'),(1,'#FFE0B0')],k); cold=grad([(0,'#04060F'),(.35,'#152C62'),(.7,'#4E86D0'),(1,'#E8F4FF')],k)
    t=mix(cold,warm,red); im=c*.62+t*.62; im=mul(im,.72+.55*glow(282,52,120,1.1)); im=add(im,glow(289,40,40,2.2,.6,1.3),'#FFE8C8',.45); r=np.random.default_rng(2)
    for _ in range(40): a=r.uniform(-1.6,1.6)-1.57; d=abs(r.normal(0,15)); x,y=289+d*np.cos(a),38+d*np.sin(a); im=add(im,seg([(x,y),(x+2.4*np.cos(a)*r.random(),y+2.4*np.sin(a)*r.random())],.3),'#FFE2A0',1.)
    fin(im,'ch-4','#150A10',230,176)
G={'cx-doctor-strange-wong':strange,'cx-daredevil':daredevil,'cx-hulk':hulk,'cx-hawkeye':hawkeye,'cx-moon-knight':moonknight,'cx-captain-marvel':marvel,'cx-guardians-of-the-galaxy':guardians,'ch-7':ashes,'ch-8':gods,'ch-4':split}
if __name__=='__main__': run(G)
