# What the app is sent: the owner's picture as it is (only cut to the monitor's shape, clear of the clip's logo), and set.py's layers, each cut to what's in it. Prints where each one goes.
# python3 pack.py PICTURE.jpg LAYERS_DIR [OUTDIR]     (1 January 2027; the picture was supplied by the owner, with permission to use it. Nobody's face is worked on here: an earlier version lit him by hand and looked it)
import os,sys; sys.path.insert(0,os.environ.get('PYDIR',''))
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); P,D=sys.argv[1:3]; O=sys.argv[3] if len(sys.argv)>3 else H; n=0; at={}
def save(k,im,q): im.save(f'{O}/{k}.webp',quality=q,method=6,alpha_quality=90); s=os.path.getsize(f'{O}/{k}.webp'); print(k,im.size,s>>10,'KB'); return s
n+=save('pic',Image.open(P).convert('RGB').crop((322,0,1280,719)),82); b=Image.open(D+'/back.png').convert('RGB'); n+=save('back',b.resize((1360,1360),Image.LANCZOS),80)
for k in ('boom','mon','chair'):
    im=Image.open(f'{D}/{k}.png'); x=im.getchannel('A').point(lambda v:255 if v>6 else 0).getbbox(); at[k]=[round(v/im.width-.5,4) for v in x]; n+=save(k,im.crop(x),84)
for k in ('slate','stick'):
    im=Image.open(f'{D}/{k}.png'); im=im.crop(im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox()); n+=save(k,im,86)
print('AT =',at,'|',n>>10,'KB in all')
