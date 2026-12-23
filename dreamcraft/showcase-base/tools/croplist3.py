import numpy as np
d=np.load('live.npz',allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]
g=lambda x,y,z:s[v[y-32,z+248,x+272]].replace('minecraft:','').split('[')[0]
for y in(63,62):
  for (x0,z0) in((-163,-181),(-145,-158)):
    print('y',y,'x0',x0)
    for z in range(z0,z0+6): print(z,' '.join('%-22s'%g(x,y,z)[:22] for x in range(x0,x0+8)))
