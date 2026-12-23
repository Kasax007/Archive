"""sheet2.py OUT.jpg WIDTH FILE... : pictures below each other in two columns"""
import sys
from PIL import Image
out,w=sys.argv[1],int(sys.argv[2]); I=[]
for f in sys.argv[3:]:
    im=Image.open(f).convert('RGB'); im.thumbnail((w,w)); I.append(im)
h=max(i.height for i in I); n=(len(I)+1)//2; S=Image.new('RGB',(2*w,n*h))
for k,i in enumerate(I): S.paste(i,((k%2)*w,(k//2)*h))
S.save(out,quality=86)
