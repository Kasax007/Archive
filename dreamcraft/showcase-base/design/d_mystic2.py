"""The Mystic Fields, second part: everything that works.  Power, storage, harvesters, workshops, crux plots, numbered stations with their chests, captions, booklet, wards, residents.
Local coordinates only.  build(ns) gets the names of d_mystic (u = x-CX, w = z-CZ, P1, GT, FIELD ...)."""
import ctypes, json, math, os, re, textwrap
import numpy as np
import kit, fixkit, tech, d_feed as FE, d_trunk as TR
from kit import *; from tech import *; from rooms import *
from arch import RIGHT
import d_rft as RF, d_ward as WD, d_life as LI
from d_harvest import node
from stuff import bookitem
T_TESS='{data:{transferStateITEMS:"%s",transferStateFLUID:"%s",transferStateENERGY:"%s",redstoneState:"DISABLED",powered:0b}}'
FIRST='{"fabric:attachments":{"toms_storage:block_filter":{pos:@POS@,connected:[@POS@],skip:0b,side:"down",filter:{},priority:"highest",keep_last:0b}}}'
GOLD='rechiseled:gold_block_polished'; CHEST='waxed_oxidized_copper_chest'; LAMP='waxed_oxidized_copper_lantern[hanging=false]'; PANEL='polished_deepslate'; CUTS='waxed_oxidized_cut_copper_slab[type=bottom]'
MACH={'mysticalagriculture:'+q for q in('harvester','furnace','seed_reprocessor','soul_extractor','ore_infuser','soulium_spawner')}|{'tesseract:tesseract'}
_power=tech.power; tech.power=lambda i:_power(i) or name(i) in MACH
FE.MACHINE=re.compile(r'^(storagedrawers|techreborn|energizedpower|rftools\w*|toms_storage|easy_mob_farm|wirelesschargers|tesseract|mysticalag\w+)')
DARK=-1190126056                      # 0xB9101418 as a signed number: background of the hanging signs
FORBID=set()                          # what a quest of the chapter asks for: never into a chest (facts/amounts.md, not part of the public files)
def ns_(ns):
    for k in('CX','CZ','LG','LP','LA','LB','LC','LS','M','MD','DT','TIER','COL','HEX','MARB','WALL','FIELD','SUM','P1','GT','F1','I'): globals()[k]=ns[k]
    f=os.path.dirname(kit.BASE)+'/req3/facts/amounts.md'
    if os.path.exists(f):
        s=next((l for l in open(f) if l.startswith('`ma:air_seeds`')),''); FORBID.update(q.replace('ma:','mysticalagriculture:').replace('mad:','mysticalagradditions:') if not q.startswith('mad:') else q.replace('mad:','mysticalagradditions:') for q in re.findall(r'`([a-z_]+:[a-z_0-9]+)`',s)); assert len(FORBID)>120,len(FORBID)
# ------------------------------------------------------------------ chests, signs, boards
ONE={'iron_hoe','iron_pickaxe','water_bucket','lava_bucket','mysticalagriculture:experience_capsule'}; SIX={'honey_bottle','bucket'}
USED_=set()
def kitbox(*L):
    """chest content: 'id*count' or (id,count,components)"""
    out=[]; s=0
    for q in L:
        comp=''
        if isinstance(q,tuple): i,n,comp=q
        else: i,_,n=q.partition('*'); n=int(n or 1)
        full=i.replace('ma:','mysticalagriculture:').replace('mad:','mysticalagradditions:') if not i.startswith('mad:') else i.replace('mad:','mysticalagradditions:'); full=full if ':' in full else 'minecraft:'+full; assert full not in FORBID,('a quest asks for',full); USED_.add(full); m=1 if i in ONE or full in ONE else 16 if i in SIX else 64
        while n>0: c=min(n,m); out.append('{Slot:%db,id:"%s",count:%d%s}'%(s,full,c,(',components:'+comp) if comp else '')); s+=1; n-=c
    assert s<=27,s; return '{Items:[%s]}'%','.join(out)
def chest(u,y,w,f,box): P1(u,y,w,f'{CHEST}[facing={f},type=single,waterlogged=false]',box)
def lines(L,n): return [q for l in L for q in textwrap.wrap(l,n)]
def say(u,y,w,f,L,s=.3,col='#ffffff',bold=False,bg=0,width=900):
    """several lines, the lowest at height y; u,w = exact place of the plane; returns the height above them"""
    text(CX+u,y,CZ+w,f,'\\n'.join(L),col,s,bold,bg,width); return y+.25*s*len(L)+.02
def front(u,w,f,d=.56): a,b=D4[f]; return u+.5+a*d,w+.5+b*d
PLANT=re.compile(r'grass|fern|flower|tulip|orchid|poppy|dandelion|allium|lilac|rose|torchflower|lily|petals|peony|daisy|bluet|bush')
def clear(u,y,w,f,depth=3,half=1):
    """no flower or tall grass between a board and the one who reads it"""
    a,b=D4[f]; rx,rz=RIGHT[f]; n=0
    for d in range(0,depth+1):
        for r in range(-half,half+1):
            for k in range(3):
                c=(u+a*d+rx*r,y+k,w+b*d+rz*r); i=GT(*c)
                if i and PLANT.search(name(i)) and not name(i).split(':')[1].startswith('potted'): P1(*c,'air'); n+=1
    return n
def board(u,y,w,f,n,title,quests,hint,box,icon,sides=True):
    """a numbered station: chest in the cell u/y/w looking to f, a dark board behind it, lamps beside it, the thing it is about above it"""
    a,b=D4[f]; rx,rz=RIGHT[f]
    for r in(-1,0,1):
        pu,pw=u-a+rx*r,w-b+rz*r
        P1(pu,y,pw,MARB); P1(pu,y+1,pw,PANEL); P1(pu,y+2,pw,PANEL); P1(pu,y+3,pw,CUTS)
        if r and sides: P1(u+rx*r,y,w+rz*r,LAMP);
        for k in(1,2):
            if GT(u+rx*r,y+k,w+rz*r): P1(u+rx*r,y+k,w+rz*r,'air')
    clear(u,y,w,f); chest(u,y,w,f,box); x,z=front(u-a,w-b,f)
    H=lines([hint],46); Q=lines([quests],46); low=y+2.9-.25*.62-.04-(len(Q)+len(H))*.1-.07; assert low>y+1.08,('the board is too small for its text',n,round(low-y,2))
    h=say(x,low,z,f,H,.4); h=say(x,h+.03,z,f,Q,.4,'#ffe9a8'); say(x,y+2.9-.25*.62,z,f,[f'{n}  {title}'],.62,'#ffd76a',True)
    itemshow(CX+u-a+.5,y+3.95,CZ+w-b+.5,icon,.8)
