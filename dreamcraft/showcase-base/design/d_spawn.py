"""'First Light': the spawn of the community server, inside the server's own claim (local x, z -48..47; 0/0 = world spawn).
Upper level (floor y 109): round square with the light, welcome hall (1, south), workshop (2, south-east), inn (3, east), claim garden (4, north-east), Wandering Gate (5, north)
Lower level (floor y 103): grand stair, forecourt, camp fire (6, north-west), market (7, south-west), west gate.  A ridge with trees runs round it, just inside the border.
Kept as they are: the dragon egg on the spawn point, the little hut in the south-east, everything outside x -48..47 / z -48..47."""
import math, random, re
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from rooms import *
from house import Fr, house, style, fam, TUDOR, snowtop
P0,Q0=109,103                      # floor blocks of the two levels
R=19                               # the square
X=np.arange(-48,48); Z=np.arange(-48,48); XX,ZZ=np.meshgrid(X,Z); D=np.hypot(XX,ZZ)
KEEP=set()
STONE=Mix(('stone_bricks',5),('cracked_stone_bricks',1),('andesite',1.2),('polished_andesite',1),('mossy_stone_bricks',.5),noise=4,seed=11)
CORE=Mix(('stone',4),('andesite',2),('tuff',1),noise=6,seed=12)
CLIFF=Mix(('stone',5),('andesite',3),('tuff',2),('cobblestone',.7),('deepslate',.6),noise=6,seed=13)
SNOWY='snow_block'
def nm(i): return kit.S[i].split('[')[0].replace('minecraft:','')
SOFT=re.compile(r'(^air$|cave_air|_leaves|_log$|_wood$|vine|short_grass|tall_grass|fern|mushroom|propagule|lichen|bush|^snow$|leaf_litter|flower|torch|_roots|sapling|pine_cone|rocks:|litter|pebble|dragon_egg|hanging_moss|lantern|string_lights)')
def table():
    n=len(kit.S); soft=np.array([bool(SOFT.search(nm(i))) for i in range(n)]); log=np.array([bool(re.search(r'_log$|_wood$|mangrove_roots',nm(i))) for i in range(n)]); leaf=np.array([bool(re.search(r'_leaves|vine|propagule|hanging_moss',nm(i))) for i in range(n)])
    return soft,log,leaf
def sub(y0=64,y1=159): return kit.V[y0-Y0:y1-Y0+1,-48+HZ:48+HZ,-48+HX:48+HX]
def ground():
    soft,_,_=table(); v=sub(); hard=~soft[v]; return np.where(hard.any(0),hard.shape[0]-1-np.argmax(hard[::-1],axis=0)+64,64)
def T(x,z): return int(GH[min(95,max(0,int(round(z))+48)),min(95,max(0,int(round(x))+48))])
# ---------------------------------------------------------------- trees: a whole tree goes when its foot stands where something is built
def fell(mask):
    soft,log,leaf=table(); v=sub(); L=np.argwhere(log[v]); lab=np.zeros(v.shape,np.int32); n=0; idx={tuple(p):i for i,p in enumerate(L)}; seen=set(); feet=[]
    for p in map(tuple,L):
        if p in seen: continue
        n+=1; st_=[p]; seen.add(p); c=[]
        while st_:
            q=st_.pop(); c.append(q)
            for a in(-1,0,1):
                for b in(-1,0,1):
                    for d in(-1,0,1):
                        r=(q[0]+a,q[1]+b,q[2]+d)
                        if r in idx and r not in seen: seen.add(r); st_.append(r)
        lo=min(q[0] for q in c); f=[q for q in c if q[0]==lo]; bad=any(mask[q[1],q[2]] for q in f) or sum(mask[q[1],q[2]] for q in c)>len(c)*.25; feet.append((c,bad))
    good=np.array([q for c,b in feet if not b for q in c] or [(0,-99,-99)]); bad=np.array([q for c,b in feet if b for q in c] or [(0,-99,-99)])
    for c,b in feet:
        if b:
            for q in c: v[q]=0
    K=np.argwhere(leaf[v]); gone=0
    if len(K):
        for s in range(0,len(K),4000):
            k=K[s:s+4000]; w=np.array([.6,1,1]); a=np.min(((k[:,None]-good[None])*w)**2@np.ones(3),axis=1) if len(good) else np.full(len(k),1e9); b=np.min(((k[:,None]-bad[None])*w)**2@np.ones(3),axis=1)
            for q in k[b<a]: v[tuple(q)]=0; gone+=1
    # what lay on the leaves
    sn=np.array([nm(i) in('snow','leaf_litter') for i in range(len(kit.S))]); q=np.argwhere(sn[v[1:]]&(v[:-1]==0)); 
    for y,z,x in q: v[y+1,z,x]=0
    print('trees',len(feet),'felled',sum(b for _,b in feet),'leaves gone',gone,'loose snow',len(q))
