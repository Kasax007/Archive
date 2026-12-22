"""trnets.py DESIGN.npz : every power network (Tech Reborn and Energized Power cables): number of cables, extent, what is attached.  Local coordinates."""
import numpy as np, collections, re, sys
z=np.load(sys.argv[1],allow_pickle=True); v=z['v']; s=[str(q) for q in z['s']]
cab=np.array([bool(re.match(r'^(techreborn|energizedpower|raft):\w+_cable(\[|$)',q)) for q in s]); P={(int(x),int(y),int(zz)):s[v[y,zz,x]].split('[')[0] for y,zz,x in np.argwhere(cab[v])}
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; seen=set(); N=[]
for p in P:
    if p in seen: continue
    st=[p]; seen.add(p); C=[]; A=collections.Counter()
    while st:
        q=st.pop(); C.append(q)
        for d in D:
            r=(q[0]+d[0],q[1]+d[1],q[2]+d[2])
            if r in P:
                if r not in seen and P[r].split(':')[0]==P[q].split(':')[0]: seen.add(r); st.append(r)
            elif 0<=r[0]<544 and 0<=r[1]<288 and 0<=r[2]<496:
                n=s[v[r[1],r[2],r[0]]].split('[')[0]
                if n.split(':')[0] in('techreborn','energizedpower','raft','rftoolsutility','rftoolspower','rftoolsbuilder','rftoolsdim','rftoolscontrol','rftoolsstorage','rftoolsbase','elevatorid','waystones','modern_industrialization') and not re.search('casing|_wall|_block$|_stairs|_slab|cable',n): A[n.split(':')[1]]+=1
    N.append((len(C),collections.Counter(P[c].split(':')[1] for c in C),[min(c[i] for c in C)-(272,-32,248)[i] for i in range(3)],[max(c[i] for c in C)-(272,-32,248)[i] for i in range(3)],A))
print(len(N),'networks,',len(P),'cables')
for n,k,a,b,A in sorted(N,key=lambda q:-q[0])[:int(sys.argv[2]) if len(sys.argv)>2 else 40]: print(n,dict(k),a,b,dict(A.most_common(9)))
