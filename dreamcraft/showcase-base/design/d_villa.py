"""'Villa Dreamline': the modern home of the base on its own isle. Glass and white concrete, an infinity pool with a view of the citadel,
every room furnished with DecoCraft, and a small solar grid on the roof that shows the first steps of both tech mods"""
import math, random
import numpy as np
import kit, rooms
from kit import *; from land import *; from arch import *; from props import *; from rooms import *
from house import Fr
CX,CZ,GY=-140,-50,172
F=Fr(-136,GY,-50,'east')   # u to the north, v up, w to the west (into the house)
SIDE={k:dirs('{'+k+'}','east') for k in 'fblr'}
WH='white_concrete'; WOOD='chisel:vertical/spruce_planks'; SOFF='chisel:smooth/spruce_planks'; DARK='black_concrete'; GL='connectedglass:borderless_glass'; PANE='connectedglass:borderless_glass_pane'
FLOOR='chisel:large/oak_planks'; TILE='stoneworks:calcite_tiles'; DECK='chisel:large/spruce_planks'; PAVE='stoneworks:andesite_pavers'; LIGHT='sea_lantern'
ALD='additional_lights:al_lamp_birch_planks[facing=down,waterlogged=false]'; ALU='additional_lights:al_lamp_stone[facing=up,waterlogged=false]'
HIT=[]; WIRED=[]
def D(u,v,w,d,n):
    """DecoCraft piece at u,v,w with its front to d (f b l r)"""
    import deco
    X=F.p(u,v,w); f=SIDE[d]; b=n.split('[')[0]; assert 'decocraft:'+b in B and b in deco.defs(),n
    for c in [(0,0,0)]+deco.cells(b,f):
        q=(X[0]+c[0],X[1]+c[1],X[2]+c[2])
        if get(*q): HIT.append((n,(u,v,w),name(get(*q))))
    deco_(*X,f,n)
def S(u,v,w,q,be=None): F.set(u,v,w,q,be)
def P(*a): F.fill(*a)
def umbrella(u,v,w,c):
    for k,h in enumerate(('lower','upper')): S(u,v+k,w,f'raft:beach_umbrella_{c}[half={h}]')
def bedset(u,v,w,d,n):
    """beds: block state 'bed' is worked out by the mod itself"""
    D(u,v,w,d,n)
def door(u,w,f,wood='white',hinge='left',kind=None,v=1):
    b=kind or 'mcwdoors:birch_modern_door'
    for i,h in enumerate(('lower','upper')): S(u,v+i,w,f'{b}[facing={SIDE[f]},half={h},hinge={hinge},open=false,powered=false]')

# ------------------------------------------------------------------------------------------------ the isle
def island():
    I=Isle(CX,CZ,27,GY,40,83,ex=1.,ez=1.04,wob=.2,amp=2)
    I.flatbox(-155,-67,-112,-33,GY,6); I.paint(); I.rocks(6,3); return I

