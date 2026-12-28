import re,json,sys
A=open('../../../index.html',encoding='utf8').read()
i=A.index('EMBLEMS = {')+10; E=json.JSONDecoder().raw_decode(A[i:])[0]
EM={k:E[k] for k in('avengers','spider','agamotto')}
import base64
fonts="@font-face{font-family:Anton;src:url(data:font/woff2;base64,"+base64.b64encode(open('anton.woff2','rb').read()).decode()+") format('woff2')}"
def svg(k):
    d='';o=''
    for i,l in enumerate(E[k]['l']):
        g=l.get('b','#fff'); n=f'{k}{i}'
        if 'gradient' in g:
            st=''.join(f'<stop offset="{p}%" stop-color="{c}"/>' for c,p in re.findall(r'(#[0-9A-Fa-f]{6}) (\d+)%',g))
            d+=f'<radialGradient id="{n}" cx=".4" cy=".36">{st}</radialGradient>' if g.startswith('radial') else f'<linearGradient id="{n}" x1=".25" y1="0" x2=".75" y2="1">{st}</linearGradient>'; g=f'url(#{n})'
        o+=f'<path d="{l["d"]}" fill="{g}" fill-rule="evenodd"/>'
    return f'<svg viewBox="0 0 64 64" aria-hidden="true"><defs>{d}</defs>{o}</svg>'
css='''*{box-sizing:border-box;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}html,body{margin:0;height:100%;background:#0B1220;overflow:hidden;overscroll-behavior:none}
canvas{position:fixed;inset:0;width:100vw;height:100vh;height:100dvh;touch-action:none;display:block}h1{position:fixed;left:20px;top:calc(env(safe-area-inset-top,0px) + 6px);margin:0;font:400 28px/1.25 Anton,Impact,sans-serif;text-transform:uppercase;letter-spacing:.01em;color:#F4F8FF;text-shadow:0 0 18px rgba(10,16,30,.55),0 1px 2px rgba(10,16,30,.5);pointer-events:none}
.hs{position:fixed;left:0;right:0;bottom:calc(env(safe-area-inset-bottom,0px) + 20px);display:flex;justify-content:center;gap:18px;pointer-events:none}.hs button{pointer-events:auto;appearance:none;width:60px;height:60px;border-radius:50%;padding:12px;border:1px solid rgba(255,255,255,.28);background:rgba(9,14,26,.50);cursor:pointer;transition:border-color .3s,background .3s,transform .3s,box-shadow .3s;transform:scale(.88)}.hs button svg{width:100%;height:100%;display:block;opacity:.72;transition:opacity .3s}.hs button[aria-pressed=true]{transform:none;border-color:var(--k);background:rgba(9,14,26,.72);box-shadow:0 0 0 3px rgba(9,14,26,.35),0 0 22px -4px var(--k)}.hs button[aria-pressed=true] svg{opacity:1}.hs button:focus-visible{outline:2px solid #fff;outline-offset:3px}
#ring{position:fixed;left:-26px;top:-26px;width:52px;height:52px;border-radius:50%;border:2px solid #fff;background:rgba(255,255,255,.16);opacity:0;pointer-events:none;transition:opacity .16s}#boot{position:fixed;inset:0;background:#0B1220;transition:opacity 1s;pointer-events:none}#no{position:fixed;left:20px;top:60px;color:#9FB0C8;font:16px/1.4 sans-serif}
@media (orientation:landscape) and (max-height:540px){.hs{left:auto;right:calc(env(safe-area-inset-right,0px) + 20px);bottom:0;top:0;flex-direction:column;align-items:center}}'''
b64=open('../city.b64').read(); js='\n'.join(open(f).read() for f in('city.js','gl.js','main.js','play.js'))
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover,user-scalable=no"><title>New York</title><meta name="claude:search" content="A playable 3D New York, built from the real building footprints of Midtown Manhattan. Pick Spider-Man to swing down 42nd Street at sunset with one finger, or Doctor Strange to fold the city overhead like the Mirror Dimension. Full-screen first-person view with two round hero buttons; it plays itself until touched. A web-swinging and city-bending toy."><style>{fonts}{css}</style></head><body data-m="s"><canvas id="c" role="img" aria-label="Midtown Manhattan at sunset"></canvas><h1>New York</h1><div class="hs"><button data-m="s" aria-pressed="true" aria-label="Spider-Man" style="--k:#E5484D">{svg('spider')}</button><button data-m="d" aria-pressed="false" aria-label="Doctor Strange" style="--k:#F0A24A">{svg('agamotto')}</button></div><div id="ring"></div><div id="boot"></div>
<script>(()=>{{{js}
const EMB={json.dumps(EM)};
boot("{b64}",EMB).then(()=>{{window.__t=tick;window.__s=S;window.__d=D;window.__pick=pick;window.__F=F;window.__cam=cam;window.__shade=()=>shade;window.__g=G;window.__st=()=>({{Fo:Fo.slice(),Kn,bot,mode,on:F.on}});window.__bot=v=>bot=v;window.__H=Hat;window.__ready=1;document.getElementById('boot').style.opacity=0;requestAnimationFrame(loop)}}).catch(e=>{{window.__err=String(e);document.getElementById('no')||document.body.insertAdjacentHTML('beforeend','<p id="no">No signal.</p>');document.getElementById('boot').remove()}});
}})()</script></body></html>'''
open('../ny.html','w',encoding='utf8').write(html); print(len(html))