def sign(u,y,w,f,n,title,quests,hint,cols=52):
    """the same words on a sign that hangs in the air above a row of machines; y = lower edge"""
    H=lines([hint],cols); Q=lines([quests],cols) if quests else []; h=say(u,y,w,f,H,.32,'#ffffff',bg=DARK); h=say(u,h,w,f,Q,.32,'#ffe9a8',bg=DARK) if Q else h; say(u,h,w,f,[f'{n}  {title}' if n else title],.52,'#ffd76a',True,bg=DARK)
KIT={1:('bone_meal*16','bowl','diamond*3','dirt*64','iron_hoe','iron_ingot*16','stone*16','water_bucket','wheat_seeds*192'),2:('iron_pickaxe','torch*64'),3:('diamond*16',),
 4:('clay_ball*16','copper_ingot*4','diamond*4','dirt*20','glass_bottle*4','gold_ingot*24','gravel*16','iron_ingot*4','red_wool*9','stick*4','stone*32','wheat_seeds*16'),5:('diamond*6','iron_ingot*8','stick*8','stone*8'),
 6:('glass*12','gold_ingot*2','iron_ingot*6','ma:soul_dust*48','stick'),7:('coal*64','diamond*4','iron_ingot*40','redstone*12','stick*16','stone*3'),
 8:('book','diamond*2','iron_ingot','ma:soulstone*3','obsidian*4','wheat_seeds')+tuple(('ma:experience_capsule',1,'{"mysticalagriculture:experience_capsule":1200}') for _ in range(4)),
 9:('clay_ball*12','dirt*12','glass*4','gold_ingot*18','gravel*12','lava_bucket*4','ma:soulstone*20','orange_wool*5','short_grass*4','water_bucket*4','wheat_seeds*3'),10:('diamond_block*2','wheat_seeds*2','mad:dragon_scale*8','mad:withering_soul*2'),
 11:('brain_coral_block*4','cactus*4','chorus_fruit*4','cyan_dye*4','dirt*4','end_stone*8','fire_coral_block*4','honey_bottle*8','honeycomb*8','horn_coral_block*4','ice*4','lime_dye*4','nether_bricks*4','nether_wart*4','netherrack*4','oak_log*4','orange_dye*4','pink_dye*4','potato*4','pumpkin*4','purpur_block*4','quartz*4','sculk*4','soul_sand*4','sugar_cane*4','tube_coral_block*4','wheat_seeds*11'),
 12:('bone_block','bucket','glass*48','iron_ingot*16','ma:soul_dust*196','wheat_seeds*4')}
def box(n): return kitbox(*KIT[n])
def stations():
    # 1 the potting shed at the foot of the first field, beside the main path
    y=LG+1; u=-7
    for w in range(16,21):
        P1(u,y+3,w,CUTS); P1(u+1,y+3,w,CUTS)
        for k in range(3): P1(u,y+k,w,'air'); P1(u+1,y+k,w,'air')
    for w in(16,20): [P1(u+1,y+k,w,DT+'marble_wall') for k in range(3)]
    P1(u,y,16,'barrel[facing=up,open=false]'); P1(u,y+1,16,'potted_azalea_bush'); P1(u,y,17,'composter[level=3]'); P1(u,y,19,'crafting_table'); P1(u,y,20,'smooth_quartz'); P1(u,y+1,20,LAMP);
    for uu in range(u,u+5):
        if name(GT(uu,y-1,15)) in('minecraft:dirt','minecraft:coarse_dirt') and GT(uu,y,15)==0: P1(uu,y-1,15,'grass_block')
    clear(u,y,18,'east',7,3); SLAB=Mix(('calcite',2),('smooth_quartz',2),('polished_diorite',1),noise=3,seed=77)
    for uu in range(u+1,u+7):                                           # from the main path to the chest
        for w in(17,18,19):
            if GT(uu,y,w)==0 and name(GT(uu,y-1,w)) in('minecraft:grass_block','minecraft:dirt','minecraft:coarse_dirt'): P1(uu,y-1,w,pick(SLAB,CX+uu,y-1,CZ+w))
    chest(u,y,18,'east',box(1))
    for k in(1,2):
        for w in range(16,21): P1(u-1,y+k,w,PANEL)
    x,z=u+.04,18.5; H=lines(['Water, essence farmland and growth accelerators are ready on all six fields. Start on the two lower ones: ten accelerators work under every plant there. Plant every spare seed until both are full. For the quests craft your own farmland, cans and accelerators: the chest has the parts, you bring essence and 36 shards.'],54); Q=lines(['The First Seeds, The Watering Can, Essence Farmland, Mystical Fertilizer, Rain for Everyone, Growth Accelerators'],54)
    h=say(x,y+1.42,z,'east',H,.4); h=say(x,h+.03,z,'east',Q,.4,'#ffe9a8'); assert h<y+2.8,('the shed is too low for its text',h-y); say(x,h+.03,z,'east',['1  FIELD SHED'],.62,'#ffd76a',True); itemshow(CX+u+1.5,y+4.0,CZ+18.5,M+'inferium_seeds',.8)
    # 2 the grotto
    board(0,LP+1,-30,'south',2,'ORE GROTTO','The Mystic Fields, Prosperity Shards, Soulium','Left (west): Inferium Ore. Behind this board (north): Prosperity Ore. Right (east): Soulium Ore. For the start take 64 Inferium Ore and 40 Prosperity Shards (about 16 ores); the whole chapter needs some 230 shards. The quest Soulium opens after Tertium and Through the Fire.',box(2),M+'inferium_ore')
    # 3 the pavilion
    board(-24,LG+1,27,'east',3,'CRYSTAL TABLE','A Crystal of Power, Prudentium, Tertium, Imperium, Supremium, Insanium, The Master Crystal','Craft all crystals and essences right here: the terminal on the left shows your whole storage. Make the Master Infusion Crystal from your first four Insanium Essences: it never wears out.',box(3),'matc:inferium_crystal',sides=False)
    # 4 the altar place
    board(-5,LP+1,4,'east',4,'INFUSION ALTAR','The Infusion Altar, Grow Anything, A Field of Iron, Fields of Gold, Diamonds on a Stem','Seed base on the altar, the eight other things on the pedestals, then right-click the altar with your wand. The chest has the parts for your own altar and wand (plus one Inferium Essence) and the things for Air, Dirt, Iron, Copper, Gold and Diamond Seeds.',box(4),M+'infusion_altar',sides=False)
    # 9 and 10 on the summit, left and right of the dragon
    board(-7,LS+1,-28,'south',9,'AWAKENING CIRCLE','The Awakening','Ten essences each of air, earth, water and fire into the four vessels, a Supremium Block on the altar, one Cognizant Dust on every pedestal, then your wand. Craft the new block into essences: they are what the quest wants. The chest has the things for Earth, Water and Fire Seeds and for an altar of your own; those for Air Seeds lie at station 4.',box(9),M+'awakening_altar')
    board(7,LS+1,-28,'south',10,'CRUX GARDEN',"The Dragon's Seed, A Field of Stars, Master of the Fields",'Two plots wait beside the waterfall: crux into the opening, seeds on top. Each plot costs 8 Insanium Essence: 4 for the crux (crafting table), 4 for the seeds (altar, station 4). Scales and souls lie in the chest (the Ender Dragon and the Wither drop more), the six Nether Stars come from your storage. The quests open after Insanium and The Last Nightmare (dragon) or The Wither (star).',box(10),MD+'dragon_egg_crux')
    # 11 beside the last field
    board(25,LC+1,-17,'west',11,'TREASURE ROWS','Free play: quartz, logs, corals, honey, end stone ...','The chest holds the things for one seed of each: ice, wood, nature, nether, nether quartz, coral, honey, sculk, dye, end and dirt. You add shards and essence; the things for fire lie at station 9. Start with one plant per kind and plant the second seeds (the harvester puts them into your storage) until a row of nine is full.',box(11),M+'nature_seeds')
    for u,y,w in((-5,LS+1,-28),(5,LS+1,-28),(25,LC+1,-15)):               # a crafting grid where the storage terminals are far away
        assert GT(u,y,w)==0 and GT(u,y-1,w),('no room for a crafting table',u,y,w); P1(u,y,w,'crafting_table')
