"""Hallow Isle: haunted manor, crypt, graves, pumpkins and dead trees"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from house import *
from d_magic import bent
CX,CZ,GY=-74,192,172
GR='graveyard:'; HO='mcwholidays:'; MV='magic_vibe_decorations:'
DARK=dict(style(wall=Mix(('dark_oak_planks',4),('graveyard:charred_planks',2),('pale_oak_planks',.7),noise=3,seed=3),post='stripped_pale_oak_log[axis=y]',beam='stripped_pale_oak_log[axis={a}]',beamw='stripped_pale_oak_log[axis={n}]',roof=fam('deepslate_tiles'),trim=fam('pale_oak_planks'),floor='dark_oak_planks',door='pale_oak_door',glass='orange_stained_glass_pane',shut='pale_oak_trapdoor',fence='pale_oak_fence',boxfill='pale_oak_leaves[persistent=true]'),base=Mix(('deepslate_bricks',3),('cobbled_deepslate',3),('cracked_deepslate_bricks',1),noise=3,seed=2))
def limb(P,wood):
    """a thin branch whose cells touch each other with a whole side, not only with an edge"""
    q=None
    for p in P:
        c=tuple(round(a) for a in p)
        while q is not None and q!=c:
            i=max(range(3),key=lambda k:abs(c[k]-q[k])); q=tuple(q[k]+((c[k]>q[k])-(c[k]<q[k]) if k==i else 0) for k in range(3))
            if get(*q)==0: put1(*q,wood)
        if q is None and get(*c)==0: put1(*c,wood)
        q=c
def dead(x,y,z,h=10,seed=0,wood='pale_oak_wood[axis=y]',moss=True):
    """a bare tree with crooked branches"""
    R=random.Random(seed*17+3); a=R.uniform(0,6.28); T=bez([(x,y,z),(x+math.cos(a)*2,y+h*.45,z+math.sin(a)*2),(x-math.cos(a)*1.4,y+h,z-math.sin(a)*1.4)],h*2); tube(T,lambda t:1.05-.75*t,wood)
    for k in range(7):
        b=T[int((.35+.09*k)*len(T))] if .35+.09*k<1 else T[-1]; an=a+k*2.4; l=R.uniform(2.6,5.2)*(1-.05*k); e=(b[0]+math.cos(an)*l,b[1]+R.uniform(.8,3),b[2]+math.sin(an)*l); P=bez([b,((b[0]+e[0])/2,b[1]-.2,(b[2]+e[2])/2),e],int(l*2.4)); limb(P,wood)
        e2=(e[0]+math.cos(an+.8)*2,e[1]+1.4,e[2]+math.sin(an+.8)*2); limb(line3(e,e2),wood)
        if moss and k%2:
            px,py,pz=[round(q) for q in e]; m=R.randint(2,4)
            for j in range(1,m+1):
                if get(px,py-j,pz)==0: put1(px,py-j,pz,'pale_hanging_moss[tip='+('true' if j==m else 'false')+']')
def build(load=True):
    I=Isle(CX,CZ,32,GY,34,57,ex=1.1,ez=.95,wob=.42,amp=5,rim=4); I.flat(CX-9,CZ-8,12,GY+3,7); I.flat(CX+12,CZ+8,11,GY,6); I.flat(CX-16,CZ+14,6,GY-1,5)
    TOP=Mix(('podzol',3),('coarse_dirt',2),('grass_block',2),('mycelium',1.5),('pale_moss_block',1.6),noise=6,seed=8)
    I.paint(top=TOP,under=rock(57,GY,36,[Mix(('deepslate',3),('cobbled_deepslate',2),('tuff',1),noise=6,seed=1),Mix(('deepslate',4),('blackstone',2),noise=7,seed=2),Mix(('blackstone',4),('sculk',1.4),('deepslate',1),noise=6,seed=3),Mix(('blackstone',3),('soul_soil',2),noise=5,seed=4)])); I.rocks(7,5,None)
    y=GY+3; mx,mz=CX-9,CZ-1
    # manor: main house, side wing, crooked tower with a witch's hat
    # manor
    house(mx,y,mz,'south',w=17,d=11,floors=2,s=DARK,seed=3,steep=1.7,over=1,porch=True,dormers=2,chimney=True,fh=5); house(mx+13,y,mz-3,'south',w=9,d=9,floors=1,s=DARK,seed=4,steep=1.6,chimney=False,jetty=False,door=False)
    tx,tz=mx-9,mz-9; W=Mix(('deepslate_bricks',4),('cracked_deepslate_bricks',2),('polished_blackstone_bricks',1),noise=3,seed=6)
    for v in range(-4,20):
        c=circle(tx,tz,3.6); c.fill(c.edge(),y+v,y+v,W); c.fill(c.m&~c.edge(),y+v,y+v,'dark_oak_planks' if v in(0,6,12) else 'air' if v>0 else W)
    for a in range(4):
        dx,dz=list(D4.values())[a]
        for v in(8,9,14,15,16): put1(tx+dx*4,y+v,tz+dz*4,'orange_stained_glass_pane')
    bent(tx,tz,y+20,3.6,15,(-3.5,2.5),Mix(('deepslate_tiles',4),('cracked_deepslate_tiles',1),seed=3),brim=1.8,rim='pale_oak_planks'); put1(tx,y+17,tz,'shroomlight')
    for (dx,dy,dz) in((-5,3,-5),(4,3,-5),(-5,8,-5),(4,8,-5),(0,8,-6),(13,3,-7)): 
        if get(mx+dx,y+dy,mz+dz)==0: put1(mx+dx,y+dy,mz+dz,'soul_lantern[hanging=true]' if get(mx+dx,y+dy+1,mz+dz) else 'air')
    import d_manor; d_manor.rooms(mx,mz-5,y)      # mz is the front wall
    # crypt cut into the hill
    kx,kz=CX+16,CZ-13; ky=I.h(kx,kz); F=Fr(kx,ky,kz,'south'); F.fill(-4,0,0,4,6,9,Mix(('polished_blackstone_bricks',4),('cracked_polished_blackstone_bricks',2),('blackstone',1),noise=3,seed=7)); F.fill(-3,1,1,3,4,8,'air'); X=F.box(-4,0,4,9); gable(X[0],X[1],X[2],X[3],ky+7,'z',fam('deepslate_tiles'),steep=.8,over=1); gable_wall(X[0],X[1],X[2],X[3],ky+7,'z',W,steep=.8)
    F.fill(-1,1,0,1,3,0,'air'); F.set(-1,1,0,GR+'dark_iron_door[facing={b},half=lower,hinge=left]') if 0 else None; F.set(-3,1,-1,GR+'soul_fire_brazier[lit=true]'); F.set(3,1,-1,GR+'soul_fire_brazier[lit=true]'); F.set(0,5,-0,'chiseled_polished_blackstone'); F.set(0,0,-1,'polished_blackstone_brick_stairs[facing={b}]')
    for u,w,q in((-2,3,'spruce_coffin'),(2,3,'dark_oak_coffin'),(-2,6,'crimson_coffin'),(2,6,'warped_coffin')): F.set(u,1,w,GR+q+'[facing={f}]') if 'facing' in B[GR+q]['p'] else F.set(u,1,w,GR+q)
    F.set(0,1,8,GR+'skull_pile[facing={f}]'); F.set(0,4,4,'soul_lantern[hanging=true]'); F.set(-3,1,8,GR+'black_urn[facing={f}]'); F.set(3,1,8,GR+'gray_urn[facing={f}]')
    # graves in crooked rows
    R=random.Random(8); st_=['gravestone','cobblestone_gravestone','mossy_cobblestone_gravestone','deepslate_gravestone','blackstone_gravestone','stone_bricks_gravestone','mossy_stone_bricks_gravestone']; hs=['gravestone','square_gravestone','small_gravestone','tall_gravestone','slanted_gravestone']
    gx,gz=CX+13,CZ+9
    for r_ in range(4):
        for c_ in range(5):
            x,z=gx-9+c_*4+R.randint(0,1),gz-6+r_*5
            if not I.on(x,z) or not I.on(x,z+2) or I.i(x,z)[0]<2: continue
            g=I.h(x,z); 
            if get(x,g+1,z): continue
            p=[HO+R.choice(hs)+'[facing=south]',GR+R.choice(st_)+'[facing=south]' if 'facing' in B[GR+'gravestone']['p'] else GR+R.choice(st_)][R.random()<.45]; put1(x,g+1,z,p)
            for k in(1,2): put1(x,I.h(x,z+k),z+k,'rooted_dirt' if R.random()<.6 else 'coarse_dirt'); 
            q=I.h(x,z+1); 
            if get(x,q+1,z+1)==0: put1(x,q+1,z+1,R.choice([HO+'flat_dirt_gravestone[facing=south]','wither_rose','closed_eyeblossom','candle[candles=2,lit=true]',MV+'red_pumpkin_lamp[facing=south]']))
    x0,z0,x1,z1=gx-12,gz-9,gx+11,gz+11
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            if (x in(x0,x1) or z in(z0,z1)) and I.on(x,z):
                g=I.h(x,z); 
                if get(x,g+1,z)==0 and not(z==z0 and abs(x-gx)<=1): put1(x,g+1,z,GR+'dark_iron_bars'); (put1(x,g+1,z,'polished_blackstone_bricks'),put1(x,g+2,z,'polished_blackstone_brick_wall'),put1(x,g+3,z,'soul_lantern' if (x+z)%8==0 else 'air')) if (x-x0)%6==0 and (z-z0)%5==0 else None
    # pumpkins, ghosts, cauldron, trees
    for (dx,dz,q) in((-6,14,'large_pumpkin'),(-3,16,'three_pumpkins'),(-13,13,'lit_evil_pumpkin'),(-2,11,'lit_friendly_pumpkin'),(-11,17,'pumpkin_wheelbarrow'),(-20,13,'witch_cauldron'),(-17,17,'happy_ghost'),(-5,20,'lit_screaming_pumpkin'),(3,19,'ghost'),(-14,9,'lit_shocked_pumpkin'),(-4,8,'lit_smile_pumpkin')):
        x,z=CX+dx,CZ+dz
        if I.on(x,z): g=I.h(x,z); put1(x,g+1,z,HO+q+'[facing=south]') if get(x,g+1,z)==0 else None
    for k in range(18):
        a,q=R.uniform(0,6.28),R.uniform(12,30); x,z=round(CX+math.cos(a)*q),round(CZ+math.sin(a)*q)
        if I.on(x,z) and get(x,I.h(x,z)+1,z)==0: put1(x,I.h(x,z)+1,z,R.choice(['jack_o_lantern[facing=south]','pumpkin','jack_o_lantern[facing=east]',HO+'lit_evil_pumpkin[facing=west]']))
    for (dx,dz,h,s) in((-24,-6,13,1),(24,-4,12,2),(-26,10,10,3),(3,24,11,4),(27,11,9,5),(5,-22,12,6),(-14,24,9,7)):
        x,z=CX+dx,CZ+dz
        if I.on(x,z): dead(x,I.h(x,z),z,h,s)
    path(I,[(mx,mz+3),(mx+2,CZ+10),(CX+2,CZ+16)],1.4,pal=Mix(('cobbled_deepslate',3),('gravel',2),('mossy_cobblestone',1.4),('soul_soil',1),noise=3,seed=4),n=20); path(I,[(mx+1,mz+4),(CX+6,CZ+1),(gx,gz-10)],1.3,pal=Mix(('cobbled_deepslate',3),('gravel',2),('soul_soil',1),noise=3,seed=5),n=16); path(I,[(CX+6,CZ),(kx,kz+3)],1.2,pal=Mix(('cobbled_deepslate',3),('gravel',2),('soul_soil',1),noise=3,seed=5),n=16)
    scatter(I,[('dead_bush',3),('short_grass',4),('pale_moss_carpet',2.5),('fern',1.5),('brown_mushroom',1),('closed_eyeblossom',1.2),('open_eyeblossom',.8),('leaf_litter[segment_amount=3]',2)],.34,seed=4,ok=('podzol','coarse_dirt','grass_block','mycelium','pale_moss_block')); return I
if __name__=='__main__':
    t=time.time(); build(); bx=(-125,110,140,-25,240,246); connect(bx); print(round(time.time()-t,1),kit.UNKNOWN)
    shot('../pics/g_a.png',cam=(CX+38,205,CZ+44),look=(CX-3,181,CZ-2),box=bx,size=(1300,950),fov=70,sun=(200,14))
    shot('../pics/g_b.png',cam=(CX+6,181,CZ+30),look=(CX-6,183,CZ),box=bx,size=(1300,800),fov=80,night=True)
    print(round(time.time()-t,1))
