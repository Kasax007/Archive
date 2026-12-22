"""darkrooms.py [max light] [min cells]: roofed places people can walk in (two free cells over a floor the design laid) that are nearly dark"""
import sys, json, collections, gc
import numpy as np
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; ml=int(sys.argv[1]) if len(sys.argv)>1 else 3; mc=int(sys.argv[2]) if len(sys.argv)>2 else 12
d=np.load(BASE+'full_b5.npz',allow_pickle=True); V=d['v'].astype(np.uint16); S=[str(q) for q in d['s']]; L=np.load(BASE+'dark.npz')['L']
B={}
for l in open(BASE+'blocks.jsonl'): q=json.loads(l); B[q['id']]=q
n=len(S); nm=[s.split('[')[0] for s in S]
free=np.array([not s or a.split(':')[-1] in('air','cave_air','void_air') or (not B.get(a,{}).get('solid') and not B.get(a,{}).get('full') and 'water' not in a and 'lava' not in a and not B.get(a,{}).get('occ')) for s,a in zip(S,nm)]); occ=np.array([bool(B.get(a,{}).get('occ')) and bool(B.get(a,{}).get('full')) and 'leaves' not in a for a in nm])
t=np.load(BASE+'terrain/all.npz',allow_pickle=True); ts=[str(q).split('[')[0] for q in t['s']]; tid={}; T=t['v']
nat=set(ts); m=np.array([a in('minecraft:stone','minecraft:dirt','minecraft:grass_block','minecraft:deepslate','minecraft:sand','minecraft:gravel','minecraft:tuff','minecraft:andesite','minecraft:diorite','minecraft:granite') for a in nm])
F=free[V]; O=occ[V]; walk=np.zeros(V.shape,bool); walk[1:-1]=F[1:-1]&F[2:]&O[:-2]&~m[V[:-2]]; gc.collect()
# a roof: something full above within 40 layers
R=np.zeros(V.shape,bool); acc=np.zeros(V.shape[1:],np.int16)
for y in range(V.shape[0]-1,-1,-1): R[y]=acc>0; acc=np.where(O[y],40,np.maximum(acc-1,0))
bad=walk&R&(L<=ml); print('walkable, roofed and light <=',ml,':',int(bad.sum()))
# clusters
P={tuple(q) for q in np.argwhere(bad).tolist()}; out=[]
while P:
    s=P.pop(); st=[s]; g=[s]
    while st:
        y,z,x=st.pop()
        for dy in(-1,0,1):
            for dz,dx in((0,1),(1,0),(0,-1),(-1,0),(0,0)):
                q=(y+dy,z+dz,x+dx)
                if q in P: P.discard(q); st.append(q); g.append(q)
    if len(g)>=mc: out.append(g)
for g in sorted(out,key=len,reverse=True)[:60]:
    a=np.array(g); lo=a.min(0); hi=a.max(0); f=collections.Counter(nm[V[y-1,z,x]].split(':')[1] for y,z,x in g).most_common(3); print(len(g),'x',lo[2]-272,hi[2]-272,'y',lo[0]+32,hi[0]+32,'z',lo[1]-248,hi[1]-248,f)
