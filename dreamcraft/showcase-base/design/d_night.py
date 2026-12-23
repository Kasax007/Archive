"""What glows when the sun is down: hot-air balloons lit by their burner, string lights on the airship, lamp posts along paths that would lie
in the dark, and fireflies over the meadows. (The windows of the two dark towers glow in d_magic and d_end.)"""
import math, re, collections
import numpy as np
import kit
from kit import *
MV='magic_vibe_decorations:'; FR={'o':'ochre_froglight[axis=y]','v':'verdant_froglight[axis=y]','p':'pearlescent_froglight[axis=y]'}
GLOW={'white':'sea_lantern','red':'shroomlight','orange':'shroomlight','yellow':FR['o'],'lime':FR['v'],'green':FR['v'],'cyan':MV+'aquamarine_crystal_lamp','light_blue':MV+'aquamarine_crystal_lamp','blue':MV+'lapis_crystal_lamp','purple':FR['p'],'magenta':FR['p'],'pink':FR['p']}
def swap(c):
    """a wool cell becomes a lamp of its colour"""
    n=name(get(*c)) if get(*c) else ''
    if not n.endswith('_wool'): return False
    put1(*c,GLOW.get(n.split(':')[1][:-5],'sea_lantern')); return True
def balloon(x,y,z,r,n,swirl):
    """one lamp in the middle of every stripe, every third layer; the burner shines in the mouth of the envelope"""
    y0=y+7; H=r*2.25
    for yy in range(y0+1,int(y0+H)+1,3):
        v=(yy-y0)/H; prof=(math.sqrt(max(0,1-((v-.55)/.47)**2)) if v>.55 else .26+.74*max(0,math.sin(min(1,v/.55)*math.pi/2))**1.25)*r
        if prof<1.6: continue
        for k in range(n):
            a=2*math.pi*((k+.5)/n-.5-swirl*v)
            for q in(prof+.3,prof-.1,prof-.5,prof-.9):
                if swap((round(x+math.cos(a)*q),yy,round(z+math.sin(a)*q))): break
    if get(x,y0-1,z)==0: put1(x,y0-1,z,'waxed_copper_bulb[lit=true,powered=false]')
def airship(F,ey,La,Rr,wid,sheer,L,H2):
    """lights on the three yellow bands and on every post of the railing"""
    for w in(-14,0,14):
        for j in range(20):
            a=2*math.pi*j/20
            for q in range(27,8,-1):
                c=F.p(round(math.cos(a)*q/2),ey+round(math.sin(a)*q/2),w)
                if get(*c) and name(get(*c))=='minecraft:yellow_wool': put1(*c,FR['o']); break
    # the envelope is hollow: lanterns on long chains keep it bright inside as well (a zombie stood on the wool during the night test)
    for w in range(-30,31,6):
        top=next((v for v in range(ey,ey+16) if F.get(0,v,w)),None)
        if top is None or F.get(0,ey,w): continue
        v0=next((v for v in range(ey-6,ey+1) if F.get(0,v,w)==0 and F.get(0,v-1,w)==0),None)
        if v0 is None: continue
        F.set(0,v0,w,'lantern[hanging=true]')
        for v in range(v0+1,top): F.set(0,v,w,'iron_chain[axis=y]')
    for i in range(0,L+1,5):
        t=i/L; w=-(i-H2); hw=int(round(wid(t))); v=round(sheer(t))+2
        for u in {-hw,hw}:
            for du in(0,-1,1):
                if F.get(u+du,v,w)==0 and F.get(u+du,v-1,w) and 'stripped_dark_oak_log' in name(F.get(u+du,v-1,w)): F.set(u+du,v,w,'lantern[hanging=false]'); break
# ------------------------------------------------------------------ paths and meadows
WAY=re.compile(r':(dirt_path|packed_mud|gravel)$|flagstone|_paving|raked_gravel')
F2=lambda a,b=None:(a+'_fence',(b or a)+'_fence')
POSTS=[None,('purpur_pillar[axis=y]','end_stone_brick_wall','betterend:violecite_lantern[is_floor=true]'),('polished_blackstone_brick_wall','nether_brick_fence','additionallanterns:normal_nether_bricks_lantern[hanging=false,on=true]'),
 ('polished_andesite','andesite_wall','betterend:iron_bulb_lantern_light_blue[is_floor=true]'),('spruce_fence','spruce_fence','soul_lantern[hanging=false]'),('oak_fence','oak_fence','mcwlights:tavern_lantern[hanging=false]'),None,
 ('diorite_wall','diorite_wall','additionallanterns:quartz_lantern[hanging=false,on=true]'),('cobbled_deepslate_wall','cobbled_deepslate_wall','soul_lantern[hanging=false]'),('dark_oak_fence','dark_oak_fence','additionallanterns:amethyst_lantern[hanging=false,on=true]'),
 ('andesite_wall','dawnoftimebuilder:stone_lantern[facing=down]',None),('diorite_wall','diorite_wall','additionallanterns:quartz_lantern[hanging=false,on=true]'),('spruce_fence','spruce_fence','mcwlights:covered_lantern[hanging=false]'),
 ('raft:tiki_torch[half=lower,lit=true]','raft:tiki_torch[half=upper,lit=true]',None),('mossy_cobblestone_wall','spruce_fence','additionallanterns:mossy_cobblestone_lantern[hanging=false,on=true]')]
def zone(x,y,z):
    import d_lamp
    for i,(a,b,c,d,e,f,s) in enumerate(d_lamp.ZONES):
        if a<=x<=c and b<=z<=d and e<=y<=f: return i
    return -1
