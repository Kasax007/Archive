"""The treasury below the factory: everything the factory makes piles up here without a limit, one drawer for each good, filled fairly by a clock.

How it works.  The factory keeps a small stock of every good and stops a machine when its drawer is full.  A small net of its own (the export net) sees
all the drawers of the factory through one controller port.  Over each treasury drawer hangs a network hopper with a filter for that good.  The
hoppers of a row are held shut by a redstone line; a timer opens the line for eight ticks at a time, less than a hopper needs between two items,
so that every good of a row gives exactly one item per beat, dear goods as well as cheap ones.  A level emitter stops all timers while there is little
matter left: the treasury only ever gets what the factory can spare, and the ratio between the rows stays the same.
Armour and tools go into the big storage instead of a drawer here: the armoury beside the bedroom takes them."""
import math, os
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from rooms import *; from tech import *
import d_forge as FO
CREATE='creative_storage_upgrade'
P=[163,174,185,196,207]; ZN,ZS=73,85; FL=130; TOP=138
GATE=int(os.environ.get('HOARD_GATE','16960'))          # units of matter in the factory below which nothing leaves it
mc=lambda s:[i if ':' in i else 'minecraft:'+i for i in s.split()]; tr_=lambda s:['techreborn:'+i for i in s.split()]; rn=lambda s:['runes:'+i for i in s.split()]
# goods by row: (wall, level) -> [west half, east half], ten to each side of the pillar that holds the clock
ROWS={
 ('N',0):(mc('oak_wood spruce_wood birch_wood jungle_wood acacia_wood dark_oak_wood mangrove_wood crimson_hyphae warped_hyphae oak_planks charcoal stone cobblestone gravel sand flint clay glass white_concrete_powder obsidian'),
          mc('copper_ingot')+['energizedpower:tin_ingot']+tr_('silver_ingot lead_ingot bronze_ingot electrum_ingot refined_iron_ingot invar_ingot nickel_ingot platinum_ingot titanium_ingot aluminum_ingot chrome_ingot steel_ingot tungsten_ingot hot_tungstensteel_ingot tungstensteel_ingot iridium_ingot mixed_metal_ingot advanced_alloy_ingot')),
 ('N',1):(mc('coal_ore copper_ore iron_ore')+tr_('tin_ore silver_ore lead_ore')+mc('lapis_ore redstone_ore')+tr_('ruby_ore sapphire_ore iridium_ore')+mc('raw_copper raw_iron')+tr_('raw_tin raw_silver raw_lead raw_tungsten raw_iridium raw_uranium')+mc('coal'),
          mc('lapis_lazuli')+tr_('lazurite_dust coal_dust clay_dust diamond_dust emerald_dust ruby_dust sapphire_dust platinum_dust titanium_dust chrome_dust aluminum_dust saw_dust copper_plate tin_plate lead_plate aluminum_plate platinum_plate diamond_plate emerald_plate')),
 ('S',0):(rn('arcane_stone fire_stone frost_stone healing_stone')+mc('blaze_powder ender_pearl ender_eye bone_meal white_dye')+tr_('rubber')+mc('packed_ice sea_lantern tnt cactus kelp sugar_cane pumpkin melon_slice nether_wart sea_pickle'),
          tr_('helium_coolant_cell_180k advanced_circuit industrial_circuit data_storage_core data_storage_chip energy_flow_chip synthetic_redstone_crystal energy_crystal lapotron_crystal lithium_ion_battery overclocker_upgrade basic_machine_frame advanced_machine_frame superconductor neutron_reflector beryllium_cell iridium_alloy_ingot iridium_alloy_plate ultimate_solar_panel')+['tesseract:tesseract']),
 ('S',1):(tr_('cell lava_cell hydrogen_cell deuterium_cell tritium_cell helium_cell lithium_cell red_cell_battery silicon_cell helium_coolant_cell_60k electronic_circuit insulated_copper_cable reinforced_glass carbon_fiber carbon_mesh carbon_plate silicon_plate electrum_plate advanced_alloy_plate tungstensteel_plate'),
          tr_('quantum_helmet quantum_chestplate quantum_leggings quantum_boots nano_helmet nano_chestplate nano_leggings nano_boots nanosaber omni_tool industrial_drill industrial_chainsaw industrial_jackhammer rock_cutter quantum_solar_panel lapotronic_orb'))}
