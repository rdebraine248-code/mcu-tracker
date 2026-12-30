# the finished prints, packed small for the app (out/ is working files; done/ is what the theme is built from): python3 pack.py [id...]
import os,sys; from PIL import Image; from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+'/done',exist_ok=True); Q=int(os.environ.get('Q','56'))
def go(n): Image.open(f'{H}/out/{n}.png').convert('RGB').save(f'{H}/done/{n}.avif',quality=Q,speed=3,subsampling='4:2:0'); return os.path.getsize(f'{H}/done/{n}.avif')
N=sys.argv[1:] or sorted(f[:-4] for f in os.listdir(H+'/out') if f.endswith('.png'))
with ThreadPoolExecutor(4) as X: Z=list(X.map(go,N))
print(len(N),'prints',sum(Z)//1024,'KB'); print(*[f'{n} {z//1024}' for n,z in sorted(zip(N,Z),key=lambda t:-t[1])[:12]])
