# pack.sh : the draft as one script on the live app
cd "$(dirname "$0")"; python3 -I - <<'PY'
import json
css=open('history.css').read(); js=open('globe.js').read()
open('/tmp/history-pre-globe.js','w').write("{ const s = document.createElement('style'); s.textContent = "+json.dumps(css)+"; document.head.append(s); }\n"+js+"\nwindow.GLOBE = GLOBE;\nrenderAll();")
PY