KIT=set(tr_('quantum_helmet quantum_chestplate quantum_leggings quantum_boots nano_helmet nano_chestplate nano_leggings nano_boots nanosaber omni_tool industrial_drill industrial_chainsaw industrial_jackhammer rock_cutter'))     # these go to the armoury
SLOW=tr_('interdimensional_su adjustable_su iridium_neutron_reflector')
# ticks between two beats of a row
BEAT={('N',0,0):2411,('N',0,1):3301,('N',1,0):7207,('N',1,1):7211,('S',0,0):7213,('S',0,1):24001,('S',1,0):9001,('S',1,1):144007,'slow':3456001}
WD='dark_oak'; TRM=f'storagedrawers:{WD}_trim'
NETC=set(); BIG=set(); TIM={}; DRW={}; HOP=[]; CORE=(185,FL+3,71)
def tcab(*Q):
    """cells of the export net, axis by axis"""
    for (a,b,c),(d,e,f) in zip(Q,Q[1:]):
        x,y,z=a,b,c; NETC.add((x,y,z))
        for tx,ty,tz in((d,b,c),(d,e,c),(d,e,f)):
            while(x,y,z)!=(tx,ty,tz): x+=int(np.sign(tx-x)); y+=int(np.sign(ty-y)); z+=int(np.sign(tz-z)); NETC.add((x,y,z))
def bcab(*Q):
    for (a,b,c),(d,e,f) in zip(Q,Q[1:]):
        x,y,z=a,b,c; BIG.add((x,y,z))
        for tx,ty,tz in((d,b,c),(d,e,c),(d,e,f)):
            while(x,y,z)!=(tx,ty,tz): x+=int(np.sign(tx-x)); y+=int(np.sign(ty-y)); z+=int(np.sign(tz-z)); BIG.add((x,y,z))
def wire_(x,y,z,w,e): put1(x,y,z,f'minecraft:redstone_wire[east={"side" if e else "none"},north=none,power=15,south=none,west={"side" if w else "none"}]')
def drawer(x,y,z,f,item,wood=WD,note=''):
    put1(x,y,z,f'storagedrawers:{wood}_full_drawers_1[facing={f}]','{Drawers:[{Item:{id:"%s",count:1},Count:0}],Upgrades:[{Slot:0b,id:"storagedrawers:%s",count:1}],Lock:1b,Qua:1b}'%(item,CREATE)); DRW[(x,y,z)]=item
def feed(xp,zf,s,rows):
    """the clocks of one pillar.  rows = [(level, ticks, key)]; s = direction away from the hall"""
    f='south' if s<0 else 'north'; back='north' if s<0 else 'south'; z=lambda k:zf+s*k; blk='polished_deepslate'
    for lv,t,key in rows:
        y=FL+2+2*lv                                              # height of the hoppers of this row
        put1(xp,y+1,z(1),blk); put1(xp,y,z(1),f'redstone_wall_torch[facing={f},lit=true]'); put1(xp,y,z(2),blk)
        put1(xp,y-1,z(3),blk); put1(xp,y,z(3),f'repeater[delay=4,facing={back},locked=false,powered=false]')
        put1(xp,y-1,z(4),blk); put1(xp,y,z(4),f'rftoolsutility:timer[logic_facing=down_to{back}]','{"fabric:attachments":{"rftoolsutility:timer_data":{delay:%d,pauses:1b}},rs:0b,prevIn:0b,timer:%d}'%(t,min(t,40+17*len(TIM)))); TIM[(xp,y,z(4))]=(key,t)
        if y==FL+2: put1(xp,y-1,z(5),blk); put1(xp,y,z(5),'minecraft:redstone_wire[east=none,north=side,power=0,south=side,west=none]')
        else: put1(xp,y,z(5),'minecraft:redstone_wire[east=none,north=side,power=0,south=side,west=none]')
    put1(xp,FL+3,z(5),blk); emitter(xp,FL+3,z(6),f,'techreborn:uu_matter',GATE,less=True); NETC.add((xp,FL+3,z(7)))
