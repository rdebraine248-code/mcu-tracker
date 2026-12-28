# reference picture -> emblem layer paths (64x64 box), with potrace
import cv2, numpy as np, potrace, math
BM=0
F='/tmp/claude-0/s/748672197122/scratchpad/er/full/'
def img(k):
    a=cv2.imdecode(np.fromfile(F+k+'.img',np.uint8),cv2.IMREAD_UNCHANGED)
    if a.shape[2]==3: a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)])
    if max(a.shape[:2])<900:
        s=1000/max(a.shape[:2]); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
    return a
def hsv(a): return cv2.cvtColor(a[:,:,:3],cv2.COLOR_BGR2HSV)
def clean(m,o=0,c=0):
    m=m.astype(np.uint8)
    if o: m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(o,o)))
    if c: m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(c,c)))
    return m
def drop(m,minarea):
    n,l,s,_=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=4); o=np.zeros_like(m,np.uint8)
    for i in range(1,n):
        if s[i][4]>=minarea: o[l==i]=1
    return o
def holes(m,minarea):  # fill holes smaller than minarea
    inv=1-m.astype(np.uint8); return 1-drop(inv,minarea)
def bbox(m):
    y,x=np.where(m); return x.min(),y.min(),x.max()+1,y.max()+1
class T:  # source px -> 64 box
    def __init__(s,box,r=28.5,c=(32,32),fit='box',cap=None):
        x0,y0,x1,y1=box; s.cx=(x0+x1)/2; s.cy=(y0+y1)/2; w,h=x1-x0,y1-y0
        d=math.hypot(w,h)/2 if fit=='circ' else max(w,h)/2
        s.k=r/d; s.c=c
    def __call__(s,x,y): return (s.c[0]+(x-s.cx)*s.k, s.c[1]+(y-s.cy)*s.k)
def f(v): 
    t=('%.2f'%v).rstrip('0').rstrip('.'); return '0' if t=='-0' else t
def path(m,t,turd=30,alpha=1.0,opt=.4):
    m=np.asarray(m)>0; pl=potrace.Bitmap(m.astype(np.uint8)*255 if BM else ~m).trace(turdsize=turd,turnpolicy=potrace.POTRACE_TURNPOLICY_MINORITY,alphamax=alpha,opticurve=True,opttolerance=opt)
    out=[]
    for c in pl:
        p=t(c.start_point.x,c.start_point.y); s='M'+f(p[0])+' '+f(p[1])
        for g in c.segments:
            e=t(g.end_point.x,g.end_point.y)
            if g.is_corner:
                q=t(g.c.x,g.c.y); s+='L%s %sL%s %s'%(f(q[0]),f(q[1]),f(e[0]),f(e[1]))
            else:
                a=t(g.c1.x,g.c1.y); b=t(g.c2.x,g.c2.y); s+='C%s %s %s %s %s %s'%tuple(map(f,(*a,*b,*e)))
        out.append(s+'Z')
    return ''.join(out)
def circ(r,cx=32,cy=32,rev=False): 
    return 'M%s %sA%s %s 0 1 %d %s %sA%s %s 0 1 %d %s %sZ'%(f(cx),f(cy-r),f(r),f(r),0 if rev else 1,f(cx),f(cy+r),f(r),f(r),0 if rev else 1,f(cx),f(cy-r))
def ring(R,r,cx=32,cy=32): return circ(R,cx,cy)+circ(r,cx,cy,True)
def poly(*pts): return 'M'+'L'.join('%s %s'%(f(x),f(y)) for x,y in pts)+'Z'
def pol(a,r,cx=32,cy=32): a=math.radians(a-90); return (cx+r*math.cos(a),cy+r*math.sin(a))
# paint -> path, for shapes drawn here instead of traced: draw on a big canvas, trace it
class Canvas:
    N=1280
    def __init__(s): s.m=np.zeros((s.N,s.N),np.uint8)
    def p(s,pts): return np.array([[int(round(x*20*16)),int(round(y*20*16))] for x,y in pts],np.int32)
    def poly(s,pts,v=1): cv2.fillPoly(s.m,[s.p(pts)],v,cv2.LINE_8,4); return s
    def line(s,pts,w,v=1,closed=False): 
        cv2.polylines(s.m,[s.p(pts)],closed,v,int(round(w*20)),cv2.LINE_8,4); return s
    def disc(s,x,y,r,v=1): cv2.circle(s.m,(int(x*320),int(y*320)),int(r*320),v,-1,cv2.LINE_8,4); return s
    def ring(s,x,y,r,w,v=1): cv2.circle(s.m,(int(x*320),int(y*320)),int(r*320),v,int(round(w*20)),cv2.LINE_8,4); return s
    def d(s,**k): return path(s.m,lambda x,y:(x/20,y/20),**k)
