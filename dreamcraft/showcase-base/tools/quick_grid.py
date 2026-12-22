"""Builds only the outdoor plants of the tech isle on top of the finished design (for a look and for mistakes): quick_grid.py -> grid.npz, grid.pkl"""
import os, sys, pickle, time
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/design'); sys.path.insert(0,'.'); t=time.time()
import numpy as np, kit
from kit import *
import tech
d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]; old=kit.V.copy(); kit.BE.clear(); del d
tech.WIRES.clear(); tech.EPW.clear(); kit.ENT.clear()
import d_grid; d_grid.build(); n=len(kit.BE)
tech.lay_wires(); connect((197,140,105,250,190,216))
ch=np.argwhere(kit.V!=old); lo=ch.min(0); hi=ch.max(0); print('changed cells',len(ch),'from',(lo[2]-272,lo[0]+32,lo[1]-248),'to',(hi[2]-272,hi[0]+32,hi[1]-248),'| block data',n,'| entities',len(kit.ENT),'| unknown',kit.UNKNOWN)
# what did it overwrite apart from ground, plants and trees?
import collections
c=collections.Counter(name(int(old[tuple(q)])).split(':')[1] for q in ch if old[tuple(q)]); print([k for k in c.most_common(60)])
np.savez('../grid.npz',v=kit.V,s=np.array(kit.S,object)); pickle.dump(dict(BE=dict(kit.BE),ENT=list(kit.ENT)),open('../grid.pkl','wb')); print(round(time.time()-t,1),'s')
