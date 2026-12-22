"""Tech isle, outdoor plants: nuclear power plant, substation, Pipe Works (fluids, belts, battery carts), power garden.
Shows the machines that no hall has: reactor, transformers, pipes, tanks, sorters, chargers, small generators"""
import math, random
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from rooms import *; from tech import *; from farms import *; from supply import *
from d_harvest import node, ok, _I
import d_tech as T, d_rft as RF
from d_lab import box, label, GLF, HAZ, CY, DARK, FR, AD
GY=T.GY; TB='techreborn:'; EP_='energizedpower:'; WH='white_concrete'; GREY='light_gray_concrete'; RG=TB+'reinforced_glass'; CONC=Mix(('light_gray_concrete',4),('smooth_stone',2),('polished_andesite',1),noise=4,seed=31)
YEL='#ffe14d'; SKY='#8ff0e4'; RET=[]
def lines(x,y,z,f,L,s=.42):
    """several captions below each other; x/y/z = point on the face"""
    for k,(t,c,q) in enumerate(L): text(x,y-sum(.28*L[i][2] for i in range(k)),z,f,t,c,q)
def clear(x0,z0,x1,z1):
    """removes the trees that stand in the area (whole trees only) and the plants on the ground"""
    WOOD=('birch_wood','birch_log'); LEAF=('birch_leaves','azalea_leaves'); m=14; X0,X1,Z0,Z1=x0-m,x1+m,z0-m,z1+m; W={}; L=[]
    for x in range(X0,min(X1,271)+1):
        for z in range(Z0,min(Z1,247)+1):
            for y in range(GY+1,GY+26):
                i=get(x,y,z)
                if not i: continue
                n=name(i).split(':')[1]
                if n in WOOD: W[(x,y,z)]=0
                elif n in LEAF: L.append((x,y,z))
    comp=0; inside=set()
    for q in list(W):
        if W[q]: continue
        comp+=1; W[q]=comp; S=[q]
        while S:
            a,b,c=S.pop();
            if b<=GY+2 and x0-1<=a<=x1+1 and z0-1<=c<=z1+1: inside.add(comp)
            for d in range(-1,2):
                for e in range(-1,2):
                    for f in range(-1,2):
                        r=(a+d,b+e,c+f)
                        if W.get(r)==0: W[r]=comp; S.append(r)
    if W:
        P=np.array(list(W)); C=np.array([W[tuple(p)] for p in P])
        for q in L:
            d=((P-np.array(q))**2).sum(1); k=int(d.argmin())
            if C[k] in inside and d[k]<=49: put1(*q,'air')
        for q,c in W.items():
            if c in inside: put1(*q,'air')
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            for y in range(GY+1,GY+5):
                i=get(x,y,z)
                if i and (name(i).split(':')[1] in LEAF or not B[name(i)]['solid']): put1(x,y,z,'air')
    return len(inside)
def walk(P,w=1.6,pal=CONC):
    """a plain path on the flat ground"""
    for (a,b),(c,d) in zip(P,P[1:]):
        n=int(max(abs(c-a),abs(d-b))*3)+1
        for k in range(n+1):
            x,z=a+(c-a)*k/n,b+(d-b)*k/n
            for u in range(int(x-w-1),int(x+w+2)):
                for v in range(int(z-w-1),int(z+w+2)):
                    if math.hypot(u-x,v-z)>w: continue
                    i=get(u,GY,v)
                    if i and name(i).split(':')[1] in('grass_block','coarse_dirt','moss_block','dirt'): fill(u,GY,v,u,GY,v,pal)
                    j=get(u,GY+1,v)
                    if j and not B[name(j)]['solid'] and name(get(u,GY,v) or 1).split(':')[1] in('light_gray_concrete','smooth_stone','polished_andesite'): put1(u,GY+1,v,'air')
def slab(x0,z0,x1,z1,pal,edge=None,deep=2):
    fill(x0,GY-deep,z0,x1,GY,z1,DARK); fill(x0,GY,z0,x1,GY,z1,pal)
    if edge:
        for x in range(x0,x1+1): put1(x,GY,z0,edge); put1(x,GY,z1,edge)
        for z in range(z0,z1+1): put1(x0,GY,z,edge); put1(x1,GY,z,edge)
def gate(x,z,f,t,sub,col):
    """two posts and a beam with the name of the place; x/z = middle, f = side that the name looks to"""
    dx,dz=D4[f]; ax=dx==0
    for k in(-2,2):
        for v in range(1,5): put1(x+(k if ax else 0),GY+v,z+(0 if ax else k),HAZ if v==1 else DARK if v<4 else CY)
    for k in range(-2,3): put1(x+(k if ax else 0),GY+5,z+(0 if ax else k),DARK)
    text(x+.5+dx*.56,GY+5.38,z+.5+dz*.56,f,t,col,.95); text(x+.5+dx*.56,GY+5.12,z+.5+dz*.56,f,sub,'#ffffff',.45)
