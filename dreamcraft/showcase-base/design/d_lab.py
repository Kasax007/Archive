"""Tech isle at work: fusion core, heavy industry hall with the fuel refinery, voltage hall"""
import math
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from rooms import *; from tech import *; from farms import *; from supply import *
import d_vault as VA
from d_harvest import node, SPD, ok, _I
import d_tech as T
CX,CZ,GY=T.CX,T.CZ,T.GY; FR,CY,HAZ,TEAL,W1,DARK=T.FRAME,T.CY,T.HAZ,T.TEAL,T.W1,T.DARK
BA,AD,IN=('techreborn:%s_machine_casing'%k for k in('basic','advanced','industrial')); GLF='glassfiber'; TB='techreborn:'
def feed(x,y,z,item,f,oh):
    """network hopper that feeds the machine on its side f; its line climbs to the overhead rail at height oh"""
    intake(x,y,z,item,f); dx,dy,dz=VEC[f]; a=(x-dx,y-dy,z-dz); VA.CABLES.add(a); 
    if a[1]<oh: VA.cable(a,(a[0],oh,a[2]))
def sample(L,count=900): return '{Drawers:[%s],Upgrades:[{Slot:0b,id:"storagedrawers:diamond_storage_upgrade",count:1},{Slot:1b,id:"storagedrawers:void_upgrade",count:1}],Lock:1b}'%','.join(['{Item:{id:"%s",count:1},Count:%d}'%((mid(i),c) if isinstance(i,str) else (mid(i[0]),i[1])) for i,c in ((q if isinstance(q,tuple) else (q,count)) for q in L)]+['{}']*(4-len(L)))
def box(x,y,z,f,L,count=900,wood='pale_oak'): put1(x,y,z,f'storagedrawers:{wood}_full_drawers_4[facing={f}]',sample(L,count))
def label(x,y,z,f,t,sub='',col='#8ff0e4',s=.42):
    dx,dz=D4[f]; text(x+.5+dx*.56,y+.3,z+.5+dz*.56,f,t,col,s); text(x+.5+dx*.56,y+.04,z+.5+dz*.56,f,sub,'#ffffff',s*.62) if sub else None