def level(mask,y,top,fill_=None,sub_=None,clear=60):
    """brings the columns of a mask to the floor height y"""
    v=kit.V; 
    for j,i in zip(*np.nonzero(mask)):
        x,z=int(X[i]),int(Z[j]); g=T(x,z)
        for yy in range(y+1,min(y+clear,175)):
            if (x,yy,z) not in KEEP: 
                if v[yy-Y0,z+HZ,x+HX]: v[yy-Y0,z+HZ,x+HX]=0
        for yy in range(min(g,y-1)-1,y): v[yy-Y0,z+HZ,x+HX]=sid(pick(fill_ or CORE,x,yy,z))
        if top is not None: v[y-Y0,z+HZ,x+HX]=sid(pick(top(x,z) if callable(top) and not isinstance(top,Mix) else top,x,y,z))
def lampost(x,y,z,light='additionallanterns:amethyst_lantern',post='dark_oak_fence',h=3,foot='stone_brick_wall'):
    put1(x,y+1,z,foot); 
    for i in range(2,h+1): put1(x,y+i,z,post)
    put1(x,y+h+1,z,light)
# ---------------------------------------------------------------- the ridge
def ridge():
    """a rocky, snowy ridge just inside the border: hides what stands outside and closes the bowl; open at the west gate"""
    global GH
    top=np.zeros(XX.shape); d=np.minimum(np.minimum(XX+48,47-XX),np.minimum(ZZ+48,47-ZZ)).astype(float)
    side=np.stack([XX+48,47-XX,ZZ+48,47-ZZ]).astype(float); H=np.array([109.,118.,115.,113.]); w=1/np.maximum(side,.6)**2; want=(H[:,None,None]*w).sum(0)/w.sum(0)      # west, east, north, south
    want=want+4.5*(n2(XX,ZZ,17,3,71)-.5)*2; wide=11.5+4*(n2(XX,ZZ,21,2,72)-.5)*2; t=np.clip(d/wide,0,1); f=1-smooth(.16,1.,t); f=f**.8
    gate=smooth(6.5,11,np.abs(ZZ+28.5)); near=XX<-20; f=np.where(near,f*np.where(XX<-30,gate,1),f)
    hut=np.hypot(np.maximum(np.maximum(25-XX,XX-31),0),np.maximum(np.maximum(33-ZZ,ZZ-41),0)); f=f*smooth(1.5,6,hut)
    f=f*FREE                                                                                                    # nothing on the building ground
    new=np.maximum(GH,np.round(GH+(want-GH)*f+1.6*f*(n2(XX,ZZ,5,2,73)-.5)*2)).astype(int); v=kit.V; P=np.pad(new,1,mode='edge')
    slope=np.maximum.reduce([new-P[a:a+96,b:b+96] for a,b in((0,1),(2,1),(1,0),(1,2))])
    for j,i in zip(*np.nonzero(new>GH)):
        x,z=int(X[i]),int(Z[j]); g=int(GH[j,i]); h=int(new[j,i]); steep=slope[j,i]>2
        for y in range(g,h+1):
            if y==g and False: continue
            q=CLIFF if (steep or y<h-2) else SNOWY if y==h else 'dirt'
            v[y-Y0,z+HZ,x+HX]=sid(pick(q,x,y,z))
        for y in range(h+1,h+6):
            i_=v[y-Y0,z+HZ,x+HX]
            if i_ and SOFT.search(nm(i_)) and not re.search('_log|_leaves',nm(i_)): v[y-Y0,z+HZ,x+HX]=0
        if not steep and rnd(x,3,z,75)<.75: put1(x,h+1,z,'snow[layers=%d]'%(1+int(rnd(x,4,z,76)*2.4)))
    GH=new; return f