ORDER=[]; HIGH='{"fabric:attachments":{"toms_storage:block_filter":{pos:@POS@,connected:[@POS@],skip:0b,side:"down",filter:{},priority:"high",keep_last:0b}}}'
def wall(w):
    zf,s,f=(ZN,-1,'south') if w=='N' else (ZS,1,'north'); z1=zf+s; blk='polished_deepslate'; hop=lambda x,y,d,i:(put1(x,y,zf,f'toms_storage:basic_inventory_hopper[enabled=false,facing={d}]','{Filter:{id:"%s",count:1}}'%i),HOP.append((x,y,zf,i)))
    for half in(0,1):
        a=P[2*half]; m=P[2*half+1]; X=[x for x in range(a+1,a+11)]+[x for x in range(m+1,m+11)]
        for lv in(0,1):
            L=list(ROWS[(w,lv)][half]); yh=FL+2+2*lv; yd=FL+1 if lv==0 else FL+5; down=lv==0
            if (w,lv,half)==('S',1,1): L=L[:16]+[None]+SLOW                              # the slow goods hang on a line of their own
            assert len(L)==20,(w,lv,half,len(L))
            for k,(x,i) in enumerate(zip(X,L)):
                put1(x,yh,z1,blk); cut=(w,lv,half)==('S',1,1)
                left=x-1 in X or x-1==m; right=x+1 in X or x+1==m
                if cut and k==16: put1(x,yh+1,z1,blk); put1(x,yh,zf,TRM); put1(x,yd,zf,TRM); continue
                if cut and k==15: right=False
                if cut and k==17: left=False
                if cut and k==19: right=True
                wire_(x,yh+1,z1,left,right); hop(x,yh,'down' if down else 'up',i)
                if i in KIT: put1(x,yd,zf,'toms_storage:inventory_interface'); BIG.add((x,yd+1,zf))
                else: drawer(x,yd,zf,f,i)
    for k,xp in enumerate(P):
        for y in(FL+1,FL+5): put1(xp,y,zf,TRM)
        for y in(FL+2,FL+4): put1(xp,y,zf,'minecraft:redstone_lamp[lit=true]' if k in(1,3) or (w=='S' and k==4 and y==FL+4) else TRM if k==0 else 'rechiseled:gold_block_polished')
        for y in range(FL+2,FL+6): put1(xp,y,z1,blk) if k in(0,2,4) else None
    put1(P[0],FL+3,zf,TRM); tcab((P[0]+1,FL+3,zf),(P[4]+1,FL+3,zf))
    for half in(0,1): feed(P[2*half+1],zf,s,[(lv,BEAT[(w,lv,half)],(w,lv,half)) for lv in(0,1)])
    if w=='S': feed(P[4],zf,s,[(1,BEAT['slow'],'slow')])
def nets():
    # the export net: a port at the post that joins the gallery to the factory, a cable down behind the middle pillar
    put1(185,141,75,'storagedrawers:controller_io'); put1(185,141,74,'toms_storage:inventory_cable_connector[facing=south]')
    tcab((185,140,74),(185,139,74),(185,139,73),(185,137,73),(185,137,72),(185,FL+3,72),(185,FL+3,73)); NETC.add(CORE)
    e=P[4]+2; tcab((e-1,FL+3,ZN),(e,FL+3,ZN),(e,FL-1,ZN),(e,FL-1,ZS),(e,FL+3,ZS),(e-1,FL+3,ZS))    # under the east end to the south wall
    for s,zf in((-1,ZN),(1,ZS)): z=zf+s*7; tcab((e,FL+3,zf),(e,FL+3,z),(P[1],FL+3,z))      # to the level emitters behind the walls
    # the drawers of the treasury: one ring of drawers and trims with a controller, seen by the big storage
    put1(P[4],FL+4,ZN,'storagedrawers:controller[facing=south]'); put1(P[4],FL+4,ZN-1,'toms_storage:inventory_cable_connector[facing=south]'); ORDER.append((P[4],FL+4,ZN-1))   # comes after the wall of the vault and before the open chests
    bcab((P[4],FL+4,ZN-2),(P[4],FL+8,ZN-2),(219,FL+8,ZN-2))
    # armour and tools: interfaces of the big storage, joined to its trunk in the east
    bcab((186,FL+6,ZS),(213,FL+6,ZS),(213,FL+8,ZS),(219,FL+8,ZS))
    bcab((e,FL+2,79),(e,FL+8,79),(219,FL+8,79))                                              # the terminal at the east end
    for z in range(ZN,ZS+1): put1(P[0],FL,z,TRM); put1(P[4]+1,FL+5,z,TRM)               # a line of trim across the threshold and a beam over the east end close the ring
    for zf in(ZN,ZS): put1(P[0],FL+2,zf,TRM); put1(P[0],FL+4,zf,TRM); put1(P[0],FL+1,zf,TRM)
