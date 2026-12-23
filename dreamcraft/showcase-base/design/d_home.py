"""Furniture for rooms that were still empty: the tavern on the Harvest Isle, the seven houses of the Winter Market, the storeys of the Crooked Tower,
three rooms of the Citadel, three places at Coral Cove and the tree houses of the Wild Island.
Only air is filled (H.s, H.d); what has to go on purpose (carpets, two lamps in the way of new walls, leaves of a tree) goes through H.x. Nothing touches chests, barrels or beds."""
import random, collections
import kit, rooms
from kit import *; from rooms import *
from house import Fr
from d_village import MF
DC='decocraft:'; HO='mcwholidays:'; T_='dawnoftimebuilder:'; CF='cobblefurnies:'; FD='farmersdelight:'; MV='magic_vibe_decorations:'; BY='beautify:'; ML='mcwlights:'; RA='raft:'; SD='storagedelight:'; TC='tamacraft:'; CR='cratedelight:'
HIT=[]; GONE=collections.Counter()
class Home:
    """a house seen from its door: u to the right, v up (1 = on the ground floor), w into the house; sides f b l r"""
    def __init__(s,x,y,z,f,label): s.F=Fr(x,y,z,f); s.f=f; s.n=label
    def dir(s,d): return dirs('{'+d+'}',s.f)
    def s(s,u,v,w,q,be=None):
        i=s.F.get(u,v,w)
        if i: HIT.append((s.n,(u,v,w),name(i),str(q)[:60])); return
        b=q.split('[')[0]; b=b if ':' in b else 'minecraft:'+b
        if b not in B: HIT.append((s.n,(u,v,w),'NO SUCH BLOCK',b)); return
        s.F.set(u,v,w,q,be)
    def x(s,u,v,w,q='air',only=()):
        i=s.F.get(u,v,w)
        if i:
            if only and not any(o in name(i) for o in only): HIT.append((s.n,(u,v,w),'kept '+name(i),str(q)[:60])); return
            GONE[name(i)]+=1
        s.F.set(u,v,w,q)
    def row(s,u,v,w,L,du=1,dw=0):
        for k,q in enumerate(L):
            if q: s.s(u+k*du,v,w+k*dw,q)
    def box(s,u0,v0,w0,u1,v1,w1,q):
        for u in range(min(u0,u1),max(u0,u1)+1):
            for v in range(min(v0,v1),max(v0,v1)+1):
                for w in range(min(w0,w1),max(w0,w1)+1): s.s(u,v,w,q)
    def d(s,u,v,w,d,n):
        """DecoCraft piece with its front to the side d; every cell it fills has to be free"""
        import deco
        X=s.F.p(u,v,w); f=s.dir(d); b=n.split('[')[0]
        if DC+b not in B or b not in deco.defs(): HIT.append((s.n,(u,v,w),'NO SUCH BLOCK',DC+b)); return
        bad=[name(get(X[0]+a,X[1]+c,X[2]+e)) for a,c,e in [(0,0,0)]+deco.cells(b,f) if get(X[0]+a,X[1]+c,X[2]+e)]
        if bad: HIT.append((s.n,(u,v,w),bad[0],DC+b)); return
        deco_(*X,f,n)
    def hang(s,u,v,w,wall,n):
        """flat holiday decoration on the wall at the side wall of the cell (Macaw's Holidays turns these pieces a quarter)"""
        s.s(u,v,w,HO+n+'[facing=%s]'%CW[s.dir(wall)])
    def mf(s,u,v,w,wood,kind,front,**k):
        if 'desk' in kind: s.s(u,v,w,f"mcwfurnitures:{wood}_{kind}[facing={'north' if s.dir(front) in('north','south') else 'east'},connection={k.get('connection','single')}]")
        else: s.s(u,v,w,MF(wood,kind,s.dir(front),**k))
    def tall(s,u,v,w,wood,kind,front,n=2,**k):
        for i in range(n): s.mf(u,v+i,w,wood,kind,front,connection='base' if n==1 else 'bottom' if i==0 else 'top' if i==n-1 else 'middle',**k)
    def lamp(s,u,v,w,q='lantern[hanging=true]',ceil=None):
        """hanging lamp; chain up to the ceiling when there is room between"""
        s.s(u,v,w,q)
        for k in range(1,6):
            if s.F.get(u,v+k,w) or (ceil and v+k>=ceil): break
            s.s(u,v+k,w,'iron_chain[axis=y]')
    def door(s,u,v,w,wood,side,hinge='left'):
        for k,h in((0,'lower'),(1,'upper')): s.F.set(u,v+k,w,f'{wood}_door[facing={s.dir(side)},half={h},hinge={hinge},open=false,powered=false]')
    def text(s,u,v,w,side,t,color='#ffe9b0',scale=.6,off=.44,**k):
        """caption on the wall behind the cell, readable from the side it faces"""
        X=s.F.p(u,0,w); f=s.dir(side); o=D4[f]; rooms.text(X[0]+.5-o[0]*off,s.F.y+v,X[2]+.5-o[1]*off,f,t,color,scale,**k)
    def frame(s,u,v,w,side,item,**k):
        if s.F.get(u,v,w): HIT.append((s.n,(u,v,w),name(s.F.get(u,v,w)),'frame '+item)); return
        rooms.frame(*s.F.p(u,v,w),s.dir(side),item if ':' in item else 'minecraft:'+item,**k)
    def shelf(s,u,v,w,side,wood,L):
        """the game's own shelf with three things on it"""
        s.s(u,v,w,f'{wood}_shelf[facing={s.dir(side)},powered=false,side_chain=unconnected,waterlogged=false]','{Items:[%s]}'%','.join('{Slot:%db,id:"%s",count:1}'%(k,i if ':' in i else 'minecraft:'+i) for k,i in enumerate(L) if i))
    def rug(s,u0,v,w0,u1,w1,c,edge=None):
        for u in range(u0,u1+1):
            for w in range(w0,w1+1):
                q=edge if edge and (u in(u0,u1) or w in(w0,w1)) else c; i=s.F.get(u,v,w)
                if i and name(i).endswith('_carpet'): s.x(u,v,w,q)
                elif not i: s.s(u,v,w,q)
def spr(k): return 'spruce_stairs[facing={%s},half=bottom,shape=straight]'%k
def goods(L): return '{Items:[%s]}'%','.join('{Slot:%db,id:"%s",count:%d}'%(k,i if ':' in i else 'minecraft:'+i,c) for k,(i,c) in enumerate(L))
# ------------------------------------------------------------------------------------------------ the tavern
def tavern():
    H=Home(34,146,157,'south','tavern'); s,d=H.s,H.d; BR=Mix(('bricks',4),('stone_bricks',1),seed=77)
    # hearth in the north-east corner: chimney breast, two pillars, a mantelpiece with candles
    for u in(3,4,5):
        for v in(1,2,3,4): H.x(u,v,9,pick(BR,*H.F.p(u,v,9)))
    for u in(3,6):
        for v in(1,2): s(u,v,8,'stone_bricks')
    s(4,1,8,T_+'fireplace[axis={a},lit=true,horizontal_connection=right]'); s(5,1,8,T_+'fireplace[axis={a},lit=true,horizontal_connection=left]')
    for u in(3,4,5,6): s(u,3,8,'spruce_slab[type=bottom]')
    # the kitchen behind the bar
    s(-4,1,9,'barrel[facing={f},open=false]',goods([('potato',48),('carrot',48),('beetroot',32),('apple',32)])); s(-4,2,9,'barrel[facing={f},open=false]',goods([('bread',32),('farmersdelight:apple_cider',8),('farmersdelight:beef_stew',8),('pumpkin_pie',16),('cookie',32)])); s(-4,3,9,HO+'pair_of_pumpkins[facing=%s]'%H.dir('f'))
    s(-3,1,9,FD+'stove[facing={f},lit=true]'); s(-3,2,9,FD+'cooking_pot[facing={f},support=none]'); s(-2,1,9,FD+'stove[facing={f},lit=true]'); s(-2,2,9,FD+'skillet[facing={f},support=false]')
    H.mf(-1,1,9,'spruce','drawer_counter','f'); s(-1,2,9,FD+'cutting_board[facing={f}]'); H.mf(0,1,9,'spruce','kitchen_sink','f'); d(1,1,9,'f','wine_cabinet_1_spruce'); H.mf(2,1,9,'spruce','cupboard_counter','f'); s(2,2,9,'potted_red_tulip'); s(1,2,9,FD+'apple_pie[bites=0,facing={f}]')
    H.shelf(-1,3,9,'f','spruce',('honey_bottle','bowl','potion')); H.shelf(0,3,9,'f','spruce',('farmersdelight:apple_cider','farmersdelight:melon_juice','farmersdelight:hot_cocoa')); s(-3,4,9,MV+'hanging_herbal_bundles[facing={f}]'); s(-2,4,9,MV+'hanging_herbal_bundle[facing={f}]')
    # the bar with stools; the way behind it is on the left
    for u in range(-3,3): H.mf(u,1,7,'dark_oak','counter','f')
    s(-3,2,7,FD+'honey_glazed_ham_block[facing={f},servings=4]'); s(-1,2,7,RA+'rum_bottles[bottles=3,facing={f}]'); s(1,2,7,'cake[bites=2]'); s(2,2,7,BY+'lamp_candelabra_red[facing={f},hanging=false,on=true]')
    for u in(-3,-1,1): d(u,1,6,'b','stool_1_spruce')
    for u in(-2,1): s(u,4,7,ML+'tavern_lantern[hanging=true]')
    # by the fire
    d(6,1,6,'l','armchair_leather_brown'); d(3,1,6,'r','rocking_chair_spruce'); H.rug(4,1,6,5,7,T_+'persian_carpet_red'); s(6,1,7,HO+'pile_of_oak_wood[facing=%s]'%H.dir('l'))
    s(3,4,8,BY+'lamp_candelabra_orange[facing={f},hanging=false,on=true]'); s(6,4,8,CF+'potted_pothos[facing={f}]'); H.frame(4,4,8,'f','clock')
    # two tables with benches in the corners at the windows
    for m,a in((-1,'l'),(1,'r')):
        o='r' if a=='l' else 'l'
        for u in(4,5):
            for w in(2,3): s(m*u if m>0 else -u,1,w,CF+'spruce_table')
        for w in(2,3): s(6*m,1,w,spr(a)); s(3*m,1,w,CF+'spruce_chair[facing=%s]'%H.dir(a))
        for u in(4,5): s(u*m,1,1,spr('f')); s(u*m,1,4,CF+'spruce_chair[facing=%s]'%H.dir('f'))
        s(6*m,1,1,'spruce_planks'); s(6*m,2,1,'potted_flowering_azalea_bush')
    s(-5,2,3,FD+'roast_chicken_block[facing={r},servings=4]'); s(-4,2,2,BY+'lamp_candelabra_white[facing={r},hanging=false,on=true]'); d(-4,2,3,'r','table_setting_single'); d(-5,2,2,'l','table_setting_single')
    s(5,2,3,FD+'shepherds_pie_block[facing={l},servings=4]'); s(4,2,2,FD+'stuffed_pumpkin_block[facing={l},servings=4]'); d(4,2,3,'l','table_setting_single'); s(5,2,2,BY+'lamp_candelabra_white[facing={r},hanging=false,on=true]')
    # stores under the stairs, notice board, coats, a runner from the door to the bar
    s(-6,1,8,'barrel[facing={r},open=false]'); s(-6,1,7,'barrel[facing={r},open=false]'); s(-6,2,7,'barrel[facing={r},open=false]'); s(-6,1,6,CR+'apple_crate'); s(-6,2,6,CR+'potato_crate' if CR+'potato_crate' in B else FD+'potato_crate'); s(-6,3,6,FD+'carrot_crate'); s(-6,1,5,FD+'cabbage_crate' if FD+'cabbage_crate' in B else FD+'onion_crate'); s(-6,2,5,HO+'lit_friendly_pumpkin[facing=%s]'%H.dir('r'))
    d(-2,2,1,'b','cork_board'); d(2,1,1,'b','coat_stand_spruce'); H.rug(0,1,1,0,5,'orange_carpet')
    H.frame(6,2,5,'l','golden_hoe'); H.frame(6,3,5,'l','farmersdelight:golden_knife'); H.frame(6,2,4,'l','pumpkin_pie'); H.frame(6,3,4,'l','goat_horn')
    # ---- upstairs: a corridor, two rooms, a bunk room, a bath, a corner for readers
    WL=T_+'white_wattle_and_daub'; PO='stripped_oak_log[axis=y]'
    for q in((6,10,6),(4,10,3)): H.x(*q,'air',only=('tavern_lantern',))
    for q in((5,6,10),(6,6,10),(7,6,10)): H.x(*q,'air',only=('leaves',))
    def wall(u0,w0,u1,w1,posts=(),doors=()):
        for u in range(u0,u1+1):
            for w in range(w0,w1+1):
                for v in range(6,11):
                    if (u,w) in doors and v in(6,7): continue
                    s(u,v,w,PO if (u,w) in posts else WL)
    wall(-4,6,7,6,((-4,6),(1,6),(-3,6),(-1,6),(4,6),(6,6)),((-2,6),(5,6))); wall(-4,7,-4,10); wall(1,7,1,10)
    wall(-4,3,7,3,((-4,3),(4,3),(-1,3),(1,3),(6,3)),((0,3),(5,3))); wall(-4,0,-4,2); wall(4,0,4,2)
    H.door(-2,6,6,'spruce','b'); H.door(5,6,6,'spruce','b'); H.door(0,6,3,'spruce','f'); H.door(5,6,3,'spruce','f')
    for u,w,side,t in((-2,5,'f','1'),(5,5,'f','2'),(0,4,'b','3'),(5,4,'b','bath')): H.text(u,8.15,w,side,t,'#ffd76a',.7)
    for w in(6,7,8): s(-5,6,w,'spruce_fence')
    # room 1
    d(0,6,10,'f','single_bed_spruce_green'); s(-1,6,10,CF+'spruce_nightstand[facing={f},open=false,has_concrete=false,concrete_color=white]'); d(-1,7,10,'f','table_lamp_white_on'); H.tall(-3,6,10,'spruce','wardrobe','f',hinge='left'); d(-3,6,8,'r','modular_desk_drawers_spruce'); s(-3,7,8,BY+'bookstack[bookstack_model=2,facing={r}]'); d(-2,6,8,'l','chair_1_spruce')
    H.rug(-2,6,9,-1,9,'green_carpet'); H.lamp(-1,9,8); s(0,6,7,'travelersbackpack:standard[facing={f}]'); s(-3,6,7,'potted_fern')
    # room 2, the good one
    d(3,6,10,'f','double_bed_spruce_red'); s(2,6,10,CF+'spruce_nightstand[facing={f},open=false,has_concrete=false,concrete_color=white]'); s(5,6,10,CF+'spruce_nightstand[facing={f},open=false,has_concrete=false,concrete_color=white]'); d(5,7,10,'f','table_lamp_white_on'); s(2,7,10,'potted_red_tulip')
    s(6,6,8,T_+'stone_bricks_fireplace[lit=true,facing={f},horizontal_connection=none,vertical_connection=none]'); s(6,7,8,BY+'lamp_candelabra_red[facing={f},hanging=false,on=true]'); d(7,6,10,'f','closet_6_spruce'); s(6,6,10,'chest[facing={f},type=single]',goods([('white_wool',4),('leather_boots',1),('golden_apple',1)])); d(7,6,7,'l','armchair_red'); H.rug(2,6,7,4,7,'red_carpet'); H.rug(2,6,8,2,9,'red_carpet'); H.rug(5,6,8,5,9,'red_carpet'); H.lamp(4,9,7)
    # room 3: bunks for travellers
    for u in(-3,3): d(u,6,0,'b','bunk_bed_spruce_blue')
    s(-1,6,0,'travelersbackpack:fox[facing={b}]'); s(0,6,0,'chest[facing={b},type=single]',goods([('map',1),('compass',1),('bread',12),('torch',32)])); s(1,6,0,'travelersbackpack:wolf[facing={b}]'); H.mf(-2,6,0,'spruce','drawer','b'); H.mf(2,6,0,'spruce','drawer','b'); s(-2,7,0,'candle[candles=2,lit=true]'); s(2,7,0,BY+'bookstack[bookstack_model=4,facing={b}]'); H.rug(-1,6,1,1,2,'blue_carpet'); H.lamp(1,9,1)
    # the bath
    d(7,6,0,'b','bathtub_clawfoot_gold_bubbles'); d(5,6,1,'r','wall_sink_white'); d(7,6,2,'l','toilet_white'); s(5,6,0,'potted_bamboo'); s(6,6,1,'white_carpet'); H.lamp(6,9,1)
    # landing: books and a chair in the south-west corner
    for w in(0,3):
        for v in(6,7,8): s(-7,v,w,'bookshelf')
    for v in(6,7): s(-5,v,0,'bookshelf')
    s(-5,8,0,MV+'large_book_pile[facing={b}]'); d(-7,6,1,'r','armchair_leather_brown'); d(-6,6,0,'b','table_lamp_tall_white_on'); H.rug(-6,6,1,-5,2,'brown_carpet'); s(-7,6,2,'potted_fern')
    H.rug(-5,6,4,6,5,'red_carpet'); s(7,6,4,'potted_flowering_azalea_bush')
    for u,w,side in((0,5,'f'),(3,5,'f'),(-3,4,'b'),(3,4,'b')): s(u,8,w,ML+'tavern_wall_lantern[facing={%s}]'%side)
    # the name over the porch
    X=H.F.p(0,0,-4); rooms.text(X[0]+.5,H.F.y+4.12,X[2]+1.06,'south','The Golden Pumpkin','#ffb347',.95)
