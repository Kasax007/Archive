"""Voltage hall (orange hall of the tech isle): Energized Power line, generator gallery, lightning coil, control deck"""
import math
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from rooms import *; from tech import *; from farms import *; from supply import *
import d_vault as VA
from d_harvest import node, ok, _I
import d_tech as T
from d_lab import box, label, sample, GLF, HAZ, W1, CY, DARK, FR, AD
CX,CZ,GY=T.CX,T.CZ,T.GY; X0,Z0=CX+4,CZ+30          # gate centre 190/195, the hall runs to the south
OR='orange_concrete'; CU='waxed_cut_copper'; CP='rechiseled:copper_block_polished'; CL='rechiseled:copper_block_lines'; CG_='rechiseled:copper_block_gears'
CIT='magic_vibe_decorations:citrine_crystal_lamp'; ST='energizedpower:'
def epcol(x,y,z,f,b,inp,out,ttl,sub,energy=30000):
    """supply drawer > hopper > machine > hopper > product drawer, one above the other; rests when the product drawer is full"""
    ep(x,y+2,z,f,b,energy); hop(x,y+1,z); hop(x,y+3,z); shelf(x,y,z,f,out[0],out[1]); shelf(x,y+4,z,f,[inp]); label(x,y+3,z,f,ttl,sub,'#ffc76a',.32)
def epcol_net(x,y,z,f,b,inp,out,ttl,sub,xp,energy=30000):
    """the same for furnaces, but the supply comes over a tiny storage network: its hopper asks the furnace only twice a second. A vanilla hopper asks
    in every tick, and a powered furnace searches all smelting recipes for each question"""
    ep(x,y+2,z,f,b,energy); hop(x,y+1,z); shelf(x,y,z,f,out[0],out[1]); intake(x,y+3,z,mid(inp[0]),'down'); port(x,y+4,z,'up'); put1(xp,y+4,z,'toms_storage:inventory_connector'); shelf(x,y+5,z,f,[inp]); trim((x,y+5,z-1))
    VA.LOCAL|={(x,y+3,z),(x,y+4,z),(xp,y+4,z)}; label(x,y+3,z,f,ttl,sub,'#ffc76a',.32)
def line():
    """west wall: ten processing machines"""
    xp,x=X0-8,X0-7; f='east'; y=GY+1; za,zb=Z0+3,Z0+25
    fill(xp,GY+1,za,xp,GY+6,zb,AD); fill(x,GY+1,za,x,GY+5,zb,W1); fill(x,GY+6,za,x,GY+6,zb,OR); fill(x,GY,za,x,GY,zb,'light_gray_concrete')
    U=[('sawmill',('oak_log',20000),([('oak_planks',6000),('energizedpower:sawdust',900)],'gold'),'SAWMILL','logs = 6 planks'),
       ('elite_powered_furnace',('sand',20000),([('glass',5200)],'iron'),'ELITE FURNACE','sand = glass'),
       ('compressor',('copper_ingot',16000),([('energizedpower:copper_plate',2600)],'iron'),'COMPRESSOR','copper plates'),
       ('compressor',('gold_ingot',8000),([('energizedpower:gold_plate',1900)],'copper'),'COMPRESSOR','gold plates'),
       ('energizer',('copper_ingot',9000),([('energizedpower:energized_copper_ingot',900)],'copper'),'ENERGIZER','energized copper'),
       ('energizer',('gold_ingot',3000),([('energizedpower:energized_gold_ingot',400)],'none'),'ENERGIZER','energized gold'),
       ('crystal_growth_chamber',('amethyst_shard',4000),([('amethyst_shard',3000)],'copper'),'CRYSTAL CHAMBER','grows amethyst'),
       ('advanced_pulverizer',('raw_iron',12000),([('energizedpower:iron_dust',2800)],'iron'),'ADV. PULVERIZER','raw iron = 2 dust'),
       ('advanced_pulverizer',('raw_gold',8000),([('energizedpower:gold_dust',1500)],'copper'),'ADV. PULVERIZER','raw gold = 2 dust'),
       ('elite_powered_furnace',('energizedpower:iron_dust',14000),([('iron_ingot',5000)],'iron'),'ELITE FURNACE','dust = ingots')]
    zs=[Z0+4+2*k for k in range(11) if k!=5]; zm=Z0+14; wire(GLF,(xp,GY+3,za),(xp,GY+3,zb))
    for z in range(za,zb+1):
        if z not in zs: put1(x,GY+3,z,CIT if (z-za)%4==0 else 'factory_blocks:circuit' if 'factory_blocks:circuit' in B else W1); trim((x,GY+1,z),(x,GY+5,z))
    for z,(b,inp,out,ttl,sub) in zip(zs,U): epcol_net(x,y,z,f,b,inp,out,ttl,sub,xp) if 'furnace' in b else epcol(x,y,z,f,b,inp,out,ttl,sub)
    # the free place in the middle joins the supplies above and the products below; one network connection for all of them
    trim(*[(x,GY+v,zm) for v in(2,3,4)]); ctrl(x,GY+1,zm,f); port(x,GY,zm,'up'); VA.cable((x,GY-1,zm),(x,GY-1,za))
    node(xp,GY+3,zb+1,'north'); text(x+.6,GY+7.0,Z0+14.5,'east','ENERGIZED POWER','#ffb347',1.25); return (x,GY-1,za)
