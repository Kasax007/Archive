"""tomnets.py DESIGN.npz : the storage networks (Tom's cables): cables, connectors, terminals, extent, chunks.  Local coordinates."""
import numpy as np, collections, re, sys, pickle
z=np.load(sys.argv[1],allow_pickle=True); v=z['v']; s=[str(q) for q in z['s']]
cab=np.array([bool(re.match(r'^toms_storage:(inventory_cable|inventory_cable_framed|inventory_cable_connector|inventory_cable_connector_filtered|inventory_interface|inventory_connector|inventory_cable_connector_framed)(\[|$)',q)) for q in s]); P={(int(x)-272,int(y)+32,int(zz)-248):s[v[y,zz,x]] for y,zz,x in np.argwhere(cab[v])}
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]; F=dict(up=(0,1,0),down=(0,-1,0),north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0)); seen=set(); N=[]
at=lambda p: s[v[p[1]-32,p[2]+248,p[0]+272]] if -272<=p[0]<272 and 32<=p[1]<320 and -248<=p[2]<248 else ''
fac=lambda q: F[re.search(r'facing=(\w+)',q)[1]] if 'facing=' in q else None
for p in P:
    if p in seen: continue
    st=[p]; seen.add(p); C=[]
    while st:
        q=st.pop(); C.append(q)
        for d in D:
            r=tuple(a+b for a,b in zip(q,d))
            if r not in P or r in seen: continue
            if 'connector' in P[q] and 'cable_connector' in P[q] and fac(P[q])==d: continue     # a cable connector looks at its block, it does not go on there
            if 'cable_connector' in P[r] and fac(P[r])==tuple(-a for a in d): continue
            seen.add(r); st.append(r)
    con=[(q,P[q].split('[')[0].split(':')[1].replace('inventory_',''),at(tuple(a+b for a,b in zip(q,fac(P[q])))).split('[')[0].split(':')[-1] if fac(P[q]) else '') for q in C if 'connector' in P[q]]
    N.append((len(C),con,C))
N.sort(key=lambda q:-q[0]); pickle.dump(N,open('/dev/shm/tomnets.pkl','wb'))
for n,con,C in N:
    ch={((c[0]+272)//16,(c[2]+248)//16) for c in C}; print(n,'cables',len(ch),'chunks',[min(c[i] for c in C) for i in range(3)],[max(c[i] for c in C) for i in range(3)],'| nodes',len(con),[(q,k.replace('cable_connector','CC').replace('connector','IC'),b) for q,k,b in con])