# ------------------------------------------------------------------------------------------------ walls, floors, glass
def shell():
    P(-13,1,-5,13,13,17,'air')
    P(-13,-2,-1,13,-1,16,'stoneworks:andesite_plates'); P(-13,0,-1,13,0,16,WH); P(-11,0,1,11,0,14,FLOOR)
    # ground floor: back, south and north walls
    P(-12,1,15,12,9,15,WH); P(-12,1,0,-12,4,15,WOOD); P(12,1,0,12,9,15,WH)
    # east front of the ground floor under the upper volume: wood around the door, glass beside it
    P(-11,1,0,-7,4,0,WOOD); P(-6,1,0,-1,4,0,GL); P(-6,4,0,-1,4,0,WOOD)
    # glass front of the high living room
    P(1,1,0,11,9,0,GL)
    for u in(4,8): P(u,1,0,u,9,0,DARK)
    P(1,5,0,11,5,0,DARK); P(0,1,0,0,9,0,WH); P(12,1,0,12,9,0,WH)
    # chimney block in the north wall, windows left and right of it
    P(12,1,2,13,12,7,Mix(('stoneworks:deepslate_plates',1),('polished_deepslate',1),noise=3,seed=5)) if 'stoneworks:deepslate_plates' in B else P(12,1,2,13,12,7,'polished_deepslate')
    P(12,1,9,12,3,13,GL); P(12,7,9,12,8,13,GL); P(12,7,1,12,8,1,GL)
    # upper floor: slab, box frame, soffit
    P(-13,5,-4,0,5,15,WH); P(-12,5,-3,-1,5,-1,SOFF); P(1,5,8,11,5,14,WH); P(-11,5,1,-1,5,4,SOFF)
    P(-13,6,-4,-13,9,15,WH); P(0,6,-4,0,9,-1,WH); P(-13,10,-4,0,10,15,WH); P(0,5,-4,0,10,-4,WH); P(-13,5,-4,-13,10,-4,WH)
    P(-12,6,-3,-1,9,-3,GL); P(-9,6,-3,-9,9,-3,DARK); P(-5,6,-3,-5,9,-3,DARK)
    # roof over the living room and the rooms behind it: wide overhang with a wooden soffit
    P(1,10,-3,15,10,16,WH); P(1,10,-2,11,10,7,SOFF); P(13,10,-2,14,10,15,SOFF)
    for u in range(1,16): S(u,11,-3,'smooth_quartz_slab[type=bottom]'); S(u,11,16,'smooth_quartz_slab[type=bottom]')
    for w in range(-2,16): S(15,11,w,'smooth_quartz_slab[type=bottom]')
    # strip windows: behind the kitchen counter, in the bath and in the rooms to the west
    P(3,2,15,8,2,15,GL); P(-11,8,15,-7,8,15,'connectedglass:borderless_glass_white'); P(-13,8,8,-13,8,13,'connectedglass:borderless_glass_white'); P(-13,7,-1,-13,8,1,GL); P(1,7,15,4,8,15,GL); P(8,7,15,11,8,15,GL); P(-3,6,15,-1,9,15,GL)
    P(-12,2,3,-12,3,4,GL); P(-12,3,9,-12,3,12,'connectedglass:borderless_glass_white')
    # inner walls
    P(-5,1,1,-5,4,14,WH); P(-5,1,2,-5,3,4,'air'); P(-11,1,7,-6,4,7,WH); P(-5,6,-2,-5,9,14,WH); P(-12,6,6,-6,9,6,WH); P(1,6,10,11,9,10,WH); P(6,6,11,6,9,14,WH); P(0,6,10,0,9,10,WH)
    door(-7,7,'b','white','left'); door(-5,1,'l','white','left',v=6); door(-5,10,'l','white','right',v=6); door(4,10,'b','white','left',v=6); door(8,10,'b','white','right',v=6)
    # entrance
    door(-9,0,'b',hinge='right',kind='mcwdoors:spruce_modern_door'); door(-8,0,'b',hinge='left',kind='mcwdoors:spruce_modern_door')
def lights():
    """lights sunk into the ceilings, set after all floors"""
    for u,w in((-9,-2),(-5,-2),(-2,-2),(-9,3),(-6,3),(-2,2)): S(u,4,w,ALD)
    for u,w in((3,2),(9,2),(3,6),(9,6),(6,4)): S(u,10,w,LIGHT)
    for u,w in((-9,2),(-9,-1),(-9,10),(-2,0),(-2,8),(3,9),(9,9),(3,13),(9,13),(-2,12)): S(u,10,w,LIGHT)
    for u,w in((4,12),(8,12),(4,9),(8,9)): S(u,4,w,ALD)
    for u,w in((-10,10),(-8,13),(-8,9)): S(u,4,w,ALD)

def stairs():
    for k in range(1,6):
        for u in(-4,-3):
            S(u,k,2+k,'smooth_quartz_stairs[facing={b},half=bottom,shape=straight]')
            if k>1: S(u,k-1,2+k,'smooth_quartz_stairs[facing={f},half=top,shape=straight]')
    P(-4,5,4,-3,5,6,'air')
    for w in range(3,8): S(-2,6,w,PANE)
    for u in(-4,-3): S(u,6,3,PANE)
    # void of the living room: glass rails
    for w in range(1,8): S(0,6,w,PANE)
    for u in range(1,12): S(u,6,8,PANE)

# ------------------------------------------------------------------------------------------------ ground floor
def hall():
    D(-11,1,1,'r','coat_stand_oak'); D(-11,1,3,'r','modular_desk_drawers_white'); D(-11,1,4,'r','modular_desk_drawers_white'); D(-11,2,3,'r','table_lamp_white_on'); D(-11,2,4,'r','envelopes')
    S(-11,1,6,'potted_flowering_azalea_bush'); D(-9,1,-1,'f','welcome_mat'); D(-8,1,-1,'f','welcome_mat'); D(-10,2,-1,'f','doorbell_white')
    D(-6,1,6,'f','tall_book_stack_1'); P(-9,1,2,-7,1,5,'light_gray_carpet'); D(-9,2,6,'f','arch_mirror_gold')
    for u in(-11,-6): S(u,1,-1,'potted_bamboo')
