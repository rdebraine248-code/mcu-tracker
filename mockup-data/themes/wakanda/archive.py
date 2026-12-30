# The four archives' pictures: sandtable.js builds each as a real solid in black sand (a city after the fight, the Compound, the Raft at sea, a relic in the Collector's glass); here the wind takes its grains.
# 196 x 172 at three times the size, see-through round it.
#   node sandtable.js DIR && python3 archive.py DIR [rep cp raft coll] -> art/photos/a-NAME.avif
import os,sys,cv2,numpy as np
from PIL import Image
f=np.float32; Z=3; W,H=196*Z,172*Z; H0=os.path.dirname(os.path.abspath(__file__)); y,x=np.mgrid[0:H,0:W].astype(f); X,Y=x/Z,y/Z
AC=dict(rep=(.05,.66,.54),cp=(.42,.12,1.),raft=(1.,.17,.07),coll=(1.,.42,.06))
# where the wind catches each: how far right it starts to go, over how much, how high, how many grains
WIND=dict(rep=(118,62,(20,112),2600),cp=(150,40,(40,96),1500),raft=(132,46,(34,84),1700),coll=(150,42,(58,120),1500))
def noise(s,seed): r=np.random.default_rng(seed); a=r.random((int(H/Z/s)+3,int(W/Z/s)+3)).astype(f); return cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC)
srgb=lambda c: np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-6,None)**(1/2.4)-.055)
def one(d,n):
    im=np.asarray(Image.open(f'{d}/{n}.png').convert('RGBA')).astype(f)/255; a=im[...,3]; c=im[...,:3]**2*a[...,None]; c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA); a=cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA); A=np.array(AC[n],f); R=np.random.default_rng(7)
    x0,xw,(y0,y1),cnt=WIND[n]; band=np.clip((Y-y0)/6,0,1)*np.clip((y1-Y)/10,0,1); D=np.clip((X-x0)/xw,0,1)*band; nz=.5*noise(1.,9)+.3*noise(3.,10)+.2*noise(8,11); keep=np.clip((nz*1.05-D*.62)/.08+.5,0,1); L=c.max(-1)
    e=np.minimum(X,196-X)/24; e=np.clip(e+.35*(noise(1.,21)-.5),0,1); e=e*e*(3-2*e); hi=np.clip((.62*172-Y)/20,0,1); e=np.maximum(e,hi*np.clip(np.minimum(X,196-X)/3,0,1)); c=c*e[...,None]; a=a*e; ys,xs=np.where((a>.8)&(D>.10)&(L>.02)); src=c/np.maximum(a,.02)[...,None]; c=c*keep[...,None]; a=a*keep
    q=R.integers(0,len(ys),cnt); t=R.exponential(.62,cnt); px=xs[q]+t*12*Z+R.normal(0,1.*Z,cnt); py=ys[q]-t*4.4*Z+np.sin(t*2.4+ys[q]/46)*2.6*Z+R.normal(0,1.*Z,cnt); br=np.exp(-t*.55)*np.clip((W-6-px)/(16*Z),0,1); size=R.exponential(.3,cnt)+.25
    for r0,lo,hi in ((.42,0,.5),(.62,.5,.9),(.95,.9,9)):   # grains in three sizes, each still lit as it was
        o=np.where((size>=lo)&(size<hi)&(px>3)&(px<W-4)&(py>3)&(py<H-4))[0]; g=np.zeros((H,W,4),f); k=src[ys[q[o]],xs[q[o]]]*1.1+A*.16+np.array([.05,.035,.09],f); np.add.at(g,(py[o].astype(int),px[o].astype(int)),np.concatenate([k*br[o,None],br[o,None]],1).astype(f)); sg=r0*Z*.45; g=cv2.GaussianBlur(g,(0,0),sg)*(2*np.pi*sg*sg)*.8; m=np.clip(g[...,3],0,1); c=c*(1-m[...,None])+g[...,:3]*(m/np.maximum(g[...,3],1e-4))[...,None]; a=a*(1-m)+m
    # a breath of its own light round what's lit
    lit=np.clip(c-.32,0,1); gl=cv2.GaussianBlur(lit,(0,0),2.2*Z)*.55+cv2.GaussianBlur(lit,(0,0),6*Z)*.45; c=c+gl; a=np.maximum(a,np.clip(gl.max(-1)*1.5,0,1))
    out=np.dstack([srgb(np.clip(c/np.maximum(a,.02)[...,None],0,1)),np.clip(a,0,1)]); p=f'{H0}/art/photos/a-{n}.avif'; Image.fromarray((out*255+.5).astype(np.uint8),'RGBA').save(p,quality=int(os.environ.get('Q','54')),speed=3); print(n,os.path.getsize(p)//1024,'KB'); return out
if __name__=='__main__':
    for n in sys.argv[2:] or ['rep','cp','raft','coll']: one(sys.argv[1],n)
