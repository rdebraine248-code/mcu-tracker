# The Mandarin egg's one picture, in its two lights, from the picture the owner supplied (1 January 2027, with permission to use it).
# He isn't moved, redrawn or reshaped: only the light and colour change, and the black behind him turns out to be a plain studio wall. So the cut from one to the other can't shift by a pixel.
#   tape.webp   a blown-out tape with hardly any colour and black behind him, at a tape's few lines
#   light.webp  the same picture by daylight: the shadows filled, the burnt-out forehead given its skin back, the wall lit
# python3 make.py PICTURE.jpg [OUTDIR]      needs numpy, opencv, pillow (PYDIR: where they were installed to). The outlines below are this picture's own, in its pixels from X0 on
import os,sys; sys.path.insert(0,os.environ.get('PYDIR',''))
import numpy as np,cv2
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[2] if len(sys.argv)>2 else H; X0=330; UP=400; K=2   # the picture starts at X0 (what's left of it isn't him), and UP more rows of plain wall go over his head, for a phone held upright
a=cv2.imread(sys.argv[1])[:,X0:,::-1].astype(np.float32)/255; a=cv2.copyMakeBorder(a[9:],UP+9,0,0,0,cv2.BORDER_REFLECT); h,w=a.shape[:2]; W,HH=w*K,h*K
ss=lambda lo,hi,x:(lambda t:t*t*(3-2*t))(np.clip((x-lo)/(hi-lo),0,1)); G=lambda x,r:cv2.GaussianBlur(x,(0,0),r); Y=lambda x:x@np.array([.2126,.7152,.0722],np.float32); E3=lambda m:m[...,None]
def poly(pts,f):   # a smooth outline through the points, its edge f pixels soft
    p=np.array(pts,float)+(0,UP); n=len(p); c=[]
    for i in range(n):
        q=[p[(i+j)%n] for j in (-1,0,1,2)]
        for t in np.linspace(0,1,10,endpoint=False): c.append(.5*(2*q[1]+(q[2]-q[0])*t+(2*q[0]-5*q[1]+4*q[2]-q[3])*t*t+(3*q[1]-q[0]-3*q[2]+q[3])*t**3))
    m=np.zeros((HH,W),np.uint8); cv2.fillPoly(m,[np.int32(np.array(c)*K*16)],255,cv2.LINE_AA,4); return G(m.astype(np.float32)/255,f*K)
