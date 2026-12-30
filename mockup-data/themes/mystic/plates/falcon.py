from press import *
R=load('mr79h86c'); B=place(R,x=1640,y=700,s=3.05,w=300,h=74); b=np.clip((lum(B)-.10)/.62,0,1); r=np.random.default_rng(4)
sun=(340,28); air=grad([(0,'#F6E9D2'),(.25,'#C9D2DA'),(.6,'#6E8CA8'),(1,'#1E3650')],np.clip(np.hypot((X-sun[0])/1.5,Y-sun[1])/120,0,1))
soft=blur(b,.35); far=1-ramp(Y,40,112); mt=grad([(0,'#1C3048'),(.4,'#4E6E8C'),(.75,'#A9C0D2'),(1,'#FBFAF4')],np.power(soft,.9)); im=mix(mt,air,.22+.5*far*(1-soft*.6)); im*=(.72+.55*glow(*sun,170,1.3))[...,None]
im+=(glow(*sun,60,2)*.35)[...,None]*lin(hexc('#FFE9C8')); im=im*(1-.45*ramp(Y,92,132))[...,None]+(blur(snow(26,3,2,5,(200,0,382,132)),.8)*.10)[...,None]; s0=snow(170,11,.25,.9); im=mix(im,np.ones_like(im)*.95,s0*.6)
im*=(1-.45*np.clip(glow(300,112,120,1.1,1.2,.42),0,1))[...,None]; K=dict(x=1865,y=917,s=13.6,w=378,h=112,rot=60.5); C,A,_=fig('c1916.1082','arm',K,2); l=lum(C); d=np.clip((l-.03)/.62,0,1)
st=grad([(0,'#020409'),(.2,'#101A26'),(.45,'#33475C'),(.72,'#8AA0B4'),(.92,'#E2EAF0'),(1,'#FFFFFF')],np.clip(.05+.80*np.power(d,1.0)+.28*(d-blur(d,1.6)),0,1)); st*=(.72+.5*np.clip(1-(Y-88)/44,0,1))[...,None]
sx,sy,sr=336,111,12.5; P=[(sx+np.cos(np.deg2rad(-96+36*i))*(sr if i%2==0 else sr*.42),sy+np.sin(np.deg2rad(-96+36*i))*(sr if i%2==0 else sr*.42)*.94) for i in range(10)]
sm=poly(P,.22); sh=np.power(np.clip(d*1.25,0,1),.9)*(1-.35*np.clip((Y-sy)/sr,0,1)); worn=np.clip(blur(np.random.default_rng(7).normal(0,1,(H,W)),.35)*1.6-1.15,0,1); st*=(1-.55*np.clip(blur(sm,.9)*1.4-sm,0,1))[...,None]; st=mix(st,grad([(0,'#2A0304'),(.4,'#8E120E'),(.7,'#C4241A'),(1,'#E8463A')],sh),sm*(1-worn*.8)); st+=rim(A,.2,-1,.8)[...,None]*lin(hexc('#FFF0DA'))*.5
im=mix(im,st,A)
K=dict(x=1262,y=1945,s=11.0,w=291,h=96,flip=True); C,F,_=fig('sv8wfdra','falcon',K,1.4); L=np.clip((lum(C)-.12)/.62,0,1); l=blur(L,.12)
im*=(1-.75*np.clip(blur(F*ramp(Y,84,92)*(1-ramp(Y,100,108)),1.3)*1.6,0,1)*A*(1-F))[...,None]
def fp(P): return poly([(291-(540+a/1.062-1262)/11.0,96+(1000+c/1.062-1945)/11.0) for a,c in P],.35)
col=np.broadcast_to(lin(hexc('#F3E2BE')),im.shape).copy()                     # breast and legs: cream
back=fp([(812,105),(835,60),(910,30),(1000,50),(1030,80),(990,82),(930,68),(880,78),(870,110),(900,120),(850,170),(800,200),(790,240),(800,330),(800,400),(740,500),(640,590),(500,680),(330,740),(180,850),(80,930),(20,990),(0,980),(40,780),(120,640),(400,520),(560,330),(700,250)]); wing2=fp([(930,275),(1000,290),(1005,340),(960,490),(860,590),(900,540),(950,420)])
col=mix(col,lin(hexc('#8E3A22')),np.clip(back+wing2,0,1)*.96); col=mix(col,lin(hexc('#F1D2A0')),fp([(500,560),(640,560),(560,620),(400,690),(320,680)])*.75); yel=fp([(960,80),(1010,70),(1030,95),(1000,120),(960,118)])+fp([(430,1085),(440,1030),(520,985),(515,920),(560,900),(560,975),(720,1000),(735,900),(765,890),(770,960),(890,945),(940,980),(920,1080),(820,1110),(740,1010),(700,1120)]); col=mix(col,lin(hexc('#F0A92A')),np.clip(yel,0,1)*.9)
bd=round_(F,.55,-.8,.5,13,1.0); bird=col*(.16+1.15*np.power(l,1.1)*(.42+.85*np.power(bd,1.3)))[...,None]; bird=mix(bird,bird*lin(hexc('#8FB2D8'))*1.5,(1-np.power(bd,.8))*.35*(1-np.clip(yel,0,1))); bird+=(rim(F,.7,-.7,.8)*(.4+.6*L))[...,None]*lin(hexc('#FFE6C0'))*.95
im=mix(im,bird,F)
im=words(im,'#1A2A3C',240,184,1); s1=snow(70,21,.4,1.7,(170,0,382,132)); im=mix(im,np.ones_like(im),s1*.8*ramp(X,176,236)); im+=(snow(60,31,.25,.7,(0,0,240,132))*.35)[...,None]; im*=grain(.03); out(im,'cx-falcon-winter-soldier',82)
