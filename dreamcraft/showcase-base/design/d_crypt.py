"""Catacombs under the haunted isle: monster farms, trophies, ossuary"""
import math, random
import numpy as np
import kit
from kit import *; from arch import *; from rooms import *; from tech import *; from farms import *
import d_vault as VA
from d_harvest import node, SPD, ok, _I
import d_grave as GV
CX,CZ,GY=GV.CX,GV.CZ,GV.GY; FY=159; X0,X1,Z0,Z1=-87,-61,185,198; KX,KZ=CX+16,CZ-13
W=Mix(('deepslate_bricks',4),('cracked_deepslate_bricks',2),('polished_blackstone_bricks',1.2),('deepslate_tiles',1.2),noise=3,seed=16); FL=Mix(('deepslate_tiles',4),('cracked_deepslate_tiles',1.4),('chisel:tiles_medium/deepslate',1.6),noise=3,seed=17,jit=.7); GR='graveyard:'; SL='soul_lantern[hanging=true]'; EM='magic_vibe_decorations:emerald_crystal_lamp'
def carve():
    fill(X0-1,FY-1,Z0-1,X1+1,FY+10,Z1+1,W); fill(X0,FY,Z0,X1,FY,Z1,FL)
    # barrel vault along x
    g=G(X0,FY+1,Z0,X1,FY+9,Z1); c=(Z0+Z1)/2; H=FY+4.2+4.6*np.sqrt(np.clip(1-((g.z-c)/7.2)**2,0,1)); put(g,np.broadcast_to(g.y<=H,g.v.shape),'air')
    for x in range(X0+2,X1,6):   # ribs with lanterns
        for z in(Z0,Z1):
            for v in range(1,5): put1(x,FY+v,z,'polished_basalt[axis=y]' if v not in(1,4) else 'chiseled_deepslate')
        for z in range(Z0,Z1+1):
            h=int(FY+4.2+4.6*math.sqrt(max(0,1-((z-c)/7.2)**2))); put1(x,h,z,'deepslate_tiles')
        for z,s in((Z0,1),(Z1,-1)): put1(x,FY+4,z+s,SL if 0 else 'soul_wall_torch[facing=%s]'%('south' if s>0 else 'north'))
        put1(x,FY+7,int(c),SL if get(x,FY+8,int(c)) else SL)
        put1(x,FY+8,int(c),'iron_chain[axis=y]') if get(x,FY+8,int(c))==0 else None
    fill(X0,FY,int(c),X1,FY,int(c)+1,'polished_blackstone_bricks'); 
    for x in range(X0+2,X1,6): put1(x,FY,int(c),EM); put1(x,FY,int(c)+1,EM)
def stairs_():
    """from the crypt's floor down into the vault"""
    ky=next(y for y in range(165,186) if get(KX,y,KZ-5) and get(KX,y+1,KZ-5)==0 and get(KX,y+2,KZ-5)==0)
    # crypt interior: w=1..8 north of the facade; the stair starts at its back and runs south
    z=KZ-7; y=ky; n=0
    while y>FY:
        for dx in(-1,0,1):
            for v in range(1,5): put1(KX+dx,y+v-1 if v>1 or n else y+v,z,'air') if (v<4 or n>1) else None
            put1(KX+dx,y,z,'polished_blackstone_brick_stairs[facing=north,half=bottom,shape=straight]'); put1(KX+dx,y-1,z,W.i[0]) 
        if n and n<=3:   # lining below the crypt's floor
            for v in range(0,5):
                if y+v<ky:
                    for dx in(-2,2): put1(KX+dx,y+v,z,pick(W,KX+dx,y+v,z))
        if n>3:
            for v in range(0,5): put1(KX-2,y+v,z,pick(W,KX-2,y+v,z)); put1(KX+2,y+v,z,pick(W,KX+2,y+v,z))
            for dx in range(-2,3): put1(KX+dx,y+4,z,pick(W,KX+dx,y+4,z))
            if n%4==0: put1(KX,y+3,z,SL)
        y-=1; z+=1; n+=1
    # landing and opening into the vault
    for zz in range(z,z+4):
        for dx in range(-2,3):
            for v in range(0,5): put1(KX+dx,FY+v,zz,pick(W,KX+dx,FY+v,zz) if abs(dx)==2 or v==4 else pick(FL,KX+dx,FY,zz) if v==0 else 'air')
    for x in range(X1,KX+2):
        for zz in range(z,z+3):
            for v in range(0,4): put1(x,FY+v,zz,pick(FL,x,FY,zz) if v==0 else 'air')
    for x in range(X1+1,KX+2): 
        for v in range(1,4): put1(x,FY+v,z+3,pick(W,x,FY+v,z+3))
    return ky,z
