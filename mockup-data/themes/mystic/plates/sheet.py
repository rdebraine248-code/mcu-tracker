# the prints, two across, to look at: python3 sheet.py OUT.png id...
import sys,os; from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); N=sys.argv[2:]; w,h=860,297; S=Image.new('RGB',(w*2+12,(h+10)*((len(N)+1)//2)),'#C6A676')
for i,n in enumerate(N):
    p=f'{H}/out/{n}.webp'
    if os.path.exists(p): S.paste(Image.open(p).resize((w,h),Image.LANCZOS),(i%2*(w+12),i//2*(h+10)))
S.save(sys.argv[1])