def utility():
    D(-11,1,14,'f','washer'); D(-10,1,14,'f','dryer'); D(-9,1,14,'f','bottom_cabinet_1_white'); D(-8,1,14,'f','laundry_basket_rattan')
    D(-11,3,14,'f','top_cabinet_1_white'); D(-10,3,14,'f','top_cabinet_3_white'); D(-9,3,14,'f','top_cabinet_4_white'); D(-9,2,14,'f','sink_clutter_blue')
    D(-9,1,11,'f','ironing_board'); D(-11,1,12,'r','mop'); D(-11,1,11,'r','wireless_vacuum'); D(-7,1,13,'l','robo_vacuum_white')
    D(-6,1,13,'l','decobench'); D(-6,1,10,'l','decomposer')   # DecoCraft's own two machines
    D(-6,1,9,'l','pedal_trash_can')
    # smart home: a shared storage in the floor feeds the climate controller (flight, soft landing, no monsters around the villa)
    from d_harvest import node
    import d_rft as RF
    node(*F.p(-11,0,8),'up'); RF.environment(*F.p(-11,1,8),('flight','featherfalling','peaceful'),40,140,215); S(-11,2,8,'potted_bamboo')
def lounge():
    # sunken seating pit
    P(2,-1,1,10,-1,7,FLOOR); P(3,0,2,9,0,6,'air'); P(3,-1,2,9,-1,6,FLOOR); P(4,0,3,8,0,5,'light_gray_carpet')
    c='cream'
    for w in range(3,6): D(3,0,w,'r',f'couch_middle_{c}')
    D(3,0,2,'r',f'couch_corner_{c}'); D(3,0,6,'r',f'couch_corner_{c}')
    for u in(4,5): D(u,0,2,'b',f'couch_middle_{c}'); D(u,0,6,'f',f'couch_middle_{c}')
    D(6,0,2,'b',f'couch_right_{c}'); D(6,0,6,'f',f'couch_left_{c}')
    S(6,0,4,'mcwfurnitures:oak_coffee_table'); S(5,0,4,'mcwfurnitures:oak_coffee_table'); D(6,1,4,'l','tablet_black'); S(5,1,4,'potted_blue_orchid')
    S(9,0,4,'smooth_quartz_stairs[facing={r},half=bottom]'); S(9,0,3,'smooth_quartz_stairs[facing={r},half=bottom]'); S(9,0,5,'smooth_quartz_stairs[facing={r},half=bottom]')
    # fire in the chimney block, the big screen above it, shelves beside it
    P(12,1,3,12,1,6,'soul_campfire[lit=true]'); P(12,1,3,12,1,6,'campfire[lit=true,facing={l}]')
    for w in range(3,7): S(12,2,w,'air') if w in(4,5) else S(12,2,w,'polished_deepslate')
    P(12,1,3,12,1,6,'netherrack'); [S(12,2,w,'fire') for w in(4,5)]; [S(11,2,w,PANE) for w in(4,5)]; P(11,1,2,11,1,7,'polished_deepslate_slab[type=bottom]') if 'minecraft:polished_deepslate_slab' in B else None
    D(11,4,4,'l','tv_wall_large_pirate_flipbook')
    D(11,1,1,'l','table_lamp_tall_white_on'); S(11,1,8,'potted_flowering_azalea_bush'); D(1,1,7,'r','armchair_leather_brown'); D(1,1,1,'b','rocking_chair_oak')
    # a big picture high on the wall and pendant lamps in the open space
    for (u,w,n) in((5,3,5),(7,5,4),(6,4,3)):
        for v in range(10-n,10): S(u,v,w,'iron_chain[axis=y]')
        S(u,9-n,w,'additionallanterns:quartz_lantern[hanging=true]')
