"""fluids.py [k0 k1]: blocks that changed between two saves (default b -> c, after every fluid got a tick); local coordinates only"""
import sys,collections,numpy as np,cmp,exp
a,b=(sys.argv[1:3]+['b','c'])[:2] if len(sys.argv)>2 else ('b','c')
W0,s0,_=cmp.world(f'chk/{a}??.gz'); W1,s1,_=cmp.world(f'chk/{b}??.gz'); v,s,bb,p,tb,_,_=exp.load()
m={q:i for i,q in enumerate(s0)}; t=np.array([m.get(q,-9) for q in s1]+[-1],np.int32)[W1]; D=(t!=W0); print('changed cells',int(D.sum()))
F=np.array(['water' in q or 'lava' in q or 'bubble' in q or 'oil' in q for q in s1]+[False])[W1]; F0=np.array(['water' in q or 'lava' in q or 'bubble' in q for q in s0]+[False])[W0]
own=(v!=bb)
c=collections.Counter(); ex={}
for y,z,x in np.argwhere(D):
    k=(s0[W0[y,z,x]].split('[')[0].replace('minecraft:',''),s1[W1[y,z,x]].replace('minecraft:','')[:60],'fluid' if F[y,z,x] or F0[y,z,x] else ''); c[k]+=1; ex.setdefault(k,[]).append((int(x)-272,int(y)+32,int(z)-248))
for k,n in c.most_common(45): print(n,k,ex[k][:3])
# regions of new water: boxes
f=D&F&(np.arange(288)[:,None,None]+32>=64); P=np.argwhere(f); print('fluid cells above the sea that changed',len(P))
seen=set(); S={tuple(q) for q in P.tolist()}
while S:
    q=S.pop(); st=[q]; comp=[q]
    while st:
        a=st.pop()
        for dy in(-1,0,1):
            for dz in(-1,0,1):
                for dx in(-1,0,1):
                    n=(a[0]+dy,a[1]+dz,a[2]+dx)
                    if n in S: S.remove(n); st.append(n); comp.append(n)
    A=np.array(comp); lo,hi=A.min(0),A.max(0); print(len(comp),'x',lo[2]-272,hi[2]-272,'y',lo[0]+32,hi[0]+32,'z',lo[1]-248,hi[1]-248)
