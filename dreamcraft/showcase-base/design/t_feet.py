"""t_feet.py IN OUT.npz: the footpath pass on a finished design (test only)"""
import sys, pickle, numpy as np, kit
from kit import *
d=np.load(sys.argv[1]+'.npz',allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]; kit.BE.update(pickle.load(open(sys.argv[1]+'.pkl','rb'))['BE'])
A=kit.V.copy(); import d_feet; d_feet.build(); D=np.argwhere(A!=kit.V); print('changed cells',len(D))
np.savez_compressed(sys.argv[2],v=kit.V,s=np.array(kit.S))
