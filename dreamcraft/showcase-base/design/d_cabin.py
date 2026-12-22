"""Below deck and upstairs: the rooms of the airship, the galleon, the pagoda and the windmill (furniture, stairs and lifts, so that nobody has to fly to get in)"""
import math, random
from kit import *; from land import *; from arch import *; from props import *; from rooms import *
from house import Fr
RA='raft:'; D='dawnoftimebuilder:'; CF='cobblefurnies:'; T='stripped_dark_oak_log'
LAMP='additionallanterns:gold_lantern[hanging=true,on=true]'
class Room:
    """furnishes a room in the frame F; v0 = height of the free cell above the floor"""
    def __init__(s,F,v0,keep=()): s.F,s.v0,s.keep=F,v0,set(keep)     # keep = columns (x,z) that stay free (lifts)
    def put(s,u,v,w,q,be=None):
        """only into free cells"""
        if s.F.get(u,s.v0+v,w)==0 and s.F.p(u,0,w)[::2] not in s.keep: s.F.set(u,s.v0+v,w,q,be); return True
    def force(s,u,v,w,q,be=None): s.F.set(u,s.v0+v,w,q,be)
    def col(s,u,w,*L):
        """a stack of things from the floor up"""
        for v,q in enumerate(L):
            if q: s.put(u,v,w,q)
    def rug(s,u0,w0,u1,w1,c,edge=None):
        for u in range(min(u0,u1),max(u0,u1)+1):
            for w in range(min(w0,w1),max(w0,w1)+1): s.put(u,0,w,(edge if edge and (u in(u0,u1) or w in(w0,w1)) else c)+'_carpet')
    def lamp(s,u,v,w,q=LAMP):
        """hangs from the ceiling: chain up to the first block"""
        F=s.F; t=s.v0+v
        while F.get(u,t+1,w)==0 and t<s.v0+v+6: t+=1
        if F.get(u,s.v0+v,w)==0:
            s.F.set(u,s.v0+v,w,q)
            for k in range(s.v0+v+1,t+1): F.set(u,k,w,'iron_chain[axis=y]')
    def wall(s,w,u0,u1,v0,v1,q,door=()):
        """a cross wall through every free cell; door = (u,...) stays open for two blocks"""
        for u in range(u0,u1+1):
            for v in range(v0,v1+1):
                if u in door and v<v0+2: continue
                s.put(u,v,w,q)
    def note(s,u,v,w,d,t,sub='',c='#ffd76a',sc=.5):
        x,y,z=s.F.p(u,s.v0+v,w); f=dirs('{'+d+'}',s.F.f); o=D4[f]; text(x+.5+o[0]*.44 if o[0] else x+.5,y+.55,z+.5+o[1]*.44 if o[1] else z+.5,f,t,c,sc)
        if sub: text(x+.5+o[0]*.44 if o[0] else x+.5,y+.36,z+.5+o[1]*.44 if o[1] else z+.5,f,sub,'#ffffff',sc*.62)
def stairway(F,u0,u1,w,v,n,wood='spruce',rail='dark_oak_fence'):
    """an opening in the deck (floor block v) with n steps down towards the bow (falling w)"""
    for u in range(u0,u1+1):
        for k in range(n):
            for h in range(v-k,v+4): F.set(u,h,w-k,'air') if h>v-k else None
            F.set(u,v-k,w-k,f'{wood}_stairs[facing={{b}}]')
    for k in range(n+1):
        for u in(u0-1,u1+1):
            if k and F.get(u,v,w-k) and F.get(u,v+1,w-k)==0: F.set(u,v+1,w-k,rail)
    for u in range(u0-1,u1+2):
        if F.get(u,v,w-n) and F.get(u,v+1,w-n)==0: F.set(u,v+1,w-n,rail)