def cellgen(x,y,z,f,b,fuel,ttl,sub):
    """generator that burns cells: fuel drawer on top of it, empty cells into the drawer below"""
    tr(x,y,z,f,b,None,(),{0:{'up':'in'},1:{'down':'out'}},3); shelf(x,y-1,z,f,[('techreborn:cell',4000)],'gold',True); shelf(x,y+1,z,f,[fuel],'diamond'); label(x,y+2,z,f,ttl,sub,'#ffc76a',.32)
def gallery():
    """east wall: every way to make power"""
    xp,x=X0+8,X0+7; f='west'; y=GY+2; za,zb=Z0+3,Z0+25; zm=Z0+14
    fill(xp,GY+1,za,xp,GY+6,zb,AD); fill(x,GY+1,za,x,GY+5,zb,W1); fill(x,GY+6,za,x,GY+6,zb,OR); fill(x,GY,za,x,GY,zb,'light_gray_concrete'); wire(GLF,(xp,y,za),(xp,y,zb))
    zs=[Z0+4+2*k for k in range(11) if k!=5]
    for z in range(za,zb+1):
        if z not in zs: put1(x,GY+3,z,CIT if (z-za)%4==0 else 'factory_blocks:circuit' if 'factory_blocks:circuit' in B else W1); put1(x,GY+1,z,HAZ)
    for z in range(za,zs[7]+1): trim((x,GY+1,z),(x,GY+4,z))
    def solid(z,s,be,fuel,ttl,sub): put1(x,y,z,s,be); hop(x,y+1,z); shelf(x,y+2,z,f,[fuel]); label(x,y+1,z,f,ttl,sub,'#ffc76a',.32)
    solid(zs[0],'energizedpower:coal_engine[facing=west]',None,('charcoal',9000),'COAL ENGINE','charcoal')
    tr(x,y,zs[1],f,'solid_fuel_generator',None,(),{0:{'up':'in'}},2); shelf(x,y+1,zs[1],f,[('coal',9000)]); label(x,y+2,zs[1],f,'SOLID FUEL GENERATOR','coal','#ffc76a',.32)
    solid(zs[2],'rftoolspower:coalgenerator[facing=west]','{items:{Items:[{Slot:0b,id:"minecraft:coal",count:64}],Size:2}}',('coal',9000),'RFTOOLS GENERATOR','coal, 60 per tick')
    for z,b,fu,t1,t2 in((zs[3],'diesel_generator','diesel_cell','DIESEL GENERATOR','from the distillation tower'),(zs[4],'semi_fluid_generator','oil_cell','SEMI FLUID GENERATOR','oil'),(zs[5],'gas_turbine','hydrogen_cell','GAS TURBINE','hydrogen from the refinery'),(zs[6],'thermal_generator','lava_cell','THERMAL GENERATOR','lava'),(zs[7],'plasma_generator','heliumplasma_cell','PLASMA GENERATOR','helium plasma')): cellgen(x,y,z,f,b,('techreborn:'+fu,100000),t1,t2)
    trim(*[(x,GY+v,zm) for v in(2,3)]); ctrl(x,GY+1,zm-1,f)     # the fuel is a store of its own: this row may sleep while nobody is there
    # heat generator with lava below it, closed in on every side
    # (at the end of the row: beside the wooden drawers the lava could set fire to them)
    z=zs[9]; put1(x,y,z,'energizedpower:heat_generator'); put1(xp,y,z,AD); WIRES.pop((xp,y,z),None); put1(x,y-1,z,'lava[level=0]')
    put1(x-1,GY+1,z,'techreborn:reinforced_glass'); wire(GLF,(xp,y,z-1),(xp,y+1,z-1)); wire(GLF,(xp,y+1,z-1),(xp,y+1,z+1)); wire(GLF,(xp,y+1,z+1),(xp,y,z+1)); wire(GLF,(x,y+1,z)); label(x,y+2,z,f,'HEAT GENERATOR','lava below it','#ffc76a',.32); wire(GLF,(xp,y+1,z),(x,y+1,z))
    put1(x,y,zs[8],'techreborn:computer_cube[facing=west]' if 'facing' in B['techreborn:computer_cube']['p'] else 'techreborn:computer_cube')
    node(xp,y,zb+1,'up'); text(x+.4,GY+7.0,Z0+14.5,'west','GENERATOR GALLERY','#ffb347',1.25); return (x,GY-1,za)