def creatures():
    M='monster_plains_cave_farm'; S_='swamp_farm'; K=SPD+('loot_enhancement',)
    L=[(M,'zombie',['rotten_flesh','iron_nugget','iron_ingot','carrot'],K),(M,'skeleton',['bone','arrow'],K),(M,'creeper',['gunpowder'],K),(M,'spider',['string','spider_eye'],K),(S_,'witch',['redstone','glowstone_dust','sugar','glass_bottle','stick','gunpowder','spider_eye'],K),(S_,'slime',['slime_ball'],K),(M,'phantom',['phantom_membrane'],K)]
    L=[(a,b,ok(c),d) for a,b,c,d in L]; fill(X0+2,FY+1,Z0,X0+18,FY+5,Z0,W)
    c=farmrow(X0+3,FY,Z0+1,'south','east',L,wood='dark_oak',lamp=EM,top='deepslate_tiles',post='polished_basalt[axis=y]',col='#9dffb0')
    text(X0+10.5,FY+6.1,Z0+1.6,'south','THINGS THAT GO BUMP','#9dffb0',1.1); return c
def trophies():
    z=Z1; L=ok(['skeleton_skull','creeper_head','zombie_head','wither_skeleton_skull','piglin_head'])
    for k,b in enumerate(L): x=X0+4+k*3; put1(x,FY+1,z,'polished_blackstone_bricks'); put1(x,FY+2,z,f'{b}[rotation=0]' if 'rotation' in B['minecraft:'+b]['p'] else b); put1(x,FY+1,z,'chiseled_deepslate')
    for k,i in enumerate(ok(['mutantmonsters:creeper_shard','mutantmonsters:endersoul_hand','mutantmonsters:hulk_hammer','mutantmonsters:mutant_skeleton_skull','minecraft:totem_of_undying'])): frame(next(q for q in(X0+5+k*3,X0+6+k*3,X0+4+k*3) if get(q,FY+3,z)==0),FY+3,z,'north',mid(i))
    text(X0+10.5,FY+5.2,z+.45,'north','TROPHIES OF THE NIGHT','#c9ffd4',.8)
    # ossuary, urns and coffins at the west end
    for z,b in((186,'skull_pile'),(188,'spruce_coffin'),(190,'black_urn'),(193,'gray_urn'),(195,'dark_oak_coffin'),(197,'skull_pile')):
        n=GR+b
        if n in B: put1(X0,FY+1,z,n+'[facing=east]' if 'facing' in B[n]['p'] else n)
    put1(X0,FY+1,191,'chiseled_deepslate'); put1(X0,FY+2,191,'soul_campfire[facing=east,lit=true,signal_fire=false,waterlogged=false]')
    put1(X0,FY+1,192,'chiseled_deepslate'); put1(X0,FY+2,192,'soul_campfire[facing=east,lit=true,signal_fire=false,waterlogged=false]')
    for x in range(X0+3,X1-3,4):
        if get(x,FY+1,Z1)==0: put1(x,FY+1,Z1,'candle[candles=%d,lit=true]'%(1+x%4))
def props_():
    """sarcophagi, bones and webs between the ribs, an altar at the dark end"""
    def P(x,y,z,n,**k):
        n=GR+n
        if n in B and get(x,y,z)==0: put1(x,y,z,st(n,**{a:b for a,b in k.items() if a in B[n]['p']}))
    for x in range(X0+5,X1-2,6):
        P(x,FY+1,Z1-1,'sarcophagus',facing='north',part='foot') if 0 else None
    for k,x in enumerate(range(X0+3,X1-1,6)):
        for dx,dy,dz in((0,4,Z1),(1,4,Z1),(0,5,Z1),(0,4,Z0),(1,5,Z0)): 
            if get(x+dx,FY+dy,dz)==0 and not(dz==Z1 and abs(x+dx-X0-10.5)<6): put1(x+dx,FY+dy,dz,'cobweb')
        P(x+1,FY+1,Z1-0,('seated_full_skeleton','leaning_skeleton','sword_in_skeleton','torso_pile','seated_full_wither_skeleton')[k%5],facing='north')
    x=X1
    for z in range(Z0+2,Z1-1): put1(x,FY+1,z,'polished_blackstone_bricks'); put1(x,FY+2,z,'polished_blackstone_brick_slab[type=bottom]') if z not in(190,191,192,193) else None
    for z in(190,193): put1(x,FY+2,z,'polished_blackstone_bricks'); P(x,FY+3,z,'soul_fire_brazier',lit='true')
    for z,b in((191,'skull_on_pike'),(192,'wither_skull_on_pike')): P(x,FY+2,z,b,facing='west',rotation='4')
    for z in(188,189,194,195): put1(x,FY+3,z,'candle[candles=%d,lit=true]'%(1+z%4)) if get(x,FY+3,z)==0 and 0 else None
    for z in range(189,195):
        for v in(5,6): put1(x+1,FY+v,z,EM if (z in(191,192)) else 'chiseled_deepslate')
def build():
    carve(); ky,z=stairs_(); c=creatures(); trophies(); props_(); VA.cable((c[0],c[1]-1,c[2]),(c[0],FY-1,c[2]),(X1+3,FY-1,c[2])); return ky,z,c
if __name__=='__main__':
    import time
    t=time.time(); d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    WIRES.clear(); VA.CABLES.clear(); print(build()); lay_wires(); VA.lay_cables(); connect((-95,150,165,-45,185,205)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE',len(VA.CABLES),'cables'); np.savez_compressed('/dev/shm/crypt.npz',v=kit.V,s=np.array(kit.S))
