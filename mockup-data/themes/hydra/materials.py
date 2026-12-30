# HYDRA's materials, made here from numbers: red leather, the bunker's blackened steel, file paper. Each one repeats without a seam. python3 -I materials.py -> art/*.webp
import numpy as np, os
from PIL import Image
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art'); R=np.random.default_rng(17); N=512
def smooth(sig,seed=None):   # soft noise that repeats, -1..1
    r=np.random.default_rng(seed) if seed is not None else R; f=np.fft.fftfreq(N)*N; X,Y=np.meshgrid(f,f); F=np.fft.fft2(r.standard_normal((N,N)))*np.exp(-(X*X+Y*Y)*(sig*np.pi/N)**2*2); a=np.fft.ifft2(F).real; a-=a.mean(); return a/np.abs(a).max()
def aniso(sx,sy):
    f=np.fft.fftfreq(N)*N; X,Y=np.meshgrid(f,f); F=np.fft.fft2(R.standard_normal((N,N)))*np.exp(-((X*sx)**2+(Y*sy)**2)*(np.pi/N)**2*2); a=np.fft.ifft2(F).real; a-=a.mean(); return a/a.std()
def cells(n):   # the two nearest of n points, wrapped
    P=R.random((n,2))*N; g=int(np.sqrt(n)); y,x=np.mgrid[0:N,0:N].astype(np.float32); d1=np.full((N,N),1e9,np.float32); d2=d1.copy()
    for px,py in P:
        dx=np.abs(x-px); dx=np.minimum(dx,N-dx); dy=np.abs(y-py); dy=np.minimum(dy,N-dy); d=dx*dx+dy*dy; m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); d1=np.where(m,d,d1)
    return np.sqrt(d1),np.sqrt(d2)
def light(h,k,ang=2.3):   # lit from the top left
    gx=np.roll(h,-1,1)-np.roll(h,1,1); gy=np.roll(h,-1,0)-np.roll(h,1,0); return (gx*np.cos(ang)-gy*np.sin(ang))*k
def save(n,rgb,q): Image.fromarray(np.clip(rgb,0,255).astype(np.uint8)).save(os.path.join(O,n+'.webp'),quality=q,method=6); print(n,os.path.getsize(os.path.join(O,n+'.webp')))
os.makedirs(O,exist_ok=True)
# leather: pebbled, creased, worn paler where hands have been
d1,d2=cells(2600); h=np.clip((d2-d1)/5.5,0,1)**.6*1.0+smooth(3,1)*.5+smooth(1.2,2)*.35; L=light(h,-.62)
wear=np.clip(smooth(46,3)*1.2+.05,0,1); base=np.array([112,19,15]); v=(1+L*.62+smooth(60,4)*.09)[...,None]; save('leather',base*v+wear[...,None]*np.array([26,8,5])+np.clip(L-.35,0,1)[...,None]*np.array([90,46,36]),58)
# steel: nearly black, brushed one way, a few old scratches
b=aniso(26,.7)*.5+aniso(9,.6)*.35; g=np.array([25,25,26.5])*(1+b*.085+smooth(70,5)*.12)[...,None]; sc=np.zeros((N,N))
for _ in range(26):
    x,y,a,l=R.random()*N,R.random()*N,R.normal(0,.5),R.random()*90+20
    for t in np.arange(0,l,.5): sc[int(y+t*np.sin(a))%N,int(x+t*np.cos(a))%N]=max(.25,1-abs(t/l-.5)*2)*R.random()
save('steel',g+sc[...,None]*np.array([20,19,19]),88)
# paper: grey file paper, its fibres, and where damp got to it
f=aniso(1.1,1.1); fib=np.zeros((N,N))
for _ in range(900):
    x,y,a,l=R.random()*N,R.random()*N,R.random()*6.28,R.random()*11+4; c=R.normal(0,.09)
    for t in np.arange(0,l,.7): a+=c; x+=np.cos(a)*.7; y+=np.sin(a)*.7; fib[int(y)%N,int(x)%N]+=.5
p=np.array([206,201,187])*(1+f*.012+smooth(5,7)*.02+smooth(80,8)*.045)[...,None]-np.clip(fib,0,1)[...,None]*np.array([15,16,17]); save('paper',p,62)