OCT=',Upgrades:{Items:[%s]}'%','.join('{Slot:%db,id:"techreborn:overclocker_upgrade",count:1}'%k for k in range(2)) if 'techreborn:overclocker_upgrade' in _I else ''
# ------------------------------------------------------------------ fusion
def fusion():
    y=GY+6; g=G(CX-12,GY+1,CZ-12,CX+12,GY+11,CZ+12); g.v[g.v>0]=0
    d=np.hypot(np.hypot(g.x-CX,g.z-CZ)-8,g.y-y); a=np.arctan2(g.z-CZ,g.x-CX); q=np.abs(((a/(math.pi/6))+.5)%1-.5)*(math.pi/6)*np.hypot(g.x-CX,g.z-CZ); seg=q<1.0
    put(g,(d<=3.25)&(d>2.2)&seg,FR); put(g,(d<=3.25)&(d>2.2)&~seg,'light_blue_stained_glass'); put(g,(d<=2.2)&(d>1.45)&seg&(q<.55),CY); put(g,(d<=3.25)&(d>2.2)&(np.abs(g.y-y)<.5)&seg,'factory_blocks:gcircuit' if 'factory_blocks:gcircuit' in B else FR)
    n=0
    for dx in range(-9,10):   # the coil ring that the control computer checks (size 16)
        for dz in range(-9,10):
            if (8-math.hypot(dx,dz))**2<.64 and -16<=dx<16: put1(CX+dx,y,CZ+dz,'techreborn:fusion_coil'); n+=1
    for k in range(6):
        A=k*math.pi/3+.26; x,z=round(CX+math.cos(A)*8),round(CZ+math.sin(A)*8)
        for v in range(1,4): 
            if get(x,GY+v,z)==0 or v<3: put1(x,GY+v,z,TB+'lsu_storage')
    c=circle(CX,CZ,2.4); c.fill(c.m,GY+1,y-2,DARK); c.fill(c.m,y-1,y-1,'factory_blocks:hazard' if 'factory_blocks:hazard' in B else FR); c.fill(c.edge(),GY+3,GY+3,CY)
    tr(CX,y,CZ,'south','fusion_control_computer',60000000,((0,'techreborn:deuterium_cell',16),(1,'techreborn:tritium_cell',16)),{0:{'north':'in'},1:{'south':'in'},2:{'west':'out'}},3,'size:16')
    node(CX+1,y,CZ,'west')       # gives the start charge from the side
    # below the reactor: superconductors spread its power over the input sides of eight shared storages (8,192 E per tick and side = 327,000 E per tick;
    # the environmental controllers alone need 151,000)
    SC='superconductor'; wire(SC,(CX,y-1,CZ),(CX,y-17,CZ))
    for v in range(y-17,y,2): wire(SC,(CX,v,CZ),(CX+1,v,CZ))
    for v in range(y-16,y,2):
        node(CX+1,v,CZ,'east')
        for s in(-1,1): wire(SC,(CX,v,CZ),(CX,v,CZ+s)); wire(SC,(CX,v,CZ+s),(CX+1,v,CZ+s))
    intake(CX,y,CZ-1,'techreborn:deuterium_cell','south'); intake(CX,y,CZ+1,'techreborn:tritium_cell','north')
    box(CX-1,y,CZ,'west',[('techreborn:helium3_cell',2400),('techreborn:heliumplasma_cell',600)]); put1(CX-1,y-1,CZ,'toms_storage:inventory_cable_connector[facing=up]')
    VA.cable((CX-1,y-2,CZ),(CX-1,GY-1,CZ))
    for v in range(GY+1,y+1): put1(CX+2,v,CZ+2,'air') if v>=y else None
    x,z=CX+1,CZ+3   # ladder to the control deck
    for v in range(GY+1,y): put1(x,v,z,'ladder[facing=south]')
    put1(CX+1,y-1,CZ+2,'factory_blocks:hazard' if 'factory_blocks:hazard' in B else FR)
    line3((CX,y+5,CZ),(CX,GY+20,CZ),CY,1.2,.8) if 0 else None
    for v in range(y+4,GY+22):
        if get(CX,v,CZ) and 'pearl' in name(get(CX,v,CZ)): pass
    for (dx,dz,f) in((0,-14,'north'),(0,14,'south'),(-14,0,'west'),(14,0,'east')): text(CX+.5+dx*.86,GY+9.4,CZ+.5+dz*.86,f,'FUSION CORE','#8ff0ff',1.3); text(CX+.5+dx*.86,GY+8.7,CZ+.5+dz*.86,f,'deuterium + tritium = helium-3 and 613,000 E per tick','#ffffff',.5)
    return n
# ------------------------------------------------------------------ multiblocks; controller at x/y/z facing f
def body(x,y,z,f,L):
    """L = layers from the bottom: (dy, full?, casing, core). The 3x3 body stands behind the controller"""
    dx,dz=D4[OPP[f]]; cx,cz=x+2*dx,z+2*dz
    for dy,full,cas,core in L:
        for a in(-1,0,1):
            for b in(-1,0,1): put1(cx+a,y+dy,cz+b,cas if full or a or b else core)
def topbody(x,y,z,L):
    for dy,full,cas,core in L:
        for a in(-1,0,1):
            for b in(-1,0,1): put1(x+a,y+dy,z+b,cas if full or a or b else core)
