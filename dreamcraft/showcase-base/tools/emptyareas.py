"""emptyareas.py NPZ PKL NAME 'x,y,z' 'x0,y0,z0,x1,y1,z1' [MIN] : indoor floor that a player can walk to and that has nothing to look at within 2 blocks (local coordinates)"""
import os, sys, re, pickle, collections, numpy as np, walk
walk.load(sys.argv[1]); V=walk.V; S=walk.S; nm=sys.argv[3]; a=tuple(float(q) for q in sys.argv[4].split(',')); B=[int(q) for q in sys.argv[5].split(',')]; MIN=int(sys.argv[6]) if len(sys.argv)>6 else 12
HI,WI=int(os.environ.get("HI",9)),int(os.environ.get("WI",15))
R=walk.reach(tuple(int(q) if i!=1 else q for i,q in enumerate(a)),tuple(B)); print(f'== {nm}: {len(R)} places can be walked to')
NOT=re.compile(r'(planks|bricks?|tiles?|stone|cobble\w*|deepslate|log|wood|stem|hyphae|concrete|terracotta|glass|slab|stairs|wall|fence|pane|dirt|grass_block|sand|sandstone|gravel|podzol|moss_block|andesite|diorite|granite|calcite|tuff|basalt|quartz\w*|obsidian|purpur\w*|prismarine|leaves|ice|snow_block|snow|mud|clay|netherrack|nylium|froglight|sea_lantern|glowstone|carpet|lantern|torch|light|button|plate|door|trapdoor|end_rod|shingles|pavers?|plates|smooth\w*|polished\w*|column|pillar\w*|beam|railing|window\d?|panels?|mosaic|paving|flagstone|roof|water|daub|awning|rod|chain|ladder|air|vine|elevator\w*|connector|cable|pipe\w*)$')
dec=np.array([bool(i) and not NOT.search(q.split('[')[0].split(':')[-1]) and not re.search(r'(factory_blocks|chisel|rechiseled|connectedglass|stoneworks|mcwpaths|mcwroofs|mcwwindows|mcwstairs):',q) for i,q in enumerate(S)])
x0,y0,z0,x1,y1,z1=B; p=3; sl=(slice(max(0,y0-32-2),y1-32+4+HI),slice(max(0,z0+248-p),z1+248+p+1),slice(max(0,x0+272-p),x1+272+p+1)); v=V[sl]; oy,oz,ox=sl[0].start+32,sl[1].start-248,sl[2].start-272
D=dec[v]
d=pickle.load(open(sys.argv[2],'rb')); E=d.get('ENT') if isinstance(d,dict) else d[-1]
for e in E or []:
    x,y,z=int(np.floor(e[1])),int(np.floor(e[2])),int(np.floor(e[3])); i=(y-oy,z-oz,x-ox)
    if all(0<=i[k]<D.shape[k] for k in range(3)) and not re.search(r'text_display|interaction|marker',e[0]): D[i]=True
del d
N=D.copy()
for ax,r in((0,3),(1,2),(2,2)):
    M=N.copy()
    for k in range(1,r+1):
        for s in((k,-1) if ax else (k,-1)):
            pass
        a_=[slice(None)]*3; b_=[slice(None)]*3; a_[ax]=slice(None,-k); b_[ax]=slice(k,None)
        M[tuple(a_)]|=N[tuple(b_)]                      # things above / beyond
        if ax: M[tuple(b_)]|=N[tuple(a_)]
        elif k==1: M[tuple(b_)]|=N[tuple(a_)]
    N=M
solid=np.array([walk.SH[i][1]-walk.SH[i][0]>.6 or 'pane' in q or 'glass' in q or 'door' in q for i,q in enumerate(S)])[v]
def inside(i):
    y,z,x=i
    if not solid[y+2:y+2+HI,z,x].any(): return False
    n=0
    for dz,dx in((1,0),(-1,0),(0,1),(0,-1)):
        for k in range(1,WI):
            c=(y+1,z+dz*k,x+dx*k)
            if not(0<=c[1]<solid.shape[1] and 0<=c[2]<solid.shape[2]): break
            if solid[c]: n+=1; break
    return n==4
C=set(); I=0
for (x,z,f) in R:
    i=(int(np.floor(f+.51))-oy,z-oz,x-ox)
    if not(0<=i[0]<D.shape[0]-1): continue
    if inside(i):
        I+=1
        if not N[i]: C.add((x,i[0]+oy,z))
print(f'   indoors: {I}, with nothing near: {len(C)}'); G=[]
while C:
    s=C.pop(); g=[s]; q=[s]
    while q:
        x,y,z=q.pop()
        for dx in(-1,0,1):
            for dz in(-1,0,1):
                for dy in(-1,0,1):
                    c=(x+dx,y+dy,z+dz)
                    if c in C: C.remove(c); g.append(c); q.append(c)
    G.append(g)
G.sort(key=len,reverse=True)
for g in G:
    if len(g)<MIN: break
    X=[c[0] for c in g]; Y=[c[1] for c in g]; Z=[c[2] for c in g]; print(f'   {len(g):4d} cells  x {min(X)}..{max(X)}  y {min(Y)}..{max(Y)}  z {min(Z)}..{max(Z)}')