# ------------------------------------------------------------------------------------------------ the Winter Market
LEFT={'f':(-1,0),'r':(0,-1),'l':(0,1),'b':(1,0)}     # the left half of a piece two wide that looks to this side
def tree(H,u,v,w,c='colorful_decorated_',small=False):
    for i,k in enumerate(('base','top') if small else ('base','bottom','middle','top')): H.s(u,v+i,w,HO+f'{c}christmas_tree_{k}[facing={{f}}]')
def fire2(H,u,v,w,side):
    """stone fireplace two wide and two high; u,w = its left half"""
    f=H.dir(side); a=LEFT[side]
    for (U,W),h in(((u,w),'left'),((u-a[0],w-a[1]),'right')):
        for k,q in((0,'above'),(1,'under')): H.s(U,v+k,W,T_+f'stone_bricks_fireplace[lit=true,facing={f},horizontal_connection={h},vertical_connection={q}]')
def fire1(H,u,v,w,side,lit=True): H.s(u,v,w,T_+f'stone_bricks_fireplace[lit={str(lit).lower()},facing={H.dir(side)},horizontal_connection=none,vertical_connection=none]')
def chair(H,u,v,w,look,wood='spruce'): H.s(u,v,w,CF+f'{wood}_chair[facing={H.dir(look)}]')
def garland(H,v,w,side,u0,u1,n='garland_colorful_lights'):
    for u in range(u0,u1+1):
        if not H.F.get(u,v,w): H.s(u,v,w,HO+f'{n}[facing={H.dir(side)},shape=straight]')
def nightlamp(H,u,v,w,n='table_lamp_white_on'): H.d(u,v,w,'f',n)
def sofa(H,u,v,w,look,n=2,c='red'):
    """n seats in a row; the first is at the left hand of whoever sits there"""
    dx,dz={'f':(-1,0),'r':(0,-1),'l':(0,1),'b':(1,0)}[look]
    for k in range(n): H.s(u+dx*k,v,w+dz*k,CF+f"{c}_sofa[facing={H.dir(look)},type={'single' if n==1 else 'left' if k==0 else 'right' if k==n-1 else 'middle'}]")
def candles(H,u,v,w,c,n=4): H.s(u,v,w,f'{c}_candle[candles={n},lit=true]')
def rail_(H,hw,d,v):
    """banister beside the stair well, something on the narrow ledge behind it"""
    for w in range(d-5,d-2): H.s(-hw+2,v,w,'spruce_fence')
def person_(H,u,v,w,side,chest=None,head=None,legs=None,feet=None,main=None,off=None,pat=None,small=False):
    """armour stand in dyed leather: jumpers, coats, caps"""
    X=H.F.p(u,0,w); yaw={'south':0,'west':90,'north':180,'east':-90}[H.dir(side)]; L=[]
    for sl,i,c in(('head','leather_helmet',head),('chest','leather_chestplate',chest),('legs','leather_leggings',legs),('feet','leather_boots',feet)):
        if c is None: continue
        t=',"minecraft:trim":{material:"minecraft:quartz",pattern:"minecraft:%s"}'%pat if pat and sl=='chest' else ''
        L.append(f'{sl}:{{id:"minecraft:{i}",count:1,components:{{"minecraft:dyed_color":{c}{t}}}}}' if isinstance(c,int) else f'{sl}:{{id:"{c}",count:1}}')
    for sl,i in(('mainhand',main),('offhand',off)):
        if i: L.append(f'{sl}:{{id:"{i}",count:1}}')
    ent('minecraft:armor_stand',X[0]+.5,H.F.y+v,X[2]+.5,'{Tags:["dcbase"],ShowArms:1b,NoBasePlate:1b,Invulnerable:1b,NoGravity:1b,Rotation:[%df,0f],equipment:{%s}%s}'%(yaw,','.join(L),',Small:1b' if small else ''))
def sign_(H,t,c='#ffd76a',v=4.4,w=0,off=1.62,scale=.9):
    X=H.F.p(0,0,w); o=D4[H.f]; rooms.text(X[0]+.5+o[0]*off,H.F.y+v,X[2]+.5+o[1]*off,H.f,t,c,scale,True)
def rack(H,u,v,w,side,L,wood='spruce'):
    """shelves of the game one above the other"""
    for k,i in enumerate(L): H.shelf(u,v+k,w,side,wood,i)
def bedroom(H,hw,d,rug,lamp='table_lamp_white_on',ward=4,edge=None):
    """what every bedroom upstairs has: rug, lamp, wardrobe, drawers with something on it"""
    H.rug(hw-4,6,d-5,hw-2,d-3,rug,edge); nightlamp(H,hw-2,7,d-2,lamp)
    H.tall(hw,6,ward,'spruce','wardrobe','l',hinge='left')
def bakery():
    H=Home(56,176,-166,'north','bakery'); s,d=H.s,H.d; hw,D=5,9
    H.x(-3,1,7,'air',only=('crafting_table',))
    for u in(-1,0,1):
        for w in(4,5,6): H.x(u,1,w,'air',only=('red_carpet',))
    for u in range(-2,5): H.mf(u,1,4,'cherry','cupboard_counter' if u%2 else 'drawer_counter','b')
    s(-2,2,4,FD+'sweet_berry_cheesecake[facing={f},bites=0]'); s(-1,2,4,MV+'pumpkin_cupcakes[stage=0,facing={f}]'); s(0,2,4,MV+'basket[stage=4,facing={f}]'); s(1,2,4,'cake[bites=0]'); s(2,2,4,FD+'chocolate_pie[facing={f},bites=1]'); s(3,2,4,MV+'pumpkin_muffins[stage=0,facing={f}]'); s(4,2,4,BY+'lamp_candelabra_red[facing={f},hanging=false,on=true]')
    s(0,1,7,FD+'stove[facing={f},lit=true]'); s(0,2,7,FD+'cooking_pot[facing={f},support=none]'); s(3,2,7,CR+'cookie_bag'); s(4,1,7,FD+'rice_bag'); s(4,2,7,CR+'sugar_bag'); s(4,1,6,CR+'cocoabeans_bag'); s(1,2,7,FD+'apple_pie[facing={f},bites=0]'); s(2,2,7,'ubesdelight:ube_cake' if 'ubesdelight:ube_cake' in B else 'cake')
    H.shelf(-2,3,7,'f','cherry',('bread','bread','bread')); H.shelf(-1,3,7,'f','cherry',('cookie','pumpkin_pie','cookie')); H.shelf(0,3,7,'f','cherry',('sugar','wheat','egg'))
    for w,v,i in((5,2,'ubesdelight:cookie_ginger'),(5,3,'ubesdelight:cookie_ginger'),(4,3,'cookie')): H.frame(4,v,w,'l',i)
    s(-4,1,2,CF+'spruce_table'); s(-4,2,2,MV+'cocoa[stage=3,facing={r}]'); chair(H,-4,1,1,'b'); chair(H,-4,1,3,'f'); chair(H,-3,1,2,'l'); s(-3,1,1,'potted_poinsettia' if 'minecraft:potted_poinsettia' in B else 'potted_red_tulip')
    tree(H,4,1,1,small=True); s(3,1,1,HO+'couple_red_presents[facing={f}]'); s(2,1,1,HO+'big_green_present[facing={f}]')
    s(-4,1,6,HO+'pile_of_spruce_wood[facing={r}]'); s(-4,1,5,FD+'rice_bag'); s(-4,2,5,CR+'sugar_bag'); s(-4,1,4,CR+'wheat_seeds_bag'); s(-4,2,4,CR+'egg_crate'); s(-4,3,4,CR+'bread_bag')
    garland(H,4,1,'f',-4,4); garland(H,4,7,'b',-3,4); H.hang(1,3,1,'f','red_garland_wall_deco_1'); H.hang(-1,3,1,'f','red_garland_wall_deco_1')
    # upstairs: the bakers and their two children
    rail_(H,hw,D,6); bedroom(H,hw,D,'white_carpet',edge='red_carpet'); H.mf(5,6,5,'spruce','large_drawer','l'); s(5,7,5,'candle[candles=3,lit=true]')
    d(1,6,8,'f','bunk_bed_spruce_red'); s(2,6,8,CF+'spruce_nightstand[facing={f},open=false,has_concrete=false,concrete_color=white]'); s(2,7,8,MV+'cat_plushie_red[facing={f}]'); s(0,6,8,TC+'toy_box[facing={f},open=true]')
    H.mf(-2,6,0,'spruce','covered_desk','b'); chair(H,-2,6,1,'f'); s(-1,6,0,'bookshelf'); s(-1,7,0,MV+'small_book_pile[facing={b}]'); s(1,6,0,'bookshelf'); s(1,7,0,HO+'blue_present[facing={b}]'); d(3,6,0,'b','armchair_red'); tree(H,5,6,0,'red_decorated_',small=True)
    s(-5,6,8,'potted_spruce_sapling'); s(-5,6,5,'potted_red_tulip'); s(-5,6,0,'potted_fern'); garland(H,9,0,'f',-5,5,'garland_red_lights'); garland(H,9,8,'b',-3,5,'garland_red_lights')
    for u in(-2,3): H.hang(u,8,8,'b','red_stocking')
    sign_(H,'The Gingerbread House','#ffb3c7')
