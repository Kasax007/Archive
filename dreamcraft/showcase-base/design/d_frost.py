"""The frost mill under the south flank of the factory: a second plant that makes matter out of water.
Canvas: after d_hoard (the south door of the round hall leads here).  Local coordinates.
One unit is a tower three blocks square with two storeys.  In the middle of each storey stands a fabricator; the recyclers on its four sides push their scrap straight into it.  On two opposite
corners stand the freezers, fed by one kitchen sink between them through a pipe down and a pipe up: a freezer with a speed module makes one snowball per tick, a recycler needs two ticks for one, so
each freezer serves the two recyclers beside it.  The matter goes into a drawer over the lower and one under the upper fabricator.  A beam of trims joins these drawers to the group of the factory;
they share their stock with all the others (balance upgrade) and have no limit, so what the factory cannot use piles up here.
Power comes through a cable plane in the floor and one under the ceiling, each from a storage unit of the shared energy store.

In the wall to the gallery stands the matter forge: six columns make ore out of matter, grind it and send the yield straight into the great storage.  They only work while more matter is there than the
older halls (they stop below 256 in each drawer) and the treasury (GATE in d_hoard) need."""
import math, numpy as np
import kit, fixkit
from kit import *; from arch import *; from rooms import *; import tech
from tech import *
import d_forge as FO
X0,X1=166,208; ZN,ZS=85,93; F0=140; TOP=147; ZC=89
UNITS=[169+6*k for k in range(7)]; PIL=[166+6*k for k in range(8)]
UU='techreborn:uu_matter'; TRIM='storagedrawers:pale_oak_trim' if 'storagedrawers:pale_oak_trim' in B else FO.TRIM; SC='superconductor'; COVER='{id:"minecraft:light_blue_concrete"}'
GOLD='rechiseled:gold_block_polished'; ICE=Mix(('rechiseled:blue_ice_tiles_connecting',4),('packed_ice',3),('rechiseled:blue_ice_slanted_tiles_connecting',2),noise=4,seed=3); SNOW=Mix(('snow_block',8),('calcite',2),noise=4,seed=9)
RIB='rechiseled:blue_ice_pillar_connecting[axis=y]' if 'axis' in B['rechiseled:blue_ice_pillar_connecting']['p'] else 'rechiseled:blue_ice_pillar_connecting'
PANE='connectedglass:borderless_glass_light_blue'; LAMP='pearlescent_froglight[axis=y]'
MADE=[]
def recycler(x,z,frm,to,f,y=F0+1):
    put1(x,y,z,st('techreborn:recycler',facing=f),nbt('PowerAcceptor:{energy:1000L}',FO.cfg(3,{0:frm},{1:(to,)}),FO.ups(4))); MADE.append('recycler')
def freezer(x,z,f,up=False):
    E=lambda s,k:'{Slot:%db,id:"energizedpower:%s_upgrade_module_%d",count:1}'%(k,s,8)
    ep(x,F0+5 if up else F0+1,z,f,'fluid_freezer',4000,(),'"recipe.id":"energizedpower:fluid_freezer/snowball",upgrade_module_inventory:{Items:[%s,%s,%s]}'%(E('speed',0),E('energy_efficiency',1),E('energy_capacity',2)))
    MADE.append('freezer')
    if up: put1(x,F0+4,z,'energizedpower:steel_fluid_pipe[up=connected,down=extract]')
    else: put1(x,F0+2,z,'energizedpower:steel_fluid_pipe[up=extract,down=connected]'); put1(x,F0+3,z,st('cookingforblockheads:light_blue_sink',facing=f))
