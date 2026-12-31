# the second vote, the story boxes: python3 build2.py SHOTS OUT (SHOTS: THEME-ch-N.png, themes shield hydra mystic wakanda tva ff). The same page as the first with its first part taken out; votes go to the same place, under all-ch-N.
import sys, os, io, json, base64
from PIL import Image
S, O = sys.argv[1:3]; H = os.path.dirname(os.path.abspath(__file__)) + '/'; N = dict(json.load(open(H + 'names.json')))
TH = [['shield', 'S.H.I.E.L.D.'], ['hydra', 'HYDRA'], ['mystic', 'Mystic Arts'], ['wakanda', 'Wakanda'], ['tva', 'TVA'], ['ff', 'Fantastic Four']]
ALL = [dict(k=k, n=n) for k, n in N.items() if k.startswith('ch-')]; SZ = {}; os.makedirs(O, exist_ok=True); tot = 0
for t, _ in TH:
    B = {}
    for d in ALL:
        i = Image.open(f"{S}/{t}-{d['k']}.png").convert('RGB'); i = i.crop((0, 0, i.width - (20 if t == 'mystic' else 0), i.height)); z = io.BytesIO(); i.save(z, 'WEBP', quality=82, method=6); B[d['k']] = base64.b64encode(z.getvalue()).decode(); SZ[f"{t}-{d['k']}"] = i.size
    f = f'{O}/{t}.js'; open(f, 'w').write(f'gotPics("{t}",' + json.dumps(B, separators=(',', ':')) + ');\n'); tot += os.path.getsize(f)
h = open(H + 'page.src.html').read()
def r(a, b, n=1):
    global h; assert h.count(a) == n, (a, h.count(a)); h = h.replace(a, b)
r('<h1>Box vote</h1>', '<h1>Story box vote</h1>'); r('<div class="parts" role', '<div class="parts" hidden role')
i = h.index('<meta name="claude:search"'); j = h.index('>', i); h = h[:i] + '<meta name="claude:search" content="A vote on the story boxes of a watch-tracker app: one chapter at a time in all six of the app\'s themes, each to keep or change, with notes. Deep red screening room look. Also called a design vote or a sign-off page."' + h[j:]
r("KEY='box-vote-1'", "KEY='box-vote-2'"); r("part='ff',at=", "part='all',at="); r("part=s.part==='all'?'all':'ff';", ''); r("'Every character'", "'Every story box'"); r("'EVERY CHARACTER'", "'EVERY STORY BOX'")
r("const f=FB[d.k];if(!f)return['ffold','']", "const f=FB[d.k];if(!f)return['ff',get('ff-'+d.k).v==='neither'?'a new one is coming, you asked already':'']"); h = h.replace("'_all'", "'_ch'"); r('<script src="ffold.js" async></script><script src="ffnew.js" async></script>', '<script src="ff.js" async></script>')
h = h.replace('/*DATA*/', json.dumps(dict(FF=[], ALL=ALL, TH=TH, SZ=SZ), separators=(',', ':'), ensure_ascii=False).replace('<', '\\u003c')); assert '\u2014' not in h and '\u2013' not in h; open(O + '/index.html', 'w').write(h); print(len(ALL), 'boxes', len(SZ), 'pictures', tot // 1024, 'KB')
