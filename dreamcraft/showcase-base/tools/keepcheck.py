"""keepcheck.py: which cells of the real ground are kept because players or nature built them (numbers only)"""
import json,collections,numpy as np
K=json.load(open('terrain/keep.json')); print(type(K).__name__,len(K))
z=np.load('live.npz',allow_pickle=True); V=z['v']; S=[str(q) for q in z['s']]
a=np.load('terrain/live.npz',allow_pickle=True); TV=a['v']; TS=[str(q) for q in a['s']]
b=np.load('terrain/all.npz',allow_pickle=True); AV=b['v']; AS=[str(q) for q in b['s']]
g=lambda W,N,x,y,zz: N[int(W[y-32,zz+248,x+272])].replace('minecraft:','')
cells=[tuple(q[:3]) if isinstance(q,(list,tuple)) else q for q in (K if isinstance(K,list) else K.get('cells',K))]
out=[c for c in cells if not(-104<=c[0]<=-58 and -60<=c[2]<=-14 and 110<=c[1]<=175)]
print('outside the own island',len(out))
for x,y,zz in sorted(out,key=lambda q:(q[1],q)):
    print((x,y,zz),'real',g(TV,TS,x,y,zz)[:50],'| test world',g(AV,AS,x,y,zz)[:50],'| design',g(V,S,x,y,zz)[:50])
for c in((-172,194,137),(-148,194,167),(-163,196,86)):
    x,y,zz=c; print('--',c)
    for dy in(3,2,1,0,-1,-2):
        print(dy,' | '.join(','.join(g(V,S,x+dx,y+dy,zz+dz)[:9] for dx in(-2,-1,0,1,2)) for dz in(-1,0,1)))
