# One theme's own files, ready to go into a build: piece('hydra') gives what's added to the page after the app
import os,json,base64,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'mystic/skin')); from port import port; from flat import flat
r=lambda f: open(os.path.join(H,f),encoding='utf-8').read(); b=lambda f,m: f'data:{m};base64,'+base64.b64encode(open(os.path.join(H,f),'rb').read()).decode()
def imgs(d): return {f[:-5]:b(os.path.join(d,f),'image/'+f[-4:]) for f in sorted(os.listdir(os.path.join(H,d))) if f.endswith(('.webp','.avif'))}
def faces(d,L,k): return f'<style data-{k}f>'+''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:normal;font-display:block;src:url({b(d+'/faces/'+f,'font/woff2')}) format('woff2')}}" for n,w,f in L)+'</style>\n'
T={'hydra':dict(const='HYDRA',ground=lambda: '',faces=[],pics='art/pic',js=['mark.js','hydra.js','ward.js','net.js','boot.js','first.js','../lines/hydra.js']),
 'wakanda':dict(const='WAKANDA',ground=lambda: port('wakanda',"'Nova Cut',Georgia,serif","'Reem Kufi',system-ui,sans-serif",.98,.84,'0'),
  faces=[('Megrim',400,'megrim-latin-400-normal.woff2'),('Nova Cut',400,'nova-cut-latin-400-normal.woff2'),('Reem Kufi',400,'reem-kufi-latin-400-normal.woff2'),('Reem Kufi',600,'reem-kufi-latin-600-normal.woff2')],js=['cloth.js','cloth2.js','pages.js','dock.js','bead.js','sand.js','wakanda.js','ward.js','net.js','boot.js','first.js','../lines/wakanda.js']),
 'ff':dict(const='FFOUR',ground=lambda: '',faces=[('Jost',300,'jost-latin-300-normal.woff2'),('Jost',500,'jost-latin-500-normal.woff2'),('Jost',600,'jost-latin-600-normal.woff2'),('Jersey 10',400,'jersey10.woff2')],pics='art/pic',js=['ff.js','ward.js','net.js','boot.js','first.js','../lines/ff.js']),
 # a draft (31 December 2026): not in split.py's list, so it's in no build; wanda/draft.py makes a file of it to try on
 'wanda':dict(const='WANDA',ground=lambda: '',faces=[('Gloock',400,'gloock-latin-400-normal.woff2'),('Marcellus',400,'marcellus-latin-400-normal.woff2')],js=['wanda.js']),
 'wandatv':dict(const='WANDATV',ground=lambda: '',faces=[('Yellowtail',400,'yellowtail-latin-400-normal.woff2'),('Fontdiner Swanky',400,'fontdiner-swanky-latin-400-normal.woff2'),('Caprasimo',400,'caprasimo-latin-400-normal.woff2'),('Playball',400,'playball-latin-400-normal.woff2'),('Knewave',400,'knewave-latin-400-normal.woff2'),('Cutive',400,'cutive-latin-400-normal.woff2'),('Josefin Sans',400,'josefin-sans-latin-400-normal.woff2'),('Josefin Sans',600,'josefin-sans-latin-600-normal.woff2')],js=['wandatv.js','open.js'])}
def piece(k):
    t=T[k]; D=os.path.join(H,k); p=os.path.join(k,t.get('pics','art/photos')); j=lambda o: json.dumps(o,separators=(',',':')); off=', HYDRA_OFF = '+r('hydra/art/off.json') if k=='hydra' else ', WANDA_THINGS = '+r('wanda/art/things.json') if k=='wanda' else ', WANDATV_SETS = '+r('wandatv/art/sets.json') if k=='wandatv' else ''
    return faces(k,t['faces'],k)+f'<script type="text/plain" id="{k}css">'+flat(t['ground']()+r(k+'/'+k+'.css'))+f"</script>\n<script>const {t['const']}_ART = {j(imgs(k+'/art'))}, {t['const']}_PICS = {j(imgs(p) if os.path.isdir(os.path.join(H,p)) else {})}{off};</script>\n"+''.join('<script>'+r(k+'/'+f)+'</script>\n' for f in t['js'] if os.path.exists(os.path.join(D,f)))
# what every theme stands on, and what's Mystic Arts' alone (skin/build.py puts them all in one page; split.py makes a file of each)
PAGEJS=['paint.js','eggs.js'];   # what the eggs paint of a page: S.H.I.E.L.D. needs it as much as the others, so it's in the app's own page
KITJS=['grow.js','tune.js','mystic/skin/marks.js','mystic/skin/ink.js','kit.js']; MYJS=['mystic/book.js','mystic/seal.js']+['mystic/skin/'+f+'.js' for f in ('burn','skin','ward','boxes','net','pages','quill','atlas','spell','cast','boot','first')]+['lines/mystic.js']
def mystic():
    A={k:v for k,v in imgs('mystic/art/done').items() if not __import__('re').match(r'leaf-[bdefgj]$',k)}; j=lambda o: json.dumps(o,separators=(',',':'))
    return '<style data-my data-myf>'+r('mystic/fonts.css')+'</style>\n<style data-my data-myf>'+r('mystic/skin/runes.css')+'</style>\n<script type="text/plain" id="myscss">'+flat(r('mystic/skin/skin.css')+r('mystic/skin/pages.css')+r('mystic/skin/boxes.css'))+'</script>\n<script>const MYART = '+j(A)+', MYPLATES = '+j(imgs('mystic/spells/done'))+', MYINKS = '+j(json.loads(r('mystic/spells/inks.json')))+';</script>\n'+''.join('<script>'+r(f)+'</script>\n' for f in MYJS)
if __name__=='__main__': s=piece(sys.argv[1]); print(len(s))
