# Nick Fury as a stencil, traced from film portraits: composed on a 1280 canvas (20 px a unit)
import sys; sys.path.insert(0,'/home/user/mcu-tracker/mockup-data/emblems/ideas/kit')
import cv2,numpy as np
from trace import path,circ,ring,f
R='/tmp/claude-0/s/748672197122/scratchpad/e3/rf/'; N=1280
def crop(k,b,H=1000):
    a=cv2.imdecode(np.fromfile(R+k,np.uint8),cv2.IMREAD_COLOR); x0,y0,x1,y1=b; h,w=a.shape[:2]; a=a[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]; s=H/a.shape[0]; return cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
def gray(a,clip=3,bl=4):
    g=cv2.createCLAHE(clip,(4,4)).apply(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)); g=cv2.bilateralFilter(g,21,60,21); return cv2.GaussianBlur(g,(0,0),bl)
def pmask(a,P): m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],1); return m
def place(im,k,ox,oy,inter=cv2.INTER_LINEAR,bv=0): return cv2.warpAffine(im,np.float32([[k,0,ox],[0,k,oy]]),(N,N),flags=inter,borderValue=bv)
def disc(r): y,x=np.ogrid[:N,:N]; return ((x-640)**2+(y-640)**2<=(r*20)**2)
u=lambda x,y:(x/20,y/20)
A=crop('furyposter.jpg',(.24,0,.98,.66)); gA=gray(A)
HA=[(330,2),(420,-6),(500,20),(560,90),(590,170),(602,236),(640,246),(648,300),(628,392),(604,424),(630,462),(655,492),(735,500),(742,620),(800,720),(900,860),(900,1000),(90,1000),(150,900),(200,820),(205,762),(180,700),(160,560),(134,470),(120,400),(100,340),(106,230),(128,140),(190,70),(260,24)]
mA=pmask(A,HA)
B=crop('fury95a.png',(.12,0,.50,1.0)); B=cv2.convertScaleAbs(B,alpha=1.6,beta=8); 
HB=[(330,4),(400,2),(470,18),(540,60),(575,100),(610,160),(640,230),(652,300),(668,385),(650,450),(646,520),(626,610),(602,652),(700,692),(830,730),(908,780),(908,1000),(0,1000),(0,764),(120,690),(180,630),(212,574),(222,560),(206,486),(176,470),(140,404),(128,350),(140,322),(136,220),(156,130),(206,60),(270,18)]
mB=pmask(B,HB); Bf=B.copy(); Bf[mB==0]=(60,50,48); gB=gray(Bf,3,4)
def tones(g,m,c,th,mn):
    out=[]
    for t in th: b=((g>t)&(m>0)&(c>0)).astype(np.uint8); b=cv2.morphologyEx(b,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); out.append(path(b,u,turd=mn,alpha=1.1,opt=1.6))
    return out
def grow(m,p): return cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*p+1,2*p+1)))
OUT=[]
def fury():
    D=disc(27.4)
    # 1 the man then and now: back to back
    k=1.14; oy=640-1.14*400
    ga=place(gA,k,640-k*545,oy-6); ma=place(mA,k,640-k*545,oy-6,cv2.INTER_NEAREST); L=np.zeros((N,N),np.uint8); L[:,:632]=1
    gb=place(gB,k*1.12,648-k*1.12*262,oy+34); mb=place(mB,k*1.12,648-k*1.12*262,oy+34,cv2.INTER_NEAREST); Rr=np.zeros((N,N),np.uint8); Rr[:,648:]=1
    a=tones(ga,ma,D&L,(78,128,176),260); b=tones(gb,mb,D&Rr,(74,118,170),260)
    BL=['linear-gradient(180deg,#3F5F96,#24395F)','linear-gradient(180deg,#8FB2E6,#5C80B8)','#EAF3FF']; AM=['linear-gradient(180deg,#8A5426,#54300F)','linear-gradient(180deg,#E0A05A,#B06F2C)','#FFF0D2']
    l=[(circ(29.6),'linear-gradient(90deg,#9FC0F2 0%,#5F82BC 49%,#C98A44 51%,#F2C487 100%)'),(circ(28),'linear-gradient(90deg,#0A1222 0%,#0C1626 50%,#1C1008 50%,#160C06 100%)')]
    for i in range(3): l+=[(a[i],BL[i]),(b[i],AM[i])]
    OUT.append(('Then and now',"rgba(170,195,230,.6)",l,'fury95a,furyposter',"The same man twice, back to back: 1995 with two good eyes, and the one who came out the other side. Both faces are traced from the films."))
    # 2 the director
    k=1.12; ga=place(gA,k,640-k*395,640-k*455); ma=place(mA,k,640-k*395,640-k*455,cv2.INTER_NEAREST); a=tones(ga,ma,D,(80,128,176),260)
    sil=path((grow(ma,14)&D).astype(np.uint8),u,turd=300)
    OUT.append(('The director',"rgba(150,190,240,.65)",[(ring(29.6,28.2),'linear-gradient(160deg,#FFFFFF 0%,#C6D6EC 40%,#5F7FAE 100%)'),(circ(28.2),'radial-gradient(circle at 40% 30%,#35548C 0%,#16264A 70%)'),(sil,'#070B14'),(a[0],'linear-gradient(180deg,#46669E,#2A4170)'),(a[1],'linear-gradient(180deg,#9DBDEB,#6A8EC6)'),(a[2],'#F1F7FF')],'furyposter','Him, as he is best known: the patch, the coat collar up. Real face, one colour, reads small.'))
    # 3 the eye
    k=1.9; ga=place(gA,k,640-k*285,640-k*330); ma=place(mA,k,640-k*285,640-k*330,cv2.INTER_NEAREST); a=tones(ga,ma,D,(80,128,176),420)
    OUT.append(('The eye that is left',"rgba(150,190,240,.65)",[(circ(29.6),'linear-gradient(160deg,#FFFFFF 0%,#C6D6EC 40%,#5F7FAE 100%)'),(circ(28.2),'#070B14'),(a[0],'linear-gradient(180deg,#46669E,#2A4170)'),(a[1],'linear-gradient(180deg,#9DBDEB,#6A8EC6)'),(a[2],'#F1F7FF')],'furyposter','Closer still: only the look.'))
    return OUT
if __name__=='__main__':
    import json
    d=[dict(n=n,g=g,l=[dict(d=x[0],b=x[1]) for x in l]) for n,g,l,r,w in fury()]; print([sum(len(y['d']) for y in x['l']) for x in d]); json.dump({'fury':d},open('/tmp/claude-0/s/748672197122/scratchpad/e3/r3/fury.json','w'))