def coil():
    """the lightning coil: a rod on the roof catches real lightning, elite battery boxes store it"""
    cx,cz=X0,Z0+14; c=circle(cx,cz,5.3); c.fill(c.m,GY,GY,CU); c.fill(c.edge(),GY,GY,HAZ); c=circle(cx,cz,3.4); c.fill(c.m,GY+1,GY+1,CG_); c=circle(cx,cz,2.4); c.fill(c.m,GY+2,GY+2,CL)
    for a,b,f in((3,0,'east'),(-3,0,'west'),(0,3,'south'),(0,-3,'north')): put1(cx+a,GY+1,cz+b,f'energizedpower:elite_battery_box[facing={f}]','{energy:%dL}'%200000000); wire(GLF,(cx,GY,cz),(cx+a,GY,cz+b))
    for v in range(GY+3,GY+10):
        for a in(-1,0,1):
            for b in(-1,0,1): put1(cx+a,v,cz+b,CIT if (v-GY)%3==1 and (a==0)!=(b==0) else CP if (v-GY)%3==1 else CL)
        for a,b,f in((2,0,'west'),(-2,0,'east'),(0,2,'north'),(0,-2,'south')):
            for k in(-1,0,1): put1(cx+a+(k if a==0 else 0),v,cz+b+(k if b==0 else 0),st('waxed_cut_copper_slab',type='bottom' if (v-GY)%2 else 'top')) if v<GY+9 else None
    g=G(cx-5,GY+8,cz-5,cx+5,GY+13,cz+5); d=np.hypot(np.hypot(g.x-cx,g.z-cz)-2.9,(g.y-(GY+10.5))*1.05); put(g,d<=1.35,Mix((CP,5),('waxed_copper_block',2),seed=9)); put(g,(np.hypot(g.x-cx,g.z-cz)<=2.2)&(np.abs(g.y-(GY+10.5))<.6),CP)
    top=GY+12
    for y in range(GY+1,T.GY+16): 
        if y>top and get(cx,y,cz) and y>GY+14: pass
    crown=max(y for y in range(GY+8,GY+18) if get(cx,y,cz)); wire(GLF,(cx,GY,cz),(cx,crown,cz)); put1(cx,crown+1,cz,'energizedpower:lightning_generator'); put1(cx,crown+2,cz,'waxed_lightning_rod[facing=up]')
    for y in range(top,crown): wire(GLF,(cx,y,cz),cover='{id:"minecraft:waxed_cut_copper"}')
    # four pylons with the storage blocks of every age, lightning between them and the ring
    P=[('energizedpower:battery_box','{energy:60000L}','BATTERY BOX','65,536 E'),('energizedpower:advanced_battery_box','{energy:8000000L}','ADVANCED BATTERY BOX','8.4 million E'),('techreborn:medium_voltage_su','{PowerAcceptor:{energy:250000L}}','MV STORAGE UNIT','300,000 E'),('techreborn:high_voltage_su','{PowerAcceptor:{energy:900000L}}','HV STORAGE UNIT','1 million E')]
    for (a,b),(s,be,t1,t2) in zip(((-5,-6),(5,-6),(-5,6),(5,6)),P):
        x,z=cx+a,cz+b; f='north' if b<0 else 'south'; put1(x,GY+1,z,CU); put1(x,GY+2,z,st(s,facing=f),be)
        for v in range(3,6): put1(x,GY+v,z,'rechiseled:copper_block_pillar')
        put1(x,GY+6,z,CIT); put1(x,GY+7,z,'waxed_lightning_rod[facing=up]'); label(x,GY+1,z,f,t1,t2,'#ffc76a',.26)
        R=random.Random(a*7+b); p=[(x,GY+7.6,z)]; q=(cx+(4.2 if a>0 else -4.2)*.72,GY+10.6,cz+(4.2 if b>0 else -4.2)*.72)
        for k in range(1,6): t=k/6; p.append((x+(q[0]-x)*t+R.uniform(-.8,.8),GY+7.6+3.0*t+R.uniform(-.7,.7),z+(q[2]-z)*t+R.uniform(-.8,.8)))
        p.append(q)
        for u,w in zip(p,p[1:]):
            n=max(1,int(max(abs(w[i]-u[i]) for i in range(3))*2))
            for k in range(n+1):
                X,Y,Z=(round(u[i]+(w[i]-u[i])*k/n) for i in range(3))
                if get(X,Y,Z)==0: D=max(range(3),key=lambda i:abs(w[i]-u[i])); put1(X,Y,Z,'end_rod[facing=%s]'%(('east','up','south')[D] if w[D]>u[D] else ('west','down','north')[D]))
