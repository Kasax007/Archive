"""inside the haunted manor on Hollow Hill: a banquet of the dead, a witch's kitchen in the side wing, a stair, and a vampire's room with an occult corner upstairs"""
import math
from kit import *
from arch import *
CF,WH,MV,GR,DC,MF,BT='cobblefurnies:','mcwholidays:','magic_vibe_decorations:','graveyard:','decocraft:','mcwfurnitures:','beautify:'
def free(x,y,z): return get(x,y,z)==0 or 'air' in name(get(x,y,z))
def p(x,y,z,q,force=False):
    if force or free(x,y,z): put1(x,y,z,q)
def rooms(mx,mz,y):
    """mx,mz: middle of the main house (17x11, door in the south), y: its floor boards"""
    g=y+1; W=Mix(('graveyard:charred_planks',3),('dark_oak_planks',3),noise=2,seed=3); E=mx+8; N=mz-5; S_=mz+5
    # the wall to the side wing had been swallowed: closed again, with an opening, and the slit beside the wing filled
    for z in range(mz-4,mz+4):
        for v in range(0,4): put1(E,g+v,z,'air' if z in(mz-2,mz-1) and v<3 else pick(W,E,g+v,z))
    for z in(mz-2,mz-1):
        for v in range(3): put1(E+1,g+v,z,'air')
        put1(E+1,g+3,z,'stripped_pale_oak_log[axis=z]'); put1(E,g+3,z,'stripped_pale_oak_log[axis=z]'); put1(E,y,z,'dark_oak_planks'); put1(E+1,y,z,'dark_oak_planks')
    for v in range(0,4): put1(E,g+v,mz+3,pick(W,E,g+v,mz+3))
    for v in range(0,5): put1(E+1,g+5+v,mz+3,pick(W,E+1,g+5+v,mz+3))
    # stair along the east wall, up from the door
    for k in range(5): x,z=E-1,mz+4-k; put1(x,g+k,z,'dark_oak_stairs[facing=north,half=bottom]'); [put1(x,g+v,z,'dark_oak_planks' if v==k-1 else 'air') for v in range(0,k)]
    for z in(mz+1,mz+2): put1(E-1,y+5,z,'air')
    put1(E-1,g,mz,'barrel[facing=west]'); put1(E-1,g+1,mz,WH+'chaotic_cobweb'); put1(E-1,g,mz+1,'barrel[facing=west]'); put1(E-1,g,mz+2,GR+'skull_pile[facing=west]')
    up=g+5
    for z in(mz+1,mz+2): put1(E-2,up,z,'dark_oak_fence')
    put1(E-1,up,mz+3,'dark_oak_fence'); put1(E-2,up,mz+3,'dark_oak_fence'); put1(E-2,up+1,mz+3,'candle[candles=3,lit=true]')
    for z,q in((mz+1,'black_urn'),(mz+2,'purple_urn'),(mz+3,'black_urn')): put1(E,up,z,GR+q+'[facing=west]')
    # ground floor: the banquet
    T=range(mx-4,mx+5)
    for x in T: put1(x,g,mz,CF+f'black_dark_table[east={"true" if x<mx+4 else "false"},west={"true" if x>mx-4 else "false"},north=false,south=false]')
    for k,x in enumerate(range(mx-4,mx+5,2)):
        for z,f in((mz-1,'south'),(mz+1,'north')):
            if (k+(z>mz))%2==0: put1(x,g,z,WH+f'sitting_skeleton[facing={f}]' if k%2==0 else GR+f'seated_full_skeleton[facing={f}]')
            else: put1(x,g,z,CF+f'black_dark_chair[facing={f}]')
    put1(mx-5,g,mz,CF+'black_armchair[facing=east]'); put1(mx+5,g,mz,CF+'black_armchair[facing=west]')
    for x,q in((mx-4,MV+'pumpkin_cupcakes[facing=south]'),(mx-3,GR+'candle_holder[facing=south]'),(mx-2,MV+'halloween_pumpkin_pies[facing=south,stage=0]'),(mx-1,WH+'pair_of_potions'),(mx,BT+'lamp_candelabra_black[facing=south,hanging=false,on=true]'),(mx+1,'cake[bites=2]'),(mx+2,MV+'halloween_pumpkin_pies[facing=north,stage=2]'),(mx+3,GR+'candle_holder[facing=north]'),(mx+4,'skeleton_skull[rotation=4]')): put1(x,g+1,mz,q)
    # fireplace between the windows of the north wall
    for x in(mx-2,mx+2): [put1(x,g+v,N+1,'polished_blackstone_bricks') for v in range(3)]; put1(x,g+3,N+1,GR+'skull_pile[facing=south]')
    for x in range(mx-1,mx+2):
        put1(x,y,N+1,'polished_blackstone_bricks'); put1(x,y,N+2,'polished_blackstone'); put1(x,g+1,N+1,'air'); put1(x,g+2,N+1,'chiseled_polished_blackstone' if x==mx else 'polished_blackstone_bricks'); put1(x,g+3,N+1,'polished_blackstone_brick_slab[type=bottom]' if x!=mx else GR+'wither_skull_pile[facing=south]')
        [put1(x,g+v,N,'polished_blackstone_bricks') for v in(0,1)]
    put1(mx,g,N+1,'soul_campfire[lit=true,facing=south]'); put1(mx-1,g,N+1,GR+'bone_remains[facing=south]' if GR+'bone_remains' in B else 'bone_block'); put1(mx+1,g,N+1,'cauldron')
    p(mx-4,g,N+2,DC+'rocking_chair_black[facing=east]'); p(mx+4,g,N+2,CF+'black_armchair[facing=west]'); p(mx+5,g,N+1,'jukebox' if 0 else GR+'black_terracotta_urn[facing=south]'); p(mx-5,g,N+1,DC+'standing_mirror_ebony[facing=south]')
    for x in range(mx-1,mx+2):
        for z in(N+3,): p(x,g,z,'purple_carpet')
    for z in range(mz+2,mz+5): p(mx,g,z,'purple_carpet')
    # the west wall: books behind cobwebs
    for z in range(mz,mz+5):
        for v in range(3): p(mx-7,g+v,z,MV+'aesthetic_dark_oak_bookshelf[facing=east]' if (z+v)%4 else 'dark_oak_planks')
        if z%2==0: p(mx-7,g+3,z,'cobweb')
    p(mx-6,g,mz+4,CF+'black_armchair[facing=north]'); p(mx-4,g,mz+4,GR+'leaning_skeleton[facing=north]'); p(mx-5,g+2,mz+4,WH+'bat_wall_deco_1[facing=north]'); p(mx+3,g+2,mz+4,WH+'spider_wall_deco_1[facing=north]'); p(mx+4,g,mz+4,WH+'haunting_ghost[facing=north]')
    for x,z in((mx-5,N+1),(mx+7,N+1),(mx+7,mz-1),(mx-5,mz+4)): p(x,g+3,z,'cobweb')
    for x in(mx-4,mx+4): p(x,g+3,mz,BT+'lamp_candelabra_black[facing=south,hanging=true,on=true]')
    put1(mx,g+3,mz,'mcwlights:iron_chandelier[lit=true]')
    # the witch's kitchen in the side wing
    wx,wz=mx+13,mz-3; X0,X1,Z0,Z1=wx-3,wx+3,wz-2,wz+4
    for x in range(X0,X1+1):
        p(x,g,Z0,'farmersdelight:dark_oak_cabinet[facing=south]' if x%2 else 'barrel[facing=south]')
    for x,q in((X0,WH+'three_potions'),(X0+1,'brewing_stand[has_bottle_0=true,has_bottle_1=true,has_bottle_2=false]'),(X0+2,WH+'witch_hat'),(X0+3,MV+'crystal_ball[facing=south]'),(X0+4,WH+'single_potion'),(X0+5,'brewing_stand[has_bottle_0=true,has_bottle_1=false,has_bottle_2=true]'),(X0+6,WH+'pair_of_potions')): p(x,g+1,Z0,q)
    put1(wx,g,wz+1,WH+'witch_cauldron[facing=west]')
    for z in range(Z0+1,Z1+1):
        for v in range(2): p(X1,g+v,z,'bookshelf' if (z+v)%3 else MV+'aesthetic_dark_oak_bookshelf[facing=west]')
        p(X1,g+2,z,('candle[candles=4,lit=true]','potted_wither_rose','skeleton_skull[rotation=12]','potted_crimson_roots','candle[candles=2,lit=true]','cobweb')[(z-Z0-1)%6])
    p(X0+1,g,Z1,WH+'happy_ghost[facing=north]'); p(X0+3,g,Z1,MV+'witchy_brewing_pot_active[facing=north]' if 'facing' in B[MV+'witchy_brewing_pot_active']['p'] else MV+'witchy_brewing_pot_active'); p(X0+5,g,Z1,'lectern[facing=north]'); p(X0,g+4,Z1,'cobweb'); p(X1,g+4,Z0,'cobweb')
    for x,z in((X0+1,wz-1),(X1-1,wz+3)): p(x,g+4,z,BT+'lamp_candelabra_black[facing=south,hanging=true,on=true]')
    # upstairs: the count's bed under a canopy, bath of roses, mirror; occult corner
    bx=mx-1
    for x,z in((bx-2,N+1),(bx+3,N+1),(bx-2,N+4),(bx+3,N+4)): [put1(x,up+v,z,'dark_oak_fence') for v in range(3)]
    for x in range(bx-2,bx+4):
        for z in range(N+1,N+5): put1(x,up+3,z,'dark_oak_slab[type=bottom]'); 
    for x in(bx,bx+1): put1(x,up,N+1,'black_bed[facing=north,part=head]'); put1(x,up,N+2,'black_bed[facing=north,part=foot]')
    for x,q in((bx-1,'candle_holder'),(bx+2,'candle_holder')): put1(x,up,N+1,'dark_oak_planks'); put1(x,up+1,N+1,GR+q+'[facing=south]')
    for x in range(bx-1,bx+3): p(x,up,N+3,'purple_carpet'); p(x,up,N+4,'purple_carpet')
    p(mx+6,up,N+1,DC+'bathtub_clawfoot_black_roses[facing=south]'); p(mx+8,up,N+2,DC+'standing_mirror_ebony[facing=west]'); p(mx+7,up,N+4,'decocraft:potted_fern_black' if 'decocraft:potted_fern_black' in B else 'potted_wither_rose')
    put1(mx-5,up,N+3,GR+'dark_oak_coffin[facing=south,part=head,open=false,is_coffin=true]') if 0 else None
    # circle of chalk with candles, a crystal ball in the middle
    cx,cz=mx-4,mz+2
    for k in range(16):
        a=k*math.pi/8; x,z=round(cx+math.cos(a)*2.4),round(cz+math.sin(a)*2.4)
        if free(x,up,z): put1(x,up,z,'candle[candles=2,lit=true]' if k%4==2 else f'chalk:white_glow_chalk_mark[facing=up,orientation={k%8}]')
    put1(cx,up,cz,GR+'pedestal'); put1(cx,up+1,cz,MV+'crystal_ball[facing=east]')
    for z in range(mz,mz+5):
        for v in range(3): p(mx-8,up+v,z,MV+'aesthetic_dark_oak_bookshelf[facing=east]' if (z*2+v)%5 else 'chiseled_bookshelf[facing=east,slot_0_occupied=true,slot_2_occupied=true,slot_4_occupied=true]')
    p(mx+1,up,mz+5,MF+'dark_oak_desk[connection=left,facing=north]'); p(mx+2,up,mz+5,MF+'dark_oak_desk[connection=right,facing=north]'); p(mx+1,up+1,mz+5,GR+'lore_book[facing=north,variant=open]'); p(mx+2,up+1,mz+5,'candle[candles=1,lit=true]'); p(mx+1,up,mz+4,CF+'black_dark_chair[facing=south]')
    p(mx+4,up,mz+5,GR+'sideways_full_skeleton[facing=north]' if 0 else WH+'ghost[facing=north]'); p(mx-1,up,mz+5,GR+'skull_on_pike[facing=north]')
    for x,z in((mx-8,mz-1),(mx+8,N+1),(mx+8,mz+5)): p(x,up+4,z,'cobweb')
    for x,z in((mx+4,mz),(mx-6,mz-1)): p(x,up+4,z,BT+'lamp_candelabra_black[facing=south,hanging=true,on=true]')
