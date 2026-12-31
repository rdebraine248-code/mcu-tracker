# pack.sh globe|marks : the draft as one script on the live app
cd "$(dirname "$0")"; python3 -I - $1 <<'PY'
import json,sys
k=sys.argv[1]; css=open({'globe':'history.css','marks':'marks.css'}[k]).read(); js=open({'globe':'globe.js','marks':'marks.js'}[k]).read()
open('/tmp/history-pre-'+k+'.js','w').write("{ const s = document.createElement('style'); s.textContent = "+json.dumps(css)+"; document.head.append(s); }\n"+js+("\nwindow.GLOBE = GLOBE;" if k=='globe' else '')+"\nrenderAll();")
PY
