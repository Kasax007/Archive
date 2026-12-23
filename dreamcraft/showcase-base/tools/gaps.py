"""gaps.py DESIGN.npz : every place outside the wards that run all the time where a monster could appear: a floor whose top face is sturdy (also top slabs, double slabs, stairs upside down),
two cells above without a full collision (air, plants, carpets, snow) and no block light.  Needs dark.npz of the same design (dark.py).  Local coordinates only."""
import sys, json, re, pickle, collections, numpy as np
B0='/tmp/claude-0/s/227496826151/scratchpad/base/'; sys.path[:0]=[B0]; import mkbase
f=sys.argv[1]; z=np.load(f,allow_pickle=True); V=z['v']; S=[str(q) for q in z['s']]; BE=pickle.load(open(f.replace('.npz','.pkl'),'rb'))['BE']; B={}
for l in open(B0+'blocks.jsonl'): q=json.loads(l); B[q['id']]=q
F=[tuple(q) for q in mkbase.functional(V,S,BE)]; T={(a+i,b+j) for a,b in F for i in(-1,0,1) for j in(-1,0,1)}
n=len(S); fl=np.zeros(n,bool); fr=np.zeros(n,bool)
for i,s in enumerate(S):
    b=s.split('[')[0] or 'minecraft:air'; p=dict(q.split('=') for q in s.split('[')[1][:-1].split(',')) if '[' in s else {}; q=B.get(b) or {}; k=b.split(':')[-1]
    if k in('air','cave_air','void_air'): fr[i]=True; continue
    if 'glass' in k or 'leaves' in k or k in('bedrock','barrier','magma_block') or int(q.get('lmax') or 0)>=14: continue
    fl[i]=bool(q.get('full')) or p.get('type') in('top','double') and 'slab' in k or p.get('half')=='top' and 'stairs' in k
    fr[i]=not q.get('solid',True) and (any(w in k for w in('carpet','flower','petals','poppy','tulip','daisy','orchid','bluet','allium','vine','fern','sapling','bush','roots','sprouts','mushroom','rail')) or k in('grass','short_grass','tall_grass','snow','moss_carpet')) and 'railing' not in k
L=np.load(B0+'dark.npz')['L']; spot=np.zeros(V.shape,bool); spot[1:-1]=fl[V[:-2]]&fr[V[1:-1]]&fr[V[2:]]&(L[1:-1]==0)&(L[2:]<=1); spot[:60-32]=False      # (carpets and other thin things swallow the light in the simple model of dark.py: then the cell above counts)
P=np.argwhere(spot); Y,Z,X=P[:,0]+32,P[:,1]-248,P[:,2]-272; ok=np.zeros(len(P),bool); W=[]
for (x,y,zz),nb in BE.items():
    if set(re.findall(r'rftoolsutility:(\w+)_module',nb))!={'peaceful'}: continue
    g=lambda k:int(re.search(r'\b%s:(-?\d+)'%k,nb)[1])
    if ((x+272)//16,(zz+248)//16) not in T: continue
    r=g('radius'); W.append((x,zz,r)); ok|=((X-x)**2+(Z-zz)**2<=r**2)&(Y>=g('miny'))&(Y<=g('maxy'))
print('wards',len(W),'places without light',len(P),'outside the wards',int((~ok).sum())); O=P[~ok]; G=collections.defaultdict(list)
for y,zz,x in O: G[(int(x)//16*16-272,int(zz)//16*16-248,(int(y)+32)//8*8)].append((int(x)-272,int(y)+32,int(zz)-248,S[V[y-1,zz,x]].split('[')[0].split(':')[-1]))
for k,v in sorted(G.items()): print(k,len(v),v[0],collections.Counter(q[3] for q in v).most_common(3))
C=collections.Counter((S[V[y,zz,x]].split('[')[0] or 'air',S[V[y+1,zz,x]].split('[')[0] or 'air') for y,zz,x in O)
print('what is in the two cells above:'); [print('  ',k,v) for k,v in C.most_common(25)]
