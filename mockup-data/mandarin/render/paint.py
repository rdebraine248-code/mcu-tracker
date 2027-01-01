# the painted wall, from fg2/30: lotus petals on green, red to the right, the black lettering, blue up in the corner, everything dripping; a rug; camouflage; a can; the slate
import sys; sys.path.insert(0,__import__('os').environ['WORK']+'/py')
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import numpy as np,math
M=__import__('os').environ['WORK']+'/'; R=np.random.default_rng(7)
def font(sz):
    from fontTools.ttLib import TTFont; import os; p=M+'mand/frak.ttf'
    if not os.path.exists(p): f=TTFont(M+'md/npm2/f/package/files/unifrakturmaguntia-latin-400-normal.woff2'); f.flavor=None; f.save(p)
    return ImageFont.truetype(p,sz)
def noise(w,h,s,o=4):
    a=np.zeros((h,w),np.float32)
    for k in range(o): q=max(2,int(s/2**k)); n=R.random((h//q+2,w//q+2)).astype(np.float32); a+=np.array(Image.fromarray(n).resize((w,h),Image.BICUBIC))*.5**k
    return (a-a.min())/(a.max()-a.min())
def rough(m,amt=5,cut=.5): w,h=m.size; x=np.array(m.filter(ImageFilter.GaussianBlur(amt)),np.float32)/255; return Image.fromarray(((np.clip((x+(noise(w,h,18)-.5)*.55-cut)*9+.5,0,1))*255).astype(np.uint8))
def drips(d,x0,x1,y,n,col,L=(60,420),w=(2,7)):
    for _ in range(n): x=R.uniform(x0,x1); l=R.uniform(*L); k=R.uniform(*w); yy=y+R.uniform(-30,60); d.line([(x,yy),(x+R.uniform(-2,2),yy+l)],fill=col,width=int(k)); d.ellipse([x-k*.7,yy+l-k*.7,x+k*.7,yy+l+k*.9],fill=col)
def wall(W=1800,H=1440):
    n=noise(W,H,300); g=np.stack([92+38*n,104+34*n,84+30*n],2); im=Image.fromarray(g.astype(np.uint8)); 
    def layer(draw,col,amt=5,op=1.): m=Image.new('L',(W,H),0); draw(ImageDraw.Draw(m)); m=rough(m,amt); m=Image.fromarray((np.array(m)*op*(.72+.28*noise(W,H,60))).astype(np.uint8)); im.paste(Image.new('RGB',(W,H),col),(0,0),m)
    layer(lambda d:d.rectangle([0,380,820,1330],fill=255),(38,74,40),9)
    layer(lambda d:(d.polygon([(1130,520),(1560,470),(1600,1330),(1080,1330),(1090,800)],fill=255),drips(d,1090,1590,1300,26,255,(30,130),(6,20)),drips(d,1120,1570,400,18,255,(80,190),(6,22))),(150,26,34),9)
    def petal(d,x,y,a,L,w,f=255):
        P=[(t,s*w*math.sin(math.pi*t/L)**.85) for s in (1,-1) for t in (np.linspace(0,L,30) if s>0 else np.linspace(L,0,30))]; d.polygon([(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a)) for u,v in P],fill=f)
    def lotus(d):
        for x,y,a,L,w in ((470,760,-2.45,420,105),(520,700,-1.50,400,120),(560,800,-.72,430,110),(600,1200,-1.25,380,95)): petal(d,x,y,a,L,w)
        d.line([(430,840),(420,1040),(500,1200),(640,1240),(760,1180),(790,980)],fill=255,width=74,joint='curve')
    layer(lotus,(172,176,156),5); layer(lambda d:(d.rectangle([1130,760,1230,1230],fill=255),d.rectangle([1390,770,1480,1250],fill=255),d.rectangle([1130,930,1480,1030],fill=255),drips(d,1140,1470,1210,12,255,(20,90),(6,16))),(196,190,176),8)
    layer(lambda d:(d.rectangle([880,60,1120,520],fill=255),),(140,60,58),40,.55); layer(lambda d:d.rectangle([1180,0,1700,130],fill=255),(28,92,140),16,.8); layer(lambda d:d.rectangle([250,0,620,90],fill=255),(28,82,120),16,.7)
    def scr(d):
        for _ in range(16): x,y=R.uniform(200,1600),R.uniform(300,1100); P=[(x,y)]; a=R.uniform(0,6.3); [P.append((P[-1][0]+60*math.cos(a+.5*k+math.sin(k)),P[-1][1]+60*math.sin(a+.6*k))) for k in range(R.integers(4,11))]; d.line(P,fill=255,width=5,joint='curve')
    layer(scr,(190,194,180),1.6,.6); layer(lambda d:drips(d,850,1180,420,34,255,(120,700),(2,6)),(128,34,36),1,.85); layer(lambda d:drips(d,300,1650,300,26,255,(80,420),(2,5)),(70,78,64),1,.8)
    def txt(d): f=font(214); d.text((W*.585,70),'We the People',font=f,fill=255,anchor='mt',stroke_width=2); drips(d,520,1560,235,40,255,(30,170),(3,7))
    layer(txt,(14,13,12),3); a=np.array(im,np.float32); xx=np.arange(W); a*=(1-.16*(np.abs((xx%34)-17)>14.5))[None,:,None]; a*=(.72+.4*noise(W,H,26))[:,:,None]; a*=(1-.45*np.clip((np.arange(H)-1180)/260,0,1))[:,None,None]; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('t_wall.png')
def camo(n=700):
    a=np.zeros((n,n,3)); a[:]=(74,82,52)
    for c,s,t in (((44,56,34),110,.56),((92,80,54),90,.60),((20,22,18),80,.655)): m=noise(n,n,s,3)>t; a[m]=c
    Image.fromarray(a.astype(np.uint8)).save('t_camo.png')
def rug(W=1400,H=1000):
    im=Image.new('RGB',(W,H),(78,22,20)); d=ImageDraw.Draw(im)
    for i,(k,c) in enumerate(((0,(36,26,40)),(34,(122,84,48)),(48,(86,24,22)),(110,(30,34,48)),(124,(130,92,54)),(134,(84,20,20)))): d.rectangle([k,k,W-k,H-k],fill=c)
    def flo(x,y,r,c,c2): [d.ellipse([x+r*.62*math.cos(a)-r*.3,y+r*.62*math.sin(a)-r*.3,x+r*.62*math.cos(a)+r*.3,y+r*.62*math.sin(a)+r*.3],fill=c) for a in np.arange(0,6.28,.785)]; d.ellipse([x-r*.36,y-r*.36,x+r*.36,y+r*.36],fill=c2)
    for x in range(79,W,66): flo(x,79,24,(150,112,66),(34,40,56)); flo(x,H-79,24,(150,112,66),(34,40,56))
    for y in range(145,H-100,66): flo(79,y,24,(150,112,66),(34,40,56)); flo(W-79,y,24,(150,112,66),(34,40,56))
    for j,y in enumerate(range(200,H-150,86)):
        for x in range(200+43*(j%2),W-170,86): flo(x,y,27,[(40,46,66),(138,100,58),(104,46,34)][(x//86+j)%3],(150,120,76))
    d.polygon([(W/2,170),(W/2+330,H/2),(W/2,H-170),(W/2-330,H/2)],fill=(34,36,54)); d.polygon([(W/2,220),(W/2+260,H/2),(W/2,H-220),(W/2-260,H/2)],fill=(112,34,28)); flo(W/2,H/2,120,(150,112,66),(34,40,56)); a=np.array(im,np.float32)*(.6+.5*noise(W,H,40))[:,:,None]; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('t_rug.png')
def can(W=512,H=400):
    im=Image.new('RGB',(W,H),(204,206,208)); d=ImageDraw.Draw(im); d.rectangle([0,110,W,400],fill=(146,18,24)); d.rectangle([0,100,W,112],fill=(214,180,96)); d.rectangle([0,352,W,362],fill=(214,180,96))
    for x in (128,384): d.ellipse([x-74,150,x+74,320],fill=(230,226,214)); d.ellipse([x-62,162,x+62,308],outline=(150,24,28),width=6); d.rectangle([x-90,214,x+90,258],fill=(20,24,44)); d.rectangle([x-70,232,x+70,240],fill=(230,226,214))
    im.save('t_can.png')
def slate(W=1200,H=900):
    from fontTools.ttLib import TTFont; import os; p=M+'mand/marker.ttf'
    if not os.path.exists(p): g=TTFont(M+'md/npm2/g/package/files/permanent-marker-latin-400-normal.woff2'); g.flavor=None; g.save(p)
    K=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',34) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else ImageFont.load_default(34); hand=lambda z:ImageFont.truetype(p,z)
    im=Image.new('RGB',(W,H),(226,226,218)); d=ImageDraw.Draw(im); ink=(26,26,30); d.rectangle([10,10,W-10,H-10],outline=ink,width=8)
    for y in (215,420,640): d.line([(10,y),(W-10,y)],fill=ink,width=7)
    for x in (400,800): d.line([(x,215),(x,420)],fill=ink,width=7)
    for t,x,y in (('PROD.',36,28),('ROLL',36,232),('SCENE',430,232),('TAKE',830,232),('TALENT',36,438),('CAMERA',36,658)): d.text((x,y),t,font=K,fill=ink)
    for t,x,y,z in (('A.I.M.',330,58,140),('10',170,262,130),('MANDARIN',416,292,66),('7',950,262,130),('T. SLATTERY',330,474,120),('2',330,690,140)): q=Image.new('L',(W,H),0); ImageDraw.Draw(q).text((x,y),t,font=hand(z),fill=255); q=q.rotate(R.uniform(-1.2,1.2),center=(x,y)); im.paste((22,34,92),(0,0),q)
    a=np.array(im,np.float32); a*=(.90+.14*noise(W,H,90))[:,:,None]; Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save('t_slate.png')
    st=Image.new('RGB',(1200,120),(235,235,228)); d=ImageDraw.Draw(st); [d.polygon([(x,0),(x+100,0),(x+40,120),(x-60,120)],fill=(18,18,20)) for x in range(0,1300,200)]; st.save('t_stick.png')
if __name__=='__main__': wall(); camo(); rug(); can(); slate()
