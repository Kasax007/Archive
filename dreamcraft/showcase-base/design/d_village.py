"""'Marketstead': the village of craftsmen and traders on its own isle. Every house front uses other blocks of the building mods,
33 traders (every profession of the pack) sell over their counters, the rooms above are a walk-through furniture show"""
import math, random, json
import numpy as np
import kit, rooms
from kit import *; from land import *; from arch import *; from props import *; from rooms import *
from house import Fr, house, style, fam, TUDOR
CX,CZ,GY=-98,-196,172
NAMED={v:k for k,v in D4.items()}; YAW={'south':0,'west':90,'north':180,'east':-90}
STEM={'crimson':'crimson_stem','warped':'warped_stem','bamboo':'bamboo_block'}
def LOG(w,ax,strip=True): return f"{'stripped_' if strip else ''}{STEM.get(w,w+'_log')}[axis={ax}]"
def MF(w,kind,front,**k):
    """Macaw's furniture so that its front looks to the side front"""
    w='jungle' if w=='bamboo' else w; f=front if kind in('chair','striped_chair') else OPP[front] if 'counter' in kind or 'cabinet' in kind or 'sink' in kind else CCW[front]
    return st(f'mcwfurnitures:{w}_{kind}',facing=f,**k)
# ---------------------------------------------------------------- traders: profession, workstation, caption, offers 'buy*n>sell*n'
E_='emerald'
T_=dict(
 armorer=('armorer','blast_furnace[facing={f}]','Armorer','coal*15>E*1;iron_ingot*4>E*1;E*9>shield*1;E*18>diamond_helmet*1;E*28>diamond_chestplate*1'),
 weaponsmith=('weaponsmith','grindstone[face=floor,facing={f}]','Weaponsmith','coal*15>E*1;flint*24>E*1;E*7>iron_axe*1;E*24>diamond_sword*1;E*30>diamond_axe*1'),
 toolsmith=('toolsmith','smithing_table','Toolsmith','iron_ingot*4>E*1;diamond*1>E*1;E*36>bell*1;E*13>diamond_shovel*1;E*18>diamond_pickaxe*1'),
 mason=('mason','stonecutter[facing={f}]','Mason','clay_ball*10>E*1;stone*20>E*1;E*1>chiseled_stone_bricks*4;E*1>white_terracotta*2;E*1>quartz_block*1'),
 librarian=('librarian','lectern[facing={f}]','Librarian','paper*24>E*1;book*4>E*1;E*9>bookshelf*1;E*1>lantern*1;E*20>name_tag*1'),
 cartographer=('cartographer','cartography_table','Cartographer','paper*24>E*1;glass_pane*11>E*1;E*7>map*1;E*7>item_frame*1;E*8>globe_banner_pattern*1'),
 shepherd=('shepherd','loom[facing={f}]','Shepherd','white_wool*18>E*1;E*1>white_wool*1;E*3>white_bed*1;E*3>white_banner*1;E*2>painting*3'),
 woodworker=('morevillagers:woodworker','morevillagers:woodworking_table','Woodworker','oak_log*16>E*1;stick*32>E*1;E*1>cherry_log*8;E*1>pale_oak_log*8;E*12>mending_book*0'),
 cleric=('cleric','brewing_stand','Cleric','rotten_flesh*32>E*1;gold_ingot*3>E*1;E*1>redstone*2;E*4>glowstone*1;E*5>ender_pearl*1'),
 enderian=('morevillagers:enderian','morevillagers:purpur_altar','Enderian','ender_pearl*4>E*1;chorus_fruit*8>E*1;E*2>end_stone*8;E*3>purpur_block*8;E*12>end_crystal*1'),
 fisherman=('fisherman','barrel[facing=up]','Fisherman','string*20>E*1;cod*15>E*1;salmon*13>E*1;E*3>cod_bucket*1;E*8>fishing_rod*1'),
 oceanographer=('morevillagers:oceanographer','morevillagers:oceanography_table','Oceanographer','kelp*32>E*1;sea_pickle*8>E*1;E*2>tube_coral_block*2;E*4>prismarine*8;E*16>heart_of_the_sea*1'),
 farmer=('farmer','composter[level=8]','Farmer','wheat*20>E*1;potato*26>E*1;pumpkin*6>E*1;E*1>bread*6;E*3>golden_carrot*3'),
 florist=('morevillagers:florist','morevillagers:gardening_table','Florist','bone_meal*24>E*1;dandelion*16>E*1;E*1>sunflower*4;E*1>peony*4;E*6>spore_blossom*1'),
 butcher=('butcher','smoker[facing={f}]','Butcher','chicken*14>E*1;porkchop*7>E*1;sweet_berries*10>E*1;E*1>cooked_porkchop*5;E*1>cooked_chicken*8'),
 leatherworker=('leatherworker','water_cauldron[level=3]','Leatherworker','leather*6>E*1;rabbit_hide*9>E*1;E*6>saddle*1;E*4>leather_horse_armor*1;E*3>leather_boots*1'),
 fletcher=('fletcher','fletching_table','Fletcher','stick*32>E*1;feather*24>E*1;E*1>arrow*16;E*8>bow*1;E*12>crossbow*1'),
 hunter=('morevillagers:hunter','morevillagers:hunting_post','Hunter','bone*16>E*1;spider_eye*8>E*1;E*4>goat_horn*1;E*3>lead*2;E*6>spectral_arrow*8'),
 netherian=('morevillagers:netherian','morevillagers:decayed_workbench','Netherian','nether_wart*22>E*1;blaze_rod*2>E*1;E*2>magma_block*8;E*3>glowstone*4;E*18>netherite_scrap*1'),
 engineer=('morevillagers:engineer','morevillagers:blueprint_table','Engineer','redstone*32>E*1;iron_ingot*6>E*1;E*2>piston*2;E*3>observer*2;E*4>hopper*1'),
 miner=('morevillagers:miner','morevillagers:mining_bench','Miner','raw_iron*8>E*1;raw_gold*5>E*1;E*1>torch*16;E*2>rail*16;E*6>minecart*1'),
 end_trader=('betterend:end_trader','betterend:end_stone_smelter[facing={f}]','End Trader','end_stone*32>E*1;shulker_shell*1>E*4;E*3>end_rod*4;E*14>dragon_breath*2;E*24>elytra*0'),
 chef=('chefsdelight:chef','farmersdelight:stove[facing={f},lit=true]','Chef','beef*10>E*1;tomato_seeds*0>E*1;E*2>farmersdelight:beef_stew*1;E*2>farmersdelight:roasted_mutton_chops*1;E*4>farmersdelight:steak_and_potatoes*2'),
 cook=('chefsdelight:cook','farmersdelight:cooking_pot[facing={f}]','Cook','carrot*22>E*1;egg*16>E*1;E*1>farmersdelight:vegetable_soup*1;E*2>farmersdelight:apple_pie*1;E*3>farmersdelight:honey_glazed_ham*1'),
 beekeeper=('friendsandfoes:beekeeper','beehive[facing={f}]','Beekeeper','glass_bottle*16>E*1;honeycomb*12>E*1;E*2>honey_bottle*3;E*2>candle*4;E*4>honey_block*2'),
 botanist=('beautify:botanist','beautify:botanist_workbench[facing={f}]','Botanist','moss_block*16>E*1;vine*16>E*1;E*2>flowering_azalea*2;E*1>big_dripleaf*3;E*3>glow_lichen*8'),
 jeweler=('jewelry:jeweler','jewelry:jewelers_kit[facing={f}]','Jeweler','gold_ingot*4>E*1;amethyst_shard*12>E*1;E*6>jewelry:gold_ring*1;E*20>jewelry:ruby_ring*1;E*24>jewelry:diamond_ring*1'),
 archeologist=('betterarcheology:archeologist','betterarcheology:archeology_table','Archeologist','brush*1>E*1;brick*16>E*1;E*4>decorated_pot*1;E*3>suspicious_gravel*1;E*8>angler_pottery_sherd*1'),
 wizard=('wizards:wizard_merchant','runes:crafting_altar','Wizard','lapis_lazuli*12>E*1;amethyst_shard*8>E*1;E*2>runes:fire_stone*8;E*2>runes:frost_stone*8;E*2>runes:arcane_stone*8'),
 monk=('paladins:monk','paladins:monk_workbench[facing={f}]','Monk','white_candle*8>E*1;gold_nugget*24>E*1;E*2>runes:healing_stone*8;E*4>golden_apple*1;E*10>paladins:iron_mace*1'),
 archery=('archers:archery_artisan','archers:archers_workbench[facing={f}]','Archery Artisan','feather*20>E*1;string*16>E*1;E*1>arrow*20;E*10>archers:composite_longbow*1;E*9>bow*1'),
 arms=('rogues:arms_merchant','rogues:arms_workbench[facing={f}]','Arms Merchant','iron_ingot*5>E*1;leather*6>E*1;E*8>rogues:iron_dagger*1;E*9>rogues:iron_sickle*1;E*10>rogues:iron_glaive*1'),
 electrician=('energizedpower:electrician','energizedpower:basic_machine_frame','Electrician','copper_ingot*12>E*1;redstone*24>E*1;E*4>energizedpower:basic_circuit*1;E*8>energizedpower:basic_machine_frame*1;E*3>energizedpower:copper_wire*4'))
