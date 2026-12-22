"""Court of Worlds: twelve portals around the fountain in front of the citadel, a pavilion for the way back on every
island, and flight for everybody around them (RFTools teleporters and environmental controllers)"""
import math
import numpy as np
import kit, tech as T, d_rft as RF
from kit import *; from land import *; from arch import *; from props import *
from house import Fr
from rooms import text, itemshow
from d_harvest import node
from d_citadel import W, QT, REED, GY, EDGQ
MV='magic_vibe_decorations:%s_crystal_lamp'; CG='connectedglass:borderless_glass_%s'; GOLD='rechiseled:gold_block_polished'; QP='quartz_pillar[axis=y]'; Q='smooth_quartz'
AL='additionallanterns:%s_lantern[hanging=true]'; OX,OZ=60,40; Y=GY-1      # the fountain and the ground of the plaza
DT='dawnoftimebuilder:'
# name, second line, lamp, glass, stairs of the arch, wall behind, floor, colour of the text, item
WORLDS=dict(
 beach=('Coral Cove','Beach Craft',MV%'aquamarine','cyan','smooth_sandstone','cut_sandstone','prismarine_bricks','#7df9ff','raft:glowing_starfish_orange'),
 home=('First Base','where it all began','shroomlight','orange','oak_planks','stripped_oak_wood[axis=y]','oak_planks','#ffb347','campfire'),
 sakura=('Sakura Garden','kitchen and tea house','pearlescent_froglight','pink','cherry_planks','stripped_cherry_wood[axis=y]','cherry_planks','#ff9ecb','cherry_sapling'),
 wizard=('Crooked Tower','spells, runes and enchanting',MV%'lapis','blue','purpur_block','amethyst_block','chisel:mosaic/purpur','#a88bff','enchanted_book'),
 wild=('Wild Island','untouched nature',MV%'emerald','lime','mossy_stone_bricks','moss_block','mossy_stone_bricks','#9dff70','jungle_sapling'),
 hallow=('Hollow Hill','crypt and dark arts',MV%'obsidian','purple','deepslate_tiles','deepslate_tiles','polished_deepslate','#c79bff','carved_pumpkin'),
 farm=('Harvest Isle','farms, fields and barn',MV%'citrine','yellow','spruce_planks','hay_block[axis=y]','spruce_planks','#ffe066','wheat'),
 works=('The Great Works','machine hall','betternether:cincinnasite_lantern','brown','waxed_cut_copper','waxed_exposed_cut_copper','waxed_cut_copper','#ffb070','energizedpower:iron_gear'),
 tech=('Tech Isle','fusion, volts and RFTools',MV%'diamond','light_blue','polished_diorite','white_concrete','polished_andesite','#8fe3ff','techreborn:quantum_solar_panel'),
 nether=('Ember Forge','volcano and fortress',MV%'rubellite','red','red_nether_bricks','nether_bricks','polished_blackstone_bricks','#ff6b5a','blaze_rod'),
 end=('End Spire','the last frontier',MV%'ender_amethyst','magenta','end_stone_bricks','purpur_pillar[axis=y]','end_stone_bricks','#ff8cff','dragon_egg'),
 winter=('Winter Market','snow and lights',MV%'quartz','white','diorite','packed_ice','spruce_planks','#ffffff','snowball'))