DRAWER='{Drawers:[{Item:{id:"%s",count:1},Count:0}],Upgrades:[{Slot:0b,id:"storagedrawers:balance_fill_upgrade",count:1},{Slot:1b,id:"storagedrawers:creative_storage_upgrade",count:1}],Lock:3b,Qua:1b}'%UU
TR_='techreborn:'
LUCKY=['minecraft:quartz']+[TR_+q for q in('ruby_gem','sapphire_gem','peridot_gem','red_garnet_gem','yellow_garnet_gem')]+['minecraft:%s'%q for q in('oak_sapling','spruce_sapling','birch_sapling','jungle_sapling','acacia_sapling','dark_oak_sapling','cherry_sapling','pale_oak_sapling','mangrove_propagule')]+[TR_+q for q in('rubber_sapling','sulfur_dust','saltpeter_dust','zinc_dust','brass_dust','phosphorous_dust','magnesium_dust','manganese_dust','cinnabar_dust','pyrite_dust','sphalerite_dust','galena_dust','bauxite_dust','sodalite_dust','netherrack_dust','endstone_dust','basalt_dust','marble_dust','calcite_dust')]
def boxes(x,z,y,up,out):
    """instead of a fabricator: a table that packs nine scraps into a box, and behind it the machine that opens the box"""
    side={0:'west',1:'west',2:'east',3:'east',4:'north',5:'north',6:'south',7:'south',8:'south'}; h=F0+4 if up else F0+2; back='up' if up else 'down'
    put1(x,y,z,st('techreborn:auto_crafting_table',facing='south'),nbt('PowerAcceptor:{energy:10000L}','Items:{Items:[%s]}'%','.join('{Slot:%db,id:"techreborn:scrap",count:1}'%k for k in range(9)),FO.cfg(11,side,{9:(out,)}),FO.ups(3),'locked:1b')); MADE.append('box table')
    put1(x,h,z,st('techreborn:scrapboxinator',facing='south'),nbt('PowerAcceptor:{energy:1000L}',FO.cfg(3,{0:back},{1:(out,)}))); MADE.append('box opener'); su(x+(-1 if up else 1),h,z,'east' if up else 'west')
