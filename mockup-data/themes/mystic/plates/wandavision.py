from press import *
S=load('ecy25eh4'); q=2.552; SC=10.15; K=dict(x=390*q,y=24*q,s=SC,w=286,h=0); P=place(S,**K)
def at(x,y): return (286+(x-390)*q/SC,(y-24)*q/SC)                 # a point of the painting (as I looked at it, 1100 high) on the plate
def pl(L,s=.5): return poly([at(*p) for p in L],s)
R,G,B=P[...,0],P[...,1],P[...,2]
she=pl([(165,425),(205,428),(262,455),(300,520),(345,470),(372,470),(370,520),(330,575),(300,620),(330,1000),(40,1000),(100,640),(125,470)],1.2); blue=np.clip((B-R)*5+.35,0,1)*she*(1-pl([(205,428),(250,440),(262,470),(225,490),(178,450)],.4)*0)
he=pl([(440,520),(520,440),(560,430),(610,440),(700,520),(735,700),(700,1000),(400,1000),(405,560)],1.2); red=np.clip((R-G)*3.2-.35,0,1)*he*(1-pl([(585,565),(640,555),(640,600),(590,600)],.3))
l=lum(P)
sc=np.stack([np.clip(l*1.55+.02,0,1),l*.24,l*.30],-1); gr=np.stack([l*.42,np.clip(l*1.35+.03,0,1),l*.62],-1); C=mix(P,sc,np.clip(blue*1.1,0,1)); C=mix(C,gr,np.clip(red*1.15,0,1))
lining=np.clip((B-R+.06)*4,0,1)*he*(1-red); C=mix(C,np.stack([np.clip(l*1.12,0,1),l*.93,l*.55],-1),lining*.85)
face=np.clip(pl([(540,372),(560,362),(586,380),(592,410),(580,436),(556,440),(543,420),(538,400)],.45)+pl([(545,430),(580,432),(588,450),(545,452)],.6)+pl([(420,455),(440,445),(468,480),(462,512),(438,512),(425,490)],.5),0,1); fl=np.clip(l*1.0,0,1); C=mix(C,np.stack([np.clip(fl*1.02,0,1),fl*.30,fl*.24],-1),face*.86)
c=lin(np.clip((C-.02)*1.04,0,1))
# one evening over all of it: the sky burns between them and goes to plum at the edges
sky=1-np.clip(she+he,0,1); w=1-ramp(Y,66,96)
c*=mix(np.broadcast_to(lin(hexc('#C99AB8')),c.shape),np.broadcast_to(lin(hexc('#FFF0D0')),c.shape),glow(292,52,150,1.1,1.1,.8)); c=mix(c,c*c*1.5+c*.35,.5)
c*=(.42+1.0*glow(292,58,150,.9,1.15,1))[...,None]; c*=(1-.5*ramp(Y,104,134))[...,None]
def add(x,y,r,h,a,p=2.2): 
    global c; u,v=at(x,y); c=c+(glow(u,v,r,p)*a)[...,None]*lin(hexc(h))
add(352,478,34,'#FF3050',1.0,2.6); add(352,476,9,'#FFB0B0',1.1,2); add(556,374,16,'#FFD24A',.8,2.4); u,v=at(556,374); c=mix(c,lin(hexc('#FFF0A0'))*1.4,np.clip(1.6-(np.abs(X-u)+np.abs(Y-v)*.8)/1.15,0,1))
mn=at(236,196); sn=at(543,208); md=disc(*mn,17.2,1.2); c=mix(c,c*lin(hexc('#D8E4FF'))*2.1+.02,md); c+=(glow(*mn,40,2)*.20)[...,None]*lin(hexc('#C8D8FF')); sd=disc(*sn,17.6,1.2); c=mix(c,c*np.array([1.75,1.0,.8],f),sd); c+=(glow(*sn,44,2)*.30)[...,None]*lin(hexc('#FF7A40'))
# what she's doing to the air: thin red threads turning round her hand
r=np.random.default_rng(8); hx,hy=at(352,474); th=np.zeros((H,W),f)
for k in range(5):
    a=np.linspace(0,1,90); ph=r.uniform(0,6.3); R0=r.uniform(4,10); t=ph+a*r.uniform(3,5.2); rr=R0*(.5+.8*a); pts=np.stack([hx+np.cos(t)*rr*1.25,hy+np.sin(t)*rr*.75-a*3],-1); 
    for i in range(89): cv2.line(th,tuple(int(z*Z*16) for z in pts[i]),tuple(int(z*Z*16) for z in pts[i+1]),float(np.sin(a[i]*3.14)),1,cv2.LINE_AA,4)
c+=(th*.8+blur(th,.9)*1.6)[...,None]*lin(hexc('#FF4A5E'))
# hung in its own gilded arch: the wall round it is the box's ground
cx,cy=at(390,395); R0=363*q/SC; dist=np.where(Y<cy,np.hypot(X-cx,Y-cy),np.abs(X-cx))-R0; wall=grad([(0,'#2C0A22'),(1,'#4A1434')],np.clip(glow(cx,60,190,1.2),0,1)); lat=np.minimum(np.abs(((X+Y)%13)-6.5),np.abs(((X-Y)%13)-6.5)); wall+=(np.clip(1-lat/.28,0,1)*.13*ramp(X,120,230))[...,None]*lin(hexc('#E9A25A'))
c*=(1-.55*np.clip(1+dist/7,0,1)**2)[...,None]; c=mix(c,wall,np.clip(dist*Z+.5,0,1)); band=np.clip(1.5-np.abs(dist-1.2)*Z/1.6*.8,0,1); shine=.55+.45*np.sin(np.arctan2(Y-cy,X-cx)*3+1.2); c=mix(c,grad([(0,'#8A5A1E'),(.5,'#D9A64A'),(1,'#FFF0B8')],shine),band); c=mix(c,lin(hexc('#1E0810')),np.clip(1.2-np.abs(dist-3.2)*Z*.9,0,1)*.9); c=mix(c,grad([(0,'#8A5A1E'),(1,'#F6DA94')],shine),np.clip(1.1-np.abs(dist-4.6)*Z*.9,0,1))
c+=(glow(cx-1,cy-R0,16,2.4)*.35)[...,None]*lin(hexc('#FFE0A0'))
c+=(stars(34,12,(0,0,186,100),.7)*(1-ramp(X,140,186))*.4)[...,None]*lin(hexc('#FFD8C0')); c*=grain(.03); out(c,'cx-wanda-vision',82)
