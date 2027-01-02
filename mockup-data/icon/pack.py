# The app's icon, from the render to the files that use it (icon.py's pad.png): its own rounded tile with nothing outside it, never "maskable" (Samsung frames those in white).
#   python3 pack.py pad.png padw.png REPO    writes icon-512, icon-192 and the Android app's own; the small one the app opens on goes into index.html (BOOT_ICON)
import sys, io, re, base64, numpy as np
from PIL import Image
src, wide, repo = sys.argv[1:4]; im, far = [Image.open(f).convert('RGB') for f in (src, wide)]
def tile(n, N=4.6):   # a squircle, as phones cut theirs
    K = 4; v = (np.arange(n * K) + .5) / (n * K) * 2 - 1; x, y = np.meshgrid(v, v); m = Image.fromarray(((np.abs(x) ** N + np.abs(y) ** N <= 1) * 255).astype(np.uint8)).resize((n, n), Image.BOX); o = im.resize((n, n), Image.LANCZOS).convert('RGBA'); o.putalpha(m); return o
for f, n in (('icon-512.png', 512), ('icon-192.png', 192), ('android-app/app/src/main/res/drawable-nodpi/datapad_icon.png', 512)): (far.resize((n, n), Image.LANCZOS) if 'android' in f else tile(n)).save(f'{repo}/{f}', optimize=True)
b = io.BytesIO(); tile(132).save(b, 'WEBP', quality=82, method=6); p = repo + '/index.html'; s = open(p, encoding='utf-8').read(); s, k = re.subn(r'(BOOT_ICON = new Image\(\); BOOT_ICON\.src = ")[^"]*(")', lambda m: m[1] + 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode() + m[2], s); assert k == 1; open(p, 'w', encoding='utf-8').write(s); print('small one', len(b.getvalue()), 'bytes')
