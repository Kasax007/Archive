"""where.py: in which district a mod is shown (blocks of the design and items in its block entities and frames).  Little memory: one array only.
Prints per mod the districts with the most of its blocks; local design coordinates, no world position."""
import collections, json, os, pickle, re, sys
import numpy as np
BASE=os.path.dirname(os.path.abspath(__file__)); X0,Y0,Z0=-272,32,-248
# name: x0,x1,y0,y1,z0,z1 (first match wins)
D=[('The Deep',30,92,100,131,-20,40),('The Vault',28,95,131,164,-65,-4),('Great Works',28,95,126,158,-3,62),('Court of Worlds',25,95,156,175,19,75),('Zitadelle',-5,130,156,300,-85,75),
   ('Beacon Hill',110,152,120,320,-75,-20),('Ember Forge',165,272,32,195,-60,75),('End Spire',150,272,120,320,-215,-90),('Winter Market',5,140,140,320,-248,-110),('Luftschiff',-70,4,170,320,-175,-120),
   ('Villa',-178,-104,140,320,-88,-14),('Marktdorf',-150,-40,140,320,-248,-140),('Coral Cove',-272,-60,32,139,-248,-80),('Sakura Garden',-272,-172,130,320,-90,40),
   ('Wild Island',-272,-116,32,320,34,215),('Hollow Hill',-125,-31,120,320,146,248),('Crooked Tower',-100,2,130,320,40,132),('Harvest Isle',-31,112,100,320,105,248),('Tech Isle',112,272,60,320,85,248)]
f=sys.argv[1] if len(sys.argv)>1 else BASE+'/full17'
z=np.load(f+'.npz',allow_pickle=True); v=z['v']; S=[str(q) for q in z['s']]; ns=['' if not q else (q.split('[')[0].split(':')[0] if ':' in q.split('[')[0] else 'minecraft') for q in S]
left=np.ones(v.shape,bool); M=collections.defaultdict(collections.Counter); K=collections.defaultdict(lambda:collections.defaultdict(collections.Counter))
for n,x0,x1,y0,y1,z0,z1 in D+[('zwischen den Inseln',-272,271,32,319,-248,247)]:
    s=(slice(max(y0-Y0,0),y1+1-Y0),slice(max(z0-Z0,0),z1+1-Z0),slice(max(x0-X0,0),x1+1-X0)); a=v[s][left[s]]; left[s]=False
    c=np.bincount(a,minlength=len(S))
    for i in np.nonzero(c)[0]:
        if ns[i] and ns[i]!='minecraft': M[ns[i]][n]+=int(c[i]); K[ns[i]][n][S[i].split('[')[0].split(':')[1]]+=int(c[i])
out={m:{d:dict(K[m][d].most_common(12)) for d,_ in M[m].most_common(6)} for m in M}
json.dump(dict(count={m:dict(c.most_common()) for m,c in M.items()},blocks=out),open(BASE+'/out/where.json','w'))
for m,c in sorted(M.items(),key=lambda a:-sum(a[1].values())): print(m,sum(c.values()),'|',', '.join(f'{d} {n}' for d,n in c.most_common(4)))
