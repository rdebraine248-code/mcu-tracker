R3='/tmp/claude-0/s/748672197122/scratchpad/e3/rf/'
def rd(p): return cv2.imdecode(np.fromfile(p,np.uint8),cv2.IMREAD_COLOR)
# ---------- the hammer, flat: seen square on, five flat tones, the knot cut into its side
def st(pts,w,closed=False): c=Canvas(); c.line(pts,w,closed=closed); return c.d(turd=5)
def hexbox(x0,y0,x1,y1,c): return [(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]
a=img('thor'); al=vis(a); wh=al&(val(a)>128); sol=solid(al)
def hammer(ox=0,oy=0,knot=True):
    X=lambda P:[(x+ox,y+oy) for x,y in P]; l=[]
    # strap, handle, pommel
    c=Canvas(); c.line(X([(30.5,51.5),(26.6,53.4),(24.4,57),(25.4,60.6),(28.6,61.8),(31.4,60),(32,57)]),1.6)
    l.append((c.d(turd=5),'#6E4326'))
    l.append((poly(*X([(29.1,26),(34.9,26),(34.5,54.6),(29.5,54.6)])),'#8C5A34'))
    c=Canvas()
    for y in range(30,54,4): c.poly(X([(29,y),(32,y+2.4),(35,y),(35,y+1.1),(32,y+3.5),(29,y+1.1)]))
    l.append((c.d(turd=5),'#4A2A16'))
    l.append((poly(*X([(28.8,53.8),(35.2,53.8),(35.2,58.6),(34,60),(30,60),(28.8,58.6)])),'#AEB8C4'))
    # head: outline, bevels, the face, the end bands
    l.append((poly(*X(hexbox(8.2,3.6,55.8,28.6,4.4))),'#5C6876'))
    l.append((poly(*X(hexbox(9.2,4.6,54.8,27.6,4))),'#8B97A5'))
    l.append((poly(*X([(13.2,4.6),(50.8,4.6),(48.4,8.4),(15.6,8.4)])),'#EEF2F6')); l.append((poly(*X([(13.2,27.6),(50.8,27.6),(48.4,23.8),(15.6,23.8)])),'#6B7785'))
    l.append((poly(*X([(9.2,8.6),(13.2,4.6),(15.6,8.4),(15.6,23.8),(13.2,27.6),(9.2,23.6)])),'#B9C3CE')); l.append((poly(*X([(54.8,8.6),(50.8,4.6),(48.4,8.4),(48.4,23.8),(50.8,27.6),(54.8,23.6)])),'#79858F'))
    l.append((poly(*X([(15.6,8.4),(48.4,8.4),(48.4,23.8),(15.6,23.8)])),'#CBD3DC'))
    if knot:
        b=bbox(sol); t=T(b,r=8.1,c=(32+ox,15.5+oy)); l.append((path(wh,t,turd=60),'#1E2733'))
    return l
add('mjolnir','The hammer, with the knot cut in it',"rgba(170,215,255,.7)",hammer(),'mjol,thor',"Flat, seen square on, no shine. It carries the knot you liked on its side, where Odin put it.")
# the knot with the hammer hung in front of it
a=img('thor'); t=T(bbox(sol),r=29.2,c=(32,31)); hm=hammer(0,0,False); k_=.62
c=Canvas(); 
S9=lambda P:[(32+(x-32)*k_,35+(y-31)*k_) for x,y in P]
sil=Canvas(); sil.poly(S9(hexbox(6,1.4,58,30.8,5.4))); sil.poly(S9([(26.4,26),(37.6,26),(37.6,62.4),(26.4,62.4)])); 
def h2():
    l=[]; l.append((poly(*S9([(29.1,26),(34.9,26),(34.5,56),(29.5,56)])),'#8C5A34')); c=Canvas()
    for y in range(30,54,4): c.poly(S9([(29,y),(32,y+2.4),(35,y),(35,y+1.3),(32,y+3.7),(29,y+1.3)]))
    l.append((c.d(turd=5),'#4A2A16')); l.append((poly(*S9([(28.4,54),(35.6,54),(35.6,58.8),(34,60.4),(30,60.4),(28.4,58.8)])),'#AEB8C4'))
    l.append((poly(*S9(hexbox(8.6,4,55.4,28.2,4.2))),'#8B97A5'))
    for P,b in (([(12.8,4),(51.2,4),(48.4,8.4),(15.6,8.4)],'#EEF2F6'),([(12.8,28.2),(51.2,28.2),(48.4,23.8),(15.6,23.8)],'#6B7785'),([(8.6,8.2),(12.8,4),(15.6,8.4),(15.6,23.8),(12.8,28.2),(8.6,24)],'#B9C3CE'),([(55.4,8.2),(51.2,4),(48.4,8.4),(48.4,23.8),(51.2,28.2),(55.4,24)],'#79858F'),([(15.6,8.4),(48.4,8.4),(48.4,23.8),(15.6,23.8)],'#CBD3DC')): l.append((poly(*S9(P)),b))
    return l
kn=np.zeros((N,N),np.uint8); 
wm=cv2.warpAffine(wh.astype(np.uint8),np.float32([[t.k*20,0,(32-t.cx*t.k)*20],[0,t.k*20,(31-t.cy*t.k)*20]]),(N,N),flags=cv2.INTER_NEAREST); wm[sil.m>0]=0
add('mjolnir','The hammer in the knot',"rgba(170,215,255,.6)",[(path(wm,U,turd=80,opt=.6),STEEL)]+h2(),'thor,mjol',"The mark from the first film, with the hammer hung in the middle of it.")

a=img('thor'); t=T(bbox(sol),r=29,c=(32,30.6)); add('mjolnir','The knot, and the eggs keep a hammer',"rgba(170,215,255,.6)",[(path(solid(al)&al.astype(np.uint8),t,turd=60),'#10151D'),(path(wh,t,turd=60),STEEL)],'thor',"The one you liked best, unchanged. If you want it, the eggs that need a hammer keep one of their own, the way the wolf's egg keeps the stone.")
# ---------- Doom, as Fury was done: a stencil from the film's own picture
a=img('doom'); a=cv2.resize(a[:,:,:3],None,fx=1000/a.shape[0],fy=1000/a.shape[0]); a=cv2.copyMakeBorder(a,0,0,120,160,cv2.BORDER_REPLICATE)
for d_ in range(160): q_=int(d_*2.6); col=a[:,786].copy(); a[:,787+d_]=np.concatenate([np.repeat(col[:1],q_,0),col[:1000-q_]])   # the hood carries on down past the picture's edge
HO=[(250,90),(320,68),(400,80),(500,130),(570,210),(620,310),(667,440),(700,560),(667,1000),(0,1000),(0,715),(40,640),(70,500),(95,330),(110,260),(150,180),(210,120)]
FA=[(196,222),(250,196),(330,182),(420,196),(490,230),(512,300),(530,330),(540,400),(555,440),(550,600),(470,630),(390,655),(300,650),(200,625),(180,560),(165,440),(170,350),(185,280)]
HO=[(x+120+(160 if x==667 else -120 if x==0 else 0),y) for x,y in HO]; FA=[(x+120,y) for x,y in FA]
gg=F3.gray(a,2.4,2.6); mh=F3.pmask(a,HO); mf=F3.pmask(a,FA)
def doom(k,cx,cy,tx,ty,r):
    P=lambda im,i=cv2.INTER_LINEAR:F3.place(im,k,tx*20-k*cx,ty*20-k*cy,i); D=np.hypot(xx/20-32,yy/20-32)<=r; g=P(gg); H=P(mh,cv2.INTER_NEAREST)&D; Fm=P(mf,cv2.INTER_NEAREST)&D; hood=H&(1-Fm)
    hd=F3.tones(g,hood,D,(62,120),900); fc=F3.tones(g,Fm,D,(66,118,170),300); return path(H.astype(np.uint8),U,turd=300,opt=1),hd,fc,Fm
eyes=lambda k,cx,cy:''.join(poly(*[((640+k*(x-cx))/20,(640+k*(y-cy))/20) for x,y in P]) for P in ([(196,338),(292,330),(300,362),(204,376)],[(392,328),(486,318),(490,352),(400,362)]))
K_,CX,CY=1.5,466,425; sil,hd,fc,_=doom(K_,CX,CY,32,32,28.2)
add('incursion','Doom himself',"rgba(150,190,160,.55)",[(circ(29.6),'linear-gradient(160deg,#E8EEF2 0%,#8C98A4 45%,#4A5560 100%)'),(circ(28.2),'radial-gradient(circle at 50% 35%,#24402F 0%,#0D1812 80%)'),(sil,'#060A08'),(hd[0],'#1F4A33'),(hd[1],'#4F8463'),(fc[0],'#4A5561'),(fc[1],'#98A5B2'),(fc[2],'#F2F6FA')],'doom','Done the way Fury was: taken straight from his picture in the film, so the mask is the real mask.')
rays=''.join(poly(pol(i*15-3.4,26.6),pol(i*15,31.6 if i%2==0 else 29.8),pol(i*15+3.4,26.6)) for i in range(24))
K2=1.32; sil,hd,fc,_=doom(K2,466,425,32,32,25.4)
add('incursion','God Emperor Doom',"rgba(255,215,130,.65)",[(rays,GOLD),(circ(27.4),GOLD),(circ(25.4),'radial-gradient(circle at 50% 35%,#6A4A14 0%,#1E1406 85%)'),(sil,'#120C04'),(hd[0],'#B9A67E'),(hd[1],'#FFF9EA'),(fc[0],'#4A5561'),(fc[1],'#98A5B2'),(fc[2],'#F2F6FA')],'doom','The same mask under the white hood, with the sun behind him, as he rules what is left of the worlds in the comics.')
# two worlds sliding over each other, and whose face is where they meet
def globe(cx,cy,r,w=.62):
    c=Canvas(); c.ring(cx,cy,r,1.1)
    for q in (.36,.72): 
        c.line([(cx+r*q*math.cos(t_*math.pi/30),cy+r*math.sin(t_*math.pi/30)) for t_ in range(60)],w,closed=True)
    c.line([(cx,cy-r),(cx,cy+r)],w)
    for q in (-.6,-.25,.25,.6): c.line([(cx-r*math.sqrt(1-q*q),cy+r*q),(cx+r*math.sqrt(1-q*q),cy+r*q)],w)
    return clipc(c,r+.6,cx,cy)
r_=19.6; g1=globe(22.4,32,r_); g2=globe(41.6,32,r_); lens=((np.hypot(xx/20-22.4,yy/20-32)<=r_)&(np.hypot(xx/20-41.6,yy/20-32)<=r_)).astype(np.uint8); li=shrink(lens,16)
g1.m[lens>0]=0; g2.m[lens>0]=0
k=1.02; P=lambda im,i=cv2.INTER_LINEAR:F3.place(im,k,640-k*477,640-k*432,i); g=P(gg); Fm=P(mf,cv2.INTER_NEAREST)&li; fc=F3.tones(g,Fm,li,(66,118,170),160)
add('incursion','Two worlds, one Doom',"rgba(255,170,80,.6)",[(circ(r_,22.4,32),'rgba(60,24,6,.75)'),(circ(r_,41.6,32),'rgba(60,24,6,.75)'),(g1.d(turd=5)+g2.d(turd=5),'linear-gradient(180deg,#FFD08A,#E07A22)'),(path(lens,U,turd=50),'linear-gradient(180deg,#FFF0C8,#FF9A3C)'),(path(li,U,turd=50),'#0A0806'),(fc[0],'#4A5561'),(fc[1],'#98A5B2'),(fc[2],'#F2F6FA')],'doom,inc2',"Your two worlds kept, now sliding over each other, with him looking out of the place where they meet.")
# ---------- Wanda and Vision: her crown and his, half and half
a=img('wandas'); s_=1280/900*.985; al=vis(a)&(sat(a)>80); Wm=cv2.warpAffine(al.astype(np.uint8),np.float32([[s_*900/1080,0,640-450*s_],[0,s_*900/1080,640-450*s_]]),(N,N),flags=cv2.INTER_NEAREST)
M=lambda P:[((640+(x-450)*s_)/20,(640+(y-450)*s_)/20) for x,y in P]
gem=[c for c in comps(Wm) if 560<c[2][0]+c[2][2]/2<720 and c[2][1]<440 and c[2][1]>330 and c[2][2]<110]; WL=Wm.copy(); 
for c in gem: WL[c[1]]=0
WL[:,628:]=0
V=Canvas()
V.poly(M([(462,88),(520,92),(580,112),(634,152),(672,206),(694,270),(704,350),(704,440),(694,530),(676,610),(660,690),(662,790),(604,812),(606,730),(622,660),(634,590),(636,500),(626,436),(612,404),(676,376),(690,318),(664,292),(634,270),(616,226),(622,186),(596,150),(556,126),(510,112),(490,110),(484,214),(462,236)]))
V.line(M([(676,300),(640,330),(600,338)]),.55,0); V.line(M([(700,470),(664,500),(662,600)]),.6,0); V.line(M([(656,200),(650,250),(690,276)]),.55,0)
V.line(M([(500,398),(540,384),(588,384),(616,398)]),.62); V.poly(M([(498,436),(524,420),(566,417),(600,430),(570,444),(526,447)])); V.disc(*M([(548,432)])[0],.62,0)
V.line(M([(606,452),(584,486),(588,540),(600,570),(586,640),(550,700),(520,716)]),.6); V.line(M([(504,476),(560,484),(584,486)]),.5)
V.poly(M([(462,628),(486,624),(532,634),(500,642),(462,642)])); V.poly(M([(462,650),(508,650),(490,664),(462,668)]))
V.poly(M([(462,712),(490,706),(502,728),(486,752),(462,756)]))
Rg=Canvas(); Rg.ring(32,32,28.05,3.15); Rg.m[:,:652]=0; Rg.m[grow(V.m,16)>0]=0; ro=solid(np.maximum(V.m,0)); 
hdm=Canvas(); hdm.poly(M([(450,76),(530,82),(600,112),(660,170),(700,260),(716,350),(716,450),(704,560),(676,680),(676,800),(450,840)])); Rg.m[hdm.m>0]=0
V.m[:,:652]=0; V.m[np.hypot(xx/20-32,yy/20-32)>29.6]=0
STN=poly(*M([(427,255),(450,250),(473,255),(470,290),(450,318),(430,290)])); STN2=poly(*M([(416,244),(450,238),(484,244),(480,294),(450,334),(420,294)]))
YG='linear-gradient(160deg,#FFF0B8 0%,#F2C24A 45%,#B67A1C 100%)'
add('mind','Half hers, half his',"rgba(255,120,70,.6)",[(circ(29.7),'#150608'),(path(WL,U,turd=60,opt=.8),RED),(path(np.maximum(V.m,Rg.m),U,turd=30,opt=.8),YG),(STN2,'#2A0A04'),(STN,'radial-gradient(circle at 32px 20px,#FFFBE0 0px,#FFE45A 1.2px,#FFC81A 3px,#E89A00 5px)')],'wandas,vi_info',"Her side is the Scarlet Witch mark, his is drawn to match: the lines of his head, in gold. One stone between them.")
# the two of them, face to face
a=rd(R3+'ru_wv.jpg')[150:2450]; a=cv2.resize(a,(int(2040*1000/2300),1000),interpolation=cv2.INTER_AREA); a=cv2.copyMakeBorder(a,0,0,120,120,cv2.BORDER_REFLECT); gw=F3.gray(a,2.6,3)
WP=[(0,34),(262,34),(300,50),(340,110),(352,190),(372,280),(385,380),(388,430),(372,460),(352,510),(372,590),(388,650),(385,690),(350,710),(312,730),(300,770),(305,800),(275,815),(268,850),(250,870),(228,880),(230,930),(215,970),(185,980),(100,960),(0,930)]
VP=[(885,34),(650,34),(600,62),(540,130),(505,190),(480,240),(475,280),(495,320),(497,400),(500,460),(520,500),(555,515),(560,560),(540,640),(527,680),(540,712),(600,722),(625,760),(640,810),(670,810),(670,850),(700,870),(712,905),(740,960),(800,975),(885,960)]
WP=[(x+120 if x else 0,y) for x,y in WP]; VP=[(x+120 if x<885 else 1125,y) for x,y in VP]
k=1.12; D=np.hypot(xx/20-32,yy/20-32)<=28.2; q=lambda im,dx,i=cv2.INTER_LINEAR:F3.place(im,k,640-k*(560-dx),640-k*500,i)
mw=q(F3.pmask(a,WP),26,cv2.INTER_NEAREST); mv=q(F3.pmask(a,VP),-26,cv2.INTER_NEAREST); tw=F3.tones(q(gw,26),mw,D,(58,112,170),420); tv=F3.tones(q(gw,-26),mv,D,(48,96,150),420)
sx=lambda x,y:((640+k*(x-26-440))/20,(640+k*(y-500))/20); SV=poly(*[sx(*p) for p in [(480,240),(500,246),(508,280),(496,318),(476,284)]]); sc_=sx(490,278)
add('mind','Face to face',"rgba(255,120,70,.6)",[(circ(29.6),'linear-gradient(90deg,#F06A5A 0%,#B02420 48%,#C98A2C 52%,#FFE08A 100%)'),(circ(28.2),'radial-gradient(circle at %spx %spx,#7A4A16 0px,#2A1208 12px,#0E0608 30px)'%(f(sc_[0]-2),f(sc_[1]))),(path((mw&D).astype(np.uint8),U,turd=300,opt=1),'#1C0407'),(path((mv&D).astype(np.uint8),U,turd=300,opt=1),'#1C1204'),(tw[0],'#7E1016'),(tw[1],'#DE3A30'),(tw[2],'#FFD9CC'),(tv[0],'#7A4E12'),(tv[1],'#DDA235'),(tv[2],'#FFF2C2'),(SV,'radial-gradient(circle at %spx %spx,#FFFFFF 0px,#FFF3A8 1.5px,#FFD21E 4px)'%(f(sc_[0]),f(sc_[1])))],'ru_wv','Both of them, from the Civil War posters: her in red, him in gold, his stone lit between them.')
# her crown over his crest
a=img('wandas'); al=vis(a)&(sat(a)>80); C=comps(al); crn=[c for c in C if c[2][1]==66][0][1]; gm=[c for c in C if c[2][2]==56][0][1]; t=T(bbox(crn),r=28.6,c=(32,30.5)); a=img('visI'); v_=vis(a)&(val(a)>150); vs=solid(vis(a)); tv_=T(bbox(vs),r=13.6,c=(32,47.6))
add('mind','Her crown, his crest',"rgba(255,120,70,.6)",[(path(solid(np.maximum(crn,gm).astype(np.uint8))&grow(np.maximum(crn,gm).astype(np.uint8),12),t,turd=60),'#1A0406'),(path(crn.astype(np.uint8),t,turd=60,opt=.8),RED),(path(grow(gm,5),t,turd=60),'radial-gradient(circle at 32px 27px,#FFFFFF 0px,#FFF3A8 2.4px,#FFD21E 5px,#F0A000 8px)'),(path(grow(vs,8),tv_,turd=60),'#241804'),(path(v_.astype(np.uint8),tv_,turd=60,opt=.8),YG)],'wandas,visI',"The crown you loved, with the crest from Vision's own chest under it, the same size and just as bright.")
# ---------- Fury
for n,g,l,r,w in F3.fury(): add('fury',n,g,l,r,w)
