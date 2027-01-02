# The app's icon, from the render to the files that use it (icon2.py's holo.png): its own rounded tile with nothing outside it, never "maskable" (Samsung frames those in white).
#   python3 pack.py holo.png REPO    writes icon-512, icon-192 and the Android app's own
import sys, numpy as np
from PIL import Image
src, repo = sys.argv[1:3]; im = Image.open(src).convert('RGB')
def tile(n, N=4.6):   # a squircle, as phones cut theirs
    K = 4; v = (np.arange(n * K) + .5) / (n * K) * 2 - 1; x, y = np.meshgrid(v, v); m = Image.fromarray(((np.abs(x) ** N + np.abs(y) ** N <= .985) * 255).astype(np.uint8)).resize((n, n), Image.BOX); o = im.resize((n, n), Image.LANCZOS).convert('RGBA'); o.putalpha(m); return o
for f, n in (('icon-512.png', 512), ('icon-192.png', 192), ('android-app/app/src/main/res/drawable-nodpi/datapad_icon.png', 512)): tile(n).save(f'{repo}/{f}', optimize=True)
