# the nine Infinity Stones objects, traced from the films' own pictures into flat colour shapes. python3 objects.py [key ...] -> objects.json {id:{w,h,s:[[colour,path],...]}}
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H+'../emblems/ideas/kit')
import cv2,numpy as np,potrace
O='/tmp/claude-0/s/748672197122/scratchpad/e3/ob/'; cv2.setRNGSeed(4)
def rd(k,crop=None):
    a=cv2.imdecode(np.fromfile(O+k,np.uint8),cv2.IMREAD_UNCHANGED)
    if crop: x0,y0,x1,y1=crop; a=a[y0:y1,x0:x1]
    return a
def fit(a,h=900): s=h/max(a.shape[:2]); return cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
def pm(a,P): m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([[x*a.shape[1],y*a.shape[0]] for x,y in P],np.int32)],1); return m
def cut(a,P,inset=.0,it=4):   # rough outline by hand, the edge found in the picture
    big=pm(a,P); k=np.ones((25,25),np.uint8); sure=cv2.erode(big,np.ones((70,70),np.uint8)); m=np.where(cv2.dilate(big,k)>0,cv2.GC_PR_FGD,cv2.GC_BGD).astype(np.uint8); m[sure>0]=cv2.GC_FGD; m[(big==0)&(m==cv2.GC_PR_FGD)]=cv2.GC_PR_BGD
    cv2.grabCut(a[:,:,:3],m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); r=((m==1)|(m==3)).astype(np.uint8); return tidy(r)
def tidy(r):
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(r); return (l==1+s[1:,4].argmax()).astype(np.uint8)
def tr(m,k,ox,oy,turd):   # whole numbers in a 240 box, each step written from the last one
    out=''
    for c in potrace.Bitmap(~(m>0)).trace(turdsize=turd,turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,alphamax=1.05,opticurve=True,opttolerance=3):
        q=lambda p:(int(round((p.x-ox)*k)),int(round((p.y-oy)*k))); j=lambda *P:''.join((' ' if v>=0 and n else '')+str(v) for n,v in enumerate(v for P_ in P for v in P_)); P0=q(c.start_point); at=P0; s='M'+j(P0)
        for g in c.segments:
            e=q(g.end_point); d=lambda p:(p[0]-at[0],p[1]-at[1])
            if g.is_corner: w=q(g.c); s+='l'+j(d(w),(e[0]-w[0],e[1]-w[1]))
            else: s+='c'+j(d(q(g.c1)),d(q(g.c2)),d(e))
            at=e
        out+=s+'z'
    return out
def build(a,m,n=7,sat=1.15,gain=1.0,lift=0,turd=160,blur=6,box=240,hue=0,gold=0,minsat=0):
    a=a[:,:,:3]; f=cv2.bilateralFilter(cv2.bilateralFilter(a,13,50,blur*2),13,40,blur*2); h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV).astype(np.float32); h[:,:,0]=(h[:,:,0]+hue)%180; h[:,:,1]=np.clip(h[:,:,1]*sat,minsat,255); h[:,:,2]=np.clip(h[:,:,2]*gain+lift,0,255)
    if gold: b=(h[:,:,0]>85)&(h[:,:,0]<135)&(h[:,:,1]>gold); h[:,:,0]=np.where(b,h[:,:,0],19); h[:,:,1]=np.where(b,np.clip(h[:,:,1]*1.9,0,255),np.clip(200-h[:,:,2]*.45,60,200)); h[:,:,2]=np.where(b,np.clip(h[:,:,2]*1.15,0,255),h[:,:,2])
    f=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
    L=cv2.cvtColor(f,cv2.COLOR_BGR2LAB).astype(np.float32); X=L[m>0]; wt=np.float32([.9,1.25,1.25]); W=X*wt; S=W[np.random.RandomState(1).choice(len(W),min(20000,len(W)),False)]
    _,_,C=cv2.kmeans(S,n,None,(3,40,.5),3,cv2.KMEANS_PP_CENTERS); lab=np.full(m.shape,-1,np.int32); lab[m>0]=((W[:,None]-C[None])**2).sum(2).argmin(1)
    ys,xs=np.where(m>0); x0,y0,x1,y1=xs.min(),ys.min(),xs.max(),ys.max(); k=box/max(x1-x0,y1-y0); cols=[]
    for i in range(n): b=cv2.cvtColor(np.uint8([[C[i]/wt]]),cv2.COLOR_LAB2BGR)[0,0]; cols.append('#%02X%02X%02X'%(b[2],b[1],b[0]))
    order=np.argsort(C[:,0]); s=[[cols[order[0]],tr(m,k,x0,y0,200)]]   # the whole shape in its darkest colour, then each lighter one over it with everything above it, so no gaps show
    for r in range(1,n):
        q=np.isin(lab,order[r:]).astype(np.uint8); q=cv2.morphologyEx(cv2.medianBlur(q*255,2*blur+1),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); s.append([cols[order[r]],tr(q,k,x0,y0,turd)])
    return dict(w=int(round((x1-x0)*k)),h=int(round((y1-y0)*k)),s=[x for x in s if x[1]])