def fieldsigns():
    NOTE=['Ten accelerators under every plant. First Inferium, later Fire, Water, Earth, Air.','A second field of Inferium: half as much again on this soil.','Best for: Iron, Copper, Redstone. Also: Fire, Water, Earth, Air, Dirt','Best for: Experience, Gold, Lapis','Best for: Diamond, Emerald','Best for Inferium: three and a half per plant. No tier 6 plants here.']
    for k,(cu,cw,y) in enumerate(FIELD):
        x,z=front(cu,cw+5,'south'); say(x,y+.42,z,'south',[TIER[k].upper()+' FARMLAND'],.62,HEX[k],True); say(x,y+.2,z,'south',[NOTE[k]],.3)
# ------------------------------------------------------------------ crux plots
def cruxes():
    for s,t,ic in((-1,'DRAGON EGG','dragon_egg_seeds'),(1,'NETHER STAR','nether_star_seeds')):
        u=s*6; w=-18; y=LS+1
        for yy in range(LS-8,LS+1): P1(u,yy,w,M+'inferium_growth_accelerator')
        for a in(-1,0,1):
            for b in(-1,0,1):
                if (a,b)==(0,0): continue
                P1(u+a,y,w+b,'air' if (a,b)==(0,-1) else MARB); P1(u+a,y+1,w+b,'air' if (a,b)==(0,-1) else 'waxed_oxidized_copper_grate[waterlogged=true]' if (a,b) in((-1,0),(1,0)) else 'smooth_quartz')
        P1(u,y,w,'air'); P1(u,y+1,w,MD+'insanium_farmland[moisture=7]'); P1(u,y,w-2,st(DT+'marble_stairs',facing='south',half='bottom'))
        for a in(-1,1): P1(u+a,y+2,w+1,DT+'marble_wall'); P1(u+a,y+3,w+1,'betterend:iron_bulb_lantern_purple' if s<0 else 'betterend:iron_bulb_lantern_white')
        say(u+.5,y+3.12,w+1.02,'north',['1. Put the crux into the opening.','2. Plant the seeds on top of the soil above.'],.27,bg=DARK); say(u+.5,y+3.29,w+1.02,'north',[t],.5,'#c46bff' if s<0 else '#ffe9a8',True,bg=DARK)
        for a in(-1,0,1): P1(u+a,y+2,w+1,PANEL) if a==0 else None
# ------------------------------------------------------------------ harvester units
def harvesters():
    for k,(cu,cw,y) in enumerate(FIELD):
        w=cw-5; P1(cu,y+1,w,M+'harvester[facing=south,running=false]','{energy:400000,upgrade_inventory:{stacks:[{id:"mysticalagriculture:imperium_upgrade",count:1}]}}')
        P1(cu,y,w,'hopper[enabled=true,facing=down]'); fixkit.wake(CX+cu,y-1,CZ+w,'toms_storage:inventory_interface')
        P1(cu+1,y+1,w,MARB); P1(cu+1,y+2,w,'lever[face=floor,facing=south,powered=true]'); P1(cu-1,y+1,w,MARB)
        say(cu+.5,y+2.28,w+.5,'south',['Flip the lever and it harvests and replants','by itself, straight into your storage.'],.28,bg=DARK); say(cu+.5,y+2.44,w+.5,'south',['HARVESTER'],.46,'#ffd76a',True,bg=DARK)
        TOM.append((CX+cu,y-2,CZ+w)); POW.append((CX+cu-1,y-1,CZ+w)); RISE.append([(CX+cu-1,y+1,CZ+w),(CX+cu-1,y,CZ+w)])
