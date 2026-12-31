import sys,json; sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/py'); import cv2,numpy as np
S='/tmp/claude-0/s/012384828940/scratchpad/door/'; src,out=sys.argv[1:3]; a=cv2.imread(src+'/lot.webp').astype(np.float32); d=np.load(src+'/lot.npy'); V=json.load(open('/home/user/mcu-tracker/mockup-data/wanda/west/view.json'))['view']; N=a.shape[0]; C,F,R,U=[np.array(V[k]) for k in ('eye','fwd','right','up')]
g=(np.arange(N)+.5)/N*2-1; X,Y=np.meshgrid(g,g); D=F+R*(X[...,None]*V['tan'])-U*(Y[...,None]*V['tan']); D/=np.linalg.norm(D,axis=2,keepdims=True); P=C+D*d[...,None]
m=((np.abs(P[...,2])<.03)&(P[...,1]<-10.6)&(P[...,1]>-19)).astype(np.float32); print(m.mean()); m=cv2.erode(m,np.ones((5,5),np.uint8)); m=cv2.GaussianBlur(m,(0,0),1.5)[...,None]
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)); c=cv2.GaussianBlur(np.dstack([cv2.morphologyEx(a[...,i],cv2.MORPH_CLOSE,k) for i in range(3)]),(0,0),6); r=np.random.default_rng(1).normal(0,2.2,(N,N,1)); c=c*.985+r
cv2.imwrite(out,np.clip(a*(1-m)+c*m,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
