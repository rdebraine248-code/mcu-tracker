# The app's icon, from the render to the files that use it (icon2.py's holo.png, phone.png for the Android app and apple.png for an iPhone): its own rounded tile with nothing outside it, never "maskable" (Samsung frames those in white).
#   python3 pack.py holo.png phone.png apple.png REPO    writes icon-512, icon-192 and the Android app's own
import sys, numpy as np
from PIL import Image
src, phone, apple, repo = sys.argv[1:5]; im, ph, ap = [Image.open(f).convert('RGB') for f in (src, phone, apple)]
def tile(n, N=4.6):   # a squircle, as phones cut theirs
    K = 4; v = (np.arange(n * K) + .5) / (n * K) * 2 - 1; x, y = np.meshgrid(v, v); m = Image.fromarray(((np.abs(x) ** N + np.abs(y) ** N <= .985) * 255).astype(np.uint8)).resize((n, n), Image.BOX); o = im.resize((n, n), Image.LANCZOS).convert('RGBA'); o.putalpha(m); return o
for f, n in (('icon-512.png', 512), ('icon-192.png', 192)): tile(n).save(f'{repo}/{f}', optimize=True)
ph.resize((648, 648), Image.LANCZOS).save(f'{repo}/android-app/app/src/main/res/drawable-nodpi/datapad_icon.png', optimize=True)   # the whole picture: the phone cuts it
ap.resize((180, 180), Image.LANCZOS).save(f'{repo}/icon-apple.png', optimize=True)   # an iPhone rounds it itself, and paints clear corners black