def airship():
    """engine room, captain's cabin, lounge, galley and hold of the airship"""
    F=Fr(-30,196,-148,'west'); R=Room(F,-3); P=Mix((RA+'teak_planks',3),('dark_oak_planks',2),seed=9); r=random.Random(5)
    stairway(F,-1,1,3,0,4)
    for w in range(-12,18):     # a floor of lighter boards with a dark border
        for u in range(-4,5):
            if F.get(u,-3,w)==0 and F.get(u,-4,w): F.set(u,-4,w,'dark_oak_planks' if F.get(u-1,-3,w) or F.get(u+1,-3,w) else 'chisel:large/spruce_planks' if 'chisel:large/spruce_planks' in B else 'spruce_planks')
    # cross walls: engine | cabin | (stairs) lounge | galley and hold
    for w in(12,4,-10): R.wall(w,-5,5,0,2,P,door=(0,)); [R.force(u,2,w,T+'[axis={a}]') for u in range(-4,5) if F.get(u,-1,w)]
    # engine room
    for u in(-2,-1,0,1,2): R.put(u,0,18,'blast_furnace[facing={f},lit=true]' if u in(-1,1) else 'waxed_copper_block'); R.put(u,1,18,'factory_blocks:gears' if u%2==0 else 'waxed_copper_bulb[lit=true,powered=false]'); R.put(u,2,18,'factory_blocks:large_pipes')
    for s in(-1,1):
        for w in(16,15): R.put(s*2 if w==16 else s*3,0,w,'factory_blocks:engineer'); R.put(s*3,1,w,'waxed_copper_grate'); R.put(s*4,2,w,'factory_blocks:small_pipes')
        R.put(s*3,0,14,RA+'control_panel[facing={%s}]'%('l' if s>0 else 'r')); R.put(s*3,1,14,'waxed_lightning_rod[facing=up]'); R.put(s*3,0,13,'barrel[facing=up]'); R.put(s*3,1,13,'coal_block' if s>0 else RA+'hurricane_lantern[hanging=false,lit=true]')
    R.lamp(0,2,15); R.note(0,1,12,'b','ENGINE ROOM','two copper screws, one very hot boiler','#ffb46b',.4)
    # captain's cabin
    for u,c in((-3,'red'),(-2,'red')): R.put(u,0,10,f'{c}_bed[facing={{b}},part=foot,occupied=false]'); R.put(u,0,11,f'{c}_bed[facing={{b}},part=head,occupied=false]')
    R.put(-1,0,11,CF+'dark_oak_nightstand[facing={f}]'); R.put(-1,1,11,'candle[candles=3,lit=true]'); R.col(-4,11,None,'potted_blue_orchid'); R.col(-4,10,None,D+'candlestick[facing=down,lit=true]')
    for u in(1,2,3): R.put(u,0,11,book('west',r)); R.put(u,1,11,book('west',r)); R.put(u,2,11,'chiseled_bookshelf[facing={f},slot_0_occupied=true,slot_1_occupied=true,slot_2_occupied=false,slot_3_occupied=true,slot_4_occupied=false,slot_5_occupied=true]')
    R.put(3,0,9,RA+'chart_table[facing={l}]'); R.put(3,0,8,'cartography_table'); R.put(2,0,9,CF+'red_chair[facing={r}]'); R.put(4,1,9,RA+'conch_shell[facing={l}]'); R.put(4,1,7,'potted_azure_bluet'); R.put(3,0,7,RA+'spyglass_stand[facing={r}]')
    R.put(-3,0,8,RA+'treasure_chest[facing={r},open=true]'); R.put(-3,0,7,RA+'gold_coin_pile[layers=5]'); R.put(-3,0,6,RA+'gold_coin_pile[layers=2]'); R.put(-4,1,7,RA+'rum_bottles[bottles=3,facing={r}]'); R.put(-3,0,5,'lectern[facing={r},has_book=false,powered=false]'); R.put(3,0,5,'mcwfurnitures:dark_oak_wardrobe[facing=%s]'%CCW[dirs('{l}','west')] if 0 else 'barrel[facing={l}]'); R.put(3,1,5,RA+'driftwood_lamp')
    R.rug(-1,10,1,5,'purple','yellow'); R.lamp(0,2,8); R.note(-2,1,4,'b',"CAPTAIN'S CABIN",'the maps show every island of the claim','#ffd76a',.4)
    # lounge under the stairs' end: sofas along the windows, a bar on the other side
    n='leather_brown'
    for k,w in enumerate((-2,-3,-4,-5)): deco_(*F.p(-3,-3,w),dirs('{r}','west'),('couch_right_' if k==0 else 'couch_left_' if k==3 else 'couch_middle_')+n)
    R.put(-1,0,-3,RA+'teak_table'); R.put(-1,0,-4,RA+'teak_table'); R.put(-1,1,-3,D+'cast_iron_teapot_decorated'); R.put(-1,1,-4,'cake[bites=2]')
    for w in(-2,-3,-4,-5): R.put(3,0,w,'storagedelight:dark_oak_cabinet_with_glass_doors[facing={l}]' if 'storagedelight:dark_oak_cabinet_with_glass_doors' in B else 'barrel[facing={l}]'); R.put(4,1,w,RA+'rum_bottles[bottles=%d,facing={l}]'%(1+w%3)) if w%2 else R.put(4,1,w,'potted_azalea_bush')
    for w in(-2,-4): R.put(3,1,w,RA+'rum_bottles[bottles=3,facing={l}]')
    for w in(-3,-5): R.put(1,0,w,RA+'bar_stool')
    R.put(-3,0,-7,RA+'aquarium'); R.put(-3,1,-7,RA+'coral_vase' if RA+'coral_vase' in B else 'potted_fern'); R.put(-3,0,-9,D+'big_flower_pot' if 0 else RA+'potted_monstera'); R.put(3,0,-7,CF+'purple_chair[facing={l}]'); R.put(3,0,-9,'decocraft:tall_book_stack_messy_1[facing={l},lifted=false]')
    for w in range(-2,-9,-1): R.put(0,0,w,'magenta_carpet' if w%2 else 'purple_carpet')
    R.lamp(0,2,-4); R.lamp(0,2,-8); R.note(2,1,-10,'b','SKY LOUNGE','next stop: wherever the wind blows','#ffd76a',.4)
    # galley and hold in the bow
    R.put(-2,0,-11,'farmersdelight:stove[facing={r},lit=true]'); R.put(-2,1,-11,'farmersdelight:skillet[facing={r},support=false]'); R.put(-2,0,-12,'smoker[facing={r},lit=false]'); R.put(2,0,-11,'cratedelight:apple_crate'); R.put(2,1,-11,'cookingforblockheads:fruit_basket' if 0 else 'cratedelight:bread_bag'); R.put(2,0,-12,'cratedelight:salmon_crate'); R.put(1,0,-13,'barrel[facing=up]'); R.put(-1,0,-13,'farmersdelight:rice_bag'); R.put(-1,1,-13,'cratedelight:sugar_bag'); R.put(0,0,-15,RA+'wooden_crate[facing={b}]'); R.put(0,0,-14,RA+'rope_coil'); R.lamp(0,2,-12)