WORKS=[(171,'andesite'),(173,'diorite'),(175,'granite'),(177,'deepslate'),(179,'cobbled_deepslate'),(181,'blackstone')]
def stoneworks():
    """the wall west of the forge: lava (molten obsidian) and water (a kitchen sink) become six kinds of stone.  Beside them lava runs over soul soil and becomes basalt, a machine breaks it.
    The liquefier hangs on the signal line of the forge, so it only melts obsidian while there is matter to spare"""
    z=ZN; N0='not_connected'; con=lambda **k: dict(dict.fromkeys(('up','down','north','south','east','west'),N0),**k); tile='rechiseled:blue_ice_tiles_connecting'; mod=lambda k,s,n:'{Slot:%db,id:"energizedpower:%s_upgrade_module_%d",count:1}'%(s,k,n)
    G_='energizedpower:golden_fluid_pipe'; S_='energizedpower:steel_fluid_pipe'; box='{Item:{id:"minecraft:obsidian",count:1},Count:0}'
    for x in range(170,191):
        for h in range(F0+1,TOP):
            if (x,h)!=(185,TOP-1): put1(x,h,z,GOLD if h in(F0+1,TOP-1) else RIB if x in(170,184,189) else tile)
    for x,s in WORKS:                                         # machine, below it lava, above it water and a piece of what it makes, behind it the way into the great storage
        ep(x,F0+3,z,'south','stone_solidifier',4000,(),'"recipe.id":"energizedpower:stone_solidifier/%s",upgrade_module_inventory:{Items:[%s,%s]}'%(s,mod('speed',0,1),mod('item_ejector',3,3))); MADE.append('solidifier')
        put1(x,F0+5,z,'minecraft:'+s); put1(x,F0+3,z-1,'toms_storage:inventory_interface')
    odd=[x for x,_ in WORKS]
    for x in range(171,183): put1(x,F0+4,z,st(S_,**con(down='connected' if x in odd else N0,west='connected' if x>171 else N0,east='connected' if x<182 else 'extract')))
    put1(183,F0+4,z,st('cookingforblockheads:light_blue_sink',facing='south'))
    for x in range(171,191): put1(x,F0+2,z,st(G_,**con(up='connected' if x in odd or x==190 else N0,west='connected' if x>171 else N0,east='connected' if x<190 else N0)))
    for x in(172,176,180): wire(SC,(x,F0+3,z),(x,F0+3,z),cover='{id:"minecraft:blue_ice"}'); su(x,F0+3,z-1,'south')
    # the liquefier under a drawer of the group
    x=190; put1(x,TOP-1,z,TRIM); put1(x,F0+5,z+1,'air')
    put1(x,F0+5,z,'storagedrawers:pale_oak_full_drawers_1[facing=south]','{Drawers:[%s],Upgrades:[%s],Lock:3b}'%(box,','.join('{Slot:%db,id:"storagedrawers:%s",count:1}'%k for k in enumerate(('balance_fill_upgrade','one_stack_upgrade','iron_storage_upgrade')))))
    ep(x,F0+4,z,'south','stone_liquefier',4000,(),'"configuration.redstone_mode":1,upgrade_module_inventory:{Items:[%s]}'%mod('item_pulling',3,2)); MADE.append('works liquefier')
    put1(x,F0+3,z,st(G_,**con(up='extract',down='connected'))); wire(SC,(189,F0+4,z),(189,F0+4,z),cover='{id:"%s"}'%RIB.split('[')[0]); su(189,F0+4,z-1,'south')
    for q in(190,191): put1(q,F0+4,z-1,'polished_deepslate'); put1(q,F0+5,z-1,'redstone_wire[east=side,west=side,north=none,south=none,power=0]')
    # basalt: lava, soul soil below, blue ice above
    y=F0+4; put1(188,y,z-1,'lava[level=0]'); put1(187,y,z-1,'basalt[axis=y]'); put1(187,y-1,z-1,'soul_soil'); put1(187,y+1,z-1,'blue_ice')
    for q in((188,y-1,z-1),(188,y+1,z-1),(187,y,z-2),(188,y,z-2)): put1(*q,'polished_blackstone')
    for q in(186,187,188): put1(q,y,z,PANE)
    put1(186,y,z-1,st('techreborn:block_breaker',facing='east'),nbt('PowerAcceptor:{energy:1000L}',FO.cfg(3,{},{1:('down',)}),FO.ups(3))); MADE.append('basalt breaker'); su(186,y+1,z-1,'down')
    put1(186,y-1,z-1,'toms_storage:inventory_interface')
    assert name(get(188,F0+2,z-1)).startswith('toms_storage:inventory_cable'),name(get(188,F0+2,z-1))
    fixkit.tom([(q,F0+4,z-1) for q in range(171,186)]+[(185,F0+3,z-1)]+[(q,F0+2,z-1) for q in(185,186,187)])
    text(177.5,F0+1.32,z+1.06,'south','THE STONE WORKS','#ffe9a0',.5); text(177.5,F0+1.08,z+1.06,'south','molten obsidian + water: every stone a builder needs, made from spare matter','#cfeeff',.2); text(187.5,F0+3.2,z+1.06,'south','basalt','#ffe9a0',.26)