WATER='techreborn:quantum_tank_unit'
def watertank(x,y,z,n=2000000): put1(x,y,z,WATER,VA.tank('QUANTUM','minecraft:water',n))
def fl(side,inp=True): k=SIX[side]; return 'fluidConfig:{%s,input:%db,output:%db}'%(','.join('side_%d:{side:%d,config:%d}'%(i,i,(1 if inp else 2) if i==k else 0) for i in range(6)),1 if inp else 0,0 if inp else 1)
FLO='{id:"minecraft:light_gray_concrete"}'
def heavy():
    """teal hall: gate at x=157, z 164..182. Every machine works from its own supply drawer into its own product drawer and rests when that is full"""
    X1=CX-29; ZC=CZ+8; f='south'; zc=ZC-5; yu=GY-1; pr,cr=zc-1,zc+1   # north row: controllers at z=168; power row z=167 and storage row z=169 below the floor
    fill(X1-26,GY,ZC-1,X1-1,GY,ZC+1,'light_gray_concrete')
    for x in range(X1-26,X1): put1(x,GY,ZC-3,HAZ); put1(x,GY,ZC+4,HAZ)
    VA.cable((X1-22,yu,cr),(X1+3,yu,cr)); wire(GLF,(X1-24,yu,pr),(X1-3,yu,pr)); TK=st(WATER,facing='south') if 'facing' in B[WATER]['p'] else WATER
    def outs(x,y,main,by,up='iron',up2='iron'):
        """products of a machine whose sides are all in use: port block, product drawer, by-products (these may overflow), controller below"""
        io(x,y,zc,f); shelf(x-1,y,zc,f,[main],up); shelf(x-2,y,zc,f,by,up2,True); ctrl(x-1,GY,zc,f); port(x-1,yu,zc,'up')
    # 1 grinder, 2 sawmill: controller in the middle layer, water tank on the left, power on the right
    for x,b,inp,main,by,n,ttl,sub in((X1-5,'industrial_grinder',('redstone_ore',20000),('redstone',15800),('techreborn:glowstone_small_dust',900),8,'INDUSTRIAL GRINDER','ore + water = up to 10x the yield'),(X1-10,'industrial_sawmill',('oak_log',20000),('oak_planks',15900),('techreborn:saw_dust',4000),6,'INDUSTRIAL SAWMILL','log + water = 4 planks and saw dust')):
        y=GY+2; body(x,y,zc,f,[(-1,1,BA,BA),(0,0,AD,'water[level=0]'),(1,1,BA,BA)]); io_={0:{'up':'in'}}; io_.update({s:{'down':'out'} for s in range(2,n-1)})
        tr(x,y,zc,f,b,10000,(),io_,n,fl('west')); put1(x-1,y,zc,TK,VA.tank('QUANTUM','minecraft:water',2000000)); shelf(x,y+1,zc,f,[inp]); outs(x,y-1,main,[by])
        trim((x-2,y,zc),(x-2,y+1,zc),(x-1,y+1,zc)); wire(GLF,(x+1,yu,pr),(x+1,yu,zc)); wire(GLF,(x+1,yu,zc),(x+1,GY,zc),cover=FLO)
        for v in(GY+1,GY+2): wire(GLF,(x+1,v,zc),cover='{id:"%s"}'%FR)
        put1(x+1,y+1,zc,FR); fill(x-2,y+2,zc,x+1,y+2,zc,TEAL); label(x-.5,y+2,zc,f,ttl,sub)
    # 3 distillation tower: controller in the base layer
    x=X1-15; y=GY+1; body(x,y,zc,f,[(0,1,BA,BA),(1,0,IN,'air'),(2,0,BA,'air'),(3,1,IN,IN)]); io_={0:{'up':'in'},1:{'east':'in'}}; io_.update({s:{'west':'out'} for s in(2,3,4,5)})
    tr(x,y,zc,f,'distillation_tower',10000,(),io_,7); shelf(x,y+1,zc,f,[('techreborn:oil_cell',7000)]); shelf(x+1,y,zc,f,[('techreborn:cell',7000)])
    outs(x-1,y,('techreborn:diesel_cell',7900),[('techreborn:sulfuric_acid_cell',2800),('techreborn:glyceryl_cell',200)],'gold','gold'); trim(*[(q,y+1,zc) for q in(x-3,x-2,x-1,x+1)])
    wire(GLF,(x,yu,pr),(x,yu,zc)); wire(GLF,(x,yu,zc),(x,GY,zc),cover=FLO); fill(x-3,y+2,zc,x+1,y+2,zc,TEAL); label(x-1,y+2,zc,f,'DISTILLATION TOWER','oil = diesel and sulfuric acid')
    # 4 vacuum freezer, 5 implosion compressor: controller on top, supplies beside it, storage line in the gap between both
    for x,b,n,L,ttl,sub in((X1-20,'vacuum_freezer',3,[(-3,1,AD,AD),(-2,0,IN,'air'),(-1,1,AD,AD)],'VACUUM FREEZER','packed ice = blue ice'),(X1-24,'implosion_compressor',5,[(-3,1,AD,AD),(-2,0,AD,'air'),(-1,1,AD,AD)],'IMPLOSION COMPRESSOR','diamond dust + TNT = industrial diamonds')):
        y=GY+4; z=zc-2; topbody(x,y,z,L); gap=X1-22
        if b=='vacuum_freezer':
            tr(x,y,z,f,b,10000,(),{0:{'west':'in'},1:{'east':'out'}},n); shelf(x-1,y,z,f,[('packed_ice',12000)]); shelf(x+1,y,z,f,[('blue_ice',8000)],'copper'); trim((x-1,y+1,z),(x+1,y+1,z)); ctrl(x,y+1,z,f); port(x,y+1,z-1,f); VA.cable((x,y+1,z-2),(gap,y+1,z-2))
        else:
            tr(x,y,z,f,b,10000,(),{0:{'west':'in'},1:{'east':'in'},2:{'up':'out'},3:{'up':'out'}},n); shelf(x-1,y,z,f,[('techreborn:diamond_dust',6000)]); shelf(x+1,y,z,f,[('tnt',12000)]); io(x,y+1,z,f)
            shelf(x-1,y+1,z,f,[('diamond',8100)],'copper'); shelf(x+1,y+1,z,f,[('techreborn:dark_ashes_dust',1800)],'copper',True); ctrl(x,y+2,z,f); trim((x-1,y+2,z),(x+1,y+2,z)); port(x,y+2,z-1,f); VA.cable((x,y+2,z-2),(gap,y+2,z-2),(gap,y+1,z-2))
        wire(GLF,(x,yu,pr),(x,yu,z-2)); wire(GLF,(x,yu,z-2),(x,y,z-2)); wire(GLF,(x,y,z-2),(x,y,z-1)); label(x,y-2,z+1,f,ttl,sub)
    VA.cable((gap,GY+5,zc-4),(gap,GY-2,zc-4)); VA.cable((gap,GY-2,zc-4),(gap,GY-2,cr),(gap,yu,cr))
    # ---------------------------------------------------------------- south row: machine, drawer, machine … each works from the drawer on its left into the one on its right
    z=ZC+7; f='north'; bk=z+1; y=GY+2; a,b=X1-24,X1-3; O=X1-157
    fill(X1-26,GY+1,bk,X1-1,GY+5,bk,AD); fill(X1-26,GY+1,z,X1-1,GY+4,z,W1); fill(X1-26,GY+5,z,X1-1,GY+5,z,TEAL); OC=OCT[1:] if OCT else ''; STOP='redstoneConfig:{elements:{recipe_processing:"ENABLED_ON"}}'
    D=[(154,'cell',40000,'EMPTY CELLS','emerald' if 0 else 'diamond'),(152,'water_cell',16000,'WATER','emerald'),(150,'electrolyzed_water_cell',16000,'ELECTROLYZED','emerald'),(148,'hydrogen_cell',30000,'HYDROGEN','emerald'),(146,'deuterium_cell',131000,'DEUTERIUM','diamond'),(144,'tritium_cell',131000,'TRITIUM','diamond'),
       (142,'minecraft:cobblestone',30000,'','gold'),(140,'scrap',16000,'SCRAP','iron'),(138,'uu_matter',1900,'UU MATTER','none'),(137,'endstone_dust',12000,'END STONE DUST','gold'),(135,'helium_cell',4080,'HELIUM','iron'),(133,'helium_coolant_cell_60k',480,'COOLANT','copper')]
    trim(*[(x+O,GY+1,z) for x in range(133,155)])
    for x,i,c,t,u in D: shelf(x+O,y,z,f,[(i if ':' in i else TB+i,c)],u); label(x+O,y+.72,z,f,t,'','#ffffff',.17) if t else None
    E,W='east','west'; dn=lambda *q:{s:{'down':'out'} for s in q}
    put1(153+O,y,z,st(WATER,facing=f) if 'facing' in B[WATER]['p'] else WATER,nbt(VA.tank('QUANTUM','minecraft:water',2000000)[1:-1],slotcfg(2,{0:{E:'in'},1:{W:'out'}})))
    for x,b_,cfg,n,ex in((151,'industrial_electrolyzer',{0:{E:'in'},2:{W:'out'}},7,1),(149,'industrial_electrolyzer',{0:{E:'in'},2:{W:'out'},**dn(3)},7,1),(147,'industrial_centrifuge',{0:{E:'in'},2:{W:'out'},**dn(3)},7,1),(145,'industrial_centrifuge',{0:{E:'in'},2:{W:'out'},**dn(3)},7,1),
                          (141,'recycler',{0:{E:'in'},1:{W:'out'}},3,0),(139,'matter_fabricator',{**{s:{E:'in'} for s in range(6)},**{s:{W:'out'} for s in range(6,11)}},12,0),(136,'industrial_centrifuge',{0:{E:'in'},1:{'up':'in'},3:{W:'out'},**dn(2,4,5)},7,0),(134,'solid_canning_machine',{0:{E:'in'},1:{'up':'in'},2:{W:'out'}},4,0)):
        tr(x+O,y,z,f,b_,10000 if b_!='matter_fabricator' else 100000,(),cfg,n,','.join(q for q in(STOP if ex else '',OC if ex else '') if q)); wire(GLF,(x+O,y,bk),(x+O,y+1,bk))
        if ex: put1(x+O,y+1,z,'redstone_lamp[lit=false]'); lever(x+O,y+1,z,f)
    for x,L in((149,[('compressed_air_cell',3000)]),(147,[('cell',6000)]),(145,[('cell',6000)])): shelf(x+O,GY+1,z,f,[(TB+i,c) for i,c in L],'gold',True)
    shelf(136+O,GY+1,z,f,[(TB+'helium3_cell',40),(TB+'tungsten_small_dust',90),('sand',900)],'iron',True); shelf(136+O,y+1,z,f,[(TB+'cell',6000)]); shelf(134+O,y+1,z,f,[(TB+'tin_ingot',9000)]); trim((135+O,y+1,z),(133+O,y+1,z),(137+O,y+1,z))
    for x,t,s in((153,'CELL FILLER','1  cell + water'),(151,'ELECTROLYZER I','2  charges the water'),(149,'ELECTROLYZER II','3  splits off hydrogen'),(147,'CENTRIFUGE I','4  hydrogen = deuterium'),(145,'CENTRIFUGE II','5  deuterium = tritium'),(141,'RECYCLER','anything = scrap'),(139,'MATTER FABRICATOR','scrap = UU matter'),(136,'CENTRIFUGE III','end stone = helium'),(134,'CANNING MACHINE','helium + tin = coolant')): label(x+O,y+2,z,f,t,s,s=.27)
    for x in(143,155,156,132,131): fill(x+O,GY+1,z,x+O,GY+4,z,FR) if x!=143 else fill(x+O,y,z,x+O,y+2,z,CY)
    wire(GLF,(134+O,y+1,bk),(151+O,y+1,bk))
    # a player detector in the middle of the floor: the storage units beside it feed the rows only while somebody is in the hall
    mx=X1-13; detector(mx,GY,ZC,17); su(mx,GY,ZC-1,'north',True); su(mx,GY,ZC+1,'south',True)
    for a in(-1,1): put1(mx+a,GY,ZC,'redstone_lamp[lit=false]'); [put1(mx+a,GY,ZC+q,CY) for q in(-1,1)]
    wire(GLF,(mx,GY,ZC-2),cover=FLO); wire(GLF,(mx,yu,ZC-2),(mx,yu-1,ZC-2),(mx,yu-1,pr),(mx,yu,pr)); wire(GLF,(mx,GY,ZC+2),cover=FLO); wire(GLF,(mx,yu,ZC+2),(mx,yu-1,ZC+2),(mx,yu-1,bk),(mx-1,yu-1,bk),(mx-1,y+1,bk))
    text(mx+.5,GY+4.4,z-.1,f,'PLAYER DETECTOR','#8ff0e4',.5); text(mx+.5,GY+4.18,z-.1,f,'the hall wakes up when somebody walks in','#ffffff',.26)
    ctrl(155+O,GY+1,z,f); trim((154+O,GY+1,z)); port(155+O,GY+1,bk,f); VA.cable((155+O,GY,bk),(155+O,yu,bk))
    text(X1-7.5,GY+6.2,z-.1,f,'FUSION FUEL REFINERY','#8ff0e4',1.1); text(X1-7.5,GY+5.78,z-.1,f,'the reactor has fuel for five months; pull the four levers to make more','#ffffff',.36); text(X1-18.5,GY+6.2,z-.1,f,'MATTER AND COOLANT','#8ff0e4',.8)
    # the reactor's own small network: only its two fuel drawers, a storage line two layers below the trunk and the two hoppers at the core
    port(146+O,y,bk,f); port(144+O,y,bk,f); L0=set(VA.CABLES); m=145+O; VA.cable((146+O,GY+1,bk),(144+O,GY+1,bk)); VA.cable((m,GY+1,bk),(m,GY-3,bk)); VA.cable((m,GY-3,bk),(CX-2,GY-3,bk),(CX-2,GY-3,CZ-2),(CX,GY-3,CZ-2)); VA.cable((CX-2,GY-3,CZ+2),(CX,GY-3,CZ+2))
    for s in(-2,2): VA.cable((CX,GY-3,CZ+s),(CX,GY+6,CZ+s))
    put1(CX-2,GY-4,CZ,'toms_storage:inventory_connector'); VA.LOCAL|=VA.CABLES-L0     # the network's connector has to tick: it stands below the reactor, which runs day and night, not in the hall that sleeps
    # lamps along the crown
    for x in range(X1-24,X1-1,6):
        for q in(-1,0,1): put1(x,GY+14,ZC+q,CY) if get(x,GY+14,ZC+q)==0 else None
def link():
    """storage trunk of the isle: both hall rows and the reactor on one line under the paving"""
    X1=CX-29; ZC=CZ+8; VA.cable((X1-2,GY-1,ZC+8),(X1+3,GY-1,ZC+8),(X1+3,GY-1,CZ),(CX-1,GY-1,CZ))
def build(): n=fusion(); heavy(); link(); return n
if __name__=='__main__':
    import time
    t=time.time(); d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    WIRES.clear(); VA.CABLES.clear(); print('coils',build()); lay_wires(); VA.lay_cables(); connect((115,140,100,250,195,230)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE',len(VA.CABLES),'cables',len(WIRES),'wires'); np.savez_compressed('/dev/shm/lab.npz',v=kit.V,s=np.array(kit.S))