GOLD='rechiseled:gold_block_polished'; CXR,CZR=156,79; UP=140
NIGHT=Mix(('blue_concrete',5),('lapis_block',2),('black_concrete',2),noise=5,seed=11)
FLOOR='rechiseled:blackstone_polished_connecting'; INK='rechiseled:lapis_block_polished_connecting' if 'rechiseled:lapis_block_polished_connecting' in B else 'lapis_block'
def carve():
    """the hall itself: 45 long, 11 wide, 7 high, under the floor of the matter gallery (cables run at y 139, so its vault ends at y 138)"""
    x0,x1=P[0],P[4]; fill(x0,FL+1,ZN+1,x1,FL+5,ZS-1,'air'); fill(x0,FL+6,ZN+2,x1,FL+6,ZS-2,'air'); fill(x0,FL+7,ZN+3,x1,FL+7,ZS-3,'air')
def decor():
    x0,x1,zc=P[0],P[4],79
    # vault: a night sky between golden ribs, a strip of warm light along both cornices
    for x in range(x0,x1+1):
        rib=x in P
        for z,y in((ZN+1,FL+6),(ZS-1,FL+6)): put1(x,y,z,GOLD if rib else 'ochre_froglight[axis=y]' if (x-x0)%11 in(3,4,7,8) else 'polished_blackstone')
        for z,y in((ZN+2,FL+7),(ZS-2,FL+7)): put1(x,y,z,GOLD if rib else pick(NIGHT,x,y,z))
        for z in range(ZN+3,ZS-2): put1(x,TOP,z,GOLD if rib or (z==zc and (x-x0)%11 in(1,10)) else 'sea_lantern' if rnd(x,3,z,5)<.10 else pick(NIGHT,x,TOP,z))
        if rib and x not in(x0,):
            for z,y in((ZN+3,FL+7),(ZS-3,FL+7)): put1(x,y,z,'polished_blackstone_stairs[facing=%s,half=top,shape=straight]'%('north' if z<zc else 'south'))
    # floor
    for x in range(x0,x1+1):
        for z in range(ZN+1,ZS):
            u=(x-x0)%11; a=abs(z-zc); s=FLOOR
            if a==5: s='polished_blackstone'
            elif a==4: s=GOLD if u!=0 else 'sea_lantern'
            elif u==0: s=GOLD if a<4 else s
            elif a+abs(u-5.5)<=2.6: s=INK
            elif a+abs(u-5.5)<=3.6: s=GOLD
            if x==x0: s=TRM
            put1(x,FL,z,s)
    fill(x0,FL-1,ZN,x1+1,FL-1,ZS,'deepslate')
    # pillars that carry the ribs stand half a block before the wall
    for x in P[1:]:
        for z,f in((ZN+1,'north'),(ZS-1,'south')):
            put1(x,FL+5,z,'polished_blackstone_stairs[facing=%s,half=top,shape=straight]'%f); put1(x,FL+1,z,'polished_blackstone_stairs[facing=%s,half=bottom,shape=straight]'%f)
    # the east end: a terminal of the big storage under a golden sun
    e=x1+1
    for z in range(ZN,ZS+1):
        for y in range(FL,TOP+1):
            if (e,y,z) in NETC or get(e,y,z) and 'trim' in name(get(e,y,z)): continue
            r=math.hypot(z-zc,y-(FL+4.5)); a=math.atan2(y-(FL+4.5),z-zc)
            put1(e,y,z,'ochre_froglight[axis=x]' if r<1.2 else GOLD if r<2.3 or (r<4.6 and abs(((a/(math.pi/4))+.5)%1-.5)<.16) else pick(NIGHT,e,y,z))
    put1(e,FL+2,zc,'toms_storage:crafting_terminal[facing=west]' if 'facing' in B['toms_storage:crafting_terminal']['p'] else 'toms_storage:crafting_terminal'); put1(e,FL+1,zc,GOLD); put1(e+1,FL+1,zc,'deepslate')
