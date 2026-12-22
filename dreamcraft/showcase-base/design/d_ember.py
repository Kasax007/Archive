"""The Ember Forge at work: nether farms, steelworks with blast furnace, wart bed, furnace ladder, smithy"""
import math
import numpy as np
import kit
from kit import *; from arch import *; from rooms import *; from tech import *; from farms import *; from supply import *
import d_vault as VA
from d_harvest import node, SPD, ok
FY=142; BB='polished_blackstone_bricks'; PB='polished_blackstone'; GB='gilded_blackstone'; GO='rechiseled:gold_block_polished'; NL='betternether:cincinnasite_lantern'; CH='chiseled_polished_blackstone'
def shell():
    fill(195,FY+1,6,219,FY+13,30,'air')
    for k in range(1,13): fill(195,FY+13+k,6+k,219,FY+13+k,30-k,'air')
    fill(195,FY,6,219,FY,30,Mix((PB,5),(BB,2),('cracked_polished_blackstone_bricks',.8),noise=4,seed=3,jit=.6))
    for z in(15,21): fill(196,FY-1,z,211,FY-1,z,'lava[level=0]'); fill(196,FY,z,211,FY,z,'orange_stained_glass'); fill(196,FY-2,z,211,FY-2,z,BB)
    fill(195,FY,16,211,FY,20,'chisel:tiles_medium/deepslate'); fill(195,FY,18,211,FY,18,GO)
    for x in range(197,211,4): put1(x,FY,18,'betternether:cincinnasite_carved' if 'betternether:cincinnasite_carved' in B else CH)
    # wall base, ribs with lamps
    for x in(196,202,208,214): 
        rib((x,6),(x,30),FY+9,14,BB,1.7); 
        for z in(6,30):
            for v in range(1,10): put1(x,FY+v,z,BB if v not in(4,) else CH)
            put1(x,FY+8,z+(1 if z==6 else -1),NL)
        put1(x,FY+21,18,'iron_chain[axis=y]'); put1(x,FY+20,18,'iron_chain[axis=y]'); put1(x,FY+19,18,NL); [put1(x+dx,FY+19,18+dz,'iron_chain[axis=%s]'%('x' if dx else 'z')) for dx,dz in D4.values()]; [put1(x+2*dx,FY+19,18+2*dz,NL) for dx,dz in D4.values()]
