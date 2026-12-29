# The spell book's pictures, made once here and loaded finished (nothing is painted on the phone). python3 -I art.py CACHE_DIR
# The foliage is real: engraved ornament panels of about 1525 to 1550 (Heinrich Aldegrever, Sebald Beham), public domain (CC0), from The Metropolitan Museum of Art's open collection, by object number.
# Each is read as light on a dark ground and laid down again as gold leaf, so any color can be painted behind it, as in the Black Hours (Morgan Library, MS M.493)
import sys,os,json,urllib.request,urllib.parse; import numpy as np; from PIL import Image, ImageFilter, ImageDraw
CA=sys.argv[1]; H0=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(H0,'out'); os.makedirs(OUT,exist_ok=True)
W,H=784,232   # a heading, 392 by 116 on the page, at twice the size
#      name: object, centre of the crop (0..1), its width as a share of the plate, mirrored, how much more of its hatched ground to leave out
P={'a':(422504,.5,.5,1,0),'b':(422674,.5,.44,.94,0),'c':(416691,.5,.5,.97,0,.06),'d':(425397,.5,.52,1,0,.04),'e':(422525,.5,.6,1,0),'f':(422672,.5,.42,1,0,.08),'g':(422526,.74,.5,.52,0,.09),'h':(422504,.27,.5,.55,0),'i':(425397,.5,.24,1,0,.05),'j':(422672,.5,.72,1,1,.09)}
def src(i):
    f=os.path.join(CA,f'{i}.jpg')
    if not os.path.exists(f):
        g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=80).read()
        o=json.loads(g(f'https://collectionapi.metmuseum.org/public/collection/v1/objects/{i}')); assert o['isPublicDomain']; open(f,'wb').write(g(urllib.parse.quote(o['primaryImage'],safe=':/%')))
    return Image.open(f).convert('L')
