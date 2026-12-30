# The press: takes an old engraving or painting (all out of copyright, see CREDITS.md) and prints it as one of Mystic Arts' boxes:
# their drawing and shading, our colours, one light over the whole scene. 382 x 132 at three times the size
import os,sys; sys.path.insert(0,os.environ.get('PYX','/tmp/claude-0/s/012384828940/scratchpad/py'))
import cv2,numpy as np
Z=3; W,H=382*Z,132*Z; HERE=os.path.dirname(os.path.abspath(__file__)); SRC=os.environ.get('ART','/tmp/claude-0/s/012384828940/scratchpad/art/src')
f=np.float32
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],f)/255
def lin(c): return np.power(np.clip(c,0,1),2.2)
def srgb(c): return np.power(np.clip(c,0,1),1/2.2)
def load(n): return cv2.cvtColor(cv2.imread(f'{SRC}/{n}.jpg'),cv2.COLOR_BGR2RGB).astype(f)/255
def place(im,x,y,s,w=None,h=None,flip=False,rot=0,fill=None):
    """a picture on the plate: its point (x,y) lands at the plate's (w,h), s picture pixels to one plate pixel (of 382)"""
    k=Z/s; a=np.deg2rad(rot); c,d=np.cos(a)*k,np.sin(a)*k; m=-1 if flip else 1
    M=np.array([[c*m,-d,0],[d*m,c,0]],f); p=M[:,:2]@np.array([x,y],f); M[0,2]=w*Z-p[0]; M[1,2]=h*Z-p[1]
    if k<1: im=cv2.GaussianBlur(im,(0,0),max(.01,.36/k-.2))
    return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT if fill is not None else cv2.BORDER_REPLICATE,borderValue=fill if fill is not None else 0)
def flat(im,r=90,q=88):
    """the paper taken out of it: 1 where it was bare, less where there's ink or colour"""
    s=8; sm=cv2.resize(im,None,fx=1/s,fy=1/s,interpolation=cv2.INTER_AREA); k=max(3,int(r/s))|1
    bg=cv2.GaussianBlur(cv2.dilate(sm,np.ones((k,k))),(0,0),k*.6); return np.clip(im/np.maximum(cv2.resize(bg,(im.shape[1],im.shape[0])),.05),0,1)
def lum(im): return im@np.array([.299,.587,.114],f)
def grid(): y,x=np.mgrid[0:H,0:W].astype(f); return x/Z,y/Z
X,Y=grid()
def ramp(v,a,b): t=np.clip((v-a)/(b-a),0,1); return t*t*(3-2*t)
def disc(x,y,r,soft=.6): return 1-ramp(np.hypot(X-x,Y-y),r-soft,r+soft)
def glow(x,y,r,p=2,sx=1,sy=1): return np.clip(1-np.hypot((X-x)/sx,(Y-y)/sy)/r,0,1)**p
def mix(a,b,t): t=t[...,None] if np.ndim(t)==2 else t; return a*(1-t)+b*t
def grad(stops,v):
    """a colour for every value of v: [(0,'#..'),(1,'#..')]"""
    P=[p for p,_ in stops]; C=np.array([lin(hexc(c)) for _,c in stops]); return np.stack([np.interp(v,P,C[:,i]) for i in range(3)],-1).astype(f)
def poly(P,soft=.8,shut=True):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.array(P,f)*Z*16).astype(np.int32)],255,cv2.LINE_AA,4); m=m.astype(f)/255; return cv2.GaussianBlur(m,(0,0),soft*Z) if soft>0 else m
def blur(a,s): return cv2.GaussianBlur(a.astype(f),(0,0),s*Z)
def cut(im,rect,fg=(),bg=(),n=6):
    """what's inside rect cut from what's round it; fg/bg: strokes that are surely in or out, ((x,y,r)...) in the picture's own pixels"""
    x0,y0,x1,y1=rect; k=max(1,(x1-x0)/900); pad=int(20*k); a,b=max(0,y0-pad),max(0,x0-pad); sub=im[a:y1+pad,b:x1+pad]; sm=cv2.resize((np.clip(sub,0,1)*255).astype(np.uint8),None,fx=1/k,fy=1/k,interpolation=cv2.INTER_AREA)
    m=np.full(sm.shape[:2],cv2.GC_BGD,np.uint8); m[int((y0-a)/k):int((y1-a)/k),int((x0-b)/k):int((x1-b)/k)]=cv2.GC_PR_FGD
    for L,v in ((fg,cv2.GC_FGD),(bg,cv2.GC_BGD)):
        for s in L:
            P=[(int((x-b)/k),int((y-a)/k)) for x,y in s[:-1]]
            for p,q in zip(P,P[1:]or P): cv2.line(m,p,q,v,max(1,int(s[-1]*2/k)))
    cv2.grabCut(sm,m,None,np.zeros((1,65)),np.zeros((1,65)),n,cv2.GC_INIT_WITH_MASK); g=((m==1)|(m==3)).astype(np.uint8)
    N,L,S,_=cv2.connectedComponentsWithStats(g); g=(L==1+np.argmax(S[1:,4])).astype(f) if N>1 else g.astype(f)
    out=np.zeros(im.shape[:2],f); g=cv2.GaussianBlur(cv2.resize(g,(sub.shape[1],sub.shape[0]),interpolation=cv2.INTER_CUBIC),(0,0),k*1.0); out[a:a+g.shape[0],b:b+g.shape[1]]=np.clip(g*1.5-.25,0,1); return out