def dining():
    for u in range(-2,2):
        for w in(11,12): S(u,1,w,'decocraft:kitchen_table_oak[facing=east,lifted=false,%s]'%','.join(f'{SIDE[k]}={"true" if t else "false"}' for k,t in(('l',u>-2),('r',u<1),('f',w>11),('b',w<12))))
        D(u,1,10,'b','chair_1_white'); D(u,1,13,'f','chair_1_white'); D(u,2,11,'f','table_setting_single'); D(u,2,12,'b','table_setting_single')
    D(-3,1,12,'r','chair_1_white'); D(-3,1,11,'r','chair_1_white')
    S(-1,4,11,'mcwlights:golden_chandelier') if 'mcwlights:golden_chandelier' in B else None
def kitchen():
    # counter along the back wall, seen from the front: fridge and tall cabinet in the corner, hob in the middle, sink under the window
    D(11,1,14,'l','bottom_cabinet_corner_inner_white'); D(10,1,14,'f','bottom_cabinet_1_white'); D(9,1,14,'f','stove_on'); D(8,1,14,'f','bottom_cabinet_2_white'); D(7,1,14,'f','dishwasher'); D(6,1,14,'f','sink_cabinet_white'); D(5,1,14,'f','bottom_cabinet_1_white'); D(4,1,14,'f','bottom_cabinet_2_white'); D(3,1,14,'f','wine_cabinet_1_white')
    D(10,3,14,'f','top_cabinet_1_white'); D(9,3,14,'f','wall_hood[lit=true]'); D(8,3,14,'f','top_cabinet_3_white'); D(7,3,14,'f','top_cabinet_4_white'); D(5,3,14,'f','top_cabinet_4_white'); D(4,3,14,'f','top_cabinet_3_white'); D(3,3,14,'f','wine_cabinet_2_white'); D(6,3,14,'f','top_cabinet_2_white')
    D(6,2,14,'f','kitchen_sink_silver_on'); D(10,2,14,'f','knife_block'); D(8,2,14,'f','toaster_mint'); D(4,2,14,'f','coffee_grinder'); D(3,2,14,'f','mixer_mint'); D(11,2,14,'l','spice_rack_white')
    D(11,1,13,'l','fridge_large'); D(11,1,11,'l','middle_cabinet_white')
    D(11,1,10,'l','bottom_cabinet_1_white'); D(11,2,10,'l','microwave_on'); D(11,3,10,'l','top_cabinet_1_white')
    for u in range(4,9): D(u,1,11,'b','bottom_cabinet_island_white')
    D(5,2,11,'b','blender_mint'); D(7,2,11,'b','drying_rack_silver'); S(4,2,11,'potted_pink_tulip')
    for u in(4,6,8): D(u,1,10,'b','stool_1_oak')
    for u in(5,7): S(u,4,11,'additionallanterns:quartz_lantern[hanging=true]')

# ------------------------------------------------------------------------------------------------ upper floor
def bedroom():
    P(-12,5,-2,-6,5,5,FLOOR); P(-10,6,-1,-8,6,2,'white_carpet')
    bedset(-9,6,5,'f','double_bed_white_light_blue'); D(-11,6,5,'f','bedside_table_white'); D(-6,6,5,'f','bedside_table_white'); D(-11,7,5,'f','table_lamp_pink_on'); D(-6,7,5,'f','table_lamp_pink_on'); D(-7,6,5,'f','bedside_table_open_1_white'); D(-7,7,5,'f','alarm_clock_light_blue')
    D(-12,6,3,'r','closet_7_white'); D(-12,6,2,'r','closet_6_white_open'); D(-12,6,-2,'r','standing_mirror_white')
    D(-6,6,-1,'l','vanity_center_white'); D(-6,6,-2,'l','vanity_left_white'); D(-6,6,0,'l','vanity_right_white'); D(-7,6,-1,'r','stool_3_white'); D(-6,7,5,'f','brush_and_comb') if 0 else None
    D(-9,9,5,'f','air_conditioner') if 0 else None
    S(-12,6,0,'potted_white_tulip')