def woods(n=150,seed=5):
    """spruces on the ridge and in the corners"""
    Rn=random.Random(seed); done=[]; k=0; soft,log,leaf=table(); v=sub(); had=log[v].any(0)
    for _ in range(9000):
        x,z=Rn.randint(-47,46),Rn.randint(-47,46); d=min(x+48,47-x,z+48,47-z)
        if FREE[z+48,x+48]<.99 or d>15 or Rn.random()<d/24: continue
        if x<-26 and abs(z+28.5)<8.5: continue
        if had[max(0,z+46):z+51,max(0,x+46):x+51].any(): continue
        big=Rn.random(); sp=3.1 if big<.6 else 4.2
        if any(math.hypot(x-a,z-b)<(sp+q)/2+.6 for a,b,q in done): continue
        if any((x+a,yy,z+b) in KEEP for a in(-2,0,2) for b in(-2,0,2) for yy in(107,109)): continue
        y=T(x,z); h=Rn.randint(8,12) if big<.6 else Rn.randint(13,18); r=min(d+.4,2.3 if big<.6 else 3.6)
        if r<1.2: r=1.2
        put1(x,y+1,z,'air'); spruce(x,y+1,z,h,r,seed=k,snow=.75); done.append((x,z,sp)); k+=1
        for yy in range(y+1+int(h*.4),y+1+h):                          # close the top: no bare trunk between the last leaves
            for a,b in D4.values():
                q=get(x+a,yy,z+b)
                if q==0 or 'snow' in name(q): put1(x+a,yy,z+b,'spruce_leaves[persistent=true]')
                if get(x+a,yy+1,z+b)==0 and (yy+x)%2==0: put1(x+a,yy+1,z+b,'snow[layers=1]')
        if k>=n: break
    print('spruces',k)
# ---------------------------------------------------------------- the square
def floorpat(x,z):
    d=math.hypot(x,z); a=math.atan2(z,x); k8=abs(((a/(2*math.pi)*8+.5)%1)-.5)*2*math.pi/8*d; k4=abs(((a/(2*math.pi)*4+.5)%1)-.5)*2*math.pi/4*d
    if d<1.2: return 'magenta_stained_glass' if d<.5 else 'chisel:ornate/purpur' if 'chisel:ornate/purpur' in B else 'purpur_block'
    if d>R-.9: return 'polished_deepslate'
    if d>R-1.9: return 'smooth_quartz'
    star=(k4<max(0,2.6*(1-d/14.5)) and d<14.5) or (k8<max(0,1.9*(1-d/9.5)) and d<9.5)
    if star: return 'purpur_block' if (k4<max(0,2.6*(1-d/14.5))-1.0 and d<12) else 'smooth_quartz'
    if abs(d-10.5)<.55: return 'amethyst_block' if int((a+math.pi)*24/math.pi)%4==0 else 'polished_deepslate'
    if abs(d-15.5)<.5: return 'polished_diorite'
    if k8<.75: return 'polished_diorite'
    return Mix(('polished_andesite',5),('stone_bricks',3),('andesite',1.2),('smooth_stone',.8),noise=3,seed=21)