IDS=set(json.load(open(kit.BASE+'/items.json'))); MISS=set()
def offers(t):
    o=[]
    for q in t.split(';'):
        a,b=[[p.split('*')[0],int(p.split('*')[1])] for p in q.split('>')]
        if not a[1] or not b[1]: continue
        for p in(a,b): p[0]=E_ if p[0]=='E' else p[0]; p[0]=p[0] if ':' in p[0] else 'minecraft:'+p[0]
        if a[0] not in IDS or b[0] not in IDS: MISS.update(p[0] for p in(a,b) if p[0] not in IDS); continue
        o.append('{buy:{id:"%s",count:%d},sell:{id:"%s",count:%d},maxUses:16,uses:0,rewardExp:1b,xp:2,priceMultiplier:0.05f,specialPrice:0,demand:0}'%(*a,*b))
    return '{Recipes:[%s]}'%','.join(o)
def state(q,f):
    q=dirs(q,f); b=q.split('[')[0]; p=B.get(b if ':' in b else 'minecraft:'+b,{}).get('p') or {}
    if '[' not in q: return q
    k=[x for x in q[:-1].split('[')[1].split(',') if x.split('=')[0] in p]; return b+('['+','.join(k)+']' if k else '')
def trader(F,u,w,t,v=1,station=True,kind='plains',look=None):
    """workstation at w, the trader one block behind it"""
    pr,ws,cap,of=T_[t]; pr=pr if ':' in pr else 'minecraft:'+pr
    if station: F.set(u,v,w,state(ws,F.f))
    x,y,z=F.p(u,v,w+1); ent('minecraft:villager',x+.5,y,z+.5,'{Tags:["dcbase"],PersistenceRequired:1b,Rotation:[%df,0f],Xp:250,VillagerData:{profession:"%s",level:5,type:"minecraft:%s"},Offers:%s}'%(YAW[look or F.f],pr,kind,offers(of)))
def caption(F,u,v,w,t,scale=.7,color='#ffe9b0'):
    x,y,z=F.p(u,v,w); o=D4[F.f]; text(x+.5+o[0]*.53+RIGHT[F.f][0]*(u-math.floor(u)),y,z+.5+o[1]*.53+RIGHT[F.f][1]*(u-math.floor(u)),F.f,t,color,scale,True)
# ---------------------------------------------------------------- the row houses
def U(w,wall,base,roof,steep,awn,win,pave,trap,door,t,goods,room,lampk,shelf='bookshelf',box='flower'): return dict(w=w,wall=wall,base=base,roof=roof,steep=steep,awn=awn,win=win,pave=pave,trap=trap,door=door,t=t,goods=goods,room=room,lamp=lampk,shelf=shelf,box=box)
NORTH=[U('spruce','white_terracotta','stoneworks:andesite_tiles','deepslate',1,'red','stripped_spruce_log_four','andesite','barn','cottage',('armorer','weaponsmith'),('anvil[facing={f}]','smithing_table'),'study','tavern','iron_block'),
 U('oak','yellow_terracotta','stoneworks:stone_tiles','red_terracotta',0,'blue','oak_plank_four','stone','four_panel','four_panel',('toolsmith','mason'),('stoneworks:chiseled_andesite','stoneworks:chiseled_granite'),'bed','striped','crafting_table'),
 U('dark_oak','dawnoftimebuilder:white_wattle_and_daub','deepslate_tiles','blue_terracotta',1,'purple','stripped_dark_oak_log_','diorite','mystic','mystic',('librarian','cartographer'),('beautify:bookstack[bookstack_model=3]','beautify:bookstack[bookstack_model=5]'),'library','bell'),
 U('birch','light_blue_terracotta','stoneworks:calcite_tiles','bricks',0,'yellow','birch_four','brick','classic','classic',('shepherd','woodworker'),('light_blue_wool','pink_wool'),'living','festive','white_wool'),
 U('cherry','pink_terracotta','stoneworks:purpur_tiles','dark_prismarine',1,'magenta','cherry_','sandstone','mystic','japanese',('cleric','enderian'),('amethyst_cluster[facing=up]','amethyst_cluster[facing=up]'),'tea','covered','amethyst_block')]