def dark(im,t=.4,rect=None,op=5,cl=9,r=2.):
    """a dark animal on light paper: the biggest dark thing in rect, whole"""
    l=cv2.GaussianBlur(lum(im),(0,0),r); g=(l<t).astype(np.uint8)
    if rect: k=np.zeros_like(g); k[rect[1]:rect[3],rect[0]:rect[2]]=1; g*=k
    g=cv2.morphologyEx(g,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(op,op))); N,L,T,_=cv2.connectedComponentsWithStats(g); g=(L==1+np.argmax(T[1:,4])).astype(np.uint8)
    g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(cl,cl))); C,_=cv2.findContours(g,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    return np.clip(cv2.GaussianBlur(g.astype(f),(0,0),r)*1.6-.3,0,1)
import json
def traced(n,k,shape,soft=1.2):
    """an outline drawn round something by hand (traced.json), as a mask on its own picture"""
    m=np.zeros(shape[:2],np.uint8); cv2.fillPoly(m,[np.round(np.array(json.load(open(f'{HERE}/traced.json'))[n][k],f)*16).astype(np.int32)],255,cv2.LINE_AA,4); return cv2.GaussianBlur(m.astype(f)/255,(0,0),soft)
def fig(n,k,K,soft=1.2): S=load(n); return place(S,**K),place(traced(n,k,S.shape,soft),fill=0,**K),S
def moon(x,y,r,rot=0):
    """the Moon itself, as John Russell engraved it from life in the 1790s"""
    S=load('b5tpt52w'); l=lum(place(S,1000,978,784/r,x,y,rot=rot)); return np.clip((l-.12)/.72,0,1),disc(x,y,r-.6,.5)
def snow(n,seed,lo=.3,hi=1.5,box=(0,0,382,132)):
    r=np.random.default_rng(seed); o=np.zeros((H,W),f)
    for _ in range(n): x,y=r.uniform(box[0],box[2]),r.uniform(box[1],box[3]); s=lo+(hi-lo)*r.random()**2.6; o=np.maximum(o,np.clip((s-np.hypot(X-x-(Y-y)*.25,(Y-y)*.8))/max(.35,s*.55)+.4,0,1)*min(1,.95/(.55+s*.42)))
    return o
def rim(m,dx,dy,w=1.6):
    """the edge of a shape that looks towards the light at (dx,dy)"""
    M=np.array([[1,0,-dx*w*Z],[0,1,-dy*w*Z]],f); return np.clip(m-cv2.warpAffine(blur(m,.35*w),M,(W,H),borderMode=cv2.BORDER_REPLICATE),0,1)*m
def round_(m,lx,ly,lz=.6,r=14,soft=1.2):
    """a flat shape given its body: how much of the light from (lx,ly,lz) falls on each part of it, 0..1"""
    u=(np.clip(m,0,1)>.5).astype(np.uint8); d=np.minimum(cv2.distanceTransform(u,cv2.DIST_L2,5)/Z,r)/r; h=np.sqrt(np.clip(1-(1-d)**2,0,1))*r; h=blur(h,soft); gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*Z; gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*Z
    n=np.sqrt(gx*gx+gy*gy+1); L=np.array([lx,ly,lz],f); L/=np.linalg.norm(L); return np.clip((-gx*-L[0]*-1+gy*-L[1]*-1*-1*-1+L[2])/n if False else (gx*-L[0]+gy*-L[1]+L[2])/n,0,1)
def grain(a=.05,seed=3): r=np.random.default_rng(seed); g=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(f),(0,0),.8)*1.6+cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(f),(0,0),7)*7; return (1+a*g)[...,None]
def stars(n,seed,box=(0,0,382,70),big=.9):
    r=np.random.default_rng(seed); o=np.zeros((H,W),f)
    for _ in range(n): x,y=r.uniform(box[0],box[2]),r.uniform(box[1],box[3]); s=r.uniform(.25,big)*r.uniform(.4,1); o+=np.exp(-((X-x)**2+(Y-y)**2)/(2*(s*.55)**2))*r.uniform(.5,1)
    return np.clip(o,0,1)
def words(im,gr,to=205,full=120,a=.86):
    """the side the title's on goes down into the box's own ground"""
    return mix(im,np.broadcast_to(lin(hexc(gr)),im.shape),(1-ramp(X,full,to))*a)
