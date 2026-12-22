"""darkmap.py x0,z0,x1,z1 y0 y1: where the dark spots of dark.npz are (first dark floor from above): prints a map and the floor blocks"""
import sys, numpy as np, collections
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; d=np.load(BASE+'full_b5.npz',allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]; k=np.load(BASE+'dark.npz'); sp=np.unpackbits(k['out'])[:V.size].reshape(V.shape).astype(bool)
x0,z0,x1,z1=map(int,sys.argv[1].split(',')); y0,y1=int(sys.argv[2]),int(sys.argv[3]); c=collections.Counter()
A=sp[y0-32:y1-31,z0+248:z1+249,x0+272:x1+273]
for y,z,x in np.argwhere(A): c[S[V[y+y0-33,z+z0+248,x+x0+272]].split('[')[0]]+=1
print(int(A.sum()),c.most_common(12)); T=A.any(0); h=y0+A.shape[0]-1-A[::-1].argmax(0)
for z in range(T.shape[0]): print('%5d '%(z+z0)+''.join(chr(97+(h[z,x]-y0)%26) if T[z,x] else '.' for x in range(T.shape[1])))
