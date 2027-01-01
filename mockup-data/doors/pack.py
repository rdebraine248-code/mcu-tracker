# The doors as files: core() is what every theme's stand on (the note, the walk), show(NAME) one theme's doors and its room. split.py saves them as doors.<hash>.js and doors-<theme>.<hash>.js; the page sends for them the first time the Agent File's opened
import os, base64, json
H = os.path.dirname(os.path.abspath(__file__)); pics = lambda d: json.dumps({f[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(f'{d}/{f}', 'rb').read()).decode() for f in sorted(os.listdir(d)) if f.endswith('.webp')}); r = lambda p: open(f'{H}/{p}', encoding='utf-8').read()
THEMES = [t for t in ('shield', 'hydra', 'mystic', 'wakanda', 'tva', 'ff') if os.path.exists(f'{H}/{t}/show.js')]
def core(): return r('draw.js') + r('engine.js')
def show(t): return f'window.DOORART_{t} = ' + pics(f'{H}/{t}/art') + ';\n' + r(t + '/show.js')
# the Mandarin's broadcast (../mandarin): its pictures and what plays them, sent for when Comms opens
def mand(): return 'window.MANDART = ' + pics(f'{H}/../mandarin/art') + ';\n' + r('../mandarin/show.js')
