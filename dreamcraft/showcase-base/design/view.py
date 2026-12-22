"""view.py OUT x,y,z lx,ly,lz [fov] [WxH] [night] [box x0,y0,z0,x1,y1,z1]: a picture of the saved whole base"""
import sys, numpy as np, kit
from kit import *
def load(f='../full.npz'):
    d=np.load(f,allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]
if __name__=='__main__':
    load(); a=sys.argv; c=[float(q) for q in a[2].split(',')]; l=[float(q) for q in a[3].split(',')]; fov=float(a[4]) if len(a)>4 else 70; size=tuple(int(q) for q in a[5].split('x')) if len(a)>5 else (1500,850); box=None
    for q in a[6:]:
        if q.startswith('box'): box=tuple(int(k) for k in q[3:].split(','))
    shot(a[1],cam=c,look=l,fov=fov,size=size,night='night' in a,box=box,spp=2,ao=2,th=2)
