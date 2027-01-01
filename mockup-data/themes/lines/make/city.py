# HYDRA's ground: Manhattan and its rivers from high up, every building on record (NYC Open Data, Building Footprints), so far off that a block is a thumbnail's width and the streets are threads. b.npy: [height, footprint in metres, turned so the avenues run up the page]; l.npy: the land
import sys,numpy as np,cv2
B=np.load('b.npy',allow_pickle=True); L=[z for z in np.load('l.npy',allow_pickle=True) if z is not None]
W,M,SC=440,8.6,2.; X0,X1,Y1=-1100.,-1100.+440*M,8500.; H=int((Y1+7700)/M); w,h=int(W*SC),int(H*SC); k=SC/M
big0=max((q[0] for q in L),key=lambda z:(z[:,1].max()-z[:,1].min())*(np.abs(z[:,0]).mean()<2500)); yy=np.linspace(-7800,8600,50); cc=[]
for y in yy:
    b=np.roll(big0,-1,0); m=(big0[:,1]-y)*(b[:,1]-y)<0; xs=big0[m,0]+(y-big0[m,1])/(b[m,1]-big0[m,1]+1e-9)*(b[m,0]-big0[m,0]); cc.append((xs.min()+xs.max())/2 if len(xs)>1 else np.nan)
cc=np.array(cc); ok=~np.isnan(cc); a,b0=np.polyfit(yy[ok],cc[ok],1); print('lean',a,b0,ok.sum())
P=lambda p: np.stack([(p[:,0]-(a*p[:,1]+b0))*k+w*.5,(Y1-p[:,1])*k],1)
fx=lambda p: np.round(P(p)*16).astype(np.int32)
land=np.zeros((h,w),np.uint8)
for q in L:
    for i,z in enumerate(q): cv2.fillPoly(land,[fx(z)],255 if i==0 else 0,cv2.LINE_AA,4)
# drawn at twice the size and brought down, so a house is a grey and not a speck
big=np.zeros((h*2,w*2),np.float32); rng=np.random.default_rng(3)
for z,p in sorted(B,key=lambda q:q[0]):
    q=P(p)
    if q[:,0].max()<0 or q[:,0].min()>w or q[:,1].max()<0 or q[:,1].min()>h: continue
    cv2.fillPoly(big,[np.round(q*2*16).astype(np.int32)],float(.42+.16*rng.random()+.42*min(1,max(0,z)/150)),cv2.LINE_AA,4)
v=cv2.resize(big,(w,h),interpolation=cv2.INTER_AREA); ln=land.astype(np.float32)/255
shore=cv2.GaussianBlur(cv2.Canny(land,50,150).astype(np.float32)/255,(0,0),.8); v=np.clip((.13+.87*v)*ln+.55*shore,0,1)
cv2.imwrite('far.png',(v*255).astype(np.uint8)); print(w,h,round(float(v.mean()),3))
lo,hi=np.array([6,3,4.]),np.array([122,20,18.]); im=lo+(hi-lo)*v[...,None]; cv2.imwrite('far.webp',im[...,::-1].astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,int(sys.argv[1]) if len(sys.argv)>1 else 46])
