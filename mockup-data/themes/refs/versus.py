import os, sys; sys.path.insert(0, os.environ.get('PYDIR', ''))   # PYDIR: the folder opencv and numpy were installed to
import cv2,numpy as np
o,*R=sys.argv[1:]; W=640; rows=[]
def fit(p,w,h):
    i=cv2.imread(p); k=min(w/i.shape[1],h/i.shape[0]); i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); b=np.zeros((h,w,3),np.uint8); b[:i.shape[0],:i.shape[1]]=i; return b
for r in R:
    c=[fit(p,W,300) for p in r.split(',')]; c+=[c[0]*0]*(3-len(c)); cv2.putText(c[0],r.split(',')[0].split('/')[-1],(8,292),0,.6,(0,255,255),2); rows.append(np.hstack(c))
cv2.imwrite(o,np.vstack(rows))