def square():
    m=D<=R+.35; level(m,P0,floorpat,CORE); g=circle(0,0,R); e=g.edge()
    for a,b in zip(*np.nonzero(e)):                                    # retaining wall and balustrade
        x,z=int(g.x[b]),int(g.z[a]); lo=min(T(x+q[0],z+q[1]) for q in((0,0),(1,0),(-1,0),(0,1),(0,-1))); an=(math.degrees(math.atan2(z,x))+360)%360; pier=min(an%22.5,22.5-an%22.5)<1.7
        if lo<P0-1:
            for y in range(lo-1,P0): put1(x,y,z,pick('stone_bricks' if pier else STONE,x,y,z))
        out=min(T(x+round(math.cos(math.radians(an))*q),z+round(math.sin(math.radians(an))*q)) for q in(1,2,3))
        if out<P0-1 and not any(ok(x,z) for ok in OPEN):
            put1(x,P0+1,z,'stone_brick_wall' if not pier else 'chiseled_stone_bricks')
            if pier: put1(x,P0+2,z,'additionallanterns:amethyst_lantern' if int(an/22.5+.5)%2==0 else 'spruce_leaves[persistent=true]')
    # blind arches in the wall below the balustrade
    for deg in(135+22.5,180-33,180+33,202.5+22.5,112.5,247.5):
        a=math.radians(deg); x,z=round(math.cos(a)*R),round(math.sin(a)*R)
        if T(x+round(math.cos(a)*2),z+round(math.sin(a)*2))<=Q0+1: put1(x,Q0+3,z,'pearlescent_froglight[axis=y]')
    # the light: a beacon below the egg
    for k in range(1,5): fill(-k,P0-1-k,-k,k,P0-1-k,k,'iron_block')
    put1(0,P0-1,0,'beacon','{primary_effect:"minecraft:resistance",secondary_effect:"minecraft:regeneration",CustomName:"First Light"}'); 
    for a,b in((1,0),(-1,0),(0,1),(0,-1)): put1(a,P0+1,b,'smooth_quartz_slab[type=bottom]')
    for a in(-1,1):
        for b in(-1,1): put1(a,P0+1,b,'dawnoftimebuilder:marble_wall'); put1(a,P0+2,b,'additionallanterns:purple_amethyst_lantern')
    for k in range(8):                                                 # planters on the square (not beside the place where /spawn puts people)
        if k==7: continue
        a=(k+.5)*math.pi/4; x,z=round(math.cos(a)*14),round(math.sin(a)*14); f=max(D4,key=lambda q:-(D4[q][0]*x+D4[q][1]*z))
        for dx in(-1,0,1):
            for dz in(-1,0,1):
                if abs(dx)+abs(dz)<2: put1(x+dx,P0+1,z+dz,'spruce_leaves[persistent=true]' if dx or dz else 'spruce_log[axis=y]')
        put1(x,P0+2,z,'spruce_leaves[persistent=true]'); put1(x,P0+3,z,'mcwholidays:snowy_spruce_leaves' if 'mcwholidays:snowy_spruce_leaves' in B else 'spruce_leaves[persistent=true]')
OPEN=[lambda x,z:x<0 and abs(z)<=5, lambda x,z:z>0 and abs(x)<=6, lambda x,z:x>0 and abs(z)<=4, lambda x,z:z<0 and abs(x)<=5, lambda x,z:x>9 and z>9, lambda x,z:x>9 and z<-9]
def stair():
    """grand stair to the west: half steps, eleven wide"""
    n=(P0-Q0)*2
    for x in range(-R-n,-R+1):
        k=-R-x; h=P0-k/2                                               # top surface - 1
        for z in range(-6,7):
            for y in range(Q0-2,175):
                if y>P0 or y>h: put1(x,y,z,'air') if get(x,y,z) and (x,y,z) not in KEEP else None
            if abs(z)==6:
                yy=int(math.ceil(h))+1
                for y in range(min(T(x,z),Q0)-1,yy): put1(x,y,z,pick(STONE,x,y,z))
                put1(x,yy,z,'stone_brick_wall')
                if k%4==1: put1(x,yy,z,'chiseled_stone_bricks'); put1(x,yy+1,z,'additionallanterns:amethyst_lantern')
                continue
            for y in range(min(T(x,z),Q0)-1,int(math.floor(h))): put1(x,y,z,pick(CORE,x,y,z))
            mid=abs(z)<=1; full=h==int(h); y=int(h) if full else int(math.floor(h))+1
            if full: put1(x,y,z,'smooth_quartz' if mid else pick(Mix(('polished_andesite',3),('stone_bricks',2),seed=31),x,y,z))
            else: put1(x,y-1,z,pick(CORE,x,y-1,z)); put1(x,y,z,st('smooth_quartz_slab' if mid else 'polished_andesite_slab',type='bottom'))
