"""vin.py NPZ OUT 'x,y,z;lx,ly,lz;fov' ... : several inside pictures as one contact sheet (2 columns)"""
import sys, numpy as np, kit, os
from kit import *
from PIL import Image
d=np.load(sys.argv[1],allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]
if os.path.exists(sys.argv[1].replace('.npz','.clime.npz')): import d_clime; d_clime.paint(np.load(sys.argv[1].replace('.npz','.clime.npz'))['C'])      # every isle in the colours of its climate
W_,H_=800,560; L=sys.argv[3:]; n=len(L); S_=Image.new('RGB',(W_*2 if n>1 else W_,H_*((n+1)//2)))
for i,q in enumerate(L):
    p=q.split(';'); c=[float(k) for k in p[0].split(',')]; l=[float(k) for k in p[1].split(',')]; fov=float(p[2]) if len(p)>2 and p[2] else 85; night='night' in p
    r=46; b=(int(c[0]-r),max(32,int(c[1]-40)),int(c[2]-r),int(c[0]+r),min(319,int(c[1]+45)),int(c[2]+r))
    if 'far' in p: b=(int(c[0]-110),32,int(c[2]-110),int(c[0]+110),319,int(c[2]+110))
    if 'all' in p: b=(-272,32,-248,271,319,247)
    o=f'/dev/shm/vin_{os.getpid()}.png'; shot(o,cam=c,look=l,box=b,fov=fov,size=(W_,H_),spp=2,ao=2,th=3,night=night); S_.paste(Image.open(o),((i%2)*W_,(i//2)*H_)); os.remove(o)
S_.save(sys.argv[2]); print(sys.argv[2],S_.size)