WEST=[U('jungle','light_gray_terracotta','stoneworks:tuff_tiles','thatch',1,'cyan','jungle_plank_four','mud_brick','tropical','tropical',('fisherman','oceanographer'),('farmingforblockheads:fishing_barrel[facing={f}]','tube_coral_block'),'bath','chain','barrel[facing=up]'),
 U('acacia','orange_terracotta','stoneworks:granite_tiles','green_terracotta',0,'lime','acacia_','granite','ranch','barn',('farmer','florist'),('pumpkin','flowering_azalea'),'kitchen','tavern','hay_block[axis=y]'),
 U('mangrove','red_terracotta','stoneworks:red_sandstone_tiles','gray',1,'orange','mangrove_plank_four','brick','bamboo','western',('butcher','leatherworker'),('farmersdelight:roast_chicken_block','farmersdelight:honey_glazed_ham_block'),'dining','cross','barrel[facing=up]')]
EAST=[U('pale_oak','green_terracotta','stoneworks:basalt_tiles','orange_terracotta',1,'green','pale_oak_plank_four','diorite','swamp','beach',('fletcher','hunter'),('target','hay_block[axis=y]'),'music','striped','bookshelf'),
 U('warped','cyan_terracotta','stoneworks:blackstone_tiles','prismarine_brick',0,'light_blue','warped_planks_','dark_prismarine','whispering','nether',('netherian','engineer'),('shroomlight','redstone_lamp[lit=true]'),'work','bell','netherrack'),
 U('bamboo','white_terracotta','stoneworks:sandstone_tiles','purple_terracotta',1,'brown','stripped_oak_log_four','sandstone','classic','japanese2',('miner','end_trader'),('raw_gold_block','diamond_ore'),'kids','festive','coal_block')]
def roof_(F,o,s,v):
    """gable towards the square; Macaw's roof parts in their own angle"""
    r=s['roof']; n=2 if s['steep'] else 1
    for k in range(3):
        for u,h in((o+k,'{r}'),(o+5-k,'{l}')):
            for w in range(-1,8):
                if s['steep']: F.set(u,v+2*k,w,dirs(f'mcwroofs:{r}_steep_roof[facing={h},half=bottom,shape=straight]',F.f)); F.set(u,v+2*k+1,w,dirs(f'mcwroofs:{r}_upper_steep_roof[facing={h},half=bottom,shape=straight]',F.f))
                else: F.set(u,v+k,w,dirs(f'mcwroofs:{r}_roof[facing={h},half=bottom,shape=straight]',F.f))
    for w in(0,6):
        for k in(1,2):
            for u in(o+k,o+5-k):
                for y in range(v,v+n*k): F.set(u,y,w,s['wall'])
    if s['steep']:   # window under the ridge, skylights
        for u in(o+2,o+3): F.set(u,v+2,0,win(s,F.f)); F.set(u,v+2,6,win(s,F.f))
        for u,h in((o+1,'{r}'),(o+4,'{l}')): pass
    else:
        for u in(o+2,o+3): F.set(u,v,0,win(s,F.f))
    return v+3*n
def win(s,f): return f"mcwwindows:{s['win']}window2[facing={f},windowstate=closed]" if s['win'].endswith('_') else f"mcwwindows:{s['win']}_window[facing={f},windowstate=closed]"
def unit(F,o,s,k,first,last):
    w=s['w']; P=w+'_planks'; f=F.f; X=lambda u0,v0,w0,u1,v1,w1,q: F.fill(o+u0,v0,w0,o+u1,v1,w1,q); S=lambda u,v,z,q,be=None: F.set(o+u,v,z,dirs(q,f) if isinstance(q,str) else q,be)
    X(0,1,-1,5,17,7,'air'); X(0,-4,0,5,-1,6,s['base']); X(0,0,0,5,0,6,s['base']); X(0,0,0,5,0,2,f"mcwpaths:{s['pave']}_running_bond"); X(1,0,3,4,0,5,P)
    # arcade and shop
    X(0,1,3,0,3,6,s['base']); X(5,1,3,5,3,6,s['base']); X(0,1,6,5,3,6,s['base']); X(1,1,4,4,3,5,'air')
    for u in(0,5): X(u,1,0,u,3,0,LOG(w,'y'))
    S(1,3,0,st(w+'_stairs',facing='{l}',half='top')); S(4,3,0,st(w+'_stairs',facing='{r}',half='top')); X(0,4,0,5,4,0,LOG(w,'{a}')); X(0,4,1,5,4,6,P); X(1,3,3,4,3,3,LOG(w,'{a}'))
    for u in range(1,5): S(u,3,2,f"mcwroofs:{s['awn']}_striped_awning[facing={{b}},shape=straight]")
    S(2,1,3,MF(w,'drawer_counter',f)); S(3,1,3,MF(w,'cupboard_counter',f)); S(2,2,3,state(s['goods'][0],f)); S(3,2,3,state(s['goods'][1],f))
    X(1,1,5,4,3,5,s['shelf']); X(2,1,4,3,2,4,s['shelf']); X(2,3,4,3,3,4,P)
    for u,t in((1,s['t'][0]),(4,s['t'][1])): trader(F,o+u,3,t); S(u,3,4,'lantern[hanging=true]')
    S(2,3,1,f"mcwlights:{s['lamp']}_lantern[hanging=true]"); caption(F,o+2.5,4.12,0,' · '.join(T_[t][2] for t in s['t']),.62)
    # upper floor
    X(0,5,0,5,7,0,s['wall']); X(0,5,6,5,7,6,s['wall']); X(0,5,1,0,7,5,s['wall']); X(5,5,1,5,7,5,s['wall']); X(1,5,1,4,7,5,'air')
    for u in(0,5):
        for z in(0,6): X(u,5,z,u,7,z,LOG(w,'y'))
    X(0,8,0,5,8,0,LOG(w,'{a}')); X(0,8,6,5,8,6,LOG(w,'{a}')); X(1,8,1,4,8,5,P)
    for z in(0,6):
        for u in(2,3):
            for v in(6,7): S(u,v,z,win(s,f))
    for u in(1,4):
        for v in(6,7): S(u,v,-1,f"mcwtrpdoors:{shutter(w)}_{s['trap']}_trapdoor[facing={{f}},half={'bottom' if v==6 else 'top'},open=true]")
    for u in(2,3): S(u,5,-1,f"mcwwindows:{w if w not in('bamboo',) else 'oak'}_plank_parapet[facing={CCW[f]},part=flower]"); S(u,7,1,f"beautify:{w if 'beautify:'+w+'_blinds' in B else 'oak'}_blinds[facing={{b}},hidden=false,open=false]")
    top=roof_(F,o,s,9)
    d=shutter(w)
    # the way through all rooms: a door of another make in every wall
    S(0,5,3,'air'); S(0,6,3,'air'); S(5,5,3,'air'); S(5,6,3,'air')
    for h,v in(('lower',5),('upper',6)):
        if not last or F.side=='r': S(5,v,3,f"mcwdoors:{d}_{s['door']}_door[facing={{r}},half={h},hinge=left,open=false]")
        if first and F.side=='l': S(0,v,3,f"mcwdoors:{d}_{s['door']}_door[facing={{r}},half={h},hinge=left,open=false]")
    if first and F.side!='l': X(0,5,3,0,6,3,s['wall'])
    if last and F.side!='r': X(5,5,3,5,6,3,s['wall'])
    furnish_(F,o,s); return top