def treasure():
    """four islands of show pieces down the middle of the hall"""
    zc=79; mid=[P[k]+5 for k in range(4)]
    for k,xm in enumerate(mid):
        for x in range(xm-3,xm+5):
            for z in(zc-1,zc,zc+1):
                edge=x in(xm-3,xm+4) or z!=zc; put1(x,FL+1,z,('polished_blackstone_slab[type=bottom]' if x in(xm-3,xm+4) and z!=zc else GOLD if (x-xm)%2 else 'polished_blackstone') if edge else 'sea_lantern')
    x=mid[0]; H=[('raw_gold_block',0),('raw_iron_block',1),('raw_copper_block',2),('amethyst_block',3)]            # raw materials: a heap that a dragon would like
    HP={(-2,0):(1,'raw_iron_block'),(-1,0):(2,'raw_gold_block'),(0,0):(2,'gold_block'),(1,0):(2,'raw_gold_block'),(2,0):(1,'raw_copper_block'),(3,0):(1,'coal_block'),(-1,-1):(1,'raw_copper_block'),(0,-1):(1,'raw_gold_block'),(1,-1):(1,'raw_iron_block'),(-1,1):(1,'lapis_block'),(0,1):(1,'gold_block'),(1,1):(1,'redstone_block'),(2,1):(1,'emerald_block'),(-2,1):(1,'diamond_block'),(2,-1):(1,'amethyst_block'),(-2,-1):(1,'raw_gold_block')}
    for (dx,dz),(h,b) in HP.items():                                                                             # low enough to look over it to the far end of the hall
        for v in range(h): put1(x+dx,FL+2+v,zc+dz,b)
    for dx,dz in((0,0),(-2,0),(2,0),(1,-1),(-1,1)): put1(x+dx,FL+2+HP[(dx,dz)][0],zc+dz,'amethyst_cluster[facing=up,waterlogged=false]')
    x=mid[1]; M=['techreborn:%s_storage_block'%q for q in('iridium','platinum','titanium','tungsten','chrome','tungstensteel','electrum','invar','bronze','silver','lead','nickel','steel','tin')]; M=[q for q in M if q in B]    # metals: bars stacked to steps
    k=0
    for v,(a,b,zz) in enumerate(((-2,3,(zc-1,zc,zc+1)),(-1,2,(zc,)),(0,1,(zc,)))):
        for xx in range(a,b+1):
            for z in zz: put1(x+xx,FL+2+v,z,M[k%len(M)]); k+=1
    put1(x,FL+5,zc,'beacon'); put1(x+1,FL+5,zc,'techreborn:iridium_storage_block')
    x=mid[2]                                                                                                       # electronics under glass
    for q,i in enumerate(('techreborn:lapotronic_orb','techreborn:data_storage_core','techreborn:energy_flow_chip','techreborn:industrial_circuit')):
        xx=x-2+q*(5/3); X_=round(xx); put1(X_,FL+2,zc,'techreborn:iridium_reinforced_tungstensteel_storage_block'); put1(X_,FL+3,zc,'connectedglass:borderless_glass_light_blue'); put1(X_,FL+4,zc,'rechiseled:gold_block_polished_slab[type=bottom]'); itemshow(X_+.5,FL+3.5,zc+.5,i,.7)
    x=mid[3]                                                                                                       # masterpieces
    for xx,ar,mh in((x-2,'techreborn:nano','techreborn:nanosaber'),(x+3,'techreborn:quantum','techreborn:omni_tool')):
        put1(xx,FL+2,zc,GOLD+'_slab[type=bottom]'); stand(xx,FL+2.5,zc,'west',ar,mh)
    for xx,b in((x,'tesseract:tesseract'),(x+1,'techreborn:quantum_solar_panel')):
        put1(xx,FL+2,zc,'techreborn:iridium_reinforced_tungstensteel_storage_block'); exhibit(xx,FL+3,zc,b) if b in B else None
    
