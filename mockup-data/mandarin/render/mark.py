# the Ten Rings' mark on the color bars, taken off the film's own card (fg2/08): which ring goes over which, the swords and the writing as outlines
import sys,json; sys.path.insert(0,__import__('os').environ['WORK']+'/py')
import cv2,numpy as np
S=__import__('os').environ['WORK']+'/'; R=cv2.imread(S+'md/fg2/08.jpg')[:,500:1400].astype(np.float32); R=cv2.GaussianBlur(R,(0,0),sigmaX=.6,sigmaY=1.3)
edges=[0,150,356,563,769,900]; M=np.zeros(R.shape[:2],np.float32)
for a,b in zip(edges,edges[1:]):
    P=R[:,a:b].reshape(-1,3); bar=np.median(R[:30,a+8:b-8].reshape(-1,3) if not(a==356) else R[300:360,a+70:b-70].reshape(-1,3),axis=0); mk=np.array([26,20,26.]) if a<563 else np.array([33,30,34.]); d=bar-mk; M[:,a:b]=((bar-R[:,a:b])@d/(d@d))
for e in edges[1:-1]: M[:,e-3:e+4]=np.minimum(M[:,e-4],M[:,e+4])[:,None]*.5+np.maximum(M[:,e-4],M[:,e+4])[:,None]*.5*(np.minimum(M[:,e-4],M[:,e+4])[:,None]>.4)
C=[(461,99),(635,155),(743,303),(743,485),(635,633),(461,689),(287,633),(179,485),(179,303),(287,155)]; r=110
m=lambda x,y:float(M[int(round(y)),int(round(x))]) if 0<=y<800 and 0<=x<900 else 1.
over=[]
for i in range(10):
    j=(i+1)%10; (x0,y0),(x1,y1)=C[i],C[j]; dx,dy=x1-x0,y1-y0; D=np.hypot(dx,dy); h=np.sqrt(r*r-D*D/4); mx,my=(x0+x1)/2,(y0+y1)/2; row=[]
    for s in (1,-1):
        px,py=mx-s*dy/D*h,my+s*dx/D*h; g=[]
        for (cx,cy) in ((x0,y0),(x1,y1)):
            a=np.arctan2(py-cy,px-cx); ox,oy=((x1,y1) if (cx,cy)==(x0,y0) else (x0,y0)); v=[]
            for sg in (1,-1):
                ts=np.linspace(.02,.35,80); q=[(abs(np.hypot(cx+r*np.cos(a+sg*t)-ox,cy+r*np.sin(a+sg*t)-oy)-r),t) for t in ts]; v.append(min(m(cx+r*np.cos(a+sg*t),cy+r*np.sin(a+sg*t)) for d,t in q if 7<d<14))
            g.append(sum(v)/2)
        row.append((round(px),round(py),round(g[0],2),round(g[1],2))); over.append([i,s,1 if g[0]>g[1] else 0])
    print(i,j,row)
# what's inside the rings, and the swords
B=(cv2.resize(M,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)); B=cv2.GaussianBlur(B,(0,0),2.2); yy,xx=np.mgrid[0:3200,0:3600]/4.; keep=np.zeros(B.shape,bool); ring=np.zeros(B.shape,bool)
for cx,cy in C: d=np.hypot(xx-cx,yy-cy); keep|=d<100; ring|=np.abs(d-r)<11
keep|=(np.abs(xx-461)<132)&(yy>225)&(yy<530); B=((B>.5)&keep&~ring).astype(np.uint8)*255; n,l,st,_=cv2.connectedComponentsWithStats(B); 
for k in range(1,n):
    if st[k,4]<16*9: B[l==k]=0
cs,hi=cv2.findContours(B,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); out=[]
for c in cs:
    if cv2.contourArea(c)<16*14: continue
    a=cv2.approxPolyDP(c,2.0,True)[:,0]/2.; out.append([int(round(v)) for v in a.ravel()])
path=''.join('M'+' '.join(f'{a[i]-922} {a[i+1]-788}' for i in range(0,len(a),2)).replace(' -','-')+'z' for a in out); print(len(out),len(path)); json.dump(dict(over=over,path=path),open('mark.json','w'))
im=np.zeros((800,900),np.uint8)
for a in out: cv2.fillPoly(im,[np.array(a).reshape(-1,1,2)//2],255)
cv2.imwrite('c13.png',np.hstack([(np.clip(M,0,1)*255).astype(np.uint8),im]))