WOOL=('red','orange','yellow','green','cyan','light_blue','purple','magenta','pink')
def knits():
    H=Home(48,176,-185,'east','knits'); s,d=H.s,H.d; hw,D=4,11
    H.x(-2,1,9,'air',only=('crafting_table',));
    L=iter(WOOL+('white',)); [s(-3,v,w,next(L)+'_wool') for w,n in((8,1),(7,2),(6,3),(5,4)) for v in range(1,n+1)]
    fire1(H,2,1,5,'l'); s(2,2,5,'candle[candles=3,lit=true]'); s(3,1,6,MV+'basket[stage=0,facing={l}]'); d(2,1,7,'f','rocking_chair_spruce'); s(3,1,7,'white_wool'); s(3,2,7,MV+'cat_plushie_calico[facing={l}]'); s(3,1,8,'pink_wool')
    for w in(2,3): s(-3,1,w,'loom[facing={r}]')
    s(-2,1,2,CF+'red_stool' if CF+'red_stool' in B else 'red_carpet'); s(-3,2,3,'red_carpet'); s(-3,2,2,'white_carpet')
    s(-3,3,4,'red_wall_banner[facing={r}]','{patterns:[{pattern:"minecraft:triangles_bottom",color:"white"},{pattern:"minecraft:triangles_top",color:"white"},{pattern:"minecraft:rhombus",color:"white"},{pattern:"minecraft:flower",color:"red"}]}')
    s(3,3,4,'green_wall_banner[facing={l}]','{patterns:[{pattern:"minecraft:stripe_middle",color:"white"},{pattern:"minecraft:curly_border",color:"white"},{pattern:"minecraft:flower",color:"red"}]}')
    H.mf(3,1,4,'spruce','drawer_counter','l'); s(3,2,2,'red_wool'); s(3,2,3,'white_wool'); s(3,3,3,'green_wool')
    person_(H,2,1,1,'f',chest=0xB02E26,head=0xF9FFFE,pat='wayfinder'); person_(H,-2,1,1,'f',chest=0x5E7C16,head=0xB02E26,pat='sentry'); s(3,1,1,'light_blue_wool'); s(3,2,1,'yellow_carpet'); s(-3,1,1,'magenta_wool'); s(-3,2,1,'white_carpet')
    s(1,1,9,'chest[facing={f},type=single]',goods([('white_wool',32),('string',48),('red_dye',16),('green_dye',16),('white_dye',16)])); H.shelf(-1,3,9,'f','spruce',('string','shears','string')); H.shelf(0,3,9,'f','spruce',('white_wool','red_wool','green_wool'))
    garland(H,4,1,'f',-3,3,'orn_red_garland'); garland(H,4,9,'b',-2,3,'orn_red_garland')
    # upstairs
    rail_(H,hw,D,6); bedroom(H,hw,D,'pink_carpet','table_lamp_white_on',ward=3,edge='white_carpet'); fire1(H,2,6,5,'l'); s(2,7,5,'candle[candles=2,lit=true]'); H.hang(3,8,6,'r','couple_red_stockings')
    H.mf(4,6,7,'spruce','large_drawer','l'); s(4,7,7,'potted_pink_tulip'); H.mf(4,6,2,'spruce','large_drawer','l'); s(4,7,2,'candle[candles=2,lit=true]')
    for w in(1,2): s(-4,6,w,CF+'spruce_table')
    chair(H,-3,6,1,'l'); s(-4,7,1,'red_carpet'); s(-4,7,2,BY+'lamp_candelabra_white[facing={r},hanging=false,on=true]'); s(-4,6,0,'orange_wool'); s(-4,7,0,'yellow_wool'); s(-3,6,0,'purple_wool'); s(-4,6,3,'loom[facing={r}]')
    H.x(0,6,6,'air',only=('carpet',)); d(0,6,6,'r','armchair_red'); H.rug(1,6,4,1,5,'red_carpet'); s(0,6,5,MV+'basket[stage=0,facing={r}]'); person_(H,-1,6,10,'f',chest=0x3AB3DA,head=0xFFFFFF,pat='wayfinder'); person_(H,0,6,10,'f',chest=0xF38BAA,pat='sentry',small=True); person_(H,1,6,10,'f',chest=0xFED83D,pat='wayfinder',small=True)
    s(-4,6,7,'potted_white_tulip'); s(-4,6,10,'potted_fern'); garland(H,9,0,'f',-4,4,'garland_colorful_lights'); garland(H,9,10,'b',-4,4,'garland_colorful_lights')
    sign_(H,'Wool & Knits','#ff9d9d')
def frost():
    H=Home(56,176,-204,'east','frost'); s,d=H.s,H.d; hw,D=6,9
    H.x(-4,1,7,'air',only=('crafting_table',))
    fire2(H,5,1,5,'l'); H.hang(5,3,5,'r','red_stocking'); H.hang(5,3,4,'r','green_stocking'); sofa(H,2,1,5,'r'); H.rug(3,1,4,4,5,T_+'persian_carpet_delicate_red')
    tree(H,4,1,6); s(5,1,6,HO+'big_red_present[facing={l}]'); s(5,1,7,HO+'big_blue_present[facing={l}]'); s(4,1,7,HO+'couple_green_presents[facing={f}]'); s(3,1,7,HO+'big_yellow_present[facing={f}]'); s(5,2,7,HO+'purple_present[facing={l}]')
    for u in(-4,-3):
        for w in(2,3): s(u,1,w,CF+'spruce_table')
    for w in(2,3): chair(H,-5,1,w,'r'); chair(H,-2,1,w,'l')
    s(-4,2,3,FD+'roast_chicken_block[facing={r},servings=4]'); s(-3,2,2,BY+'lamp_candelabra_red[facing={r},hanging=false,on=true]'); s(-4,2,2,MV+'cocoa[stage=3,facing={r}]'); s(-3,2,3,'cake[bites=1]')
    s(-1,1,7,FD+'stove[facing={f},lit=true]'); s(-1,2,7,FD+'cooking_pot[facing={f},support=none]'); s(1,2,7,FD+'apple_pie[facing={f},bites=1]'); s(2,2,7,MV+'basket[stage=4,facing={f}]'); H.shelf(-3,3,7,'f','spruce',('farmersdelight:hot_cocoa','cookie','farmersdelight:hot_cocoa')); H.shelf(-2,3,7,'f','spruce',('honey_bottle','bowl','milk_bucket'))
    s(-5,1,6,HO+'pile_of_spruce_wood[facing={r}]'); s(-5,1,5,HO+'pile_of_spruce_wood[facing={r}]'); s(-5,2,5,HO+'pile_of_spruce_wood[facing={r}]'); s(-5,1,4,'barrel[facing={r},open=false]'); s(-5,2,4,CR+'apple_crate'); s(-5,3,4,CR+'potato_crate')
    d(3,1,1,'b','coat_stand_spruce'); H.hang(2,3,1,'f','santa_hat_wall_deco'); H.hang(-2,3,1,'f','bells_wall_deco_1'); s(5,1,1,HO+'wooden_sled[facing={b}]'); s(5,2,3,'candle[candles=3,lit=true]')
    garland(H,4,1,'f',-5,5); garland(H,4,7,'b',-4,3)
    # first floor: his bedroom and study
    rail_(H,hw,D,6); bedroom(H,hw,D,'red_carpet',ward=4,edge=None); H.tall(6,6,3,'spruce','wardrobe','l',hinge='right'); person_(H,3,6,8,'f',chest=0xB02E26,legs=0xB02E26,feet=0x1D1D21,head=0xB02E26,pat='host')
    H.mf(-1,6,0,'spruce','desk','b') ; H.mf(0,6,0,'spruce','covered_desk','b'); chair(H,0,6,1,'f'); s(-1,7,0,MV+'large_book_pile[facing={b}]'); s(1,6,0,'bookshelf'); s(1,7,0,'candle[candles=3,lit=true]'); d(4,6,1,'l','armchair_leather_brown'); s(5,6,0,TC+'frost_penguin_plush'); d(3,6,0,'b','table_lamp_tall_white_on')
    for u,v in((-1,6),(0,6),(1,6),(0,7)): s(u,v,8,'bookshelf')
    s(-1,7,8,MV+'small_book_pile[facing={f}]'); s(1,7,8,'candle[candles=3,lit=true]'); s(0,8,8,HO+'dark_blue_present[facing={f}]'); H.rug(-1,6,3,1,5,T_+'persian_carpet_red'); s(6,6,0,'potted_spruce_sapling'); s(-6,6,5,'potted_fern'); s(-6,6,0,'potted_spruce_sapling'); garland(H,9,0,'f',-6,6,'garland_yellow_lights'); garland(H,9,8,'b',-3,6,'garland_yellow_lights')
    # top floor: the workshop for toys
    rail_(H,hw,D,11)
    for u in range(-1,4):
        for w in(3,4): s(u,11,w,CF+'spruce_table')
    for u,w,q in((-1,3,TC+'pebble_golem_plush'),(0,4,HO+'blue_present[facing={f}]'),(1,3,MV+'small_book_pile[facing={f}]'),(2,4,HO+'red_present[facing={f}]'),(3,3,'naturalist:plush_bear[facing={f}]'),(3,4,BY+'lamp_candelabra_red[facing={f},hanging=false,on=true]'),(1,4,'candle[candles=3,lit=true]'),(-1,4,HO+'yellow_present[facing={f}]' if HO+'yellow_present' in B else HO+'green_present[facing={f}]')): s(u,12,w,q)
    chair(H,0,11,2,'b'); chair(H,2,11,2,'b'); chair(H,1,11,5,'f'); chair(H,3,11,5,'f')
    rack(H,6,12,3,'l',(('minecart','chest_minecart','minecart'),('goat_horn','bundle','spyglass'))); rack(H,6,12,4,'l',(('oak_boat','spruce_boat','bamboo_raft'),('red_dye','yellow_dye','blue_dye'))); rack(H,6,12,5,'l',(('clock','compass','recovery_compass'),('firework_rocket','name_tag','lead')))
    for w in(3,4,5): H.mf(6,11,w,'spruce','drawer_counter','l')
    for i,(u,v,w,c) in enumerate(((6,11,8,'red'),(5,11,8,'green'),(6,11,7,'blue'),(6,12,8,'yellow'),(4,11,8,'purple'),(5,12,8,'cyan'),(5,11,7,'magenta'),(3,11,8,'dark_blue'),(6,12,7,'red'))): s(u,v,w,HO+f'big_{c}_present[facing={{f}}]')
    H.mf(-2,11,0,'spruce','desk','b'); H.mf(-1,11,0,'spruce','desk','b'); chair(H,-1,11,1,'f'); s(-2,12,0,'red_carpet'); s(-1,12,0,'white_carpet'); s(1,11,0,'red_wool'); s(2,11,0,'white_wool'); s(1,12,0,'green_wool'); s(3,11,0,'crafting_table'); s(3,12,0,MV+'cat_plushie_tabby[facing={b}]'); s(5,11,0,TC+'toy_box[facing={b},open=true]'); s(6,11,0,TC+'ember_pup_plush'); s(4,11,0,TC+'hex_toad_plush')
    for u,i in((-1,'shears'),(0,'brush'),(1,'iron_axe')): H.frame(u,12,8,'f',i)
    s(-1,11,8,'smithing_table'); s(0,11,8,'cartography_table'); s(1,11,8,'fletching_table'); s(-6,11,5,'potted_fern'); H.rug(0,11,6,3,6,'green_carpet'); garland(H,14,0,'f',-6,6); garland(H,14,8,'b',-3,6); s(3,14,4,'lantern[hanging=true]')
    sign_(H,"Grandpa Frost's House",'#bfe8ff')
