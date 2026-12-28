# a contact sheet: python3 sheet.py OUT.png COLS SCALE a.png b.png …
import sys
from PIL import Image, ImageDraw
o, c, s, L = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4:]
I = [Image.open(f).convert('RGB') for f in L]; w = max(int(i.width*s) for i in I); h = max(int(i.height*s) for i in I); r = -(-len(I)//c)
S = Image.new('RGB', (c*(w+8)-8, r*(h+22)-4), (60, 66, 80)); d = ImageDraw.Draw(S)
for k, i in enumerate(I):
    x, y = k % c*(w+8), k//c*(h+22); d.text((x+4, y+2), L[k].split('/')[-1][:-4], fill=(255, 220, 120)); S.paste(i.resize((int(i.width*s), int(i.height*s))) if s != 1 else i, (x, y+16))
S.save(o); print(S.size)
