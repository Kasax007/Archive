import numpy as np
d=np.load('live.npz',allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]
sc=[i for i,q in enumerate(s) if 'scarecrow' in q]; print([s[i] for i in sc][:6]); print([(int(x)-272,int(y)+32,int(z)-248,s[v[y,z,x]]) for y,z,x in np.argwhere(np.isin(v,sc))][:20])
cr=[i for i,q in enumerate(s) if q.startswith('raft:') and 'age=' in q and ('crop' in q or 'potatoes' in q)]
L=[(int(x)-272,int(y)+32,int(z)-248,s[v[y,z,x]]) for y,z,x in np.argwhere(np.isin(v,cr))]; print(len(L)); print(L)
g=lambda x,y,z:s[v[y-32,z+248,x+272]].replace('minecraft:','')
for (x0,z0) in((-164,-183),(-146,-160)):
    for z in range(z0,z0+10): print(z,' '.join('%-22s'%g(x,64,z)[:22] for x in range(x0,x0+9)))