def candlemaker():
    H=Home(75,176,-212,'south','candles'); s,d=H.s,H.d; hw,D=4,9
    H.x(-2,1,7,'air',only=('crafting_table',))
    for w in(4,5,6): H.mf(3,1,w,'spruce','drawer_counter' if w%2 else 'cupboard_counter','l')
    for u,v,w,c,n in((3,2,4,'red',4),(3,2,5,'white',4),(3,2,6,'green',4),(3,2,2,'yellow',4),(3,2,3,'light_blue',4)): candles(H,u,v,w,c,n)
    for w in(4,5): s(3,3,w,ML+'golden_wall_candle_holder[facing={l}]')
    s(-3,1,6,'honey_block'); s(-3,1,5,'honeycomb_block'); s(-3,2,5,'honeycomb_block'); s(-3,1,4,'beehive[facing={r},honey_level=5]'); s(-3,2,4,'beehive[facing={r},honey_level=5]'); s(-3,3,4,'honeycomb_block')
    for w in(1,2): s(-3,1,w,CF+'spruce_table')
    candles(H,-3,2,1,'orange',3); candles(H,-3,2,2,'white',2); chair(H,-2,1,2,'l'); s(-2,1,1,'cauldron'); s(1,1,7,FD+'stove[facing={f},lit=true]'); s(1,2,7,FD+'cooking_pot[facing={f},support=none]')
    s(2,1,1,'cauldron'); s(3,1,1,'honeycomb_block'); candles(H,3,2,1,'pink',4); candles(H,3,2,7,'purple',4); candles(H,2,2,7,'cyan',3); H.shelf(-1,3,7,'f','spruce',('honeycomb','string','honeycomb')); H.shelf(0,3,7,'f','spruce',('red_candle','white_candle','green_candle')); H.shelf(1,3,7,'f','spruce',('honeycomb','shears','honeycomb'))
    garland(H,4,1,'f',-3,3,'orn_golden_garland'); garland(H,4,7,'b',-2,3,'orn_golden_garland')
    rail_(H,hw,D,6); bedroom(H,hw,D,'purple_carpet',ward=4,edge='magenta_carpet'); H.mf(4,6,3,'spruce','large_drawer','l'); candles(H,4,7,3,'magenta',4)
    for u in(-1,0,1):
        for v in(6,7): s(u,v,8,'bookshelf')
    for u,c in((-1,'red'),(0,'yellow'),(1,'lime')): candles(H,u,8,8,c,4)
    d(2,6,0,'b','armchair_white'); s(3,6,0,CF+'spruce_nightstand[facing={b},open=false,has_concrete=false,concrete_color=white]'); s(3,7,0,BY+'lamp_candelabra_purple[facing={b},hanging=false,on=true]'); s(4,6,0,'potted_allium'); s(-2,6,0,CF+'spruce_table'); s(-2,7,0,BY+'lamp_candelabra_magenta[facing={b},hanging=false,on=true]'); chair(H,-2,6,1,'f'); s(-4,6,0,'potted_fern'); s(-4,6,5,'purple_candle[candles=4,lit=true]'); s(-4,6,8,'honeycomb_block'); candles(H,-4,7,8,'white',4); s(-4,6,1,'potted_blue_orchid')
    garland(H,9,0,'f',-4,4,'garland_purple_lights'); garland(H,9,8,'b',-2,4,'garland_purple_lights')
    sign_(H,'The Candle Maker','#ffe38a')
def lodge():
    H=Home(94,176,-204,'south','lodge'); s,d=H.s,H.d; hw,D=5,11
    H.x(-3,1,9,'air',only=('crafting_table',))
    for v in(7,8,9): H.x(4,v,9,'air',only=('bricks',))
    fire2(H,4,1,6,'l'); s(4,3,5,BY+'lamp_candelabra_brown[facing={l},hanging=false,on=true]') ; H.frame(4,3,6,'l','goat_horn'); sofa(H,2,1,6,'r',2,'brown'); H.rug(3,1,5,3,6,T_+'persian_carpet_red'); s(4,1,4,HO+'pile_of_oak_wood[facing={l}]'); s(4,1,7,HO+'pile_of_oak_wood[facing={l}]')
    for u in(-3,-2):
        for w in(3,4): s(u,1,w,CF+'spruce_table')
    chair(H,-3,1,2,'b'); chair(H,-2,1,2,'b'); chair(H,-2,1,5,'f'); chair(H,-4,1,3,'r'); s(-3,2,3,FD+'shepherds_pie_block[facing={f},servings=4]'); s(-2,2,4,MV+'cocoa[stage=3,facing={f}]'); s(-2,2,3,BY+'lamp_candelabra_white[facing={f},hanging=false,on=true]'); s(-3,2,4,MV+'cocoa[stage=2,facing={r}]')
    for w,n in((8,1),(7,2),(6,3)): [s(-4,v,w,HO+'pile_of_spruce_wood[facing=%s]'%H.dir('r')) for v in range(1,n+1)]
    s(-4,1,5,'barrel[facing={r},open=false]'); d(2,1,1,'b','coat_stand_spruce'); s(4,1,1,HO+'wooden_sled[facing={l}]'); s(-4,1,1,'travelersbackpack:standard[facing={b}]'); s(-3,1,1,'travelersbackpack:wolf[facing={b}]')
    s(0,1,9,FD+'stove[facing={f},lit=true]'); s(0,2,9,FD+'cooking_pot[facing={f},support=none]'); s(1,2,9,MV+'basket[stage=3,facing={f}]'); s(3,2,9,'potted_spruce_sapling'); H.shelf(-1,3,9,'f','spruce',('farmersdelight:beef_stew','bowl','farmersdelight:hot_cocoa')); H.shelf(0,3,9,'f','spruce',('honey_bottle','farmersdelight:hot_cocoa','honey_bottle'))
    # two pairs of skis beside the door
    for k,(u,c) in enumerate(((1.62,'red_concrete'),(1.86,'red_concrete'),(-1.62,'light_blue_concrete'),(-1.86,'light_blue_concrete'))):
        X=H.F.p(0,0,1); r=RIGHT[H.f]; o=D4[H.f]; x=X[0]+.5+r[0]*u+o[0]*.36; z=X[2]+.5+r[1]*u+o[1]*.36; a=(.12,1.9,.05) if o[0]==0 else (.05,1.9,.12)
        ent('minecraft:block_display',x,H.F.y+1,z,'{Tags:["dcbase"],block_state:{Name:"minecraft:%s"},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[%.3ff,0f,%.3ff],scale:[%.2ff,%.2ff,%.2ff]}}'%(c,-a[0]/2,-a[2]/2,*a))
    garland(H,4,1,'f',-4,4,'garland'); garland(H,4,9,'b',-3,3,'garland')
    rail_(H,hw,D,6); bedroom(H,hw,D,'brown_carpet',ward=6,edge=None); H.mf(5,6,7,'spruce','large_drawer','l'); s(5,7,7,'candle[candles=3,lit=true]')
    d(-1,6,10,'f','bunk_bed_spruce_green'); d(1,6,10,'f','bunk_bed_spruce_blue'); s(0,6,10,CF+'spruce_nightstand[facing={f},open=false,has_concrete=false,concrete_color=white]'); nightlamp(H,0,7,10)
    fire1(H,2,6,0,'b'); s(2,7,0,'candle[candles=3,lit=true]'); d(3,6,2,'f','armchair_leather_brown'); d(1,6,2,'f','armchair_leather_brown'); H.rug(1,6,1,3,1,'green_carpet'); s(1,6,0,HO+'pile_of_oak_wood[facing={b}]'); s(3,6,0,HO+'pile_of_oak_wood[facing={b}]')
    H.mf(-2,6,0,'spruce','covered_desk','b'); chair(H,-2,6,1,'f'); s(-3,6,0,'cartography_table'); H.frame(-2,8,0,'b','map'); H.frame(-3,8,0,'b','compass')
    for w,i in((3,'leather_boots'),(4,'leather_helmet')): H.frame(5,8,w,'l',i)
    H.mf(5,6,3,'spruce','drawer','l'); H.mf(5,6,4,'spruce','drawer','l'); s(5,7,3,'travelersbackpack:fox[facing={l}]'); s(-5,6,7,'potted_fern'); s(-5,6,10,'potted_spruce_sapling'); s(-5,6,0,'potted_spruce_sapling'); garland(H,9,0,'f',-5,5,'garland_yellow_lights'); garland(H,9,10,'b',-5,5,'garland_yellow_lights')
    sign_(H,'Snowy Peak Lodge','#d7b98a')
def toymaker():
    H=Home(102,177,-185,'west','toys'); s,d=H.s,H.d; hw,D=5,9
    H.x(-3,1,7,'air',only=('crafting_table',))
    for v in(7,8,9): H.x(4,v,7,'air',only=('bricks',))
    for v in range(6,10):
        for w in range(0,9):
            for u in(-5,5):
                i=H.F.get(u,v,w)
                if i and 'leaves' in name(i): H.x(u,v,w)
    P=(TC+'desert_dragon_plush',TC+'ember_pup_plush',TC+'frost_penguin_plush',TC+'hex_toad_plush',TC+'jungle_dragon_plush',TC+'mimic_plush',TC+'pebble_golem_plush',TC+'sculk_wisp_plush',TC+'tide_dragon_plush',TC+'void_kitten_plush')
    for u,q in((-3,P[4]),(-2,P[1]),(2,P[0]),(3,P[8])): H.mf(u,1,1,'spruce','counter','b'); s(u,2,1,q)
    for w in(4,5,6): H.mf(4,1,w,'spruce','cupboard_counter','l')
    s(4,2,4,P[2]); s(4,2,5,P[5]); s(4,2,6,P[7]); H.shelf(4,3,4,'l','spruce',('minecart','oak_boat','minecart')); H.shelf(4,3,5,'l','spruce',('goat_horn','spyglass','bundle')); s(4,2,2,MV+'cat_plushie_white[facing={l}]'); s(4,2,3,'naturalist:plush_bear[facing={l}]')
    s(-4,1,2,HO+'red_balloon[facing={r}]'); s(-4,1,1,HO+'santa_balloon[facing={r}]'); s(-4,1,3,HO+'green_balloon[facing={r}]'); s(4,1,1,HO+'golden_balloon[facing={l}]')
    for w,v,c in((6,1,'red'),(5,1,'blue'),(5,2,'yellow'),(4,1,'green'),(4,2,'purple'),(4,3,'cyan')): s(-4,v,w,HO+f'big_{c}_present[facing={{r}}]')
    s(0,1,7,TC+'toy_box[facing={f},open=true]'); s(1,2,7,P[6]); s(2,2,7,P[9]); s(3,2,7,P[3]); H.shelf(-2,3,7,'f','spruce',('red_dye','yellow_dye','blue_dye')); H.shelf(-1,3,7,'f','spruce',('shears','brush','string'))
    garland(H,4,1,'f',-4,4); garland(H,4,7,'b',-3,3)
    rail_(H,hw,D,6); bedroom(H,hw,D,'light_blue_carpet',ward=4,edge='blue_carpet'); H.mf(5,6,5,'spruce','large_drawer','l'); s(5,7,5,MV+'cat_plushie[facing={l}]'); d(1,6,8,'f','bunk_bed_spruce_blue'); s(2,6,8,TC+'toy_box[facing={f},open=true]'); s(0,6,8,'bookshelf'); s(0,7,8,P[2])
    d(3,6,0,'b','armchair_blue'); s(2,6,0,'bookshelf'); s(2,7,0,'candle[candles=3,lit=true]'); tree(H,5,6,0,'blue_decorated_',small=True); H.mf(-2,6,0,'spruce','covered_desk','b'); chair(H,-2,6,1,'f'); s(-5,6,0,'potted_spruce_sapling'); s(-5,6,5,'potted_fern'); garland(H,9,0,'f',-5,5,'garland_blue_lights'); garland(H,9,8,'b',-3,5,'garland_blue_lights')
    # top floor: the workshop
    rail_(H,hw,D,11); fire1(H,4,11,6,'f'); s(4,12,6,'candle[candles=3,lit=true]')
    for u in(0,1,2):
        for w in(3,4): s(u,11,w,CF+'spruce_table')
    for u,w,q in((0,3,P[0]),(1,4,MV+'small_book_pile[facing={f}]'),(2,3,P[7]),(0,4,HO+'red_present[facing={f}]'),(2,4,BY+'lamp_candelabra_blue[facing={f},hanging=false,on=true]'),(1,3,'candle[candles=3,lit=true]')): s(u,12,w,q)
    chair(H,0,11,2,'b'); chair(H,2,11,2,'b'); chair(H,1,11,5,'f')
    for u,q in((-2,'smithing_table'),(-1,'crafting_table'),(1,'fletching_table'),(2,'loom[facing={f}]')): s(u,11,8,q)
    for u,i in((-2,'shears'),(-1,'iron_axe'),(1,'brush'),(2,'iron_pickaxe')): H.frame(u,12,8,'f',i)
    for u,c in((-3,'red'),(-2,'white'),(-1,'yellow'),(1,'lime'),(2,'light_blue'),(3,'pink')): s(u,11,0,c+'_wool')
    for u,q in((-3,P[3]),(-1,P[5]),(1,P[4]),(3,P[9])): s(u,12,0,q)
    H.mf(5,11,3,'spruce','drawer_counter','l'); H.mf(5,11,4,'spruce','drawer_counter','l'); H.mf(5,11,5,'spruce','drawer_counter','l'); rack(H,5,12,4,'l',(('minecart','chest_minecart','oak_boat'),('clock','name_tag','lead'))); rack(H,5,12,3,'l',(('red_dye','lime_dye','blue_dye'),)); s(5,11,0,HO+'big_magenta_present[facing={l}]'); s(5,12,0,HO+'big_green_present[facing={l}]'); s(5,11,1,HO+'big_blue_present[facing={l}]'); s(-5,11,0,'barrel[facing=up,open=false]'); s(-5,11,5,'potted_fern'); garland(H,14,0,'f',-5,5); garland(H,14,8,'b',-3,5)
    sign_(H,'The Toymaker','#9fd0ff')
