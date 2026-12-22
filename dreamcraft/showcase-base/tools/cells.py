"""cells.py NPZ x0,z0,x1,z1 y0 y1 : prints what stands in a small box of the design (local coordinates), one map per level"""
import sys,numpy as np
d=np.load(sys.argv[1],allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]; x0,z0,x1,z1=map(int,sys.argv[2].split(',')); K={}
for y in range(int(sys.argv[3]),int(sys.argv[4])+1):
    print('y',y,'  x',x0,'..',x1)
    for z in range(z0,z1+1):
        r=[]
        for x in range(x0,x1+1):
            q=S[V[y-32,z+248,x+272]].split('[')[0].split(':')[-1]
            q='' if q in('','air','cave_air') else q
            if q and q not in K: K[q]=(chr(ord('A')+len(K)) if len(K)<26 else chr(ord('a')+len(K)-26) if len(K)<52 else chr(0x391+len(K)-52))
            r.append(K[q] if q else '.')
        print('%5d '%z,''.join(r))
print({v:k for k,v in K.items()})