# sides of the court: facade direction, origin of the frame, portals from u=-13 to u=+13
SIDES=dict(east=((OX-17,OZ),('wizard','sakura','home','beach')),north=((OX,OZ+17),('works','farm','hallow','wild')),west=((OX+17,OZ),('winter','end','nether','tech')))
OFF=(-13,-7,7,13)
# pavilions: centre with the ground block, side of the entrance, floor, post, railing, ring, roof, lantern
PAV=dict(
 winter=(71,176,-149,'south','spruce_planks','stripped_spruce_log[axis=y]','spruce_fence','stripped_dark_oak_wood[axis=x]','dawnoftimebuilder:roofing_slates',AL%'white_amethyst'),
 end=(189,200,-131,'south','end_stone_bricks','purpur_pillar[axis=y]','end_stone_brick_wall','purpur_block','purpur_block',AL%'purpur'),
 nether=(187,142,19,'north','polished_blackstone_bricks','polished_basalt[axis=y]','red_nether_brick_wall','red_nether_bricks','betternether:roof_tile_nether_bricks',AL%'red_amethyst'),
 tech=(149,150,146,'north','polished_andesite','waxed_copper_block','iron_bars','white_concrete','waxed_oxidized_cut_copper',AL%'diamond'),
 farm=(54,146,128,'north','oak_planks','stripped_oak_log[axis=y]','oak_fence','stripped_spruce_wood[axis=x]','dawnoftimebuilder:flat_roof_tiles',AL%'yellow_amethyst'),
 hallow=(-48,173,179,'south','deepslate_tiles','dark_oak_log[axis=y]','dark_oak_fence','polished_deepslate','deepslate_tiles','soul_lantern[hanging=true]'),
 wizard=(-50,187,72,'north','chisel:mosaic/purpur','stripped_dark_oak_log[axis=y]','dark_oak_fence','stripped_dark_oak_wood[axis=x]','betternether:nether_reed_roof',AL%'purple_amethyst'),
 sakura=(-211,169,-17,'east','cherry_planks',None,None,'dawnoftimebuilder:red_painted_oak_planks',None,None),   # at the crossing of the ways, open to all sides
 beach=(-127,66,-165,'west','raft:driftwood_planks','stripped_birch_log[axis=y]','birch_fence','raft:driftwood_planks','betternether:nether_reed_roof',AL%'cyan_amethyst'),
 wild=(-185,194,176,'east','mossy_stone_bricks','jungle_log[axis=y]','jungle_fence','stripped_jungle_wood[axis=x]','jungle_planks',AL%'green_amethyst'),
 home=(-83,170,2,'north','oak_planks','stripped_oak_log[axis=y]','oak_fence','stripped_spruce_wood[axis=x]','dawnoftimebuilder:ochre_roof_tiles',AL%'orange_amethyst'),
 works=(64,134,46,'south','waxed_cut_copper',None,None,'waxed_exposed_cut_copper',None,None))   # inside the machine hall: only the floor
RAD=dict(winter=(62,150,280),end=(62,170,300),nether=(58,118,240),tech=(70,128,238),farm=(70,128,232),hallow=(52,145,260),wizard=(52,165,290),sakura=(60,150,275),beach=(75,60,155),wild=(66,170,290),home=(64,118,253),works=(46,108,149))   # radius, bottom, top; below 8,192 E per tick each
CITY=(OX,Y,OZ-11)
def arrival(k):
    x,y,z,f=PAV[k][:4]; return Fr(x,y,z,f).p(-2,0,0)