def icefisher():
    H=Home(94,176,-166,'west','fisher'); s,d=H.s,H.d; hw,D=4,11
    H.x(-2,1,9,'air',only=('crafting_table',))
    for u in(1,2,3):
        for w in(6,7,8): H.x(u,0,w,'water[level=0]' if(u,w)==(2,7) else 'packed_ice',only=('spruce_planks',)) if u>1 or 1 else None
    for w in(6,7,8): H.x(1,1,w,'air',only=('red_carpet',))
    fire1(H,2,1,5,'l'); s(2,2,5,'candle[candles=3,lit=true]'); s(3,1,8,'mcwfurnitures:spruce_stool_chair'); s(3,1,6,CR+'cod_crate'); s(3,2,6,CR+'salmon_crate'); s(1,1,8,'raft:wicker_basket')
    s(-3,1,8,CR+'cod_crate'); s(-3,1,7,CR+'salmon_crate'); s(-3,2,7,CR+'tropical_fish_crate'); s(-3,1,6,'barrel[facing={r},open=false]',goods([('cod',32),('salmon',32),('tropical_fish',8)])); s(-3,2,6,CR+'pufferfish_crate'); s(-3,3,6,RA+'rope_coil'); s(-3,1,5,RA+'fish_trap[facing={r}]'); s(-3,2,5,RA+'fish_trap[facing={r}]')
    s(-3,2,4,RA+'fish_trophy[facing={r}]'); s(-3,3,4,RA+'life_ring[facing={r}]'); s(3,2,4,RA+'fishing_net[facing={l}]'); s(3,3,4,RA+'fish_trophy[facing={l}]'); s(3,1,4,HO+'pile_of_spruce_wood[facing={l}]'); s(3,2,3,RA+'aquarium') ; s(3,2,2,'potted_fern')
    s(-3,1,2,CF+'spruce_table'); s(-3,2,2,'candle[candles=3,lit=true]'); chair(H,-3,1,1,'b'); chair(H,-3,1,3,'f'); chair(H,-2,1,2,'l'); s(3,1,1,RA+'oar[facing={f}]'); d(2,1,1,'b','coat_stand_spruce')
    s(1,1,9,FD+'stove[facing={f},lit=true]'); s(1,2,9,FD+'skillet[facing={f},support=false]'); s(3,2,9,'potted_blue_orchid'); H.shelf(-1,3,9,'f','spruce',('cooked_salmon','cooked_cod','cooked_salmon')); H.shelf(0,3,9,'f','spruce',('fishing_rod','bowl','fishing_rod')); H.shelf(1,3,9,'f','spruce',('cooked_cod','kelp','cooked_cod'))
    garland(H,4,1,'f',-3,3,'orn_silver_garland'); garland(H,4,9,'b',-2,3,'orn_silver_garland')
    rail_(H,hw,D,6); bedroom(H,hw,D,'blue_carpet',ward=3,edge='light_blue_carpet'); fire1(H,2,6,5,'l'); s(2,7,5,'candle[candles=2,lit=true]'); H.mf(4,6,7,'spruce','large_drawer','l'); s(4,7,7,RA+'conch_shell' if RA+'conch_shell' in B else 'candle[candles=1,lit=true]')
    s(-4,6,1,'cartography_table'); s(-4,6,2,CF+'spruce_table'); s(-4,7,2,BY+'lamp_candelabra_blue[facing={r},hanging=false,on=true]'); chair(H,-3,6,2,'l'); s(-4,6,0,RA+'rope_coil'); s(-3,6,0,RA+'aquarium')
    H.x(0,6,6,'air',only=('carpet',)); d(0,6,6,'r','armchair_blue'); H.rug(1,6,4,1,5,'blue_carpet')
    for u in(-1,0,1): s(u,6,10,'bookshelf')
    s(-1,7,10,RA+'gold_coin_pile'); s(0,7,10,RA+'aquarium'); s(1,7,10,MV+'large_book_pile[facing={f}]'); s(-4,6,7,'potted_fern'); s(-4,6,10,RA+'dock_bollard' if RA+'dock_bollard' in B else 'potted_fern'); garland(H,9,0,'f',-4,4,'garland_blue_lights'); garland(H,9,10,'b',-4,4,'garland_blue_lights')
    sign_(H,'The Ice Fisher','#9fe6ff')
# ------------------------------------------------------------------------------------------------ the Crooked Tower
class Id:
    """frame of the whole map: u,v,w are x,y,z and the sides are compass names"""
    y=0
    def p(s,x,y,z): return x,y,z
    def get(s,x,y,z): return get(x,y,z)
    def set(s,x,y,z,q,be=None): put1(x,y,z,pick(q,x,y,z),be)
class Abs(Home):
    def __init__(s,label): s.F=Id(); s.f='south'; s.n=label
    def dir(s,d): return d
    def glow(s,x,y,z,drop=0,q='additionallanterns:amethyst_lantern[hanging=true]',c='additionallanterns:amethyst_chain[axis=y]'):
        """lantern under the ceiling above this cell"""
        t=next((v for v in range(y,y+14) if get(x,v,z)),None)
        if t is None or t-1-drop<y: HIT.append((s.n,(x,y,z),'no ceiling',t)); return
        s.s(x,t-1-drop,z,q)
        for v in range(t-drop,t): s.s(x,v,z,c)
    def circle(s,cx,cz,r,y,pick_,skip=()):
        for z in range(int(cz-r)-1,int(cz+r)+2):
            for x in range(int(cx-r)-1,int(cx+r)+2):
                d=math.hypot(x-cx,z-cz)
                if d<=r+.3 and (x,z) not in skip and not get(x,y,z) and get(x,y-1,z) and 'slab' not in name(get(x,y-1,z)): 
                    q=pick_(d,x,z)
                    if q: s.s(x,y,z,q)
def block_show(x,y,z,state,sx,sy,sz,q=(0,0,0,1),glow=True):
    """a block of any size, middle at x,y,z, turned by the quaternion q"""
    X,Y,Z,W=q; vx,vy,vz=-sx/2,-sy/2,-sz/2      # turn the corner with it, so that it turns about its middle
    tx,ty,tz=2*(Y*vz-Z*vy),2*(Z*vx-X*vz),2*(X*vy-Y*vx); rx=vx+W*tx+Y*tz-Z*ty; ry=vy+W*ty+Z*tx-X*tz; rz=vz+W*tz+X*ty-Y*tx
    n,_,pr=state.partition('['); pr=',Properties:{%s}'%','.join('%s:"%s"'%tuple(k.split('=')) for k in pr[:-1].split(',')) if pr else ''
    ent('minecraft:block_display',x,y,z,'{Tags:["dcbase"],block_state:{Name:"%s"%s},%stransformation:{left_rotation:[%.4ff,%.4ff,%.4ff,%.4ff],right_rotation:[0f,0f,0f,1f],translation:[%.4ff,%.4ff,%.4ff],scale:[%.3ff,%.3ff,%.3ff]}}'%(n if ':' in n else 'minecraft:'+n,pr,'brightness:{sky:15,block:15},' if glow else '',X,Y,Z,W,rx,ry,rz,sx,sy,sz))
def book_(title,author,pages): return '{Book:{id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:"%s",author:"%s",pages:[%s]}}},Page:0}'%(title,author,','.join('{raw:"%s"}'%p.replace('\n','\\n') for p in pages))
def quat(axis,deg):
    a=math.radians(deg)/2; k=math.sin(a); return axis[0]*k,axis[1]*k,axis[2]*k,math.cos(a)