HIM=[(322,180),(325,130),(345,86),(385,46),(440,10),(498,-11),(556,-21),(612,-19),(654,-6),(686,17),(699,47),(697,62),(715,92),(730,140),(736,180),(727,216),(745,229),(760,262),(755,312),(736,364),(716,394),(722,432),(752,470),(812,480),(880,508),(970,540),(990,760),(60,760),(99,705),(124,668),(147,652),(143,580),(157,530),(190,490),(240,468),(284,467),(292,430),(310,398),(326,378),(322,350),(315,300),(318,240)]
SKIN=[(312,170),(318,120),(340,75),(385,35),(440,0),(520,-8),(560,10),(592,60),(610,115),(632,165),(654,215),(662,275),(655,325),(612,366),(560,392),(515,386),(486,362),(440,350),(385,350),(345,378),(318,380),(305,310),(300,250)]
EAR=[(692,246),(722,224),(750,226),(770,260),(762,316),(740,372),(712,390),(688,340)]; LIPS=[(370,402),(402,390),(438,400),(446,430),(430,456),(404,484),(380,484),(368,446)]
BEARD=[(326,384),(380,350),(440,347),(490,364),(520,392),(570,398),(620,364),(662,318),(692,372),(712,400),(712,450),(696,530),(676,610),(676,760),(262,760),(278,600),(278,466),(296,420)]
LENS=[[(279,206),(300,191),(345,187),(376,201),(382,226),(372,260),(350,288),(318,299),(289,290),(276,250)],[(430,206),(440,190),(462,179),(505,174),(543,181),(552,198),(549,236),(537,264),(505,277),(472,270),(446,246)]]
up=np.clip(cv2.resize(cv2.bilateralFilter(a,7,.05,5),(W,HH),interpolation=cv2.INTER_LANCZOS4),0,1); up=np.clip(up+.5*(up-G(up,2.2)),0,1); y=Y(up)
rng=np.random.default_rng(7); nz=lambda r:(lambda n:n/n.std())(G(rng.standard_normal((HH,W)).astype(np.float32),r))
# ---- by daylight
def dil(m,r): return cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)))
def strands(sx,sy,bend):   # hair, where the dark has none to show: noise drawn out along it
    n=rng.standard_normal((HH,W)).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),sigmaX=sx,sigmaY=sy); n=n/n.std(); dx=bend*np.sin(yy/61+xx/97)*K; return cv2.remap(n,xx*K+dx,(yy+UP)*K,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
yy,xx=np.mgrid[0:HH,0:W].astype(np.float32)/K; yy-=UP; up*=E3(1-.6*ss(600,650,xx)*ss(12,0,yy)); y=Y(up)   # the knot of his hair, where the picture ends
ln=np.clip(sum(poly(p,.9) for p in LENS),0,1); ring=np.clip(dil(ln,5*K)-ln,0,1); him=np.maximum(poly(HIM,1.0),G(dil(ln,4*K),K*.6)); near=G(him,6*K)*(1-him)*2*ss(10,24,yy); M=np.clip(np.maximum(him,np.clip(near*ss(.12,.40,y)*1.5,0,1)),0,1)   # and the hairs that stand out past it
bright=ss(.30,.60,y); tx=G(np.abs(y-G(y,2*K)),5*K); tx=ss(.02,.07,tx)
skin=np.clip(poly(SKIN,7)+poly(EAR,3)+poly(LIPS,6),0,1); top=poly([(540,-40),(700,-40),(745,120),(742,222),(700,238),(690,300),(660,300),(652,215),(618,120),(585,40)],9); hair=him*top*(1-.0*tx); skin=skin*(1-hair*.92); beard=poly(BEARD,8)*(1-skin)*(1-hair); robe=np.clip(him-skin-beard-hair,0,1); neck=poly([(690,385),(722,392),(742,480),(720,560),(690,540)],12)*robe
burnt=G(ss(.80,1.0,y),3*K); base=G(y,2*K); lum=np.clip(y,0,1)
# his skin: one hue, its light from the same side as on the tape but soft, and the sky's in the shadows
key=np.clip(base,0,1)**.50; key=key*(1-burnt)+burnt*(1.0-.05*ss(120,10,yy)-.07*ss(450,620,xx)-.05*ss(345,318,xx)); L=.215+.625*key; det=(y-G(y,4*K))*(1-burnt); L=L+.34*det; L=L*(1+.010*nz(.9)*1.0+.016*nz(3)+.018*nz(14)); L*=.90+.10*ss(.3,.95,G(him,9*K))
warm=ss(.25,.70,L); sun=ss(.62,.84,L); hue=E3(1-warm)*np.array([1.17,.94,.86])+E3(warm)*(E3(1-sun)*np.array([1.19,.955,.80])+E3(sun)*np.array([1.09,.985,.885])); own=up/(E3(y)+.06); own=np.clip(G(own,2*K),.5,1.7); sk=E3(L)*(hue*.86+.14*np.where(E3(burnt)>.4,hue,own)); flush=poly([(345,300),(370,250),(410,240),(455,290),(462,330),(420,345),(360,345)],12)+.8*poly(EAR,6)+poly(LIPS,5)*.5; sk*=1+E3(np.clip(flush,0,1)*(1-burnt))*np.array([.05,-.02,-.02]); sk*=1-E3(poly([(378,404),(402,396),(434,402),(440,420),(420,432),(392,432)],3)*(1-ss(.12,.45,y)))*.45
s1=strands(1.0,6,7); s2=strands(2.2,13,12); be=E3(.125+.017*s1+.020*s2+.78*lum**.85)*np.array([1.05,.975,.90]); be=np.minimum(be,.90)
ha=E3(.200+.018*strands(1.0,5,3)+.66*lum**.85)*np.array([1.06,.965,.89])
cb=E3((.170+.05*ss(470,720,yy))*(1+.05*nz(.8)+.06*nz(9)))*np.array([.95,1.0,.86]); ro=cb+(up*.36+E3(y)*.50)*np.array([.97,1,.95])+E3(.10*key)*np.array([.9,1,.9]); ro=ro*(1-E3(neck))+E3(neck)*(be*.9)
lg=.050+.085*ss(300,178,yy)+.05*ss(.3,.8,np.sin((xx+yy*.6)/46)); glint=ss(.45,.95,y); le=E3(lg*(1-glint)+glint*.86)*np.array([.95,1.0,1.06]); go=E3(.16+.60*y)*np.array([1.08,.95,.74])
m=sum(E3(q)*v for q,v in ((skin,sk),(beard,be),(hair,ha),(robe,ro)))/E3(skin+beard+hair+robe+1e-4); gd=ring*np.clip(bright*(1-G(burnt,K))+.55*ring*ss(.02,.10,np.abs(y-G(y,3*K))),0,1); m=m*E3(1-gd)+go*E3(gd); inner=np.clip(ln-cv2.erode(ln,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),0,1)*ss(.3,.6,y); le=le*E3(1-inner)+go*E3(inner); m=m*E3(1-ln)+le*E3(ln)
wall=.70-.19*ss(150,980,xx)-.06*ss(250,760,yy)-.07*ss(-60,-320,yy)+.016*nz(70)+.007*nz(24); wall=wall*(1-.17*G(np.roll(him,(16*K,40*K),(0,1)),34*K)); B=E3(wall)*np.array([1.0,.968,.905])
wrap=E3((1-ss(.35,.98,G(him,4*K)))*.26); M=G(M,.7); out=B*E3(1-M)+(m*(1-wrap)+wrap*B)*E3(M); out=np.clip(G(out,.8),0,1); out=out*(1.02-.02*out); out=np.clip(out+E3(.013*G(rng.standard_normal((HH,W)).astype(np.float32),.7)*1.6),0,1)
Image.fromarray(np.uint8(out*255+.5)).save(OUT+'/light.webp',quality=86,method=6)
# ---- as it went out: nothing but him and the dark
t=up*.42+E3(y)*.58; t=np.clip(t-.030,0,1)*1.03; q=np.clip(y,0,1)**.74*1.05; q=np.where(q>.80,.80+(q-.80)*.62,q); t=t*E3(q/(y+.03))*np.array([1.03,.99,.97]); r0=np.mgrid[0:HH,0:W][0].astype(np.float32)/K-UP; t=np.clip(t*E3(np.where(r0<14,np.maximum(ss(6,14,r0),G(him,2.2*K)*ss(-25,4,r0)**.8),1)),0,1)   # over his head there's only the dark
Image.fromarray(np.uint8(t*255+.5)).resize((W//2,HH//2),Image.LANCZOS).save(OUT+'/tape.webp',quality=84,method=6)
