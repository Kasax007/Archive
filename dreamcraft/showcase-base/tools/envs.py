"""envs.py WORLD [DESIGN.pkl]: stored energy and activity of every environmental controller of the base, and what the shared interdimensional
storage still holds (local coordinates)"""
import sys, re, pickle, blk, os, nbtio, gzip
from blk import val, text, chunk
W=sys.argv[1]; D=pickle.load(open(sys.argv[2] if len(sys.argv)>2 else 'live.pkl','rb')); S=None
import numpy as np
d=np.load((sys.argv[2] if len(sys.argv)>2 else 'live.pkl').replace('.pkl','.npz'),allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]
I=[i for i,s in enumerate(S) if 'environmental_controller' in s]; P=[(int(x)-272,int(y)+32,int(z)-248) for y,z,x in np.argwhere(np.isin(V,I))]
def be(x,y,z):
    c=chunk(W,(x+blk.ox)>>4,(z+blk.oz)>>4)
    if c is None: return None
    for q in val(c['block_entities']):
        q=val(q)
        if (val(q['x']),val(q['y']),val(q['z']))==(x+blk.ox,y,z+blk.oz): return q
for p in sorted(P):
    q=be(*p); u=be(p[0],p[1]-1,p[2]); t=text(q) if q else ''
    e=re.search(r'energy:(\d+)',t); m=re.findall(r'rftoolsutility:(\w+?)_module',t); r=re.search(r'environmental_data:\{([^}]*)\}',t)
    a=re.search(r'active:(\w+)',t); print(p,'energy',e.group(1) if e else None,'active',a.group(1) if a else '-',(r.group(1) if r else '')[:70],','.join(m),'| below:',S[V[p[1]-1-32,p[2]+248,p[0]+272]].split('[')[0],(re.search(r'energy:(\d+)',text(u)) or [None,None])[1] if u else None)
f=W+'/dimensions/minecraft/overworld/data/techreborn/idsu.dat'
if os.path.exists(f):
    r=nbtio.loads(gzip.open(f).read()); r=r[1] if isinstance(r,tuple) else r; t=text(r); print('shared storage',re.sub(r'[0-9a-f]{8}-[0-9a-f-]{27}','<owner>',t)[:300])