# ------------------------------------------------------------------ fluid pipes
FLUIDS=('fluid_tank','stone_liquefier','stone_solidifier','thermal_generator','fluid_freezer','fluid_transposer','fluid_filler','fluid_drainer','filtration_plant','xp_storage',':drain','fluid_pump','plant_growth')
def pipes(kind,cells,take={}):
    """fluid pipes in the cells; take = {cell: side it draws from}. A side beside any other fluid block always feeds it"""
    S=set(cells); b=EP_+kind+'fluid_pipe'
    for q in cells:
        p={}
        for d,(a,b_,c) in VEC.items():
            r=(q[0]+a,q[1]+b_,q[2]+c); i=get(*r); fl=bool(i) and name(i).startswith(EP_) and any(k in name(i) for k in FLUIDS)
            p[d]='extract' if take.get(q)==d else 'connected' if r in S or fl else 'not_connected'
        put1(*q,st(b,waterlogged='false',**p))
def tank(x,y,z,f,size='large',fluid=None,mb=0): put1(x,y,z,f'{EP_}fluid_tank_{size}[facing={f}]','{fluid:{Fluid:{id:"minecraft:%s",amount:%dL}}}'%(fluid,mb) if fluid else None)
# ------------------------------------------------------------------ nuclear plant
RODS=('chcOODOc','rD.DOcDO','cO1ODOOD','OOcOODrc','D1DOOcOD','OcOcDOOc')   # 260 E per tick, never warms up (searched with the machine's own rules)
def plant():
    X,Z=209,130; c=circle(X,Z,8.4); c.fill(c.m,GY-4,GY-1,DARK); c.fill(c.m,GY,GY,CONC); c.fill(c.edge(),GY,GY,HAZ); T.gdome(X,GY,Z,7,12,glass='connectedglass:clear_glass_light_gray' if 'connectedglass:clear_glass_light_gray' in B else 'light_gray_stained_glass',rib=WH,ring=3,base=7,sq=.95)
    g=G(X-8,GY+1,Z-8,X+8,GY+7,Z+8); d=np.hypot(g.x-X,g.z-Z); sh=(d<=7.35)&(d>6.25)&(g.y>0); a=np.arctan2(g.z-Z,g.x-X); per=math.pi/6; mid_=np.abs(((a/per)%1)-.5)*per*d
    put(g,sh,WH); put(g,sh&(g.y==GY+1),DARK); put(g,sh&(g.y==GY+6),'red_concrete'); put(g,sh&(g.y==GY+7),WH); put(g,sh&(g.y>=GY+3)&(g.y<=GY+4)&(mid_<.95),'connectedglass:clear_glass_light_blue')
    c=circle(X,Z,6); c.fill(c.m,GY,GY,GREY); fill(X-3,GY,Z-3,X+3,GY,Z+3,HAZ); fill(X-2,GY,Z-2,X+2,GY,Z+2,DARK)
    # door to the south
    for q in(6,7,8):
        for u in range(-2,3):
            for v in range(1,5): put1(X+u,GY+v,Z+q,'air' if abs(u)<2 and v<4 else (HAZ if q<8 else 'air' if 0 else HAZ))
    for v in range(1,4): put1(X-1,GY+v,Z+8,'air'),put1(X,GY+v,Z+8,'air'),put1(X+1,GY+v,Z+8,'air')
    text(X+.5,GY+5.35,Z+9.06,'south','NUCLEAR POWER PLANT',YEL,1.0); text(X+.5,GY+5.08,Z+9.06,'south','starts when somebody walks in','#ffffff',.55)
    fill(X-3,GY+5,Z+8,X+3,GY+5,Z+8,DARK)
    # the pool: glowing water around the reactor and its five chambers
    y=GY+3; fill(X-2,GY+1,Z-2,X+2,GY+6,Z+2,FR); fill(X-1,GY+1,Z-1,X+1,GY+1,Z+1,CY); fill(X-1,GY+2,Z-1,X+1,GY+5,Z+1,'water[level=0]'); fill(X-1,GY+6,Z-1,X+1,GY+6,Z+1,'air')
    for v in range(GY+2,GY+6):
        for u in(-1,0,1):
            for (p,q) in((X+u,Z-2),(X+u,Z+2),(X-2,Z+u),(X+2,Z+u)): put1(p,v,q,'connectedglass:clear_glass_light_blue')
    detector(X,y-1,Z,12,'down')
    slots=[(r*9+k,TB+{'1':'uranium_fuel_rod','D':'dual_uranium_fuel_rod','Q':'quad_uranium_fuel_rod','h':'heat_vent','A':'advanced_heat_vent','r':'reactor_heat_vent','O':'overclocked_heat_vent','c':'component_heat_vent'}[s],1) for r,L in enumerate(RODS) for k,s in enumerate(L) if s!='.']
    assert all(i in _I for _,i,_ in slots),[i for _,i,_ in slots if i not in _I]; tr(X,y,Z,'south','nuclear_reactor',None,slots)
    for (p,v,q) in((X-1,y,Z),(X+1,y,Z),(X,y,Z-1),(X,y,Z+1),(X,y+1,Z)): put1(p,v,q,TB+'reactor_chamber')
    put1(X,y,Z+2,'air'); su(X,y,Z-2,'north')     # way in for the hand; the shared storage takes the power at the back
    text(X+.5,GY+6.42,Z+3.06,'south','NUCLEAR REACTOR',YEL,.75); text(X+.5,GY+6.14,Z+3.06,'south','260 E per tick, cooled by vents alone. Click the chamber in the gap to look inside','#ffffff',.34)
    for a_,b_ in((-1,-1),(1,-1),(-1,1),(1,1)):       # control rods on chains
        put1(X+a_,GY+7,Z+b_,'end_rod[facing=down]'); put1(X+a_,GY+8,Z+b_,HAZ)
        for v in range(GY+9,GY+12): put1(X+a_,v,Z+b_,'iron_chain[axis=y,waterlogged=false]')
    # control desk with the alarm, spare parts
    for k in range(-2,4): put1(X-5,GY+1,Z+k,FR)
    for k in(-2,0,2): put1(X-5,GY+2,Z+k,st(TB+'computer_cube',facing='east') if 'facing' in B[TB+'computer_cube']['p'] else TB+'computer_cube')
    for k in(-1,1): put1(X-5,GY+2,Z+k,'redstone_lamp[lit=true]' if 0 else 'factory_blocks:bcircuit')
    put1(X-5,GY+2,Z+3,DARK); put1(X-5,GY+3,Z+3,TB+'alarm[active=false,facing=up]'); lever(X-5,GY+2,Z+3,'east'); text(X-4+.06,GY+2.92,Z+3.5,'east','ALARM TEST','#ff8f7a',.34)
    box(X+5,GY+1,Z-1,'west',[(TB+'uranium_fuel_rod',160),(TB+'dual_uranium_fuel_rod',120),(TB+'quad_uranium_fuel_rod',60),(TB+'empty_fuel_rod',300)]); box(X+5,GY+2,Z-1,'west',[(TB+'overclocked_heat_vent',90),(TB+'component_heat_vent',90),(TB+'reactor_heat_vent',60),(TB+'advanced_heat_vent',60)])
    box(X+5,GY+1,Z,'west',[(TB+'uranium_fuel_pellet',640),(TB+'uranium_235_dust',420),(TB+'uranium_238_dust',900),(TB+'uranium_hexafluoride_cell',200)]); box(X+5,GY+2,Z,'west',[(TB+'neutron_reflector',40),(TB+'iridium_neutron_reflector',12),(TB+'reactor_plating',60),(TB+'component_heat_exchanger',30)])
    for v in(1,2): put1(X+5,GY+v,Z+1,FR); put1(X+5,GY+v,Z-2,FR)
    for k in range(-2,2): put1(X+5,GY+3,Z+k,DARK)
    text(X+5-.06,GY+3.3,Z+.5,'west','FUEL AND VENTS',YEL,.5)
    # chimney
    x,z=218,126
    for v in range(1,25):
        for (a_,b_) in((-1,0),(1,0),(0,-1),(0,1),(0,0)): put1(x+a_,GY+v,z+b_,'red_concrete' if v>=21 or 14<=v<=16 else WH) if not (v>=23 and (a_,b_)==(0,0)) else None
    for (a_,b_) in((-1,-1),(1,-1),(-1,1),(1,1)): put1(x+a_,GY+1,z+b_,DARK); put1(x+a_,GY+2,z+b_,DARK)
    fill(x-1,GY,z-1,x+1,GY,z+1,DARK); put1(x,GY+22,z,'campfire[lit=true,signal_fire=false,waterlogged=false,facing=north]')
    # coolant line to the cooling tower, high enough to walk below
    for k in range(-8,9):
        for q in(0,1): put1(202-abs(0),GY+5,Z-3,'air') if 0 else None
    walk([(X,Z+9),(X-2,Z+13),(203,146)],1.7)