def tower():
    """the six storeys of the Crooked Tower"""
    T=Abs('tower'); s,d=T.s,T.d; DO='dark_oak'; ST='additionallanterns:amethyst_lantern[hanging=false]'
    def pot(x,y,z,k,f): s(x,y,z,HO+f'{k}[facing={f}]')
    # 1 --- the hall: fire, two chairs, a bench full of potions, books, robes
    for x,h in((-48,'left'),(-47,'right')):
        for k,q in((0,'above'),(1,'under')): s(x,188+k,79,T_+f'stone_bricks_fireplace[lit=true,facing=south,horizontal_connection={h},vertical_connection={q}]')
    for x in(-49,-46):
        for y in(188,189): s(x,y,79,'bookshelf')
    s(-50,188,79,HO+'pile_of_spruce_wood[facing=south]'); s(-45,188,79,'amethyst_cluster[facing=up]'); s(-44,188,80,'amethyst_block'); s(-44,189,80,'amethyst_cluster[facing=up]'); s(-43,188,80,'amethyst_cluster[facing=up]')
    T.frame(-48,190,80,'south','enchanted_book'); T.frame(-47,190,80,'south','arsenal:unique_staff_damage_1')
    for x in(-48,-47): s(x,188,82,CF+'dark_oak_table')
    s(-48,189,82,MV+'crystal_ball[facing=south]'); s(-47,189,82,BY+'lamp_candelabra_purple[facing=south,hanging=false,on=true]'); d(-49,188,82,'north','armchair_purple'); d(-46,188,82,'north','armchair_purple')
    T.rug(-51,188,80,-45,82,'purple_carpet','magenta_carpet')
    for z in range(83,88): T.mf(-53,188,z,DO,'cupboard_counter' if z%2 else 'drawer_counter','east')
    pot(-53,189,83,'three_potions','east'); s(-53,189,84,'brewing_stand'); s(-53,189,85,MV+'placeable_potions[facing=east]'); pot(-53,189,86,'pair_of_potions','east'); s(-53,189,87,BY+'lamp_candelabra_magenta[facing=east,hanging=false,on=true]')
    s(-52,190,84,MV+'hanging_herbal_bundles[facing=east]'); T.shelf(-52,190,85,'east',DO,('potion','splash_potion','lingering_potion')); s(-52,190,86,MV+'hanging_herbal_bundle[facing=east]')
    pot(-52,188,80,'witch_cauldron','south'); s(-53,188,82,'barrel[facing=up,open=false]'); s(-53,188,81,HO+'pile_of_spruce_wood[facing=east]')
    for z in(82,83,84,85):
        for y in(188,189)+((190,) if z>82 else ()): s(-42,y,z,MV+'aesthetic_dark_oak_bookshelf[facing=west]' if (y+z)%3==0 else 'bookshelf')
    s(-43,188,82,MV+'large_book_pile[facing=west]')
    s(-44,188,82,'lectern[facing=south,has_book=true,powered=false]',book_('The Crooked Tower','Archmage Zephyrine',['Welcome to the Crooked Tower!\\n\\nStand on the purple block: jump takes you up one storey, sneak takes you down.\\n\\nOr use the stairs. They lean, but they hold.','The storeys\\n\\n1  The hall\\n2  The library\\n3  The alchemy lab\\n4  The room of runes\\n5  The enchanting room\\n6  The observatory','Rules of the house\\n\\nPotions are not lemonade.\\n\\nBooks go back to the shelf they came from.\\n\\nNobody feeds the cat. The cat has already had dinner. Twice.']))
    stand(-52,188,89,'east','armory_rpgs:astral_robe','arsenal:unique_staff_heal_1'); stand(-43,188,89,'west','armory_rpgs:tempest_robe','arsenal:unique_staff_damage_2'); d(-45,188,90,'north','coat_stand_spruce')
    s(-51,188,90,'potted_warped_fungus'); s(-50,188,91,'potted_crimson_fungus'); s(-46,188,91,'potted_azalea_bush'); s(-52,188,90,ST)
    for x,z,k in((-50,83,0),(-45,81,1),(-43,84,1),(-44,89,0)): T.glow(x,190,z,k)
    # 2 --- the library
    for x,y,z in((-49,198,87),(-49,199,87),(-47,196,88),(-47,197,88),(-47,198,88),(-46,196,88),(-46,197,88),(-46,198,88),(-45,198,88),(-43,196,85),(-43,196,87),(-43,197,87),(-44,196,85)): s(x,y,z,'bookshelf')
    for x in(-46,-45): s(x,196,86,CF+'dark_oak_table')
    s(-45,197,86,BY+'lamp_candelabra_white[facing=north,hanging=false,on=true]'); s(-46,197,86,MV+'small_book_pile[facing=north]'); s(-47,196,86,CF+'dark_oak_chair[facing=east]'); s(-46,196,85,CF+'dark_oak_chair[facing=south]')
    for x,z in((-48,83),(-47,83),(-48,84),(-48,85),(-49,86)): s(x,196,z,'dark_oak_fence')
    for x,z,k in((-46,84,1),(-45,82,0)): T.glow(x,197,z,k)
    # 3 --- the alchemy lab
    for x in(-45,-44): s(x,204,86,CF+'dark_oak_table')
    pot(-45,205,86,'three_potions','north'); s(-44,205,86,MV+'placeable_potions[facing=north]'); pot(-46,204,87,'witch_cauldron','north'); s(-43,204,87,HO+'pile_of_spruce_wood[facing=west]'); pot(-44,205,87,'single_potion','north')
    for x,L in((-47,('potion','glass_bottle','potion')),(-46,('blaze_powder','nether_wart','ghast_tear')),(-45,('potion','dragon_breath','potion'))): T.shelf(x,206,87,'north',DO,L)
    s(-42,206,86,MV+'hanging_herbal_bundles[facing=west]')
    for z in(83,85): s(-47,204,z,'dark_oak_fence')
    for x,z,k in((-45,84,1),(-46,81,0)): T.glow(x,205,z,k)
    # 4 --- the room of runes: an altar in a ring of candles
    s(-44,212,83,'runes:crafting_altar')
    for x,z in((-45,82),(-43,82),(-45,84),(-43,84)): s(x,212,z,'purple_candle[candles=4,lit=true]')
    for x,z in((-46,85),(-45,85),(-44,86),(-44,87)): s(x,212,z,'dark_oak_fence')
    T.circle(-44,83,2,212,lambda r,x,z:'purple_carpet' if r<1.2 else 'cyan_carpet',skip=((-47,84),))
    for x,z,k in((-45,84,0),(-48,82,0)): T.glow(x,213,z,k)
    # 5 --- the enchanting room: both tables in a horseshoe of shelves, so that they work at full strength
    for y in(220,221):
        for x in range(-48,-40): s(x,y,81,'bookshelf')
        for z in(82,83,84): s(-48,y,z,'bookshelf'); s(-41,y,z,'bookshelf')
    for x,q in((-48,'purple_candle[candles=4,lit=true]'),(-46,MV+'large_book_pile[facing=south]'),(-44,'magenta_candle[candles=3,lit=true]'),(-43,MV+'small_book_pile[facing=south]'),(-41,'purple_candle[candles=4,lit=true]')): s(x,222,81,q)
    s(-48,222,84,'light_blue_candle[candles=3,lit=true]'); s(-41,222,84,'light_blue_candle[candles=3,lit=true]')
    s(-49,220,84,'chest[facing=west,type=single]',goods([('lapis_lazuli',64),('lapis_lazuli',64),('book',32),('experience_bottle',32),('iron_sword',1),('bow',1),('diamond_pickaxe',1)])); d(-49,220,82,'west','armchair_purple')
    for x,z,k in((-50,86,1),(-47,88,1),(-50,80,1),(-44,82,1)): T.glow(x,223,z,k)
    stand(-39,220,84,'west','armory_rpgs:glacier_robe','arsenal:unique_staff_damage_3')
    # 6 --- the observatory: a map of the stars on the floor, planets above it, a telescope at the window
    for x in(-44,-43): s(x,226,78,'dark_oak_planks')      # the jeweller's bench stood over the stairwell
    R=random.Random(5)
    def sky(r,x,z):
        if r>5: return 'light_blue_carpet'
        k=R.random(); return 'white_carpet' if k<.09 else 'yellow_carpet' if k<.15 else 'black_carpet' if r<3 else 'blue_carpet'
    s(-54,227,82,'dark_oak_fence'); X=(-53.5,82.5); q=quat((0,0,1),-28); ax=math.cos(math.radians(28)),math.sin(math.radians(28))
    for t,l,w,b in((0,1.7,.3,'waxed_copper_block'),(-.95,.3,.4,'gold_block'),(.95,.35,.2,'gold_block')): block_show(X[0]+t*ax[0],228.45-t*ax[1],X[1],b,l,w,w,q,False)
    T.mf(-55,227,84,DO,'desk','east'); T.mf(-55,227,85,DO,'covered_desk','east'); s(-54,227,85,CF+'dark_oak_chair[facing=west]'); s(-55,228,84,MV+'large_book_pile[facing=east]')
    for x,z in((-54,88),(-53,89),(-52,90)): s(x,227,z,'bookshelf')
    s(-53,228,89,'bookshelf'); s(-54,228,88,ST); s(-52,228,90,MV+'small_book_pile[facing=north]'); s(-51,227,78,'potted_warped_fungus')
    s(-48,227,91,'bookshelf'); s(-48,228,91,BY+'lamp_candelabra_blue[facing=north,hanging=false,on=true]'); d(-47,227,91,'north','armchair_blue')
    for x,i in((-48,'spyglass'),(-47,'clock'),(-46,'recovery_compass')): T.frame(x,229,91,'north',i)
    T.circle(-48,84,5.6,227,sky,skip=((-47,84),))
    cx,cz,cy=-47.5,84.5,231.2
    block_show(cx,cy,cz,'shroomlight',1.1,1.1,1.1,quat((0,1,0),20))
    for r,a,sz,q,h in((1.5,40,.26,'raw_iron_block',.15),(2.1,170,.36,'orange_terracotta',-.1),(2.8,275,.42,'blue_concrete',.2),(3.4,95,.34,'red_concrete',-.25),(4.3,215,.8,'stripped_acacia_log[axis=y]',.1),(5.2,330,.62,'sandstone',.3)):
        x,z=cx+math.cos(math.radians(a))*r,cz+math.sin(math.radians(a))*r; block_show(x,cy+h,z,q,sz,sz,sz,quat((0,1,0),a))
        if q=='sandstone': block_show(x,cy+h,z,'smooth_sandstone',1.25,.05,1.25,quat((.94,0,.34),18))
def citadel():
    """three rooms at the foot of the Citadel towers that were furnished on one side only"""
    # the workshop: gear for the three trades that have their benches here, a corner for practice
    T=Abs('workshop'); s,d=T.s,T.d
    stand(31,166,-8,'east','paladins:paladin_armor','paladins:netherite_great_hammer','paladins:netherite_kite_shield'); stand(31,166,-6,'east','rogues:netherite_berserker_armor','rogues:aeternium_glaive'); stand(31,166,-4,'east','archers:netherite_ranger_armor','archers:royal_longbow')
    for z in(-7,-5): s(31,166,z,'lantern[hanging=false]')
    T.frame(31,168,-7,'east','paladins:ruby_claymore'); T.frame(31,168,-5,'east','archers:crystal_longbow'); s(31,170,-6,'red_wall_banner[facing=east]')
    for z in range(-9,-2): s(32,166,z,'red_carpet')
    s(33,166,-11,'hay_block[axis=y]'); s(33,167,-11,'target'); s(32,166,-10,'hay_block[axis=x]'); s(34,166,-11,'barrel[facing=up,open=false]',goods([('arrow',64),('arrow',64),('spectral_arrow',32)])); s(34,167,-11,'lantern[hanging=false]')
    s(33,166,-1,CF+'dark_oak_table'); s(34,166,-1,CF+'dark_oak_table'); s(33,167,-1,MV+'small_book_pile[facing=north]'); s(34,167,-1,BY+'lamp_candelabra_red[facing=north,hanging=false,on=true]'); s(33,166,-2,CF+'dark_oak_chair[facing=south]'); s(32,166,-2,'grindstone[face=floor,facing=east]')
    # the alchemist's study: a desk between two shelves, a corner to read in
    T=Abs('study'); s,d=T.s,T.d
    for z in(-55,-52): s(89,166,z,SD+'dark_oak_drawer_with_books[facing=west]'); s(89,167,z,'bookshelf'); s(89,168,z,'bookshelf')
    T.mf(89,166,-54,'dark_oak','desk','west'); T.mf(89,166,-53,'dark_oak','covered_desk','west'); s(89,167,-54,MV+'crystal_ball[facing=west]'); d(89,167,-53,'west','table_lamp_white_on'); s(88,166,-54,CF+'dark_oak_chair[facing=east]')
    T.frame(89,169,-54,'west','dragon_breath'); T.frame(89,169,-53,'west','enchanted_book'); s(89,169,-55,MV+'large_book_pile[facing=west]'); s(89,169,-52,'purple_candle[candles=3,lit=true]')
    d(88,166,-50,'west','armchair_purple'); d(89,166,-51,'west','table_lamp_tall_white_on'); s(87,166,-50,'magenta_carpet'); s(86,166,-50,'magenta_carpet'); s(86,166,-51,'magenta_carpet'); s(87,166,-51,'magenta_carpet'); s(87,166,-49,MV+'large_book_pile[facing=north]')
    # the lounge: a low table by the sofas, an aquarium beside the door, a reading place under the window
    T=Abs('lounge'); s,d=T.s,T.d
    T.x(37,166,-57,T_+'spruce_low_table[axis=x,lit=true]',only=('_carpet',)); d(41,166,-52,'west','table_lamp_tall_white_on'); d(41,166,-51,'west','armchair_purple'); s(40,166,-50,RA+'potted_palm_sapling')
    s(34,166,-49,SD+'dark_oak_drawer[facing=north]'); s(34,167,-49,RA+'aquarium'); s(33,166,-49,RA+'potted_monstera'); s(35,166,-49,CF+'potted_pothos[facing=north]')
def seaside():
    """Coral Cove: the foot of the lighthouse, the hold of the old ship, the hall under water"""
    L_=RA+'hurricane_lantern[hanging=%s,lit=true]'
    # the lighthouse: Keeper Fenn's stores, his chart table and his radio
    T=Abs('lighthouse'); s,d=T.s,T.d
    s(-119,68,-176,RA+'ship_anchor[facing=south]'); s(-118,68,-176,RA+'rope_coil'); s(-117,68,-176,RA+'steel_drum'); s(-116,68,-176,RA+'steel_drum'); s(-120,68,-176,RA+'wooden_crate[facing=south,open=false]'); s(-116,69,-176,RA+'life_ring[facing=south]')
    s(-114,68,-174,RA+'oar[facing=west]'); s(-114,68,-173,RA+'chart_table[facing=west]'); s(-114,68,-172,RA+'wooden_crate[facing=west,open=false]'); s(-114,69,-172,RA+'expedition_radio[facing=west]'); s(-114,68,-171,RA+'wooden_crate[facing=west,open=false]'); s(-114,69,-171,L_%'false'); s(-114,68,-170,'barrel[facing=up,open=false]',goods([('cod',32),('salmon',32),('torch',64),('bread',16)])); s(-114,69,-170,RA+'conch_shell[facing=west]')
    s(-114,70,-172,RA+'fish_trophy[facing=west]'); s(-114,70,-173,RA+'wanted_poster[facing=west]'); s(-115,68,-169,RA+'wicker_basket[facing=west,open=false]')
    s(-116,68,-174,RA+'driftwood_table'); s(-116,69,-174,RA+'rum_bottles[bottles=2,facing=south]'); s(-116,68,-173,RA+'driftwood_chair[facing=north]'); s(-117,68,-174,RA+'driftwood_chair[facing=east]'); s(-116,68,-171,RA+'rope_rug')
    # the hold: cargo on both sides, room to walk in the middle
    T=Abs('hold'); s,d=T.s,T.d
    s(-110,60,-134,'barrel[facing=up,open=false]'); s(-110,60,-133,RA+'wooden_crate[facing=east,open=false]'); s(-110,61,-133,RA+'rope_coil'); s(-110,60,-132,'barrel[facing=east,open=false]'); s(-110,61,-134,L_%'false')
    s(-110,60,-131,RA+'treasure_chest[facing=east,open=false]',goods([('gold_ingot',12),('raft:pearl',6),('raft:seashell',16),('emerald',8),('map',1)])); s(-110,60,-130,RA+'gold_coin_pile[layers=5]')
    s(-104,60,-134,RA+'powder_keg'); s(-104,60,-133,RA+'powder_keg'); s(-104,60,-132,RA+'wooden_crate[facing=west,open=false]'); s(-104,61,-132,RA+'rum_bottles[bottles=3,facing=west]'); s(-104,60,-131,'barrel[facing=up,open=false]'); s(-104,60,-130,RA+'wicker_basket[facing=west,open=false]'); s(-104,61,-131,L_%'false'); s(-107,60,-133,RA+'rope_rug')
    # the hall under water: a giant clam in the middle, two tables, armchairs at the glass
    T=Abs('dome'); s,d=T.s,T.d
    s(-153,53,-186,RA+'chiseled_tidestone'); s(-153,54,-186,RA+'giant_clam[facing=south,open=true,pearl=true,waterlogged=false]')
    for x,z in((-154,-187),(-152,-187),(-154,-185),(-152,-185)): s(x,53,z,RA+'jelly_lamp[hanging=false]')
    for x,z in((-153,-187),(-153,-185)): s(x,53,z,RA+'coral_vase')
    for cx in(-157,-148):
        s(cx,53,-184,RA+'driftwood_table'); s(cx,54,-184,RA+'shell_candle[lit=true]'); s(cx-1,53,-184,RA+'driftwood_chair[facing=east]'); s(cx+1,53,-184,RA+'driftwood_chair[facing=west]'); s(cx,53,-185,RA+'driftwood_chair[facing=south]')
    for z in(-188,-187): s(-146,53,z,RA+'rattan_armchair[facing=west]')
    s(-146,53,-186,RA+'seashell_lamp'); s(-147,53,-187,RA+'woven_rug'); s(-158,53,-188,RA+'potted_monstera'); s(-158,53,-187,RA+'cushion_blue'); s(-158,53,-186,RA+'cushion_yellow'); s(-157,53,-187,RA+'woven_rug')
    for x,z in((-158,-182),(-147,-182),(-146,-189),(-158,-189)): s(x,53,z,RA+'potted_palm_sapling')