def out(im,name,q=80,d=None):
    im=np.clip(srgb(im),0,1); d=d or f'{HERE}/out'; os.makedirs(d,exist_ok=True); p=f'{d}/{name}.webp'; A8=cv2.cvtColor((im*255+.5).astype(np.uint8),cv2.COLOR_RGB2BGR); cv2.imwrite(p,A8,[cv2.IMWRITE_WEBP_QUALITY,q]); cv2.imwrite(p[:-5]+'.png',A8); print(name,os.path.getsize(p)); return p
# ---- what most of the scenes share
def nrm(l,lo=2,hi=98): a,b=np.percentile(l,(lo,hi)); return np.clip((l-a)/max(1e-3,b-a),0,1)
def scene(n,x,y,s,w,h,flip=False,rot=0,lo=2,hi=98,x0=130):
    """an old picture on the plate and how light it is, 0..1, measured where it shows"""
    P=place(load(n),x,y,s,w,h,flip=flip,rot=rot); l=lum(P); a,b=np.percentile(l[:,x0*Z:],(lo,hi)); return P,np.clip((l-a)/max(1e-3,b-a),0,1)
def add(im,m,h,a=1.): return im+(m*a)[...,None]*lin(hexc(h))
def mul(im,m): return im*m[...,None]
def seg(P,w=1.,soft=0): m=np.zeros((H,W),np.uint8); Q=[(int(round(x*Z*16)),int(round(y*Z*16))) for x,y in P]; [cv2.line(m,a,b,255,max(1,int(round(w*Z))),cv2.LINE_AA,4) for a,b in zip(Q,Q[1:])]; m=m.astype(f)/255; return blur(m,soft) if soft else m
def ring(x,y,r,w=.8,sy=1.,rot=0,soft=.35):
    a=np.deg2rad(rot); u=(X-x)*np.cos(a)+(Y-y)*np.sin(a); v=(-(X-x)*np.sin(a)+(Y-y)*np.cos(a))/sy; d=np.abs(np.hypot(u,v)-r); return 1-ramp(d,w/2-soft*.5,w/2+soft)
def bolt(x0,y0,x1,y1,seed=1,rough=.12,w=1.1,forks=5):
    """lightning: how white it is and how far its light goes"""
    r=np.random.default_rng(seed); m=np.zeros((H,W),f)
    def go(a,b,w,dep):
        P=[np.array(a,f),np.array(b,f)]; k=rough
        for _ in range(6):
            Q=[P[0]]
            for p,q in zip(P,P[1:]): d=q-p; n=np.array([-d[1],d[0]]); Q+=[p+d*r.uniform(.35,.65)+n*np.clip(r.normal(0,k),-.3,.3),q]
            P=Q; k*=1.12
        for i,(p,q) in enumerate(zip(P,P[1:])): cv2.line(m,tuple(int(v*Z*16) for v in p),tuple(int(v*Z*16) for v in q),float(min(1,.35+w)),max(1,int(round(w*Z*(1-.55*i/len(P))))),cv2.LINE_AA,4)
        if dep>0:
            for _ in range(forks if dep==2 else 2): i=r.integers(6,len(P)-10); p=P[i]; d=np.array(b,f)-np.array(a,f); L=np.hypot(*d)*r.uniform(.14,.42)*(1 if dep==2 else .6); t=np.arctan2(d[1],d[0])+r.choice([-1,1])*r.uniform(.3,.8); go(p,p+L*np.array([np.cos(t),np.sin(t)]),w*.4,dep-1)
    go((x0,y0),(x1,y1),w,2); return np.clip(m,0,1),blur(m,1.6)*2.+blur(m,6)*2.4
def solid(m,area=60000,k=9):
    """the shape with its holes filled, but not the real gaps"""
    b=cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((k,k))); cs,hi=cv2.findContours(b,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); [cv2.drawContours(b,cs,i,1,-1) for i,c in enumerate(cs) if hi[0][i][3]>=0 and cv2.contourArea(c)<area]; return np.maximum(m,cv2.GaussianBlur(b.astype(f),(0,0),2))
def fin(im,n,gr,to=215,full=140,a=1.,g=.03,q=80,st=0): 
    im=words(im,gr,to,full,a)
    if st: im=im+(stars(st,abs(hash(n))%97 if False else sum(map(ord,n))%97,(0,0,full+30,132),.7)*(1-ramp(X,full,full+40))*.35)[...,None]
    return out(im*grain(g),n,q)
def cutout(n,rect,fg=(),bg=(),it=5):
    """a thing cut from what's behind it, kept so it's only worked out once"""
    p=f'{SRC}/cut-{n}.png'; S=load(n)
    if not os.path.exists(p): cv2.imwrite(p,(cut(S,rect,fg,bg,it)*255).astype(np.uint8))
    return S,cv2.imread(p,0).astype(f)/255
def put(S,M,**K): return place(S,**K),np.clip(place(M,fill=0,**K),0,1)
def run(G):
    import multiprocessing as mp; N=[k for k in (sys.argv[1:] or G) if k in G]; P=[mp.Process(target=G[k]) for k in N]
    for i in range(0,len(P),4): [p.start() for p in P[i:i+4]]; [p.join() for p in P[i:i+4]]
