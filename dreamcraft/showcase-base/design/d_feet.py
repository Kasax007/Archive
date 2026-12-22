"""Footpaths: from the court of worlds every district can be reached on foot.  Finds the places where a bridge misses the ground or a step is a
whole block high, and lays slabs there.  Uses the walk model of ../walk.py; runs after everything that stands on the islands."""
import sys, math, heapq, re, time, collections
sys.path.insert(0,'..')
import walk, kit
from kit import *
START=(60,160,34)
P=dict(citadel=(60,166,-20),waystone=(55,167,-33),library=(80,175,-36),home=(-81,171,2),tiny=(-80,137,-31),sakura=(-211,170,-15),tea=(-222,170,0),villa=(-140,173,-40),wizard=(-48,188,72),wizardtop=(-47,227,83),wild=(-185,195,178),hallow=(-50,174,179),
       farm=(56,147,128),winter=(69,177,-149),village=(-98,173,-186),beach=(-127,67,-167),lighthouse=(-114,101,-172),end=(187,201,-131),nether=(189,143,19),tech=(151,151,146),lime=(221,151,156),orange=(190,151,200),teal=(150,151,173),reactor=(209,151,138),
       pipes=(229,151,181),garden=(208,151,199),works=(62,135,46),deep=(60,119,14),vault=(60,141,-12),beacon=(133,161,-44),airship=(-30,197,-150))
PLANT=re.compile(r'grass$|fern|flower|petals|bush$|sapling|mushroom$|roots$|orchid|allium|bluet|tulip|daisy|cornflower|lily|peony|lilac|poppy|dandelion|sprouts|snow$|leaf_litter|clover|fungus|vine|moss_carpet|tendril|reed|mold|crystal_shard')
SLAB=[('quartz|calcite|diorite|marble','smooth_quartz_slab'),('blackstone|nether|basalt|magma','polished_blackstone_brick_slab'),('end_stone|purpur|chorus|end_|violecite','end_stone_brick_slab'),('concrete|andesite|copper|iron|smooth_stone','polished_andesite_slab'),
      ('deepslate|tuff|amethyst','deepslate_tile_slab'),('red_painted','dawnoftimebuilder:red_painted_oak_planks_slab'),('stone_brick|cobble|gravel|stone|dirt|grass|moss|podzol|mycelium|path|mud','mossy_stone_brick_slab'),('oak|birch','oak_slab'),('sand|palm|drift|raft','raft:palm_slab')]
def slab(under):
    n=name(under) if under else ''
    for p,s in SLAB:
        if re.search(p,n) and (s in B or 'minecraft:'+s in B): return s
    return 'spruce_slab'
def plant(x,y,z): i=get(x,y,z); return bool(i) and (x,y,z) not in kit.BE and bool(PLANT.search(name(i))) and not B.get(name(i),{}).get('full')
def empty(x,y,z): return get(x,y,z)==0 or plant(x,y,z)
def net(start,box=None):
    """places that can be reached and got back from; value = whole-block steps on the way"""
    fl,free,FACE=walk.floors,walk.free,walk.FACE; q=[(0,start[0],start[2],f) for f,_,_ in fl(start[0],start[2],start[1]-1.1,start[1]+1.1)]; best={(x,z,f):0 for _,x,z,f in q}; prev={}
    x0,x1,z0,z1=box or(-270,269,-246,245)
    while q:
        j,x,z,f=heapq.heappop(q); k0=(x,z,f)
        if best[k0]<j: continue
        def go(k,c):
            if j+c<best.get(k,999): best[k]=j+c; prev[k]=k0; heapq.heappush(q,(j+c,*k))
        if walk.at(x,int(math.ceil(f))-1,z) in walk.LIFT:
            for y in range(34,316):
                if walk.at(x,y,z) in walk.LIFT and free(x,y+1,z): go((x,z,y+1),0)
        lad=walk.LAD[walk.at(x,int(f),z)] or walk.LAD[walk.at(x,int(math.ceil(f))-1,z)]
        if lad:
            for h in(f+1,f-1):
                y=int(h)
                if (walk.LAD[walk.at(x,y,z)] or (h>f and walk.LAD[walk.at(x,y-1,z)])) and free(x,h,z): go((x,z,h),0)
        for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
            X,Z=x+dx,z+dz
            if not(x0<=X<=x1 and z0<=Z<=z1): continue
            for h,st,v in fl(X,Z,max(34,f-1.26),min(316,f+1.26)):
                up=h-f; c=1 if abs(up)>.61 else 0
                if c and up>0 and st and up<=1.01 and FACE[st]!=(-dx,-dz): c=0
                if c and up<0:
                    s0=walk.STAIR[walk.at(x,int(math.ceil(f))-1,z)]
                    if s0 and FACE[s0]!=(dx,dz): c=0
                if c and not free(X if up<0 else x,max(f,h),Z if up<0 else z): continue
                go((X,Z,h),c)
    return best,prev