TOM=[]; POW=[]; RISE=[]            # places that need storage / power; cells that are cable already
# ------------------------------------------------------------------ the two glass houses
def terminal(u,y,w,f,feet=1):
    """storage terminal that looks away from its pillar; f = direction to the pillar; the pillar carries the cable, painted like marble"""
    a,b=D4[f]; pu,pw=u+a,w+b
    for k in range(-feet,1): P1(pu,y+k,pw,MARB)
    P1(pu,y+1,pw,LAMP); P1(u,y,w,f'toms_storage:crafting_terminal[facing={f},pos=center]'); P1(u,y-1,w,DT+'marble' if feet else 'smooth_quartz')
    PIL.append([(CX+pu,y+k,CZ+pw) for k in range(-feet-1,1)]); TOM.append((CX+pu,y-feet-2,CZ+pw))
PIL=[]
E=lambda *q:['mysticalagriculture:'+i+'_essence' if ':' not in i else i for i in q]
def store(cu,cw,y):
    """drawers for the harvest: every kind of essence has its own compartment before the first one is grown"""
    z=cw-7; W='storagedrawers:pale_oak_full_drawers_%d[facing=south]'; I_='mysticalagriculture:'
    top=[E('inferium'),E('prudentium'),E('tertium'),[I_+'prosperity_shard'],E('imperium'),E('supremium'),[MD+'insanium_essence']]
    mid=[E('air','earth','water','fire'),E('dirt','wood','nature','ice'),E('stone','deepslate','coal','iron'),None,E('copper','gold','lapis_lazuli','redstone'),E('experience','diamond','emerald','obsidian'),[I_+'dragon_egg_essence',I_+'nether_star_essence',I_+'awakened_supremium_essence',I_+'cognizant_dust']]
    low=[E('nether','nether_quartz','glowstone','end'),E('coral','honey','dye','sculk'),E('cow','chicken','zombie','creeper'),None,E('skeleton','enderman','ghast','blaze'),E('amethyst','netherite','mystical_flower','rubber'),[I_+'inferium_seeds',I_+'fertilized_essence',I_+'soulium_dust',I_+'soul_dust']]
    for v,row in((3,top),(2,mid),(1,low)):
        for du,g in zip(range(-3,4),row):
            if g is None: P1(cu+du,y+v,z,'storagedrawers:controller[facing=south]' if v==2 else 'storagedrawers:controller_io'); continue
            g=[i for i in g if known(i)]; n=1 if len(g)==1 else 4; q=['{Item:{id:"%s",count:1},Count:0}'%i for i in g]+['{}']*(n-len(g))
            P1(cu+du,y+v,z,W%n,'{Drawers:[%s],Upgrades:[{Slot:0b,id:"storagedrawers:iron_storage_upgrade",count:1}],Lock:3b}'%','.join(q)); GOODS.update(g)
    for du in range(-3,4): P1(cu+du,y+4,z,'waxed_oxidized_cut_copper')
    c=(CX+cu,y,CZ+z); fixkit.wake(*c,'toms_storage:inventory_cable_connector[facing=up]'); fixkit.merge(*c,FIRST); TOM.append((c[0],y-1,c[2]))
    say(cu+.5,y+4.32,z+1.06,'south',['ESSENCE STORE'],.62,'#ffd76a',True); say(cu+.5,y+4.14,z+1.06,'south',['Your essences land here first, all the rest in your big storage.'],.28)
GOODS=set(); ITEMS_=set()
def known(i):
    """does the item exist in the pack? (item models of the mod's jar)"""
    if not ITEMS_:
        import zipfile, glob
        for j in glob.glob(os.path.dirname(kit.BASE)+'/srv190/mods/*ystical*'):
            for n in zipfile.ZipFile(j).namelist():
                m=re.match(r'assets/(mysticalag\w+)/items/([\w]+)\.json$',n)
                if m: ITEMS_.add(m[1]+':'+m[2])
        assert len(ITEMS_)>300,len(ITEMS_)
    if i.startswith('mysticalag') and i not in ITEMS_: LOST.add(i); return False
    return True
LOST=set()
def powered(u,y,w,s,data):
    """a machine on the floor cell u/y/w: that cell becomes a cable that looks like the floor"""
    P1(u,y+1,w,s,data); RISE.append([(CX+u,y,CZ+w)]); POW.append((CX+u,y-1,CZ+w))
def workshop():
    cu,cw,y=-36,-2,LB; UP='{energy:%d,upgrade_inventory:{stacks:[{id:"mysticalagriculture:%s_upgrade",count:1}]}}'; store(cu,cw,y); u=cu-3
    # smithy: west wall, northern half
    P1(u,y+1,cw-5,'smithing_table'); P1(u,y+1,cw-4,M+'tinkering_table[facing=east]'); chest(u,y+1,cw-3,'east',box(5)); P1(u,y+1,cw-2,'anvil[facing=south]')
    sign(u+.6,y+2.55,cw-3,'east',5,'SMITHY','Essence Gear, The Tinkering Table, Sickle and Scythe','On a crafting table two gemstones and two ingots turn diamond gear into essence gear: make the sword, station 8 needs it. Swords take augments from Tertium on, at the Tinkering Table; your own table needs 2 Soulium Dust (station 2). Sneak and right-click: the scythe harvests a whole area.')
    # machines: west wall, southern half
    P1(u,y+1,cw+1,'crafting_table'); powered(u,y,cw+2,M+'furnace[facing=east,running=false]',UP%(160000,'inferium')); powered(u,y,cw+3,M+'seed_reprocessor[facing=east,running=false]',UP%(160000,'inferium')); chest(u,y+1,cw+4,'east',box(7)); powered(u,y,cw+5,M+'ore_infuser[facing=east,running=false]',UP%(160000,'inferium'))
    sign(u+.6,y+2.55,cw+3.5,'east',7,'MACHINE HALL','Mystical Machines, The Harvester, The Seed Reprocessor, The Ore Infuser','Furnace, Reprocessor and Ore Infuser have power. For your own Harvester, Reprocessor and Infuser: the chest, 12 Soulium Dust and 24 shards.')
    terminal(cu+2,y+2,cw+4,'east'); text(CX+cu+2.44,y+3.4,CZ+cw+4.5,'west','STORAGE','#8ff0e4',.4)
    for dw in(-6,6): P1(cu+3,y+1,cw+dw,'flowering_azalea' if dw>0 else 'potted_flowering_azalea_bush') if GT(cu+3,y+1,cw+dw)==0 else None
    P1(cu+3,y+1,cw-5,'smooth_quartz'); P1(cu+3,y+2,cw-5,'potted_azalea_bush'); P1(cu+3,y+1,cw-4,'raft:flower_box[facing=west]' if 'raft:flower_box' in B and 'facing' in B['raft:flower_box']['p'] else 'smooth_quartz_slab'); x=cu+4.06
    text(CX+cu-3.9,y+4.55,CZ+cw+.5,'west','WORKSHOP','#8ff0e4',.8) if 0 else None