def ground(F,R,A):
    """highest place to stand of every column, seen from the sky (leaves do not count): index of the block, -1 = none"""
    V=kit.V; nm=[q.split('[')[0] for q in kit.S]; leaf=np.array(['leaves' in q for q in nm]); path=np.array([q=='minecraft:dirt_path' for q in nm]); top=np.full(V.shape[1:],-1,np.int16); shut=np.zeros(V.shape[1:],bool)
    for y in range(V.shape[0]-5,0,-1):
        g=(R[y]|path[V[y]])&~shut&(top<0); top[g&F[y+1]&F[y+2]]=y; shut|=~F[y]&~leaf[V[y]]
    return top,nm
OWN=(-104,-60,-58,-14)     # the island with the player's own first base: hands off
def own(c): return OWN[0]<=c[0]<=OWN[2] and OWN[1]<=c[2]<=OWN[3] and c[1]<176 or 53<=c[0]<=67 and 11<=c[2]<=24 and 157<=c[1]<=169     # nor a post in the middle of the grand stair
def outdoor(L,O,F,R,A,busy,terrain=None,say=print,low=4):
    import d_lamp
    V=kit.V; top,nm=ground(F,R,A); way=np.array([bool(WAY.search(q)) for q in nm]); Z,X=np.nonzero(top>0); Y=top[Z,X]; at=lambda y,z,x:(int(x)-272,int(y)+32,int(z)-248)
    if terrain is not None: k=V[Y,Z,X]!=terrain[Y,Z,X]; Z,X,Y=Z[k],X[k],Y[k]     # only paths of the design
    isway=np.zeros(top.shape,bool); isway[Z,X]=way[V[Y,Z,X]]; dark=np.array([(y,z,x) for y,z,x in zip(Y.tolist(),Z.tolist(),X.tolist()) if isway[z,x]]); N=collections.Counter(); H=[]
    zi=np.array([zone(*at(*c)) for c in dark]); K=np.array([POSTS[i] is not None if i>=0 else False for i in zi]); dark=dark[K]; n0=int((L[dark[:,0]+1,dark[:,1],dark[:,2]]<=low).sum()); tried=set()
    small=re.compile(r'grass$|fern$|flower|clover|daisy|tulip|poppy|dandelion|petals|litter|bush$')
    while True:
        D=dark[L[dark[:,0]+1,dark[:,1],dark[:,2]]<=low]
        if len(D)<6 or len(H)>220: break
        best=None
        for y,z,x in D[np.linspace(0,len(D)-1,min(len(D),90)).astype(int)].tolist():
            for dz,dx in((0,1),(1,0),(0,-1),(-1,0),(0,2),(2,0),(0,-2),(-2,0),(0,3),(3,0),(0,-3),(-3,0)):
                a,b=z+dz,x+dx
                if not(1<=a<V.shape[1]-1 and 1<=b<V.shape[2]-1) or isway[a,b] or (a,b) in tried: continue
                t=int(top[a,b])
                if own(at(t,a,b)): continue
                if t<0 or abs(t-y)>2 or not R[t,a,b] or not(A[t+2,a,b] and A[t+3,a,b] and A[t+4,a,b]) or not (A[t+1,a,b] or small.search(nm[V[t+1,a,b]])): continue
                if any(at(t+v,a,b) in busy for v in(0,1,2,3)) or any(not F[t+1,a+c,b+d] for c,d in((0,1),(1,0),(0,-1),(-1,0))): continue
                s=int((np.abs(D-np.array((t,a,b))).sum(1)<=9).sum())
                if best is None or s>best[0]: best=(s,t,a,b)
        if best is None: break
        s,t,a,b=best
        if s<5: break
        c=at(t,a,b); P=POSTS[zone(*c)]; tried.add((a,b))
        if P is None: continue
        P=[q for q in P if q]; v=0
        for v,q in enumerate(P,1): put1(c[0],c[1]+v,c[2],q); A[t+v,a,b]=False; F[t+v,a,b]=False; busy.add((c[0],c[1]+v,c[2]))
        d_lamp.shine(L,O,(t+v,a,b),int(B[name(get(c[0],c[1]+v,c[2]))].get('lmax') or 14)); H.append(c); N[zone(*c)]+=1
    D=dark[L[dark[:,0]+1,dark[:,1],dark[:,2]]<=low]; say('lamp posts along the paths',dict(N),'| dark path cells',n0,'->',len(D)); return H
def fireflies(L,F,R,A,busy,terrain=None,step=11,say=print):
    """firefly bushes on dark grass: they hardly shine themselves"""
    V=kit.V; top,nm=ground(F,R,A); soil=np.array([q in('minecraft:grass_block','minecraft:podzol','minecraft:moss_block','minecraft:rooted_dirt') for q in nm]); N=collections.Counter(); H=[]
    grass=re.compile(r'(short_grass|fern|clover|petals|litter)$')
    for a in range(0,V.shape[1]-step,step):
        for b in range(0,V.shape[2]-step,step):
            r=np.random.default_rng(a*7919+b*31+5)
            for z,x in zip((a+r.integers(0,step,4)).tolist(),(b+r.integers(0,step,4)).tolist()):
                t=int(top[z,x])
                if t<0 or not soil[V[t,z,x]] or L[t+1,z,x]>5 or not (A[t+1,z,x] or grass.search(nm[V[t+1,z,x]])) or not A[t+2,z,x]: continue
                c=(x-272,t+33,z-248); i=zone(*c)
                if c in busy or i in(1,2,4,8) or own(c): continue        # not in the End, the nether, the snow or the graveyard
                if terrain is not None and i!=14 and V[t,z,x]==terrain[t,z,x]: continue
                put1(*c,'firefly_bush'); A[t+1,z,x]=False; H.append(c); N[i]+=1; break
    say('firefly bushes',len(H),dict(N)); return H