def places(b,p,r=3):
    x,y,z=p; return [(b[k],k) for a in range(-r,r+1) for c in range(-r,r+1) for h,_,_ in walk.floors(x+a,z+c,y-2.1,y+2.1) for k in((x+a,z+c,h),) if k in b]
def somewhere(p):
    x,y,z=p; o=(0,1,-1,2,-2,3,-3); return next(((x+a,h,z+c) for a in o for c in o for h,_,_ in walk.floors(x+a,z+c,y-2.1,y+2.1)),None)
def mend(A,C,reach=11,most=16):
    """shortest row of new slabs from net A to net C"""
    G=collections.defaultdict(list)
    for x,z,f in A: G[(x//8,z//8)].append((x,z,f))
    near=[]
    for x,z,f in C:
        if (x,z,f) in A: continue
        m=min((math.hypot(X-x,Z-z)+abs(h-f)*2 for a in(-1,0,1) for c in(-1,0,1) for X,Z,h in G.get((x//8+a,z//8+c),())),default=99)
        if m<reach+4: near.append((m,x,z,f))
    if not near: return None
    q=[(0,x,z,f) for _,x,z,f in sorted(near)[:600]]; best={(x,z,f):0 for _,x,z,f in q}; prev={}; end=None
    while q:
        c,x,z,f=heapq.heappop(q); k0=(x,z,f)
        if best[k0]<c: continue
        if k0 in A: end=k0; break
        if c>most: break
        for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
            X,Z=x+dx,z+dz; ex=[h for h,_,_ in walk.floors(X,Z,f-.6,f+.6)]
            for h in ex:
                if c+.05<best.get((X,Z,h),99): best[(X,Z,h)]=c+.05; prev[(X,Z,h)]=k0; heapq.heappush(q,(c+.05,X,Z,h))
            if f*2!=int(f*2): continue
            for h in(f,f+.5,f-.5):
                if h in ex: continue
                y=math.ceil(h)-1
                if all(empty(X,y+k,Z) for k in(0,1,2,3)) and c+1<best.get((X,Z,h),99): best[(X,Z,h)]=c+1; prev[(X,Z,h)]=k0; heapq.heappush(q,(c+1,X,Z,h))
    if end is None: return None
    w=[end]
    while w[-1] in prev: w.append(prev[w[-1]])
    return w
def lay(w,A,C):
    """puts the slabs of a mended way, three wide where there is room"""
    n=0; un=next((get(x,math.ceil(f)-1,z) for x,z,f in w if (x,z,f) in A or (x,z,f) in C),0); s=slab(un)
    for i,(x,z,f) in enumerate(w):
        if (x,z,f) in A or (x,z,f) in C or any(abs(h-f)<.01 for h,_,_ in walk.floors(x,z,f-.1,f+.1)): continue
        a=w[max(0,i-1)]; b=w[min(len(w)-1,i+1)]; d=(b[0]-a[0],b[1]-a[1]); side=((0,1),(0,-1)) if abs(d[0])>=abs(d[1]) else ((1,0),(-1,0)); y=math.ceil(f)-1; t=st(s,type='top' if f==int(f) else 'bottom')
        for u,v in((0,0),*side):
            if (u or v) and (not all(empty(x+u,y+k,z+v) for k in(0,1,2,3)) or walk.floors(x+u,z+v,f-.6,f+.6)): continue
            for k in(0,1,2,3):
                if get(x+u,y+k,z+v): put1(x+u,y+k,z+v,'air')
            put1(x+u,y,z+v,t); n+=1
    return n,s
def smooth(b,prev,targets):
    """a slab in front of every whole-block step on the ways to the districts"""
    done=set(); n=0
    for p in targets:
        r=places(b,p)
        if not r: continue
        k=min(r)[1]
        while k in prev:
            o=prev[k]; up=k[2]-o[2]; lo,hi=(o,k) if up>0 else (k,o); d=(hi[0]-lo[0],hi[1]-lo[1])
            if b[k]>b[o] and abs(up)<=1.26 and (lo,hi) not in done and abs(d[0])+abs(d[1])==1:
                done.add((lo,hi))
                for s in(0,1,-1,2,-2):
                    x,z=lo[0]+s*abs(d[1]),lo[1]+s*abs(d[0]); f=lo[2]
                    if s and not(any(abs(h-f)<.01 for h,_,_ in walk.floors(x,z,f-.1,f+.1)) and any(abs(h-hi[2])<.3 for h,_,_ in walk.floors(x+d[0],z+d[1],hi[2]-.3,hi[2]+.3))): continue
                    y=int(math.floor(f+1e-6)); i=get(x,y,z)
                    if f==int(f) and all(empty(x,y+k,z) for k in(0,1,2)):
                        u=get(x,y-1,z)
                        for v in(1,2):
                            if get(x,y+v,z): put1(x,y+v,z,'air')
                        put1(x,y,z,st(slab(u),type='bottom')); n+=1
                    elif f*2==int(f*2) and i and 'type=bottom' in kit.S[i] and '_slab' in kit.S[i]: put1(x,y,z,kit.S[i].replace('type=bottom','type=double')); walk.init(kit.V,kit.S); n+=1
            k=o
    return n
def build():
    t=time.time()
    for q in [q for _,q in SLAB]+['spruce_slab']:
        if q in B or 'minecraft:'+q in B: [sid(st(q,type=k)) for k in('top','bottom','double')]
    walk.init(kit.V,kit.S); walk.SWIM=False; b,pr=net(START)
    for r in range(3):          # join the separate nets
        ch=0
        for n,p in P.items():
            if places(b,p): continue
            s=somewhere(p)
            if s is None: print('footpaths: nobody can stand at',n,p); continue
            c,_=net(s); w=mend(b,c)
            if w is None: print('footpaths:',n,'has no way within reach,',len(c),'places'); continue
            m,q=lay(w,b,c); walk.init(kit.V,kit.S); print('footpaths:',n,'joined with',m,'x',q,'at',(w[0][0],round(w[0][2],1),w[0][1]),'->',(w[-1][0],round(w[-1][2],1),w[-1][1])); ch+=m; b,pr=net(START)
        if not ch: break
    for r in range(7):          # and take the whole-block steps out of the ways
        a={n:(min(places(b,p))[0] if places(b,p) else None) for n,p in P.items()}
        if r==0: print('footpaths: whole-block steps before',{k:v for k,v in a.items() if v!=0})
        m=smooth(b,pr,list(P.values()))
        if not m: break
        walk.init(kit.V,kit.S); b,pr=net(START)
    a={n:(min(places(b,p))[0] if places(b,p) else None) for n,p in P.items()}; print('footpaths: whole-block steps left',{k:v for k,v in a.items() if v!=0},'places',len(b),'seconds',round(time.time()-t))
    return b
