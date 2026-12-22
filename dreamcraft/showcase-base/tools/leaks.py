"""leaks.py [NPZ]: water and lava of the design that would run out: a fluid cell with an open cell beside or below it.  Local coordinates."""
import sys,re,collections,json,numpy as np
F=[a for a in sys.argv[1:] if a.endswith('.npz')] or ['/tmp/claude-0/s/227496826151/scratchpad/base/full.npz']
d=np.load(F[0],allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]
t=np.load('/tmp/claude-0/s/227496826151/scratchpad/base/terrain/'+(__import__('os').environ.get('BASE_TERRAIN') or 'all')+'.npz',allow_pickle=True); bs=[str(q) for q in t['s']]; mm={q:i for i,q in enumerate(s)}; b=np.array([mm.get(q,-1) for q in bs],np.int32)[t['v']]
B={}
for l in open('/tmp/claude-0/s/227496826151/scratchpad/base/blocks.jsonl'):
    q=json.loads(l); B[q['id']]=q
OPEN=re.compile(r'(^|:)(air|cave_air|void_air)$|carpet|(^|_)torch$|flower|_petals|grass$|fern$|sapling|_tulip|poppy|dandelion|azure_bluet|oxeye|cornflower|allium|orchid|lily_of|rail$|redstone_wire|repeater|comparator|lever|_button|snow$|vine|mushroom$|roots$|sprouts$|dead_bush|candle$|_crop$|wheat$|moss_carpet|glow_lichen|cobweb|fire$|head$|skull$|sugar_cane|leaf_litter|bush$')
def name(i): return s[i].split('[')[0]
op=np.zeros(len(s),bool); fl=np.zeros(len(s),bool)
for i,q in enumerate(s):
    n=q.split('[')[0]
    if n in('minecraft:water','minecraft:lava','minecraft:bubble_column'): fl[i]=True
    elif 'waterlogged=true' in q: fl[i]=True
    elif re.search('seagrass|kelp|coral|sea_grapes',n): pass
    elif q=='' or OPEN.search(n) and 'block' not in n and 'grass_block' not in n: op[i]=True
src=np.array([fl[i] and not re.search(r'level=[1-9]',q) for i,q in enumerate(s)])
S=src[v]; O=op[v]; O[v==0]|=(s[0]=='' or 'air' in s[0]); own=(v!=b)
L=collections.defaultdict(list)
for dy,dz,dx,nm in((-1,0,0,'below'),(0,0,1,'east'),(0,0,-1,'west'),(0,1,0,'south'),(0,-1,0,'north')):
    N=np.roll(O,(-dy,-dz,-dx),(0,1,2)); W=np.roll(own,(-dy,-dz,-dx),(0,1,2)); m=S&N&(own|W)
    for y,z,x in np.argwhere(m): L[(int(x)-272,int(y)+32,int(z)-248)].append(nm)
P=set(L); print('leaking cells',len(P)); seen=set(); R=[]
for p in sorted(P):
    if p in seen: continue
    st=[p]; seen.add(p); c=[]
    while st:
        a=st.pop(); c.append(a)
        for dx in(-2,-1,0,1,2):
            for dy in(-2,-1,0,1,2):
                for dz in(-2,-1,0,1,2):
                    q=(a[0]+dx,a[1]+dy,a[2]+dz)
                    if q in P and q not in seen: seen.add(q); st.append(q)
    R.append(c)
for c in sorted(R,key=lambda c:-max(q[1] for q in c)):
    x=[q[0] for q in c]; y=[q[1] for q in c]; z=[q[2] for q in c]; p=c[0]
    print(len(c),'x',min(x),max(x),'y',min(y),max(y),'z',min(z),max(z),'|',p,name(v[p[1]-32,p[2]+248,p[0]+272]).replace('minecraft:',''),L[p])