def soulhouse():
    cu,cw,y=36,-2,LB; S_B='mysticalagriculture:'; u=cu+3
    for du in range(-3,4):
        for dw in range(-7,8): P1(cu+du,y,cw+dw,S_B+('soulstone_smooth' if (du+dw)%2 else 'soulstone_bricks'))
    for du in range(-3,4):
        for v in(1,2,3): P1(cu+du,y+v,cw-7,'bookshelf' if (du+v)%3 else 'chiseled_bookshelf[facing=south,'+','.join(f'slot_{i}_occupied={"true" if (i*7+du*3+v)%4 else "false"}' for i in range(6))+']')
        P1(cu+du,y+4,cw-7,'waxed_oxidized_cut_copper')
    P1(cu,y+1,cw-5,M+'enchanter[facing=south]'); chest(cu+2,y+1,cw-5,'south',box(8)); P1(cu-2,y+1,cw-5,'lectern[facing=south,has_book=true,powered=false]','{Book:{%s},Page:0}'%bookitem(*BOOK2))
    for du in(-1,1): P1(cu+du,y+1,cw-5,'candle[candles=3,lit=true,waterlogged=false]' if du<0 else 'purple_candle[candles=4,lit=true,waterlogged=false]')
    sign(cu+.5,y+2.45,cw-5.6,'south',8,'ENCHANTER STUDY','The Enchanter, Cognizant Dust','Craft your own Enchanter first (chest, 2 Soulium Dust, 4 shards): it opens the quest Cognizant Dust. The four full capsules are for your Experience Seeds (Infusion Altar, 4 Imperium Essence). 64 Experience Essence and 3 Supremium Essence write Mystical Enlightenment on your essence sword: BEFORE you fight the dragon or the Wither.',60)
    powered(u,y,cw-3,M+'soul_extractor[facing=west,running=false]','{energy:160000,upgrade_inventory:{stacks:[{id:"mysticalagriculture:inferium_upgrade",count:1}]}}'); chest(u,y+1,cw-2,'west',box(6)); P1(u,y+1,cw-1,S_B+'soulstone_bricks_wall'); P1(u,y+2,cw-1,'soul_lantern[hanging=false]'); P1(u,y+1,cw-4,S_B+'soulstone_bricks_wall'); P1(u,y+2,cw-4,'soul_lantern[hanging=false]')
    sign(u+.4,y+2.75,cw-2,'west',6,'SOUL CORNER','Bottled Souls','Dagger and four jars: the chest, 14 Soulium Dust, 24 shards. Strike the last blow with the Soulium Dagger and an empty Soul Jar in your pocket. Or put drops and a Soul Jar into the Soul Extractor.',44)
    chest(u,y+1,cw+3,'west',box(12)); P1(u,y+1,cw+2,S_B+'soulstone_chiseled_bricks'); P1(u,y+2,cw+2,'soul_lantern[hanging=false]'); P1(u,y+1,cw+4,S_B+'soulstone_chiseled_bricks'); P1(u,y+2,cw+4,'soul_lantern[hanging=false]')
    sign(u+.4,y+2.55,cw+3.5,'west',12,'SOUL ROWS','Free play: milk, heads, music discs','Four full jars (8 souls for a cow, 10 for a zombie), a Soulium Seed Base and essence make the seeds of a creature: 10 Soulium Dust and 20 shards for each kind. Good ones: cow, zombie, skeleton, creeper.',44)
    terminal(cu-2,y+2,cw+4,'west'); text(CX+cu-1.44,y+3.4,CZ+cw+4.5,'east','STORAGE','#c9a6ff',.4)
