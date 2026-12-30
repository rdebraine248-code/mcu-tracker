# Wellcome's free pictures for several searches at once → numbered sheets: python3 wel.py OUT.jpg "q1" "q2" ... (N each)
import sys,json,urllib.request,urllib.parse,io,concurrent.futures as cf,os
from PIL import Image,ImageDraw
UA={'User-Agent':'ArtLookup/1.0 (generic script)'}; N=int(os.environ.get('N','12'))
def j(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25))
def s(q):
    try: r=j(f'https://api.wellcomecollection.org/catalogue/v2/images?query={urllib.parse.quote(q)}&locations.license=pdm,cc-0&pageSize={N}')['results']
    except Exception as e: print(q,e); return []
    return [(q,a['id'],a['source']['title'],a['thumbnail']['url'].replace('info.json','full/300,/0/default.jpg')) for a in r]
def g(o):
    try: return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(o[3],headers=UA),timeout=25).read())).convert('RGB')
    except Exception: return None
with cf.ThreadPoolExecutor(6) as ex:
    F=[x for L in ex.map(s,sys.argv[2:]) for x in L]; I=list(ex.map(g,F))
C=8; W=190; H=190; R=(len(F)+C-1)//C; S=Image.new('RGB',(C*W,R*(H+24)),'#222'); d=ImageDraw.Draw(S)
for i,(o,m) in enumerate(zip(F,I)):
    x,y=i%C*W,i//C*(H+24)
    if m: m.thumbnail((W-4,H-2)); S.paste(m,(x+2,y+1))
    d.text((x+2,y+H),o[1],fill='#fc8'); d.text((x+2,y+H+11),o[2][:32],fill='#fff')
S.save(sys.argv[1],quality=82); print(sys.argv[1],len(F))
