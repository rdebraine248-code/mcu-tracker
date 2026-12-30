# several collections, several searches → one numbered sheet: python3 hunt.py OUT.jpg "cle:query" "chi:query" "wel:query" "wp:Article title" ...
import sys,json,urllib.request,urllib.parse,io,os,concurrent.futures as cf
from PIL import Image,ImageDraw
UA={'User-Agent':'ArtLookup/1.0 (generic script)'}; N=int(os.environ.get('N','8')); E=urllib.parse.quote
def J(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=25))
def s(a):
    k,_,q=a.partition(':'); o=[]
    try:
        if k=='cle':
            for a in J(f'https://openaccess-api.clevelandart.org/api/artworks/?q={E(q)}&cc0=1&has_image=1&limit={N}')['data']: o.append((f"cle:{a['accession_number']}",a['title'],a['images']['web']['url']))
        if k=='chi':
            for a in J(f'https://api.artic.edu/api/v1/artworks/search?q={E(q)}&query[term][is_public_domain]=true&limit={N}&fields=id,title,image_id')['data']:
                if a.get('image_id'): o.append((f"chi:{a['id']}",a['title'],f"https://www.artic.edu/iiif/2/{a['image_id']}/full/400,/0/default.jpg"))
        if k=='wel':
            for a in J(f'https://api.wellcomecollection.org/catalogue/v2/images?query={E(q)}&locations.license=pdm,cc-0&pageSize={N}')['results']: o.append((f"wel:{a['id']}",a['source']['title'],a['thumbnail']['url'].replace('info.json','full/300,/0/default.jpg')))
        if k=='wp':
            for a in J(f'https://en.wikipedia.org/w/api.php?action=query&generator=images&titles={E(q)}&gimlimit=40&prop=imageinfo&iiprop=url|size&iiurlwidth=330&format=json').get('query',{}).get('pages',{}).values():
                i=(a.get('imageinfo') or [{}])[0]; t=a['title'][5:]
                if i.get('width',0)>500 and t.lower().endswith(('.jpg','.jpeg','.png','.tif')): o.append((f"wp:{t}",t,i['thumburl']))
            o=o[:N*3]
    except Exception as e: print(a,e)
    return o
def g(o):
    try: return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(o[2],headers=UA),timeout=25).read())).convert('RGB')
    except Exception as e: return None
with cf.ThreadPoolExecutor(6) as ex: F=[x for L in ex.map(s,sys.argv[2:]) for x in L]; I=list(ex.map(g,F))
C=8; W=190; T=190; R=(len(F)+C-1)//C; S=Image.new('RGB',(C*W,R*(T+24)),'#222'); d=ImageDraw.Draw(S)
for i,(o,m) in enumerate(zip(F,I)):
    x,y=i%C*W,i//C*(T+24)
    if m: m.thumbnail((W-4,T-2)); S.paste(m,(x+2,y+1))
    d.text((x+2,y+T),o[0][:31],fill='#fc8'); d.text((x+2,y+T+11),o[1][:32],fill='#fff')
S.save(sys.argv[1],quality=82); print(sys.argv[1],len(F),sum(m is None for m in I),'missing')