def treehouses():
    """the four huts in the giant trees of the Wild Island: a ranger, a herbalist, a bird watcher and a nest full of cushions"""
    def drop(T,x,z,y,q,n=0):
        """something that hangs from the thatch above this cell, n links of chain above it"""
        t=next((v for v in range(y+2,y+18) if get(x,v,z)),None)
        if t is None or t-1<y+3: HIT.append((T.n,(x,y,z),'no roof',t)); return
        n=min(n,t-1-(y+3))
        T.s(x,t-1-n,z,q)
        for v in range(t-n,t): T.s(x,v,z,'iron_chain[axis=y]')
    PL=RA+'hanging_planter'
    # The Ranger: hammock, gear, a kitchen corner, table for three
    T=Abs('ranger'); s,d=T.s,T.d; cx,cz,y=-166,64,221
    s(-172,y,65,RA+'hammock[facing=north,part=foot,occupied=false]'); s(-172,y,64,RA+'hammock[facing=north,part=head,occupied=false]'); s(-172,y,63,RA+'driftwood_table'); s(-172,y+1,63,RA+'seashell_lamp'); s(-171,y,64,RA+'woven_rug'); s(-171,y,65,RA+'woven_rug'); T.frame(-172,y+3,64,'east','filled_map')
    for x in(-167,-166): s(x,y,60,CF+'spruce_table')
    s(-168,y,60,CF+'spruce_chair[facing=east]'); s(-165,y,60,CF+'spruce_chair[facing=west]'); s(-167,y,59,CF+'spruce_chair[facing=south]'); s(-167,y+1,60,FD+'apple_pie[bites=1,facing=south]'); s(-166,y+1,60,BY+'lamp_candelabra_orange[facing=south,hanging=false,on=true]'); s(-166,y+1,58,MV+'small_book_pile[facing=south]')
    s(-161,y,60,FD+'stove[facing=west,lit=true]'); s(-161,y+1,60,FD+'cooking_pot[facing=west,support=none]'); T.mf(-161,y,61,'spruce','drawer_counter','west'); s(-161,y+1,61,FD+'cutting_board[facing=west]'); T.shelf(-161,y+2,61,'west','spruce',('bread','bowl','farmersdelight:hot_cocoa')); s(-162,y,59,FD+'carrot_crate'); s(-160,y+1,62,'potted_fern')
    d(-160,y,65,'west','coat_stand_spruce'); s(-160,y+1,66,MV+'large_book_pile[facing=west]'); s(-161,y,67,'bookshelf'); s(-161,y+1,67,'lantern[hanging=false]'); d(-161,y,68,'west','armchair_leather_brown'); s(-162,y,68,RA+'rope_rug'); s(-162,y,69,RA+'potted_monstera')
    stand(-171,y,68,'east','archers:ranger_armor','archers:composite_longbow'); s(-171,y,67,'barrel[facing=up,open=false]',goods([('arrow',64),('spectral_arrow',32),('lead',2),('name_tag',1)])); s(-171,y+1,67,RA+'conch_shell[facing=east]'); s(-170,y,69,'hay_block[axis=x]'); s(-170,y+1,69,'target'); s(-172,y+1,66,'lantern[hanging=false]')
    for x,z in((-171,61),(-161,63),(-168,70),(-164,58)): drop(T,x,z,y,PL,2)
    T.text(-166,y+2.45,72,'south','The Ranger','#ffd76a',.8); T.text(-158,y+2.45,64,'east','The Ranger','#ffd76a',.8)
    # The Herbalist: bundles on every post, a brewing stand, pots and baskets, moss on the floor
    T=Abs('herbalist'); s,d=T.s,T.d; cx,cz,y=-141,53,218
    s(-141,y+1,49,'brewing_stand[has_bottle_0=true,has_bottle_1=true,has_bottle_2=false]'); s(-142,y,49,'water_cauldron[level=2]'); s(-140,y,49,RA+'potted_aloe_vera'); s(-139,y+1,50,'potted_red_mushroom'); s(-144,y,50,'composter[level=5]'); s(-138,y,50,'potted_fern')
    for x,z,f in((-142,49,'south'),(-140,49,'south'),(-144,51,'east'),(-144,55,'east'),(-138,51,'west'),(-138,55,'west'),(-142,57,'north'),(-140,57,'north')): s(x,y+2,z,MV+('hanging_herbal_bundles' if (x+z)%2 else 'hanging_herbal_bundle')+f'[facing={f}]')
    s(-145,y,52,RA+'wicker_basket[facing=east,open=true]'); s(-145,y,54,RA+'wicker_basket[facing=east,open=false]'); s(-145,y+1,54,'potted_allium'); s(-137,y,53,RA+'driftwood_table'); s(-137,y+1,53,MV+'large_book_pile[facing=west]'); s(-137,y+1,54,'purple_candle[candles=3,lit=true]')
    s(-143,y+1,56,'lantern[hanging=false]'); s(-144,y,56,'potted_flowering_azalea_bush'); s(-138,y,56,RA+'potted_tropical_fern'); s(-138,y,55,RA+'cushion_green'); s(-144,y,55,RA+'cushion_yellow')
    T.circle(cx,cz,3.4,y,lambda q,x,z:'moss_carpet' if (x*7+z*13)%5 else None,skip={(-144,53),(-141,56)})
    for x,z in((-143,51),(-139,55)): drop(T,x,z,y,PL,3)
    T.text(-147,y+2.45,53,'west','The Herbalist','#a8e6a1',.7); T.text(-141,y+2.45,59,'south','The Herbalist','#a8e6a1',.7)
    # The Bird Watcher: spyglass at the window, a desk, field notes on a lectern
    T=Abs('birds'); s,d=T.s,T.d; cx,cz,y=-144,82,224
    s(-139,y,81,RA+'spyglass_stand[facing=east]'); d(-140,y,81,'east','stool_1_spruce'); T.shelf(-139,y+2,82,'west','spruce',('feather','spyglass','egg')); s(-139,y+1,83,'cratedelight:egg_crate')
    T.mf(-143,y,87,'spruce','desk','north'); T.mf(-142,y,87,'spruce','covered_desk','north'); s(-142,y,86,CF+'spruce_chair[facing=south]'); d(-142,y+1,87,'north','table_lamp_white_on'); s(-143,y+1,87,MV+'small_book_pile[facing=north]'); T.frame(-144,y+2,87,'north','spyglass'); s(-141,y+1,86,'potted_cornflower')
    s(-146,y,87,'lectern[facing=north,has_book=true]',book_('Field Notes','The Bird Watcher',['Field notes\n\nThe big cage south of here: four parrots, three song birds, four butterflies. They sing best in the morning.','Squirrels: three.\n\nBrown, red and grey. They are shy, so walk slowly.','Outside the cages: capybaras in one paddock, zebras in the other.\n\nThe capybaras are never in a hurry.','Far from here I have seen gulls and otters at Coral Cove, dragonflies at the End Spire and crows over Hollow Hill.\n\nThe crows saw me first.']))
    s(-147,y+1,78,MV+'large_book_pile[facing=south]'); s(-148,y,79,RA+'cushion_blue'); s(-149,y,80,RA+'potted_tropical_orchid'); s(-141,y+1,78,'lantern[hanging=false]'); s(-149,y,83,RA+'wicker_basket[facing=east,open=false]'); s(-148,y,85,RA+'cushion_white'); s(-147,y+1,86,'potted_oxeye_daisy')
    T.circle(cx,cz,3.6,y,lambda q,x,z:('light_blue' if (x+z)%2 else 'white')+'_carpet',skip={(-148,82),(-144,78)})
    for x,z in((-147,79),(-141,85),(-141,79)): drop(T,x,z,y,PL,2)
    T.text(-144,y+2.45,75,'north','The Bird Watcher','#8fe8ff',.8); T.text(-151,y+2.45,82,'west','The Bird Watcher','#8fe8ff',.8)
    # The Dreamers' Nest: hammock, cushions, plush toys and coloured lights
    T=Abs('nest'); s,d=T.s,T.d; cx,cz,y=-170,97,215
    s(-173,y,99,RA+'hammock[facing=south,part=foot,occupied=false]'); s(-173,y,100,RA+'hammock[facing=south,part=head,occupied=false]')
    for x,z,c in((-167,95,'red'),(-167,94,'blue'),(-166,96,'yellow'),(-166,98,'green'),(-167,99,'white'),(-167,100,'red'),(-173,95,'blue'),(-173,94,'yellow')): s(x,y,z,RA+f'cushion_{c}')
    T.x(-172,y,94,'air',only=('crafting_table',)); T.x(-168,y,100,'air',only=('cartography_table',))   # they closed the way round the trunk
    s(-171,y,93,MV+'cat_plushie[facing=south]'); s(-169,y,93,TC+'pebble_golem_plush'); s(-174,y+1,98,'naturalist:plush_bear[facing=east]'); s(-170,y+1,101,TC+'jungle_dragon_plush'); s(-174,y,97,TC+'hex_toad_plush'); s(-171,y,101,TC+'void_kitten_plush'); s(-169,y,101,TC+'frost_penguin_plush')
    for x,z,f in [(x,93,'south') for x in(-171,-170,-169)]+[(x,101,'north') for x in(-171,-170,-169)]+[(-174,z,'east') for z in(96,97,98)]+[(-166,z,'west') for z in(96,97,98)]: s(x,y+3,z,RA+f'string_lights_colorful[facing={f}]')
    T.circle(cx,cz,3.4,y,lambda q,x,z:('magenta' if (x+z)%2 else 'purple')+'_carpet',skip={(-167,97),(-170,94)})
    for x,z in((-172,95),(-168,99)): drop(T,x,z,y,PL,3)
    T.text(-170,y+2.45,91,'north',"The Dreamers’ Nest",'#ff9ff3',.7); T.text(-164,y+2.45,97,'east',"The Dreamers’ Nest",'#ff9ff3',.7)
# ------------------------------------------------------------------------------------------------ the four round cellars below the towers of the Citadel
def kit_(name_,L):
    """contents of a barrel with a name; an entry is (item, count) or (potion:kind, bottles)"""
    out=[]
    for i,c in L:
        if i.startswith('potion:'): out+=['id:"minecraft:potion",count:1,components:{"minecraft:potion_contents":{potion:"minecraft:%s"}}'%i[7:]]*c
        else: out.append('id:"%s",count:%d'%(i if ':' in i else 'minecraft:'+i,c))
    assert len(out)<=27,(name_,len(out)); return '{CustomName:"%s",Items:[%s]}'%(name_,','.join('{Slot:%db,%s}'%(k,q) for k,q in enumerate(out)))
def flat(x,y,z,look,comps,sx,sy):
    """text that lies on a table; look = where somebody who reads it looks"""
    yaw={'north':0,'east':90,'south':180,'west':270}[look]
    ent('minecraft:text_display',x,y,z,'{Tags:["dcbase"],billboard:"fixed",background:0,line_width:400,brightness:{sky:15,block:15},Rotation:[%df,0f],transformation:{left_rotation:[-0.7071f,0f,0f,0.7071f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[%.3ff,%.3ff,1f]},text:{text:"",extra:[%s]}}'%(yaw,sx,sy,comps))