def ladder():
    """every furnace of the pack side by side, slowest to fastest"""
    L=[('copper','9 s'),('iron','8 s'),('silver','7 s'),('gold','6 s'),('diamond','4 s'),('emerald','2 s'),('obsidian','1 s'),('netherite','1/4 s')]
    fill(195,FY+1,23,195,FY+6,29,BB)
    for k,(m,t) in enumerate(L):
        z=24+k%4+(k%4>1); y=FY+2+2*(k//4); put1(195,y,z,f'ironfurnaces:{m}_furnace[facing=east,jovial=0,lit={"true" if k%2 else "false"},type=0]')
        text(196.06,y-.6,z+.5,'east',m.upper(),'#ffcf7a',.28); text(196.06,y-.82,z+.5,'east',t,'#ffffff',.28)
    for v in range(1,7): put1(195,FY+v,26,CH if v%2 else NL)
    text(196.1,FY+5.15,26.5,'east','FURNACE LADDER: SECONDS PER ITEM','#ffb347',.5)
def armoury():
    """progress in armour from iron to the top tiers"""
    A=[('minecraft:iron','minecraft:iron_sword'),('minecraft:diamond','minecraft:diamond_sword'),('minecraft:netherite','minecraft:netherite_sword'),('mythicupgrades:ruby','mythicupgrades:ruby_sword'),('techreborn:quantum','mythicupgrades:sapphire_sword')]
    for k,(a,w) in enumerate(A):
        z=6+k*2 if k<4 else 13; 
        if z>12: z=13
        put1(195,FY+1,z,CH); put1(195,FY+2,z,'polished_blackstone_slab[type=bottom]'); stand(195,FY+2.5,z,'east',a,w)
def farms_():
    F='nether_fortress_farm'; W='nether_wastes_farm'; K=SPD+('loot_enhancement',)
    L=[(F,'blaze',['blaze_rod'],K),(F,'wither_skeleton',['coal','bone','wither_skeleton_skull'],K),(F,'magma_cube',['magma_cream'],K),(W,'ghast',['ghast_tear','gunpowder'],K),(W,'zombified_piglin',['gold_nugget','rotten_flesh','gold_ingot'],K),(W,'hoglin',['porkchop','leather'],K)]
    L=[(a,b,ok(c),tuple(e for e in d if 'easy_mob_farm:'+e in __import__('d_harvest')._I)) for a,b,c,d in L]
    fill(198,FY+1,6,212,FY+5,6,BB); c=farmrow(199,FY,7,'south','east',L,wood='crimson',lamp='shroomlight',top=CH,post='polished_basalt[axis=y]',col='#ffb27a')
    for k in range(-1,14): put1(199+k,FY+5,7,'polished_blackstone_brick_slab[type=bottom]')
    text(205.5,FY+6.3,7.6,'south','NETHER CREATURES','#ff9a4a',1.2); return c
def warts():
    """soul sand bed with a harvesting controller"""
    X,Z=203,26; y=FY+1
    fill(X-4,FY-1,Z-4,X+4,FY-1,Z+4,BB); fill(X-4,FY,Z-4,X+4,FY,Z+4,'soul_sand'); g=G(X-4,y,Z-4,X+4,y,Z+4)
    for x in range(X-4,X+5):
        for z in range(Z-4,Z+5): put1(x,y,z,f'nether_wart[age={(x*5+z*3)%4}]')
    cx=X+5; io={s:{'east':'out'} for s in range(6)}; tr(cx,y,Z,'east','greenhouse_controller',1000,(),io,7); put1(cx,y+1,Z,'techreborn:reinforced_glass'); node(cx,FY,Z,'up') 
    ctrl(cx+1,y,Z,'east'); k=0
    for u,v in((-1,0),(1,0),(0,1)): full4(cx+1,y+v,Z+u,'east',['nether_wart'] if k==0 else [],640,'crimson'); k+=1
    for u in(-1,0,1): put1(cx+1,y+(1 if u else 2),Z+u,'polished_blackstone_slab[type=bottom]')
    for z in range(Z-4,Z+5):
        if abs(z-Z)>1: put1(cx,y,z,'polished_blackstone_brick_wall')
    put1(cx+1,FY,Z,'toms_storage:inventory_cable_connector[facing=up]'); text(cx+2.06,y+2.2,Z+.5,'east','WART GARDEN','#ff7a7a',.6); return (cx+1,FY,Z)
def steel():
    """iron -> refined iron -> steel in the blast furnace, coal from the wither skeletons"""
    fill(211,FY+1,12,219,FY+1,24,BB); fill(212,FY+1,13,219,FY+1,23,'chisel:tiles_medium/deepslate')
    for z in range(12,25): put1(210,FY+1,z,'polished_blackstone_brick_stairs[facing=east,half=bottom,shape=straight]')
    for z in(11,25): fill(211,FY+1,z,219,FY+1,z,'air')
    X,Y,Z=213,145,18; IC='techreborn:industrial_machine_casing'
    fill(X+1,Y-1,Z-1,X+3,Y-1,Z+1,BB); fill(X+1,Y,Z-1,X+3,Y+3,Z+1,IC); fill(X+2,Y+1,Z,X+2,Y+2,Z,'lava[level=0]')
    # chimney over the furnace with glowing seams
    for v in range(4,18):
        r=1 if v>5 else 2
        for x in range(X+2-r,X+3+r):
            for z in range(Z-r,Z+r+1):
                e=max(abs(x-X-2),abs(z-Z))==r
                if e and (r==1 or v<6): put1(x,Y+v,z,'polished_basalt[axis=y]' if (abs(x-X-2)==r and abs(z-Z)==r) else ('magma_block' if v%4==1 else BB))
                elif not e: put1(x,Y+v,z,'air')
    for v in range(4,6): put1(X+2,Y+v,Z,'shroomlight')
    tr(X,Y,Z,'west','industrial_blast_furnace',20000,((0,'techreborn:refined_iron_ingot',8),(1,'techreborn:coal_dust',32)),{0:{'up':'in'},1:{'north':'in'},2:{'down':'out'},3:{'down':'out'}},5)
    # supplies above, products below; the furnace rests when the steel drawer is full
    CR=dict(wood='crimson'); shelf(X,Y-1,Z,'west',[('techreborn:steel_ingot',7600)]+[('techreborn:dark_ashes_dust',300)]*3,'gold',**CR)
    put1(X,Y+2,Z,'ironfurnaces:netherite_furnace[facing=west,jovial=0,lit=true,type=0]','{Settings:[I;2,1,4,4,0,0],BurnTime:200,Items:[{Slot:1b,id:"minecraft:coal",count:16}]}'); hop(X,Y+1,Z)
    shelf(X,Y+4,Z,'west',[('iron_ingot',30000)],**CR); hop(X,Y+3,Z); shelf(X,Y+3,Z+1,'west',[('coal',30000)],**CR); hop(X,Y+2,Z+1,'north')
    tr(X,Y,Z-1,'west','grinder',1000,(),{0:{'up':'in'},1:{'south':'out'}},3); shelf(X,Y+1,Z-1,'west',[('coal',30000)],**CR)
    trim((X,Y+4,Z+1),(X,Y+2,Z-1),(X,Y+3,Z-1),wood='crimson'); ctrl(X,Y+4,Z-1,'west'); port(X,Y+4,Z-2,'south'); VA.cable((X,Y+3,Z-2),(X,140,Z-2))
    port(X+1,Y-1,Z,'west'); VA.cable((X+1,Y-2,Z),(X+1,140,Z))
    for v in range(-1,4):
        for dz in(-3,3): put1(X,Y+v,Z+dz,'polished_basalt[axis=y]')
    for v in range(0,5): put1(X,Y+v,Z+2,'factory_blocks:large_pipes' if 'factory_blocks:large_pipes' in B else IC)
    put1(X,Y+1,Z+1,'factory_blocks:gears' if 'factory_blocks:gears' in B else IC); put1(X,Y-1,Z+2,BB)
    for z in range(Z-3,Z+4): put1(X,Y+5,z,'polished_blackstone_brick_slab[type=bottom]')
    wire('insulated_copper',(X,Y,Z+1),(X,Y-1,Z+1),(X,141,Z+1),(X,141,Z-1),(X,Y-1,Z-1))  # the furnace, the grinder
    text(X-.06,Y+4.3,Z+.5,'west','EMBER STEELWORKS','#ffb347',.8); text(X-.06,Y-1.35+.9,Z+2.5,'west','IRON + COAL = STEEL','#ffffff',.3)
    # lava behind glass on both sides of the back wall
    for z in(14,22):
        for v in range(2,13): put1(219,FY+v,z,'lava[level=0]'); put1(218,FY+v,z,'orange_stained_glass'); [put1(q,FY+v,z+s,BB if v%4 else CH) for s in(-1,1) for q in(218,219)]
        put1(219,FY+13,z,BB); put1(218,FY+13,z,BB)
    # casting basins
    for z in(14,22):
        fill(212,FY+2,z-1 if z>18 else z-1,214,FY+2,z+1,BB); fill(213,FY+2,z,213,FY+2,z,'lava[level=0]')
        for v in range(5,12): put1(213,FY+v,z,'iron_chain[axis=y]')
        put1(213,FY+4,z,'lava_cauldron')
def smithy():
    """hearths under the two chimneys"""
    for cz,s in((8,1),(28,-1)):
        c=circle(216,cz,3.1); e=c.edge(); c.fill(c.m,FY+1,FY+1,BB); c.fill(c.m&~e,FY+1,FY+1,'magma_block'); put1(216,FY+2,cz,'campfire[facing=north,lit=true,signal_fire=false,waterlogged=false]')
        for a in range(8):
            A=a*math.pi/4+math.pi/8; x,z=round(216+math.cos(A)*3),round(cz+math.sin(A)*3)
            for v in range(1,11): put1(x,FY+v,z,'polished_basalt[axis=y]')
        c.fill(c.m,FY+10,FY+10,BB); c2=circle(216,cz,2.); c2.fill(c2.m,FY+10,FY+10,'air')
    T=[(212,'smithing_table'),(211,'anvil[facing=north]'),(210,'grindstone[face=floor,facing=south]'),(209,'betternether:cincinnasite_forge'),(208,'betternether:cincinnasite_anvil')]
    for k,b in enumerate(('smithing_table','anvil[facing=west]','grindstone[face=floor,facing=west]','betternether:cincinnasite_anvil[facing=west]','betterend:aeternium_anvil[facing=west]','barrel[facing=up]')):
        i=b.split('[')[0]; 
        if (i if ':' in i else 'minecraft:'+i) not in B: continue
        x=212+k; put1(x if x<219 else 218,FY+1,30,'air'); 
    for k,(x,z,b) in enumerate(((219,12,'smithing_table'),(219,13,'smithing_table'),(219,23,'betternether:cincinnasite_forge'),(219,24,'blast_furnace[facing=west,lit=true]'))): put1(x,FY+2 if 12<z<24 else FY+1,z,b if (b.split('[')[0] if ':' in b else 'minecraft:'+b.split('[')[0]) in B else 'smithing_table')
    for x,z,b in((212,9,'anvil[facing=north]'),(212,11,'grindstone[face=floor,facing=west]'),(212,27,'betterend:aeternium_anvil'),(212,29,'betternether:cincinnasite_anvil')):
        n=b.split('[')[0]; n=n if ':' in n else 'minecraft:'+n
        if n in B: put1(x,FY+1,z,b if '[' in b else (st(b,facing='north') if 'facing' in B[n]['p'] else b))
def power_():
    # the furnace rests while nobody is near: a player detector switches its storage unit
    su(218,FY+2,18,'down',True); detector(218,FY+2,17,18,'north'); put1(218,FY+3,17,'redstone_lamp[lit=false]'); put1(218,FY+3,18,'techreborn:computer_cube' if 'techreborn:computer_cube' in B else IC); wire('insulated_copper',(218,FY+1,18),(218,141,18)); wire('insulated_copper',(218,141,18),(218,141,19)); wire('insulated_copper',(218,141,19),(213,141,19))
    text(218.5,FY+4.4,16.94,'north','PLAYER DETECTOR','#8fe8ff',.4); text(218.5,FY+4.18,16.94,'north','the works fire up when somebody comes near','#ffffff',.26)
def cables(a,w):
    """storage lines below the floor; the trunk comes in under the threshold"""
    VA.cable((a[0],a[1]-1,a[2]),(a[0],140,a[2])); VA.cable((a[0],140,a[2]),(199,140,18)); VA.cable((192,140,18),(214,140,18)); VA.cable((213,140,16),(213,140,18)); VA.cable((w[0],w[1]-1,w[2]),(w[0],140,w[2])); VA.cable((w[0],140,w[2]),(w[0],140,18))
def build():
    shell(); ladder(); armoury(); a=farms_(); w=warts(); steel(); smithy(); power_(); cables(a,w); text(195.6,FY+9.5,18.5,'east','THE EMBER FORGE','#ff9a4a',1.6)
if __name__=='__main__':
    import time
    t=time.time(); d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    WIRES.clear(); VA.CABLES.clear(); build(); lay_wires(); VA.lay_cables(); connect((190,130,0,224,175,36)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE',len(VA.CABLES),'cables'); np.savez_compressed('/dev/shm/ember.npz',v=kit.V,s=np.array(kit.S))
