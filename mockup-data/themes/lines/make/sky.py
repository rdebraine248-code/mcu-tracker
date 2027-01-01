# the Ancestral Plane's sky, as a length that joins onto itself: curtains of light one under another, soft, and dark between them. python3 sky.py OUT.webp
import sys,numpy as np; from PIL import Image
W,H=300,1700; R=np.random.default_rng(12)
def noise(x,n,seed):   # smooth noise round a loop of n
    g=np.random.default_rng(seed).random(n); i=np.floor(x).astype(int); f=x-i; f=f*f*(3-2*f); return g[i%n]*(1-f)+g[(i+1)%n]*f
x=np.linspace(0,1,W)[None,:]; y=(np.arange(H)/H)[:,None]; c=np.zeros((H,W,3))+np.array([15,10,27.])
wash=.5+.5*np.sin(2*np.pi*(y*3+.1)+2.2*np.sin(2*np.pi*x*.5)); c+=wash[...,None]*np.array([9,4,16.])
C=[(.06,(118,58,214)),(.17,(40,92,140)),(.27,(132,54,196)),(.385,(104,56,214)),(.49,(38,90,138)),(.60,(128,52,200)),(.71,(98,60,216)),(.815,(44,84,146)),(.92,(132,54,190))]
for j,(b,col) in enumerate(C):
    X=x*(1.5+.5*(j%3)); base=b+.035*(noise(X*2.1+j*3.7,64,j)-.5)*2+.018*(noise(X*5+j,64,j+40)-.5)*2; d=((base-y+.5)%1)-.5   # how far up from its hem
    ray=.25+.75*noise(x*(15+j%4*4)+6*d+j*9,128,j+80)**1.5+.25*noise(x*46+j*5,256,j+120); e=1/(1+np.exp(-d/.0075))*np.exp(-np.maximum(d,0)/(.036+.012*(j%3)))*ray*(.35+.9*noise(X*1.4+j*2.3,64,j+160)); c+=e[...,None]*np.array(col)*.62
c+= (R.random((H,W,1))-.5)*3
Image.fromarray(np.clip(c,0,255).astype(np.uint8)).save(sys.argv[1],quality=70); 
