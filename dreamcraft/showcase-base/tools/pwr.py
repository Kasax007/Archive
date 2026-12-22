"""power networks of the design (local coordinates): cable cells, what touches them"""
import numpy as np, sys, re, collections
d=np.load(sys.argv[1] if len(sys.argv)>1 else 'full.npz',allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]; nm=[q.split('[')[0] for q in s]
D=((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))
cab=np.array([bool(re.match(r'techreborn:.*cable$|energizedpower:.*cable$',q)) for q in nm]); P={(int(x)-272,int(y)+32,int(z)-248) for y,z,x in np.argwhere(cab[v])}
g=lambda x,y,z:nm[v[y-32,z+248,x+272]] if -272<=x<272 and -248<=z<248 and 32<=y<320 else ''
seen=set(); R=[]
for p in sorted(P):
    if p in seen: continue
    st=[p]; seen.add(p); C=[]
    while st:
        q=st.pop(); C.append(q); a=g(*q)
        for dx,dy,dz in D:
            n=(q[0]+dx,q[1]+dy,q[2]+dz)
            if n in P and n not in seen and g(*n).split(':')[0]==a.split(':')[0]: seen.add(n); st.append(n)
    T=collections.Counter()
    for q in C:
        for dx,dy,dz in D:
            n=(q[0]+dx,q[1]+dy,q[2]+dz); b=g(*n)
            if b.startswith(('techreborn:','energizedpower:','rftools','raft:')) and n not in P and not re.search('casing|casin|wall|storage_block|refined',b): T[b.split(':')[1]]+=1
    R.append((len(C),tuple(min(c[i] for c in C) for i in range(3)),tuple(max(c[i] for c in C) for i in range(3)),collections.Counter(g(*c).split(':')[1] for c in C).most_common(2),T.most_common(9)))
R.sort(reverse=True); print(len(P),'cells',len(R),'networks')
for r in R[:int(sys.argv[2]) if len(sys.argv)>2 else 40]: print(r[0],r[1],r[2],[c[0][:22] for c in r[3]],' '.join(f'{a}:{b}' for a,b in r[4]))
