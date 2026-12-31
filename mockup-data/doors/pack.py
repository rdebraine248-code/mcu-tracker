# The doors as one file: python3 -I pack.py -> the script (split.py saves it as doors.<hash>.js; the page sends for it the first time the Agent File's opened)
import os, base64, json
H = os.path.dirname(os.path.abspath(__file__))
def pack():
    A = {f[:-5]: 'data:image/webp;base64,' + base64.b64encode(open(f'{H}/art/{f}', 'rb').read()).decode() for f in sorted(os.listdir(H + '/art')) if f.endswith('.webp')}
    return 'window.DOORART = ' + json.dumps(A) + ';\n' + open(H + '/draw.js', encoding='utf-8').read() + open(H + '/engine.js', encoding='utf-8').read()
if __name__ == '__main__': import sys; sys.stdout.write(pack())