def plate(a,m=.014):   # the plate itself, the paper round it cut away
    g=np.asarray(a.resize((a.width//8,a.height//8),Image.BOX)).astype(float); p=np.percentile(g,97); f=lambda v:(np.where(v<p*.8)[0][[0,-1]]); y0,y1=f(np.median(g,1)); x0,x1=f(np.median(g[y0:y1],0)); w,h=(x1-x0)*8,(y1-y0)*8
    return a.crop((int(x0*8+w*m),int(y0*8+h*m*2),int(x1*8-w*m),int(y1*8-h*m*2)))
def blur(a,r): return np.asarray(Image.fromarray(np.clip(a*255,0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(r))).astype(float)/255
def ss(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def tone(im,cx,cy,sh,flip):
    w=im.width*sh; h=w*H/W
    if h>im.height: h=im.height; w=h*W/H
    x=min(max(0,im.width*cx-w/2),im.width-w); y=min(max(0,im.height*cy-h/2),im.height-h); im=im.crop((int(x),int(y),int(x+w),int(y+h))).resize((W,H),Image.LANCZOS); im=im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
    g=np.asarray(im).astype(float)/255; lo=blur(g,H*.3); g=g-lo+lo.mean(); a,b=np.percentile(g,[6,96]); return np.clip((g-a)/(b-a),0,1)
RAMP=np.array([[0,54,28,8],[.25,112,68,20],[.5,176,122,42],[.72,226,180,90],[.88,243,212,132],[1,252,232,172]],float)
def gold(t,q=0):
    near=blur(t,3.4); t=.7*t+.3*blur(t,.8); a=ss(t,.33,.55)*ss(near,.27+q,.45+q); u=np.clip((t-.3)/.7,0,1); return np.dstack([np.interp(u,RAMP[:,0],RAMP[:,k]) for k in (1,2,3)]+[a*255])
def save(n,a,q=80): im=Image.fromarray(np.clip(a,0,255).astype('uint8')); im.save(os.path.join(OUT,n+'.webp'),quality=q,method=6,alpha_quality=60); return os.path.getsize(os.path.join(OUT,n+'.webp'))
def noise(w,h,s,seed,o=4):
    r=np.random.default_rng(seed); z=np.zeros((h,w)); A=0
    for k in range(o):
        n=max(2,int(w/s*2**k)); m=max(2,int(h/s*2**k)); b=Image.fromarray((r.random((m,n))*255).astype('uint8')).resize((w,h),Image.BICUBIC); z+=np.asarray(b).astype(float)/255/2**k; A+=1/2**k
    return z/A
if __name__=='__main__':
    for k,(i,cx,cy,sh,fl,*q) in P.items(): print(k,save('leaf-'+k,gold(tone(plate(src(i)),cx,cy,sh,fl),*q),58))
    # burnished gold for the squares the emblems stand on: leaf laid over a cushion, its rim catching the light, pricked with a row of dots
    n=220; y,x=np.mgrid[0:n,0:n]/(n-1)*2-1; f=noise(n,n,60,3); e=np.maximum(abs(x),abs(y)); L=.62+.16*(-x*.55-y*.85)+.12*(f-.5)*2-.32*ss(e,.86,1)+.2*np.exp(-((x+.45)**2+(y+.55)**2)/.22); c=np.dstack([np.interp(np.clip(L,0,1),RAMP[:,0],RAMP[:,k]) for k in (1,2,3)])
    im=Image.fromarray(np.clip(c,0,255).astype('uint8')); d=ImageDraw.Draw(im,'RGBA')
    for j in range(17):
        for s in ((j,0),(j,16),(0,j),(16,j)): X=22+s[0]*11; Y=22+s[1]*11; d.ellipse((X-2,Y-2,X+2,Y+2),fill=(96,56,14,150)); d.ellipse((X-1.2,Y-.6,X+2,Y+2.4),fill=(255,244,200,120))
    print('sq',save('square',np.asarray(im),82))
    # the page: vellum, warm, thinner in places, with the pores of the skin on it; the fold in shadow at the left, the other pages' edges at the right
    w,h=648,1404; a=noise(w,h,420,5,5); b=noise(w,h,26,8,3); p=noise(w,h,5,11,2); v=.93+.13*(a-.5)+.05*(b-.5)+.035*(p-.5); X=np.linspace(0,1,w)[None,:]; Y=np.linspace(0,1,h)[:,None]; v=v*(1-.34*np.exp(-X/.035)-.10*np.exp(-X/.14))*(1-.09*np.exp(-(1-X)/.05))*(1-.06*np.exp(-Y/.05)); base=np.array([233,212,168],float); pg=np.dstack([v*base[k]*(1-(.05*k)*(1-a)*.9) for k in range(3)])
    r=np.random.default_rng(4); ed=np.zeros((h,w)); 
    for j in range(5): q=w-3-j*3; ed[:,q-1:q]=.35-.05*j; ed[:,q:q+1]=-.18
    pg=pg*(1-ed[...,None]); print('page',save('page',pg,70))
    # wax, pressed with the Eye of Agamotto (eye.js draws it): a height map, lit from the upper left
    n=200; y,x=np.mgrid[0:n,0:n]/(n-1)*2-1; th=np.arctan2(y,x); R=np.hypot(x,y); rg=np.random.default_rng(9); rim=.86+sum(rg.uniform(.006,.03)*np.sin(k*th+rg.uniform(0,6.3)) for k in (2,3,4,5,7)); q=R/rim
    eye=np.zeros((n,n)); e=Image.open(os.path.join(H0,'eye.png')).convert('L').resize((118,118),Image.LANCZOS); eye[41:159,41:159]=np.asarray(e).astype(float)/255
    hgt=np.sqrt(np.clip(1-q**6,0,1))*.9+.22*np.exp(-((q-.86)/.075)**2)-.10*ss(.80-q,0,.05)-.13*blur(eye,1.2)+.02*noise(n,n,40,2); gy,gx=np.gradient(blur(np.clip(hgt/1.3,0,1),1.1)*1.3); N=np.dstack([-gx*26,-gy*26,np.ones((n,n))]); N/=np.linalg.norm(N,axis=2,keepdims=True)
    l=np.array([-.5,-.62,.6]); l/=np.linalg.norm(l); h=l+np.array([0,0,1]); h/=np.linalg.norm(h); df=np.clip((N*l).sum(2),0,1); sp=np.clip((N*h).sum(2),0,1)**38; col=np.array([138,20,18],float)*(.34+.95*df)[...,None]+np.array([255,205,180],float)*(sp*.5)[...,None]; col*=(1-.45*blur(eye,1.4)*(q<.8))[...,None]; a=ss(1.0-q,0,.035)
    sh=blur(np.roll((q<1).astype(float),(7,3),(0,1)),5)*.5; A=a+sh*(1-a); col=(col*a[...,None]+np.array([30,10,4])*(sh*(1-a))[...,None])/np.maximum(A,.001)[...,None]; print('wax',save('wax',np.dstack([col,A*255]),84))
    # the foot of the book: the ends of the pages below this one, then the board it's bound in, with a tooled gold line. It repeats sideways
    w,h=800,200; yy=np.arange(h)[:,None]; n1=noise(w,h,6.5,21,2)*.6+noise(w,h,40,22,2)*.4; n2=np.roll(noise(w,h,6.5,23,2)*.6+noise(w,h,40,24,2)*.4,w//2,1); u=np.clip(np.minimum(np.arange(w),w-1-np.arange(w))/80,0,1)[None,:]; f=n1*u+n2*(1-u); g2,g1=np.gradient(f); lg=.82+(-g1-g2)*3.6+(f-.5)*.5; lea=np.array([64,34,20],float)*np.clip(lg,.35,1.7)[...,None]*(1-.42*np.clip((yy-26)/(h-26),0,1))[...,None]
    pages=np.zeros((h,w,3)); 
    for r in range(26): k=.62+.38*((r%4)!=3)-.012*r; pages[r]=np.array([226,203,156],float)*k
    o=np.where((yy<26)[...,None],pages,lea); o*=(1-.75*np.exp(-np.clip(yy-26,0,None)/7.)*(yy>=26))[...,None]
    for r,c in ((36,(150,100,36)),(37,(246,218,146)),(38,(196,148,66)),(39,(70,38,14)),(44,(150,100,36)),(45,(214,172,92)),(46,(60,32,12))): o[r]=np.array(c,float)
    print('foot',save('foot',o,80))
