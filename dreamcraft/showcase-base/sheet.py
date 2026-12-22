"""sheet.py OUT DIR a b c d : 2x2 sheet of pictures by their numbers"""
import sys,glob
from PIL import Image
o,d,*n=sys.argv[1:]; W,H=960,540; k=len(n); r=(k+1)//2; S=Image.new('RGB',(2*W,r*H))
for i,q in enumerate(n):
    f=glob.glob(f'{d}/{int(q):04d}_*.png')
    if not f: print('no',q); continue
    print(q,f[0].split('/')[-1]); S.paste(Image.open(f[0]).convert('RGB').resize((W,H),Image.LANCZOS),((i%2)*W,(i//2)*H))
S.save(o,quality=88)
