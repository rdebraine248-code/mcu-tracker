# One theme's own files, ready to go into a build: piece('hydra') gives what's added to the page after the app
import os,json,base64,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'mystic/skin')); from port import port; from flat import flat
r=lambda f: open(os.path.join(H,f),encoding='utf-8').read(); b=lambda f,m: f'data:{m};base64,'+base64.b64encode(open(os.path.join(H,f),'rb').read()).decode()
def imgs(d): return {f[:-5]:b(os.path.join(d,f),'image/'+f[-4:]) for f in sorted(os.listdir(os.path.join(H,d))) if f.endswith(('.webp','.avif'))}
def faces(d,L,k): return f'<style data-{k}f>'+''.join(f"@font-face{{font-family:'{n}';font-weight:{w};font-style:normal;font-display:block;src:url({b(d+'/faces/'+f,'font/woff2')}) format('woff2')}}" for n,w,f in L)+'</style>\n'
T={'hydra':dict(const='HYDRA',ground=lambda: port('hydra',"'Special Elite','Courier New',serif","'Courier Prime','Courier New',monospace",.93,.77,'-.3px'),
  faces=[('League Gothic',400,'league-gothic-latin-400-normal.woff2'),('Special Elite',400,'special-elite-latin-400-normal.woff2'),('Courier Prime',400,'courier-prime-latin-400-normal.woff2'),('Courier Prime',700,'courier-prime-latin-700-normal.woff2'),('Overpass Mono',700,'overpass-mono-latin-700-normal.woff2'),('Covered By Your Grace',400,'covered-by-your-grace-latin-400-normal.woff2'),('Old Standard TT',700,'old-standard-tt-latin-700-normal.woff2')],js=['posters.js','posters2.js','hydra.js','net.js','boot.js']),
 'wakanda':dict(const='WAKANDA',ground=lambda: port('wakanda',"'Nova Cut',Georgia,serif","'Reem Kufi',system-ui,sans-serif",.98,.84,'0'),
  faces=[('Megrim',400,'megrim-latin-400-normal.woff2'),('Nova Cut',400,'nova-cut-latin-400-normal.woff2'),('Reem Kufi',400,'reem-kufi-latin-400-normal.woff2'),('Reem Kufi',600,'reem-kufi-latin-600-normal.woff2')],js=['cloth.js','cloth2.js','dock.js','bead.js','wakanda.js','net.js','boot.js'])}
def piece(k):
    t=T[k]; D=os.path.join(H,k); p=os.path.join(k,'art/photos'); j=lambda o: json.dumps(o,separators=(',',':'))
    return faces(k,t['faces'],k)+f'<script type="text/plain" id="{k}css">'+flat(t['ground']()+r(k+'/'+k+'.css'))+f"</script>\n<script>const {t['const']}_ART = {j(imgs(k+'/art'))}, {t['const']}_PICS = {j(imgs(p) if os.path.isdir(os.path.join(H,p)) else {})};</script>\n"+''.join('<script>'+r(k+'/'+f)+'</script>\n' for f in t['js'] if os.path.exists(os.path.join(D,f)))
if __name__=='__main__': s=piece(sys.argv[1]); print(len(s))
