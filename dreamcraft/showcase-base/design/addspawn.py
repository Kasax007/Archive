"""addspawn.py MODULE [--npz]: like addon.py, on the ground of the spawn (sp0.npz) -> out/MODULE.diff.json; pack it with ORIGIN=464,256 addpack.py"""
import sys, json, time, collections, importlib
import numpy as np, kit
from kit import *
t=time.time(); mod=sys.argv[1]; d=np.load('../sp0.npz',allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]; old=kit.V.copy(); kit.BE.clear(); kit.ENT.clear()
M=importlib.import_module(mod); M.build(*[int(q) for q in sys.argv[2:] if q.isdigit()])
# only the server's own claim may be touched: 26..31 x 13..18 and the strip 16..25 x 14 (chunks); everything else goes back to what it was
O=np.zeros(kit.V.shape[1:],bool); O[HZ-48:HZ+48,HX-48:HX+48]=True; O[HZ-32:HZ-16,HX-208:HX-48]=True; out=(kit.V!=old)&~O[None]
if out.any():
    print('OUTSIDE the claim, taken back:',[(int(x)-HX,int(y)+Y0,int(z)-HZ,name(kit.V[y,z,x]),name(old[y,z,x])) for y,z,x in np.argwhere(out)][:20]); kit.V[out]=old[out]
for k in [k for k in kit.BE if not O[k[2]+HZ,k[0]+HX]]: print('block data outside the claim dropped',k); del kit.BE[k]
E=[e for e in kit.ENT if not O[int(np.floor(e[3]))+HZ,int(np.floor(e[1]))+HX]]; assert not E,('creatures outside the claim',[e[:4] for e in E])
ch=np.argwhere(kit.V!=old); L=[]; rep=collections.Counter(); new=collections.Counter()
for y,z,x in ch:
    a,b,c=int(x)-HX,int(y)+Y0,int(z)-HZ; q=kit.S[kit.V[y,z,x]]; L.append([a,b,c,q,kit.BE.pop((a,b,c),''),kit.S[old[y,z,x]]]); rep[name(old[y,z,x])]+=1; new[name(kit.V[y,z,x])]+=1
for (a,b,c),nb in kit.BE.items(): L.append([a,b,c,kit.S[get(a,b,c)],nb,kit.S[get(a,b,c)]])
print('changed cells',len(L),'entities',len(kit.ENT),'unknown',kit.UNKNOWN); print('replaced:',dict(rep.most_common(30))); print('new:',dict(new.most_common(50)))
if len(ch): print('x',int(ch[:,2].min())-HX,int(ch[:,2].max())-HX,'y',int(ch[:,0].min())+Y0,int(ch[:,0].max())+Y0,'z',int(ch[:,1].min())-HZ,int(ch[:,1].max())-HZ)
json.dump(dict(blocks=L,ents=kit.ENT),open(f'../out/{mod}.diff.json','w'))
if '--npz' in sys.argv: np.savez_compressed(f'../{mod}.npz',v=kit.V,s=np.array(kit.S))
print('done',round(time.time()-t,1))