def way(P,w,y=None,pal=None,edge=None,seed=0,n=30):
    """a trodden way through the snow; follows the ground or lies at height y"""
    C=smoothline(P,n); d=np.full(XX.shape,99.)
    for x,z in C: d=np.minimum(d,np.hypot(XX-x,ZZ-z))
    q=w*(.9+.25*n2(XX,ZZ,6,2,seed+4)); pal=pal or Mix(('gravel',3),('stone_bricks',2),('andesite',2),('cobblestone',1.5),noise=3,seed=41+seed); edge=edge or Mix(('cobblestone',2),('gravel',2),('snow_block',2),noise=2,seed=42)
    for j,i in zip(*np.nonzero(d<=q+1)):
        x,z=int(X[i]),int(Z[j]); g=T(x,z) if y is None else y; inner=d[j,i]<=q[j,i]
        if FREE[j,i]<.5 and not inner and y is None: pass
        if not inner and rnd(x,1,z,43+seed)<.45: continue
        put1(x,g,z,pick(pal if inner else edge,x,g,z))
        for yy in(1,2,3):
            i_=get(x,g+yy,z)
            if i_ and SOFT.search(nm(i_)): put1(x,g+yy,z,'air')
        WAY[j,i]=True
    return C
WAY=np.zeros(XX.shape,bool)
# ---------------------------------------------------------------- order of work
def masks():
    """1 = free ground, 0 = building ground (with a soft rim)"""
    def box(x0,z0,x1,z1,r=3): return smooth(0,r,np.hypot(np.maximum(np.maximum(x0-XX,XX-x1),0),np.maximum(np.maximum(z0-ZZ,ZZ-z1),0)))
    f=smooth(R+1,R+5,D)
    for b in BOXES: f=np.minimum(f,box(*b))
    return f
BOXES=[(-32,-7,-18,7),(-47,-9,-30,9),(-11,17,11,34),(14,11,30,27),(17,-10,33,10),(9,-17,17,17),(16,-33,32,-13),(-15,-34,15,-16),(-34,-33,-16,-14),(-35,11,-13,33),(-48,-37,-40,-19)]
def build(stage=9):
    global GH,FREE
    for x in range(-49,-300,-1): pass
    KEEP.update({(0,110,0)}|{(x,y,z) for x in range(25,32) for y in range(106,113) for z in range(33,42)}|{(-7,101,25)}|{(-48,106,z) for z in range(-30,-26)})
    FREE=masks(); fell((FREE<.8)&~((XX>=24)&(XX<=32)&(ZZ>=32)&(ZZ<=42))); GH=ground(); ridge(); 
    if stage>=2: square(); stair()
    if stage>=3:
        import d_spawnst; d_spawnst.build(stage)
    if stage>=4: woods(); roofs()
    if stage>=5: powder()
def roofs():
    '''snow on roofs, awnings and trees (never on paving)'''
    g=G(-48,104,-48,47,150,47); v=g.v; ok_=re.compile(r'leaves|_wool$|planks$|slates$|roof_tiles$|_log$|_wood$|dark_oak_slab|spruce_slab'); no=re.compile(r'powder|carpet')
    full=np.array([bool(ok_.search(nm(i)) and not no.search(nm(i)) and (B.get(kit.S[i].split('[')[0] if ':' in kit.S[i].split('[')[0] else 'minecraft:'+kit.S[i].split('[')[0],{}).get('full') or 'type=top' in kit.S[i] or 'leaves' in kit.S[i])) for i in range(len(kit.S))]); air=v==0
    sky=np.cumprod(air[::-1],axis=0)[::-1].astype(bool); m=np.zeros(v.shape,bool); m[1:]=full[v[:-1]]&sky[1:]&air[1:]; yy=g.y+0*g.x+0*g.z; xx=g.x+0*yy; zz=g.z+0*yy; r=rnd(xx,yy,zz,191); m&=r<.8; two=m&(rnd(xx,yy,zz,192)<.3); v[m]=sid('snow[layers=1]'); v[two]=sid('snow[layers=2]'); print('snow on roofs',int(m.sum()))
def powder():
    '''loose snow nobody should sink into'''
    v=sub(90,130); bad=np.array([nm(i)=='powder_snow' for i in range(len(kit.S))]); q=np.argwhere(bad[v]); print('powder snow',len(q))
    for y,z,x in q: v[y,z,x]=sid('snow_block')
