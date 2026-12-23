"""roomcheck.py NPZ [MINAREA] : covered, walled-in rooms of the base and how much of their floor is furnished (local coordinates)"""
import sys, re, collections, numpy as np, walk
walk.load(sys.argv[1]); V=walk.V; S=walk.S; SH=walk.SH; OY,OZ,OX=32,-248,-272
BOX=[int(q) for q in sys.argv[3].split(',')] if len(sys.argv)>3 else None      # x0,x1,z0,z1,y0,y1 : only this part (small memory)
if BOX:
    a=max(0,BOX[4]-34),max(0,BOX[2]+248-16),max(0,BOX[0]+272-16); V=V[a[0]:BOX[5]-32+13,a[1]:BOX[3]+248+17,a[2]:BOX[1]+272+17].copy(); walk.V=None; OY+=a[0]; OZ+=a[1]; OX+=a[2]
MIN=int(sys.argv[2]) if len(sys.argv)>2 else 16
STR=re.compile(r'(planks|bricks?|tiles?|stone|cobble\w*|deepslate|log|wood|stem|hyphae|concrete|terracotta|wool|glass|slab|stairs|wall|fence|pane|dirt|grass_block|sand|sandstone|gravel|podzol|moss_block|andesite|diorite|granite|calcite|tuff|basalt|quartz\w*|copper|iron_block|obsidian|end_stone\w*|purpur\w*|prismarine|leaves|ice|snow_block|mud|clay|netherrack|nylium|froglight|sea_lantern|glowstone|shroomlight|bars|railing|beam|pillar|plaster|timber|thatch|roof\w*|shingles?|tatami_floor|floor|panel|plating|casing|cable|pipe|block)$')
n=len(S); full=np.zeros(n,bool); struct=np.zeros(n,bool); air=np.zeros(n,bool)
for i,q in enumerate(S):
    m=q.split('[')[0].split(':')[-1]; a,b=SH[i]
    air[i]=i==0 or m in('air','cave_air','void_air','light'); struct[i]=bool(STR.search(m)) and not air[i]; full[i]=b>=.93 and a<=.1 and not air[i]
wat=np.array(walk.WAT)&~np.array([bool(re.search('waterlogged=true',q)) for q in S])
F=full[V]; T=struct[V]; A=air[V]; W=wat[V]; H,NZ,NX=V.shape
solidtop=F; empty=~(T&(F|True)); empty=empty&~W
floor=np.zeros_like(F); floor[1:-1]=solidtop[:-2]&empty[1:-1]&empty[2:]
cov=np.zeros_like(F)
for d in range(2,10): cov[:-d]|=T[d:]
def hit(axis,sgn,r=14):
    """a structure block within r cells in this direction at eye height"""
    B=np.zeros_like(F); E=np.zeros_like(F); E[:-1]=T[1:]
    for d in range(1,r+1):
        if axis==2: 
            if sgn>0: B[:,:,:-d]|=E[:,:,d:]
            else: B[:,:,d:]|=E[:,:,:-d]
        else:
            if sgn>0: B[:,:-d]|=E[:,d:]
            else: B[:,d:]|=E[:,:-d]
    return B
walls=sum(hit(a,s).astype(np.uint8) for a in(1,2) for s in(1,-1)); room=floor&cov&(walls>=4); del walls,cov,floor
dec=(~A&~T&~W)
R=[]
for k in range(H):
    m=room[k]
    if not m.any(): continue
    left=set(zip(*np.nonzero(m)))
    while left:
        s=left.pop(); C=[s]; Q=[s]
        while Q:
            z,x=Q.pop()
            for c in((z+1,x),(z-1,x),(z,x+1),(z,x-1)):
                if c in left: left.remove(c); C.append(c); Q.append(c)
        if len(C)<MIN: continue
        d=sum(bool(dec[k:k+4,z,x].any()) for z,x in C); zs=[c[0] for c in C]; xs=[c[1] for c in C]
        R.append((len(C)-d,len(C),d/len(C),k+OY,min(xs)+OX,max(xs)+OX,min(zs)+OZ,max(zs)+OZ))
R.sort(reverse=True)
if BOX: R=[r for r in R if BOX[0]<=r[4] and r[5]<=BOX[1] and BOX[2]<=r[6] and r[7]<=BOX[3] and BOX[4]<=r[3]<=BOX[5]]; R.sort(key=lambda r:(r[4]//14,r[6]//14,r[3]))
print(len(R),'rooms with',MIN,'cells or more; free cells | area | furnished | y | x | z')
for r in R[:90]: print(f'{r[0]:4d} | {r[1]:4d} | {r[2]*100:3.0f} % | y {r[3]} | x {r[4]}..{r[5]} | z {r[6]}..{r[7]}')