def shutter(w): return w if w not in('spruce',) else 'dark_oak'
C16={'spruce':'red','oak':'blue','dark_oak':'purple','birch':'yellow','cherry':'pink','jungle':'cyan','acacia':'lime','mangrove':'orange','pale_oak':'green','warped':'light_blue','bamboo':'magenta'}
def furnish_(F,o,s):
    """rooms: u 1..4, w 1..5, floor v 4; the way through is w 3"""
    w=s['w']; f=F.f; b=OPP[f]; l,r=dirs('{l}',f),dirs('{r}',f); c=C16[w]; S=lambda u,v,z,q,be=None: F.set(o+u,v,z,dirs(q,f),be); k=s['room']; m=w if w!='bamboo' else 'jungle'
    for u in range(1,5): S(u,5,3,c+'_carpet')
    S(2,7,3,f"mcwlights:{'oak' if w in('bamboo','pale_oak') else w}_ceiling_fan_light[lit=true]") if f"mcwlights:{'oak' if w in('bamboo','pale_oak') else w}_ceiling_fan_light" in B else S(2,7,3,'lantern[hanging=true]')
    big=lambda u,z,kind,front: [S(u,5+v,z,MF(m,kind,front,connection=q)) for v,q in enumerate(('bottom','top'))]
    if k=='bed': S(2,5,5,c+'_bed[part=head,facing={b}]'); S(2,5,4,c+'_bed[part=foot,facing={b}]'); S(1,5,5,MF(m,'double_drawer',f)); S(3,5,5,MF(m,'drawer',f)); S(3,6,5,'mcwlights:lava_lamp' if 'mcwlights:lava_lamp' in B else 'lantern'); big(4,5,'wardrobe',f); S(1,5,1,MF(m,'chair',r)); S(4,5,1,MF(m,'modern_wardrobe',l,connection='base'))
    elif k=='study': big(1,5,'bookshelf',f); big(2,5,'bookshelf_cupboard',f); S(3,5,5,st(f'mcwfurnitures:{m}_table')); S(3,6,5,'beautify:bookstack[bookstack_model=2]'); S(3,5,4,MF(m,'striped_chair',b)); big(4,5,'bookshelf',f); S(1,5,1,f'mcwfurnitures:{c}_couch[facing={CCW[b]},shape=single]'); S(4,5,1,MF(m,'large_drawer',l,connection='single')); S(4,6,1,'potted_fern')
    elif k=='library': [big(u,5,'bookshelf',f) for u in(1,2,3,4)]; big(1,1,'bookshelf',r); big(4,1,'bookshelf',l); S(2,5,4,MF(m,'modern_chair',r)); S(3,5,4,st(f'mcwfurnitures:{m}_end_table')); S(3,6,4,'candle[candles=3,lit=true]')
    elif k=='living': [S(u,5,5,f'mcwfurnitures:{c}_couch[facing={CCW[f]},shape={q}]') for u,q in((1,'left'),(2,'middle'),(3,'right'))]; S(2,5,4,f'mcwfurnitures:{m}_coffee_table'); big(4,5,'bookshelf_cupboard',f); S(1,5,1,MF(m,'triple_drawer',r,connection='single')); S(1,6,1,'potted_azalea_bush'); S(4,5,1,f'mcwfurnitures:{c}_chaise')
    elif k=='tea': S(2,5,4,'dawnoftimebuilder:cast_iron_teapot_gray' if 'dawnoftimebuilder:cast_iron_teapot_gray' in B else 'flower_pot') if 0 else S(2,5,5,st(f'mcwfurnitures:{m}_coffee_table')); S(1,5,5,f'mcwfurnitures:{c}_chaise'); S(3,5,5,f'mcwfurnitures:{c}_chaise'); big(4,5,'modern_wardrobe',f); S(1,5,1,'potted_cherry_sapling'); S(4,5,1,MF(m,'drawer',l)); S(4,6,1,'pink_candle[candles=4,lit=true]')
    elif k=='bath': S(1,5,5,MF(m,'kitchen_sink',f,water='true')); S(2,5,5,MF(m,'drawer_counter',f)); big(4,5,'wardrobe',f); S(3,5,5,'tamacraft:pet_bath[filled=true]' if 'tamacraft:pet_bath' in B else 'water_cauldron[level=3]'); S(1,5,1,'water_cauldron[level=3]'); S(4,5,1,'potted_bamboo'); S(2,6,5,'sea_pickle[pickles=2,waterlogged=false]')
    elif k=='kitchen':
        for u,q in((1,'counter'),(2,'kitchen_sink'),(3,'cupboard_counter'),(4,'double_drawer_counter')): S(u,5,5,MF(m,q,f,**({'water':'true'} if 'sink' in q else {})))
        for u,q in((1,'kitchen_cabinet'),(3,'glass_kitchen_cabinet'),(4,'double_kitchen_cabinet')): S(u,7,5,MF(m,q,f))
        S(1,6,5,'cake'); S(1,5,1,MF(m,'stool_chair',f) if 0 else f'mcwfurnitures:{m}_stool_chair'); S(4,5,1,'smoker[facing={l}]')
    elif k=='dining': [S(u,5,5,st(f'mcwfurnitures:{m}_table')) for u in(2,3)]; S(1,5,5,MF(m,'chair',r)); S(4,5,5,MF(m,'chair',l)); S(2,5,4,MF(m,'chair',b)); S(2,6,5,'farmersdelight:roast_chicken_block'); S(3,6,5,'candle[candles=3,lit=true]'); S(1,5,1,MF(m,'large_drawer',r,connection='single')); S(4,5,1,st(f'mcwfurnitures:{m}_glass_table'))
    elif k=='music': S(1,5,5,'raft:steel_drum'); S(2,5,5,'note_block'); S(3,5,5,'note_block'); big(4,5,'bookshelf',f); S(2,5,4,f'mcwfurnitures:{m}_stool_chair'); S(1,5,1,MF(m,'modern_chair',b)); S(4,5,1,'bell[attachment=floor,facing={f}]')
    elif k=='work': S(1,5,5,'crafting_table'); S(2,5,5,st(f'mcwfurnitures:{m}_table')); S(3,5,5,st(f'mcwfurnitures:{m}_table')); S(2,6,5,'redstone_torch'); S(3,6,5,'repeater[facing={f}]') if 0 else S(3,6,5,'potted_warped_fungus'); big(4,5,'bookshelf_cupboard',f); S(2,5,4,MF(m,'chair',b)); S(1,5,1,MF(m,'triple_drawer',r,connection='single')); S(4,5,1,'crafter[orientation=north_up]')
    elif k=='kids': S(1,5,5,'orange_bed[part=head,facing={b}]'); S(1,5,4,'orange_bed[part=foot,facing={b}]'); S(4,5,5,'light_blue_bed[part=head,facing={b}]'); S(4,5,4,'light_blue_bed[part=foot,facing={b}]'); S(2,5,5,MF(m,'drawer',f)); S(3,5,5,MF(m,'drawer',f)); S(2,6,5,'candle_cake[lit=true]'); S(1,5,1,'tamacraft:toy_box' if 'tamacraft:toy_box' in B else 'slime_block'); S(4,5,1,'slime_block')
