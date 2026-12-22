"""The Great Works: the machine hall in the cliff below the citadel. Working production lines, energy core, loop belt,
machine bays, furnace wall, control room, hangar gate with terrace and crane, solar deck"""
import math, random, time
import json
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from rooms import *
from tech import *; from supply import *
import d_vault as VA
FY=134; X0,X1=38,82; Z0,Z1=3,54; GL=140; CX=60; CORE=30
ST='factory_blocks:sturdy'; WI='rechiseled:iron_block_reinforced'; TUN='techreborn:tungstensteel_storage_block'; POST='factory_blocks:scaffold'; HZ='factory_blocks:hazard'; PL_='factory_blocks:large_plating'; HEX='factory_blocks:hex'; STU='factory_blocks:large_plating'; CB='rechiseled:copper_block_small_bricks'; CP='rechiseled:copper_block_polished'; CPI='rechiseled:copper_block_pillar'
BULB='waxed_copper_bulb[lit=true,powered=false]'; BLUE='connectedglass:borderless_glass_light_blue'; GRATE='waxed_oxidized_copper_grate'; BL='factory_blocks:bcircuit'; ICE='factory_blocks:bwireframe'
WALL=Mix(('polished_deepslate',5),('deepslate_tiles',3),('chisel:tiles_medium/deepslate',2),noise=5,seed=51,jit=.5)
FLOOR=Mix((PL_,7),('factory_blocks:rust_plates',.5),(HEX,1.2),noise=4,seed=52,jit=.4)
def H(x): return 147.6+7.6*np.sqrt(np.clip(1-((x-CX)/24.)**2,0,1))
def shell():
    # rough shell first (keeps rock and water out), then the room
    fill(X0-3,FY-3,Z0-2,X1+3,FY-1,Z1+1,'deepslate_tiles')
    g=G(X0-3,FY,Z0-2,X1+3,157,Z1+1); h=H(np.clip(g.x,X0-1,X1+1)); room=(g.x>=X0)&(g.x<=X1)&(g.z>=Z0)&(g.z<=Z1)&(g.y>FY)&(g.y<=h)
    put(g,(g.y<=h+1.6)&~room,WALL); put(g,room,'air'); put(g,(g.x>=X0)&(g.x<=X1)&(g.z>=Z0)&(g.z<=Z1)&(g.y==FY),FLOOR)
    # ceiling skin between the ribs
    ce=(g.x>=X0)&(g.x<=X1)&(g.z>=Z0)&(g.z<=Z1)&(g.y>h)&(g.y<=h+1.01); put(g,ce,Mix(('factory_blocks:insulation',4),('factory_blocks:metalbox',1.2),('factory_blocks:srust',.6),noise=6,seed=53)); put(g,ce&((g.x-CX)%11==0),'factory_blocks:large_pipes')
    # floor lines: aisles with hazard edges, light lines from the core to the bays
    for x in(45,75): fill(x,FY,Z0,x,Z1,FY,'x') if False else None
    for z in range(Z0,Z1+1):
        for x in(43,77): put1(x,FY,z,HZ)
        for x in(52,68): put1(x,FY,z,'polished_deepslate')
        put1(CX,FY,z,'sea_lantern' if z%3==0 else 'factory_blocks:ice')
        for x in(CX-1,CX+1): put1(x,FY,z,ST)
    for x in range(X0,X1+1):
        if abs(x-CX)>1: put1(x,FY,CORE,('sea_lantern' if x%3==0 else 'factory_blocks:ice') if 43<x<77 else FLOOR.i[0])
    # ribs with lamps, wall pilasters
    for z in range(Z0+3,Z1+1,8):
        for x in range(X0,X1+1):
            y=int(H(x)); put1(x,y,z,ST); put1(x,y-1,z,'factory_blocks:scaffold' if abs(x-CX)<20 else ST)
            if (x-CX)%6==0 and abs(x-CX)<20: put1(x,y-2,z,BULB)
        for x,d in((X0,1),(X1,-1)): fill(x,FY+1,z,x,int(H(x)),z,CPI+'[axis=y]' if 'axis' in B[CPI]['p'] else CPI); put1(x,FY+1,z,ST); put1(x,GL,z,ST); put1(x,GL-1,z,ST)
    # long light bands in the ceiling
    for z in range(Z0,Z1+1):
        if (z-Z0-3)%8 in(3,4,5):
            for x in(CX-13,CX-5,CX+5,CX+13): put1(x,int(H(x))+1,z,'sea_lantern')
