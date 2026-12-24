"""av.py NPZ NAME[:x,y,z:lx,ly,lz[:fov[:WxH[:opts]]]] ... : several pictures of one saved base in one go (local coordinates) -> req2/pic/NAME.png"""
import sys, numpy as np, kit
from kit import *
V_={'south':((194,186,150),(194,146,84),58),'north':((194,186,4),(194,146,74),58),'west':((108,176,50),(180,146,80),62),'top':((194,262,79.5),(194,150,79),60),'below':((194,96,150),(194,132,79),62)}
d=np.load(sys.argv[1],allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]
for a in sys.argv[2:]:
    p=a.split(':'); n=p[0]; box=None; night=False
    if len(p)==1: c,l,f=V_[n]; size=(1400,800)
    else:
        c=[float(q) for q in p[1].split(',')]; l=[float(q) for q in p[2].split(',')]; f=float(p[3]) if len(p)>3 and p[3] else 70; size=tuple(int(q) for q in p[4].split('x')) if len(p)>4 and p[4] else (1400,800)
        for q in p[5:]:
            if q.startswith('box'): box=tuple(int(k) for k in q[3:].split(','))
            if q=='night': night=True
    shot(kit.BASE+f'/../req2/pic/{n}.png',cam=c,look=l,fov=f,size=size,night=night,box=box,spp=2,ao=2,th=2)