def lucky():
    """the east wall: 34 drawers without a limit for what only comes out of scrap boxes; everything else in the boxes is thrown away.
    A small net of its own sorts: interface between the two openers -> golden pipe over the way -> core behind the wall -> controller of the drawers, or (lowest) the trash can"""
    x=X1+1; Y=range(F0+1,F0+6); mid=(x,F0+3,ZC); L=[(x,y,z) for y in reversed(Y) for z in range(86,93) if (x,y,z)!=mid]; assert len(L)==len(LUCKY),(len(L),len(LUCKY))
    for c,i in zip(L,LUCKY): put1(*c,'storagedrawers:pale_oak_full_drawers_1[facing=west]','{Drawers:[{Item:{id:"%s",count:1},Count:0}],Upgrades:[{Slot:0b,id:"storagedrawers:creative_storage_upgrade",count:1}],Lock:3b,Qua:1b}'%i)
    for z in range(86,93): put1(x,F0+6,z,GOLD)
    u=UNITS[-1]; y=F0+3; put1(u,y,ZC,'toms_storage:inventory_interface'); G_='{id:"%s"}'%GOLD
    put1(x+1,y,ZC+1,'storagedrawers:controller[facing=east]'); put1(x+1,y,ZC-3,FO.TRASH)
    N=[(a,y,ZC) for a in range(u+1,x+1)]; fixkit.tom(N+[(x+1,y,ZC-1)],{c:G_ for c in N}); fixkit.wake(x+1,y,ZC,'toms_storage:inventory_connector')
    fixkit.wake(x+1,y,ZC-2,'toms_storage:inventory_cable_connector[facing=north]'); fixkit.merge(x+1,y,ZC-2,FO.LAST)
    # the great storage sees the wall as well
    put1(x+1,y+2,ZC+1,'storagedrawers:controller_io'); fixkit.wake(x+2,y+2,ZC+1,'toms_storage:inventory_cable_connector[facing=west]'); fixkit.merge(x+2,y+2,ZC+1,FO.LAST.replace('"lowest"','"high"'))
    # its trunk comes up in the corner of the cellar, (219,144,89); the cables nearer by belong to the net that only feeds machines
    assert name(get(x+10,F0+4,ZC)).startswith('toms_storage:inventory_cable'),name(get(x+10,F0+4,ZC))
    fixkit.tom([(q,y+2,ZC+1) for q in range(x+3,x+11)]+[(x+10,y+1,ZC+1)])
    text(x-.04,F0+6.42,ZC+.5,'west','THE LUCKY WALL','#ffe9a0',.62); text(x-.04,F0+6.14,ZC+.5,'west','178 surprises are in the scrap boxes.  What has a drawer here piles up, the rest is thrown away.','#cfeeff',.2)
SEVEN=['andesite','diorite','granite','deepslate','cobbled_deepslate','basalt','lapis_lazuli']
def bridge():
    """stone works and forge hang on the net of the mob farms, whose drawers know neither the six stones nor lapis: a door in one direction, for these goods only, into the great storage, whose trunk runs below"""
    x,z=220,84
    for y in(F0-1,F0+2): assert name(get(x-1,y,z)).startswith('toms_storage:inventory_cable'),name(get(x-1,y,z))
    for y in range(F0-1,F0+3): assert name(get(x,y,z))=='minecraft:stone',name(get(x,y,z))
    put1(x,F0,z,'toms_storage:inventory_interface'); fixkit.tom([(x,F0-1,z),(x,F0+2,z)]); fixkit.wake(x,F0+1,z,'toms_storage:inventory_cable_connector[facing=down]')
    f='{id:"toms_storage:item_filter",count:1,components:{"toms_storage:simple_item_filter":{stacks:[%s],match_component:0b,allow_list:1b}}}'%','.join('{id:"minecraft:%s",count:1}'%q for q in SEVEN)
    fixkit.merge(x,F0+1,z,FO.LAST.replace('"lowest"','"normal"').replace('filter:{}','filter:'+f))