def row(x,z,f,L,side):
    F=Fr(x,GY,z,f); F.side=side; n=len(L)
    for k,s in enumerate(L): unit(F,6*k,s,k,k==0,k==n-1)
    # stairs at the free end up to the rooms
    s=L[0] if side=='l' else L[-1]; w=s['w']; sg=-1 if side=='l' else 1; u=-1 if side=='l' else 6*n; m=w if f'mcwstairs:{w}_bulk_stairs' in B else 'spruce'
    F.fill(min(u,u+sg),-4,-2,max(u,u+sg),-1,5,'stone_bricks'); F.fill(min(u,u+sg),0,-2,max(u,u+sg),0,5,f"mcwpaths:{s['pave']}_running_bond"); F.fill(min(u,u+sg),1,-2,max(u,u+sg),9,5,'air')
    for z_ in(3,4): F.set(u,4,z_,f'mcwstairs:{m}_platform'); F.set(u,5,z_,f"mcwstairs:{m}_balcony[{dirs('{l}' if side=='l' else '{r}',f)}=true"+(f',{OPP[f]}=true' if z_==4 else '')+',style=classic]')
    for i in range(1,5): F.set(u,5-i if 0 else 4-i+0,3-i,dirs(f'mcwstairs:{m}_{("bulk","loft","terrace","skyline","compact")[(len(L)+i)%5]}_stairs[facing={{b}}]',f)) if 4-i>0 else None
    for v in range(1,4): F.set(u,v,4,LOG(w,'y'))
    return F
# ---------------------------------------------------------------- isle, square, pavilion, stalls
def island():
    I=Isle(CX,CZ,39,GY,46,61,wob=.26,amp=3.5); I.flatbox(CX-23,CZ-19,CX+23,CZ+25,GY,9); I.add(CX+4,CZ+34,9,.5); I.paint(); I.rocks(7,3); return I
def square():
    """paving in rings and rays, all from Macaw's Paths"""
    ST=[f'mcwpaths:{m}' for m in('andesite_flagstone','stone_flagstone','andesite_flagstone')]; FIELD=Mix((ST[0],5),(ST[1],2),('mcwpaths:mossy_stone_flagstone',.8),noise=4,seed=9)
    for x in range(-13,14):
        for z in range(-9,24):
            if z>10 and abs(x)>(3 if z>12 else 12): continue
            d=math.hypot(x,z-1); a=math.degrees(math.atan2(z-1,x))%45; q=None
            if d<=4.4: q='mcwpaths:sandstone_crystal_floor' if d>1.5 else 'mcwpaths:dark_prismarine_crystal_floor'
            elif d<=5.4: q='mcwpaths:brick_running_bond'
            elif d<=9.4: q='mcwpaths:sandstone_windmill_weave' if min(a,45-a)<6 else None
            elif d<=10.4: q='mcwpaths:mud_brick_running_bond'
            if z>12: q='mcwpaths:brick_windmill_weave' if abs(x)<2 else 'mcwpaths:stone_running_bond'
            put1(CX+x,GY,CZ+z,q or pick(FIELD,CX+x,GY,CZ+z)); [put1(CX+x,GY+v,CZ+z,'air') for v in range(1,14)]
def pavilion():
    """market hall in the middle: the Farming for Blockheads market, trading and bartering posts under one roof"""
    x,z=CX,CZ+1; y=GY; w='dark_oak'
    for a,b in((-3,-3),(3,-3),(-3,3),(3,3)):
        for v in range(1,5): put1(x+a,y+v,z+b,LOG(w,'y'))
        for d in D4:
            ox,oz=D4[d]
            if (a and ox==-math.copysign(1,a)) or (b and oz==-math.copysign(1,b)): put1(x+a+ox,y+4,z+b+oz,st(w+'_stairs',facing=OPP[d],half='top'))
    for k in range(-3,4):
        for s_ in(-3,3): put1(x+k,y+5,z+s_,LOG(w,'x')); put1(x+s_,y+5,z+k,LOG(w,'z'))
    r='red_terracotta'
    for k in range(5):   # steep tent roof of Macaw's parts
        h=4-k
        for i in range(-h,h+1):
            for f_,(X,Z) in dict(south=(i,-h),north=(i,h),east=(-h,i),west=(h,i)).items():
                sh='straight'
                if abs(i)==h: sh='outer_right' if (f_,i<0) in(('south',True),('north',False),('east',False),('west',True)) else 'outer_left'
                if abs(i)==h and f_ in('east','west'): continue
                put1(x+X,y+6+2*k-(1 if 0 else 0),z+Z,f'mcwroofs:{r if k%2==0 else "white_terracotta"}_steep_roof[facing={f_},half=bottom,shape={sh}]' if h else f'mcwroofs:{r}_top_roof[part=pyramid]')
                if h: put1(x+X,y+7+2*k,z+Z,f'mcwroofs:{r if k%2==0 else "white_terracotta"}_upper_steep_roof[facing={f_},half=bottom,shape={sh}]')
    put1(x,y+15,z,'lightning_rod[facing=up]'); 
    for f,(a,b) in D4.items(): put1(x+a,y+1,z+b,f'farmingforblockheads:market[facing={f},half=lower]'); put1(x+a,y+2,z+b,f'farmingforblockheads:market[facing={f},half=upper]')
    put1(x,y+1,z,LOG(w,'y')); put1(x,y+2,z,LOG(w,'y')); put1(x,y+3,z,'magnumtorch:diamond_magnum_torch'); put1(x,y+5,z,LOG(w,'x'))
    for a,b,q in((-1,-1,'tradingpost:trading_post'),(1,1,'tradingpost:trading_post'),(1,-1,'barteringstation:bartering_station'),(-1,1,'barteringstation:bartering_station')): put1(x+a*2,y+1,z+b*2,q)
    for a,b in((-3,0),(3,0),(0,-3),(0,3)): put1(x+a,y+4,z+b,'mcwlights:festive_lantern[hanging=true]')
