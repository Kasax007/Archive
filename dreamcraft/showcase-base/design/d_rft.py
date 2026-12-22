"""RFTools lab (lime hall of the tech isle): every RFTools mod on show, powered, owned and working where that needs no hand"""
import math, uuid
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from rooms import *; from tech import *; from farms import *; from supply import *
import d_vault as VA
from d_harvest import node, ok, _I, OWNER, P_
import d_tech as T
from d_lab import box, label, sample, GLF, HAZ, W1, CY, DARK, FR, AD
CX,CZ,GY=T.CX,T.CZ,T.GY; X0,ZC=CX+30,CZ-6          # gate x 216, axis z 159; the hall runs to the east
LI='lime_concrete'; DB='rftoolsdim:dimensional_'; MINT='#8fffd0'
U,BU,CO,DI,PO,SO,BS=('rftools%s:'%k for k in('utility','builder','control','dim','power','storage','base'))
_u=uuid.UUID(OWNER).int; OWN='[I;%s]'%','.join(str((v:=(_u>>(96-32*k))&0xffffffff)-(1<<32 if v>>31 else 0)) for k in range(4))
def own(mode='Ignored'): return '"mcjtylib:base_be_data":{ownerName:"%s",ownerUUID:%s,securityChannel:-1,rsMode:"%s"}'%(P_.get('ownerName',''),OWN,mode)
def it(slot,id_,n=1,comp=''): return '{Slot:%db,id:"%s",count:%d%s}'%(slot,mid(id_),n,',components:{%s}'%comp if comp else '')
def rf(x,y,z,b,f=None,energy=None,items=(),size=None,att='',extra='',mode='Ignored',**p):
    """RFTools machine owned by the player: energy as long, items [it(...)], att = further attachments"""
    q=[]
    if energy is not None: q.append('energy:%dL'%energy)
    if size: q.append('items:{Items:[%s],Size:%d}'%(','.join(items),size))
    if extra: q.append(extra)
    q.append('"fabric:attachments":{%s%s}'%(own(mode),','+att if att else '')); P=dict(p)
    if f and 'facing' in B[b]['p']: P['facing']=f
    put1(x,y,z,st(b,**P) if P else b,'{%s}'%','.join(q))
def card(dim,off,shape,solid=1,kind='shape_card_def',slot=0):
    return it(slot,BU+kind,1,'"rftoolsbuilder:shapecard_data":{channel:-1,dimensions:{dimension:[I;%d,%d,%d],offset:[I;%d,%d,%d],mode:0},tagMatching:0b,solid:%db,voiding:[],shape:"SHAPE_%s"}'%(*dim,*off,solid,shape))