def bath():
    P(-12,5,7,-6,5,14,TILE); P(-12,6,14,-6,7,14,'air')
    P(-12,6,10,-9,6,13,TILE); [S(u,6,9,'smooth_quartz_stairs[facing={b},half=bottom,shape=straight]') for u in range(-12,-8)]
    for w in range(10,13): S(-8,6,w,'smooth_quartz_stairs[facing={l},half=bottom,shape=straight]')
    D(-11,7,12,'f','bathtub_clawfoot_gold_roses'); D(-9,7,12,'l','floor_mixer_gold')
    S(-12,7,10,'white_candle[candles=4,lit=true,waterlogged=false]'); S(-12,7,13,'potted_bamboo'); S(-9,7,13,'white_candle[candles=3,lit=true,waterlogged=false]'); S(-10,7,13,'potted_pink_tulip')
    D(-12,6,7,'r','toilet_white'); D(-12,7,8,'r','toilet_paper_gold'); D(-12,6,8,'r','waste_basket_silver')
    # rain shower behind glass
    D(-7,7,14,'f','shower_system_gold_on'); D(-6,8,14,'f','shower_caddy_gold'); P(-7,5,13,-6,5,14,'chisel:tiles_medium/deepslate' if 'chisel:tiles_medium/deepslate' in B else TILE)
    for v in(6,7,8): S(-8,v,14,PANE); S(-8,v,13,PANE); S(-7,v,12,PANE)
    # washstand with two basins on the wall to the hall
    D(-6,6,7,'l','bathroom_counter_left_white'); D(-6,6,8,'l','bathroom_counter_white'); D(-6,6,9,'l','bathroom_counter_white')
    D(-6,7,8,'l','square_sink_gold_on'); D(-6,7,7,'l','square_sink_gold_on'); D(-6,8,8,'l','arch_mirror_gold'); D(-6,8,7,'l','arch_mirror_gold'); D(-6,7,9,'l','sink_clutter_pink')
    D(-10,7,7,'b','towel_heater_gold'); D(-8,7,7,'b','towel_bar_gold'); D(-6,6,11,'l','laundry_basket_rattan'); D(-6,6,10,'l','closet_4_white'); P(-8,6,8,-7,6,9,'white_carpet')
def upper_hall():
    P(-4,5,-2,-1,5,14,FLOOR); P(-4,5,4,-3,5,6,'air'); P(0,5,0,0,5,14,FLOOR)
    # reading corner behind the big window, with the citadel in view
    D(-4,6,-1,'r','lounge_chair_oak'); D(-4,6,1,'f','tall_book_stack_1'); D(-3,6,1,'f','tall_book_stack_messy_2'); D(-1,6,-2,'b','rocking_chair_oak'); D(-1,6,1,'f','table_lamp_tall_gray_on') ; P(-3,6,0,-2,6,0,'light_blue_carpet')
    for u,w in((-4,8),(-4,9),(-4,11),(-4,12)):
        for v in(6,7,8): S(u,v,w,'chiseled_bookshelf[facing={r},slot_0_occupied=true,slot_1_occupied=true,slot_2_occupied=true,slot_3_occupied=%s,slot_4_occupied=true,slot_5_occupied=%s]'%('true' if (v+w)%2 else 'false','true' if (v+w)%3 else 'false'))
    D(-2,6,14,'f','coat_stand_white'); S(-4,6,14,'potted_bamboo')
def gallery():
    P(1,5,8,11,5,9,FLOOR); D(11,6,9,'l','crt_tv_static_flipbook') if 0 else None
    S(11,6,9,'potted_flowering_azalea_bush'); D(6,6,9,'f','modular_desk_drawers_white'); D(6,7,9,'f','tall_book_stack_messy_1')
def kids():
    P(1,5,11,5,5,14,FLOOR); P(2,6,12,4,6,13,'lime_carpet')
    bedset(1,6,13,'f','bunk_bed_white_light_blue'); D(5,6,14,'l','closet_3_white'); D(5,7,14,'l','crt_tv_game_1_flipbook'); D(5,6,13,'l','closet_1_white'); D(5,7,13,'l','desk_fan_mint'); D(3,6,14,'f','closet_5_white')
    S(4,6,14,'tamacraft:toy_box') if 'tamacraft:toy_box' in B else None
    for (u,v,w,n) in((5,6,11,'void_kitten_plush'),(1,6,11,'tide_dragon_plush'),(3,7,14,'hex_toad_plush'),(2,6,14,'pebble_golem_plush')): S(u,v,w,f'tamacraft:{n}[rotation=4]')
    S(3,6,11,'chalk:white_chalk_mark') if 0 else None