# ------------------------------------------------------------------ substation
def substation():
    x0,x1,z0,z1=212,238,138,148; slab(x0,z0,x1,z1,Mix(('gravel',4),('andesite',2),('light_gray_concrete_powder',.6),noise=3,seed=12),'smooth_stone')
    fill(x0+3,GY,142,x1-3,GY,144,CONC)
    for x in range(x0,x1+1):
        for z in(z0,z1):
            for v in(1,2): put1(x,GY+v,z,DARK if (x-x0)%6==2 else 'iron_bars[waterlogged=false]')
            if (x-x0)%6==2: put1(x,GY+3,z,CY)
    for z in range(z0+1,z1):
        for x in(x0,x1):
            if x==x0 and 142<=z<=144: continue
            for v in(1,2): put1(x,GY+v,z,DARK if z in(z0+3,z1-3) else 'iron_bars[waterlogged=false]')
    for z in(141,145): put1(x0,GY+3,z,CY)
    text(x0-.06,GY+3.35,143.5,'west','SUBSTATION',YEL,.9); text(x0-.06,GY+3.1,143.5,'west','danger, high voltage','#ff8f7a',.45)
    y=GY+2
    def row(z,f,su_x,L,lamps,ttl):
        """machines on plinths, cables between them, everything visible"""
        for x in range(su_x,235): put1(x,GY+1,z,DARK if x%2 else 'smooth_stone')
        su(su_x,y,z,'east'); label(su_x,GY+1,z,f,'SHARED STORAGE','8,192 E per tick',SKY,.24)
        for x,b,t,s in L: put1(x,y,z,st(b,facing='west')); label(x,GY+1,z,f,t,s,YEL,.24); put1(x,y+1,z,'end_rod[facing=up]')
        text(224.5,GY+4.25,z+.5,f,ttl,YEL,.7)
    row(141,'south',215,[(218,TB+'ev_transformer','EV TRANSFORMER','8,192 to 2,048'),(222,TB+'hv_transformer','HV TRANSFORMER','2,048 to 512'),(226,TB+'mv_transformer','MV TRANSFORMER','512 to 128'),(230,TB+'lv_transformer','LV TRANSFORMER','128 to 32')],None,'TECH REBORN: STEP BY STEP DOWN TO THE LAMP')
    for k,a,b in((GLF,216,217),('hv',219,221),('gold',223,225),('copper',227,229),('tin',231,234)): wire(k,(a,y,141),(b,y,141))
    for x in(232,234): put1(x,y+1,141,TB+'lamp_incandescent[active=true,facing=up]')
    for x in(231,233): put1(x,y,142,TB+'lamp_incandescent[active=true,facing=south]')
    put1(235,y,141,TB+'lamp_incandescent[active=true,facing=east]'); put1(235,GY+1,141,DARK)
    row(145,'north',215,[(218,EP_+'uhv_transformer_1_to_n','UHV TRANSFORMER',''),(221,EP_+'ehv_transformer_1_to_n','EHV TRANSFORMER',''),(224,EP_+'hv_transformer_1_to_n','HV TRANSFORMER',''),(227,EP_+'transformer_1_to_n','MV TRANSFORMER',''),(230,EP_+'lv_transformer_1_to_n','LV TRANSFORMER','')],None,'ENERGIZED POWER: ONE IN, FIVE OUT')
    for k,a,b in(('energized_crystal_matrix',216,217),('energized_gold',219,220),('energized_copper',222,223),('gold',225,226),('copper',228,229),('tin',231,234)): epwire(k,(a,y,145),(b,y,145))
    for x in(231,232,233,234): put1(x,y+1,145,EP_+'powered_lamp[level=15]')
    put1(235,y,145,EP_+'powered_lamp[level=15]'); put1(235,GY+1,145,DARK)
    # gantries, insulators, overhead lines to the pylon
    H=GY+12
    for x in(216,233):
        for z in(139,147):
            for v in range(1,13): put1(x,GY+v,z,'factory_blocks:scaffold' if v<12 else DARK)
        for z in range(140,147): put1(x,H,z,'factory_blocks:scaffold')
    x,z=236,143
    for v in range(1,21):
        w=1 if v<15 else 0
        for a in((-1,1) if w else (0,)):
            for b in((-1,1) if w else (0,)): put1(x+a,GY+v,z+b,'iron_bars[waterlogged=false]' if v>1 else DARK)
        if w and v%4==0:
            for a in(-1,0,1):
                for b in(-1,0,1): put1(x+a,GY+v,z+b,'iron_bars[waterlogged=false]')
    for v,r in((12,3),(17,2)):
        for b in range(-r,r+1): put1(x,GY+v,z+b,DARK if abs(b)==r else 'iron_block' if b==0 else 'iron_bars[waterlogged=false]')
    put1(x,GY+21,z,'redstone_block' if 0 else 'red_stained_glass'); put1(x,GY+22,z,'end_rod[facing=up]')
    for z_ in(141,143,145):
        for x_ in(216,233,236): put1(x_,H-1,z_,'end_rod[facing=down]')
        for x_ in range(216,237): put1(x_,H-2,z_,'iron_chain[axis=x,waterlogged=false]')
    walk([(211,143),(204,145)],1.7)
