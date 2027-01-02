# the TVA theme's own files, ready to go into a build: pieces() gives what's added to the page after the app
import os,json,base64
H=os.path.dirname(os.path.abspath(__file__)); r=lambda f: open(os.path.join(H,f),encoding='utf-8').read()
def pieces():
    w='data:image/webp;base64,'+base64.b64encode(open(os.path.join(H,'walnut.webp'),'rb').read()).decode()
    F={f[:-5]:'data:image/webp;base64,'+base64.b64encode(open(os.path.join(H,'film',f),'rb').read()).decode() for f in sorted(os.listdir(os.path.join(H,'film')))}
    return '<style data-tpf>'+r('fonts.css')+'</style>\n<script type="text/plain" id="tvacss">'+r('tva.css')+'</script>\n<script>const TVA_WALNUT = "'+w+'", TVA_FILM = '+json.dumps(F,separators=(',',':'))+';</script>\n'+''.join('<script>'+r(f)+'</script>\n' for f in ('fuzz.js','tva.js','film.js','ward.js','hud.js','type.js','map.js','paths.js','net.js','boot.js','first.js','../lines/tva.js','../msgs/tva.js'))
