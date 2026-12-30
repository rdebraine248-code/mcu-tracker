# HYDRA's screens over S.H.I.E.L.D.'s page: python3 mockb.py OUT
import sys,base64,os,io,re
sys.path.insert(0,'/tmp/claude-0/s/012384828940/scratchpad/py')
import numpy as np
from PIL import Image
S='/tmp/claude-0/s/012384828940/scratchpad'; T='/home/user/mcu-tracker/mockup-data/themes/hydra/'; out=sys.argv[1]; h=open(S+'/hy/old.html').read(); V=[];tot=0
M=dict([('ch-%d'%i,'ch%d'%i) for i in range(1,12)]+[('ch-beyond-the-mcu','beyond'),('ch-the-spider-verse','spider'),('ch-the-fox-men','fox'),('ch-pruned-timelines','pruned'),('ch-incursions','incursion')])
def put(n,i,q):
    global tot
    b=io.BytesIO(); i.save(b,'WEBP',quality=q,method=6); tot+=len(b.getvalue()); V.append(f'--{n}:url("data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()}")')
r=np.random.default_rng(4)
for k,f in M.items():
    i=Image.open(f'{S}/hy/scr/{f}.png').convert('RGB'); put('hs-'+k,i,74)
    # scrambled: big cells, torn into bands that don't line up
    a=np.asarray(i.resize((98,38),Image.BOX)).astype(float); y=0
    while y<38: n=int(r.integers(1,5)); a[y:y+n]=np.roll(a[y:y+n],int(r.normal(0,16)),1)*r.uniform(.5,1.5); y+=n
    a=a*1.5*r.uniform(.45,1.25,a.shape[:2])[...,None]; o=np.repeat(np.repeat(np.clip(a,0,255).astype(np.uint8),12,0),12,1)[:450]; o[::6]=(o[::6]*.45).astype(np.uint8); o[1::6]=(o[1::6]*.45).astype(np.uint8); put('off-'+k,Image.fromarray(o),40)
D=re.search(r'HYDRA_D = "([^"]+)"',open(T+'../wakanda/cloth.js').read()).group(1)
svg=lambda b:'url("data:image/svg+xml;base64,'+base64.b64encode(b.encode()).decode()+'")'
V.append('--hs-mark:'+svg(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><filter id="g" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="1.5"/></filter></defs><path d="{D}" fill="none" stroke="#FF2A1C" stroke-width="1.5" filter="url(#g)" opacity=".9"/><path d="{D}" fill="rgba(255,42,28,.07)" stroke="#FF6A58" stroke-width=".62" stroke-linejoin="round"/></svg>'))
css=open(T+'insight.css').read(); js=open(T+'insight.js').read(); themes='mystic|tva|hydra|wakanda'
tail=f'<style>:root{{{";".join(V)}}}\n{css}</style><script>(()=>{{const H=document.documentElement,f=()=>H.classList.toggle("insight",!/\\b({themes})\\b/.test(H.className.replace("insight","")));f();new MutationObserver(f).observe(H,{{attributes:true,attributeFilter:["class"]}});}})();</script><script>{js}</script>'
i=h.rindex('</body>') if '</body>' in h else len(h); open(out,'w').write(h[:i]+tail+h[i:]); print('pictures',round(tot/1024),'KB')
