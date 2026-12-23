"""Quiet nights: controllers with nothing but the peaceful module, hidden in the rock below the isles.  They cover the ground outside the
ranges of the big controllers, so that no monster appears on a balloon, a dark meadow or the wild island.  (x, z, radius, lowest and highest layer)"""
import numpy as np
import kit
from kit import *
import d_rft as RF
from d_harvest import node
# places from wardpick.py: together they cover every dark spot of the base, and all but the one below the wild island stand in chunks that are awake anyway
WARDS=((-148,-148,100,60,245),(-148,-188,100,60,245),(-157,115,100,130,255),(68,156,100,60,245),(196,-164,100,110,296),(28,42,100,60,280),(172,148,100,60,240),(180,12,100,60,240),(-204,-52,100,60,245),(-92,188,100,60,245),(84,-140,100,60,245),(-18,-15,100,60,255))
ROCK='stone deepslate dirt andesite calcite tuff diorite granite blackstone basalt smooth_basalt end_stone sandstone cobbled_deepslate netherrack packed_ice sand coarse_dirt gravel clay'.split()
AT=[]
def spot(x,z,far=26,y0=40,y1=210):
    """two cells one above the other in the middle of solid rock, as near as possible to the column"""
    ok=np.array([s.split('[')[0] in tuple('minecraft:'+q for q in ROCK) for s in kit.S])
    r=ok[kit.V[y0-33:y1-31,z-far-1+248:z+far+2+248,x-far-1+272:x+far+2+272]]; c=r.copy()
    for ax in(1,2): c=c&np.roll(c,1,ax)&np.roll(c,-1,ax)
    c=c&np.roll(c,1,0)&np.roll(c,-1,0)&np.roll(c,-2,0); c[:,[0,-1]]=False; c[:,:,[0,-1]]=False; c[:2]=False; c[-3:]=False
    P=np.argwhere(c)
    if not len(P): return None
    d=(P[:,1]-far-1)**2+(P[:,2]-far-1)**2; P=P[d==d.min()]; y,b,a=P[-1]; return int(a)-far-1+x,int(y)+y0-1,int(b)-far-1+z
def build():
    for x,z,r,lo,hi in WARDS:
        q=spot(x,z)
        if q is None: print('no rock for the ward at',(x,z)); continue
        a,y,b=q; assert not any((a,y+k,b) in kit.BE for k in(0,1)); node(a,y,b,'up'); RF.environment(a,y+1,b,('peaceful',),r,lo,hi); AT.append((a,y+1,b,r))
    print('wards',AT); return AT