def galleries():
    """walkways at half height along both sides, the balcony in the north and a catwalk in the south"""
    def deck(x0,z0,x1,z1):
        for x in range(x0,x1+1):
            for z in range(z0,z1+1): put1(x,GL,z,GRATE if (x+z)%7 else 'waxed_exposed_copper_grate')
    deck(X0,Z0,X0+5,Z1); deck(X1-5,Z0,X1,Z1); deck(X0,Z0,X1,Z0+6); deck(X0,Z1-4,X1,Z1)
    fill(CX-3,GL,Z0,CX+3,GL,Z0+6,'chisel:mosaic/deepslate'); 
    for z in range(Z0,Z0+7):
        for x in(CX-3,CX+3): put1(x,GL,z,'rechiseled:gold_block_polished')
    def rim(x,z,dx,dz):
        put1(x,GL,z,ST); put1(x+dx,GL,z+dz,ST) if False else None
        put1(x,GL+1,z,'iron_bars')
    for z in range(Z0+7,Z1-4):
        gap=z in range(10,13)
        for x in(X0+5,X1-5):
            put1(x,GL,z,ST); put1(x,GL-1,z,HZ)
            if not gap: put1(x,GL+1,z,'iron_bars')
    for x in range(X0+5,X1-4):
        for z in(Z0+6,Z1-4):
            put1(x,GL,z,ST); put1(x,GL-1,z,HZ); put1(x,GL+1,z,'iron_bars')
    # posts below the edges
    for z in range(Z0+3,Z1,8):
        for x in(X0+5,X1-5): fill(x,FY+1,z,x,GL-2,z,POST); put1(x,FY+1,z,ST); put1(x,GL-3,z,BULB)
    for x in range(X0+11,X1-5,8):
        for z in(Z0+6,Z1-4): fill(x,FY+1,z,x,GL-2,z,POST); put1(x,FY+1,z,ST); put1(x,GL-3,z,BULB)
    # stairs down from the galleries into the hall
    for x0,s in((X0+6,1),(X1-6,-1)):
        for k in range(6):
            for w in range(3):
                x=x0+s*k; z=10+w; put1(x,GL-k,z,st('minecraft:polished_deepslate_stairs',facing='west' if s>0 else 'east',half='bottom'))
                put1(x,GL-k-1,z,ST if w!=1 else 'polished_deepslate'); [put1(x,yy,z,'air') for yy in range(GL-k+1,GL-k+5)]
            for z in(9,13):
                put1(x0+s*k,GL-k,z,HZ); put1(x0+s*k,GL-k+1,z,'iron_bars')
        for z in(9,13): put1(x0+s*-1,GL+1,z,'iron_bars')
def panels():
    """framed panels between the pilasters above the galleries: fans, circuits, tanks"""
    K=[('factory_blocks:fan_on','factory_blocks:gvent'),('factory_blocks:gcircuit','factory_blocks:metalbox'),('factory_blocks:engineer','factory_blocks:exhaust'),('factory_blocks:pgcircuit','factory_blocks:circuit'),('factory_blocks:cables','factory_blocks:piping'),('factory_blocks:ice','factory_blocks:bwireframe')]
    for i,z0 in enumerate(range(Z0+4,Z1-6,8)):
        for x,d in((X0-1,1),(X1+1,-1)):
            a,b=K[(i+(d<0)*3)%len(K)]
            for u in range(1,6):
                for v in range(5):
                    e=u in(1,5) or v in(0,4); y=GL+2+v; z=z0+u
                    put1(x,y,z,CB if e else b if (u==3 and v==2) else a)
                    if v==4 and u==3: put1(x,y,z,BULB)
            # big tanks and silos on the gallery floor
            if i%2==(d<0): 
                for k,t in enumerate(('fluid_tank_large','item_silo_large','fluid_tank_large')): put1(x+d,GL+1,z0+2+k,st('energizedpower:'+t,facing='east' if d>0 else 'west') if 'facing' in B['energizedpower:'+t]['p'] else 'energizedpower:'+t)
