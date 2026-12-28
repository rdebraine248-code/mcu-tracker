import json,sys,os
from PIL import Image, ImageDraw
E='/tmp/claude-0/s/748672197122/scratchpad/er/'; O='/home/user/mcu-tracker/mockup-data/emblems/ideas/ref/'; os.makedirs(O,exist_ok=True)
I=json.load(open(E+'ideas1.json')); K=[]
for v in I.values():
    for e in v:
        for r in e['ref'].split(','):
            if r not in K: K.append(r)
K.append('foxl')
if __name__=='__main__':
    T=[]
    for k in K:
        im=Image.open(E+'full/'+k+'.img'); im.seek(0) if getattr(im,'n_frames',1)>1 else None
        im=im.convert('RGBA'); bg=Image.new('RGBA',im.size,(70,70,80,255)); bg.alpha_composite(im); im=bg.convert('RGB'); im.thumbnail((520,360),Image.LANCZOS); im.save(O+k+'.jpg',quality=80); t=im.copy(); t.thumbnail((190,130)); T.append((k,t))
    W=9; s=Image.new('RGB',(W*200,((len(T)-1)//W+1)*152),(20,20,26)); d=ImageDraw.Draw(s)
    for i,(k,t) in enumerate(T): x,y=i%W*200+5,i//W*152+2; s.paste(t,(x,y)); d.text((x,y+133),k,fill=(255,255,255))
    s.save('refs.jpg'); print(len(T),sum(os.path.getsize(O+k+'.jpg') for k in K)//1024,'KB',s.size)
