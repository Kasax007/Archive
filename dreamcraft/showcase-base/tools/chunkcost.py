"""chunkcost.py [DESIGN.npz]: which functional blocks stand in which force-loaded chunk?  A map of the claim (34x31 chunks) and a table per isle.  Local chunk numbers only."""
import sys, re, collections, pickle
import numpy as np
sys.path.insert(0,'.'); sys.argv=sys.argv[:1]+(sys.argv[1:] or ['full.npz'])
import importlib
mk=importlib.import_module('mkbase')
z=np.load(sys.argv[1],allow_pickle=True); v,s=z['v'],[str(q) for q in z['s']]
f=np.array([bool(mk.FUNC.match(q)) for q in s]); m=f[v]; C=collections.defaultdict(collections.Counter)
for y,zz,x in np.argwhere(m): C[(x//16,zz//16)][s[v[y,zz,x]].split('[')[0]]+=1
cab=re.compile(r'toms_storage:(inventory_cable|inventory_cable_framed|trim|painted_trim)$|.*:(.*_)?cable(_.*)?$')
print('chunks',len(C)); only=[k for k,c in C.items() if all(cab.match(q) for q in c)]; print('only cables:',len(only))
for zz in range(31): print(''.join('#' if (x,zz) in C and (x,zz) not in only else 'c' if (x,zz) in C else '.' for x in range(34)))
T=collections.Counter(); [T.update(c) for c in C.values()]
for q,n in T.most_common(70): print(n,q)
pickle.dump({k:dict(c) for k,c in C.items()},open('/dev/shm/chunkcost.pkl','wb'))