def galleon():
    """captain's cabin in the stern, stairs to the stern deck, hold with crew quarters, galley and a treasure room"""
    F=Fr(-107,62,-131,'north'); K=Mix((RA+'teak_planks',4),('dark_oak_planks',2),seed=5); r=random.Random(9)
    # floor of the stern cabin at the height of the main deck, its front wall with a door, windows moved up to it
    for w in range(12,19):
        for u in range(-6,7):
            if F.get(u,4,w)==0: F.set(u,4,w,'spruce_planks')
    for u in range(-3,4):
        for v in(2,3): F.set(u,v,19,K)
        for v in(5,6): F.set(u,v,19,'yellow_stained_glass' if u%2==0 else T+'[axis=y]')
    for u in range(-5,6):
        for v in(5,6):
            if F.get(u,v,12)==0: F.set(u,v,12,'yellow_stained_glass' if abs(u)==2 else T+'[axis=y]' if abs(u) in(1,3) else K)
    for v,h in((5,'lower'),(6,'upper')): F.set(0,v,12,'dark_oak_door[facing={b},half=%s,hinge=left,open=false,powered=false]'%h)
    C=Room(F,5)
    for u in(-3,-2): C.put(u,0,17,'red_bed[facing={b},part=foot,occupied=false]'); C.put(u,0,18,'red_bed[facing={b},part=head,occupied=false]')
    C.put(-1,0,18,CF+'dark_oak_nightstand[facing={f}]'); C.put(-1,1,18,'candle[candles=3,lit=true]')
    for u in(1,2,3): C.put(u,0,18,'bookshelf'); C.put(u,1,18,RA+'conch_shell[facing={f}]' if u==1 else D+'candlestick[facing=down,lit=true]' if u==3 else RA+'rum_bottles[bottles=2,facing={f}]') if 0 else None
    C.put(4,0,16,RA+'chart_table[facing={l}]'); C.put(4,0,15,'cartography_table'); C.put(3,0,16,CF+'red_chair[facing={r}]'); C.put(4,0,14,RA+'spyglass_stand[facing={r}]'); C.put(4,0,13,'barrel[facing={l}]'); C.put(4,1,13,RA+'hurricane_lantern[hanging=false,lit=true]')
    C.put(-4,0,15,RA+'treasure_chest[facing={r},open=true]'); C.put(-4,0,14,RA+'gold_coin_pile[layers=6]'); C.put(-4,0,13,RA+'gold_coin_pile[layers=3]'); C.put(-3,0,14,RA+'gold_coin_pile[layers=2]'); C.put(-5,1,15,RA+'jolly_roger[facing={r}]'); C.put(5,1,15,RA+'wanted_poster[facing={l}]')
    C.rug(-1,17,1,13,'red','yellow'); C.lamp(0,1,15,RA+'ship_lantern[hanging=true]')
    # stairs from the main deck to the stern deck on both sides
    for s in(-4,4):
        for k in range(3):
            for v in range(5,9): F.set(s,v,9+k,'air') if v>=5+k else F.set(s,v,9+k,K)
            F.set(s,5+k,9+k,'spruce_stairs[facing={b}]')
        F.set(s,8,12,'air')
    for u in range(-3,4):
        if F.get(u,8,12)==0: F.set(u,8,12,'dark_oak_fence')
    # hatch between the masts
    for u,w in((2,-3),(-2,-3)): F.set(u,4,w,'air')
    stairway(F,-1,1,-1,3,6)
    H=Room(F,-2)
    for w in range(-12,19):
        for u in range(-5,6):
            if F.get(u,-2,w)==0 and F.get(u,-3,w): F.set(u,-3,w,'spruce_planks' if (u+w)%5 else RA+'teak_planks')
    # treasure room in the stern, behind bars
    for u in range(-6,7):
        for v in range(-2,4):
            if F.get(u,v,11)==0 and not(u==0 and v<0): F.set(u,v,11,'iron_bars[waterlogged=false]' if v<1 else K)
    for u,v,w,q in((-2,0,17,RA+'treasure_chest[facing={f},open=true]'),(0,0,17,'gold_block'),(0,1,17,RA+'treasure_chest[facing={f},open=true]'),(2,0,17,RA+'treasure_chest[facing={f},open=true]'),(-1,0,17,RA+'gold_coin_pile[layers=7]'),(1,0,17,RA+'gold_coin_pile[layers=6]'),(-3,0,15,RA+'gold_coin_pile[layers=5]'),(-3,0,14,'raw_gold_block'),(-3,1,14,RA+'gold_coin_pile[layers=2]'),(3,0,15,RA+'gold_coin_pile[layers=4]'),(3,0,14,'emerald_block'),(3,0,13,RA+'gold_coin_pile[layers=3]'),(-3,0,13,'decorated_pot[facing={r}]'),(2,0,16,RA+'gold_coin_pile[layers=2]'),(-2,0,16,RA+'gold_coin_pile[layers=3]')): H.put(u,v,w,q)
    H.lamp(0,3,15,RA+'ship_lantern[hanging=true]'); H.note(3,1,11,'f','TREASURE ROOM','sailed home from the Endless Sea',sc=.42)
    # crew quarters: hammocks along the hull, a long table in the middle
    for s in(-1,1):
        d='r' if s<0 else 'l'
        for w in(9,6,3): H.put(s*3,1,w,RA+'hammock[facing={b},part=head,occupied=false]'); H.put(s*3,1,w-1,RA+'hammock[facing={b},part=foot,occupied=false]'); H.put(s*3,0,w,'barrel[facing={%s}]'%d if w!=6 else RA+'wicker_basket[facing={%s},open=false]'%d)
        for w in(7,4): H.put(s*4,1,w,RA+'hurricane_lantern[hanging=false,lit=true]' if F.get(s*4,-2,w) else 'air')
    for w in(6,5,4,3): H.put(0,0,w,RA+'teak_table')
    for w,q in((6,RA+'rum_bottles[bottles=3,facing={f}]'),(5,'candle[candles=2,lit=true]'),(4,'cake[bites=3]'),(3,'farmersdelight:cutting_board[facing={f}]')): H.put(0,1,w,q)
    for w in(6,4): H.put(-1,0,w,RA+'bar_stool'); H.put(1,0,w-1,RA+'bar_stool')
    H.lamp(0,3,5,RA+'ship_lantern[hanging=true]'); H.lamp(0,3,2,RA+'ship_lantern[hanging=true]')
    # galley and powder store in the bow
    for u,v,w,q in((-3,0,-7,'farmersdelight:stove[facing={r},lit=true]'),(-3,1,-7,RA+'cooking_pot[contents=cooking,facing={r}]'),(-2,0,-8,'smoker[facing={r},lit=true]'),(-2,0,-9,'cratedelight:cod_crate'),(-2,1,-9,'cratedelight:potato_crate'),(2,0,-8,'barrel[facing=up]'),(2,1,-8,'barrel[facing=up]'),(3,0,-7,'cratedelight:salmon_crate'),(2,0,-9,'farmersdelight:rice_bag'),(2,1,-9,'cratedelight:sugar_bag'),(-1,0,-12,RA+'powder_keg'),(1,0,-12,RA+'powder_keg'),(2,0,-11,RA+'wooden_crate[facing={l}]'),(-2,0,-11,RA+'wooden_crate[facing={r}]'),(-2,1,-11,RA+'rope_coil'),(1,0,-13,RA+'powder_keg'),(-1,0,-13,'barrel[facing=up]')): H.put(u,v,w,q)
    H.lamp(0,3,-8,RA+'ship_lantern[hanging=true]'); H.lamp(0,2,-12,RA+'ship_lantern[hanging=true]')
