# the frames as they go in the app: the broadcast's look on the first shot, the camcorder's on the second (no grain, lines or dark corners: the app adds those live), saved small.  art.py FRAMES OUT [QUALITY]
import sys,os,glob; sys.path.insert(0,__import__('os').environ['WORK']+'/py')
import numpy as np,cv2
from PIL import Image
def film(x,gain=1.5,black=.05):
    w=x.shape[1]; g=x.mean(2,keepdims=True); x=g+(x-g)*.62; x=np.clip((x-black)*gain,0,None); b=cv2.GaussianBlur(np.clip(x-.62,0,None),(0,0),w*.018); x=x+b*1.1; x=x**1.12; x=x*np.array([1.05,.97,1.02])+np.array([.012,.007,.016]); return cv2.GaussianBlur(x,(0,0),w*.0010)
def tape(x):
    w=x.shape[1]; g=x.mean(2,keepdims=True); x=g+(x-g)*.80; x=np.clip((x-.02)*1.30,0,None); x=x/(1+.22*x)*1.14; x=x*np.array([.97,1.01,1.0])+np.array([.012,.018,.022]); return cv2.GaussianBlur(x,(0,0),w*.0011)
if __name__=='__main__':
    D,O=sys.argv[1:3]; q=int(sys.argv[3]) if len(sys.argv)>3 else 52; os.makedirs(O,exist_ok=True); n=0
    for p in sorted(glob.glob(D+'/*.png')):
        f=os.path.basename(p)[:-4]
        if f.endswith('_f') or f.startswith('g'): continue
        k='a' if f.startswith('close') else 'b'; x=cv2.imread(p).astype(np.float32)[:,:,::-1]/255; y=(film if k=='a' else tape)(x); o=f'{O}/{k}{f[-3:]}.webp'; Image.fromarray((np.clip(y,0,1)*255).astype(np.uint8)).save(o,quality=q,method=6); n+=os.path.getsize(o)
    print(n)