GLASS='connectedglass:borderless_glass_light_blue'; SHELL=set()
def rotunda():
    """a round hall in the west flank of the island: the gallery and the two new halls open into its upper ring, the treasury into its floor; a crystal bay looks over to the castle"""
    c,z0,R=CXR,CZR,5; g=G(c-8,FL-12,z0-8,c+8,UP+7,z0+8); dx=np.broadcast_to(g.x-c,g.v.shape); dz=np.broadcast_to(g.z-z0,g.v.shape); r=np.hypot(dx,dz); Y=np.broadcast_to(g.y,g.v.shape); a=np.degrees(np.arctan2(dz,dx))%360
    inn=r<=R+.4; wall=~inn&(r<=R+1.45); rib=np.abs(((a+22.5)%45)-22.5)<=6.5
    PAN=Mix(('polished_deepslate',6),('deepslate_tiles',2),('rechiseled:blackstone_polished_connecting',2),noise=4,seed=4)
    put(g,wall&(Y>=FL)&(Y<=UP+7),PAN); put(g,inn&(Y>FL)&(Y<=UP+5),'air'); put(g,inn&(Y==UP+6),NIGHT); put(g,inn&(r>3.6)&(Y==UP+5),NIGHT)
    put(g,wall&rib&(Y>FL)&(Y<=UP+6),GOLD); put(g,wall&((Y==FL)|(Y==UP)|(Y==FL+8)),GOLD)
    put(g,inn&(Y==UP+6)&(rnd(dx,2,dz,3)<.13),'sea_lantern'); put(g,inn&(Y==UP+5)&(r>3.6)&rib,'ochre_froglight[axis=y]')
    # floor below: a compass rose; ring above
    pet=np.abs(((a+22.5)%45)-22.5); put(g,inn&(Y==FL),FLOOR); put(g,inn&(Y==FL)&(np.abs(r-4.3)<.55),GOLD); put(g,inn&(Y==FL)&(r<3.4)&(pet<11),INK); put(g,inn&(Y==FL)&(r>4.9),'polished_blackstone')
    put(g,inn&(Y==UP)&(r>2.95),FLOOR); put(g,inn&(Y==UP)&(r>2.95)&(r<=3.7),GOLD)
    # the crystal bay: everything west of the rock is glass between golden ribs, down to the floor
    bay=wall&~rib&(dx<=-2)&(Y>FL)&(Y<FL+8); put(g,bay,GLASS)
    # the rock in front of the glass opens like a cave mouth
    for x in range(c-16,c-2):
        for y in range(FL-2,FL+11):
            for z in range(z0-11,z0+12):
                if (math.hypot((x-(c-9))/7.5,(y-(FL+4))/6.4,(z-z0)/9.5)<=1+.12*(rnd(x,y,z,6)-.5) or (x<=c-3 and math.hypot(x-c,z-z0)<=10 and FL-2<=y<=FL+7)) and name(get(x,y,z)).split(':')[1] in('stone','deepslate','tuff','blackstone','andesite','cobbled_deepslate') and math.hypot(x-c,z-z0)>6.5: put1(x,y,z,'air')
    # a hanging tip of amethyst below, lit from inside
    rr=np.clip((Y-(FL-11))/11.,0,1)**.75*(R+1.3); tip=(Y<FL)&(r<=rr); put(g,tip,Mix(('amethyst_block',5),('rechiseled:amethyst_block_polished_connecting',3),('purple_stained_glass',2),noise=3,seed=7)); put(g,(Y<FL)&(r<=rr-1.3),'pearlescent_froglight[axis=y]'); put(g,(Y==FL-1)&(r<=R+1.45)&(r>R-.2),GOLD)
    for k in range(12):
        t=k*math.pi/6+.2; x,z=round(c+math.cos(t)*(R+1)),round(z0+math.sin(t)*(R+1))
        if get(x,FL-2,z)==0: put1(x,FL-2,z,'amethyst_cluster[facing=down,waterlogged=false]')
    # doors
    for z in range(z0-2,z0+3):
        for y in range(FL+1,FL+6):
            if abs(z-z0)<2 or y<FL+5: put1(c+6,y,z,'air')
        put1(c+6,FL,z,TRM if z in(-99,) else GOLD)
    for z in(z0-3,z0+3): fill(c+6,FL+1,z,c+6,FL+4,z,GOLD)
    for z in(z0-2,z0+2): put1(c+6,FL+5,z,GOLD)
    fill(c+6,FL+6,z0-2,c+6,FL+6,z0+2,GOLD); put1(c+6,FL+6,z0,'sea_lantern')
    for z in range(z0-1,z0+2): fill(c+6,UP+1,z,c+6,UP+3,z,'air'); put1(c+6,UP,z,GOLD); put1(c+5,UP+1,z,'air')
    fill(c+6,UP+4,z0-1,c+6,UP+4,z0+1,GOLD); put1(c+6,UP+4,z0,'sea_lantern')
    for z in(z0-2,z0+2): fill(c+6,UP+1,z,c+6,UP+4,z,GOLD)
    # stairs round a column of light
    helix(c,z0,2.6,FL+1,UP+1,('polished_blackstone','polished_blackstone_stairs','polished_blackstone_slab'),1.5,a0=math.pi,core=None)
    for y in range(FL+1,UP+6): put1(c,y,z0,'pearlescent_froglight[axis=y]' if (y-FL)%4 else GOLD)
    for k in range(48):                                                                        # railing round the opening, open where the stair arrives (east)
        t=k*math.pi/24; x,z=round(c+math.cos(t)*3.3),round(z0+math.sin(t)*3.3)
        if get(x,UP,z) and get(x,UP+1,z)==0 and not(x>c and abs(z-z0)<=1): put1(x,UP+1,z,'polished_blackstone_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]')
    for y in(150,UP,FL): put1(c+2,y,z0+4,'elevatorid:elevator_blue')
    for x,z in((c-3,z0-3),(c-3,z0+3),(c+3,z0-3)): put1(x,FL+1,z,'amethyst_block'); put1(x,FL+2,z,'amethyst_cluster[facing=up,waterlogged=false]')
    for f,(x,z) in dict(south=(c,z0-6),north=(c,z0+6)).items():                                 # the doors to the two halls and their passages
        s=-1 if z<z0 else 1
        for xx in range(c-1,c+2): fill(xx,UP+1,z,xx,UP+3,z,'air'); put1(xx,UP,z,GOLD); put1(xx,UP+4,z,GOLD if xx!=c else 'sea_lantern')
        for xx in(c-2,c+2): fill(xx,UP+1,z,xx,UP+4,z,GOLD)
    text(c+5.45,UP+5.05,z0+.5,'west','MATTER GALLERY','#8ff0e4',.55); text(c+5.45,FL+7.2,z0+.5,'west','THE TREASURY','#ffd76a',.9)
    text(c+.5,UP+5.0,z0-5.0,'south','TANK HALL','#7fd4ff',.6); text(c+.5,UP+5.0,z0+6.0,'north','FROST MILL','#bfeaff',.6)
