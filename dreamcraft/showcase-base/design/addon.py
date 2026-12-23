"""addon.py MODULE [--npz]: builds an addition to the base as it stands (live.npz) and writes only what changes -> out/MODULE.diff.json (PRIVATE when it is turned into commands); prints what is replaced"""
import sys, json, os, time, collections, importlib, pickle, shutil
import numpy as np, kit
from kit import *
t=time.time(); mod=sys.argv[1]; d=np.load('../live.npz',allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]; old=kit.V.copy(); kit.BE.clear(); kit.ENT.clear()
importlib.import_module(mod).build()
ch=np.argwhere(kit.V!=old); L=[]; rep=collections.Counter(); new=collections.Counter()
for y,z,x in ch:
    a,b,c=int(x)-HX,int(y)+Y0,int(z)-HZ; q=kit.S[kit.V[y,z,x]]; L.append([a,b,c,q,kit.BE.pop((a,b,c),''),kit.S[old[y,z,x]]]); rep[name(old[y,z,x])]+=1; new[name(kit.V[y,z,x])]+=1
for (a,b,c),nb in kit.BE.items(): L.append([a,b,c,kit.S[get(a,b,c)],nb,kit.S[get(a,b,c)]])       # new contents in an unchanged block
print('changed cells',len(L),'entities',len(kit.ENT),'unknown',kit.UNKNOWN); print('replaced:',dict(rep.most_common(40))); print('new:',dict(new.most_common(60)))
if len(ch): print('range',[(int(ch[:,k].min()),int(ch[:,k].max())) for k in range(3)],'x',int(ch[:,2].min())-HX,int(ch[:,2].max())-HX,'y',int(ch[:,0].min())+Y0,int(ch[:,0].max())+Y0,'z',int(ch[:,1].min())-HZ,int(ch[:,1].max())-HZ)
json.dump(dict(blocks=L,ents=kit.ENT),open(f'../out/{mod}.diff.json','w'))
if '--npz' in sys.argv: np.savez_compressed(f'../{mod}.npz',v=kit.V,s=np.array(kit.S)); shutil.copyfile('../live.clime.npz',f'../{mod}.clime.npz') if os.path.exists('../live.clime.npz') else None
print('done',round(time.time()-t,1))
