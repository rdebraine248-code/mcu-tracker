# the pages, packed small for the app, and the colors a name is written in on each: python3 pack.py DIR (what scribe.mjs wrote) · leaves and the headpiece go to ../art/done
import os,sys,json; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); D=sys.argv[1]; Q=int(os.environ.get('Q','58')); os.makedirs(H+'/done',exist_ok=True)
SILVER='captain-america nick-fury s-h-i-e-l-d black-panther-wakanda falcon-winter-soldier the-fantastic-four the-punisher moon-knight werewolf-by-night the-watcher the-fox-men'.split()
WIDE=set('ch-3 cx-the-avengers cx-s-h-i-e-l-d'.split())   # names that fit on fewer lines and don't reach the drawing
TWO={'ch-8':140,'cx-wanda-vision':150,'cx-the-defenders':150,'cx-captain-marvel':150,'cx-the-champions':150}   # and names that should break in two, to stay clear of it
def go(n):
    im=Image.open(f'{D}/{n}.png').convert('RGB'); im.save(f'{H}/done/{n}.avif',quality=Q,speed=3,subsampling='4:2:0'); p=im.crop((60,180,520,380)).resize((1,1),Image.BOX).getpixel((0,0)); g='#%02X%02X%02X'%tuple(int(v*.62) for v in p); s=n.startswith('cx-') and n[3:] in SILVER
    return n,os.path.getsize(f'{H}/done/{n}.avif'),[g,'#F4F7FC' if s else '#FFF3CF','#BCC9DC' if s else '#E9C97F',TWO.get(n,0 if n in WIDE else 1)]
N=sorted(f[:-4] for f in os.listdir(D) if f[:3] in ('ch-','cx-') and f.endswith('.png'))
with ThreadPoolExecutor(4) as X: Z=list(X.map(go,N))
inks=json.load(open(H+'/inks.json')) if os.path.exists(H+'/inks.json') else {}; inks.update({n:k for n,_,k in Z}); json.dump(inks,open(H+'/inks.json','w'),indent=0)   # (only some of them drawn? the rest keep theirs); print(len(N),'pages',sum(z for _,z,_ in Z)//1024,'KB')
for n in ('leaf-a','leaf-c','leaf-h','leaf-i','headpiece'):
    if not os.path.exists(f'{D}/{n}.png'): continue
    im=Image.open(f'{D}/{n}.png').convert('RGBA'); im=im if n=='headpiece' else im.resize((784,271),Image.LANCZOS); im.save(f'{H}/../art/done/{n}.webp',quality=80,alpha_quality=70,method=6); print(n,os.path.getsize(f'{H}/../art/done/{n}.webp')//1024,'KB')
