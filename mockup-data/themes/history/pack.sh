cd "$(dirname "$0")"; python3 -I - <<'PY'
import json,os
c=open('history.css').read(); g=open('globe.js').read(); b='bridge.webp'
import base64
if os.path.exists(b): c+='\nhtml{--bridge:url("data:image/webp;base64,'+base64.b64encode(open(b,'rb').read()).decode()+'")}'
open('/tmp/history-pre.js','w').write("(() => { for (const q of [...document.styleSheets].filter(q => { try { return q.cssRules; } catch (e) { return 0; } })) for (let i = q.cssRules.length; i--;) if (/^html:not\\(\\.tva\\):not\\(\\.mystic\\).*(timeline|\\.tl)/.test(q.cssRules[i].selectorText || '')) q.deleteRule(i); const s = document.createElement('style'); s.textContent = "+json.dumps(c)+"; document.head.append(s); })();\n"+g+"\nObject.defineProperty(LANES.main, 'c', { get: () => STORY.on() === 'shield' ? '#F2A23C' : '#FFB347', set() { } }); window.GLOBE = GLOBE; renderAll();")
PY