def passage(P_,h=4):
    """a corridor three wide between points (x,z) on the level of the gallery: dark stone, a line of light in the floor, gold at the turns"""
    C_=set()
    for (a,b),(d,e) in zip(P_,P_[1:]):
        n=max(abs(d-a),abs(e-b))
        for i in range(n+1): x=a+(d-a)*i//max(n,1); z=b+(e-b)*i//max(n,1); C_|={(x+u,z+v) for u in(-1,0,1) for v in(-1,0,1)} if 0<i<n or i in(0,n) else set()
    mid=set()
    for (a,b),(d,e) in zip(P_,P_[1:]):
        n=max(abs(d-a),abs(e-b)); mid|={(a+(d-a)*i//max(n,1),b+(e-b)*i//max(n,1)) for i in range(n+1)}
    return C_,mid
def corridor(P_,h=4,keep=()):
    C_,mid=passage(P_); W={(x+u,z+v) for x,z in C_ for u in(-1,0,1) for v in(-1,0,1)}-C_
    for x,z in W:
        if any(x0<=x<=x1 and z0<=z<=z1 for x0,z0,x1,z1 in keep): continue
        fill(x,UP,z,x,UP+h+1,z,'polished_deepslate'); put1(x,UP+1,z,'polished_blackstone'); put1(x,UP+h,z,'polished_blackstone')
        if (x+z)%5==0: fill(x,UP+1,z,x,UP+h,z,GOLD)
    for x,z in C_:
        if any(x0<=x<=x1 and z0<=z<=z1 for x0,z0,x1,z1 in keep): continue
        fill(x,UP+1,z,x,UP+h,z,'air'); put1(x,UP,z,'sea_lantern' if (x,z) in mid and (x+z)%2==0 else INK if (x,z) in mid else FLOOR); put1(x,UP+h+1,z,'ochre_froglight[axis=y]' if (x,z) in mid and (x+z)%4==0 else pick(NIGHT,x,UP+h+1,z))
def hull():
    """nothing technical may show on the outside: whatever would look into the open gets rock in front of it"""
    n=0; tech_=[q for q in list(NETC|BIG)+[(a,b,c) for a,b,c,_ in HOP]+list(DRW)]
    for x in range(P[0]-2,P[4]+8):
        for y in range(FL-4,TOP+2):
            for z in range(ZN-9,ZS+10):
                if get(x,y,z)==0 and not(P[0]<=x<=P[4] and ZN<z<ZS and FL<y<TOP) and math.hypot(x-CXR,z-CZR)>6.5:
                    d=min(max((P[0]+1-x)*1.5,0,x-(P[4]+4)),9)+max(0,FL-1-y)*.9+max(0,(ZN-7)-z,z-(ZS+7))
                    if d<=2+1.4*(rnd(x,y,z,8)-.5): put1(x,y,z,'deepslate' if rnd(x,y,z,9)<.6 else 'tuff'); n+=1
    print('hull: rock added',n)
def build(tom=True):
    import fixkit
    global OLDV; OLDV=kit.V.copy()
    carve(); decor(); fill(P[0]-2,FL,ZN-1,P[0]-1,TOP+1,ZS+1,'polished_deepslate'); rotunda(); corridor([(CXR,CZR-8),(CXR,68),(164,68)],keep=((CXR-7,CZR-6,CXR+7,CZR+6),)); corridor([(CXR,CZR+8),(CXR,89),(164,89)],keep=((CXR-7,CZR-6,CXR+7,CZR+6),)); wall('N'); wall('S'); nets(); treasure(); hull(); join((146,FL-12,66,212,UP+8,95))
    clash=[c for c in NETC if any((c[0]+a,c[1]+b,c[2]+d) in BIG for a,b,d in VEC.values())]; assert not clash,('the two nets touch',sorted(clash)[:8])
    old=[(c,k) for c in NETC for k,(a,b,d) in VEC.items() if (c[0]+a,c[1]+b,c[2]+d) not in NETC and fixkit.tomlike((c[0]+a,c[1]+b,c[2]+d)) and not fixkit.isname((c[0]+a,c[1]+b,c[2]+d),'emitter','cable_connector','hopper')]; assert not old,('the export net touches an older one',old[:6])
    fixkit.tom(sorted(NETC|BIG)); fixkit.wake(*CORE,'toms_storage:inventory_connector')     # the core of the net: without it hoppers and emitters see nothing
    for c in ORDER: fixkit.merge(*c,HIGH)
    print('treasury: drawers',len(DRW),'hoppers',len(HOP),'clocks',len(TIM),'cables',len(NETC),'+',len(BIG))
def join(box):
    """walls, panes and stairs of the new parts take their joined look; nothing older is touched"""
    a=kit.V.copy(); kit.connect(box); m=(kit.V!=a)&(a==OLDV); kit.V[m]=a[m]
VEC=dict(down=(0,-1,0),up=(0,1,0),north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0))
