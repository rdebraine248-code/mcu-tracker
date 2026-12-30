# The Foundation's screens and posters, ready for the app: python3 pack.py SCREENS POSTERS -> art/pic/<box>.webp, art/pic/{a,w}-<archive>.webp
import sys, os
from PIL import Image
T = os.path.dirname(os.path.abspath(__file__)); os.makedirs(T + '/art/pic', exist_ok=True); tot = 0
for d, q in ((sys.argv[1], 64), (sys.argv[2], 62)):
    for f in sorted(os.listdir(d)):
        i = Image.open(os.path.join(d, f)).convert('RGB'); o = f'{T}/art/pic/{f[:-4]}.webp'; i.save(o, 'WEBP', quality=q, method=6); tot += os.path.getsize(o)
print(len(os.listdir(T + '/art/pic')), 'pictures', tot // 1024, 'KB')
