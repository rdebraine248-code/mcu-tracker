import os, sys; sys.path.insert(0, os.environ.get('PYDIR', ''))   # PYDIR: the folder opencv and numpy were installed to
import cv2,numpy as np
O,D,C=sys.argv[1],sys.argv[2],int(sys.argv[3]); T=[]
for k in sys.argv[4:]: im=cv2.resize(cv2.imread(k if '/' in k else f'{D}/{k}.png'),(980,375),interpolation=cv2.INTER_AREA); cv2.putText(im,k.split('/')[-1],(12,30),0,.8,(0,255,255),2); T.append(im)
while len(T)%C: T.append(T[0]*0)
cv2.imwrite(O,np.vstack([np.hstack(T[i:i+C]) for i in range(0,len(T),C)]))