GEM=dict(power=('#3C1266','#A44BE8','#EBCBFF','#C98BFA'),space=('#0A2F78','#2F86F0','#CFE9FF','#6FB6FF'),reality=('#5E0A0E','#E8302C','#FFC9BE','#FF6E5C'),soul=('#6E2A06','#F5821E','#FFE0B0','#FFB25C'),time=('#064A22','#22B45A','#C4FFD6','#62DE8C'),mind=('#6E4A04','#FFC821','#FFF6C2','#FFE27A'))
def gems(o,L):   # each stone in its own colour, set where the picture has it (parts of the object's width and height)
    e=lambda x,y,a,b:'M%d %da%d %d 0 1 0 %d 0a%d %d 0 1 0 -%d 0z'%(x-a,y,a,b,2*a,a,b,2*a); B={0:'',1:'',2:''}; out=[]
    for k,x,y,r in L:
        x,y=x*o['w'],y*o['h']; c=GEM[k]; out+=[[c[0],e(x,y,r+3,r*1.15+3)],[c[1],e(x,y,r,r*1.15)],[c[3],e(x,y+r*.25,r*.62,r*.68)],[c[2],e(x-r*.22,y-r*.5,max(2,r*.5),max(1,r*.24))]]
    o['s']+=out; return o
def alpha(k,**kw): a=rd(k); s=700/max(a.shape[:2]); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); m=(a[:,:,3]>110).astype(np.uint8); return build(a,tidy(m),**kw)
def tesseract():
    P=[(.068,.158),(.51,.136),(.925,.153),(.909,.764),(.448,.968),(.112,.742)]; a=fit(rd('tess.png',(400,0,1540,1080)),760); o=build(a,pm(a,P),n=7,sat=1.1,gain=1.1,turd=260,blur=7)
    x0,x1=.068,.925; y0,y1=.136,.968; X=lambda p:'%d %d'%((p[0]-x0)/(x1-x0)*o['w'],(p[1]-y0)/(y1-y0)*o['h']); V=(.448,.262); o['l']=[['#E8FDFF',2.4,'M'+'L'.join(map(X,P))+'z'],['#BFF6FF',1.8,'M'+X(P[0])+'L'+X(V)+'L'+X(P[2])+'M'+X(V)+'L'+X(P[4])]]; return o
KN=[('soul',.131,.21,9),('reality',.271,.193,9),('space',.454,.176,9),('power',.631,.166,9),('mind',.359,.33,15),('time',.89,.292,7)]
def gaunt(mir,**kw):
    a=fit(rd('gl4.png'),760); g=cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2HSV); w=((g[:,:,1]<26)&(g[:,:,2]>225)).astype(np.uint8); n,l=cv2.connectedComponents(w); m=tidy((l!=l[2,2]).astype(np.uint8))
    if mir: a=a[:,::-1].copy(); m=m[:,::-1].copy()
    return gems(build(a,m,**kw),[(k,1-x if mir else x,y,r) for k,x,y,r in KN])
