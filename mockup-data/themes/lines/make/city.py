import math,numpy as np,cv2,sys
# Manhattan seen from the carriers: real footprints and roof heights, lit low from the west, read as heat (black, red)
B=np.load('b.npy',allow_pickle=True); L=np.load('l.npy',allow_pickle=True)[:-1]
# the strip: 412 x 3600 page px at SC px each; m metres a page px. The page goes downtown as it scrolls
SC=float(sys.argv[1]) if len(sys.argv)>1 else 1.5; W,H=440,3600; M=2.44; Y0=900.; X0=0.   # m per px; top's y; centre's x
w,h=int(W*SC),int(H*SC); k=SC/M
# the island leans: follow its middle, so it's always under you
import json
big0=max((q[0] for q in L),key=lambda z:(z[:,1].max()-z[:,1].min())*(np.abs(z[:,0]).mean()<2500)); yy=np.linspace(-8300,1400,60); cc=[]
for y in yy:
    a=big0; b=np.roll(a,-1,0); m=(a[:,1]-y)*(b[:,1]-y)<0; xs=a[m,0]+(y-a[m,1])/(b[m,1]-a[m,1]+1e-9)*(b[m,0]-a[m,0]); cc.append((xs.min()+xs.max())/2 if len(xs)>1 else np.nan)
cc=np.array(cc); ok=~np.isnan(cc); print(np.round(cc[::6])); cc=np.interp(yy,yy[ok],cc[ok]); ker=np.ones(13)/13; cc=np.convolve(np.pad(cc,6,'edge'),ker,'valid')
def centre(y): return np.interp(y,yy,cc)
def P(p): x=(p[:,0]-centre(p[:,1])-X0)*k+w/2; y=(Y0-p[:,1])*k; return np.stack([x,y],1)
big=lambda p: np.round(P(p)*16).astype(np.int32)
land=np.zeros((h,w),np.uint8)
for q in L:
    for i,z in enumerate(q):
        t=np.linspace(0,1,2); cv2.fillPoly(land,[big(z)],255 if i==0 else 0,cv2.LINE_AA,4)
hm=np.zeros((h,w),np.float32); ids=np.zeros((h,w),np.float32); rng=np.random.default_rng(3)
o=sorted(range(len(B)),key=lambda i:B[i][0]); n=0
for i in o:
    z,b=B[i]; p=P(b)
    if p[:,1].max()<-10 or p[:,1].min()>h+10 or p[:,0].max()<-10 or p[:,0].min()>w+10: continue
    n+=1; cv2.fillPoly(hm,[np.round(p*16).astype(np.int32)],float(max(3,z)),cv2.LINE_8,4); cv2.fillPoly(ids,[np.round(p*16).astype(np.int32)],float(rng.random()),cv2.LINE_8,4)
print(n,hm.max())
# sun from the left, low: march shadows
sh=np.zeros_like(hm); dx,dy=-1,-.45; L0=math.hypot(dx,dy); dx/=L0; dy/=L0; slope=1.15
for s in range(1,90):
    d=s*1.0; T=np.float32([[1,0,-dx*d],[0,1,-dy*d]]); q=cv2.warpAffine(hm,T,(w,h)); sh=np.maximum(sh,q-d/k*slope)
lit=np.clip((hm-sh)/6+.5,0,1)
g=cv2.Sobel(hm,cv2.CV_32F,1,0,ksize=3)*-dx+cv2.Sobel(hm,cv2.CV_32F,0,1,ksize=3)*-dy; edge=np.clip(-g/60,-.5,1)
roof=.20+.30*ids+.28*np.clip(hm/180,0,1); v=np.where(hm>0,roof,.085)*(.28+.72*lit); v+=np.clip(edge,0,1)*.38*(hm>0)*lit
ln=land.astype(np.float32)/255; noise=cv2.GaussianBlur(rng.random((h,w)).astype(np.float32),(0,0),1.2); water=.012+.02*(cv2.GaussianBlur(rng.random((h//6+1,w//2+1)).astype(np.float32),(0,0),2)).mean()
v=v*ln+water*(1-ln); shore=cv2.Canny(land,50,150).astype(np.float32)/255; v+=cv2.GaussianBlur(shore,(0,0),.7)*.5
v=np.clip(v,0,1); cv2.imwrite('city.png',(v*255).astype(np.uint8)); cv2.imwrite('land.png',cv2.resize(land,(W//4,H//4),interpolation=cv2.INTER_AREA)); print(w,h,v.mean())
# who it's after: the tallest roofs, spread out, mostly on the side the ship's on
T=[]; c=[(z,P(b).mean(0)/SC) for z,b in B if z>24]; c=[(z,p) for z,p in c if 14<p[0]<426 and 90<p[1]<3590]; c.sort(key=lambda q:-q[0]*(1.5 if q[1][0]<200 else 1)+rng.random()*60)
for z,p in c:
    if len(T)<190 and all(abs(p[0]-q[0])+abs(p[1]-q[1])>44 for q in T): T.append((int(p[0]),int(p[1])))
T.sort(key=lambda q:q[1]); print(len(T)); json.dump([v for q in T for v in q],open('targets.json','w'),separators=(',',':'))
