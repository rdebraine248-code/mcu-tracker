# The four archives' pieces: real African work from the Cleveland Museum of Art (CC0), turned to black vibranium and standing in the black sand, the light of its own color running in its carving.
# A drum for the reports (the War Dogs' word home), a shield for the people, two blades for the challengers, a ram mask for the Collection. 196 x 172 at three times the size, see-through round it.
#   python3 archive.py [rep cp raft coll]     ART=folder with cNUMBER.jpg (openaccess-cdn.clevelandart.org/NUMBER/NUMBER_print.jpg)
#   Drum (ngoma), Eastern Africa, by 1928: 1929.343.  Shield, Uganda?, early 1900s: 1992.187.  Throwing knife, D.R. Congo, before 1918: 1918.661.  Sword (ngulu), D.R. Congo, late 1800s to early 1900s: 2015.158.  Ram mask (Bolo), Burkina Faso, early 1900s: 2016.56
import os,sys; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H0,'../mystic/plates')); import press as P; import cv2,numpy as np
from PIL import Image
f=np.float32; Z=3; W,H=196*Z,172*Z; P.W,P.H=W,H; y,x=np.mgrid[0:H,0:W].astype(f); X,Y=x/Z,y/Z; P.X,P.Y=X,Y; hexc,lin,srgb=P.hexc,P.lin,P.srgb
R=np.random.default_rng(7); blur=lambda a,s: cv2.GaussianBlur(a.astype(f),(0,0),s*Z); ramp=P.ramp
def noise(s,seed): r=np.random.default_rng(seed); a=r.random((int(H/Z/s)+3,int(W/Z/s)+3)).astype(f); return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
CR=119.
def dune(cx,w,h):
    """the top of the sand at each x: level at both edges so the four stand on one ground, heaped where the piece is"""
    u=X[0]/196; base=CR+2.2*np.sin(u*2*np.pi)*np.sin(u*np.pi); return base-h*np.exp(-((X[0]-cx)/w)**2)
CUT=dict(d=('c1929.343',(679,545,2771,3160),[((1200,1000),(1700,2600),300),((1500,650),(2300,640),40)],[((640,1300),(350,2700),60),((900,2600),(800,3000),50),((2790,900),(2790,2400),10)]),
 s=('c1992.187',(500,306,1700,3285),[((1100,600),(1100,3000),120)],[]),k=('c1918.661',(280,343,2560,3050),[((400,1410),(1700,1330),40),((2000,1400),(1870,2700),50),((1700,900),(2150,400),25),((1950,2150),(2450,2240),30)],[((1200,2000),(1500,2700),120),((2350,1600),(2450,1900),60)]),
 n=('c2015.158',(773,267,1598,3200),[((1190,1200),(1190,2700),50),((850,800),(1050,1200),30),((1530,800),(1330,1200),30)],[((1190,500),(1190,820),60)]),m=('c2016.56',(356,378,2555,3090),[((1450,1300),(1450,2800),300)],[]))
def piece(k,px,py,s,w,h,rot=0):
    n,rect,fg,bg=CUT[k]; S,M=P.cutout(n,rect,fg,bg); K=dict(x=px,y=py,s=s,w=w,h=h,rot=rot); return P.place(S,**K),np.clip(P.place(M,fill=0,**K),0,1)
def vib(im,m,acc,hot=1.,lo=2,hi=98,g=1.,cut=.5,wide=1.5,line=None):
    """as black vibranium: its own shading, silver where the light takes it, and its carving lit from inside"""
    L=P.lum(im); a,b=np.percentile(L[m>.6],[lo,hi]); L=blur(np.clip((L-a)/(b-a),0,1),.22); L=np.clip(L+.55*(L-blur(L,1.4)),0,1)**(1.35*g)
    C=P.grad([(0,'#030206'),(.25,'#0C0813'),(.5,'#231A34'),(.72,'#51456D'),(.88,'#9288AC'),(1,'#E4DEF2')],L)
    if line is None: q=cv2.morphologyEx(blur(L,.35),cv2.MORPH_BLACKHAT,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(wide*2*Z)|1,)*2)); line=np.clip((q-cut*.3)/.22,0,1)
    line=line*np.clip(cv2.erode(m,np.ones((5,5)))*1.0,0,1); A=lin(hexc(acc)); G=line[...,None]*(A*.8+.2*np.array([.6,.35,1.],f))*1.35*hot+blur(line,1.2)[...,None]*A*.85*hot+blur(line,4)[...,None]*A*.45*hot
    # light along its edges: silver-violet from over the left shoulder, its own color from behind on the right
    e=lambda dx,dy,s: np.clip(m-blur(cv2.warpAffine(m,np.array([[1,0,dx*Z],[0,1,dy*Z]],f),(W,H)),s),0,1)*m
    return C*(.62+.5*ramp(-X*.4-Y,-150,-10))[...,None]+G+e(1.5,1.6,.8)[...,None]*lin(hexc('#D9CCFF'))*.75+e(-1.7,.5,.9)[...,None]*A*1.7