def control():
    """control room under the balcony: screens, desks, computer cubes"""
    for x in range(CX-13,CX+14):
        for y in range(FY+1,GL-1):
            l=abs(x-CX); s_=ST
            if y in(FY+2,FY+3,FY+4) and l%5 in(1,2,3,4): s_=['factory_blocks:gcircuit','factory_blocks:bwireframe','factory_blocks:pgcircuit'][(l//5+y)%3]
            if y==GL-2 and l%5==0: s_=BULB
            if y==FY+1: s_=HZ if x%2 else ST
            put1(x,y,Z0,s_)
    for x in(CX-11,CX-10,CX-6,CX-5,CX+5,CX+6,CX+10,CX+11): tr(x,FY+2,Z0,'south','computer_cube',None)
    for x in range(CX-12,CX+13):
        if abs(x-CX)>3 and abs(x-CX) not in(8,): put1(x,FY+1,Z0+3,'smooth_quartz_slab[type=top]' if x%4 else 'polished_deepslate'); 
        if abs(x-CX) in(5,10): put1(x,FY+2,Z0+3,'techreborn:computer_cube[facing=north]' if False else 'lectern[facing=south]'); put1(x,FY+1,Z0+4,F('cobblefurnies:dark_oak_chair','north') if 'cobblefurnies:dark_oak_chair' in B else 'air')
    text(CX+.5,GL-1.9,Z0+1.06,'south','CONTROL ROOM','#9fe8ff',1.1)
def corridor():
    """from the vault gate to the balcony"""
    z0=VA.CZ+VA.R+4
    for z in range(z0,Z0+1):
        for x in range(CX-4,CX+5):
            for y in range(GL-1,GL+9):
                l=abs(x-CX); top_=GL+7-(l>2); inn=l<=3 and GL<y<top_
                put1(x,y,z,'air' if inn else ('chisel:mosaic/purpur' if l<2 else 'rechiseled:gold_block_polished' if l==3 else 'polished_blackstone') if y==GL and l<=3 else WALL.i[(x*3+y*5+z*7)%3])
        if z%4==0:
            for l in(-3,3): put1(CX+l,GL+1,z,ST); fill(CX+l,GL+2,z,CX+l,GL+4,z,CPI if 'axis' not in B[CPI]['p'] else CPI+'[axis=y]'); put1(CX+l,GL+5,z,ST)
            put1(CX,GL+7,z,BULB); put1(CX-1,GL+6,z,ST); put1(CX+1,GL+6,z,ST)
    # portal frame on the balcony side
    for l in range(-5,6):
        for y in range(GL+1,GL+10):
            e=abs(l)==4 or (y==GL+8 and abs(l)<4); 
            if e: put1(CX+l,y,Z0,HZ if (l+y)%2 else ST)
    text(CX+.5,GL+8.6,Z0+1.1,'south','THE GREAT WORKS','#ffb45c',2.2)
LSU=[]
BIT=dict(down=1,up=2,north=4,south=8,west=16,east=32)
def lsu():
    """the storage blocks of the tower know their neighbours by bits; without them only three blocks would count"""
    for (x,y,z) in LSU:
        C=[(a,b,c) for a in range(x-2,x+3) for b in range(y-1,y+16) for c in range(z-2,z+3) if name(get(a,b,c))=='techreborn:lsu_storage']; S_=set(C); bits=lambda q:sum(v for d,v in BIT.items() if (q[0]+VEC[d][0],q[1]+VEC[d][1],q[2]+VEC[d][2]) in S_)
        for q in C: kit.BE[q]='{neighbors:%db}'%bits(q)
        kit.BE[(x,y,z)]='{PowerAcceptor:{energy:%dL},neighbors:%db}'%(200000000,bits((x,y,z))); print('storage tower',len(C),'blocks',flush=True)
def core():
    """lapotronic storage tower in a glass cylinder: takes the solar power from above, feeds every machine below"""
    o=circle(CX,CORE,5); d=np.hypot(o.X-CX,o.Z-CORE); o.fill(d<=5.3,FY,FY,ST); o.fill((d>4.2)&(d<=5.3),FY+1,FY+1,HZ); o.fill(d<=4.2,FY+1,FY+1,'factory_blocks:pwireframe'); o.fill((d>2)&(d<=3.3),FY+1,FY+1,'sea_lantern')
    o.fill((d>3.6)&(d<=4.6),FY+2,151,BLUE); o.fill((d>3.6)&(d<=4.6)&(((np.abs(o.X-CX)<=1)&(np.abs(o.Z-CORE)>3))|((np.abs(o.Z-CORE)<=1)&(np.abs(o.X-CX)>3))),FY+2,151,BLUE)
    for y in(GL-1,GL+5,151,152): o.fill((d>3.4)&(d<=5.3),y,y,TUN)
    for y in(GL,GL+6): o.fill((d>3.4)&(d<=5.3),y,y,'rechiseled:copper_block_gears')
    for k in range(8):
        a=(k+.5)*math.pi/4; x,z=round(CX+math.cos(a)*5),round(CORE+math.sin(a)*5); fill(x,FY+1,z,x,152,z,TUN if k%2 else CPI if 'axis' not in B[CPI]['p'] else CPI+'[axis=y]')
    fill(CX-1,FY+3,CORE-1,CX+1,149,CORE+1,'techreborn:lsu_storage')
    for y in range(FY+4,149,3): 
        for dx,dz in((1,1),(1,-1),(-1,1),(-1,-1)): put1(CX+dx,y,CORE+dz,'sea_lantern')
    tr(CX,FY+2,CORE,'down','lapotronic_su',60000000); [put1(CX+a,FY+2,CORE+b,'techreborn:lsu_storage' if not (a==0 and b==-1) else 'air') for a in(-1,0,1) for b in(-1,0,1) if a or b]
    for y in(FY+2,): put1(CX,y,CORE-1,'air')
    LSU.append((CX,FY+2,CORE))
    # output below the tower, input from above on the north side
    # output below the tower; the solar cable comes in from the side, two layers deeper
    wire('superconductor',(CX,FY+1,CORE),(CX,FY-1,CORE)); wire('superconductor',(CX+3,FY-3,64),(CX+3,FY-3,CORE+1),(CX+3,FY+2,CORE+1),(CX+3,FY+2,CORE),(CX+1,FY+2,CORE))
def loop():
    """closed conveyor loop around the core, held up by posts"""
    a0,a1,b0,b1=CX-9,CX+9,CORE-9,CORE+9; y=FY+5
    R_=['energizedpower:iron_gear','minecraft:diamond','techreborn:advanced_circuit','energizedpower:gold_plate','minecraft:emerald','techreborn:data_storage_chip','energizedpower:iron_plate','minecraft:amethyst_shard','techreborn:energy_flow_chip','minecraft:copper_ingot']
    L=belt([(a0,y,b0),(a1,y,b0),(a1,y,b1),(a0,y,b1)],items=[i for i in R_ if i in ITEMS],every=3,close=True)
    for x,_,z,dx,dz in L:
        put1(x,y-1,z,'factory_blocks:sturdy' if (x+z)%4 else HZ)
    for x,z in((a0,b0),(a1,b0),(a1,b1),(a0,b1),(CX,b0),(CX,b1),(a0,CORE),(a1,CORE)): fill(x,FY+1,z,x,y-2,z,POST); put1(x,FY+1,z,ST); put1(x,y-2,z,BULB)
ITEMS=set(json.load(open(kit.BASE+'/items.json')))
def label(x,y,z,f,t,c='#9fe8ff',s=.8): text(x+.5,y,z+.5,f,t,c,s)
def bay_west(z0,L,title,f='east',x=X0,wirex=X0-1):
    """machines in two rows against the wall: L = [(mod,block)]…; cable behind them"""
    n=(len(L)+1)//2
    for i,(m,b) in enumerate(L):
        z=z0+i%n; y=FY+2+2*(i//n); (tr if m=='tr' else ep)(x,y,z,f,b,1000 if m=='tr' else None)
    for z in range(z0-1,z0+n+1):
        for y in(FY+1,FY+3,FY+5): put1(x,y,z,STU if (z+y)%3 else 'factory_blocks:vent') if name(get(x,y,z))=='minecraft:air' else None
        for y in(FY+2,FY+4):
            if get(x,y,z)==0: put1(x,y,z,CB)
    for y in(FY+2,FY+4): wire('superconductor',(wirex,y,z0),(wirex,y,z0+n-1))
    wire('superconductor',(wirex,FY+2,z0),(wirex,FY+4,z0)); node_(wirex,FY+2,z0-1,'south')
    text(x+(1.06 if f=='east' else -.06),FY+5.25,z0+n/2,f,title,'#ffb45c',.9)
def bays():
    bay_west(15,[('tr','grinder'),('tr','electric_furnace'),('tr','compressor'),('tr','extractor'),('tr','alloy_smelter'),('tr','assembly_machine'),('tr','wire_mill'),('tr','recycler'),('tr','rolling_machine'),('tr','auto_crafting_table'),('tr','scrapboxinator'),('tr','solid_canning_machine')],'TECH REBORN: WORKSHOP')
    bay_west(24,[('tr','chemical_reactor'),('tr','industrial_electrolyzer'),('tr','industrial_centrifuge'),('tr','matter_fabricator'),('tr','charge_o_mat'),('tr','plasma_generator'),('tr','semi_fluid_generator'),('tr','gas_turbine')],'TECH REBORN: LABORATORY') if all('techreborn:'+q in B for q in('charge_o_mat','plasma_generator','semi_fluid_generator','gas_turbine')) else bay_west(24,[('tr','chemical_reactor'),('tr','industrial_electrolyzer'),('tr','industrial_centrifuge'),('tr','matter_fabricator'),('tr','charge_o_mat'),('tr','grinder')],'TECH REBORN: LABORATORY')
    E=[('ep',q) for q in('press_mold_maker','alloy_furnace','auto_crafter','crusher','pulverizer','sawmill','compressor','metal_press','auto_stonecutter','assembling_machine','induction_smelter','energizer') if 'energizedpower:'+q in B]
    bay_west(15,E,'ENERGIZED POWER: WORKSHOP','west',X1,X1+1)
    E=[('ep',q) for q in('advanced_auto_crafter','advanced_crusher','advanced_pulverizer','advanced_powered_furnace','charging_station','charger','crystal_growth_chamber','stone_solidifier') if 'energizedpower:'+q in B]
    bay_west(24,E,'ENERGIZED POWER: ADVANCED','west',X1,X1+1)
    # furnace wall: every tier of Iron Furnaces
    T=['copper','iron','silver','gold','diamond','emerald','crystal','obsidian','netherite','million']
    for i,t in enumerate(T):
        z=37+i%5; y=FY+2+2*(i//5); put1(X1,y,z,f'ironfurnaces:{t}_furnace[facing=west,jovial=0,lit=true,type=0]','{Items:[{Slot:1b,id:"minecraft:coal",count:64}]}')
    for z in range(36,43):
        for y in range(FY+1,FY+6):
            if get(X1,y,z)==0: put1(X1,y,z,CB if y%2==0 else STU)
    text(X1-.06,FY+5.25,39.5,'west','IRON FURNACES','#ffb45c',.9)
    # battery wall west
    for i,t in enumerate(['low_voltage_su','medium_voltage_su','high_voltage_su','adjustable_su']):
        for k in(0,1): tr(X0,FY+2+2*k,34+2*i,'east',t,(32000,240000,800000,60000000)[i])
    for i,t in enumerate(['battery_box','advanced_battery_box','elite_battery_box'] if False else ['battery_box','advanced_battery_box']): ep(X0,FY+2+2*i,42,'east',t,(60000,7000000)[i])
    for z in range(33,44):
        for y in range(FY+1,FY+6):
            if get(X0,y,z)==0: put1(X0,y,z,ICE if z%2 and y%2==0 else STU)
    text(X0+1.06,FY+5.25,38.5,'east','ENERGY STORAGE','#ffb45c',.9)
# ------------------------------------------------------------------ the working lines
def deck(x,z0,z1):
    fill(x-1,FY+1,z0,x+1,FY+1,z1,STU)
    for z in range(z0,z1+1):
        for q in(x-1,x+1): put1(q,FY+1,z,HZ if (z//2)%2 else ST)
    for q in(x-1,x+1):
        for z in(z0,z1): put1(q,FY+2,z,'lantern[hanging=false]')
def mach(x,z,f,b,t,energy=None,slots=(),extra=''):
    """a machine of the line with cable below, post and caption"""
    ep(x,FY+2,z,f,b,energy,slots,extra); s=1 if f=='east' else -1; bx=x-s
    put1(bx,FY+2,z,STU); put1(bx,FY+3,z,STU); put1(x,FY+3,z,'factory_blocks:vent'); put1(x,FY+4,z,BULB); text(x+.5+s*.56,FY+3.3,z+.5,f,t,'#ffd76a',.62)
    wire('superconductor',(x,FY+1,z),(x,FY-1,z))
def stoneworks():
    """cobblestone generator -> crusher -> crusher -> furnace -> glass drawer on the network; runs forever"""
    x=48; Y=FY+2; deck(x,17,45); z=47
    # generator tank: water source, hole, target cell, lava flow, lava source
    fill(x-6,FY+1,z-1,x+4,FY+5,z+1,STU); fill(x-6,FY+1,z-1,x+4,FY+1,z+1,HZ); gx=x-2
    for a in range(-3,4): put1(gx+a,Y,z,'air'); put1(gx+a,Y+1,z,'air'); 
    fill(gx-3,Y,z-1,gx+3,Y+1,z-1,'glass'); fill(gx-3,Y,z+1,gx+3,Y+1,z+1,'glass'); fill(gx-3,Y+2,z-1,gx+3,Y+2,z+1,ST); fill(gx-3,Y,z,gx-3,Y+1,z,ST); fill(gx+3,Y,z,gx+3,Y+1,z,ST)
    put1(gx-2,Y,z,'water[level=0]'); put1(gx-1,Y,z,'water[level=1]'); put1(gx-1,FY+1,z,'water[level=8]'); put1(gx,Y,z,'cobblestone'); put1(gx+1,Y,z,'lava[level=2]'); put1(gx+2,Y,z,'lava[level=0]')
    fill(gx-2,Y+1,z,gx+2,Y+1,z,'glass')
    tr(gx,Y,z-1,'south','block_breaker',1000,(),{1:{'north':'out'}},3); put1(gx,Y+1,z-1,BULB); wire('superconductor',(gx,Y-1,z-1),(gx,FY-1,z-1),(CX,FY-1,z-1))
    belt([(gx,Y,z-2),(x,Y,z-2),(x,Y,41)]); fill(gx-1,FY+1,z-2,x+1,FY+1,z-2,STU)
    mach(x,40,'east','crusher','CRUSHER: COBBLESTONE TO GRAVEL'); loader(x,Y,39,'north'); belt([(x,Y,38),(x,Y,35)])
    mach(x,34,'east','crusher','CRUSHER: GRAVEL TO SAND'); loader(x,Y,33,'north'); belt([(x,Y,32),(x,Y,29)])
    mach(x,28,'east','powered_furnace','FURNACE: SAND TO GLASS'); loader(x,Y,27,'north'); belt([(x,Y,26),(x,Y,21)])
    c=netdrawer(x,Y,20,'east','minecraft:glass',4200); put1(x,Y+1,20,ST); put1(x,Y+2,20,BULB); text(x+1.06,Y+1.3,20.5,'east','GLASS','#ffd76a',.62); VA.cable(c,(c[0],FY-2,20),(CX-1,FY-2,20))
    text(x+.5,FY+7,31.5,'east','STONE WORKS','#9fe8ff',1.6)
    for q in(40,34,28): wire('superconductor',(x,FY-1,q),(CX,FY-1,q))
def pdrawer(x,y,z,f,item,n,up):
    """product drawer without overflow, its network connection behind it; returns the cell of the connection"""
    dx,dz=D4[f]; shelf(x,y,z,f,[(item,n)],up,wood='spruce'); c=(x-dx,y,z-dz); port(*c,f); return c
def ironworks():
    """iron from the network -> plates -> gears; and bones -> bone meal for the farms"""
    x=72; Y=FY+2; deck(x,17,45)
    def feed(z,item,n,up='gold'):
        """supply drawer above a hopper that lays its items on the belt; the line stops when the product drawer at its end is full"""
        shelf(x,Y+2,z,'west',[(item,n)],up,wood='spruce'); hop(x,Y+1,z); port(x+1,Y+2,z,'west'); VA.cable((x+2,Y+2,z),(x+2,FY-2,z),(CX-1,FY-2,z)); VA.cable((x+2,FY-2,z),(CX-1,FY-2,z))
        put1(x-1,Y+1,z,GRATE); put1(x+1,Y+1,z,ST); put1(x,Y+3,z,ST); put1(x+1,Y+3,z,ST); put1(x+2,Y+3,z,ST)
    feed(18,'iron_ingot',24000); belt([(x,Y,18),(x,Y,21)])
    mach(x,22,'west','compressor','COMPRESSOR: IRON PLATES'); loader(x,Y,23,'south'); belt([(x,Y,24),(x,Y,27)])
    mach(x,28,'west','metal_press','METAL PRESS: GEARS',None,(),'inventory:{Items:[{Slot:1b,id:"energizedpower:gear_press_mold",count:1,components:{"minecraft:unbreakable":{}}}]}'); loader(x,Y,29,'south'); belt([(x,Y,30),(x,Y,31)])
    c=pdrawer(x,Y,32,'west','energizedpower:iron_gear',900,'copper'); put1(x,Y+1,32,ST); put1(x,Y+2,32,BULB); text(x-.06,Y+1.3,32.5,'west','IRON GEARS','#ffd76a',.62); VA.cable(c,(c[0],FY-2,32),(CX-1,FY-2,32))
    feed(36,'bone',9000); belt([(x,Y,36),(x,Y,39)])
    mach(x,40,'west','pulverizer','PULVERIZER: BONE MEAL'); loader(x,Y,41,'south'); belt([(x,Y,42),(x,Y,43)])
    c=pdrawer(x,Y,44,'west','minecraft:bone_meal',5200,'iron'); put1(x,Y+1,44,ST); put1(x,Y+2,44,BULB); text(x-.06,Y+1.3,44.5,'west','BONE MEAL','#ffd76a',.62); VA.cable(c,(c[0],FY-2,44),(CX-1,FY-2,44))
    text(x+.5,FY+7,26.5,'west','IRON WORKS','#9fe8ff',1.6)
    for q in(22,28,40): wire('superconductor',(x,FY-1,q),(CX,FY-1,q))
def node_(x,y,z,f): put1(x,y,z,f'techreborn:interdimensional_su[facing={f}]','{ownerUdid:"%s"}'%json.load(open(kit.BASE+'/private.json')).get('owner','00000000-0000-0000-0000-000000000000'))
def trunks():
    """power and storage lines below the floor"""
    wire('superconductor',(CX,FY-1,12),(CX,FY-1,Z1-2)); node_(CX,FY-1,Z1-1,'north'); VA.cable((CX,VA.VY-1,VA.CZ),(CX,VA.VY-1,Z0-1),(CX,FY-2,Z0-1),(CX-1,FY-2,Z0-1),(CX-1,FY-2,46))
def crane():
    """gantry crane under the ceiling with a machine on the hook"""
    z=43; y=149
    for x in range(X0+7,X1-6): put1(x,y,z,HZ if (x//2)%2 else ST); put1(x,y,z+2,HZ if (x//2)%2 else ST)
    for x in(X0+7,X1-7): fill(x,y,z-2,x,y,z+4,ST); put1(x,y+1,z,ST); put1(x,y+1,z+2,ST)
    fill(CX-3,y+1,z,CX-1,y+1,z+2,'factory_blocks:engineer'); fill(CX-2,144,z+1,CX-2,y,z+1,'iron_chain[axis=y]'); put1(CX-2,143,z+1,'factory_blocks:gears'); fill(CX-3,140,z,CX-1,142,z+2,'rechiseled:iron_block_plated'); put1(CX-2,141,z,'factory_blocks:fan_on'); put1(CX-2,141,z+2,'factory_blocks:fan_on')
def south():
    """gate and big window to the terrace, the cavern mouth, terrace with crane and tanks, solar deck"""
    # cavern mouth
    g=G(CX-24,FY,Z1+2,CX+24,156,Z1+30); u=np.abs(g.x-CX); lim=155.5-((u/22.)**2)*9-np.clip(g.z-(Z1+4),0,40)*.06; n=noise3(g.x*1.,g.y*1.,g.z*1.,7,5); put(g,(u<=20+1.6*n)&(g.y>FY)&(g.y<=lim+1.2*n)&(g.v!=0),'air')
    f=Foot(CX-22,Z1+1,CX+22,Z1+22,lambda X,Z:(np.abs(X-CX)/21.)**2.4+(np.clip(Z-Z1-2,0,99)/16.)**2.4<=1); f.fill(f.m,FY,FY,Mix((PL_,6),(HEX,1.5),('factory_blocks:rust_plates',.7),noise=5,seed=61)); f.fill(f.m,FY-1,FY-1,'deepslate_tiles'); e=f.edge(f.m); f.fill(e,FY,FY,WI); f.fill(e&(f.Z>Z1+2),FY+1,FY+1,'iron_bars'); e2=f.edge(f.m,2)&~e; f.fill(e2,FY,FY,HZ); f.fill(f.m,FY-2,FY-2,ST,only_air=True); f.fill(f.m&((f.X-CX)%6==0),FY-3,FY-3,ST,only_air=True)
    for k in(-15,-8,0,8,15):
        z=Z1+4+int(12*(1-(abs(k)/21)**2.4)**(1/2.4)); 
        for i in range(12): put1(CX+k,FY-3-i,max(Z1-2,z-i),WI if i%3 else HZ) if get(CX+k,FY-3-i,max(Z1-2,z-i))==0 else None
    # facade
    g=G(X0-3,FY,Z1+1,X1+3,157,Z1+2); h=H(np.clip(g.x,X0-1,X1+1)); u=np.abs(g.x-CX); front=g.z==Z1+1
    put(g,front&(g.y<=h+2),WALL); win=(u<=19)&(g.y>=GL+3)&(g.y<=h-1.2-(u/19)**2*1.4); put(g,front&win,'connectedglass:borderless_glass_light_blue'); mul=win&((g.x-CX)%5==0); put(g,front&mul,WI); put(g,front&win&(g.y==GL+8),WI)
    fr=(u<=20)&(g.y>=GL+2)&(g.y<=h-.2-(u/19)**2*1.4)&~win; put(g,front&fr,'rechiseled:copper_block_small_bricks'); put(g,(g.z==Z1+2)&fr&(g.y<=h+1),CP)
    gate=(u<=6)&(g.y>FY)&(g.y<=FY+5); put(g,front&gate,'air'); put(g,(g.z==Z1+2)&gate,'air'); gf=(u<=8)&(g.y>FY)&(g.y<=FY+7)&~gate; put(g,front&gf,HZ); put(g,(g.z==Z1+2)&gf&((u>=7)|(g.y>=FY+6)),WI)
    for x in(CX-7,CX+7): put1(x,FY+4,Z1+3,'lantern[hanging=false]') if False else put1(x,FY+5,Z1+2,BULB)
    text(CX+.5,FY+6.2,Z1+3.08,'south','THE GREAT WORKS','#ffb45c',2.0)
    # chimneys left and right of the gate
    for x in(CX-17,CX+17):
        for y in range(FY+1,FY+20):
            r=2 if y<FY+5 else 1
            for a in range(-r,r+1):
                for b in range(-r,r+1):
                    if abs(a)+abs(b)<=r+(r>1): put1(x+a,y,Z1+4+b,CB if y%5 else WI) if y<150 else None
    # crates and tanks on the terrace, small jib crane
    R_=random.Random(8)
    for x0,z0 in((CX-14,Z1+8),(CX-11,Z1+11),(CX+11,Z1+9),(CX+14,Z1+6)):
        for a in range(3):
            for b in range(2):
                for y in range(1,2+R_.randrange(3)): put1(x0+a,FY+y,z0+b,R_.choice(['barrel[facing=up,open=false]','chisel:crate_dark/oak_planks' if 'chisel:crate_dark/oak_planks' in B else 'barrel[facing=up,open=false]','factory_blocks:metalbox','rechiseled:iron_block_plated']))
    x,z=CX+7,Z1+13; fill(x,FY+1,z,x,FY+10,z,'factory_blocks:scaffold'); fill(x-1,FY+10,z,x-1,FY+10,z,WI); 
    for k in range(-3,8): put1(x,FY+11,z+k,HZ if k%2 else WI)
    fill(x,FY+6,z+6,x,FY+10,z+6,'iron_chain[axis=y]'); put1(x,FY+5,z+6,'factory_blocks:metalbox'); put1(x,FY+11,z-3,'iron_block'); put1(x,FY+12,z,BULB)
def solar():
    """solar deck in the open sky beside the terrace; its cable runs below the terrace into the core"""
    P=[]; y0=FY+1
    for i in range(3):
        for j in range(4):
            cx,cz,y=CX+13+i*5,Z1+20+j*5-i*2,y0+i
            for a in range(-2,3):
                for b in range(-2,3):
                    e=abs(a)==2 or abs(b)==2
                    # two rows of panels with the collecting line between them, hidden under copper plates
                    if a==0: put1(cx,y,cz+b,'waxed_cut_copper'); wire('superconductor',(cx,y,cz+b),cover='{id:"minecraft:waxed_cut_copper"}')
                    elif e: put1(cx+a,y,cz+b,('sea_lantern' if (a+b)%4==0 else HZ) if (abs(a),abs(b))==(2,2) else TUN)
                    else: tr(cx+a,y,cz+b,'south','quantum_solar_panel',20000); P.append((cx+a,y,cz+b))
                    if get(cx+a,y-1,cz+b)==0: put1(cx+a,y-1,cz+b,ST)
                    if get(cx+a,y-2,cz+b)==0: put1(cx+a,y-2,cz+b,'factory_blocks:hex')
            for q in range(1,9): put1(cx,y-2-q,cz,POST) if (i+j)%2==0 else None
            put1(cx,y-2-(9 if (i+j)%2==0 else 1),cz,BULB)
        # each row fills the shared storage through units below the plates (one takes 8,192 E per tick, a row gives 12,288)
        for q in((20,35) if i else (35,)): node_(CX+13+i*5,y0+i-1,Z1+q-i*2,'down')
    # gangway and the main cable to the core
    x=CX+13; fill(x-1,FY,Z1+15,x+1,FY,Z1+18,GRATE); wire('superconductor',(x,FY,Z1+20),(x,FY-3,Z1+20),(x,FY-3,64),(CX+3,FY-3,64))   # the first row also feeds the tower of the hall
    put1(x-1,FY-3,Z1+20,'techreborn:interdimensional_su[facing=west]','{ownerUdid:"%s"}'%json.load(open(kit.BASE+'/private.json')).get('owner','00000000-0000-0000-0000-000000000000'))   # the solar deck helps to fill the shared storage
    return P
def build():
    WIRES.clear(); shell(); corridor(); galleries(); south(); SUN=solar(); core(); loop(); stoneworks(); ironworks(); bays(); panels(); control(); trunks(); crane()
    lay_wires(); VA.lay_cables(); lsu()
if __name__=='__main__':
    import sys
    t=time.time(); d=np.load(kit.BASE+'/full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]; print('loaded',round(time.time()-t,1))
    build(); print('panels',len(SUN_:=[q for q in np.argwhere(kit.V==sid('techreborn:quantum_solar_panel[active=false,facing=south]'))]),'shaded',sum(1 for y,z,x in SUN_ if (kit.V[y+1:,z,x]!=0).any() and 50<z-248<100)); connect((30,125,-12,100,165,100)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(WIRES),'wires',len(VA.CABLES),'cables',len(kit.BE),'BE',len(kit.ENT),'entities')
    np.savez_compressed('/dev/shm/works.npz',v=kit.V,s=np.array(kit.S)); print(round(time.time()-t,1))
