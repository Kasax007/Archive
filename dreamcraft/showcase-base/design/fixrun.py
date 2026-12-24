"""fixrun.py MODULE [--npz]: builds a repair on the base as it stands live (now.npz) and writes only what changes -> out/MODULE.fix.json (PRIVATE).  fixpack.py makes the data pack."""
import sys, json, time, collections, importlib, pickle, os
import numpy as np, kit
from kit import *
import fixkit as F
t=time.time(); mod=sys.argv[1]; src=os.environ.get('CANVAS','now'); d=np.load(f'../{src}.npz',allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]; old=kit.V.copy(); kit.BE.clear(); kit.ENT.clear(); kit.UNKNOWN.clear()
LB=os.environ.get('LIVEBE','../../req2/live/state_live.be.pkl'); F.OLDBE.update(pickle.load(open(LB,'rb')))
importlib.import_module(mod).build()
ch=np.argwhere(kit.V!=old); L=[]; rep=collections.Counter(); new=collections.Counter(); seen=set()
for y,z,x in ch:
    a,b,c=int(x)-HX,int(y)+Y0,int(z)-HZ; L.append([a,b,c,kit.S[kit.V[y,z,x]],kit.BE.pop((a,b,c),'') or '',kit.S[old[y,z,x]],int((a,b,c) in F.WAKE)]); rep[name(old[y,z,x])]+=1; new[name(kit.V[y,z,x])]+=1
for (a,b,c),nb in kit.BE.items():
    if nb: L.append([a,b,c,kit.S[get(a,b,c)],nb,kit.S[get(a,b,c)],int((a,b,c) in F.WAKE)])
print('changed cells',len(L),'merges',len(F.MERGE),'entities',len(kit.ENT),'gone',len(F.KILL),'unknown',kit.UNKNOWN); print('replaced:',dict(rep.most_common(60))); print('new:',dict(new.most_common(60)))
json.dump(dict(blocks=L,merges=F.MERGE,ents=kit.ENT,kill=F.KILL,mods=getattr(sys.modules[mod],'MODS',[])),open(f'../out/{mod}.fix.json','w'))
if '--npz' in sys.argv: np.savez_compressed(f'../{mod}.npz',v=kit.V,s=np.array(kit.S))
print('done',round(time.time()-t,1))
