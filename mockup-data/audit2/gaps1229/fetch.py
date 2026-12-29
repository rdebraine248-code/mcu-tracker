import json,urllib.request,urllib.parse,time,os,re,sys
S='/tmp/claude-0/s/012384828940/scratchpad/acc/'
T=[t['t'] for t in json.load(open(S+'dump.json'))['T']]
API='https://marvelcinematicuniverse.fandom.com/api.php'
def get(q):
    for i in range(4):
        try:
            r=urllib.request.Request(API+'?'+urllib.parse.urlencode({**q,'format':'json'}),headers={'User-Agent':'research/1.0'}); return json.load(urllib.request.urlopen(r,timeout=30))
        except Exception as e: err=e; time.sleep(3*(i+1))
    print('X',q,err); return {}
fix={'Thor: The Dark World':'Thor: The Dark World'}
def cand(t):
    b=re.sub(r' S(\d+)(–S\d+)?$','',t); m=re.search(r' S(\d+)$',t)
    if m: return [f'{b}/Season {["","One","Two","Three","Four","Five","Six","Seven"][int(m[1])]}', f'{b}/Season One', b]
    return [t+' (film)', t]
out={}
for t in T:
    f=S+'wiki/'+re.sub(r'[^\w]+','_',t)+'.txt'
    if os.path.exists(f): continue
    for c in cand(t):
        d=get({'action':'query','prop':'revisions','rvprop':'content','rvslots':'main','titles':c,'redirects':1}); time.sleep(.4)
        pg=list(d.get('query',{}).get('pages',{}).values())
        if pg and 'revisions' in pg[0]:
            x=pg[0]['revisions'][0]['slots']['main']['*']
            if len(x)>1500: open(f,'w').write(c+' => '+pg[0]['title']+'\n'+x); print(t,'<-',pg[0]['title'],len(x),'Appearances' in x,flush=True); break
    else: print('NONE',t,flush=True)
