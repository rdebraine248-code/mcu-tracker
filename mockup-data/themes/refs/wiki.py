import sys,json,urllib.request,urllib.parse,os,re,concurrent.futures as cf
# film stills from the MCU wiki: python3 -I wiki.py DIR NAME MAX "Page title" "Page/Gallery" "?file name search" ... -> DIR/NAME/00.jpg
D,n,m=sys.argv[1],sys.argv[2],int(sys.argv[3]); T=sys.argv[4:]; d=os.path.join(D,n); os.makedirs(d,exist_ok=True); UA={'User-Agent':'Mozilla/5.0'}
def api(**k):
    k['format']='json'; return json.loads(urllib.request.urlopen(urllib.request.Request('https://marvelcinematicuniverse.fandom.com/api.php?'+urllib.parse.urlencode(k),headers=UA),timeout=25).read())
F=[]
for t in T:
    if t.startswith('?'):   # search file names
        r=api(action='query',list='search',srsearch=t[1:],srnamespace=6,srlimit=20); F+=[x['title'] for x in r['query']['search']]
    else:
        r=api(action='query',titles=t,redirects=1,generator='images',gimlimit=80); F+=[p['title'] for p in r.get('query',{}).get('pages',{}).values()]
F=[f for f in dict.fromkeys(F) if not re.search(r'logo|icon|poster|\.svg|\.gif|comics',f,re.I)]; U=[]
for i in range(0,len(F),40):
    r=api(action='query',titles='|'.join(F[i:i+40]),prop='imageinfo',iiprop='url|size',iiurlwidth=900)
    U+=[(p['title'],p['imageinfo'][0].get('thumburl') or p['imageinfo'][0]['url'],p['imageinfo'][0]['width'],p['imageinfo'][0]['height']) for p in r['query']['pages'].values() if 'imageinfo' in p]
U=[u for u in U if u[2]>u[3]*1.2 and u[2]>500][:m]
def g(i,u):
    try: open(f'{d}/{i:02d}.jpg','wb').write(urllib.request.urlopen(urllib.request.Request(u[1],headers=UA),timeout=15).read()); return 1
    except Exception as e: return 0
with cf.ThreadPoolExecutor(8) as p: k=sum(p.map(lambda a:g(*a),enumerate(U)))
print(n,len(F),len(U),k,[u[0][5:40] for u in U][:60])
