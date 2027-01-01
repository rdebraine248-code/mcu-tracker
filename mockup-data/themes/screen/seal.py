# The S.H.I.E.L.D. seal's lettering as one outline, set where the official seal has it (measured on it, 31 December 2026): python3 -I seal.py > lettering.txt
# The official seal: a black ring from .937 to .966 of its radius, a hairline at .997, the eagle inside .777; STRATEGIC HOMELAND INTERVENTION ENFORCEMENT over the top from -107.9 to 104.7 degrees, LOGISTICS DIVISION along the
# bottom from 145.2 to 215.5, capitals .08 of the radius high between .812 and .892. No commas, no "and", no ticks. The type is a plain Helvetica (Liberation Sans here, free to use). Radius 100, middle 0 0
import sys,math; sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/s/012384828940/scratchpad/py')
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
F=TTFont('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf'); G=F.getGlyphSet(); C=F.getBestCmap(); CAP=F['OS/2'].sCapHeight; LO,HI=81.2,89.15; K=(HI-LO)/CAP; out=[]
def bounds(n):
    from fontTools.pens.boundsPen import BoundsPen
    b=BoundsPen(G); G[n].draw(b); return b.bounds
def line(t,a0,a1,down):   # from the first letter's near edge to the last one's far edge
    N=[C[ord(c)] for c in t]; base=HI if down else LO; adv=[F['hmtx'][n][0]*K for n in N]; l=bounds(N[0])[0]*K; r=adv[-1]-bounds(N[-1])[2]*K
    span=math.radians(a1-a0)*base; free=span-(sum(adv)-l-r); tr=free/(len(t)-1); print(t,'tracking',round(tr,3),file=sys.stderr); x=-l
    for n,w in zip(N,adv):
        def P(p):   # bend it round: along the line is angle, up is out (or in, along the bottom)
            u=x+p[0]*K; v=p[1]*K; mid=x+w/2; a=(math.radians(a1)-mid/base) if down else (math.radians(a0)+mid/base); dx=u-mid; rr=base-v if down else base+v
            if down: return rr*math.sin(a)-dx*math.cos(a), -rr*math.cos(a)-dx*math.sin(a)
            return rr*math.sin(a)+dx*math.cos(a), -rr*math.cos(a)+dx*math.sin(a)
        f=lambda p:'%.1f %.1f'%P(p); R=DecomposingRecordingPen(G); G[n].draw(R)
        for op,a in R.value:
            if op=='moveTo': out.append('M'+f(a[0]))
            elif op=='lineTo': out.append('L'+f(a[0]))
            elif op=='qCurveTo':
                q=list(a)
                for i in range(len(q)-1):
                    c=q[i]; e=q[i+1] if i==len(q)-2 else ((q[i][0]+q[i+1][0])/2,(q[i][1]+q[i+1][1])/2); out.append('Q'+f(c)+' '+f(e))
            elif op=='closePath': out.append('Z')
        x+=w+tr
line('STRATEGIC HOMELAND INTERVENTION ENFORCEMENT',-107.9,104.7,False); line('LOGISTICS DIVISION',145.2,215.5,True); print(''.join(out))