# ------------------------------------------------------------------ Pipe Works
def pipeworks():
    x0,x1,z0,z1=217,247,170,185; slab(x0,z0,x1,z1,CONC,HAZ); y=GY+3; z=173; f='south'
    def stand(x,z_,h=2):
        for v in range(1,h+1): put1(x,GY+v,z_,FR if v>1 else DARK)
    gate(217,174,'west','PIPE WORKS','fluids, belts, batteries','#7ad7ff'); walk([(211,172),(216,174)],1.7)
    # 1 lava: netherrack is molten, piped into a tank and burnt
    for x in(218,219,220,221,222,223,224): stand(x,z)
    su(218,y,z,'east'); ep(219,y,z,f,'stone_liquefier',4000); hop(219,y+1,z); shelf(219,y+2,z,f,[('netherrack',28000)],'diamond'); tank(221,y,z,f,'large','lava',64000)
    ep(223,y,z,f,'thermal_generator'); su(224,y,z,'east'); pipes('golden_',[(220,y,z),(220,y+1,z),(221,y+1,z),(222,y+1,z),(222,y,z)],{(220,y,z):'west'})     # over the tank: it stays full, the generator burns what is left
    label(219,y-1,z,f,'STONE LIQUEFIER','netherrack = lava','#ff9f5a',.32); label(221,y-1,z,f,'FLUID TANK','128 buckets',SKY,.32); label(223,y-1,z,f,'THERMAL GENERATOR','50,000 E per bucket','#ff9f5a',.32); label(224,y-1,z,f,'','')
    # 2 water tower: the drain takes the source block above it, the basin fills itself again
    cx=229; yb=GY+7; fill(cx-2,yb-1,z-2,cx+2,yb-1,z+2,FR); fill(cx-2,yb,z-2,cx+2,yb+1,z+2,'connectedglass:clear_glass_light_blue'); fill(cx-1,yb,z-1,cx+1,yb,z+1,'water[level=0]'); fill(cx-1,yb+1,z-1,cx+1,yb+1,z+1,'air')
    for a in(-2,2):
        for b in(-2,2):
            for v in range(1,yb+3-GY): put1(cx+a,GY+v,z+b,WH if v<yb-GY-1 else FR)
    put1(cx,yb-1,z,EP_+'drain'); text(cx+.5,yb-.62,z+3.06,f,'WATER TOWER','#7ad7ff',.8); text(cx+.5,yb-.86,z+3.06,f,'a drain below an endless spring','#ffffff',.36)
    down=[(cx,v,z) for v in range(yb-2,y-1,-1)]+[(q,y,z) for q in range(cx+1,232)]
    # 3 water row: tank, then a line behind the machines
    X=[232,234,236,238,240]
    for x in range(232,242): stand(x,z,2)
    tank(232,y,z,f,'large','water',64000); ep(234,y,z,f,'fluid_freezer',4000); ep(236,y,z,f,'fluid_transposer',4000,(),'mode:1'); ep(238,y,z,f,'fluid_filler',4000,((0,'minecraft:bucket',1),)); ep(240,y,z,f,'filtration_plant',4000,((0,EP_+'charcoal_filter',1),(1,EP_+'charcoal_filter',1)))
    for x,out,n in((234,'ice',2000),(236,'white_concrete',3800)): hop(x,y-1,z); shelf(x,y-2,z,f,[(out,n)],'iron' if n<3000 else 'gold')
    hop(236,y+1,z); shelf(236,y+2,z,f,[('white_concrete_powder',20000)],'diamond')
    pipes('steel_',down,{(cx,yb-2,z):'up'}); back=[(q,y,z-1) for q in range(232,241)]; pipes('copper_',back,{(232,y,z-1):'south'})
    for x in(235,239): su(x,y-1,z,'up'); wire(GLF,(x,y,z))
    for x in(233,237,241): put1(x,y,z,'factory_blocks:circuit' if x!=241 else FR)
    for x,t,s in((232,'FLUID TANK','128 buckets'),(234,'FLUID FREEZER','water = ice'),(236,'FLUID TRANSPOSER','powder = concrete'),(238,'FLUID FILLER','fills buckets'),(240,'FILTRATION PLANT','cleans dirty water')): label(x,y+1 if x not in(236,) else y+1,z,f,t,s,'#7ad7ff',.32)
    # pumps as show pieces
    for k,(s_,t) in enumerate(((EP_+'fluid_pump[facing=west,powered=false,working=false]','FLUID PUMP'),(EP_+'advanced_fluid_pump[facing=west,powered=false,working=false]','ADVANCED PUMP'),(TB+'pump[active=false,facing=west]','TECH REBORN PUMP'))): stand(246,174+k,1); exhibit(246,GY+2,174+k,s_); label(246,GY+1,174+k,'west',t,'show piece','#7ad7ff',.24)
    belts(); carts(); experience()
    # flight for the outdoor plants, which lie outside the range of the big controller
    node(237,GY,183,'up'); RF.environment(237,GY+1,183,('flight','featherfalling','peaceful'),56,128,238); text(237.5,GY+2.32,183.5,'south','ENVIRONMENTAL CONTROLLER','#7fe8ff',.34); text(237.5,GY+2.16,183.5,'south','flight over the outdoor plants','#ffffff',.26)