def stall(x,z,f,col,t,goods,wood='spruce'):
    """market stand 5 wide: posts, striped awning roof, counter with goods, two traders"""
    F=Fr(x,GY,z,f); aw=f'mcwroofs:{col}_striped_awning'
    for u in(-2,2):
        for w in(0,3):
            for v in range(1,4): F.set(u,v,w,wood+'_fence')
    for u in range(-2,3):
        F.set(u,4,0,dirs(aw+'[facing={b},shape=straight]',f)); F.set(u,4,1,col+'_wool' if u%2 else 'white_wool'); F.set(u,4,2,col+'_wool' if u%2 else 'white_wool'); F.set(u,4,3,dirs(aw+'[facing={f},shape=straight]',f))
        if abs(u)<2: F.set(u,1,3,wood+'_planks'); F.set(u,2,3,wood+'_trapdoor[facing='+f+',half=bottom,open=true]') if 0 else None
    for u,t_ in((-1,t[0]),(1,t[1])): trader(F,u,1,t_); caption(F,u,3.45,0,T_[t_][2],.5)
    F.set(0,1,1,wood+'_planks'); F.set(0,2,1,state(goods[0],f)); F.set(0,1,2,'barrel[facing=up]'); F.set(0,2,2,state(goods[1],f)); F.set(0,3,2,'lantern[hanging=true]')
    for u in(-2,2): F.set(u,1,1,state(goods[2],f)); F.set(u,1,2,wood+'_fence')
def roadside():
    """two stands at the road south of the gate: archery and arms on the west side, the electrician on the east side"""
    for s_ in(-1,1):
        x0,x1=sorted((CX+s_*3,CX+s_*9)); g=rect(x0,CZ+28,x1,CZ+34); g.fill(g.m,GY+1,GY+8,'air'); g.fill(g.m,GY-3,GY-1,'dirt'); g.fill(g.m,GY,GY,Mix(('mcwpaths:stone_flagstone',3),('mcwpaths:mossy_stone_flagstone',2),noise=3,seed=3))
    stall(CX-5,CZ+31,'east','orange',('archery','arms'),('target','iron_block','hay_block[axis=y]'),'dark_oak')
    F=Fr(CX+5,GY,CZ+31,'west'); aw='mcwroofs:cyan_striped_awning'
    for u in(-2,2):
        for w in(0,3): F.fill(u,1,w,u,3,w,'stripped_warped_stem[axis=y]')
    for u in range(-2,3): F.set(u,4,0,aw+'[facing={b},shape=straight]'); F.set(u,4,1,'cyan_wool' if u%2 else 'white_wool'); F.set(u,4,2,'cyan_wool' if u%2 else 'white_wool'); F.set(u,4,3,aw+'[facing={f},shape=straight]')
    trader(F,0,1,'electrician'); caption(F,0,3.45,0,T_['electrician'][2],.5)
    for u,q in((-2,'energizedpower:solar_panel_1'),(2,'energizedpower:advanced_machine_frame'),(-1,'energizedpower:battery_box'),(1,'quarryplus:marker[facing=up]')): F.set(u,1,1,'warped_planks'); put1(*F.p(u,2,1),q,'{energy:65536L}' if 'battery' in q else None)
    F.set(0,3,2,'lantern[hanging=true]')
def lamps():
    for x,z,k in((-9,-6,'double'),(9,-6,'double'),(-11,11,'double'),(11,11,'double'),(-4,13,'classic'),(4,13,'classic'),(-4,20,'classic'),(4,20,'classic')):
        for v,p in enumerate(('bottom','middle','middle','top')): put1(CX+x,GY+1+v,CZ+z,f'mcwlights:{k}_street_lamp[part={p},lit=true'+(',facing=north]' if k=='double' else ']'))
    for x,z in((-7,-7),(7,-7)):
        for a in range(-1,2): put1(CX+x+a,GY+1,CZ+z-1,'mcwfences:flowering_azalea_hedge' if 0 else 'flowering_azalea_leaves[persistent=true]')
# ---------------------------------------------------------------- gadget shop and inn
GAD=[('chunkloaders:single_chunk_loader','Chunk Loader'),('chunkloaders:basic_chunk_loader','Chunk Loader II'),('chunkloaders:advanced_chunk_loader','Chunk Loader III'),('chunkloaders:ultimate_chunk_loader','Chunk Loader IV'),
 ('itemcollectors:basic_collector[facing=down]','Item Collector'),('itemcollectors:advanced_collector[facing=down]','Advanced Collector'),('simplemagnets:basic_demagnetization_coil[facing=down]','Demagnetizer'),('simplemagnets:advanced_demagnetization_coil[facing=down]','Demagnetizer II'),
 ('wirelesschargers:basic_wireless_player_charger','Player Charger'),('wirelesschargers:advanced_wireless_player_charger','Player Charger II'),('wirelesschargers:basic_wireless_block_charger','Block Charger'),('wirelesschargers:advanced_wireless_block_charger','Block Charger II'),
 ('tesseract:tesseract','Tesseract'),('copperhopper:copper_hopper','Copper Hopper'),('magnumtorch:emerald_magnum_torch','Emerald Magnum Torch'),('magnumtorch:amethyst_magnum_torch','Amethyst Magnum Torch'),('movingelevators:elevator_block','Moving Elevator'),('movingelevators:button_block','Elevator Button'),('elevatorid:elevator_white','Elevator'),('quarryplus:marker[facing=up]','Quarry Marker')]
