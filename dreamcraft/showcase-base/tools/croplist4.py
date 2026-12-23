import numpy as np, collections
d=np.load('live.npz',allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]
R=[i for i,q in enumerate(s) if q.startswith('rusticdelight:')]; c=collections.Counter()
for i in R:
    n=int((v==i).sum()); c[s[i].split('[')[0]]+=n
print(c.most_common(60))
R=[i for i,q in enumerate(s) if 'rusticdelight' in q and 'age=' in q]; L=[(int(x)-272,int(y)+32,int(z)-248,s[v[y,z,x]]) for y,z,x in np.argwhere(np.isin(v,R))]; print(len(L)); print(L[:60])