def cellars():
    """below the four towers: where the passages of the vault end at the elevators. All four look the same seen from the passage (in front on the left)"""
    def lob(k,f,label): return Home(CX_+24*(1 if 'E' in k else -1),140,CZ_+24*(1 if 'S' in k else -1),f,label)
    CX_,CZ_=60,-30; LAN='lantern[hanging=true,waterlogged=false]'
    # ---- south-east, below the pet parlour: wine, cider and cheese
    H=lob('SE','west','wine cellar'); s,d=H.s,H.d
    for v,i in((1,'wine'),(2,'beer'),(3,'mead')): s(-1,v,4,'barrel[facing={f},open=false]',kit_(i.capitalize(),[('croptopia:'+i,64)]*3))
    for v,i in((1,'grape_juice'),(2,'apple_juice'),(3,'cheese')): s(2,v,4,'barrel[facing={f},open=false]',kit_(i.replace('_',' ').capitalize(),[('croptopia:'+i,64)]*2))
    for u in(0,1): d(u,1,4,'f','wine_cabinet_1_spruce'); d(u,2,4,'f','wine_cabinet_2_spruce')
    s(0,3,4,RA+'rum_bottles[bottles=3,facing={f}]'); s(1,3,4,BY+'lamp_candelabra_red[facing={f},hanging=false,on=true]')
    for w in(2,1,0,-1):
        for v in(1,2): s(4,v,w,'barrel[facing={l},open=false]')
    for w in(1,0): s(4,3,w,'barrel[facing={l},open=false]')
    s(4,3,2,'lantern[hanging=false]'); s(4,3,-1,'cobweb')
    s(-3,1,2,CF+'spruce_table'); s(-3,2,2,RA+'rum_bottles[bottles=2,facing={r}]'); chair(H,-3,1,3,'f'); chair(H,-3,1,1,'b'); chair(H,-2,1,2,'l'); s(-2,1,3,'barrel[facing=up,open=false]'); s(-2,2,3,T_+'sake_bottle')
    s(-4,1,1,CR+'apple_crate'); s(-4,1,0,CR+'berry_crate'); s(-4,2,1,CR+'glowberry_crate')
    s(3,1,-3,CR+'potato_crate'); s(3,2,-3,FD+'onion_crate'); s(3,1,-2,FD+'tomato_crate'); s(2,1,-3,CR+'cocoabeans_bag'); s(1,1,-4,CR+'sugar_bag'); s(0,1,-4,'barrel[facing=up,open=false]'); s(0,2,-4,'lantern[hanging=false]')
    for u,w,x in((-3,3,'f'),(3,3,'f'),(-4,0,'r')): s(u,3,w,MV+'hanging_herbal_bundles[facing={%s}]'%x)
    for u,w in((-2,1),(2,1),(1,-3)): H.lamp(u,4,w)
    for q in((-3,5,3),(3,5,3),(3,5,-3)): s(*q,'cobweb')
    s(3,1,3,RA+'wooden_crate[facing={f},open=false]'); s(3,2,3,FD+'cabbage_crate')
    H.text(.0,4.25,4,'f','The Wine Cellar','#ffd76a',.8)
    # ---- north-west, below the lounge: the game room
    H=lob('NW','east','game room'); s,d=H.s,H.d
    for u,k in((-1,'drawer'),(0,'double_drawer'),(1,'double_drawer'),(2,'drawer')): H.mf(u,1,4,'dark_oak',k,'f')
    d(0,3,4,'f','tv_wall_large_sports_flipbook'); s(-1,2,4,TC+'mimic_plush'); s(2,2,4,CF+'potted_pothos[facing={f}]')
    for u,c in((-1,'cyan'),(2,'pink')):
        for v in(3,4): s(u,v,4,RA+f'neon_tube_{c}[axis=y]')
    d(-1,1,2,'b','armchair_blue'); d(1,1,2,'b','armchair_blue'); H.rug(-1,1,2,1,3,'blue_carpet')
    H.mf(-3,1,3,'dark_oak','drawer','f'); d(-3,2,3,'f','crt_tv_game_2_flipbook'); s(-3,1,1,RA+'cushion_blue'); s(-4,1,1,RA+'cushion_yellow'); s(-2,1,3,TC+'toy_box'); s(-4,1,0,'note_block')
    for u,v,w,x,i in((-4,3,1,'r','immersive_melodies:lute'),(-4,3,0,'r','immersive_melodies:trumpet'),(-3,4,3,'f','immersive_melodies:handpan'),(4,3,2,'l','music_disc_pigstep'),(4,3,1,'l','music_disc_cat'),(4,3,0,'l','music_disc_creator'),(0,3,-4,'b','croptopia:popcorn')): H.frame(u,v,w,x,i)
    chair(H,4,1,2,'f','dark_oak'); s(4,1,1,CF+'dark_oak_table'); chair(H,4,1,0,'b','dark_oak')
    X=H.F.p(4,2,1); L=['{text:"\u2588",color:"%s"}'%('#ecd8b4' if (i+j)%2==0 else '#8a5a3a') for j in range(8) for i in range(8)]; look=H.dir('b'); o=D4[look]
    BO=','.join(q if (k+1)%8 or k==63 else q.replace('\u2588"','\u2588\\n"') for k,q in enumerate(L)); h=.40
    flat(X[0]+.5-o[0]*h,X[1]+.012,X[2]+.5-o[1]*h,look,BO,.43,.40)
    W_=' '.join('\u265c\u265e\u265d\u265b\u265a\u265d\u265e\u265c'); P_=' '.join('\u265f'*8)      # a piece and a space are 8 px wide, a square of the board is 9: hence the wider scale (.43*9/8)
    flat(X[0]+.5-o[0]*h,X[1]+.022,X[2]+.5-o[1]*h,look,'{text:"%s\\n%s\\n\\n\\n\\n\\n",color:"#141014"},{text:"%s\\n%s",color:"#ffffff"}'%(W_,P_,P_,W_),.484,.40)
    H.x(3,2,-4,'target',only=('deepslate','tiles_medium')); s(4,1,-1,'barrel[facing=up,open=false]',kit_('Darts',[('snowball',16)]*4+[('bow',1),('arrow',64)])); H.text(3,3.1,-3,'b','Bullseye!','#ff9a6a',.42,off=.47)
    d(1,1,-4,'b','fridge_small_blue'); H.mf(0,1,-4,'dark_oak','counter','b'); d(0,2,-4,'b','blender_blue')
    s(3,1,3,SD+'dark_oak_drawer_with_books[facing={f},open=false]'); s(3,2,3,'red_candle[candles=3,lit=true]')
    H.text(.5,5.15,4,'f','The Game Room','#8fd8ff',.7)
    # ---- north-east, below the alchemist: a grotto of crystals in the colours of the rainbow
    H=lob('NE','south','crystal grotto'); s,d=H.s,H.d
    def cr(u,v,w,n,face='floor',look='f'):
        q=B.get(MV+n)
        if q is None: HIT.append((H.n,(u,v,w),'NO SUCH BLOCK',n)); return
        k=','.join(a for a in('face='+face if 'face' in q['p'] else '','facing={%s}'%look if 'facing' in q['p'] else '','waterlogged=false' if 'waterlogged' in q['p'] else '') if a); s(u,v,w,MV+n+('[%s]'%k if k else ''))
    RING=((-4,0,'r','rubellite',1),(-4,1,'r','rubellite',2),(-3,2,'r','ametrine',0),(-3,3,'f','ametrine',2),(-2,3,'f','citrine',0),(-1,4,'f','citrine',2),(0,4,'f','emerald',1),(1,4,'f','emerald',2),(2,4,'f','aquamarine',1),(3,3,'f','aquamarine',2),(3,2,'l','diamond',0),(4,2,'l','diamond',2),(4,1,'l','lapis',1),(4,0,'l','lapis',2),(4,-1,'l','ender_amethyst',1),(3,-2,'l','ender_amethyst',0),(3,-3,'b','ender_amethyst',2),(2,-3,'b','quartz',0),(1,-4,'b','quartz',2),(0,-4,'b','quartz',1))
    CRY=dict(lapis='lapis_lazuli_crystal',quartz='clear_quartz_crystal'); BLO=dict(ender_amethyst='ender_amethyst_block',aquamarine='aquamarine_crystal_block'); COLU=dict(citrine='citrine_columns',emerald='emerald_columns',ender_amethyst='ender_amethyst_columns',quartz='quartz_columns')
    for u,w,x,c,n in RING:
        blo=BLO.get(c,c+'_crystal_block'); cry=CRY.get(c,c+'_crystal')
        for v in range(1,n+1): cr(u,v,w,blo if v<n or n==1 else c+'_crystal_lamp',look=x)
        cr(u,n+1,w,cry if n else COLU.get(c,c+'_crystal_columns'),look=x)
        if n==2 and get(*H.F.p(u,4,w))==0:
            o={'f':(0,1),'b':(0,-1),'l':(1,0),'r':(-1,0)}[x]
            if B[name(H.F.get(u+o[0],4,w+o[1]) or 'air')]['full']: cr(u,4,w,{'lapis':'lapis_lazuli_druse'}.get(c,c+'_druse'),'wall',x)
    s(-2,1,2,CF+'dark_oak_table'); s(-2,2,2,MV+'crystal_ball[facing={f}]'); d(2,1,2,'l','armchair_purple')
    for u,w,c in((-2,0,'rubellite_star_ball'),(0,2,'emerald_crystal_star_ball'),(2,0,'diamond_crystal_star_ball'),(0,-2,'ender_amethyst_star_ball')): cr(u,6,w,c)
    H.text(.5,5.1,4,'f','The Crystal Grotto','#e3b0ff',.7)
    # ---- south-west, below the workshop: four outfits with a packed barrel each
    H=lob('SW','north','expedition room'); s,d=H.s,H.d
    def out(u,w,x,armor,main,off,bu,bw,title,c,L):
        X=H.F.p(u,1,w)
        if get(*X): HIT.append((H.n,(u,1,w),name(get(*X)),'armour stand'))
        stand(*X,H.dir(x),armor,main,off); s(bu,1,bw,'barrel[facing={%s},open=false]'%x,kit_(title+' kit',L)); H.text((u+bu)/2,3.25,(w+bw)/2,x,title,c,.55)
    M='minecraft:'
    out(-4,1,'r',['raft:diving_helmet','raft:wetsuit',None,'raft:flippers'],'raft:harpoon_gun',None,-4,0,'The Sea','#7fd4ff',[('potion:long_water_breathing',3),('potion:long_night_vision',2),('raft:oxygen_tank',1),('raft:harpoon',16),('cooked_cod',32),('sponge',4),('torch',32),('raft:rope',16)])
    out(-3,3,'f',[M+'iron_helmet',M+'chainmail_chestplate',M+'iron_leggings',M+'iron_boots'],M+'diamond_pickaxe',M+'lantern',-2,3,'The Deep','#c9c2ff',[('torch',64),('torch',64),('ladder',64),('cobbled_deepslate',64),('iron_pickaxe',1),('iron_pickaxe',1),('water_bucket',1),('cooked_beef',32),('potion:long_night_vision',2),('waystones:warp_scroll',1)])
    out(0,4,'f',[M+'golden_helmet',M+'netherite_chestplate',M+'netherite_leggings',M+'netherite_boots'],M+'crossbow',M+'shield',-1,4,'The Nether','#ff9a5a',[('obsidian',14),('flint_and_steel',1),('potion:long_fire_resistance',4),('gold_ingot',32),('golden_carrot',32),('cobblestone',64),('arrow',64),('ender_pearl',16),('bucket',1)])
    out(2,4,'f',[M+'carved_pumpkin',M+'elytra',M+'diamond_leggings',M+'diamond_boots'],M+'bow',M+'ender_pearl',1,4,'The End','#e8dfa0',[('ender_eye',12),('ender_pearl',16),('ender_pearl',16),('potion:long_slow_falling',4),('arrow',64),('arrow',64),('cobblestone',64),('golden_apple',4),('glass_bottle',16),('firework_rocket',32),('water_bucket',1)])
    s(3,1,3,'cartography_table'); s(4,1,2,RA+'chart_table[facing={l}]'); s(4,1,1,CF+'spruce_table'); s(4,2,1,RA+'expedition_radio[facing={l}]'); s(4,1,0,SD+'spruce_drawer_with_books[facing={l},open=false]'); s(4,2,0,'lantern[hanging=false]'); chair(H,3,1,1,'r')
    for w,i in((2,'map'),(1,'compass'),(0,'spyglass')): H.frame(4,3,w,'l',i)
    d(4,1,-1,'l','coat_stand_spruce'); s(3,1,-2,'travelersbackpack:standard[facing={l}]'); s(3,1,-3,'travelersbackpack:nether[facing={b}]'); s(2,1,-3,'travelersbackpack:end[facing={b}]'); s(1,1,-4,RA+'wooden_crate[facing={b},open=false]'); s(1,2,-4,RA+'rope_coil'); s(0,1,-4,'barrel[facing=up,open=false]'); s(0,2,-4,RA+'hurricane_lantern[hanging=false,lit=true]')
    s(3,2,3,'red_candle[candles=2,lit=true]'); s(-2,2,3,MV+'small_book_pile[facing={f}]')
    for u,w in((-2,1),(2,1),(1,-3)): H.lamp(u,4,w,RA+'hurricane_lantern[hanging=true,lit=true]')
    H.text(.5,4.35,4,'f','The Expedition Room','#ffd76a',.7); H.text(.5,4.08,4,'f','Pack your bags','#ffffff',.42,bold=False)
def build(tav=True):
    global NEW
    NEW=kit.V.copy()     # as it stands now
    tavern()
    for f in(bakery,knits,frost,candlemaker,lodge,toymaker,icefisher,tower,citadel,cellars,seaside,treehouses): f()
    for b in((20,140,140,50,162,170),(40,170,-222,116,196,-156),(-58,186,74,-36,232,94),(28,139,-62,92,148,2)):     # only what is new gets connected; panes and fences that stood there stay as they are
        c=kit.V[b[1]-32:b[4]-31,b[2]+248:b[5]+249,b[0]+272:b[3]+273]; mine=NEW[b[1]-32:b[4]-31,b[2]+248:b[5]+249,b[0]+272:b[3]+273]; a=c.copy(); connect(b); m=(a!=c)&(mine==a); c[m]=a[m]
    import stuff; stuff.fill()     # what lies in the barrels, cupboards and shelves of the whole base
    print('in the way:',len(HIT)); [print('  ',*h) for h in HIT[:80]]; print('taken away:',dict(GONE))
