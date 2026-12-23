"""overmap.py OUT.png [npz]: the whole base from above without grid or numbers, for the overview page (run from design/)"""
import sys, numpy as np, kit
from kit import *
from PIL import Image
out=sys.argv[1]; d=np.load(sys.argv[2] if len(sys.argv)>2 else '../full17.npz',allow_pickle=True); v,s=d['v'],[str(q) for q in d['s']]; k=4
col=np.zeros((len(s),3),np.float32); air=np.zeros(len(s),bool)
for i,q in enumerate(s):
    n=q.split('[')[0]; b=B.get(n); air[i]=n in('air','minecraft:air','cave_air','light') or i==0 or not b; c=(b or {}).get('col') or 0x787878
    if n in('water','minecraft:water'): c=0x2f74b5
    col[i]=((c>>16)&255,(c>>8)&255,c&255)
n=v.shape[0]; h=np.zeros(v.shape[1:],np.int16); t=np.zeros(v.shape[1:],np.uint16); any_=np.zeros(v.shape[1:],bool)
for y in range(n):                      # layer by layer: little memory
    m=~air[v[y]]; h[m]=y; t[m]=v[y][m]; any_|=m
p=col[t]; hh=h.astype(np.float32); sh=1+np.clip((hh-np.roll(hh,1,1))*.06+(hh-np.roll(hh,1,0))*.06,-.35,.3)
p=np.clip(p*sh[...,None]*(.78+.22*np.clip((hh+Y0-60)/140,0,1))[...,None],0,255); p[~any_]=(38,96,150)
im=Image.fromarray(p.astype(np.uint8)).resize((v.shape[2]*k,v.shape[1]*k),Image.NEAREST); im=im.quantize(200,dither=Image.Dither.NONE); im.save(out,optimize=True); print(im.size)
