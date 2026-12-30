# the full pictures: python3 pull.py id[:width] ...   (says whose they are, for CREDITS)
import os,sys,json,urllib.request,concurrent.futures as cf
D=os.environ.get('ART','/tmp/claude-0/s/012384828940/scratchpad/art/src'); os.makedirs(D,exist_ok=True); H={'User-Agent':'ArtLookup/1.0 (generic script)'}
def g(a):
    i,_,w=a.partition(':'); w=w or '2000'
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(f'https://api.wellcomecollection.org/catalogue/v2/images/{i}',headers=H),timeout=30)); u=r['thumbnail']['url'].replace('info.json',f'full/{w},/0/default.jpg')
        b=urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=90).read(); open(os.path.join(D,f'{i}.jpg'),'wb').write(b); return i,len(b),r['thumbnail']['license']['id'],r['source']['id'],r['source']['title'][:150]
    except Exception as e: return i,'FAILED',e
with cf.ThreadPoolExecutor(4) as ex:
    for r in ex.map(g,sys.argv[1:]): print(*r,sep=' | ')