# ------------------------------------------------------------------ altar place, pavilion, heart room, gate
def places():
    # terminal on the altar place, opposite the station
    terminal(5,LP+2,4,'east'); say(5.44,LP+3.15,4.5,'west',['Your whole storage, craft right here'],.27); say(5.44,LP+3.3,4.5,'west',['STORAGE'],.46,'#8ff0e4',True)
    # pavilion: crafting table and terminal beside the station; the board's right end carries the cable
    y=LG+1; P1(-24,y,26,'crafting_table'); P1(-24,y,28,DT+'marble'); P1(-24,y+1,28,'toms_storage:crafting_terminal[facing=west,pos=center]'); PIL.append([(CX-25,y+k,CZ+28) for k in(-1,0,1)]); TOM.append((CX-25,y-2,CZ+28))
    for u,w in((-22,24),(-22,30)): bench_(u,y,w,'south' if w<27 else 'north')
    # heart room: what the three tesseracts do; anything thrown into the chest goes home
    y=149
    P1(0,y,0,'tesseract:tesseract',T_TESS%('SEND','RECEIVE','RECEIVE')); P1(2,y,0,'tesseract:tesseract',T_TESS%('SEND','RECEIVE','RECEIVE')); P1(-2,y,0,'tesseract:tesseract',T_TESS%('RECEIVE','BOTH','RECEIVE'))
    P1(2,y+1,0,'hopper[enabled=true,facing=down]'); P1(2,y+2,0,f'{CHEST}[facing=south,type=single,waterlogged=false]'); P1(0,y+1,0,GOLD); P1(-2,y+1,0,GOLD)
    for side,w0,w1 in(('south',.9,1.12),('north',.1,-.12)):               # the only way in is from the north-west
        say(.5,y+3.05,w0,side,['Three tesseracts join this island to your base through your private channels.','Build the same anywhere: place a tesseract, choose the channel, done.'],.27,bg=DARK); say(.5,y+3.2,w0,side,['TESSERACTS'],.5,'#ffd76a',True,bg=DARK)
        for u,t,c in((0,['POWER','feeds the fields and machines'],'#8ff0e4'),(2,['STORAGE','drop things into the chest: they go home'],'#ffe9a8'),(-2,['FLUIDS + POWER','put a pump or a pipe beside it'],'#9ecbff')): say(u+.5,y+1.32,w1,side,lines([t[1]],22),.19,'#ffffff',bg=DARK); say(u+.5,y+1.32+.05*len(lines([t[1]],22))+.02,w1,side,[t[0]],.27,c,True,bg=DARK)
    POW0.append((CX,148,CZ)); fixkit.wake(CX,148,CZ,GOLD)
    # gate at the end of the bridge, with the guide on a lectern
    y=LG+1
    for w in(24,30):
        g=max(q for q in range(LG-2,LG+3) if GT(23,q,w))
        for yy in range(g+1,LG+7): P1(23,yy,w,'quartz_pillar[axis=y]' if yy not in(g+1,LG+6) else 'chiseled_quartz_block')
        P1(23,LG+7,w,LAMP)
    for w in range(25,30): P1(23,LG+6,w,MARB if w in(25,29) else 'waxed_oxidized_cut_copper'); P1(23,LG+7,w,CUTS)
    P1(23,LG+5,25,st(DT+'marble_stairs',facing='north',half='top')); P1(23,LG+5,29,st(DT+'marble_stairs',facing='south',half='top'))
    say(24.06,LG+6.3,27.5,'east',['THE MYSTIC FIELDS'],.9,'#ffd76a',True); say(22.94,LG+6.36,27.5,'west',['TO THE CITADEL'],.7,'#8ff0e4',True)
    P1(21,y,24,'lectern[facing=south,has_book=true,powered=false]','{Book:{%s},Page:0}'%bookitem(*BOOK1)); h=say(21.5,y+1.5,24.5,'south',['1  Field Shed: beside the main path','2  Ore Grotto: behind the waterfall','3  Crystal Table: pavilion, west end','4  Infusion Altar: in front of the waterfall','5, 7  Smithy, Machines: Workshop, west','6, 8, 12  Souls, Enchanter: Soul House, east','9, 10  Awakening, Crux Garden: summit','11  Treasure Rows: beside the top field, east'],.26,bg=DARK)
    h=say(21.5,h,24.5,'south',['The booklet shows the way through the chapter'],.26,'#ffe9a8',bg=DARK); say(21.5,h,24.5,'south',['GUIDE: WHERE IS WHAT'],.44,'#ffd76a',True,bg=DARK)
    # names of the four vessels
    for (u,w),t,c in(((-2,-2),'AIR','#ffffff'),((2,-2),'EARTH','#9be35a'),((-2,2),'WATER','#6fb7ff'),((2,2),'FIRE','#ff9a3c')): text(CX+u+.5,LS+2.2,CZ+SUM[1]+w+.5,'south',t,c,.42)
    # names over the doors of the glass houses
    text(CX-32+1.06,LB+4.36,CZ-1.5,'east','WORKSHOP','#ffd76a',.62); text(CX+32-.06,LB+4.36,CZ-1.5,'west','SOUL HOUSE','#d9b3ff',.62); text(CX-35.5,LB+4.36,CZ+7.06,'south','WORKSHOP','#ffd76a',.62); text(CX+36.5,LB+4.36,CZ+7.06,'south','SOUL HOUSE','#d9b3ff',.62)
def bench_(u,y,w,f):
    rx,rz=RIGHT[f]
    for i in(-1,0,1):
        if GT(u+rx*i,y,w+rz*i)==0 and GT(u+rx*i,y-1,w+rz*i): P1(u+rx*i,y,w+rz*i,st(DT+'marble_stairs',facing=OPP[f],half='bottom'))
POW0=[]
BOOK1=('The Mystic Fields','The Keeper',[
 'THE MYSTIC FIELDS\n\nThis island is made for one chapter of your quest book. Quests only count what you carry, not what stands here.\n\nTwelve stations have a number and a chest. Not in there: essence, shards, soulium, Cognizant Dust, stars.',
 'WHERE IS WHAT\n\n1: shed beside the main path\n2: behind the waterfall\n3: pavilion, west end of the lawn\n4: altar place\n5, 7: Workshop, west\n6, 8, 12: Soul House, east\n9, 10: summit\n11: beside the top field in the east',
 'THE START\n\nGo behind the waterfall to station 2. Mine 64 Inferium Ore and 40 Prosperity Shards.\n\nCraft your first Inferium Seeds. Station 1 has wheat seeds. The soil is ready, just plant.',
 'FILL TWO FIELDS\n\nPlant on the two lower fields. Every further plant costs 8 essences and one wheat seed.\n\nPlant all spare seeds. After a minute most of a full field is ripe. The watering can helps.',
 'CRYSTAL AND ALTAR\n\nStation 3: Inferium Crystal, then Prudentium. Back at station 1: the better watering can.\n\nStation 4: altar, eight pedestals, wand and your first seeds from the altar.',
 'BETTER SOIL\n\nThe better the soil, the more Inferium falls. Plant Inferium on the upper fields, too: up to three and a half per plant.\n\nThe seeds of a tier like the soil of the same tier best.',
 'TOOLS AND TIERS\n\nStation 5: essence sword, augments, the scythe.\n\nFor every new tier go to station 3, then to 4: iron or copper, gold, diamonds.\n\nExperience Seeds: the capsules are in station 8.',
 'MACHINES\n\nMine 20 Soulium Ore at station 2.\n\nStation 7: machine frame, harvester, reprocessor, ore infuser.\n\nThen flip the levers: the six harvesters fill the Essence Store in the Workshop.',
 'SOULS\n\nStation 6 in the Soul House: dagger and jars. Station 12 beside it: creature seeds.\n\nStation 8: craft your own Enchanter. It takes 64 Experience Essence: plant every second seed, too.',
 'THE DRAGON\n\nFirst put Mystical Enlightenment on your essence sword. Then the Ender Dragon leaves scales and Cognizant Dust.\n\nIs it dead? Four End Crystals on its portal bring it back. The Wither leaves dust, too.',
 'THE SUMMIT\n\nStation 9: the Awakening Altar.\n\nStation 10: two plots, 8 Insanium Essence each. Put the crux into the opening, plant the seeds on top of the soil above.\n\nNine accelerators wait below.',
 'FREE PLAY\n\nStations 11 and 12 have the things for more seeds: logs, corals, quartz, honey, milk, heads, music discs.\n\nOne seed is enough: plant the second seeds from your storage until a row of nine is full.',
 'LOCKED QUESTS\n\nSome wait for a quest of another chapter:\n\nthe whole chapter for Settled In, Soulium for Through the Fire, the dragon crux for The Last Nightmare, the star crux for The Wither.',
 'CAREFUL\n\nA tier essence (Inferium to Insanium) turns the soil you right-click into its tier. Tertium on field 1: good. Inferium on field 6: a loss.\n\nDragon Egg and Nether Star seeds grow only above a crux, at station 10.',
 'GOOD TO KNOW\n\nPedestal or altar: right-click takes the thing back.\n\nBone meal is wasted here. Mystical Fertilizer works at once, except on tier 6.\n\nHave fun!'])