def unit(x):
    z=ZC; lucky_=x==UNITS[-1]
    for up in(False,True):
        y=F0+5 if up else F0+1; out='down' if up else 'up'
        if lucky_: boxes(x,z,y,up,out)
        else: put1(x,y,z,st('techreborn:matter_fabricator',facing='south'),nbt('PowerAcceptor:{energy:1000000L}',FO.cfg(12,{0:'west',1:'east',2:'north',3:'south'},{s:(out,) for s in range(6,11)}),FO.ups(3))); MADE.append('fabricator')
        recycler(x+1,z,'south','west','east',y); recycler(x,z+1,'east','north','south',y); recycler(x-1,z,'north','east','west',y); recycler(x,z-1,'west','south','north',y)
        freezer(x+1,z+1,'south',up); freezer(x-1,z-1,'north',up)
        if not lucky_: put1(x,F0+4 if up else F0+2,z,'storagedrawers:pale_oak_full_drawers_1[facing=south]',DRAWER)
        # power: a cross of cables under the lower and over the upper storey, one storage unit behind its middle
        h=TOP-1 if up else F0
        for a in((x-1,h,z),(x+1,h,z),(x,h,z-1),(x,h,z+1)): wire(SC,(x,h,z),a,cover=COVER)
        wire(SC,(x+1,h,z+1),(x,h,z+1),cover=COVER); wire(SC,(x-1,h,z-1),(x,h,z-1),cover=COVER); su(x,TOP if up else F0-1,z,'down' if up else 'up')
    # the two free corners: crystals of ice grow from the floor and from the ceiling
    for a,b in((x+1,z-1),(x-1,z+1)):
        for y,s in((F0+1,'rechiseled:blue_ice_chiseled_connecting'),(F0+2,'betterend:aurora_crystal'),(F0+3,'amethyst_cluster[facing=up,waterlogged=false]'),(F0+5,'amethyst_cluster[facing=down,waterlogged=false]'),(F0+6,'betterend:aurora_crystal')): put1(a,y,b,s)
STONE='minecraft:stone'
FORGE=[(192,'emerald_ore','UUUU UUS ',None),(194,'diamond_ore','UU UUUUS ',None),(198,'glowstone','UU       ',None),(200,'gold_ore','   UUU S ','raw_gold'),(204,'lapis_ore','U  U   S ',None),(206,'redstone_ore','    U USU',None)]
def forge():
    """six columns in the wall to the gallery, from top to bottom: drawer with matter and stone, table (makes ore), grinder, hopper or furnace, interface of the great storage (its trunk runs right behind)"""
    z=ZN; y=TOP-1; ice=lambda x,h:'rechiseled:blue_ice_tiles_connecting'; no='redstoneConfig:{elements:{recipe_processing:"ENABLED_ON"}}'; FRM=lambda *q:None
    for x in range(191,208):
        for h in range(F0+1,TOP): put1(x,h,z,GOLD if h==F0+1 or (x in(191,195,197,201,203,207) and h in(F0+2,TOP-1)) else RIB if x in(191,195,196,197,201,202,203,207) else ice(x,h))
    for x,ore,pat,raw in FORGE:
        two='S' in pat; it=lambda i,c=0:'{Item:{id:"%s",count:1},Count:%d}'%(i,c)
        put1(x,y,z,'storagedrawers:pale_oak_full_drawers_%d[facing=south]'%(2 if two else 1),'{Drawers:[%s],Upgrades:[%s],Lock:3b}'%(','.join([it(UU)]+([it(STONE)] if two else [])),','.join('{Slot:%db,id:"storagedrawers:%s",count:1}'%k for k in enumerate(('balance_fill_upgrade','one_stack_upgrade','iron_storage_upgrade')))))
        L={k:(UU if c=='U' else STONE) for k,c in enumerate(pat) if c!=' '}
        put1(x,y-1,z,st('techreborn:auto_crafting_table',facing='south'),nbt('PowerAcceptor:{energy:10000L}','Items:{Items:[%s]}'%','.join('{Slot:%db,id:"%s",count:1}'%k for k in L.items()),FO.cfg(11,{k:'up' for k in L},{9:('down',)}),FO.ups(3),'locked:1b')); MADE.append('forge table')
        put1(x,y-2,z,st('techreborn:grinder',facing='south'),nbt('PowerAcceptor:{energy:10000L}',FO.cfg(3,{0:'up'},{1:('down',)}),FO.ups(3),no)); MADE.append('forge grinder')
        if raw: put1(x,y-3,z,st('techreborn:electric_furnace',facing='south'),nbt('PowerAcceptor:{energy:10000L}',FO.cfg(3,{0:'up'},{1:('down',)}),FO.ups(3)))
        else: put1(x,y-3,z,'hopper[facing=down,enabled=true]')
        put1(x,y-4,z,'toms_storage:inventory_interface'); fixkit.resee((x,y-4,z-1))
        put1(x,TOP,z,TRIM); put1(x,y-2,z-1,'polished_deepslate')
    for x in(193,199,205):                                    # power for the two columns beside it
        for h in range(y-3,y): wire(SC,(x,y-1,z),(x,h,z),cover='{id:"minecraft:blue_ice"}')
        su(x,y-2,z-1,'south')
    # trims over the frieze, from the beam in the west; a port of the group beside the core of a small net of its own; its emitter looks down on a line of dust behind the grinders
    for x in range(185,207): put1(x,TOP,z,TRIM)
    put1(198,TOP,z-1,TRIM); put1(198,TOP,z-2,'storagedrawers:controller_io'); fixkit.tom([(199,TOP,z-1)]); fixkit.wake(199,TOP,z-2,'toms_storage:inventory_connector')
    fixkit.wake(199,TOP-1,z-1,'toms_storage:level_emitter[facing=down,powered=false]','{Filter:{id:"%s",count:1},Count:%d,lessThan:0b}'%(UU,SPARE))
    for x in range(192,207):
        if name(get(x,y-2,z-1)) in('minecraft:air','techreborn:interdimensional_su','minecraft:polished_deepslate'): pass
        else: put1(x,y-2,z-1,'polished_deepslate')
        put1(x,y-1,z-1,'redstone_wire[east=side,west=side,north=none,south=none,power=0]')
    text(199.5,F0+1.32,z+1.06,'south','THE MATTER FORGE','#ffe9a0',.5); text(199.5,F0+1.08,z+1.06,'south','works with spare matter only: more than %s in store'%f'{SPARE:,}','#cfeeff',.2)