def wing(F,a,b,keys):
    """two portals between three columns under one roof; u from a to b, keys = the two worlds (centres a+3 and b-3)"""
    F.fill(a,-2,0,b,-1,4,'stone_bricks'); F.fill(a,0,0,b,0,4,Q); F.fill(a,1,0,b,7,4,'air')
    for w in(1,2,3): F.fill(a,1,w,a,6,w,W); F.fill(b,1,w,b,6,w,W); F.fill(a+6,1,w,a+6,6,w,W)
    for u in(a,a+6,b):
        for w in(0,4): F.set(u,1,w,'chiseled_quartz_block'); [F.set(u,v,w,QP) for v in range(2,6)]; F.set(u,6,w,GOLD)
    for w in(0,4): F.fill(a,7,w,b,7,w,Q)
    F.fill(a,7,1,b,7,3,Q)
    for c,k in zip((a+3,b-3),keys):
        N,sub,lamp,gl,arc,wl,fl,col,item=WORLDS[k]; A=tri(arc)
        F.fill(c-2,0,0,c+2,0,1,fl); F.fill(c-2,0,2,c+2,0,4,Q)
        for w in(0,4):
            for s,d in((-2,'{l}'),(2,'{r}')): F.set(c+s,6,w,st(A[1],facing=d,half='top'))
            F.fill(c-1,7,w,c+1,7,w,A[0]); F.set(c,7,w,lamp)
        F.fill(c-2,1,1,c-2,6,1,'air'); F.fill(c-2,1,2,c+2,6,2,CG%gl)
        for u in range(-2,3):
            for v in range(1,7): F.set(c+u,v,3,lamp if abs(u)<2 and 1<v<6 and (abs(u)+v)%2==0 or (u==0) else wl)
        F.fill(c-2,1,4,c+2,5,4,wl); F.fill(c-1,6,4,c+1,6,4,wl); F.fill(c-1,2,4,c+1,4,4,CG%gl); F.set(c,5,4,CG%gl)
        t=F.p(c,0,1); e=arrival(k); RF.transmitter(*t,'Portal: '+N,e,N)
        x,y,z=F.p(c,0,-1); o=D4[F.f]; tx,tz=F.x+F.r[0]*c+.5+o[0]*.56,F.z+F.r[1]*c+.5+o[1]*.56
        text(tx+o[0],F.y+8.06,tz+o[1],F.f,N,col,1.6,True,-1072427222); itemshow(F.x+F.r[0]*c+.5-o[0]*1.0,F.y+4.6,F.z+F.r[1]*c+.5-o[1]*1.0,item if ':' in item else 'minecraft:'+item,1.1)
    # cornice, roof, lanterns at the columns
    for u in range(a-1,b+2):
        F.set(u,8,-1,st(QT[1],facing='{b}',half='top')); F.set(u,8,5,st(QT[1],facing='{f}',half='top'))
    F.fill(a,8,0,b,8,4,Q); F.fill(a,8,0,b,8,0,GOLD); F.fill(a,8,4,b,8,4,GOLD)
    for w in range(0,5): F.set(a-1,8,w,st(QT[1],facing='{r}',half='top')); F.set(b+1,8,w,st(QT[1],facing='{l}',half='top'))
    X0,Z0,X1,Z1=F.box(a,0,b,4); ax='x' if F.f in('north','south') else 'z'
    gable(X0,Z0,X1,Z1,F.y+9,ax,REED,steep=1.15,trim=QT); gable_wall(X0,Z0,X1,Z1,F.y+9,ax,W,steep=1.15)
    for u in(a,a+6,b): F.set(u,7,-1,AL%'gold')
    # power for the two transmitters: storage below the middle column, cable under the pads
    T.wire('glassfiber',F.p(a+3,-1,1),F.p(b-3,-1,1)); node(*F.p(a+6,-2,1),'up')
