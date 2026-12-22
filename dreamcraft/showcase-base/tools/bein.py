"""bein.py GROUP… : block entities of the design in the force-loaded chunks of these groups (costplan.py), by block"""
import sys, collections, pickle, numpy as np
W=sys.argv[1:]; sys.argv=['x']; sys.path.insert(0,'.')
import exp
from costplan import G
B=exp.blocks(); z=np.load('full.npz',allow_pickle=True); v=z['v']; s=[str(q) for q in z['s']]; be=np.array([bool((B.get(q.split('[')[0]) or {}).get('be')) for q in s]); T=collections.Counter()
for g in W:
    for cx,cz in G[g]:
        c=v[:,cz*16:cz*16+16,cx*16:cx*16+16]; q=c[be[c]]; 
        for i,n in zip(*np.unique(q,return_counts=True)): T[s[i].split('[')[0]]+=int(n)
print(sum(T.values()),[(n,q) for q,n in T.most_common(70)])
