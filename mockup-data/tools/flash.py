# how much of the screen flashes more than three times in any second (the limit the owner keeps), from a recording: python3 -I tools/flash.py TAG
import sys,glob
from PIL import Image
import numpy as np
from concurrent.futures import ThreadPoolExecutor
def lum(f):
    a=np.asarray(Image.open(f).convert('RGB').resize((39,84),Image.BOX),float)/255; l=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); return l@np.array([.2126,.7152,.0722]), l
fs=sorted(glob.glob(f'/home/user/mcu-tracker/mockup-data/out/rec/{sys.argv[1]}/*.jpg'))
with ThreadPoolExecutor(4) as ex: L=list(ex.map(lum,fs))
Y=np.array([a for a,_ in L]); R=np.array([np.maximum(0,(l[...,0]-l[...,1]-l[...,2]))*320 for _,l in L])
# per cell: count opposing swings (>=10% luminance with darker <.8, or red swing >20), then the worst share of the screen in any second
def swings(S,th,dark=None):
    n,h,w=S.shape; ref=S[0].copy(); d=np.zeros((h,w)); ev=np.zeros((n,h,w),bool)
    for i in range(1,n):
        x=S[i]; up=(x-ref>=th)&(d<=0); dn=(ref-x>=th)&(d>=0)
        ev[i]=up|dn; d=np.where(up,1,np.where(dn,-1,d)); ref=np.where(up|dn,x,np.where(d>0,np.maximum(ref,x),np.where(d<0,np.minimum(ref,x),ref)))
    return ev
for nm,S,th in(('light',Y,.1),('red',R,20)):
    ev=swings(S,th).astype(int); best=(0,0)
    for i in range(0,max(1,len(S)-25)):
        c=ev[i:i+25].sum(0); share=(c>6).mean(); best=max(best,(share,i))
    print(nm,'worst share of screen over 3 flashes in one second: %.1f%% at frame %d'%(best[0]*100,best[1]),'| most swings any cell:',max(ev[i:i+25].sum(0).max() for i in range(len(S)-25)))
m=Y.mean((1,2)); print(' '.join('%d:%.2f'%(i+1,m[i]) for i in range(135,min(185,len(m)))))

import os
if os.environ.get('MAP'):
    i=int(os.environ['MAP']); ev=swings(Y,.1); c=ev[i:i+25].sum(0); print('\n'.join(''.join('%x'%min(15,x) if x else '.' for x in r) for r in c[::3])); print([round(x,3) for x in Y[i:i+25,30,20]]); print([round(x,3) for x in Y[i:i+25,60,20]])