def office():
    P(7,5,11,11,5,14,FLOOR); P(8,6,12,10,6,13,'gray_carpet')
    D(7,6,14,'f','filing_cabinet_white'); D(8,6,14,'f','modular_desk_drawers_white'); D(10,6,14,'f','modular_desk_drawers_white'); S(9,6,14,'decocraft:wooden_table_white[facing=east,lifted=false,north=true,south=true,east=false,west=false]')
    D(11,6,14,'f','modular_desk_drawers_white'); D(9,7,14,'f','tablet_black'); D(8,7,14,'f','office_phone_white'); D(10,7,14,'f','table_lamp_black_on'); D(11,7,14,'f','tall_book_stack_2'); D(9,6,13,'b','office_chair_black')
    D(11,7,12,'l','cork_board'); D(7,8,14,'f','calendar') if 0 else None; D(11,6,11,'l','closet_1_white'); D(11,7,11,'l','smartphone_mint'); D(7,6,12,'r','closet_4_white'); D(11,6,12,'l','waste_basket_black')

# ------------------------------------------------------------------------------------------------ roof: terrace with a hot tub, solar museum
EPP=[f'energizedpower:solar_panel_{i}' for i in range(1,8)]; TRP=[f'techreborn:{k}_solar_panel' for k in('basic','advanced','industrial','ultimate','quantum')]
def roof_():
    P(-13,11,-4,0,11,15,'air'); P(-12,10,-3,-1,10,14,DECK)
    for u,w in((-9,2),(-9,-1),(-9,10),(-2,0),(-2,8),(-2,12)): S(u,10,w,LIGHT)
    for u in range(-13,1):
        for w in(-4,15): S(u,11,w,'connectedglass:borderless_glass_pane')
    for w in range(-3,15): S(-13,11,w,'connectedglass:borderless_glass_pane')
    for w in range(-3,15): S(0,11,w,'connectedglass:borderless_glass_pane')
    # hot tub: soul sand under water really bubbles
    P(-12,11,8,-7,12,13,WOOD); P(-11,12,9,-8,12,12,'air'); P(-11,11,9,-8,11,12,'soul_sand'); P(-11,12,9,-8,12,12,'water[level=0]')
    for w in(9,10,11,12): S(-6,11,w,'spruce_stairs[facing={l},half=bottom]')
    D(-10,11,1,'f','lounge_chair_white'); D(-8,11,1,'f','lounge_chair_white'); umbrella(-9,11,2,'blue')
    S(-3,11,4,'potted_flowering_azalea_bush'); S(-12,11,-3,'potted_bamboo'); S(-1,11,-3,'potted_bamboo')
def lift():
    for v in(0,5,10): S(-1,v,14,'elevatorid:elevator_white'); S(-1,v+1,14,'air'); S(-1,v+2,14,'air')
def solar():
    """both ways to harvest the sun side by side: every panel of Tech Reborn and of Energized Power, each row on its cable, with storage and lamps"""
    import tech as T
    P(1,11,-2,14,11,15,'air')
    for w in(5,6,7): S(0,11,w,'air')                                  # way from the terrace
    for u in range(1,15): S(u,10,6,'smooth_quartz')
    for i,u in enumerate(range(3,13,2)): S(u,12,3,st(TRP[i],facing='north'))
    T.wire('hv',F.p(3,11,3),F.p(12,11,3)); S(13,11,3,'techreborn:medium_voltage_su[facing={b}]'); T.wire('tin',F.p(13,11,4),F.p(13,11,5))
    for v in(12,13): S(13,v,4,'air')
    S(13,12,4,'techreborn:lamp_led[active=true,facing=up]'); S(13,12,5,'techreborn:lamp_led[active=true,facing=up]')
    for i,u in enumerate(range(2,9)): S(u,12,9,EPP[i])
    T.epwire('copper',F.p(2,11,9),F.p(9,11,9)); S(10,11,9,'energizedpower:battery_box[facing={f}]'); T.epwire('tin',F.p(11,11,9),F.p(13,11,9))
    for u in(11,13): S(u,12,9,'energizedpower:powered_lamp[level=15]')
    q=F.p(2,0,1); text(q[0]+.5,GY+12.2,q[2]+.5,SIDE['l'],'Tech Reborn: basic to quantum','#8dffb0',.6); q=F.p(2,0,7); text(q[0]+.5,GY+12.2,q[2]+.5,SIDE['l'],'Energized Power: tier 1 to 7','#ffd76a',.6)