BOOK2=('Mystical Enlightenment','The Keeper',['MYSTICAL ENLIGHTENMENT\n\nPut an essence sword, axe or scythe into the Enchanter.\n\nAdd 64 Experience Essence and 3 Supremium Essence for level one. It needs no experience levels.','WHY\n\nOnly a boss that falls to such a weapon in your main hand leaves Cognizant Dust. On the summit the dust awakens Supremium.\n\nEach higher level gives more dust.','EXPERIENCE SEEDS\n\nThe four full capsules in the chest are for the Infusion Altar: with a seed base and four Imperium Essences they make Experience Seeds.\n\nDo not empty them.'])
def pagelines(t):
    """how many lines of a book page a text needs (14 fit; vanilla letter widths, 114 pixels)"""
    W=dict.fromkeys("i!',.:;|",2)|{'l':3,'`':3,'t':4,'I':4,' ':4,'(':4,')':4,'*':4,'[':4,']':4,'{':4,'}':4,'"':4,'f':5,'k':5,'<':5,'>':5,'@':7,'~':7}; n=0
    for q in t.split('\n'):
        x=0; n+=1
        for w in q.split(' '):
            l=sum(W.get(c,6) for c in w)
            if x and x+4+l>114: n+=1; x=l
            else: x+=l+(4 if x else 0)
    return n
