"""nets.py [save]: every power cable network of the built base: energy in the cables, machines touching it.  Local coordinates only."""
import re,sys,collections
import works
K=sys.argv[1] if len(sys.argv)>1 else 'b'
E=works.load(K); I={k:works.ident(t) for k,t in E.items()}
CB=re.compile(r'^(techreborn:cable|energizedpower:\w+_cable|raft:cable\w*)$')
C={k for k,i in I.items() if CB.match(i)}; seen=set(); N=[]
D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
EN=lambda k:works.energy(E[k])
for k in sorted(C):
    if k in seen: continue
    st=[k]; comp=[]; seen.add(k)
    while st:
        a=st.pop(); comp.append(a)
        for d in D:
            q=(a[0]+d[0],a[1]+d[1],a[2]+d[2])
            if q in C and q not in seen: seen.add(q); st.append(q)
    N.append(comp)
for comp in sorted(N,key=lambda c:-len(c)):
    M=collections.OrderedDict()
    for a in comp:
        for d in D:
            q=(a[0]+d[0],a[1]+d[1],a[2]+d[2])
            if q in C or q not in E or EN(q) is None: continue
            M[q]=1
    e=sum(EN(a) or 0 for a in comp); z=sum(1 for a in comp if not EN(a)); T=collections.Counter(I[q].split(':')[1] for q in M)
    print(f'{len(comp):4d} cables, energy {e}, empty cables {z}, at {comp[0]} | '+', '.join(f'{n}x {i}' for i,n in T.most_common(9))+' | machines without energy: '+str([(I[q].split(":")[1],q) for q in M if not EN(q)][:6]))
