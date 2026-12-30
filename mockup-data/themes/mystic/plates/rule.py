# sources side by side with rulers in their own pixels: python3 rule.py OUT.jpg name... (T = size)
import sys,os; from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None; T=int(os.environ.get('T','480')); C=int(os.environ.get('C','4')); N=sys.argv[2:]; R=(len(N)+C-1)//C; S=Image.new('RGB',(C*T,R*(T+16)),'#111'); d=ImageDraw.Draw(S)
for i,n in enumerate(N):
    a=n.split('@'); m=Image.open(f'src/{a[0]}.jpg').convert('RGB'); ox=oy=0
    if len(a)>1: b=[int(v) for v in a[1].split(',')]; m=m.crop(b); ox,oy=b[:2]
    k=min((T-6)/m.width,(T-6)/m.height); x,y=i%C*T,i//C*(T+16)+14; t=m.resize((int(m.width*k),int(m.height*k)),Image.LANCZOS); S.paste(t,(x,y)); d.text((x+2,y-13),n+f' {m.width}x{m.height}',fill='#fc8')
    st=next(s for s in (50,100,200,250,500,1000) if s*k>=34)
    for v in range((-ox)%st,m.width,st): d.line((x+v*k,y,x+v*k,y+t.height),fill=(255,60,60) if (v+ox)%(st*5)==0 else (90,160,255),width=1); d.text((x+v*k+1,y),str(v+ox),fill='#ff0')
    for v in range((-oy)%st,m.height,st): d.line((x,y+v*k,x+t.width,y+v*k),fill=(255,60,60) if (v+oy)%(st*5)==0 else (90,160,255),width=1); d.text((x+1,y+v*k),str(v+oy),fill='#ff0')
S.save(sys.argv[1],quality=80)
