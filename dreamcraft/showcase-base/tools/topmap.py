"""topmap.py x0 x1 z0 z1 ymax [NPZ]: the topmost blocks below ymax as letters with a legend (local coordinates)"""
import numpy as np, sys, collections
x0,x1,z0,z1,ym=map(int,sys.argv[1:6]); d=np.load(sys.argv[6] if len(sys.argv)>6 else 'live.npz',allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]
nm=np.array([q.split('[')[0] for q in s]); air=np.isin(nm,['minecraft:air','minecraft:cave_air','minecraft:light','']); sub=v[:ym-32,z0+248:z1+249,x0+272:x1+273]; sol=~air[sub]
top=np.where(sol.any(0),sol.shape[0]-1-sol[::-1].argmax(0),0); I=np.take_along_axis(sub,top[None],0)[0]; c=collections.Counter(nm[q] for q in I.ravel())
L='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+*=%&$!?'; K={n:L[i] if i<len(L) else '~' for i,(n,_) in enumerate(c.most_common())}
print('x from',x0)
for a in range(I.shape[0]): print('%5d '%(a+z0)+''.join(K[nm[q]] for q in I[a])+'  '+' '.join(str(int(t)+32) for t in top[a][::6]))
print(' '.join(f'{K[n]}={n.split(":")[1]}({k})' for n,k in c.most_common(50)))
