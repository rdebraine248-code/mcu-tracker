# the vote on where HYDRA's satellite looks: python3 places.py SHOTS CHAPTERS OUT -> OUT/index.html (one file, its pictures inside)
import sys, os, io, json, base64
from PIL import Image
S, C, O = sys.argv[1:4]; H = os.path.dirname(os.path.abspath(__file__)) + '/'; D = json.load(open(H + 'places.json')); A = {}
def pic(p, box=None): i = Image.open(p).convert('RGB'); i = i.crop(box) if box else i; i = i.resize((640, round(640 * i.height / i.width)), Image.LANCZOS); b = io.BytesIO(); i.save(b, 'WEBP', quality=80, method=6); return ['data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode(), i.size]
for k, o in (('cx-the-avengers', 0), ('cx-iron-man', 0), ('cx-doctor-strange-wong', 0), ('cx-thor', 1)): A[f'{k}:{o}'] = pic(f'{S}/sat-{k}.png')
for k, n, _, L in D['ch']: A[f'{k}:{len(L) - 1}'] = pic(f'{C}/hydra-{k}.png')
h = open(H + 'places.src.html').read().replace('/*DATA*/', json.dumps(dict(D=D, A=A), separators=(',', ':'), ensure_ascii=False).replace('<', '\\u003c')); assert '\u2014' not in h and '\u2013' not in h; os.makedirs(O, exist_ok=True); open(O + '/index.html', 'w').write(h); print(len(h) // 1024, 'KB')