def scepter():
    a=rd('scA.png',(150,120,380,700)); a=fit(a,1000); bg=cv2.GaussianBlur(a[:,:,:3],(0,0),1.5); h=cv2.cvtColor(bg,cv2.COLOR_BGR2HSV); m=((h[:,:,2]<168)|((h[:,:,1]>60)&(h[:,:,0]>90)&(h[:,:,0]<130))).astype(np.uint8); m=tidy(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))); m[930:]=0
    H_,W_=m.shape; S=1300; M=cv2.getRotationMatrix2D((W_/2,H_/2),-38,1); M[:,2]+=(S/2-W_/2,S/2-H_/2); a=cv2.warpAffine(a[:,:,:3],M,(S,S),borderValue=(230,230,230)); m=cv2.warpAffine(m,M,(S,S),flags=cv2.INTER_NEAREST)
    return build(a,m,n=7,sat=1.1,gain=1.35,lift=10,turd=60,blur=3,gold=48)
def nano():
    a=fit(rd('na3.jpg',(225,140,560,740)),1000); h=cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2HSV); m=cut(a,[(.10,.24),(.20,.23),(.30,.30),(.33,.20),(.33,.05),(.41,.04),(.46,.10),(.52,.01),(.61,.01),(.64,.10),(.70,.05),(.79,.05),(.82,.14),(.86,.11),(.94,.13),(.93,.30),(.90,.42),(.93,.60),(.95,.92),(.90,.965),(.38,.965),(.34,.92),(.42,.62),(.38,.46),(.28,.44),(.14,.30)])
    pur=((h[:,:,0]>105)&(h[:,:,0]<163)&(h[:,:,1]>55)).astype(np.uint8); pur=cv2.morphologyEx(pur,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); keep=np.zeros_like(pur); keep[int(.22*1000):int(.34*1000),int(.42*a.shape[1]):int(.9*a.shape[1])]=1; m[(pur>0)&(keep==0)]=0; m=tidy(m)
    return gems(build(a,m,n=8,sat=1.05,gain=1.12,turd=110,blur=4),[('time',.262,.44,6),('power',.409,.278,6),('space',.559,.271,6),('reality',.722,.271,6),('soul',.865,.28,6),('mind',.63,.43,10)])
def eye():
    a=fit(cv2.convertScaleAbs(rd('eye2.png',(450,30,1350,760))[:,:,:3],alpha=2.9,beta=6),900); o=build(a,cut(a,[(.105,.50),(.17,.38),(.27,.24),(.38,.13),(.52,.09),(.66,.12),(.80,.22),(.89,.36),(.95,.49),(.90,.62),(.80,.76),(.66,.86),(.52,.895),(.38,.86),(.26,.77),(.17,.66)],it=1),n=6,sat=1.05,gain=1.15,turd=130,blur=4)
    p=lambda L:'M'+'L'.join('%d %d'%(x*o['w'],y*o['h']) for x,y in L)+'z'; o['s']+=[['#0E5A2C',p([(.325,.53),(.365,.44),(.375,.60)])+p([(.725,.50),(.685,.42),(.68,.58)])],['#3CD874',p([(.337,.53),(.362,.475),(.367,.575)])+p([(.712,.50),(.688,.455),(.685,.55)])]]; return o
J={'gauntlet-fake':lambda:gaunt(1,n=7,sat=1.2,gain=1.22,lift=8,blur=4,turd=100),'tesseract':tesseract,'scepter':scepter,'reality':lambda:alpha('rvfx.png',n=6,sat=1.7,gain=1.35,minsat=120),'power':lambda:alpha('pvfx.png',n=6,sat=1.45,gain=1.25,hue=9),'gauntlet':lambda:gaunt(0,n=7,sat=1.12,gain=1.04,blur=4,turd=100),'eye':eye,'soul':lambda:alpha('soulv.png',n=6,sat=1.2,gain=1.2),'nano':nano}
def one(k): return k,J[k]()
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    R=json.load(open(H+'objects.json')) if os.path.exists(H+'objects.json') else {}; K=sys.argv[1:] or list(J)
    with ProcessPoolExecutor(2) as ex:
        for k,o in ex.map(one,K): R[k]=o; print(k,o['w'],o['h'],round(sum(len(x[1]) for x in o['s'])/1024,1),'KB',flush=True)
    json.dump({k:R[k] for k in J if k in R},open(H+'objects.json','w'),separators=(',',':'))
