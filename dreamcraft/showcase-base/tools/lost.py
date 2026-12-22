"""lost.py [save]: blocks of the design that are not in the world any more (or stand there as another block): popped carpets, flowers, rails, fallen sand.  Local coordinates."""
import sys,collections,numpy as np
k=(sys.argv[1:]+['b'])[0]; sys.argv=['x']
import cmp,exp
v,s,b,p,tb,_,_=exp.load(); B=exp.blocks(); T,rock=exp.targets(v,s,b,B,p['BE'],tb); W,ws,E=cmp.world(f'chk/{k}??.gz')
ids={}; I=lambda q:ids.setdefault(q,len(ids)); A=np.array([I(q.split('[')[0] or 'minecraft:air') for q in s],np.int32)[v]; Q=np.array([I(q.split('[')[0]) for q in ws]+[-1],np.int32)[W]; back=list(ids)
D=(T>=0)&(A!=Q); C=collections.defaultdict(list)
for y,z,x in np.argwhere(D): C[(back[A[y,z,x]].replace('minecraft:',''),back[Q[y,z,x]].replace('minecraft:',''))].append((int(x)-272,int(y)+32,int(z)-248))
for a,q in sorted(C.items(),key=lambda e:-len(e[1])): print(len(q),*a,q[:12])