def belts():
    """three endless circuits on one main line: loaders, merger, splitter, sorter, switch and all four belt speeds"""
    y=GY+1; Z=181; L=lambda *P,t='',**k: belt([(a,y,b) for a,b in P],t,**k)
    def dr(x,z,f,item): shelf(x,y,z,f,[(item,6000)],'gold')
    dr(220,178,'west','iron_ingot'); dr(217,181,'west','gold_ingot'); dr(220,184,'west','diamond')
    loader(220,y,179,'south',''); loader(218,y,181,'east','express_'); loader(220,y,183,'north','turbo_')
    put1(220,y,180,EP_+'item_conveyor_belt[facing=north_south]'); put1(219,y,181,EP_+'express_item_conveyor_belt[facing=west_east]'); put1(220,y,182,EP_+'turbo_item_conveyor_belt[facing=south_north]')
    put1(220,y,181,EP_+'fast_item_conveyor_belt_merger[facing=east]'); L((221,Z),(223,Z),t='fast_'); put1(224,y,Z,EP_+'express_item_conveyor_belt_splitter[facing=west]')
    L((224,Z-1),(227,Z-1),t='fast_'); L((225,Z),(227,Z)); L((224,Z+1),(227,Z+1),t='express_'); put1(228,y,Z-1,EP_+'fast_item_conveyor_belt[facing=north_south]'); put1(228,y,Z+1,EP_+'express_item_conveyor_belt[facing=south_north]')
    put1(228,y,Z,EP_+'item_conveyor_belt_merger[facing=east]'); L((229,Z),(231,Z),t='fast_')
    # sorter: iron to the north, gold straight on, diamonds to the south
    pat=','.join('{Slot:%db,id:"minecraft:%s",count:1}'%(5*k,i) for k,i in enumerate(('iron_ingot','gold_ingot','diamond')))
    put1(232,y,Z,EP_+'turbo_item_conveyor_belt_sorter[facing=west,powered=false]','{pattern:{Items:[%s]},%s}'%(pat,','.join('"recipe.whitelist.%d":1b,"recipe.ignore_nbt.%d":1b'%(k,k) for k in range(3))))
    L((232,180),(232,178),(221,178),t='express_'); L((232,182),(232,184),(221,184),t='turbo_')
    L((233,Z),(234,Z),(234,180)); put1(234,y,179,EP_+'item_conveyor_belt_switch[facing=south,powered=false]')
    L((233,179),(233,177)); L((235,179),(235,176),(217,176),(217,180),t='fast_')
    put1(234,y,178,DARK); put1(234,y+1,178,'air'); lever(234,y,178,'north') if 0 else put1(234,y+1,178,'lever[face=floor,facing=north,powered=false]')
    for x,z,f,t,s in((220,178,'west','IRON','comes back on the north lane'),(217,181,'west','GOLD','the switch picks its way'),(220,184,'west','DIAMONDS','the fastest lane')): label(x,y,z,f,t,s,'#ffd76a',.3)
    for x,t,s in((224.5,'SPLITTER','one belt becomes three'),(228.5,'MERGER','three become one'),(232.5,'SORTER','every item to its lane'),(220.5,'LOADERS','drawer to belt')): text(x,y+1.3,181.5,'south',t,'#ffd76a',.42); text(x,y+1.12,181.5,'south',s,'#ffffff',.26)
    text(234.5,y+1.9,178.5,'south','SWITCH','#ffd76a',.42); text(234.5,y+1.76,178.5,'south','pull the lever','#ffffff',.26)
