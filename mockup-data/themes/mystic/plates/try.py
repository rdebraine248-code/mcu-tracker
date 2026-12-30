# the pictures put over the real page's boxes, to look at before they're wired in: python3 try.py OUT.js id...
import sys,base64,json,re,os
H=os.path.dirname(os.path.abspath(__file__)); I=json.load(open(H+'/inks.json')); o=''
for i in sys.argv[2:]:
    g,k,s,two=I[i]; b=base64.b64encode(open(f'{H}/out/{i}.webp','rb').read()).decode(); T=f'.mystic .tile.sp[data-id="{i}"]'
    o+=f'''{T} :is(.lf,.mk){{display:none}} {T}{{background:url(data:image/webp;base64,{b}) center/cover,{g} !important}} {T}::before{{content:"" !important;position:absolute;inset:3px;border:.7px solid rgba(240,206,130,.5);z-index:2;pointer-events:none;background:none}}
{T} .tbody{{left:19px;right:auto;top:auto;bottom:14px;background:none;box-shadow:none;padding:0;gap:2px;z-index:3;max-width:{178 if two else 240}px}} {T} h2,{T} h2 *{{font-size:26px !important;color:{k} !important;text-shadow:0 0 2px {g},0 1px 3px {g},0 0 8px {g} !important;text-wrap:balance}} {T} :is(.rub,.cnt){{color:{s};text-shadow:0 0 3px {g},0 0 6px {g}}}\n'''
open(sys.argv[1],'w').write('(()=>{const s=document.createElement("style");s.textContent=`'+o+'`;document.head.appendChild(s)})();')