for _t in BOOK1[2]+BOOK2[2]: assert pagelines(_t)<=14,(pagelines(_t),_t[:40])
# ------------------------------------------------------------------ lines
def cells_of(route): return [(int(q),) for q in route]
def pway(src,tgt,say_=''):
    """cheapest hidden way for an energy cable; returns cells with the block they replace"""
    y0,y1=120,177; TR.T_=TR.table(); cost,hid=TR.costs(y0,y1); ny,nz,nx=cost.shape; idx=lambda c:((c[1]-y0)*nz+(c[2]+248))*nx+(c[0]+272)
    Mx=np.array([i for i,s in enumerate(kit.S) if s and FE.MACHINE.match(s)],kit.V.dtype); cost[np.isin(kit.V[y0-32:y1-32],Mx)]=0; t=np.zeros(ny*nz*nx,np.uint8)
    for c in tgt: cost[c[1]-y0,c[2]+248,c[0]+272]=2; t[idx(c)]=1
    s=np.array([idx(c) for c in src],np.uint32); out=np.zeros(20000,np.uint32); tot=ctypes.c_int64(); n=TR.LIB.route(cost.ctypes.data,ny,nz,nx,s.ctypes.data,len(s),t.ctypes.data,out.ctypes.data,len(out),ctypes.byref(tot)); assert n>0,('no way',say_,tgt)
    W=[(int(q%nx)-272,int(q//(nx*nz))+y0,int(q//nx%nz)-248) for q in out[:n]]; L=[(c,None if hid[c[1]-y0,c[2]+248,c[0]+272] else fixkit.look(c)) for c in W if c not in WIRES]; assert all(get(*c) for c,_ in L),('through the air',say_,[c for c,_ in L if not get(*c)][:4]); print('  power',say_,len(L),'cells, painted',sum(1 for _,l in L if l),'price',tot.value); return L
def lay_power():
    for c in POW0: WIRES[c]=('superconductor',fixkit.look(c))
    for R in RISE:
        for c in R: WIRES[c]=('superconductor',fixkit.look(c))
    keep=dict(WIRES)
    for c in keep: put1(*c,'techreborn:superconductor_cable'); fixkit.WAKE.discard(c)
    trunk=[(CX,147,CZ)]; L=[(trunk[0],fixkit.look(trunk[0]))]; net=set(POW0)|set(trunk); WIRES[trunk[0]]=('superconductor',None); put1(*trunk[0],'techreborn:superconductor_cable')
    for c in sorted(POW,key=lambda c:abs(c[0]-CX)+abs(c[2]-CZ)):
        for q,l in pway(net,[c],str((c[0]-CX,c[1],c[2]-CZ))): WIRES[q]=('superconductor',l); put1(*q,'techreborn:superconductor_cable'); net.add(q)
    tech.lay_wires(); fixkit.WAKE.update(WIRES); print('power cells',len(WIRES))
def lay_storage():
    G_=FE.nets(); main=next(g for g in G_ if (-3,149,-30) in g); print('big storage',len(main),'cables'); own=set(main)
    for P in PIL:
        fr={c:fixkit.look(c) for c in P}; fixkit.tom(P,fr); own|=set(P); FRC.update(fr)
    # under the bridge first: one beam below the deck, so that the line never hangs in the air
    net=set(main); first=(CX+4,146,CZ+10); new,fr=FE.way(net,[first],own,120,177,'  storage over the bridge'); fixkit.tom(new,fr); net|=set(new); own|=set(new); FRC.update(fr)
    for c in sorted(TOM,key=lambda c:abs(c[0]-CX)+abs(c[2]-CZ)):
        if c in net: continue
        new,fr=FE.way(net,[c],own|net,120,177,'  storage '+str((c[0]-CX,c[1],c[2]-CZ))); fixkit.tom(new,fr); net|=set(new); own|=set(new); FRC.update(fr)
    print('storage cells',len(net-main)); return net-main
FRC={}
def ward():
    x,y,z=WD.spot(CX,CZ-4,far=20,y0=118,y1=147); node(x,y,z,'up'); RF.environment(x,y+1,z,('peaceful',),54,112,198); print('ward at',(x-CX,y+1,z-CZ))
def posts():
    """wireless charging for the player's gear, like everywhere in the base: a charging station with three shared storage units in the rock"""
    ok=np.array([s.split('[')[0] in tuple('minecraft:'+q for q in WD.ROCK) for s in kit.S]); fr=lambda p:bool(ok[get(*p)]); nb=lambda p:[(p[0]+a,p[1]+b,p[2]+c) for a,b,c in VEC.values()]; n=0
    for name_,U,Y,W in(('altar place',0,LP,2),('front lawn',0,LG,24),('summit',0,LS,-24),('west',-24,LB,0),('east',24,LB,0)):
        best=None; X,Z=CX+U,CZ+W
        for y in range(Y-2,Y-12,-1):
            for z in range(Z-7,Z+8):
                for x in range(X-7,X+8):
                    d=(x-X)**2+(z-Z)**2+(1.2*(y-Y))**2
                    if best and d>=best[0] or not fr((x,y,z)): continue
                    N_=[(k,(x+a,y+b,z+c)) for k,(a,b,c) in VEC.items()]
                    if not all(fr(q) for _,q in N_): continue
                    g=[(k,q) for k,q in N_ if all(fr(r) for r in nb(q) if r!=(x,y,z))]; g.sort(key=lambda e:e[0]=='up')
                    if len(g)>=3: best=(d,(x,y,z),g[:3])
        if not best: print('no room for a charging post at',name_); continue
        d,p,g=best
        for k,q in g: su(*q,INV[k]); fixkit.WAKE.add(q)
        ep(*p,'north','charging_station',262144,(),'upgrade_module_inventory:%s'%fixkit.slots((0,'energizedpower:energy_capacity_upgrade_module_8',1),(1,'energizedpower:range_upgrade_module_3',1))); fixkit.WAKE.add(p); n+=1; print('  charging post',name_,(p[0]-CX,p[1],p[2]-CZ),round(d**.5,1))
def citadel():
    """a short path from the bridge to the ring path of the citadel"""
    PAL=Mix(('polished_andesite',3),('stone_bricks',3),('smooth_stone',2),('calcite',1),noise=3,seed=791); P=[(-3,-62),(1,-64),(6,-64),(10,-62.4),(13,-61)]; n=0; done=set()
    for (a,b),(c,d) in zip(P,P[1:]):
        for i in range(41):
            t=i/40; px,pz=a+(c-a)*t,b+(d-b)*t
            for x in range(round(px)-2,round(px)+3):
                for z in range(round(pz)-2,round(pz)+3):
                    if (x,z) in done or math.hypot(x-px,z-pz)>1.3: continue
                    y=next((q for q in range(162,156,-1) if name(get(x,q,z))=='minecraft:grass_block'),None)
                    if y is None: continue
                    done.add((x,z)); put1(x,y,z,pick(PAL,x,y,z)); n+=1
                    q=get(x,y+1,z)
                    if q and not B[name(q)].get('full') and not B[name(q)].get('be'): put1(x,y+1,z,'air')
                    if get(x,y+2,z) and re.search('flower|grass|fern|lilac|peony|rose',kit.S[get(x,y+2,z)]): put1(x,y+2,z,'air')
    print('path cells on the citadel isle',n)
def garden():
    """scarecrows (they keep Beach Craft's seagulls off the crops), benches, beehives"""
    for u,w,y in((-21,14,LA),(21,14,LA),(-27,0,LB),(27,0,LB),(-25,-20,LC),(24,-21,LC)):
        g=next((q for q in range(y+3,y-4,-1) if GT(u,q,w) and B[name(GT(u,q,w))].get('full')),None)
        if g is None: print('no ground for a scarecrow',u,w); continue
        for h,k in(('lower',1),('upper',2)): P1(u,g+k,w,f'raft:scarecrow[facing=south,half={h}]')
def residents():
    LI.person('mystic','florist',CX-14,LG+1,CZ+27,'Keeper Ilva',4,-90,'jungle',3)
    LI.herd('mystic','rabbit',CX,CZ+28,20,3,152,156,9,['RabbitType:1','RabbitType:3','RabbitType:0'],('grass','calcite','quartz','diorite'),4); LI.herd('mystic','naturalist:butterfly',CX-24,CZ+12,10,3,157,163,12,LI.var('butterfly',3),('grass',),4,1); LI.herd('mystic','naturalist:butterfly',CX+24,CZ+12,10,3,157,163,12,LI.var('butterfly',3),('grass',),4,1)
    LI.herd('mystic','allay',CX,CZ,7,2,LP,LP+1,8,'',None,4,2); LI.stand('mystic','cat',CX+35,LB+1,CZ+2,5,'variant:"minecraft:ragdoll"',0,3)
def build(ns):
    ns_(ns); stations(); fieldsigns(); cruxes(); harvesters(); workshop(); soulhouse(); places(); garden(); citadel()
    lay_storage(); lay_power(); posts(); ward(); fixkit.pulse(); residents(); print('items without a model',sorted(LOST)); print('unknown blocks',kit.UNKNOWN)
