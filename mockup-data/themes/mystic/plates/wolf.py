from press import *
q=2.0; SC=2.95*q; K=dict(x=672*q,y=150*q,s=SC,w=300,h=15); at=lambda x,y:(300+(x-700-672)*q/SC,15+(y-150)*q/SC)
C,A,S=fig('nkdttbuk','wolf',K); L=np.clip((lum(place(flat(S,120),**K))-.14)/.76,0,1); l=blur(L,.18)
rock=np.maximum(poly([at(*p) for p in [(300,320),(1000,250),(1060,262),(1110,285),(1160,268),(1235,272),(1300,300),(1500,300),(1540,268),(1590,240),(1680,230),(1760,230),(1760,700),(300,700)]],1.2),A)
mx,my,mr=292,37,50; ml,md=moon(mx,my,mr,20)
sky=grad([(0,'#C9C6BE'),(.35,'#6E6D6C'),(1,'#141416')],np.clip(np.hypot(X-mx,(Y-my)*1.1)/150,0,1)); sky=mix(sky,grad([(0,'#8E8C86'),(.5,'#D6D3C8'),(1,'#FFFDF4')],ml)*1.05,md)
# the wood behind him is his own, etched: only its shadows are left, against the moon
wood=np.power(np.clip(blur(L,.5)*.55+L*.6,0,1),1.7); depth=np.clip(np.hypot(X-mx,Y-my)/mr-.62,0,1); im=sky*(1-(1-wood)*(.35+.6*depth))[...,None]
g=grad([(0,'#08080A'),(.35,'#2A2A2C'),(.7,'#8C8A84'),(1,'#ECE9DE')],np.power(l,1.15)); g*=(.30+.95*glow(286,72,120,1.1,1.1,.75))[...,None]*(1-.55*ramp(Y,104,132))[...,None]; im=mix(im,g,rock)
b=round_(A,-.25,-1,.5,15,1.1); fur=np.clip(np.power(l,1.1)*(.42+1.05*np.power(b,1.4)),0,1); w=grad([(0,'#040405'),(.3,'#1E1D1F'),(.65,'#7E7B75'),(1,'#FFFDF2')],fur); w+=(rim(A,-.1,-1,.8)*(.5+.5*L))[...,None]*.75; im=mix(im,w,A)
# the one thing in colour: the stone on the rock, and its light on everything near it
gx,gy=252,100.5; red=lin(hexc('#FF1A0C')); t=np.deg2rad(-16); u=(X-gx)*np.cos(t)+(Y-gy)*np.sin(t); v=-(X-gx)*np.sin(t)+(Y-gy)*np.cos(t); rr=np.hypot(u/6.2,v/4.1); st=np.clip((1-rr)*Z*4.1*.7+.5,0,1)
I=np.clip(glow(gx,gy,88,1.6),0,1); near=glow(gx,gy,46,1.8); im=mix(im,(lum(im)[...,None]*.95+.012)*red*2.6,np.clip(I*1.05,0,1)); im+=red*(near*.10)[...,None]
im*=(1-.6*np.clip(1.2-np.hypot((X-gx-1)/8.4,(Y-gy-3.6)/3.2),0,1)*(1-st))[...,None]             # it lies in a dip of the rock
r=np.random.default_rng(2); vein=blur(r.normal(0,1,(H,W)),.7)*2.2+blur(r.normal(0,1,(H,W)),2)*4; heart=np.clip(1-np.hypot((u-.8)/5.2,(v-.6)/3.2),0,1); gem=grad([(0,'#4A0202'),(.3,'#A80804'),(.6,'#F81E08'),(.85,'#FF5A2A'),(1,'#FFB48A')],np.clip(.12+.80*heart+.10*vein-.10*rr,0,1)); im=mix(im,gem*1.1,st)
im+=(np.exp(-(((u+2.4)/1.9)**2+((v+1.9)/.62)**2))*.85+glow(gx,gy,17,2.4)*.22)[...,None]*lin(hexc('#FFD0C0'))
im=words(im,'#101012',236,182,1); im+=(stars(30,3,(0,0,180,70),.7)*(1-ramp(X,130,180))*.45)[...,None]; im*=grain(.045); out(im,'cx-werewolf-by-night',82)
