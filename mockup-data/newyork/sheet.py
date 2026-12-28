import sys;from PIL import Image
o,h,*f=sys.argv[1:];L=[Image.open(x).convert('RGB') for x in f];h=int(h);L=[m.resize((round(m.width*h/m.height),h),Image.LANCZOS) for m in L];W=Image.new('RGB',(sum(m.width for m in L)+6*(len(L)-1),h));x=0
for m in L: W.paste(m,(x,0));x+=m.width+6
W.save(o,quality=90)