def carts():
    """battery carts between chargers and unchargers, batteries on the charger"""
    y=GY+1
    for z,t,e in((178,'',60000),(180,'advanced_',7000000),(182,'elite_',200000000)):
        put1(240,y,z,EP_+t+'minecart_charger[facing=east,powered=false,working=false]'); put1(244,y,z,EP_+t+'minecart_uncharger[facing=west,powered=false,working=false]')
        for x in(241,242,243): put1(x,y,z,'rail[shape=east_west,waterlogged=false]')
        ent(EP_+t+'battery_box_minecart',241.5,y+.06,z+.5,'{Tags:["dcbase"],energy:%dL}'%(e//4)); ent(EP_+t+'battery_box_minecart',243.5,y+.06,z+.5,'{Tags:["dcbase"],energy:%dL}'%e)
        for x in(240,244): put1(x,y+1,z,'smooth_stone_slab[type=bottom,waterlogged=false]')
        text(242.5,y+.62,z+.98,'south',{'':'BATTERY CARTS','advanced_':'ADVANCED CARTS','elite_':'ELITE CARTS'}[t],'#9fe8a0',.36)
    su(239,y,177,'south'); wire(GLF,(239,y,178),(239,y,182)); wire(GLF,(245,y,178),(245,y,182)); su(245,y,183,'south')
    text(242.5,y+2.2,176.5,'south','POWER ON RAILS','#9fe8a0',.7); text(242.5,y+2.0,176.5,'south','left: loading, right: giving it back','#ffffff',.34)
def experience():
    """experience as a liquid: five storages, a drain on top of the giant one"""
    y=GY+1; z=171
    for k,(t,n) in enumerate((('tiny',20),('small',70),('medium',300),('large',600))): put1(242+k,y,z,f'{EP_}xp_storage_{t}[facing=south]')
    put1(246,y,z,FR); put1(246,y+1,z,f'{EP_}xp_storage_giant[facing=south]'); put1(246,y+2,z,f'{EP_}xp_drain[facing=south,waterlogged=false]')
    text(244.5,y+1.35,z+1.06,'south','EXPERIENCE BANK','#b8ff7a',.6); text(244.5,y+1.15,z+1.06,'south','step on the drain to pay in levels, sneak to keep them','#ffffff',.3)
    put1(245,y+1,z,'smooth_stone_slab[type=bottom,waterlogged=false]')
# ------------------------------------------------------------------ power garden: the small generators, launch pad, lift to the lookout
def garden():
    slab(201,192,214,205,Mix(('grass_block',5),('moss_block',1),noise=3,seed=4));
    for x in range(201,215):
        for z in range(192,206):
            if x in(207,208) or z in(198,199): fill(x,GY,z,x,GY,z,CONC)
    gate(207,192,'north','POWER GARDEN','small ways to make a little power',SKY); walk([(200,187),(207,191)],1.7); walk([(207,190),(212,190)],1.5)
    def sul(x,y,z,f='down'): put1(x,y,z,f'{TB}low_voltage_su[facing={f}]','{PowerAcceptor:{energy:20000L}}')
    for x,z,h in((203,194,7),(205,196,6),(202,197,5)):        # wind mills on cable poles
        sul(x,GY+1,z); wire('insulated_copper',(x,GY+2,z),(x,GY+h-1,z)); put1(x,GY+h,z,TB+'wind_mill[active=true,facing=west]')
    label(203,GY+1,194,'south','WIND MILLS','the higher the better',SKY,.34)
    # water mill in a small pond
    x,z=211,195; fill(x-2,GY,z-2,x+2,GY,z+2,'stone_bricks'); fill(x-2,GY+1,z-2,x+2,GY+1,z+2,'stone_brick_wall' if 0 else 'mossy_stone_bricks'); fill(x-1,GY+1,z-1,x+1,GY+1,z+1,'water[level=0]'); sul(x,GY,z); put1(x,GY+1,z,TB+'water_mill[active=true,facing=south]'); text(x+.5,GY+1.42,z+3.06,'south','WATER MILL',SKY,.42); text(x+.5,GY+1.28,z+3.06,'south','likes water on every side','#ffffff',.26)
    # dragon egg syphon below glass
    x,z=211,202; fill(x-1,GY+1,z-1,x+1,GY+1,z+1,'end_stone_bricks'); su(x,GY+1,z,'down'); put1(x,GY+2,z,TB+'dragon_egg_syphon[active=true,facing=west]'); put1(x,GY+3,z,'dragon_egg'); put1(x,GY+4,z,RG)
    for (a,b) in((1,0),(-1,0),(0,1),(0,-1)): put1(x+a,GY+3,z+b,RG); put1(x+a,GY+2,z+b,'purpur_slab[type=bottom,waterlogged=false]')
    for a in(-1,1):
        for b in(-1,1): put1(x+a,GY+2,z+b,'purpur_pillar[axis=y]'); put1(x+a,GY+3,z+b,'purpur_pillar[axis=y]'); put1(x+a,GY+4,z+b,'end_rod[facing=up]')
    text(x-1.06,GY+1.62,z+.5,'west','DRAGON EGG SYPHON','#d79bff',.42); text(x-1.06,GY+1.46,z+.5,'west','4 E per tick from an egg','#ffffff',.28)
    # lightning rod
    x,z=203,203; su(x,GY+1,z,'down'); put1(x,GY+2,z,TB+'lightning_rod[active=false,facing=south]')
    for v in range(3,12): put1(x,GY+v,z,TB+'refined_iron_fence[east=false,north=false,south=false,waterlogged=false,west=false]')
    label(x,GY+1,z,'south','LIGHTNING ROD','waits for a thunderstorm',SKY,.34)
    # first machines
    for x,b,t in((205,'iron_furnace','IRON FURNACE'),(206,'iron_alloy_furnace','IRON ALLOY FURNACE')):
        q=B[TB+b]['p']; put1(x,GY+1,204,st(TB+b,facing='south')); label(x,GY+1,204,'south',t,'','#ffffff',.2)
    text(206.0,GY+2.2,205.06,'south','WHERE IT ALL BEGINS','#ffd76a',.42)
def liftoff():
    """launch pad beside the rocket, lift to a lookout on the radio mast"""
    x,z=214,190; fill(x-1,GY,z-1,x+1,GY,z+1,HAZ); fill(x-1,GY-2,z-1,x+1,GY-1,z+1,DARK); su(x,GY-1,z,'up'); put1(x,GY,z,TB+'launchpad[active=false,facing=south]','{selection:1,PowerAcceptor:{energy:40000L}}')
    for a in(-1,1): put1(x+a,GY+1,z-2,DARK); put1(x+a,GY+2,z-2,DARK)
    fill(x-1,GY,z-2,x+1,GY,z-2,DARK); fill(x-1,GY+3,z-2,x+1,GY+3,z-2,DARK); text(x+.5,GY+3.4,z-.94,'south','LAUNCH PAD','#ff8f7a',.7); text(x+.5,GY+3.18,z-.94,'south','test flights all day long','#ffffff',.36)
    ent('minecraft:armor_stand',x+.5,GY+1,z+.5,'{Tags:["dcbase"],ShowArms:1b,NoBasePlate:0b,Invulnerable:1b,Rotation:[0f,0f],equipment:{%s}}'%','.join('%s:{id:"techreborn:quantum_%s",count:1}'%q for q in(('head','helmet'),('chest','chestplate'),('legs','leggings'),('feet','boots'))))     # the pad throws everything but players
    mx,mz=226,131; yp=GY+18
    for a in range(-3,4):
        for b in range(-3,4):
            if max(abs(a),abs(b))>=1 and not(max(abs(a),abs(b))==1 and get(mx+a,yp,mz+b)): put1(mx+a,yp,mz+b,'factory_blocks:grate' if max(abs(a),abs(b))<3 else FR)
            if max(abs(a),abs(b))==3: put1(mx+a,yp+1,mz+b,'iron_bars[waterlogged=false]')
            for v in(1,2,3):
                i=get(mx+a,yp+v,mz+b)
                if i and max(abs(a),abs(b)) in(2,3) and v>1: put1(mx+a,yp+v,mz+b,'air')
    ex,ez=mx-5,mz+2     # the lift stands beside the mast; a small bay leads to it
    for a in range(-6,-3):
        for b in range(1,4):
            put1(mx+a,yp,mz+b,'factory_blocks:grate' if (a,b)!=(-5,2) else HAZ)
            if a==-6 or b in(1,3): put1(mx+a,yp+1,mz+b,'iron_bars[waterlogged=false]')
    put1(mx-3,yp+1,mz+2,'air'); fill(ex-1,GY,ez-1,ex+1,GY,ez+1,HAZ); fill(ex-1,GY-2,ez-1,ex+1,GY-1,ez+1,DARK)
    for y,b in((GY,GY-1),(yp,yp-1)): su(ex,b,ez,'up'); put1(ex,y,ez,TB+'elevator[active=true,facing=south]','{PowerAcceptor:{energy:1000L}}')
    for y in(yp+1,yp+2,yp+3): put1(ex,y,ez,'air')
    text(ex+.5,GY+2.0,ez+.5,'south','LIFT TO THE LOOKOUT','#ffd76a',.45); text(ex+.5,GY+1.85,ez+.5,'south','jump = up, sneak = down','#ffffff',.3)
def grove():
    """rubber trees with resin basins, each above its own drawer"""
    gate(170,193,'north','RUBBER GROVE','a basin on the bark, sap in the drawer','#ffd76a'); walk([(172,189),(170,193),(170,203),(168,209),(171,215)],1.6)
    rnd_=random.Random(11)
    for x,z,h,f in((165,197,6,'east'),(175,198,7,'west'),(163,203,7,'east'),(176,205,6,'west'),(165,211,7,'east'),(174,210,8,'west'),(166,217,6,'north'),(177,215,7,'west')):
        if not get(x,GY,z): print('no ground for a rubber tree',x,z); continue
        put1(x,GY,z,'dirt'); s=rnd_.randrange(2,h-2)
        for v in range(1,h+1): put1(x,GY+v,z,TB+'rubber_log[axis=y,facing=%s,hassap=%s,shouldsap=true]'%(f,'true' if v==s+1 else 'false'))
        for dy,r in((-3,1.5),(-2,2.4),(-1,2.6),(0,2.2),(1,1.3)):
            for a in range(-3,4):
                for b in range(-3,4):
                    if a*a+b*b<=r*r and (a or b or dy>0) and rnd_.random()<(.93 if a*a+b*b>(r-1)**2 else 1) and get(x+a,GY+h+dy,z+b)==0: put1(x+a,GY+h+dy,z+b,TB+'rubber_leaves[distance=1,persistent=true,waterlogged=false]')
        for v in(2,3,4): put1(x,GY+h+v,z,TB+'rubber_leaves[distance=1,persistent=true,waterlogged=false]')
        dx,dz=D4[f]; put1(x+dx,GY+2,z+dz,TB+'resin_basin[facing=%s,full=false,pouring=false]'%f); shelf(x+dx,GY+1,z+dz,f,[(TB+'sap',96)],'none')
def build():
    n=[clear(198,122,223,138),clear(210,137,239,149),clear(216,169,248,186),clear(200,191,215,206),clear(212,187,216,191),clear(162,192,179,219)]; print('trees cleared',n)
    plant(); substation(); pipeworks(); garden(); liftoff(); grove()
