"""stor.py [NPZ]: simulates Tom's Simple Storage on the design: cable networks, what every connector block finds, bridges between
networks, and what each terminal can see.  Local coordinates only."""
import sys,re,json,collections
import numpy as np
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'
d=np.load(sys.argv[1] if len(sys.argv)>1 else BASE+'full.npz',allow_pickle=True); v=d['v']; S=[str(q) for q in d['s']]
B={}
for l in open(BASE+'blocks.jsonl'): b=json.loads(l); B[b['id']]=b
D=dict(down=(0,-1,0),up=(0,1,0),north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0)); O=dict(down='up',up='down',north='south',south='north',west='east',east='west')
def st(p):
    x,y,z=p
    return S[v[y-32,z+248,x+272]] if 32<=y<320 and -272<=x<272 and -248<=z<248 else ''
def nm(s): s=s.split('[')[0]; return s if ':' in s else 'minecraft:'+s if s else ''
def pr(s,k): m=re.search(r'[\[,]%s=([^,\]]+)'%k,s); return m[1] if m else None
def add(p,k): a=D[k]; return (p[0]+a[0],p[1]+a[1],p[2]+a[2])
ids=[i for i,q in enumerate(S) if nm(q).startswith('toms_storage:')]
N={(int(x)-272,int(y)+32,int(z)-248):S[v[y,z,x]] for y,z,x in np.argwhere(np.isin(v,np.array(ids,v.dtype)))}
CAB=('toms_storage:inventory_cable','toms_storage:inventory_cable_framed'); IC='toms_storage:inventory_connector'; CC='toms_storage:inventory_cable_connector'; HOP='toms_storage:basic_inventory_hopper'; EM='toms_storage:level_emitter'; TERM=('toms_storage:storage_terminal','toms_storage:crafting_terminal')
def node(n): return n in CAB or n in(IC,CC,HOP,EM)
def cf(s,dr):
    n=nm(s)
    if n in CAB or n==IC: return True
    if n==CC: return pr(s,'facing')!=dr
    if n in(HOP,EM): return pr(s,'facing') in(dr,O[dr])
    return False
def nxt(s):
    n=nm(s)
    if n in CAB: return [k for k in D if pr(s,k)=='true']
    if n==CC: f=pr(s,'facing'); return [k for k in D if k!=f and pr(s,k)=='true']
    if n==IC: return list(D)
    return []
# networks: walk from every cable / connector
net={}; G=[]
for p,s in N.items():
    if not node(nm(s)) or p in net or nm(s) in(HOP,EM): continue
    st_=[(p,None)]; seen=set(); 
    while st_:
        q,fr=st_.pop()
        if q in seen: continue
        t=N.get(q)
        if not t or not node(nm(t)) or (fr and not cf(t,fr)): continue
        seen.add(q)
        for k in nxt(t): st_.append((add(q,k),O[k]))
    i=len(G); G.append(seen)
    for q in seen: net.setdefault(q,i)
INV=re.compile(r'(chest|barrel|drawers|storagedrawers:(\w+_)?controller|compacting|cabinet|shulker|hopper|storage_unit|crate|_shelf$|bookshelf$|furnace$|smoker|brewing|dispenser|dropper|crafter|cupboard|fridge|counter|oven|bookcase|jar|basket|pantry|locker|trash)')
NOT=re.compile(r'^(minecraft:(bookshelf|crafting_table|ender_chest)|toms_storage:|cobblefurnies:.*table)')
def inv(s): n=nm(s); return bool(n) and (bool(B.get(n,{}).get('be')) or 'bookshelf' in n) and bool(INV.search(n)) and not NOT.search(n) or n in('techreborn:crude_storage_unit','techreborn:basic_storage_unit','techreborn:advanced_storage_unit','techreborn:industrial_storage_unit','techreborn:quantum_storage_unit')
found={}
for p,s in N.items():
    if nm(s)!=IC: continue
    L={}; todo=[p]; ch={p}
    while todo:
        c=todo.pop()
        for k in D:
            q=add(c,k)
            if q in ch or sum((a-b)**2 for a,b in zip(p,q))>=256: continue
            ch.add(q); t=st(q); n=nm(t)
            if n in('toms_storage:trim','toms_storage:painted_trim'): todo.append(q)
            elif inv(t): L[q]=n; todo.append(q)
    found[p]=L
# contents of a network, bridges followed
def content(i,seen=()):
    R={}
    for p in G[i]:
        s=N[p]; n=nm(s)
        if n==IC: R.update(found[p])
        elif n==CC:
            q=add(p,pr(s,'facing')); t=st(q)
            if nm(t)==IC:
                j=net[q]
                if j!=i and j not in seen: R.update(content(j,seen+(i,)))
            elif t: R[q]=nm(t)
    return R
if __name__=='__main__':
    print(len(G),'networks'); 
    for i in sorted(range(len(G)),key=lambda i:-len(G[i])):
        T=collections.Counter(nm(N[p]).split(':')[1] for p in G[i]); c=sum(T[k] for k in('inventory_connector','inventory_cable_connector')); own=collections.Counter()
        for p in G[i]:
            n=nm(N[p])
            if n==IC: own.update(q.split(':')[1] for q in found[p].values())
            if n==CC: q=st(add(p,pr(N[p],'facing'))); own['-> '+nm(q).split(':')[-1]]+=1
        print(f'{len(G[i]):5d} cells {c:3d} connectors  cost {len(G[i])*c:7d}  at {min(G[i])} ',dict(T),'|',dict(own.most_common(12)))
    print('sum of cost',sum(len(g)*sum(nm(N[p]) in(IC,CC) for p in g) for g in G))
    AL={}
    for i in range(len(G)): AL.update(content(i))
    print('storage blocks reached by any network',len(AL))
    for p,s in sorted(N.items()):
        if nm(s) in TERM:
            q=add(p,pr(s,'facing')); i=net.get(q)
            if i is None: print('TERMINAL WITHOUT NETWORK',p,s); continue
            R=content(i); miss=[k for k in AL if k not in R]; print(nm(s).split(':')[1],p,'network of',len(G[i]),'cells sees',len(R),'storage blocks, misses',len(miss),miss[:4])
        if nm(s)==HOP:
            f=pr(s,'facing'); b=add(p,O[f]); t=add(p,f); e=[(k,net.get(k)) for k in(b,t)]
            if all(j is None for _,j in e): print('HOPPER WITHOUT NETWORK',p,s,st(b),st(t))
            for k,j in e:
                if j is not None and nm(st(k))!=IC and not any(nm(N[c])==IC for c in G[j]): print('HOPPER on a network without connector block',p,s)
