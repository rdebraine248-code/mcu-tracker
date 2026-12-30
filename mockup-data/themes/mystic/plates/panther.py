from press import *
S=load('kggfp7qj'); F=flat(S,260); K=dict(x=1735,y=1190,s=6.95,w=377,h=122)
m=dark(S,.36,(335,455,1705,1150),op=9,cl=13); lo=dark(S,.2,(335,455,1705,1150),op=7,cl=9); y=np.arange(S.shape[0],dtype=f)[:,None]; m=mix(m[...,None],lo[...,None],ramp(y,1040,1085)[...,None])[...,0]
A=place(m,fill=0,**K); P=place(F,fill=(1,1,1),**K); L=np.clip(lum(P),0,1); r=np.random.default_rng(5); moon=(306,34,32)
sky=grad([(0,'#0E0824'),(.3,'#2A1660'),(.55,'#5E389C'),(.74,'#A86AB8'),(.86,'#E8A8A8'),(1,'#F6CFA0')],np.clip(Y/84,0,1)); sky=mix(sky,sky*lin(hexc('#7A70D0')),ramp(np.abs(X-300),50,170)*.75)
sky+=glow(*moon[:2],130,2.4)[...,None]*lin(hexc('#D0A8F6'))*.42; d=disc(*moon); mare=blur(r.normal(0,1,(H,W)),4)*24+blur(r.normal(0,1,(H,W)),1.4)*5; shade=.86+.14*np.clip(1-np.hypot(X-298,Y-26)/44,0,1); sky=mix(sky,lin(hexc('#F4ECFF'))*(shade*(1+.07*mare))[...,None],d); sky+=stars(110,4,(0,0,382,58))[...,None]*(1-d[...,None])*.8
# hills far off are pale and blue; the ground under it is deep violet, lit in a pool behind it
far=ramp(Y,64,74); near=ramp(Y,86,112)
ink=np.power(L,1.35); hill=mix(grad([(0,'#2A1A58'),(1,'#9A74C0')],ink),grad([(0,'#0A0618'),(.45,'#2A1C52'),(.8,'#5A4690'),(1,'#8A72BC')],ink),near)
hill*=(.55+1.15*glow(300,96,120,1.3,1,.42))[...,None]; hill=mix(hill,hill*lin(np.clip(P*1.1,0,1))*1.9,.35); hill*=(1-.62*ramp(Y,112,134))[...,None]
im=mix(sky*np.power(L,1.2)[...,None],hill,far)
im*=(1-.62*np.clip(blur(place(m,x=1735,y=1150,s=6.95,w=374,h=118,fill=0)*ramp(Y,96,108),1.6),0,1)*(1-A))[...,None]          # its shadow, towards us
herbs=[(207,117,.8),(213,122,.55),(246,124,.7),(272,120,.45),(339,123,.8),(347,117,.5),(371,125,.65)]
for x,yy,s in herbs: im+=(glow(x,yy,15*s,2.2,1.25,.8)*.55)[...,None]*lin(hexc('#B45AFF'))
C=place(S,**K); raw=lum(C); lowf=blur(raw,2.4); fine=np.clip((raw-lowf)*5.5,-1,1); form=np.clip((lowf-.055)/.13,0,1); body=round_(A,-.1,-1,.5,15,1.3); face=glow(188,46,26,.8)
coat=grad([(0,'#040209'),(.25,'#140C2A'),(.5,'#2C1F5C'),(.75,'#6A54B0'),(1,'#DCC8FF')],np.clip(.13+.30*form*(1-.4*face)+.46*np.power(body,2.6)*(1-.5*face)+(.20+.30*face)*fine+.14*face-.12*ramp(Y,60,110),0,1)); e=np.clip((C[...,0]-C[...,2])*3-.35,0,1)*(X<196)*(Y<44); coat=mix(coat,lin(hexc('#FFC24A'))*1.5,e)
coat+=(rim(A,0,-1,.7)*ramp(-Y,-78,-40)*(.75+.5*fine))[...,None]*lin(hexc('#F0E0FF'))*.8
for x,yy,s in herbs: coat+=(glow(x,yy,26*s,2)*.30)[...,None]*lin(hexc('#B45AFF'))
im=mix(im,coat,A)
for x,yy,s in herbs:                                   # the herb: small lit flowers down in the grass
    for a in (-52,-18,18,52): t=np.deg2rad(a); px,py=x+np.sin(t)*2.2*s,yy-np.cos(t)*2.4*s; u=(X-px)*np.cos(t)+(Y-py)*np.sin(t); v=-(X-px)*np.sin(t)+(Y-py)*np.cos(t); im=mix(im,lin(hexc('#E6C2FF'))*1.25,np.clip(1.5-np.hypot(u/(.75*s),v/(1.7*s)),0,1)*(.35+.6*L))
    im+=(np.exp(-((X-x)**2+(Y-yy)**2)/(2*(1.0*s)**2))*.9)[...,None]*lin(hexc('#D9A0FF'))
im=words(im,'#170C30',226,150,1); im+=(stars(60,9,(0,0,200,120),.8)*(1-ramp(X,150,200))*.5)[...,None]; im*=grain(.03); out(im,'cx-black-panther-wakanda')
