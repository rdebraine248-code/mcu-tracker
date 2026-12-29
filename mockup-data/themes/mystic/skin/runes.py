# the script the book keeps its secrets in, as a font: python runes.py > runes.css (needs fonttools, brotli)
import math,base64,io
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
def arc(cx,cy,r,a,b,st=.3):
    n=max(3,math.ceil(abs(b-a)/st)); return [(cx+r*math.cos(a+(b-a)*i/n),cy+r*math.sin(a+(b-a)*i/n)) for i in range(n+1)]
V=[lambda:[[(.18,-1),(.18,.9)],arc(-.12,.1,.34,-1.4,2.6)],lambda:[[(-.3,-1),(-.3,.3),(.3,.8)],[(.3,-1),(.3,-.2)]],lambda:[arc(0,-.2,.42,-2.8,1.9),[(.1,.2),(.42,.95)]],lambda:[[(0,-1),(0,.9)],[(0,-.1),(-.4,.4)]],lambda:[[(-.35,-.6),(.35,.1),(-.3,.8)]],
   lambda:[[(-.3,-1),(-.3,.8)],arc(.1,.0,.3,-2.4,1.6)],lambda:[[(.25,-1),(.25,.2),(-.3,.2),(-.3,.85)]],lambda:[[(0,-1),(0,-.3)],arc(0,.22,.42,-1.57,3.6)],lambda:[[(-.3,-1),(.1,-.1),(-.3,.8)],[(.1,-.1),(.45,.5)]]]
DOT=[[],[[(-.02,-1.5),(.14,-1.42)]],[],[[(-.25,1.2),(.2,1.2)]]]
W=.13; UP=560
def quad(p,q):
    dx,dy=q[0]-p[0],q[1]-p[1]; l=math.hypot(dx,dy) or 1; ux,uy=dx/l,dy/l; w=W*(1.25 if abs(uy)<.35 else .82); nx,ny=-uy*w/2,ux*w/2; e=W*.28; p=(p[0]-ux*e,p[1]-uy*e); q=(q[0]+ux*e,q[1]+uy*e)
    P=[(p[0]+nx,p[1]+ny),(q[0]+nx,q[1]+ny),(q[0]-nx,q[1]-ny),(p[0]-nx,p[1]-ny)]
    return P
def draw(L):
    pen=TTGlyphPen(None)
    for s in L:
        for a,b in zip(s,s[1:]):
            P=[(round(300+x*330),round(330-y*330)) for x,y in quad(a,b)]
            ar=sum(P[i][0]*P[(i+1)%4][1]-P[(i+1)%4][0]*P[i][1] for i in range(4))
            if ar>0: P=P[::-1]
            pen.moveTo(P[0]); [pen.lineTo(k) for k in P[1:]]; pen.closePath()
    return pen.glyph()
G={'.notdef':draw([]),'space':draw([])}; M={32:'space'}; A={'.notdef':(600,0),'space':(330,0)}
for i,c in enumerate('abcdefghijklmnopqrstuvwxyz0123456789'):
    n='g'+c; G[n]=draw([[(-.52,-1),(.52,-1)]]+V[i%9]()+DOT[(i//9)%4]); A[n]=(600-(i*37%5)*14,0); M[ord(c)]=n
    if c.isalpha(): M[ord(c.upper())]=n
for c,n in (('?','gq'),('[','space'),(']','space'),('.','space'),(',','space'),('&','gn'),("'",'space'),(':','space'),('-','space'),('·','space'),('/','space')): M[ord(c)]=n
A['space']=(330,0)
fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(list(G)); fb.setupCharacterMap(M); fb.setupGlyf(G); fb.setupHorizontalMetrics(A); fb.setupHorizontalHeader(ascent=900,descent=-250); fb.setupNameTable({'familyName':'Vishanti','styleName':'Regular'}); fb.setupOS2(sTypoAscender=900,sTypoDescender=-250,usWinAscent=900,usWinDescent=250); fb.setupPost()
b=io.BytesIO(); fb.font.flavor='woff2'; fb.save(b); print("@font-face{ font-family:'Vishanti'; src:url(data:font/woff2;base64,"+base64.b64encode(b.getvalue()).decode()+") format('woff2'); }")