def ground_(F,hw,d,floor,h=4):
    F.fill(-hw+1,1,1,hw-1,h,d-2,'air'); F.fill(-hw+1,0,1,hw-1,0,d-2,floor)
def lift_(F,u,w):
    """white elevator from floor to floor (jump = up, sneak = down)"""
    for v in(0,5):
        F.set(u,v,w,'elevatorid:elevator_white')
        for k in(1,2): F.set(u,v+k,w,'air')
    x,y,z=F.p(u,2.3,w); text(x+.5,y,z+.5,F.f,'Elevator: jump / sneak','#ffffff',.3,True)
def gadgets():
    """'Bits & Bobs': every small helper of the pack on a pedestal, with its name"""
    f='east'; x,z=CX-12,CZ+18; S_=style(roof=fam('stoneworks:dark_prismarine_shingles'),wall='dawnoftimebuilder:white_wattle_and_daub',flowers=['potted_fern'])
    house(x,GY,z,f,13,9,2,S_,seed=5,ridge='u',steep=1.2,dormers=2,chimney=True); F=Fr(x,GY,z,f); ground_(F,6,9,'stoneworks:calcite_pavers'); k=0
    P=[(u,7) for u in range(-5,6)]+[(-5,w) for w in(3,5)]+[(5,w) for w in(3,5)]+[(u,4) for u in(-3,-1,1,3)]
    for (u,w),(b,n) in zip(P,GAD):
        F.set(u,1,w,'dawnoftimebuilder:marble_pedestal' if 'dawnoftimebuilder:marble_pedestal' in B else 'chiseled_quartz_block'); F.set(u,2,w,b)
        x_,y_,z_=F.p(u,3.3 if w!=7 else 3.35,w); text(x_+.5,y_,z_+.5,f,n,'#7fe8ff',.36,True)
    # climate control of the market isle
    from d_harvest import node
    import d_rft as RF
    q=F.p(-5,1,1); node(q[0],q[1]-1,q[2],'up'); RF.environment(*q,('flight','featherfalling','peaceful'),58,160,245); x_,y_,z_=F.p(-5,2.35,1); text(x_+.5,y_,z_+.5,OPP[f],'Environmental Controller','#7fe8ff',.36,True); text(x_+.5,y_-.18,z_+.5,OPP[f],'flight over the market isle','#ffffff',.26,True)
    F.set(0,4,4,'mcwlights:golden_chandelier' if 0 else 'sea_lantern'); F.set(-4,4,2,'lantern[hanging=true]'); F.set(4,4,2,'lantern[hanging=true]')
    # upstairs: backpacks on shelves, plates of Dark Utilities as a conveyor
    bags=[b for b in('standard','diamond','emerald','gold','netherite','bee','creeper','cake','melon','dragon','fox','cow','pig','sheep','wolf','enderman','blaze','warden') if 'travelersbackpack:'+b in B]
    F.fill(-5,6,1,5,8,7,'air')
    for i,b in enumerate(bags): u,v=-5+i%9+(1 if i%9>4 else 0)*0,6+2*(i//9); F.set(u,v,7,f'travelersbackpack:{b}[facing={f}]'); (F.set(u,v-1,7,'spruce_slab[type=top]') if v>6 else None)
    for u in range(-4,5): F.set(u,6,2,f"darkutils:vector_plate[facing={dirs('{r}',f)}]")
    for i,q in enumerate(('blank_plate','damage_plate','flame_plate','slowness_plate','levitation_plate','frost_plate')): F.set(-4+i*2 if i<5 else 5,6,4,'darkutils:blank_plate' if i==0 else 'darkutils:'+q)
    lift_(F,5,2)
    x_,y_,z_=F.p(0,4.4,0); text(x_+.5+D4[f][0]*1.62,y_,z_+.5+D4[f][1]*1.62,f,'Bits & Bobs','#7fe8ff',.9,True)
    trader(F,5,1,'electrician') if 0 else None
def inn():
    f='west'; x,z=CX+12,CZ+18; S_=style(roof=fam('stoneworks:red_sandstone_shingles'),wall='dawnoftimebuilder:white_wattle_and_daub'); house(x,GY,z,f,13,9,2,S_,seed=9,ridge='u',steep=1.2,dormers=2,chimney=True); F=Fr(x,GY,z,f); ground_(F,6,9,'spruce_planks'); r,l=dirs('{r}',f),dirs('{l}',f)
    # taproom: bar along the back, tables of both furniture mods, open fire
    for u in range(-5,1): F.set(u,1,5,MF('dark_oak','counter',f)); F.set(u,1,7,'barrel[facing='+f+']'); F.set(u,2,7,'barrel[facing='+f+']')
    F.set(1,1,7,'cookingforblockheads:sink[facing='+f+',flipped=false]','{FluidTank:{Amount:0,Fluid:"minecraft:empty",Unit:"droplets"}}'); F.set(2,1,7,'cookingforblockheads:counter[facing='+f+',flipped=false]')
    F.set(-4,2,5,'farmersdelight:honey_glazed_ham_block'); F.set(-2,2,5,'cake'); F.set(0,2,5,'candle[candles=3,lit=true]')
    for u in(-5,-3,-1): F.set(u,1,4,'cobblefurnies:oak_chair[facing='+OPP[f]+']') 
    F.fill(3,1,7,5,3,7,'stone_bricks'); F.set(4,1,7,'campfire[lit=true]'); F.set(4,2,7,'air'); F.set(3,4,7,'stone_bricks')
    for u,t,c in((-4,'cobblefurnies:oak_table','cobblefurnies:oak_chair'),(3,'mcwfurnitures:oak_table','mcwfurnitures:oak_chair')): F.set(u,1,2,t); F.set(u-1,1,2,c+f'[facing={r}]'); F.set(u+1,1,2,c+f'[facing={l}]'); F.set(u,2,2,'candle[candles=2,lit=true]')
    F.set(3,1,5,'cobblefurnies:oak_table'); F.set(4,1,5,'cobblefurnies:oak_table'); F.set(5,1,5,f'cobblefurnies:oak_chair[facing={l}]'); F.set(2,1,5,f'cobblefurnies:oak_chair[facing={r}]'); F.set(3,2,5,'rusticdelight:coffee' if 'rusticdelight:coffee' in B else 'potted_poppy')
    for u in(-3,3): F.set(u,4,3,'mcwlights:tavern_lantern[hanging=true]')
    F.fill(-5,6,1,5,8,7,'air')
    for i,(u,c) in enumerate(((-4,'red'),(-1,'blue'),(2,'green'),(5,'purple'))): F.set(u,6,7,f'{c}_bed[part=head,facing={OPP[f]}]'); F.set(u,6,6,f'{c}_bed[part=foot,facing={OPP[f]}]'); F.set(u-1,6,7,MF('spruce','drawer',f)) if u>-5 else None; F.set(u-1,7,7,'candle[lit=true]')
    lift_(F,-5,2)
    x_,y_,z_=F.p(0,4.4,0); text(x_+.5+D4[f][0]*1.62,y_,z_+.5+D4[f][1]*1.62,f,'The Sleepy Creeper','#ffd76a',.9,True)
def gate(I):
    """south gate, brook with the red bridge"""
    y=GY; z=CZ+24
    for sx in(-4,4):
        for v in range(1,7): put1(CX+sx,y+v,z,LOG('spruce','y'))
        put1(CX+sx,y+5,z-1,'mcwlights:tavern_wall_lantern[facing=north]'); put1(CX+sx,y+5,z+1,'mcwlights:tavern_wall_lantern[facing=south]')
    for a in range(-5,6): put1(CX+a,y+7,z,LOG('spruce','x')); [put1(CX+a,y+8,z+s_,f'mcwroofs:green_terracotta_roof[facing={h},half=bottom,shape=straight]') for s_,h in((1,'north'),(-1,'south'))]; put1(CX+a,y+8,z,'green_terracotta'); put1(CX+a,y+9,z,'mcwroofs:green_terracotta_top_roof[part=switched_90]' if 0 else 'green_carpet')
    for s_,h in((1,'south'),(-1,'north')): text(CX+.5,y+6.05,z+.5+s_*.45,h,'Marketstead','#ffd76a',1.3,True)
def nature(I):
    """gardens round the village: trees, pond with the red bridge, beds, a path to the south rim"""
    y=GY; path(I,[(CX,CZ+23),(CX+2,CZ+30),(CX-3,CZ+36),(CX,CZ+44)],2.0,Mix(('mcwpaths:mossy_stone_flagstone',4),('mcwpaths:stone_flagstone',3),('dirt_path',1),noise=3,seed=12),Mix(('mossy_cobblestone',2),('coarse_dirt',1),seed=4),seed=4)
    # pond behind the east row
    I.pond(CX+27,CZ+1,6.5,1) if 0 else None
    T=[(-27,-14,13,5,'cherry_wood','cherry_leaves[persistent=true]'),(-29,4,15,5.5,'oak_wood',None),(-26,18,11,4.5,'birch_wood','birch_leaves[persistent=true]'),(27,-15,14,5,'dark_oak_wood','azalea_leaves[persistent=true]'),(29,14,12,4.5,'cherry_wood','cherry_leaves[persistent=true]'),
       (-10,-24,13,5,'oak_wood','flowering_azalea_leaves[persistent=true]'),(8,-26,15,5.5,'mangrove_wood','mangrove_leaves[persistent=true]'),(-9,32,10,4,'cherry_wood','cherry_leaves[persistent=true]'),(13,33,11,4.5,'birch_wood','birch_leaves[persistent=true]')]
    for i,(a,b,h,c,w,l) in enumerate(T):
        g=I.h(CX+a,CZ+b)
        if g is None or not I.on(CX+a,CZ+b): continue
        tree(CX+a,int(g)+1,CZ+b,h,c,w,l,seed=i+3)
    for i,(a,b,r,f) in enumerate(((-6,27,2.4,('pink_tulip','allium','oxeye_daisy')),(6,27,2.4,('red_tulip','cornflower','azure_bluet')),(-20,24,2.2,('orange_tulip','poppy','dandelion')),(20,26,2.2,('lily_of_the_valley','blue_orchid','allium')))):
        if I.on(CX+a,CZ+b): bed(I,CX+a,CZ+b,r,f,edge='mcwpaths:stone_flagstone_slab[type=bottom]',seed=i)
    where=lambda X,Z:(np.abs(X-CX)>23)|(Z<CZ-18)|(Z>CZ+25); scatter(I,FLOW,.4,9,3,where)
def lights():
    """string lights over the square, from the roof edge of the market hall to the houses"""
    for (a,b),(c,d) in (((-4,-3),(-13,-9)),((4,-3),(13,-9)),((-4,5),(-13,9)),((4,5),(13,9))):
        n=max(abs(c-a),abs(d-b))
        for i in range(n+1):
            t=i/n; x,z=round(a+(c-a)*t),round(b+(d-b)*t); y=GY+6-round(1.6*math.sin(math.pi*t))
            if get(CX+x,y,CZ+z)==0: put1(CX+x,y,CZ+z,'spruce_fence' if i%3 else 'spruce_fence'); (put1(CX+x,y-1,CZ+z,('mcwlights:%s_paper_lamp'%('red','yellow','light_blue','lime','pink','orange')[(i//3+a)%6])) if i%3==1 and get(CX+x,y-1,CZ+z)==0 else None)
def build():
    I=island(); square(); pavilion()
    row(CX-15,CZ-10,'south',NORTH,'l'); row(CX-14,CZ+10,'east',WEST,'l'); row(CX+14,CZ-7,'west',EAST,'r')
    stall(CX-7,CZ+8,'north','red',('chef','cook'),('farmersdelight:stuffed_pumpkin_block','cake','hay_block[axis=y]')); stall(CX+7,CZ+8,'north','yellow',('beekeeper','botanist'),('honeycomb_block','honey_block','potted_flowering_azalea_bush'))
    stall(CX-7,CZ-6,'south','purple',('jeweler','archeologist'),('amethyst_block','decorated_pot[facing=south]','barrel[facing=up]')); stall(CX+7,CZ-6,'south','light_blue',('wizard','monk'),('enchanting_table','beautify:bookstack[bookstack_model=4]','lapis_block'))
    gadgets(); inn(); gate(I); lamps(); lights(); nature(I); roadside()
    F=Fr(CX,GY,CZ-6,'south'); F.set(-1,1,0,'barrel[facing=up]') if 0 else None
    return I
if __name__=='__main__':
    import time; t=time.time(); I=build(); bx=(CX-48,120,CZ-50,CX+48,235,CZ+50); connect(bx); print(round(time.time()-t,1),'unknown',kit.UNKNOWN,'no item',MISS,len(kit.ENT),'entities')
    np.savez_compressed('/dev/shm/vil.npz',v=kit.V,s=np.array(kit.S))
    shot('../pics/v_a.png',cam=(CX+26,GY+40,CZ+56),look=(CX,GY+4,CZ-2),box=bx,size=(1300,900),fov=66,spp=2)
