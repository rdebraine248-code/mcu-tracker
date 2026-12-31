import os, sys; sys.path.insert(0, os.environ.get('PYDIR', ''))   # PYDIR: the folder opencv and numpy were installed to
import cv2,numpy as np,glob,os
o,c,*D=sys.argv[1:]; c=int(c); T=[]
for d in D:
    for f in sorted(glob.glob(f'ref/b/{d}/*')):
        i=cv2.imread(f)
        if i is None: continue
        h,w=i.shape[:2]; k=min(420/w,260/h); i=cv2.resize(i,(int(w*k),int(h*k)),interpolation=cv2.INTER_AREA); b=np.zeros((264,424,3),np.uint8); b[:i.shape[0],:i.shape[1]]=i; cv2.putText(b,d+' '+os.path.basename(f)[:2],(6,254),0,.6,(0,255,255),2); T.append(b)
T+=[T[0]*0]*(-len(T)%c); cv2.imwrite(o,np.vstack([np.hstack(T[i:i+c]) for i in range(0,len(T),c)]))
