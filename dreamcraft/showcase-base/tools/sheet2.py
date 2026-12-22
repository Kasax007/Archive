"""sheet2.py OUT W file file …: small contact sheet of real pictures (low memory)"""
import sys
from PIL import Image
o,w,*f=sys.argv[1:]; w=int(w); I=[]
for p in f: i=Image.open(p).convert('RGB'); i.thumbnail((w,w)); I.append(i)
c=2 if len(I)>1 else 1; r=(len(I)+c-1)//c; h=max(i.height for i in I); S=Image.new('RGB',(c*w,r*h))
for k,i in enumerate(I): S.paste(i,((k%c)*w,(k//c)*h))
S.save(o,quality=88); print(S.size)