BOLT=('....##.','...##..','..###..','.##....','.#####.','....##.','...##..','..##...','..#....')
def mural(z):
    """end wall: a bolt of light in a copper ring, rays of copper around it"""
    cx,cy=X0,GY+9; g=G(X0-8,GY+1,z,X0+8,GY+15,z); d=np.hypot(g.x-cx,g.y-cy); a=np.arctan2(g.y-cy,g.x-cx); on=g.v!=0
    ray=np.abs(((a/(math.pi/8)+.5)%1)-.5)<.17
    put(g,on&(d>5.4)&ray&(g.y>GY+5),CL); put(g,on&(d<=5.4),CP); put(g,on&(d<=5.4)&(d>4.4)&((g.x+g.y)%2==0),CG_); put(g,on&(d<=4.4),'black_concrete')
    for k,row in enumerate(BOLT):
        for i,ch in enumerate(row):
            if ch=='#': put1(cx+3-i,cy+4-k,z,CIT)
    for x in(X0-7,X0+7):
        for y in range(GY+2,GY+8):
            if get(x,y,z): put1(x,y,z,'rechiseled:copper_block_pillar')
def deck():
    """control deck at the end wall"""
    z1=Z0+26; fill(X0-5,GY+1,z1-2,X0+5,GY+1,z1,'factory_blocks:hex' if 'factory_blocks:hex' in B else 'gray_concrete')
    for x in range(X0-5,X0+6): put1(x,GY+1,z1-3,'waxed_cut_copper_stairs[facing=south,half=bottom]')
    z=z1-1
    for x in range(X0-5,X0+6): wire(GLF,(x,GY+1,z),cover='{id:"minecraft:gray_concrete"}')
    put1(X0,GY+2,z,'energizedpower:charging_station','{energy:200000L}'); put1(X0-3,GY+2,z,'energizedpower:weather_controller','{energy:200000L}'); put1(X0+3,GY+2,z,'energizedpower:time_controller','{energy:200000L}')
    tr(X0-5,GY+2,z,'north','charge_o_mat',100000); put1(X0+5,GY+2,z,'energizedpower:elite_charger[facing=north]','{energy:200000L}')
    for x,t1,t2 in((X0,'CHARGING STATION','charges everything you carry'),(X0-3,'WEATHER CONTROLLER',''),(X0+3,'TIME CONTROLLER',''),(X0-5,'CHARGE-O-MAT',''),(X0+5,'ELITE CHARGER','')): text(x+.5,GY+3.2,z+.4,'north',t1,'#ffc76a',.3); text(x+.5,GY+3.0,z+.4,'north',t2,'#ffffff',.2) if t2 else None
    mural(z1+1); text(X0+.5,GY+4.1,z1+.94,'north','VOLTAGE HALL','#ffb347',1.7); text(X0+.5,GY+3.75,z1+.94,'north','from the first coal engine to stored lightning','#ffffff',.5)
    wire(GLF,(X0-5,GY+1,z),(X0-6,GY+1,z)); wire(GLF,(X0-6,GY+1,z),(X0-8,GY+1,z),cover='{id:"minecraft:gray_concrete"}'); wire(GLF,(X0-8,GY+1,z),(X0-8,GY+3,z-1))
def build():
    a=line(); b=gallery(); coil(); deck()
    # floor marks and the coil's own line to the generator network
    for z in range(Z0+1,Z0+9): put1(X0-4,GY,z,HAZ); put1(X0+4,GY,z,HAZ)
    cx,cz=X0,Z0+14; wire(GLF,(cx+3,GY,cz),(X0+8,GY,cz),cover='{id:"minecraft:light_gray_concrete"}'); wire(GLF,(X0+8,GY,cz),(X0+8,GY+2,cz))
    # the storage line of the machines runs under the gate to the reactor's trunk
    VA.cable(a,(a[0],GY-1,CZ),(CX-1,GY-1,CZ)); return a,b
if __name__=='__main__':
    import time
    t=time.time(); d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    WIRES.clear(); VA.CABLES.clear(); print(build()); lay_wires(); VA.lay_cables(); connect((175,140,150,205,175,230)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE',len(VA.CABLES),'cables',len(WIRES),'wires'); np.savez_compressed('/dev/shm/volt.npz',v=kit.V,s=np.array(kit.S))
