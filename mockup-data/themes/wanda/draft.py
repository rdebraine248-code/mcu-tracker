# The draft as one file to put on the app's page: python3 -I draft.py OUT.js   (the kit first, then the theme; shot.js wears it)
import sys, os, re, json
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H); import pieces as P
o = ['(() => { const put = (t, A, s) => { const e = document.createElement(t); Object.entries(A).forEach(([k, v]) => e.setAttribute(k, v)); e.textContent = s; document.head.appendChild(e); };']; js = [P.r(f) for f in P.KITJS]
for t, a, b in re.findall(r'<(style|script)([^>]*)>(.*?)</\1>', P.piece(sys.argv[2] if len(sys.argv) > 2 else 'wanda'), re.S):
    A = {k: v or '' for k, v in re.findall(r'([\w-]+)(?:="([^"]*)")?', a)}
    if t == 'script' and A.get('type') != 'text/plain': js.append(b)
    else: o.append(f'put({json.dumps(t)}, {json.dumps(A)}, {json.dumps(b, ensure_ascii=False)});')
open(sys.argv[1], 'w').write('\n'.join(o) + ' })();\n' + '\n'.join(js)); print(os.path.getsize(sys.argv[1]) // 1024, 'KB')