def pagoda():
    """five floors: shrine, tea room, library, guest room, look-out; a red lift in the corner"""
    cx,cz=-235,-23; L=[(y,h) for y,h in((171,6),(180,5),(187,5),(194,4),(201,4))]     # floor blocks and half widths
    assert all(get(cx,y,cz) and get(cx,y+1,cz)==0 for y,h in L); r=random.Random(3); e=(cx-3,cz-3); elevator(*e,[q[0] for q in L],'red')
    def rm(k): return Room(Fr(cx,L[k][0],cz,'east'),1,[e])
    def tat(k,h):
        f=Fr(cx,L[k][0],cz,'east')
        for u in range(-h,h+1):
            for w in range(-h,h+1):
                p=f.p(u,0,w)
                if (p[0],p[2])!=e and name(get(*p)).startswith('dawnoftimebuilder:spruce_boards'): f.set(u,0,w,D+'small_tatami_floor[axis={%s}]'%('a' if ((u+h)//2+(w+h)//2)%2 else 'n'))
    # shrine
    S0=rm(0); w=3
    for u in(-1,0,1): S0.put(u,0,w,D+'red_painted_log[axis={a}]' if 0 else 'polished_blackstone_bricks')
    S0.put(0,1,w,'gold_block'); S0.put(0,2,w,'bell[attachment=floor,facing={f},powered=false]'); S0.put(-1,1,w,'candle[candles=4,lit=true]'); S0.put(1,1,w,'candle[candles=4,lit=true]')
    for u in(-2,2): S0.put(u,0,w,D+'ikebana_flower_pot[facing={f}]')
    for u in(-1,1):
        for ww in(0,-1): S0.put(u,0,ww,D+'white_cushion[facing={b}]')
    # tea room
    tat(1,4); R=rm(1); a=dirs('{a}','east')
    for w in(-2,2):
        for u in(1,-1) if w>0 else (1,):
            R.put(u,0,w,D+f'spruce_low_table[axis={"z" if a=="x" else "x"},lit=true]'); R.put(u,0,w-1,D+'white_cushion[facing={b}]'); R.put(u,0,w+1,D+'white_cushion[facing={f}]')
    R.put(3,0,0,D+'irori_fireplace[lit=true]'); R.put(3,0,3,D+'ikebana_flower_pot[facing={l}]'); R.put(-3,0,3,D+'paper_lamp'); R.put(3,0,-3,D+'paper_lamp'); R.put(-3,0,0,'barrel[facing=up]'); R.put(-3,1,0,D+'cast_iron_teapot_green'); R.put(-3,0,1,'barrel[facing=up]'); R.put(-3,1,1,D+'cast_iron_teacup_green')
    # library
    R=rm(2)
    for u,w,d in((4,4,'f'),(3,4,'f'),(4,3,'l'),(-4,4,'f'),(-3,4,'f'),(-4,3,'r'),(4,-4,'b'),(3,-4,'b'),(4,-3,'l')):
        for v in range(3): R.put(u,v,w,'chiseled_bookshelf[facing={%s},slot_0_occupied=true,slot_1_occupied=%s,slot_2_occupied=true,slot_3_occupied=false,slot_4_occupied=true,slot_5_occupied=true]'%(d,'true' if (u+w+v)%2 else 'false') if (u*3+w+v)%3 else 'bookshelf')
    R.put(0,0,1,D+'spruce_low_table[axis=z,lit=true]'); R.put(0,0,-1,D+'spruce_low_table[axis=z,lit=true]'); R.put(1,0,0,D+'spruce_legless_chair[facing={l}]'); R.put(-1,0,0,D+'spruce_legless_chair[facing={r}]') if 0 else None; R.put(-1,0,1,D+'spruce_legless_chair[facing={r}]'); R.put(1,0,-1,D+'spruce_legless_chair[facing={l}]'); R.put(1,0,1,D+'spruce_legless_chair[facing={l}]'); R.put(-2,0,-2,'lectern[facing={b},has_book=false,powered=false]') if 0 else None; R.put(0,0,4,D+'ikebana_flower_pot[facing={f}]')
    # guest room
    tat(3,3); R=rm(3)
    for u in(q for q in(-1,1,3) if R.F.p(q,0,3)[::2] not in R.keep): R.put(u,0,2,D+'light_gray_futon[facing={b},part=foot,occupied=false]'); R.put(u,0,3,D+'light_gray_futon[facing={b},part=head,occupied=false]')
    R.put(0,0,3,D+'paper_lamp'); R.put(2,0,3,D+'paper_lamp'); R.put(3,0,-3,CF+'dark_oak_nightstand[facing={b}]' if 0 else 'barrel[facing=up]'); R.put(3,1,-3,D+'sake_bottle'); R.put(3,0,-1,D+'ikebana_flower_pot[facing={l}]'); R.put(0,0,-1,D+'spruce_low_table[axis=z,lit=false]'); R.put(1,0,-1,D+'white_cushion[facing={l}]'); R.put(-1,0,-1,D+'white_cushion[facing={r}]')
    # look-out
    R=rm(4)
    for u,w,d in((0,-3,'f'),(3,0,'r'),(-3,0,'l'),(0,3,'b')): R.put(u,0,w,RA+'spyglass_stand[facing={%s}]'%d)
    R.put(3,0,3,D+'paper_lamp'); R.put(-3,0,3,D+'paper_lamp'); R.put(3,0,-3,D+'paper_lamp'); R.put(0,0,0,'polished_blackstone_bricks'); R.put(0,1,0,'bell[attachment=floor,facing={f},powered=false]')
def windmill():
    """mill room, grain store, the miller's room and the gears under the cap; a yellow lift"""
    x,z=-6,206; y=next(v for v in range(140,156) if get(x,v,z) and get(x,v+1,z)==0); F=Fr(x,y,z,'east'); fl=[y,y+8,y+16,y+24]; e=F.p(2,0,2); elevator(e[0],e[2],fl,'yellow'); lift=[(e[0],e[2])]
    r=random.Random(4)
    M=Room(F,1,lift)     # mill stones on a round bed, sacks around
    for a in(-1,0,1):
        for b in(-1,0,1):
            M.put(a,0,b,'smooth_stone_slab[type=bottom,waterlogged=false]' if a or b else 'smooth_stone'); M.put(a,1,b,'grindstone[face=floor,facing={f}]') if (a,b)==(0,0) else None
    for v in range(2,7): M.put(0,v,0,T+'[axis=y]')
    for u,w,q in((-4,1,'farmersdelight:rice_bag'),(-4,0,'cratedelight:sugar_bag'),(-4,-1,'cratedelight:wheat_seeds_bag'),(-3,3,'hay_block[axis=y]'),(-2,3,'hay_block[axis=x]'),(-3,2,'hay_block[axis=z]'),(4,0,'barrel[facing={l}]'),(4,-1,'barrel[facing=up]'),(3,3,'composter[level=5]'),(0,4,'cratedelight:bread_bag'),(-1,4,'cratedelight:cookie_bag'),(3,-3,'farmersdelight:wooden_basket[facing=up]' if 'farmersdelight:wooden_basket' in B else 'barrel[facing=up]')): M.put(u,0,w,q)
    M.put(-4,1,0,'cratedelight:wheat_seeds_bag'); M.put(-3,1,3,'hay_block[axis=x]'); M.put(4,1,0,'cratedelight:bread_bag'); M.lamp(-2,4,-2); M.lamp(2,4,-2) if 0 else None
    G1=Room(F,9,lift)    # grain store
    for u in range(-4,5):
        for w in range(-4,5):
            d=max(abs(u),abs(w)); q=abs(u)+abs(w)
            if (d>=3 or q>=5) and w>-3 and not(u>0 and w>0):
                for v in range(1+(r.random()<.6)+(r.random()<.25)): G1.put(u,v,w,r.choice(('hay_block[axis=y]','farmersdelight:rice_bag','cratedelight:wheat_seeds_bag','cratedelight:pumpkin_seeds_bag','barrel[facing=up]','hay_block[axis=x]','rusticdelight:coffee_beans_bag','cratedelight:beetroot_seeds_bag')))
    for v in range(0,7): G1.put(0,v,0,T+'[axis=y]')
    G1.lamp(-2,4,-2); G1.lamp(2,4,-2)
    G2=Room(F,17,lift)   # the miller lives here
    for v in range(0,7): G2.put(0,v,0,T+'[axis=y]')
    for u,v,w,q in((-3,0,1,'orange_bed[facing={b},part=foot,occupied=false]'),(-3,0,2,'orange_bed[facing={b},part=head,occupied=false]'),(-2,0,3,CF+'spruce_nightstand[facing={f}]'),(-2,1,3,'candle[candles=3,lit=true]'),(-3,0,-1,'bookshelf'),(-3,1,-1,'potted_poppy'),(-3,0,-2,'bookshelf'),(-3,1,-2,'bookshelf'),(0,0,3,CF+'spruce_table'),(1,0,3,CF+'spruce_table'),(0,1,3,'cake[bites=1]'),(0,0,2,CF+'orange_chair[facing={b}]'),(3,0,-1,'farmersdelight:stove[facing={l},lit=true]'),(3,1,-1,'farmersdelight:skillet[facing={l},support=false]'),(3,0,0,'barrel[facing={l}]'),(2,0,-3,'loom[facing={b}]'),(-1,0,-3,'barrel[facing=up]'),(-1,1,-3,'potted_azure_bluet')): G2.put(u,v,w,q)
    G2.rug(-1,1,1,-2,'orange','yellow'); G2.lamp(-1,4,-1) if 0 else None
    G3=Room(F,25,lift)   # under the cap: the big wheel on the shaft
    for a in range(-3,4):
        for b in range(-3,4):
            q=math.hypot(a,b)
            if 2.4<=q<=3.3: G3.put(a,2+b if 0 else 1,b,'dark_oak_trapdoor[facing=north,half=top,open=false,powered=false]') if 0 else None
    for a in range(-2,3):
        for v in range(0,4):
            q=math.hypot(a,v-0)
            if 1.6<=q<=2.6: G3.put(a,v,1,'dark_oak_planks' if (a+v)%2 else T+'[axis=y]')
    G3.put(0,0,2,T+'[axis={n}]'); G3.put(0,0,1,T+'[axis={n}]'); G3.put(-2,0,-1,'barrel[facing=up]'); G3.put(-2,1,-1,RA+'hurricane_lantern[hanging=false,lit=true]')
def build(load=True):
    airship(); galleon(); pagoda(); windmill()