SPARE=19080            # 360 in each of the 53 matter drawers
def shell():
    fill(X0,F0+1,ZN+1,X1,TOP-1,ZS-1,'air')
    for x in range(X0,X1+1):
        rib=x in PIL; u=(x-169)%6
        for z in range(ZN+1,ZS):
            d=abs(z-ZC); s='light_blue_concrete' if rib and d<3 else pick(SNOW,x,F0,z)
            if d==3: s=GOLD if rib else 'polished_diorite'
            if d==2 and u in(2,4): s='light_blue_concrete'
            if d==0 and not rib: s='light_blue_concrete'
            put1(x,F0,z,s)
            if d==3: put1(x,TOP-1,z,GOLD if rib else 'sea_lantern' if u==0 else pick(ICE,x,TOP-1,z)); put1(x,TOP,z,pick(ICE,x,TOP,z))
            else: put1(x,TOP,z,RIB if rib else 'sea_lantern' if (d==1 and u in(1,5)) else pick(ICE,x,TOP,z) if (d+u)%3 else pick(SNOW,x,TOP,z))
            if not rib and d in(1,2) and rnd(x,7,z,4)<.5 and u in(2,3,4): put1(x,TOP-1,z,pick(Mix(('mcwholidays:icicle',2),('mcwholidays:icicle_big',2),('mcwholidays:icicle_sharp',1)),x,TOP-1,z))
        # the wall to the gallery: frozen falls between pillars
        for y in range(F0+1,TOP):
            put1(x,y,ZN,GOLD if rib and y in(F0+1,TOP-1) else RIB if rib else pick(ICE,x,y,ZN) if u in(5,0,1) or y in(F0+1,TOP-1) else pick(SNOW,x,y,ZN))
        if u==0:
            for y in(F0+2,F0+3,F0+4): put1(x,y,ZN,PANE); put1(x,y,ZN-0,PANE)
        for y in range(F0+1,TOP): put1(x,y,ZS,GOLD if rib and y in(F0+1,TOP-1) else RIB if rib else pick(ICE,x,y,ZS))
    for x in PIL:
        for z,f in((ZN+1,'north'),(ZS-1,'south')): put1(x,TOP-2,z,'rechiseled:gold_block_polished_slab[type=top]' if 'rechiseled:gold_block_polished_slab' in B else 'quartz_slab[type=top]')