# ------------------------------------------------------------------------------------------------ outside
def pool():
    u0,u1,w0,w1=1,11,-17,-7
    P(-13,0,-6,15,0,-2,TILE); P(-1,0,-18,14,0,-6,TILE); P(u0-1,-4,w0-1,u1+1,0,w1+1,WH); P(u0,-3,w0,u1,0,w1,'air'); P(u0,-3,w0,u1,-3,w1,'light_blue_concrete')
    for u in(3,6,9):
        for w in(-15,-12,-9): S(u,-3,w,'raft:glowing_tidestone' if 'raft:glowing_tidestone' in B else 'sea_lantern')
    P(u0,-2,w0,u1,0,w1,'water[level=0]'); P(u0,-1,w0-1,u1,0,w0-1,GL)   # the outer edge is glass: the water seems to end in the sky
    for k in(0,1): S(u0+k,-2+k,w1,'smooth_quartz_stairs[facing={r},half=bottom,waterlogged=true]')
    for u in(3,5,8,10): D(u,1,-5,'f','lounge_chair_white')
    for u in(4,9): umbrella(u,1,-5,'yellow' if u==4 else 'blue')
    for v in(1,2): S(12,v,-10,'raft:driftwood_planks'); S(12,v,-9,'raft:surfboard_red[facing={b},half=%s]'%('lower' if v==1 else 'upper'))   # a rack: the board needs a wall behind it
    # deck with a table outside, grill and chimes under the overhang
    P(-12,0,-9,-3,0,-3,DECK)
    for u in(-11,-10):
        for w in(-7,-6): S(u,1,w,'decocraft:kitchen_table_spruce[facing=east,lifted=false,%s]'%','.join(f'{SIDE[k]}={"true" if t else "false"}' for k,t in(('l',u>-11),('r',u<-10),('f',w>-7),('b',w<-6))))
    D(-12,1,-7,'r','chair_2_spruce'); D(-12,1,-6,'r','chair_2_spruce'); D(-9,1,-7,'l','chair_2_spruce'); D(-9,1,-6,'l','chair_2_spruce'); D(-11,2,-7,'f','table_setting_double'); D(-10,2,-6,'b','table_setting_double')
    for h,v in(('upper',4),('lower',3)): S(-3,v,-3,f'chimes:bamboo_chimes[facing=north,half={h},placement=natural,tied=false,waterlogged=false]')