def scene(name,acc,items,cx,mw,mh,wind=1.):
    A=lin(hexc(acc)); V=lin(hexc('#8A3FE0'))
    # (the glow behind it is the style sheet's)
    col=np.zeros((H,W,3),f); al=np.zeros((H,W),f)
    top=dune(cx,mw,mh); T=np.broadcast_to(top,(H,W)); tot=np.zeros((H,W),f); dust=[]
    for im,m,kw in items:
        C=vib(im,m,acc,**kw)
        # the side away from the wind goes back to sand
        xs=np.where(m.max(0)>.5)[0]; xr=xs.max()/Z; n=.5*noise(1.1,9)+.3*noise(3.2,10)+.2*noise(9,11); D=ramp(X+.22*(Y-60),xr-20*wind,xr+7*wind)*wind; keep=np.clip((n*1.02-D*.86)/.07+.5,0,1); ys,xs2=np.where((m>.6)&(D>.12)&(Y<T-3)); dust.append((ys,xs2,C)); m2=m*keep
        sh=np.clip(blur(np.roll(m,int(2*Z),1),3)*.9,0,1)*(1-m2); col=col*(1-(sh*tot*.85)[...,None]); col=col*(1-m2[...,None])+C*m2[...,None]; al=al*(1-m2)+m2; tot=np.maximum(tot,m2)
    # the sand: fine grain, ripples, lit by what stands in it
    k=ramp(Y,T-.7,T+.9); dp=Y-T; rp=np.sin((dp*1.15+3*noise(30,21)*6+X*.05)*1.25)*np.exp(-dp/26); gr=np.random.default_rng(5).random((H,W)).astype(f); gr=.55*gr+.45*cv2.resize(gr[::2,::2],(W,H))
    lit=np.exp(-((X-cx)/46)**2)*np.exp(-np.clip(dp,0,99)/13); edge=np.exp(-(np.clip(dp,0,99)/1.5)**1.2); S=lin(hexc('#0B0811'))+lin(hexc('#4C3C6E'))*((.10+.12*rp.clip(0,1)+.30*edge)*(.4+1.2*gr))[...,None]+(A*.55+V*.5)*(lit*(.2+.8*gr)*.5)[...,None]+lin(hexc('#EDE6FF'))*((edge*np.exp(-((X-cx)/60)**2)*gr**3)*1.3)[...,None]
    sp=(np.random.default_rng(6).random((H,W))>.9985).astype(f); S=S+(cv2.GaussianBlur(sp,(0,0),.8)*5*(.35+lit)*np.exp(-dp.clip(0,99)/24))[...,None]*(A*.4+.6*np.array([.75,.62,1.],f))
    ct=blur(tot*(np.abs(dp)<7),2.4); S=S*(1-.75*np.clip(ct*1.6,0,1)*np.exp(-np.clip(dp,0,99)/3.2))[...,None]
    ks=k*(1-ramp(dp,2,34))**1.3; col=col*(1-k[...,None])+S*ks[...,None]; al=al*(1-k)+ks
    # and what the wind has already taken
    big=np.zeros((H,W,3),f); ba=np.zeros((H,W),f)
    for ys,xs2,C in dust:
        if not len(ys): continue
        q=R.integers(0,len(ys),int(4200*wind)); t=R.exponential(.85,len(q)); px=xs2[q]+t*13*Z+R.normal(0,1.2*Z,len(q)); py=ys[q]-t*4.6*Z+np.sin(t*2.2+ys[q]/50)*3*Z+R.normal(0,1.2*Z,len(q)); s=np.clip(R.exponential(.3,len(q))+.22,.2,1.3)*Z*.4*np.exp(-t*.12); br=np.exp(-t*.6)
        for r0 in (.5,.8,1.2):   # grains, round and soft, in three sizes
            o=(s<=r0*Z*.5)&(s>(r0-.35)*Z*.5 if r0>.5 else True)&(px>3)&(px<W-4)&(py>3)&(py<H-4); a=np.zeros((H,W,4),f); I=np.where(o)[0]; c=C[ys[q[I]],xs2[q[I]]]*.75+(A*.3+np.array([.30,.22,.5],f)*.45); iy,ix=py[I].astype(int),px[I].astype(int)
            np.add.at(a,(iy,ix),np.concatenate([c*br[I,None],br[I,None]],1).astype(f)); sg=r0*Z*.42; a=cv2.GaussianBlur(a,(0,0),sg)*(2*np.pi*sg*sg)*.75; t2=np.clip(a[...,3],0,1); big=big*(1-t2[...,None])+a[...,:3]*(t2/np.maximum(a[...,3],1e-4))[...,None]; ba=np.maximum(ba,t2)
    col=col*(1-ba[...,None])+big; al=al*(1-ba)+ba
    out=np.dstack([srgb(np.clip(col/np.maximum(al,.02)[...,None],0,1)),np.clip(al,0,1)]); p=f'{H0}/art/photos/a-{name}.avif'; Image.fromarray((out*255+.5).astype(np.uint8),'RGBA').save(p,quality=56,speed=3); print(name,os.path.getsize(p)//1024,'KB'); return out
def path(k,pts,px,py,s,w,h,rot,t=.55):
    """a line drawn on the piece itself, in its photo's own pixels"""
    k0=1/s; a=np.deg2rad(rot); c,d=np.cos(a)*k0,np.sin(a)*k0; q=[((c*(u-px)-d*(v-py)+w)*Z*16,(d*(u-px)+c*(v-py)+h)*Z*16) for u,v in pts]; g=np.zeros((H,W),np.uint8); cv2.polylines(g,[np.array(q,np.int32)],False,255,max(1,int(t*2*Z)),cv2.LINE_AA,4); return g.astype(f)/255
def rep():
    K=(1720,3150,24.5,92,129,-2); D=5.565; im,m=piece('d',*K); q=lambda L: [(a*D,b*D) for a,b in L]
    rim=path('d',q([(126,160),(150,171),(200,176),(260,176),(320,170),(380,162),(440,150),(493,136)]),*K); rim2=path('d',q([(128,168),(150,181),(200,187),(260,187),(320,181),(380,173),(440,161),(494,147)]),*K,t=.3); vee=path('d',q([(166,425),(190,447),(224,428),(262,404),(296,424),(335,437),(372,443),(405,447),(436,418),(478,372)]),*K); v2=path('d',q([(150,392),(190,427),(224,408),(262,384),(296,404),(335,417),(372,423),(403,427),(434,398),(484,346)]),*K,t=.3)
    L=cv2.GaussianBlur(P.lum(im),(0,0),sigmaX=.32*Z,sigmaY=5*Z); c=cv2.morphologyEx(L,cv2.MORPH_BLACKHAT,np.ones((3,int(4.4*Z)|1))); c=np.clip((c/np.percentile(c[m>.6],96)-.4)/.5,0,1)*ramp(Y,50,58)*(1-ramp(Y,94,102))
    return scene('rep','#2FD6C3',[(im,m,dict(line=np.clip(rim+rim2*.7+vee+v2*.7+c*.16,0,1),g=.95,hot=1.))],92,34,5)
def cp():
    im,m=piece('s',1100,3285,24.5,86,134,7); L=blur(P.lum(im),.5); r=im[...,0]-im[...,2]; q=blur(r,.5); a=ramp(q,.06,.16); e=np.hypot(cv2.Sobel(a,cv2.CV_32F,1,0,ksize=3),cv2.Sobel(a,cv2.CV_32F,0,1,ksize=3)); return scene('cp','#A24BFF',[(im,m,dict(line=np.clip(e*1.1-.12,0,1),g=.85,hot=1.05))],94,30,6)
def raft(): a=piece('n',1186,267,20.5,148,20,10); b=piece('k',2050,1400,18.4,97,77,-6); return scene('raft','#FF5B3D',[(a[0],a[1],dict(g=1.,wide=1.2,cut=.7,hot=.8)),(b[0],b[1],dict(g=1.,wide=1.1,cut=.6,hot=.9))],104,40,6,wind=.8)
def coll(): im,m=piece('m',1450,3090,22.8,94,131,-3); return scene('coll','#FFB13B',[(im,m,dict(g=.95,wide=1.6,cut=.62,hot=.9))],94,32,8)
if __name__=='__main__':
    for n in sys.argv[1:] or ['rep','cp','raft','coll']: globals()[n]()
