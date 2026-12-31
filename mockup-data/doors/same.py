import sys,glob; S=sys.argv[-1]; import cv2,numpy as np
for a in sorted(glob.glob(S+'/door/sh/same_*_a.png')):
    A=cv2.imread(a).astype(int)
    for q in 'bc':
        B=cv2.imread(a[:-5]+q+'.png').astype(int); d=np.abs(A-B).max(2); m=d>10; ys,xs=np.where(m); print(a.split('same_')[1][:-6],q,'different %.3f%%'%(m.mean()*100),'worst',d.max(),(xs.min(),ys.min(),xs.max(),ys.max()) if len(xs) else '')
        if q=='b': cv2.imwrite(a[:-5]+'d.png',np.clip(d*3,0,255).astype(np.uint8))