def shield(x,y,z,cells,color=0x40ffb0,n=1,tex='SHIELD',hostile=True):
    """shield projector that raises its shield by itself on the first tick; cells = local block positions"""
    b=[]
    for c in cells:
        for v in(c[0]-x,c[1]-y,c[2]-z,0xffff):
            v&=0xffff; b+=[v>>8,v&255]
    by=','.join('%db'%(v-256 if v>127 else v) for v in b); xs,ys,zs=zip(*cells); c0=((min(xs)+max(xs)+1)//2-x,min(ys)-y,(min(zs)+max(zs)+1)//2-z)
    fl='{type:"hostile",action:1},' if hostile else ''
    rf(x,y,z,BU+f'shield_block{n}',None,200000,[card((max(xs)-min(xs)+1,max(ys)-min(ys)+1,max(zs)-min(zs)+1),c0,'BOX',1,slot=1)],3,'"rftoolsbuilder:shield_data":{render:"shield",texture:"%s",damage:"%s",blocklight:0b,color:%d,filters:[%s{type:"default",action:0}]}'%(TEXN[tex],DMG,color,fl),'composed:1b,active:0b,powerTimeout:0,infusable:256,relcoordsNew:[B;%s],gstates:[]'%by); SHIELDS.append(((x,y,z),tuple(cells)))
TEXN={'SHIELD':'shield','STRIPES':'stripes'}; DMG='DAMAGETYPE_GENERIC'; SHIELDS=[]
def screen(x,y,z,f,mods,size=0,color=0):
    """screen on the wall behind it; mods = [(module, data)]"""
    I=[it(k,U+m,1,d) for k,(m,d) in enumerate(mods)]
    rf(x,y,z,U+'screen',None,None,I,11,'"rftoolsutility:screen_data":{size:%d,transparent:0b,color:%d,bright:1b,truetype:0}'%(size,color),'connected:1b,powerOn:1b',facing=f,horizfacing=f); SCREENS.append((x,y,z))
def m_text(t,color=0x8fffd0,large=0,al='Center'): return ('text_module','"rftoolsutility:module_text_data":{line:"%s",color:%d,align:"%s",large:%db}'%(t,color,al,large))
def m_energy(p,t,color=0xffffff,side='up'): return ('energy_module','"rftoolsutility:module_energy_bar_data":{pos:{dimension:"minecraft:overworld",pos:[I;<<%d,%d,%d>>]},side:"%s",line:"%s",color:%d,align:"Left",rfRenderer:{hidebar:0b,formatStyle:"Compact",barMode:"Text",poscolor:65280,negcolor:16711680,gradient1:9437136,gradient2:20530,label:"FE"},monitor:"%s"}'%(*p,side,t,color,t))
def m_clock(t='',color=0x8fffd0,large=1): return ('clock_module','"rftoolsutility:module_clock_data":{color:%d,line:"%s",large:%db}'%(color,t,large))
def m_inv(p,t,s=(0,1,2,3)): return ('inventory_module','"rftoolsutility:module_inventory_data":{slot1:%d,slot2:%d,slot3:%d,slot4:%d,pos:{dimension:"minecraft:overworld",pos:[I;<<%d,%d,%d>>]},monitor:"%s"}'%(*s,*p,t))
SCREENS=[]
def receiver(x,y,z,name_): rf(x,y,z,U+'matter_receiver',None,100000,att='"rftoolsutility:matterreceiver_data":{id:-1,name:"%s",private:0b,players:[]}'%name_,extra='infusable:256')
def transmitter(x,y,z,name_,to=None,toname=''):
    d='destination:{pos:{dimension:"minecraft:overworld",pos:[I;<<%d,%d,%d>>]},name:"%s",privateAccess:0b},'%(*to,toname) if to else ''
    rf(x,y,z,U+'matter_transmitter',None,200000,att='"rftoolsutility:mattertransmitter_data":{%sbeamHidden:0b,name:"%s",once:0b,privateAccess:0b,players:[]}'%(d,name_),extra='infusable:256')
RATE=dict(flight=.004,featherfalling=.001,saturation=.001,luck=.002,peaceful=.0015)
def environment(x,y,z,mods,radius,miny,maxy,feeds=1):
    """environmental controller: complete NBT in one go, everybody inside the cylinder gets the effects.  Its cost per tick must stay below what
    its shared storages can give (8,192 per side), otherwise it switches off and on again: the field gets a little lower then"""
    cost=lambda top: sum(RATE[m] for m in mods)*math.pi*radius**2*(top-miny+1)*.75
    top=maxy
    while cost(maxy)>8000*feeds: maxy-=1
    if maxy!=top: print('field at',(x,y,z),'lowered from',top,'to',maxy,'cost',round(cost(maxy)))
    rf(x,y,z,U+'environmental_controller',None,500000,[it(k,U+m+'_module') for k,m in enumerate(mods)],7,'"rftoolsutility:environmental_data":{radius:%d,miny:%d,maxy:%d,mode:"blacklist",players:[]}'%(radius,miny,maxy),'infusable:256')
def tag(x,y,z,f,t,sub='',s=.27,col=MINT):
    """two lines on the dark band above a machine"""
    dx,dz=D4[f]; text(x+.5+dx*.53,y+.42,z+.5+dz*.53,f,t,col,s)
    if sub: text(x+.5+dx*.53,y+.16,z+.5+dz*.53,f,sub,'#ffffff',s*.68)
def wall(z,f,bk):
    """machine wall: panels with the wires at bk, white fronts at z, a dark band for the names"""
    a,b=X0+2,X0+20
    fill(a,GY+1,bk,b,GY+6,bk,AD); fill(a,GY+1,z,b,GY+1,z,DB+'small_blocks'); fill(a,GY+2,z,b,GY+2,z,DB+'block'); fill(a,GY+3,z,b,GY+3,z,'black_concrete'); fill(a,GY+4,z,b,GY+4,z,DB+'block'); fill(a,GY+5,z,b,GY+5,z,'black_concrete'); fill(a,GY+6,z,b,GY+6,z,LI); fill(a,GY,z,b,GY,z,DB+'cross_block')
    for x in range(a,b+1,3):
        if (x-a)%6==0: put1(x,GY+2,z,CY); put1(x,GY+4,z,CY); put1(x,GY+1,z,DB+'cross2_block')
    for y in(GY+2,GY+4): wire(GLF,(a,y,bk),(b,y,bk))
    wire(GLF,(b,GY+2,bk),(b,GY+4,bk))
E=lambda k: BS+'x'
def north():
    """power, crafting, storage (faces south)"""
    z,bk,f=ZC-7,ZC-8,'south'; wall(z,f,bk); a=X0+3
    # --- power
    rf(a,GY+2,z,PO+'coalgenerator',f,200000,[it(0,'coal',64)],2,lit='true'); tag(a,GY+3,z,f,'COAL GENERATOR','60 per tick')
    for k,(c,e,n) in enumerate((('cell1',500000,'500,000'),('cell2',4000000,'4 million'),('cell3',20000000,'20 million'))):
        x=a+1+k; rf(x,GY+2,z,PO+c,None,e,extra='mode:"002000"'); rf(x,GY+2,z+1,BS+'information_screen',f) if k==2 else None; tag(x,GY+3,z,f,'POWER CELL %d'%(k+1),n)
    rods=[it(k,PO+'blazing_rod',1,'"rftoolspower:blazing_rod_data":{steps:64,time:0f,quality:600000f,duration:60000f}') for k in range(4)]
    rf(a,GY+4,z,PO+'blazing_generator',f,500000,rods,4,extra=','.join('rftMax%d:600,ticks%d:60000'%(k,k) for k in range(4)),working='true'); tag(a,GY+5,z,f,'BLAZING GENERATOR','2,400 per tick')
    rf(a+1,GY+4,z,PO+'blazing_infuser',f,100000); tag(a+1,GY+5,z,f,'BLAZING INFUSER','better rods')
    rf(a+2,GY+4,z,PO+'dimensionalcell_simple'); rf(a+3,GY+4,z,PO+'dimensionalcell_advanced'); tag(a+2.5,GY+5,z,f,'DIMENSIONAL CELLS','one store, everywhere')
    rf(a+5,GY+2,z,PO+'endergenic',None,100000); tag(a+5,GY+3,z,f,'ENDERGENIC','a pearl in a loop'); rf(a+5,GY+4,z,PO+'pearl_injector',f); tag(a+5,GY+5,z,f,'PEARL INJECTOR','starts the loop')
    rf(a+4,GY+4,z,PO+'blazing_agitator',None,100000,rods[:1]+[it(k,PO+'blazing_rod') for k in range(1,9)] if 0 else ()); tag(a+4,GY+5,z,f,'BLAZING AGITATOR','')
    for x_,y_,b,t,s in((a+4,GY+2,'power_monitor','POWER MONITOR','redstone from a cell'),(a+6,GY+2,'ender_monitor','ENDER MONITOR','waits for the pearl'),(a+6,GY+4,'power_level','POWER LEVEL','')): rf(x_,y_,z+1,PO+b,logic_facing='north_todown'); tag(x_,y_+1,z,f,t,s)
    # --- crafting: the big crafter really crafts, from the storage network and back into it
    w=lambda i,n=1: '{id:"%s",count:%d}'%(mid(i),n); P=w('oak_planks'); S_='{}'
    R=lambda g,res: '{inv:[%s],result:%s,keepOne:"All",craftMode:"Ext"}'%(','.join(g),res)
    rec=[R([P,S_,S_,P]+[S_]*5,w('stick',4)),R([P]*4+[S_]+[P]*4,w('chest')),R([P,P,S_,P,P]+[S_]*4,w('crafting_table')),R([P,P,S_]+[S_]*6,w('oak_pressure_plate'))]
    none=R([S_]*9,'{}'); cr=lambda L,n: '"rftoolsutility:crafter_data":{ghostSlots:[%s],recipes:[%s],speedMode:"Slow"}'%(','.join(['{}']*30),','.join(L+[none]*(n-len(L))))
    x=a+11; out=['stick','chest','crafting_table','oak_pressure_plate']; shelf(x,GY+1,z,f,[(i,1800) for i in out]); port(x,GY,z,'up'); hop(x,GY+2,z); hop(x,GY+4,z); shelf(x,GY+5,z,f,[('oak_planks',26000)])
    rf(x,GY+3,z,U+'crafter3',f,50000,[it(10,'oak_planks',64)],41,cr(rec,8)); wire(GLF,(x,GY+3,bk)); label(x,GY+4,z,f,'CRAFTER III','8 recipes, crafts by itself',MINT,.3)
    VA.CABLES.add((x,GY-1,z))
    rf(a+7,GY+2,z,U+'crafter1',f,50000,size=41,att=cr([],2)); tag(a+7,GY+3,z,f,'CRAFTER I','2 recipes'); rf(a+8,GY+2,z,U+'crafter2',f,50000,size=41,att=cr([],4)); tag(a+8,GY+3,z,f,'CRAFTER II','4 recipes')
    rf(a+7,GY+4,z,SO+'crafting_manager'); tag(a+7,GY+5,z,f,'CRAFTING MANAGER','crafts on request'); rf(a+8,GY+4,z,BS+'machine_infuser',f,50000,size=2); tag(a+8,GY+5,z,f,'MACHINE INFUSER','shards make machines better')
    # --- storage: four stocked modules, one scanner over everything within 20 blocks
    m=[(a+13,'STORAGE MODULE','modular storage'),(a+14,'','')]
    rf(a+13,GY+2,z,SO+'modular_storage',f,None,[it(0,SO+'storage_module3')],None) if 0 else rf(a+13,GY+2,z,SO+'modular_storage',f); tag(a+13,GY+3,z,f,'MODULAR STORAGE','one block, 500 slots')
    boxes=[(a+13,GY+4,z),(a+14,GY+4,z),(a+16,GY+4,z)]
    for k,(p,L) in enumerate(zip(boxes,(['iron_ingot','gold_ingot','diamond','emerald'],['redstone','lapis_lazuli','quartz','coal'],['rftoolsbase:dimensionalshard','ender_pearl','blaze_rod','glowstone_dust']))): box(*p,f,[i for i in L if mid(i) in _I],1200)
    text(a+15,GY+5.3,z+1.03,f,'SCANNED BOXES',MINT,.27)
    inv=','.join('{c:[I;<<%d,%d,%d>>]}'%p for p in boxes+[(x,GY+1,z),(x,GY+5,z)]); rf(a+14,GY+2,z,SO+'storage_scanner',f,50000,extra='inventories:[%s],routable:[{c:[I;<<%d,%d,%d>>]}]'%(inv,*boxes[0]),att='"rftoolsstorage:storage_scanner_data":{radius:20,exportc:0b,wideview:1b,sortingMode:"NAME"}'); tag(a+14,GY+3,z,f,'STORAGE SCANNER','finds everything')
    rf(a+16,GY+2,z,U+'tank'); tag(a+16,GY+3,z,f,'TANK','')
    text(X0+11.5,GY+7.3,z+.4,f,'POWER  -  CRAFTING  -  STORAGE',MINT,1.0); return (x,GY-1,z)
def south():
    """teleport, builder, environment, control (faces north)"""
    z,bk,f=ZC+7,ZC+8,'north'; wall(z,f,bk); a=X0+3
    # --- teleport bay: pads on the floor, dialled by hand or preset
    rf(a,GY+2,z,U+'dialing_device',f,50000); tag(a,GY+3,z,f,'DIALING DEVICE','choose where to go'); put1(a+1,GY+2,z,U+f'destination_analyzer[facing={f}]'); tag(a+1,GY+3,z,f,'DESTINATION ANALYZER','is it safe?')
    environment(a+2,GY+2,z,('peaceful','saturation','luck'),24,GY-2,GY+16); tag(a+2,GY+3,z,f,'ENVIRONMENTAL CONTROLLER','good luck and no monsters'); rf(a+3,GY+2,z,U+'spawner',f,100000,[it(0,U+'syringe',1,'"rftoolsutility:syringe_data":{mob:"minecraft:blaze",level:10}')],1,mode='On'); tag(a+3,GY+3,z,f,'SPAWNER','a mob from a syringe'); rf(a+6,GY+2,z,U+'matter_beamer',None,100000,mode='On'); tag(a+6,GY+3,z,f,'MATTER BEAMER','feeds the spawner')
    for k,(b,t,s) in enumerate((('simple_dialer','SIMPLE DIALER','redstone dials'),('redstone_transmitter','TRANSMITTER','redstone ...'),('redstone_receiver','RECEIVER','... without wires'))): rf(a+k,GY+4,z-1,U+b,logic_facing='south_todown'); tag(a+k,GY+5,z,f,t,s)
    # --- builder and shield
    rf(a+4,GY+2,z,BU+'builder',f,1000000,[card((9,5,9),(6,0,0),'BOX',1,'shape_card_quarry')],2,mode='On'); put1(a+4,GY+1,z,'chest[facing=north]') if 0 else None; tag(a+4,GY+3,z,f,'BUILDER','digs, builds, moves')
    rf(a+5,GY+2,z,BU+'composer',f); tag(a+5,GY+3,z,f,'COMPOSER','joins shapes'); rf(a+7,GY+2,z,BU+'scanner',f,500000); tag(a+7,GY+3,z,f,'SCANNER','copies a building'); rf(a+8,GY+2,z,BU+'vehicle_builder',f); tag(a+8,GY+3,z,f,'VEHICLE BUILDER','moving platforms')
    for k,(b,t,s) in enumerate((('mover','MOVER','a stop of the platform'),('mover_controller','MOVER CONTROLLER','calls the platform'),('mover_control','CONTROL PANEL',''),('mover_status','STATUS',''),('space_chamber_controller','SPACE CHAMBER','a room on a card'))): x=a+(3,4,5,7,8)[k]; rf(x,GY+4,z,BU+b,f); tag(x,GY+5,z,f,t,s)
    # --- control
    for k,(b,t,s) in enumerate((('processor','PROCESSOR','runs your programs'),('programmer','PROGRAMMER','writes them'))): rf(a+13+k,GY+2,z,CO+b,f,100000); tag(a+13+k,GY+3,z,f,t,s)
    for k,(b,t,s) in enumerate((('node','NODE','more inputs'),('workbench','WORKBENCH',''),('craftingstation','CRAFTING STATION','crafts on call'))): x=a+(13,14,16)[k]; rf(x,GY+4,z,CO+b,f); tag(x,GY+5,z,f,t,s)
    rf(a+16,GY+2,z,CO+'tank'); tag(a+16,GY+3,z,f,'MULTI TANK','')
    # --- redstone logic, flat on the wall
    fill(a+9,GY+2,z,a+11,GY+4,z,'black_concrete'); L=['timer','counter','sequencer','logic','sensor','invchecker','wire','analog','digit']
    for k,b in enumerate(L): rf(a+9+k%3,GY+4-k//3,z-1,U+b,logic_facing='south_todown')
    text(a+10.5,GY+5.35,z-.03,f,'REDSTONE LOGIC',MINT,.32)
    text(X0+11.5,GY+7.3,z+.6,f,'TELEPORT  -  BUILDER  -  CONTROL',MINT,1.0)
def gate():
    """force field in the hall's gate: players and items pass, monsters do not"""
    cells=[(X0,GY+v,ZC+k) for k in range(-3,4) for v in range(1,5) if get(X0,GY+v,ZC+k)==0]
    shield(X0+1,GY,ZC+5,cells,0x40ffb0); wire(GLF,(X0+1,GY-1,ZC+5)); return len(cells)
def centre():
    """projector with a turning hologram"""
    x,z=X0+12,ZC; c=circle(x,z,4.4); c.fill(c.m,GY,GY,DB+'block'); c.fill(c.edge(),GY,GY,DB+'cross_block'); c=circle(x,z,2.4); c.fill(c.m,GY+1,GY+1,DB+'pattern1_block'); 
    for dx,dz,q in((1,0,'west'),(-1,0,'east'),(0,1,'north'),(0,-1,'south')): 
        for k in(-1,0,1): put1(x+dx*3+(k if dz else 0),GY+1,z+dz*3+(k if dx else 0),f'smooth_quartz_stairs[facing={q},half=bottom]')
    rf(x,GY+2,z,BU+'projector','west',500000,[card((31,29,31),(0,0,0),'HEART',0)],1,extra='offs:0.6f,scale:0.13f,angle:0f,rot:1b,scan:1b,sound:0b,grayscale:0b,render_models:0b,projecting:1b,active:1b,infusable:256')
    for dx,dz in((-2,-2),(2,-2),(-2,2),(2,2)): put1(x+dx,GY+1,z+dz,DB+'pattern1_block'); put1(x+dx,GY+2,z+dz,DB+'cross2_block'); put1(x+dx,GY+3,z+dz,'verdant_froglight')
    wire(GLF,(x,GY+1,z)); wire(GLF,(x,GY+1,z),(x,GY-1,z)); wire(GLF,(x,GY-1,z),(x,GY-1,ZC-8)); wire(GLF,(x,GY-1,ZC-8),(x,GY+2,ZC-8))
    text(x-3.6,GY+1.35,z+.5,'west','PROJECTOR',MINT,.42); text(x-3.6,GY+1.08,z+.5,'west','shows a shape before it is built','#ffffff',.26)
    # pads: arrival and departure, the preset destination is set by the sky port
    for dz,n in((-3,'r'),(3,'t')):
        c=circle(X0+5,z+dz,1.5); c.fill(c.m,GY,GY,DB+'cross2_block')
    receiver(X0+5,GY,z-3,'Tech Isle - RFTools Lab'); PADS['lab']=(X0+5,GY,z-3); PADS['lab_t']=(X0+5,GY,z+3); put1(X0+5,GY,z+3,U+'matter_transmitter'); put1(X0+5,GY,z+4,U+'matter_booster[facing=north]')
    for dz in(-3,3): wire(GLF,(X0+5,GY-1,z+dz))
    wire(GLF,(X0+5,GY-1,z-3),(X0+5,GY-1,z+3)); wire(GLF,(X0+5,GY-1,z),(x,GY-1,z)); wire(GLF,(X0+1,GY-1,z+5),(X0+1,GY-1,z)); wire(GLF,(X0+1,GY-1,z),(X0+5,GY-1,z))
    text(X0+5.5,GY+.03,z-4.6,'north','ARRIVAL',MINT,.4) if 0 else None
PADS={}
def dims():
    """end wall: RFTools Dimensions in front of a gate made of dimensional blocks, the gate's surface is a shield"""
    xb=X0+24; cy=GY+7; xs=xb-1; fill(xb-3,GY+1,ZC-5,xb,GY+1,ZC+5,DB+'small_blocks')
    for k in range(-5,6): put1(xb-4,GY+1,ZC+k,'smooth_quartz_stairs[facing=east,half=bottom]')
    cells=[]
    for a in range(-6,7):
        for b in range(-6,7):
            r=math.hypot(a,b); p=(xb,cy+b,ZC+a)
            if cy+b<GY+2: continue
            if 4.3<=r<=5.7: put1(*p,CY if (abs(a)+abs(b))%4==0 and 0 else DB+('pattern1_block' if (round(math.degrees(math.atan2(b,a)))//30)%2==0 else 'cross2_block'))
            elif r<4.3: put1(*p,'black_concrete'); cells.append((xs,cy+b,ZC+a))
    for a in range(-6,7):
        for b in range(-6,7):
            r=math.hypot(a,b)
            if 4.3<=r<=5.7 and cy+b>=GY+2: put1(xs,cy+b,ZC+a,DB+'pattern1_block' if (a+b)%2 else BS+'dimensionalshard_overworld')
    cells=[c for c in cells if get(*c)==0]; shield(xs,GY+1,ZC,cells,0x9060ff,1,'STRIPES',False); wire(GLF,(xs,GY,ZC))
    # consoles left and right of the gate
    L=[(-5,'enscriber','ENSCRIBER','dimlets into a tab'),(-4,'dimlet_workbench','DIMLET WORKBENCH','takes tabs apart'),(5,'dimension_editor','DIMENSION EDITOR','changes a world'),(4,'knowledge_holder','KNOWLEDGE HOLDER','what you learned')]
    for dz,b,t,s in L:
        rf(xs-1,GY+2,ZC+dz,DI+b,'west',100000 if b in('dimension_editor',) else None); text(xs-1.06,GY+3.35,ZC+dz+.5,'west',t,MINT,.24); text(xs-1.06,GY+3.15,ZC+dz+.5,'west',s,'#ffffff',.16)
    rf(xs-1,GY+2,ZC-2,DI+'researcher',None,100000); rf(xs-1,GY+2,ZC+2,DI+'dimension_builder','west',5000000); put1(xs-1,GY+2,ZC+3,DI+'activity_probe')
    text(xs-1.06,GY+3.35,ZC+2.5,'west','DIMENSION BUILDER',MINT,.24); text(xs-1.06,GY+3.15,ZC+2.5,'west','makes a whole new world','#ffffff',.16); text(xs-1.06,GY+2.75,ZC-1.5,'west','RESEARCHER',MINT,.24)
    for k in range(-5,6): wire(GLF,(xs-1,GY+1,ZC+k),cover='{id:"%s"}'%(DB+'small_blocks'))
    wire(GLF,(xs-1,GY+1,ZC),(xs-1,GY,ZC)); wire(GLF,(xs-1,GY,ZC),(xs,GY,ZC)); wire(GLF,(xs-1,GY,ZC),(xs-1,GY-1,ZC)); wire(GLF,(xs-1,GY-1,ZC),(X0+12,GY-1,ZC))
    # absorbers on pedestals: how dimlets are found
    for dz,b in((-7,'biome_absorber'),(-6,'fluid_absorber'),(6,'block_absorber'),(7,'structure_absorber')): put1(xb-1,GY+1,ZC+dz,DB+'pattern2_block' if 'block_' not in b else 'smooth_quartz_slab[type=bottom]'); rf(xb-1,GY+2,ZC+dz,DI+b)
    # big screens above
    for dz,mods in((-7,[m_text('POWER',large=1),m_energy((X0+6,GY+2,ZC-7),'Cell III'),m_energy((X0+5,GY+2,ZC-7),'Cell II'),m_energy((X0+4,GY+2,ZC-7),'Cell I')]),(6,[m_clock('Lab time '),m_text('Dreamcraft'),m_text('RFTools Lab',0xffffff)])):
        for a in range(-1,1):
            for b in(0,1): put1(xb,GY+6+b,ZC+dz+a+1,'black_concrete')
        screen(xs,GY+7,ZC+dz,'west',mods,1)
    ctrl_=(xs-1,GY+2,ZC); rf(*ctrl_,U+'screen_controller','west',None,extra='Energy:60000L,screensx:[I;<<x %s>>],screensy:[I;%s],screensz:[I;<<z %s>>]'%(' '.join(str(p[0]) for p in SCREENS),','.join(str(p[1]) for p in SCREENS),' '.join(str(p[2]) for p in SCREENS)))
    text(xs-1.06,GY+3.35,ZC+.5,'west','SCREEN CONTROLLER',MINT,.24)
    text(xb+.94,GY+13.1,ZC+.5,'west','RFTOOLS',MINT,2.2) if 0 else None
def floor():
    for x in range(X0+1,X0+21):
        for k in(-1,0,1): put1(x,GY,ZC+k,DB+('blank_block' if k else 'cross_block'))
        for k in(-2,2): put1(x,GY,ZC+k,LI)
def link():
    """power node of the lab and its storage line to the reactor's trunk"""
    node(X0+23,GY-1,ZC-8,'west'); wire(GLF,(X0+22,GY-1,ZC-8),(X0+12,GY-1,ZC-8)); 
    for y in(GY+2,): wire(GLF,(X0+12,GY-1,ZC+8),(X0+12,y,ZC+8)); wire(GLF,(X0+12,GY-1,ZC),(X0+12,GY-1,ZC+8))
def build():
    floor(); a=north(); south(); centre(); n=gate(); dims(); link()
    # storage line of the lab: one layer below the wires, then around the core to the trunk
    VA.cable(a,(a[0],GY-2,a[2]),(X0-8,GY-2,a[2]),(X0-8,GY-1,a[2])); VA.cable((X0-8,GY-1,a[2]),(X0-8,GY-1,CZ-4),(CX-2,GY-1,CZ-4),(CX-2,GY-1,CZ)); return n,len(SCREENS),PADS
if __name__=='__main__':
    import time
    t=time.time(); d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    WIRES.clear(); VA.CABLES.clear(); print(build()); lay_wires(); VA.lay_cables(); connect((180,140,140,245,175,180))
    for p,cs in SHIELDS:
        for c in cs: put1(*c,'rftoolsbuilder:shielding_translucent[render=shield]') if get(*c)==0 else None
    print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE',len(VA.CABLES),'cables',len(WIRES),'wires'); np.savez_compressed('/dev/shm/rft.npz',v=kit.V,s=np.array(kit.S))
