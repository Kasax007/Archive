"""quick_cabin.py OUT.npz: puts the rooms of d_cabin into the finished design (test only)"""
import sys, numpy as np, kit
from kit import *
d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]
A=kit.V.copy(); import d_cabin; n0=len(kit.ENT); d_cabin.build(); print('unknown',sorted(kit.UNKNOWN)[:30]); connect()
print('changed cells',int((A!=kit.V).sum()),'entities',len(kit.ENT)-n0); np.savez_compressed(sys.argv[1],v=kit.V,s=np.array(kit.S))
