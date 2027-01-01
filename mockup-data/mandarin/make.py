# The Mandarin egg's one picture, in its two lights, from a picture the owner supplies (none is kept here: a still from the film isn't ours to put in the app).
# Nothing in it is moved, drawn or retouched: only its light and colour change, so the cut from one to the other can't shift by a pixel.
#   tape.webp   a blown-out tape with hardly any colour and black behind him, at a tape's few lines
#   light.webp  the same picture by daylight: white balance put right, the shadows opened
# python3 make.py PICTURE.jpg [OUTDIR]      needs numpy, opencv, pillow (PYDIR: where they were installed to). The masks (face, wall) are placed by hand: set them for the picture
import os,sys; sys.path.insert(0,os.environ.get('PYDIR',''))
import numpy as np,cv2
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); src=sys.argv[1]; OUT=sys.argv[2] if len(sys.argv)>2 else H
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); Y=lambda a:(a@np.array([.299,.587,.114],np.float32))[...,None]; blur=lambda a,s,t=None:cv2.GaussianBlur(a,(0,0),sigmaX=s,sigmaY=t or s).reshape(a.shape)
a=cv2.imread(src).astype(np.float32)[:,:,::-1]/255; h0,w0=a.shape[:2]
a=a[:, int(.055*w0):int(.895*w0)]; k=1280/a.shape[0]; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); yy=yy[...,None]/h; xx=xx[...,None]/w
lin=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).astype(np.float32); srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,1e-6,None)**(1/2.4)-.055)
# ---- by daylight
u=(np.clip(a,0,1)*255).astype(np.uint8)[:,:,::-1].copy(); g=cv2.fastNlMeansDenoisingColored(u,None,2,9,5,15)[:,:,::-1].astype(np.float32)/255; l=np.where(g<=.04045,g/12.92,((g+.055)/1.055)**2.4).astype(np.float32)
bx=lambda q,r:cv2.boxFilter(q,-1,(r,r),borderType=cv2.BORDER_REFLECT).reshape(q.shape)
def guided(L,r,e): m=bx(L,r); v=bx(L*L,r)-m*m; A=v/(v+e); return bx(A,r)*L+bx(m-A*m,r)                      # the light as it falls, without the detail
L=np.log2(Y(l)+.002); base=guided(L,91,.30); nb=-1.95+(base+2.9)*.50; x=l*2**(nb+(L-base)*1.0)/(Y(l)+.002)      # evened out as a window does it, every detail kept
x=x*np.array([1.06,1.0,1.17],np.float32); x=x*(1.14-.26*xx)*(1.04-.16*yy)                                    # white is white, and the window is on the left
x=np.clip(x,0,None)*1.36; x=x*(1+x/5)/(1+x*.55)*1.22; y=srgb(x).astype(np.float32); q=Y(y); y=q+(y-q)*.90; y=np.clip(y,0,1); y=y+(ss(0,1,y)-y)*.55; y=np.clip((y-.035)*1.045,0,1); q=Y(y); y=np.clip(y+(q-blur(q,1.1))*.55,0,1)
Image.fromarray((y*255+.5).astype(np.uint8)).save(OUT+'/light.webp',quality=74,method=6)
# ---- on tape
him=np.exp(-(((xx-.476)/.29)**2+((yy-.36)/.46)**2)**1.5); warm=(lin[...,:1]-lin[...,2:])/(Y(lin)+.004); wall=1-ss(.02,.30,guided(blur(warm,2.5),31,.004)); him=him*(1-.80*wall); face=np.exp(-(((xx-.502)/.085)**2+((yy-.25)/.17)**2)**1.3)   # one hard lamp on him, and nothing on the wall but what it spills
z=lin*2**((.62-1)*(base+2.5)*(.55+.45*face))*(.07+.93*him)*(3.9+1.5*face); z=z/(1+.34*z)*1.12                          # his face held, so both its sides still read once the grain is over them
t=srgb(np.clip(z,0,4)).astype(np.float32); q=Y(t); t=q+(t-q)*.46; q=np.clip(q,0,1.6); c=ss(.16,1.10,q)*1.06; t=t*(c/(q+.02)); t=t*np.array([1.03,.985,.99])
W,N=int(w*.5),int(h*.5); t=cv2.resize(np.clip(t,0,1.4).astype(np.float32),(W,N),interpolation=cv2.INTER_AREA)
t=t+blur(np.clip(t-.74,0,None),11)*.5                                                                           # the highlights spill
q=Y(t); C=t-q; q=blur(q,1.05,.5); edge=q-blur(q,2.8,.8); q=q+edge*1.0; C=np.roll(blur(C,6.5,1.4),4,1); t=q+C*1.15      # brightness soft sideways with a ghost at each edge, colour smeared and late: VHS
t=t+np.array([.030,.026,.036]); Image.fromarray((np.clip(t,0,1)*255+.5).astype(np.uint8)).save(OUT+'/tape.webp',quality=82,method=6)
for f in ('light','tape'): i=Image.open(f'{OUT}/{f}.webp'); print(f,i.size,os.path.getsize(f'{OUT}/{f}.webp'))
