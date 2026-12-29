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
RAMP=np.array([[0,54,28,8],[.25,112,68,20],[.5,176,122,42],[.72,226,180,90],[.88,248,222,150],[1,255,246,214]],float)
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
