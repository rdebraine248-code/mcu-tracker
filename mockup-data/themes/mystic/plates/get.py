# full-size pictures from Cleveland (cle:) and Chicago (chi:), with who made them: python3 get.py cle:1916.1504 chi:80094 ...
import sys,json,urllib.request,os,concurrent.futures as cf
UA={'User-Agent':'ArtLookup/1.0 (generic script)'}; D='src'
def G(u): return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=50).read()
def one(a):
    k,i=a.split(':')
    try:
        if k=='cle':
            d=json.loads(G(f'https://openaccess-api.clevelandart.org/api/artworks/{i}'))['data']; u=d['images'].get('print',d['images']['web'])['url']; c=(d['title'],', '.join(x['description'] for x in d['creators'])[:90],d['creation_date'],d['share_license_status']); n='c'+i
        else:
            d=json.loads(G(f'https://api.artic.edu/api/v1/artworks/{i}?fields=title,artist_display,date_display,image_id,is_public_domain'))['data']; u=f"https://www.artic.edu/iiif/2/{d['image_id']}/full/1686,/0/default.jpg"; c=(d['title'],(d['artist_display']or'').replace('\n',' ')[:90],d['date_display'],'PD' if d['is_public_domain'] else 'NOT PD'); n='a'+i
        b=G(u); open(f'{D}/{n}.jpg','wb').write(b); return f'{n} | {len(b)//1024} KB | '+' | '.join(map(str,c))
    except Exception as e: return f'{a} FAILED {e}'
with cf.ThreadPoolExecutor(5) as ex:
    for l in ex.map(one,sys.argv[1:]): print(l); open('credits.txt','a').write(l+'\n')