def garden(I):
    R=random.Random(4); SLAB=Mix(('smooth_stone',3),('stoneworks:andesite_plates',1),noise=2,seed=3)
    # large stepping slabs from the bridge to the door, low hedges and lamps along them
    for k in range(4):
        w1=-10-k*4; P(-10,0,w1-2,-7,0,w1,SLAB)
    c=circle(-119,-39,4.4); c.fill(c.m,GY,GY,PAVE); c.fill(c.edge(),GY,GY,'smooth_stone'); c.fill(c.m,GY+1,GY+3,'air')
    under=Mix(('stone',4),('andesite',2),('stone_bricks',1),noise=3,seed=9)     # the part beyond the rim gets a rock foot
    for x,z in zip(c.X[c.m].astype(int),c.Z[c.m].astype(int)):
        for v in range(1,2+int((4.6-math.hypot(x+119,z+39))*1.3)):
            if get(x,GY-v,z)==0: put1(x,GY-v,z,pick(under,x,GY-v,z))
    for w in range(-20,-9):
        for u in(-12,-5):
            if I.on(F.p(u,0,w)[0],F.p(u,0,w)[2]): S(u,0,w,'grass_block'); S(u,1,w,'mcwfences:azalea_hedge' if 0 else 'azalea_leaves[persistent=true]' if w%3 else 'flowering_azalea_leaves[persistent=true]')
    for u,w in((-12,-9),(-5,-9),(-12,-21),(-5,-21)): S(u,1,w,'polished_andesite'); S(u,2,w,ALU)
    D(-13,1,-19,'f','mailbox_light_blue')
    # fire pit lounge on the south side
    x,z=-130,-30; c=circle(x,z,4.6); c.fill(c.m,GY,GY,PAVE); c.fill(c.edge(),GY,GY,'smooth_stone'); c.fill(c.m,GY+1,GY+4,'air'); put1(x,GY+1,z,'additional_lights:fire_pit_l_smooth_stone[lit=true,firetype=normal,waterlogged=false]')
    for d,(dx,dz) in D4.items(): put1(x+dx*3,GY+1,z+dz*3,f'raft:deck_chair[facing={OPP[d]}]')
    for a,b in((-2,-3),(3,2)): put1(x+a,GY+1,z+b,'stripped_spruce_log[axis=y]')
    # pet corner behind the flap of the utility room
    S(-12,1,12,'tamacraft:pet_flap[facing={l},open=false]')
    x0,z0,x1,z1=-152,-36,-142,-29
    for a in range(x0,x1+1):
        for b in(z0,z1):
            if b==z1 and I.on(a,b): put1(a,I.h(a,b)+1,b,'spruce_fence')
    for b in range(z0,z1+1):
        for a in(x0,x1):
            if I.on(a,b): put1(a,I.h(a,b)+1,b,'spruce_fence')
    for a,b,q in((-150,-34,'tamacraft:pet_house[facing=east]'),(-150,-31,'tamacraft:dragon_nest'),(-147,-31,'tamacraft:bouncy_mushroom'),(-144,-31,'tamacraft:scratching_post'),(-146,-35,'tamacraft:food_bowl[fill=3]'),(-144,-34,'tamacraft:running_wheel[facing=west,running=false]')):
        b0=q.split('[')[0]
        if b0 in B: put1(a,I.h(a,b)+1,b,st(b0,**{k:v for k,v in (t.split('=') for t in q[len(b0)+1:-1].split(',') if '=' in t) if v in B[b0]['p'].get(k,[])}))
    # trees: birches on the quiet side, a cherry by the pool, a hammock between two trunks
    for x,z,h,cr,w,l in((-158,-66,8,3.2,'birch_wood','birch_leaves[persistent=true]'),(-162,-56,9,3.4,'birch_wood','birch_leaves[persistent=true]'),(-159,-45,8,3.,'birch_wood','birch_leaves[persistent=true]'),(-155,-73,9,3.6,'oak_wood','oak_leaves[persistent=true]'),(-133,-71,7,3.8,'cherry_wood','cherry_leaves[persistent=true]'),(-137,-28,7,3.2,'birch_wood','birch_leaves[persistent=true]')):
        if I.on(x,z): tree(x,I.h(x,z)+1,z,h,cr,w,l,seed=int(-x),trunk=.6)
    y=I.h(-126,-68)
    for a in(-129,-124): fill(a,I.h(a,-68)+1,-68,a,y+3,-68,'stripped_spruce_log[axis=y]'); put1(a,y+4,-68,ALU)
    for a in range(-128,-124): put1(a,y,-68,'grass_block')
    put1(-127,y+1,-68,'raft:hammock[facing=west,part=head]'); put1(-126,y+1,-68,'raft:hammock[facing=west,part=foot]'); put1(-125,y+1,-68,'raft:string_lights_warm[facing=east]') if 0 else None
    # beds along the house and the terrace, a kitchen garden behind the house
    FL=['white_tulip','allium','azure_bluet','lily_of_the_valley','cornflower','oxeye_daisy']
    for u in range(-12,13):
        q=F.p(u,0,18)
        if I.on(q[0],q[2]) and name(get(*q))=='minecraft:grass_block': S(u,1,18,'azalea_leaves[persistent=true]' if u%4 else 'flowering_azalea_leaves[persistent=true]')
    for u in range(-2,1):
        for w in range(-16,-7): S(u,0,w,'grass_block'); S(u,1,w,FL[int(rnd(u,1,w,5)*len(FL))] if (u+w)%5 else 'fern') if not get(*F.p(u,1,w)) and u<-1 else None
    far=lambda X,Z:(np.abs(X+144)>13)|(np.abs(Z+50)>17)
    scatter(I,[('short_grass',12),('fern',2),('white_tulip',1),('azure_bluet',1.5),('oxeye_daisy',1),('allium',.8)],.22,seed=4,where=far)
def build():
    I=island(); shell(); stairs(); hall(); utility(); lounge(); dining(); kitchen(); bedroom(); bath(); upper_hall(); gallery(); kids(); office(); roof_(); solar(); lift(); lights(); pool(); garden(I); return I
if __name__=='__main__':
    import time; t=time.time(); build(); print('built',round(time.time()-t,1),kit.UNKNOWN); print(len(HIT),HIT[:40]); import tech; tech.lay_wires(); connect((-172,120,-90,-104,200,-14)); np.savez_compressed('/dev/shm/villa.npz',v=kit.V,s=np.array(kit.S)); print('saved',round(time.time()-t,1))
