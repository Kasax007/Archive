"""areamap.py x0 x1 z0 z1 [NPZ]: top blocks of an area by letters with a legend (local coordinates)"""
import numpy as np, sys, collections
x0,x1,z0,z1=map(int,sys.argv[1:5]); d=np.load(sys.argv[5] if len(sys.argv)>5 else 'live.npz',allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]; X0,Y0,Z0=-272,32,-248
nm=np.array([q.split('[')[0] for q in s]); air=np.isin(nm,['minecraft:air','minecraft:cave_air','']); leaf=np.char.find(nm,'leaves')>=0
sub=v[:90-Y0,z0-Z0:z1-Z0+1,x0-X0:x1-X0+1]; solid=~(air[sub]|leaf[sub]); top=np.where(solid.any(0),solid.shape[0]-1-solid[::-1].argmax(0),0)
L='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+*=%&$!?'; c=collections.Counter(); I=np.take_along_axis(sub,top[None],0)[0]
for q in I.ravel(): c[nm[q]]+=1
K={n:L[i] if i<len(L) else '~' for i,(n,_) in enumerate(c.most_common())}; print('x from',x0,'; the second number: height of the row in the middle')
for a in range(I.shape[0]): print('%5d '%(a+z0)+''.join(K[nm[q]] for q in I[a])+'  '+' '.join(str(int(t)+Y0) for t in top[a][::8]))
print(' '.join(f'{K[n]}={n.split(":")[1]}({k})' for n,k in c.most_common(60)))