def ground(x,z): return max(abs(x-OX),abs(z-OZ))
def court():
    """floor of the court: paved walk along the arches, gardens in the corners, one line of light from the fountain to every portal"""
    import random
    R=random.Random(5); PAVE=Mix(('polished_andesite',3),('chisel:small_bricks/andesite' if 'chisel:small_bricks/andesite' in B else 'andesite',2),('smooth_stone',1.5),('stone_bricks',1.5),noise=3,seed=8,jit=.6)
    for x in range(OX-17,OX+18):
        for z in range(OZ-16,OZ+18):
            r=math.hypot(x-OX,z-OZ); m=ground(x,z); X,Z=abs(x-OX),abs(z-OZ)
            if r<=12.3 or m>16: continue
            walk=m>=14 and not(z<OZ-13 and X<14) or min(X,Z)<=3 and z>=OZ-13; edge=(m==14 and min(X,Z)>3) or (min(X,Z)==4 and m<=14)
            fill(x,Y+1,z,x,Y+6,z,'air')
            if walk or edge: put1(x,Y,z,pick(EDGQ if edge else PAVE,x,Y,z)); fill(x,Y-2,z,x,Y-1,z,'stone_bricks')
            elif z>=OZ-13:   # garden: hedge around, flowers inside
                put1(x,Y,z,'grass_block'); b=min(m-0,99)==13 or min(X,Z)==5 or r<13.4
                if b: put1(x,Y+1,z,'azalea_leaves[persistent=true]' if (x+z)%5 else 'flowering_azalea_leaves[persistent=true]')
                else: put1(x,Y+1,z,('pink_tulip','allium','lily_of_the_valley','azure_bluet','cornflower','white_tulip')[int(rnd(x//2,3,z//2,9)*6)])
    # a white pedestal with a statue or a small fountain lamp in every garden
    for sx in(-1,1):
        for sz in(-1,1):
            x,z=OX+sx*10,OZ+sz*10; f='east' if sx<0 else 'west'
            for a in range(-1,2):
                for b in range(-1,2): put1(x+a,Y,z+b,Q); put1(x+a,Y+1,z+b,'smooth_quartz_slab' if a or b else 'chiseled_quartz_block')
            if sz>0:
                for k in range(3): put1(x,Y+2+k,z,st('dawnoftimebuilder:marble_statue_mars',facing=f,multiblock=k))
            else: put1(x,Y+2,z,QP); put1(x,Y+3,z,QP); put1(x,Y+4,z,GOLD); put1(x,Y+5,z,'magic_vibe_decorations:rubellite_star_ball')
def star_lines():
    for f,((x0,z0),keys) in SIDES.items():
        F=Fr(x0,Y,z0,f)
        for u,k in zip(OFF,keys):
            x1,_,z1=F.p(u,0,-1); lamp=WORLDS[k][2]; n=max(abs(x1-OX),abs(z1-OZ))
            C=[]
            for i in range(n+1):
                q=(round(OX+(x1-OX)*i/n),round(OZ+(z1-OZ)*i/n))
                if C and q[0]!=C[-1][0] and q[1]!=C[-1][1]: C.append((q[0],C[-1][1]) if abs(x1-OX)>abs(z1-OZ) else (C[-1][0],q[1]))
                C.append(q)
            for q in C:
                if math.hypot(q[0]-OX,q[1]-OZ)<7.6: continue
                put1(q[0],Y,q[1],lamp)
                if name(get(q[0],Y+1,q[1])).endswith(('leaves','tulip','allium','valley','bluet','cornflower')): put1(q[0],Y+1,q[1],'air')
def turret(x,z,h=17):
    """slim corner tower between two wings, higher than their roofs"""
    f=circle(x,z,2.6); f.fill(f.m,Y-2,Y,'stone_bricks'); f.fill(f.m,Y+1,Y+h,'air'); e=f.edge(); f.fill(e,Y+1,Y+h,W); f.fill(e,Y+1,Y+1,'polished_diorite'); f.fill(f.m&~e,Y+1,Y+1,Q)
    for v in(9,h-1): f.fill(e,Y+v,Y+v,GOLD)
    for d,(dx,dz) in D4.items():
        for v in range(3,8): put1(x+dx*3,Y+v,z+dz*3,CG%'purple')
        for v in range(11,h-2): put1(x+dx*3,Y+v,z+dz*3,CG%'magenta')
    for v in(5,h-4): put1(x,Y+v,z,'sea_lantern')
    fill(x,Y+2,z,x,Y+4,z,QP); fill(x,Y+6,z,x,Y+h-5,z,QP); f.fill(f.m,Y+h,Y+h,Q)
    return cone(x,z,2.6,Y+h+1,10,REED,over=1.1,flare=.55,tip=('gold_block','end_rod[facing=up]'))
def citadel_pad():
    """arrival of all ways back, on the plaza"""
    x,y,z=CITY; g=G(x-2,y,z-2,x+2,y,z+2); put(g,np.hypot(g.x-x,g.z-z)<=2.4,'purpur_block'); put(g,np.hypot(g.x-x,g.z-z)<=1.5,GOLD); RF.receiver(x,y,z,"Dreamkeeper's Citadel")
    node(x,y-1,z,'up'); text(x+.5,y+3.2,z+.5,'north',"Dreamkeeper's Citadel",'#ffd76a',1.1)
def pavilion(k):
    x,y,z,f,fl,post,rail,ring,roof_,lamp=PAV[k]; F=Fr(x,y,z,f); N,sub,lp,gl,arc,wl,_,col,item=WORLDS[k]
    gd=circle(x,z,4.6 if roof_ else 3.6); gd.fill(gd.m,y-3,y-1,ring if 'axis' not in ring else 'stone_bricks')
    if roof_: gazebo(x,y,z,4,tri(roof_),5,fl,post,rail,ring,6,lamp)
    else: gd.fill(gd.m,y,y,fl); gd.fill(gd.edge(),y,y,ring)
    F.fill(-1,1,-5,1,4,-3,'air') if roof_ else None
    # floor: green arrival on the left, coloured departure on the right, the controller at the back
    for s,c in((-2,'sea_lantern'),(2,lp)):
        for (a,b) in((0,-1),(0,1),(-1,0),(1,0)): F.set(s+a,0,b,c)
    T.wire('glassfiber',F.p(-2,-1,0),F.p(2,-1,0)); node(*F.p(0,-2,0),'up'); node(*F.p(0,0,3),'up')   # one storage unit for the pads, one for the controller
    RF.receiver(*F.p(-2,0,0),N); RF.transmitter(*F.p(2,0,0),'Portal: Citadel',CITY,"Dreamkeeper's Citadel")
    if k in RAD: r,a,b=RAD[k]; RF.environment(*F.p(0,1,3),('flight','featherfalling','peaceful'),r,a,b); F.set(0,2,3,lp)
    o=D4[f]; q=F.p(0,0,0); s=lambda u,w:(q[0]+.5+F.r[0]*u-o[0]*w,q[2]+.5+F.r[1]*u-o[1]*w)
    X=s(0,2.4); text(X[0],y+4.1,X[1],f,N,col,.9); text(X[0],y+3.75,X[1],f,'flight around this island' if k!='works' else 'flight in the halls',"#ffffff",.45,False)
    X=s(2,1.6); text(X[0],y+2.6,X[1],f,'to the Citadel','#ffd76a',.6); X=s(-2,1.6); text(X[0],y+2.6,X[1],f,'arrival','#8dffb0',.6)
def heart():
    """controller for the main island, fed by three shared storages; in the massif between vault and machine hall"""
    x,y,z=60,159,-4
    RF.environment(x,y,z,('flight','featherfalling','peaceful'),98,150,276,feeds=3)
    for d in('east','west','north'): node(x+D4[d][0],y,z+D4[d][1],OPP[d])
def build(only=None):
    if only in(None,'court'):
        court()
        for f,((x0,z0),keys) in SIDES.items():
            F=Fr(x0,Y,z0,f); wing(F,-16,-4,keys[:2]); wing(F,4,16,keys[2:])
        for x in(OX-19,OX+19): turret(x,OZ+19)
        star_lines(); citadel_pad(); heart()
    if only in(None,'isles'):
        for k in PAV: pavilion(k)
if __name__=='__main__':
    import sys, d_citadel as C, time
    t=time.time(); C.build(); build('court'); kit.connect(); print(kit.UNKNOWN,len(kit.BE),'BE',len(kit.ENT),'ENT',len(T.WIRES),'wires',round(time.time()-t,1))
    np.savez_compressed('/dev/shm/sky.npz',v=kit.V,s=np.array(kit.S))