def windows():
    """seven tall windows through the south flank; outside the rock opens like a funnel"""
    ROCK=('stone','deepslate','tuff','andesite','cobbled_deepslate','dirt','coarse_dirt','blackstone','rooted_dirt','netherrack','grass_block','gravel')
    for c in UNITS:
        for x in range(c-1,c+2):
            top=F0+5 if x==c else F0+4
            for y in range(F0+2,top+1): put1(x,y,ZS,PANE)
        for x in(c-1,c+1): put1(x,F0+5,ZS,'sea_lantern')
        for z in range(ZS+1,ZS+9):
            k=(z-ZS)*.4
            for x in range(round(c-1-k),round(c+1+k)+1):
                for y in range(round(F0+2-k),round(F0+5+k)+1):
                    if y<TOP and name(get(x,y,z)).split(':')[1] in ROCK and ((x-c)/(1.7+k))**2+((y-F0-3.5)/(2.4+k))**2<=1.35: put1(x,y,z,'air')
        for x in range(c-1,c+2):
            if name(get(x,F0+1,ZS+1)).split(':')[1] in ROCK: put1(x,F0+1,ZS+1,'snow_block')
def ends():
    # west: the door from the round hall
    x=X0-1; fill(x,F0,ZN,x,TOP+1,ZS,'polished_deepslate')
    for z in range(ZN+1,ZS):
        for y in range(F0+1,TOP): put1(x,y,z,pick(ICE,x,y,z))
    for z in(87,91): fill(x,F0+1,z,x,F0+5,z,GOLD)
    fill(x,F0+1,88,x,F0+4,90,'air'); fill(x,F0+5,87,x,F0+5,91,GOLD); put1(x,F0+5,89,'sea_lantern')
    for z in(88,89,90): put1(x,F0,z,GOLD)
    text(x+1.04,F0+6.15,89.5,'east','FROST MILL','#cfeeff',.62)
    fill(X1+1,F0,ZN,X1+1,TOP+1,ZS,'polished_deepslate')          # east: see lucky()
def beam():
    """trims: from the post in the gallery wall under the ceiling to the middle of the hall, down to the space between the two storeys and along over all units"""
    y=F0+3
    for x in range(UNITS[0],UNITS[-2]+1): put1(x,y,ZC,TRIM)
    for z in range(83,ZC): put1(185,TOP-1,z,TRIM)
    for h in range(y,TOP): put1(185,h,ZC,TRIM)
    assert 'trim' in name(get(185,TOP-1,82)),name(get(185,TOP-1,82))
    for x in range(UNITS[0],UNITS[-2]+1):
        if x not in UNITS and (x-UNITS[0])%3==0 and x!=185: put1(x,y+1,ZC,'minecraft:soul_lantern[hanging=false,waterlogged=false]')
def build():
    tech.WIRES.clear(); shell(); windows(); ends(); [unit(x) for x in UNITS]; beam(); forge(); stoneworks(); lucky(); bridge(); lay_wires()
    text(172.5,F0+2.9,ZS-.06,'north','Water becomes snow,\\nsnow becomes scrap,\\nscrap becomes matter.\\nWhat the factory cannot use\\npiles up in these twelve\\ndrawers, without a limit.','#cfeeff',.24)
    print('frost mill:',{k:MADE.count(k) for k in set(MADE)})
