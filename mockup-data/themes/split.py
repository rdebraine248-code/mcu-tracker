# The themes as files of their own, so the app's page carries only the list and what S.H.I.E.L.D. calls things: python3 -I split.py BASE.html OUTDIR [draft]
#   BASE   the app (out/mainroot/index.html for the real one, out/datapad-test.html for the test app)
#   OUT    index.html, doors.<hash>.js and doors-<theme>.<hash>.js (the doors behind the bar code), kit.<hash>.js (what every theme stands on), t-<theme>.<hash>.js, dock-<theme>.<hash>.webp. A theme's file is asked for the first time it's worn (switch.js); sw.js keeps it
import sys,os,re,json,hashlib,shutil,importlib.util
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'mystic/skin'))
def mod(n,p): s=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
P=mod('tp',H+'/pieces.py'); TV=mod('tvap',H+'/tva/pieces.py'); r=P.r; BASE,OUT=sys.argv[1:3]; DRAFT='draft' in sys.argv[3:]; WEAR=os.environ.get('WEAR','hydra')
def pack(html):   # a run of <style> and <script> as one script that puts them where they'd have been
    o=['(() => { const put = (t, A, s) => { const e = document.createElement(t); Object.entries(A).forEach(([k, v]) => e.setAttribute(k, v)); e.textContent = s; document.head.appendChild(e); };']; js=[]
    for m in re.finditer(r'<(style|script)([^>]*)>(.*?)</\1>',html,re.S):
        t,a,b=m.groups(); A={k:v or '' for k,v in re.findall(r'([\w-]+)(?:="([^"]*)")?',a)}
        if t=='script' and A.get('type')!='text/plain': js.append(b); continue
        o.append('put('+json.dumps(t)+', '+json.dumps(A)+', '+json.dumps(b,ensure_ascii=False)+');')
    return '\n'.join(o)+' })();\n'+'\n'.join(js)
os.makedirs(OUT,exist_ok=True)
for f in os.listdir(OUT):
    if re.match(r'(kit|doors(?:-[a-z]+)?|t-[a-z]+|dock-[a-z]+|mand-[a-z]+|page-[a-z]+)\.[0-9a-f]{12}\.(js|webp)$',f): os.remove(os.path.join(OUT,f))
def save(n,ext,b): b=b if isinstance(b,bytes) else b.encode(); f=n+'.'+hashlib.sha256(b).hexdigest()[:12]+ext; open(os.path.join(OUT,f),'wb').write(b); print(f,len(b)); return f
ALL={'hydra':lambda:P.piece('hydra'),'mystic':P.mystic,'wakanda':lambda:P.piece('wakanda'),'tva':TV.pieces,'ff':lambda:P.piece('ff')}
PACK={'kit':save('kit','.js','\n'.join(r(f) for f in P.KITJS))}; PACK.update({k:save('t-'+k,'.js',pack(f())) for k,f in ALL.items()})
DP=mod('doorsp',os.path.join(H,'../doors/pack.py')); DOORS={'core':save('doors','.js',DP.core()),**{t:save('doors-'+t,'.js',DP.show(t)) for t in DP.THEMES}}
DOCK={k:save('dock-'+k,'.webp',open(H+'/docks/'+k+'.webp','rb').read()) for k in ['shield']+list(ALL)}
PAGE={k:save('page-'+k,'.webp',open(H+'/pages/'+k+'.webp','rb').read()) for k in ['shield']+list(ALL)}   # what the theme screen shows of each (first.js; pages/shots.js takes them)
MAND={k:save('mand-'+k,'.webp',open(H+'/../mandarin/'+k+'.webp','rb').read()) for k in ('pic','back','boom','mon','chair','slate','stick')}   # the Mandarin's picture and the film set round it (mandarin/pack.py)
s=open(BASE,encoding='utf-8').read(); head='<script>try { '
if DRAFT:
    B=r('mystic/skin/build.py'); i=B.index("'\''<style>#tbNote") if "'\''<style>#tbNote" in B else B.index("<style>#tbNote"); seed=B[B.index('<style>#tbNote'):B.index("{ const k = JSON.parse(localStorage.getItem(K)).theme;")]
    ones='{ '+', '.join(k+': 1' for k in ALL)+' }'; T='<title>Datapad Test Build</title>'; assert s.count(T)==1
    s=s.replace(T,'<title>Themes</title><meta name="claude:search" content="A working draft of five themes for a watch tracker: the same app as a red HYDRA datapad, a book of spells, Wakandan black glass and silver, an amber screen from the TVA, and a cream 1960s console with blue picture tubes.">'+seed.replace('%WEAR%',WEAR).replace('%ONES%',ones)+'} catch (e) {}</script>')
    M='const MOCK = true;'; assert s.count(M)==1; s=s.replace(M,'const MOCK = false;'); Z='{ const S = state.stones = state.stones || {}; STONES.forEach(st => { S[st.id] = 1; }); }'; assert s.count(Z)==1; s=s.replace(Z,'if (state.draft === 1) '+Z)
hook='<script>try { const k = JSON.parse(localStorage.getItem("mcu-watch-tracker-v1") || "{}").theme; if (k && k !== "shield") window.bootSkin = t => { if (!window.skinOn) GATE.t = 0; else THEMES.skin(k).boot(t); }; } catch (e) {}</script>'
i=s.index('</title>')+8 if not DRAFT else s.index('</script>',s.index('<title>Themes</title>'))+9; s=s[:i]+hook+s[i:]
way=''
if DRAFT: B=r('mystic/skin/build.py'); a=B.index("(async () => { if (state.draft === 1)"); b=B.index("  { const k = THEMES.now(), T = %OBJS%[k];"); way=B[a:b]; c=B.index("if (state.draft === 2) {",b); d=B.index("THEMES.start(); })();",c); way+='  '+B[c:d]+'THEMES.launch(); })();'
else: way='THEMES.launch();'
# S.H.I.E.L.D. as its own film screens (owner, 1 January 2027: "The shield theme can be pushed"): the glass every page shares, History's screen, the Atlas's map, the other pages, the Network's (a page in a frame, so its parts are handed to it)
GLASSCSS=['screen/glass.css','screen/atlas.css','screen/pages.css']; GLASSJS=['ward.js','screen/glass.js','screen/ward.js',None,'screen/atlas.js','screen/pages.js','screen/eggs.js','screen/boot.js','lines/scene.js','lines/shield.js']
tag=lambda x: '<script>'+x+'</script>\n'; net='GLASS.netcss = '+json.dumps(r('screen/net.css'))+'; GLASS.netjs = '+json.dumps(r('screen/net.js'))+';'
add='<style>'+r('story.css')+''.join(r(f) for f in GLASSCSS)+r('switch.css')+r('first.css')+'</style>\n'+tag('window.THPACK = '+json.dumps(PACK)+'; window.THDOCK = '+json.dumps(DOCK)+'; window.THPAGE = '+json.dumps(PAGE)+'; window.THDOORS = '+json.dumps(DOORS)+'; window.THMAND = '+json.dumps(MAND)+';')+''.join(tag(r(f)) for f in P.PAGEJS)+tag(r('story.js'))+''.join(tag(r(f) if f else net) for f in GLASSJS)+tag(r('switch.js'))+tag(r('first.js'))+tag(way)
k=s.rindex('</body>') if '</body>' in s else len(s); s=s[:k]+add+s[k:]
if not s.lstrip().lower().startswith('<!doctype'): s='<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'+s+('' if s.rstrip().endswith('</html>') else '</html>')
open(os.path.join(OUT,'index.html'),'w',encoding='utf-8').write(s); print('index.html',len(s.encode()))
