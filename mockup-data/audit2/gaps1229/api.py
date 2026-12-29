import json,urllib.request,urllib.parse,time
def api(q,site='marvelcinematicuniverse'):
    err=None
    for i in range(5):
        try:
            r=urllib.request.Request(f'https://{site}.fandom.com/api.php?'+urllib.parse.urlencode({**q,'format':'json'}),headers={'User-Agent':'research/1.0'}); return json.load(urllib.request.urlopen(r,timeout=40))
        except Exception as e: err=e; time.sleep(4*(i+1))
    print('X',str(q)[:100],err); return {}
def pages(L,site='marvelcinematicuniverse'):
    out={}
    for i in range(0,len(L),20):
        c={}
        while True:
            d=api({'action':'query','prop':'revisions','rvprop':'content','rvslots':'main','titles':'|'.join(L[i:i+20]),'redirects':1,**c},site); time.sleep(.5)
            for p in d.get('query',{}).get('pages',{}).values():
                if 'revisions' in p: out[p['title']]=p['revisions'][0]['slots']['main']['*']
            if 'continue' in d: c=d['continue']
            else: break
    return out
def cat(c,site='marvelcinematicuniverse'):
    out=[];k={}
    while True:
        d=api({'action':'query','list':'categorymembers','cmtitle':'Category:'+c,'cmlimit':500,**k},site); time.sleep(.4)
        out+=[(m['ns'],m['title']) for m in d.get('query',{}).get('categorymembers',[])]
        if 'continue' in d: k=d['continue']
        else: return out
