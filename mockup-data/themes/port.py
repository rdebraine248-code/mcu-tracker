# The groundwork of a theme's style sheet: port(cls, ...) reads tva/tva.css, the one sheet that names every part of every page, and writes the same rules for another theme with its own type, sizes and colors
# (every color becomes one of the theme's own variables, so a part that lies on paper can be told so once). What was drawn for the TemPad alone is left out: the boxes, the dock, the pop-ups, the frame, the opening of new
# places, the open box's picture. The theme's own sheet is laid over this one.
#   variables it leaves for the theme: --bk ground, --bk2 a deeper one, --ground a page's background, --ink text, --a names, --hi bright, --o lines and labels, --mute quiet text, --line faint lines, --red, --redt, --sel what's
#   picked, --on text on it, --pat stripes, --pro progress (lit), --dots static
import re,os
H=os.path.dirname(os.path.abspath(__file__))
SKIP=re.compile(r'\.tp[tekcilrpvsy]\b|\.tpr1|\.tpc1|\.tpk|#tpf|#tpb|#dock|#toast|\.tpg|\.tpln|\.tphl|\.tpbar|\.tphot|\.tpcur|tphid|\.tpo\b|\.tpo-|data-th="tva"|\.cv\b|^html\.tva$|^\.tva body|\.atl-pin|\.atl-map|\.stonebar|\.tl-list::|::selection|\.askbox|\.gcard|\.op-in|\.dcover|\.gbtns|\.cp-ph|\.cx-stage|\.cx-big|\.cx-obj|\.cx-gl|\.tile|^html\.tva\.tva')   # (html.tva.tva: the TVA's alone)
COL={'#0C0704':'--bk','#0A0603':'--bk','#050201':'--bk','#120904':'--bk2','#130A05':'--bk2','#160C06':'--bk2','#1A0D04':'--bk2','#2C1607':'--bk2','#170A02':'--on','#170402':'--on','#160A02':'--on','#5A3012':'--line','#7A431C':'--line','#7A4218':'--line','#6A3A18':'--line','#4A2810':'--line',
 '#C8812F':'--mute','#9A5A24':'--mute','#C07A34':'--mute','#D08A40':'--mute','#D98A3A':'--mute','#A9622B':'--line','#A9703A':'--mute','#8F5A2A':'--mute','#E0994A':'--mute','#FFB24E':'--a','#FFC46E':'--a','#FFB653':'--a','#FFC67A':'--a','#FFA63D':'--a','#FFD59A':'--hi','#FFF0D0':'--hi','#FFE3B0':'--hi','#FFE3B8':'--hi',
 '#FF4630':'--red','#D93A24':'--red','#FF5A40':'--red','#FF7A5A':'--redt','#FF9A86':'--redt','#C8702A':'--o','#B4591A':'--o','#C6BCD8':'--ink'}
def rules(css):   # (selector, body) and whole @blocks, in order
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S); i=0; o=[]
    while True:
        j=css.find('{',i)
        if j<0: return o
        s=css[i:j].strip(); d=1; k=j+1
        while d: d+={'{':1,'}':-1}.get(css[k],0); k+=1
        o.append((s,css[j+1:k-1])); i=k
def split(s):
    o=[]; d=0; w=''
    for c in s:
        d+=c in '(['; d-=c in ')]'
        if c==',' and not d: o.append(w.strip()); w=''
        else: w+=c
    return o+[w.strip()]
def port(cls,head,body,hz,bz,track='0',hw=400,bw=400):
    n=lambda v,k: ('%.1f'%(float(v)*k)).rstrip('0').rstrip('.')
    def decl(b):
        b=re.sub(r'font:\s*400 ([\d.]+)px(/[\d.]+(?:px)?)? Workbench(?:,VT323)?,monospace',lambda m: f'font:{hw} {n(m[1],hz)}px{m[2] or ""} {head}',b)
        b=re.sub(r'font:\s*400 ([\d.]+)px(/[\d.]+(?:px)?)? VT323,monospace',lambda m: f'font:{bw} {n(m[1],bz)}px{m[2] or ""} {body}',b)
        b=re.sub(r'font:\s*400 min\(([\d.]+)px,([\d.]+)vw\)(/[\d.]+)? VT323,monospace',lambda m: f'font:{bw} min({n(m[1],bz)}px,{n(m[2],bz)}vw){m[3] or ""} {body}',b)
        b=re.sub(r'font:\s*400 calc\(var\(--nf,13px\) \* 1\.32\) VT323,monospace',f'font:{bw} calc(var(--nf,13px) * {n(1.32,bz)}) {body}',b)
        b=b.replace('font-family:Workbench,VT323,monospace','font-family:'+head).replace('font-family:VT323,monospace','font-family:'+body); b=re.sub(r'font-size:([\d.]+)px',lambda m: f'font-size:{n(m[1],bz)}px',b)
        b=re.sub(r'letter-spacing:0\b','letter-spacing:'+track,b)
        b=b.replace('background:var(--tp-grid) 0 0/22px 22px fixed, #0C0704','background:var(--ground)').replace('background:var(--tp-grid) 0 0/22px 22px, #0C0704','background:var(--ground)')
        b=b.replace('background:var(--a)','background:var(--sel)').replace('var(--tp-haz)','var(--pro)').replace('var(--tp-hazd)','var(--pat)').replace('var(--tp-snow)','var(--dots)').replace('var(--tp-st)','var(--dots)').replace('var(--tp-em)','var(--dots)')
        b=re.sub(r'(text-shadow|box-shadow):([^;]*?)rgba\(2[25][45],1[0-9]{2},[0-9]+,[\d.]+\)([^;!]*)',r'\1:none',b); b=re.sub(r'(text-shadow|box-shadow):[^;!]*#FF8A2A[^;!]*',r'\1:none',b); b=re.sub(r'text-shadow:0 0 \d+px #0C0704[^;!]*','text-shadow:none',b)
        b=re.sub(r'#[0-9A-Fa-f]{6}\b',lambda m: f'var({COL[m[0].upper()]})' if m[0].upper() in COL else m[0],b); b=re.sub(r'rgba\((?:224,127,44|232,130,44|196,110,40),([\d.]+)\)','var(--line)',b); return b
    out=[]
    def one(s,b):
        if s.startswith('@keyframes') or s.startswith('@property'): return ''
        if s.startswith('@media'):
            if 'orientation' in s or 'reduced' in s: return ''
            t=''.join(one(*r) for r in rules(b)); return f'{s}{{{t}}}' if t else ''
        S=[x for x in split(s) if not SKIP.search(x)]
        if not S: return ''
        return ','.join(re.sub(r'\bhtml\.tva\b','html.'+cls,re.sub(r'(?<![\w-])\.tva\b','html.'+cls,x)) for x in S)+'{'+decl(b).strip()+'}\n'
    for s,b in rules(open(os.path.join(H,'tva/tva.css'),encoding='utf-8').read()): out.append(one(s,b))
    t=''.join(out); left=set(re.findall(r'--tp-\w+',t)); return re.sub(r'var\(--tp-\w+\)','none',t) if left else t
if __name__=='__main__':
    t=port('hydra','SE,serif','CP,monospace',.98,.78,'-.4px'); print(len(t)); print(t[:3000]); print(sorted(set(re.findall(r'#[0-9A-Fa-f]{6}',t))))
