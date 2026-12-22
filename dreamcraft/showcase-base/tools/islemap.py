"""islemap.py TERRAIN.npz : heights of the ground around the user's little island (local coordinates only)"""
import sys, numpy as np
d=np.load(sys.argv[1],allow_pickle=True); print(d.files); V=d[d.files[0]]; print(V.shape)
S=[str(s) for s in d['s']] if 's' in d.files else None
X0,X1,Z0,Z1=-92,-64,-52,-14
A=V[:, Z0+248:Z1+1+248, X0+272:X1+1+272]
nm=lambda i: S[i].split('[')[0].split(':')[-1]
AIRY=[i for i in np.unique(A) if nm(i) in('air','cave_air','void_air')]
solid=~np.isin(A,AIRY)
top=np.where(solid[80:].any(0), solid.shape[0]-1-np.argmax(solid[::-1],0)+32, 0)
print('      '+' '.join(f'{x:4d}' for x in range(X0,X1+1)))
for k,z in enumerate(range(Z0,Z1+1)): print(f'{z:4d}  '+' '.join(f'{t:4d}' if t>100 else '   .' for t in top[k]))
from collections import Counter
print(Counter(nm(i) for i in A[80:][solid[80:]].ravel()).most_common(40))
