"""What the quest book names and no district shows yet: surf shack with sunset stage, a raft ready to sail, the old
harbour, the tide seal, machines of the mining mods, chicken yard, barn of the market village and more"""
import math, random, json
import numpy as np
import kit, d_vault as VA
from kit import *; from land import *; from arch import *; from props import *; from rooms import *; from tech import *
from house import Fr
from d_beach import palm, pier, jroof, THATCH, RA, SEA
def label(x,y,z,f,t,c='#ffe9a8',s=.6,bold=True): text(x,y,z,f,t,c,s,bold)
def bench(cells,look,kind=RA+'palm_bench'):
    """a row of bench cells (x,y,z) whose sitters look to `look`; the ends get their armrests"""
    C=set(cells); a,b=D4[CCW[look]],D4[CW[look]]
    for x,y,z in cells:
        l=(x+a[0],y,z+a[1]) in C; r=(x+b[0],y,z+b[1]) in C; put1(x,y,z,f'{kind}[facing={look},part={"center" if l and r else "right" if l else "left" if r else "single"}]')
def post(x,y,z,h,q=RA+'palm_log[axis=y]'): fill(x,y,z,x,y+h-1,z,q)
def sails(cells,bow):
    """joins the sail cells (x,y,z) into one sheet, masts included"""
    C=set(cells); a,b=D4[CCW[bow]],D4[CW[bow]]
    def side(x,y,z): return 'sail' if (x,y,z) in C else 'mast' if name(get(x,y,z))==RA+'mast' else 'none'
    for x,y,z in cells: put1(x,y,z,RA+f'sail[facing={bow},up={str((x,y+1,z) in C).lower()},down={str((x,y-1,z) in C).lower()},left={side(x+a[0],y,z+a[1])},right={side(x+b[0],y,z+b[1])},furled=false]')
def pole(x,y,z,n):
    for v in range(n): put1(x,y+v,z,RA+f'mast[up={str(v<n-1).lower()}]')
def parasol(x,y,z): put1(x,y,z,RA+'thatch_parasol[half=lower,canopy=false]'); put1(x,y+1,z,RA+'thatch_parasol[half=upper,canopy=false]'); put1(x,y+2,z,RA+'thatch_parasol[half=upper,canopy=true]')
GLOW=['orange','purple','red','blue','pink']
def star_(x,y,z,k,face='floor',f='north'): put1(x,y,z,RA+f'glowing_starfish_{GLOW[k%5]}[face={face},facing={f}'+(',waterlogged=true' if 'water' in name(get(x,y,z)) else '')+']')
# ------------------------------------------------------------------ Coral Cove
def surf():
    """surf shack with a sunset stage on the north beach, open to the lagoon"""
    Y=67; X,Z=-163,-212; F=Fr(X,Y,Z,'south'); T=Mix((RA+'teak_planks',5),(RA+'palm_planks',1),seed=2); K=Mix((RA+'palm_planks',3),(RA+'driftwood_planks',1),seed=3); L=RA+'stripped_palm_log'
    g=rect(X-10,Z-7,X+10,Z+10); g.fill(g.m,Y+1,Y+10,'air'); g.fill(g.m,Y-3,Y-1,RA+'shell_sand'); g.fill(g.m,Y,Y,RA+'shell_sand')
    d=rect(X-9,Z-6,X+9,Z+9); d.fill(d.m,Y,Y,T); d.fill(d.edge(),Y,Y,RA+'palm_wood[axis=y]')
    # the shack: three walls, open front with the bar on the left and the board rental on the right
    for u in range(-6,7):
        for v in range(1,5): F.set(u,v,5,L+'[axis=y]' if u in(-6,-2,2,6) else K)
    for s in(-6,6):
        for w in range(1,5):
            for v in range(1,5): F.set(s,v,w,L+'[axis=y]' if w==1 else RA+'aqua_sea_glass_pane' if v in(2,3) and w in(2,3) else K)
    for u in(-2,2): F.fill(u,1,1,u,4,1,L+'[axis=y]')
    F.fill(-6,4,1,6,4,1,L+'[axis={a}]')
    x0,z0,x1,z1=F.box(-6,1,6,5); jroof(x0,z0,x1,z1,Y+5,6,2,0.,R=THATCH,pw=1.05); F.fill(-5,1,2,5,4,4,'air')
    for u in range(-5,-2): F.set(u,1,1,RA+'teak_planks'); F.set(u,1,0,RA+'bar_stool')
    for u,q in((-5,'rum_bottles[bottles=3,facing={f}]'),(-4,'serving_plate'),(-3,'coconut_planter')): F.set(u,2,1,RA+q)
    for u,q in((-5,'simple_grill[facing={f}]'),(-4,'cooking_pot[facing={f}]'),(-3,'palm_shelf[facing={f}]')): F.set(u,1,4,RA+q)
    for u in(-5,-3): F.set(u,3,4,RA+'driftwood_shelf[facing={f}]')
    F.set(-4,3,4,RA+'fish_trophy[facing={f}]'); F.set(0,3,4,RA+'shark_jaw_trophy[facing={f}]'); F.set(-1,2,4,RA+'wanted_poster[facing={f}]'); F.set(1,2,4,RA+'wanted_poster[facing={f}]')
    for u,c in((3,'red'),(4,'yellow'),(5,'blue')): F.set(u,1,4,RA+f'surfboard_{c}[facing={{f}},half=lower]'); F.set(u,2,4,RA+f'surfboard_{c}[facing={{f}},half=upper]')
    F.set(4,4,4,'air'); F.set(3,1,1,RA+'wicker_basket[facing={f}]'); F.set(4,1,1,RA+'teak_table'); F.set(4,2,1,RA+'conch_shell[facing={f}]'); F.set(5,1,1,RA+'coral_vase')
    F.set(0,1,4,RA+'woven_rug'); F.set(0,1,3,RA+'woven_rug'); F.set(0,1,2,RA+'woven_rug')
    for u in(-4,0,4): F.set(u,4,3,RA+'jelly_lamp[hanging=true]')
    F.set(-2,3,0,RA+'jolly_roger[facing={f}]'); F.set(2,3,0,RA+'jolly_roger[facing={f}]')
    label(*c_(F,0,5.2,-1.2),'south','SURF SHACK','#ffd76a',1.1)
    # sunset deck: posts and beams with lights, stage with drums, fire bowl with benches
    for u,w in((-9,-9),(-4,-9),(4,-9),(9,-9),(-9,0),(9,0)): F.fill(u,1,w,u,4,w,RA+'palm_log[axis=y]')
    F.fill(-9,5,-9,9,5,-9,L+'[axis={a}]'); F.fill(-9,5,-8,-9,5,0,L+'[axis={n}]'); F.fill(9,5,-8,9,5,0,L+'[axis={n}]')
    for u in range(-9,10): F.set(u,5,-10,RA+'string_lights_warm[facing={f}]'); F.set(u,5,-8,RA+'string_lights_colorful[facing={b}]') if abs(u)<9 else None
    for w in range(-7,1): F.set(-8,5,w,RA+'string_lights_warm[facing={r}]'); F.set(8,5,w,RA+'string_lights_warm[facing={l}]')
    for k,u in enumerate((-7,-5,-3,3,5,7)): F.set(u,4,-9,RA+f'paper_lantern_{("red","orange","yellow","orange","red","yellow")[k]}[hanging=true]')
    for k,w in enumerate((-6,-3)):
        for s in(-9,9): F.set(s,4,w,RA+f'paper_lantern_{("orange","red")[k]}[hanging=true]')
    F.fill(-8,1,-6,-4,1,-2,RA+'teak_planks'); F.fill(-3,1,-6,-3,1,-2,RA+'palm_stairs[facing={l},half=bottom]')
    for w,q in((-5,'steel_drum[note=0]'),(-4,'steel_drum[note=4]'),(-3,'steel_drum[note=7]')): F.set(-6,2,w,RA+q)
    F.set(-8,2,-6,RA+'tiki_torch[half=lower]'); F.set(-8,3,-6,RA+'tiki_torch[half=upper,lit=true]'); F.set(-8,2,-2,RA+'tiki_torch[half=lower]'); F.set(-8,3,-2,RA+'tiki_torch[half=upper,lit=true]'); F.set(-7,2,-3,RA+'driftwood_chair[facing={r}]'); F.set(-7,2,-5,RA+'driftwood_chair[facing={r}]')
    F.set(4,0,-5,'chiseled_stone_bricks'); F.set(4,1,-5,RA+'brazier[lit=true]')
    p=F.p; bench([p(u,1,-8) for u in(3,4,5)],'north'); bench([p(u,1,-2) for u in(3,4,5)],'south'); bench([p(7,1,w) for w in(-6,-5,-4)],'west')
    F.set(6,1,-2,RA+'palm_table'); F.set(6,2,-2,RA+'shell_candle[lit=true]'); F.set(6,1,-8,RA+'palm_table'); F.set(6,2,-8,RA+'conch_shell[facing={b}]'); F.set(2,1,-8,RA+'palm_table'); F.set(2,2,-8,RA+'shell_candle[lit=true]')
    for u in range(-9,10):      # railing with an opening to the beach
        if u not in(-1,0,1) and F.get(u,1,-9)==0: F.set(u,1,-9,RA+'rope_railing')
    for s in(-9,9):
        for w in range(-8,0): F.set(s,1,w,RA+'rope_railing')
    for k in range(3): F.fill(-1,-k,-10-k,1,-k,-10-k,RA+'teak_stairs[facing={b},half=bottom]'); F.fill(-1,1-k,-10-k,1,5,-10-k,'air'); [F.set(s,1-k,-10-k,RA+'glowing_starfish_%s[face=floor]'%GLOW[k]) for s in(-2,2) if F.get(s,1-k,-10-k)==0 and F.get(s,-k,-10-k)]
    F.set(0,5,-10,RA+'string_lights_warm[facing={f}]')
    # sun terrace at the water, hammock between two palms
    for k,x in enumerate((-174,-169,-157,-152)):
        y=surf_(x,-199); parasol(x,y+1,-199)
        for s in(-1,1):
            q=surf_(x+s,-199)
            if get(x+s,q+1,-199)==0 or 'plant' in name(get(x+s,q+1,-199)): put1(x+s,q+1,-199,RA+'sun_lounger[facing=south]')
        q=surf_(x+2,-198); put1(x+2,q+1,-198,RA+f'beach_towel_{("red","blue","yellow")[k%3]}')
    R=random.Random(8); hx=-149; y=surf_(hx,-205)
    for z in(-207,-206,-205,-204):
        q=surf_(hx,z); fill(hx,q+1,z,hx,y+9,z,'air'); fill(hx,q,z,hx,y,z,RA+'shell_sand')
    palm(hx,y,-207,8,R,0.); palm(hx,y,-204,9,R,0.); put1(hx,y+1,-206,RA+'hammock[facing=north,part=head]'); put1(hx,y+1,-205,RA+'hammock[facing=north,part=foot]')
    for k,x in enumerate(range(-178,-147,3)):
        for z in range(-198,-192):
            q=surf_(x,z)
            if q==62 and get(x,63,z)==0: star_(x,63,z,k); break
    for k,(x,z) in enumerate(((-172,-191),(-160,-191),(-152,-190),(-176,-189),(-156,-188),(-166,-190))):
        for q in range(61,45,-1):
            if B.get(name(get(x,q,z)),{}).get('full') and 'water' not in name(get(x,q,z)): star_(x,q+1,z,k); break
def c_(F,u,v,w): x,y,z=F.p(0,0,0); a=F.p(1,0,0); b=F.p(0,0,1); return x+.5+(a[0]-x)*u+(b[0]-x)*w,y+v,z+.5+(a[2]-z)*u+(b[2]-z)*w
def surf_(x,z,lo=40,hi=80):
    """highest full block that is ground"""
    for y in range(hi,lo,-1):
        n=name(get(x,y,z))
        if get(x,y,z) and B.get(n,{}).get('full') and not any(k in n for k in('leaves','log','wood','water')): return y
    return lo
def vessel():
    """a raft with masts, sails and helm, moored and ready to sail (only foundations carry it)"""
    X,Z=-163,-182; F=Fr(X,SEA,Z,'south'); R_=RA+'raft_foundation'; E_=RA+'reinforced_foundation'
    for u in range(-4,5):
        for w in range(-7,8):
            if abs(u)==4 and abs(w)==7: continue
            F.set(u,0,w,E_ if abs(u)==4 or abs(w)==7 or abs(u)==3 and abs(w)==7 else R_); F.fill(u,1,w,u,16,w,'air')
            if abs(u)==4 or abs(w)==7 or (abs(u)==3 and abs(w)==7): F.set(u,1,w,RA+'rope_railing')
    x,y,z=F.p(0,1,-1); pole(x,y,z,13); x2,y2,z2=F.p(0,1,-5); pole(x2,y2,z2,8)
    sails([(x+u,y+v,z) for v in range(4,11) for u in range(-4,5) if u and abs(u)<=(4 if v<9 else 3)],'south'); sails([(x2+u,y2+v,z2) for v in range(3,7) for u in(-2,-1,1,2)],'south')
    F.set(0,14,-1,RA+'raft_flag[facing={f}]'); F.set(0,1,5,RA+'helm[facing={f},part=full]')
    F.set(4,1,1,RA+'anchor_winch[facing={r},dropped=true]'); F.set(0,1,-7,RA+'ship_lantern')
    for u,v,w,q in((-3,1,3,'wooden_crate[facing={r}]'),(-3,1,4,'wooden_crate[facing={r}]'),(-3,2,4,'hurricane_lantern[lit=true]'),(-3,1,2,'treasure_chest[facing={r},open=false]'),(-3,1,5,'wicker_basket[facing={r}]'),(3,1,4,'water_purifier'),(3,1,3,'simple_grill[facing={l}]'),(3,1,5,'chart_table[facing={l}]'),
        (3,1,-2,'crop_plot[moisture=7]'),(3,1,-3,'crop_plot[moisture=7]'),(3,1,-4,'crop_plot[moisture=7]'),(3,2,-2,'pineapple_crop[age=3]'),(3,2,-3,'chili_crop[age=3]'),(3,2,-4,'sweet_potatoes[age=3]'),(-3,1,-3,'driftwood_table'),(-3,2,-3,'rum_bottles[bottles=2,facing={r}]'),(-3,1,-4,'driftwood_chair[facing={b}]'),(-2,1,2,'rope_coil'),(-2,1,6,'hurricane_lantern[lit=true]'),(2,1,6,'hurricane_lantern[lit=true]')): F.set(u,v,w,RA+q)
    P=[(-170,-198),(-170,-181)]; pier(P); 
    for z_ in(-184,-183,-182):      # gangway: gap in both railings and a plank
        put1(-169,SEA+2,z_,'air'); put1(-167,SEA+1,z_,'air'); put1(-168,SEA+1,z_,RA+'teak_slab[type=bottom]')
    for q in range(2): put1(-170,SEA+2,-199-q,'air') if 'railing' in name(get(-170,SEA+2,-199-q)) else None
    label(-168.4,SEA+4.2,-183+.5,'west','THE WANDERER - TAKE THE HELM AND SET SAIL','#bff3ff',.45)
def harbour():
    """the old quay at the galleon: road, containers, crane, pipes with valves, a catwalk to the beach"""
    Y=64; x0,x1,z0,z1=-125,-115,-141,-113; g=rect(x0,z0,x1,z1); C=Mix((RA+'cracked_concrete',5),(RA+'mossy_concrete',1.6),(RA+'rebar_concrete',1),noise=3,seed=12); g.fill(g.m,Y-2,Y,C); g.fill(g.m,Y+1,Y+13,'air')
    for x in(x0+1,(x0+x1)//2,x1-1):
        for z in range(z0+1,z1+1,7):
            for y in range(Y-3,36,-1):
                k=get(x,y,z)
                if k and 'water' not in name(k) and B.get(name(k),{}).get('full'): break
                put1(x,y,z,RA+'rebar_concrete' if y%5 else RA+'rusted_plate')
    g.fill(g.edge(),Y,Y,RA+'rusted_plate')
    for z in range(z0+1,z1):
        for x in range(-121,-116): put1(x,Y,z,RA+'asphalt')
        if (z-z0)%4 in(1,2): put1(-119,Y,z,RA+'asphalt_line[axis=z]')
    for x in range(-125,-121): 
        for z in(-126,-125): put1(x,Y,z,RA+'asphalt')
    for z in range(z0+2,z1,5): put1(x1,Y+1,z,RA+'dock_bollard')
    # containers
    def box(xa,ya,za,c,ax,L=6,open_=None):
        n=RA+f'shipping_container_{c}[axis={ax}]'; X1,Z1=(xa+2,za+L-1) if ax=='z' else (xa+L-1,za+2); fill(xa,ya,za,X1,ya+2,Z1,n)
        if open_: fill(xa+1,ya,za+(0 if open_=='north' else 1),xa+1,ya+1,Z1-(1 if open_=='north' else 0),'air')
    box(-125,Y+1,-140,'red','z',7); box(-125,Y+1,-132,'blue','z',6,'south'); box(-125,Y+4,-138,'green','z',7)
    for z,q in((-128,'wooden_crate[facing=south]'),(-129,'wooden_crate[facing=south]'),(-131,'treasure_chest[facing=south,open=true]')): put1(-124,Y+1,z,RA+q)
    for z,q in((-127,'air'),(-130,'air')): put1(-124,Y+1,z,q)
    # portal crane over the road
    BM=RA+'steel_beam'; zc=-120
    for x in(-122,-116):
        for z in(zc-2,zc+2): fill(x,Y+1,z,x,Y+11,z,BM+'[axis=y]')
        fill(x,Y+12,zc-2,x,Y+12,zc+2,BM+'[axis=z]'); fill(x,Y+6,zc-1,x,Y+6,zc+1,BM+'[axis=z]')
    fill(-127,Y+13,zc-1,-114,Y+13,zc-1,BM+'[axis=x]'); fill(-127,Y+13,zc+1,-114,Y+13,zc+1,BM+'[axis=x]'); fill(-127,Y+13,zc,-114,Y+13,zc,RA+'catwalk[type=top]')
    for z in(zc-1,zc+1): fill(-127,Y+14,z,-114,Y+14,z,RA+'steel_railing')
    fill(-121,Y+13,zc-2,-119,Y+15,zc-2,RA+'riveted_hull'); fill(-121,Y+14,zc-3,-119,Y+15,zc-3,RA+'cracked_glass'); fill(-121,Y+13,zc-3,-119,Y+13,zc-3,RA+'riveted_hull'); fill(-121,Y+16,zc-3,-119,Y+16,zc-2,RA+'corrugated_metal_slab[type=bottom]')
    for y in range(Y+8,Y+13): put1(-118,y,zc,'iron_chain[axis=y]')
    fill(-119,Y+5,zc-3,-117,Y+7,zc+3,RA+'shipping_container_green[axis=z]'); fill(-122,Y+1,zc+2,-122,Y+12,zc+2,BM+'[axis=y]')
    for y in range(Y+1,Y+13): put1(-122,y,zc+3,'ladder[facing=south]')
    for x,z in((-127,zc),(-114,zc)): put1(x,Y+14,z,RA+'neon_tube_pink[axis=y]')
    # pipes along the sea side
    for z in range(z0,z1+1): put1(x0-1,Y,z,RA+('rusty_pipe_valve' if (z-z0)%6==3 else 'rusty_pipe')+'[axis=z]')
    for z in(z0,z1,-127): 
        for y in range(Y-1,50,-1):
            if get(x0-1,y,z) and 'water' not in name(get(x0-1,y,z)): break
            put1(x0-1,y,z,RA+'rusty_pipe[axis=y'+(',waterlogged=true]' if 'water' in name(get(x0-1,y,z)) else ']'))
    # harbour office at the south end
    H=Mix((RA+'corrugated_metal',4),(RA+'rusty_hull',1),seed=4); a0,b0,a1,b1=-125,-118,-122,-113; fill(a0,Y+1,b0,a1,Y+3,b1,H); fill(a0+1,Y+1,b0+1,a1-1,Y+3,b1-1,'air'); fill(a0-1,Y+4,b0-1,a1+1,Y+4,b1+1,RA+'corrugated_metal_slab[type=bottom]')
    for z in(-117,-114): put1(a1,Y+2,z,RA+'cracked_glass_pane')
    put1(a1,Y+1,-115,RA+'bulkhead_door[facing=west,half=lower]'); put1(a1,Y+2,-115,RA+'bulkhead_door[facing=west,half=upper]'); put1(a0+1,Y+1,-117,RA+'expedition_radio[facing=east]'); put1(a0+1,Y+1,-116,RA+'control_panel[facing=east]'); put1(a0+1,Y+1,-114,RA+'server_rack[facing=east]'); put1(a0+1,Y+3,-115,RA+'neon_tube_cyan[axis=x]')
    put1(a0+1,Y+5,-116,RA+'satellite_dish[facing=west]'); put1(a0+1,Y+5,-114,'lightning_rod[facing=up]')
    for z in(-139,-133,-127,-115): fill(-122,Y+1,z,-122,Y+3,z,BM+'[axis=y]') if get(-122,Y+1,z)==0 else None; put1(-122,Y+4,z,RA+'ship_lantern[hanging=false]') if get(-122,Y+4,z)==0 else None
    for x,z,q in((-116,-138,'powder_keg'),(-117,-139,'cargo_net[facing=south]'),(-116,-128,'wooden_crate[facing=west]'),(-116,-127,'wooden_crate[facing=west]')): put1(x,Y+1,z,RA+q) if 'net' not in q else None
    put1(-116,Y+2,-128,RA+'wooden_crate[facing=west]'); put1(-116,Y+2,-127,RA+'hurricane_lantern[lit=true]')
    # gangplank to the galleon
    for z in(-131,-130):
        for x in range(-115,-112): put1(x,Y+1,z,RA+'teak_slab[type=bottom]'); put1(x,Y+2,z,'air'); put1(x,Y+3,z,'air')
    # catwalk to the beach
    for x in range(-142,-125):
        for z in(-126,-125): put1(x,Y,z,RA+'catwalk[type=top]') if get(x,Y,z)==0 or 'water' in name(get(x,Y,z)) or x>-139 else None; [put1(x,Y+v,z,'air') for v in(1,2,3)]
        for z in(-127,-124): put1(x,Y+1,z,RA+'steel_railing') if get(x,Y+1,z)==0 else None
        if x%5==0:
            for z in(-127,-124):
                for y in range(Y,45,-1):
                    if get(x,y,z) and 'water' not in name(get(x,y,z)) and B.get(name(get(x,y,z)),{}).get('full'): break
                    put1(x,y,z,BM+'[axis=y'+(',waterlogged=true]' if 'water' in name(get(x,y,z)) else ']'))
    for z in(-126,-125): put1(x0,Y+1,z,'air'); put1(x0-1,Y,z,RA+'catwalk[type=top]')
    for x,z,c in((-131,-141,'red'),(-137,-134,'green'),(-127,-147,'green'),(-112,-160,'red'),(-101,-160,'green')): put1(x,SEA+1,z,RA+f'buoy_{c}') if get(x,SEA+1,z)==0 and 'water' in name(get(x,SEA,z)) else None
    label(-119.5,Y+17.4,zc-.5,'north','OLD WORLD HARBOUR','#ffb46a',1.2)
def seal():
    """a chamber beside the sanctum, closed by the tide seal"""
    fl=52; X,Z=-167,-167; ST=RA+'sanctum_tidestone'; fill(X-3,fl,Z+10,X+3,fl+5,Z+15,ST); fill(X-2,fl+1,Z+10,X+2,fl+4,Z+14,'air')
    for a in range(-1,2):
        for v in range(1,4): put1(X+a,fl+v,Z+9,RA+'tide_seal[open=false]')
    for a in(-2,2): fill(X+a,fl+1,Z+9,X+a,fl+4,Z+9,ST)
    fill(X-2,fl+4,Z+9,X+2,fl+4,Z+9,ST); fill(X-1,fl+1,Z+8,X+1,fl+3,Z+8,'air')
    for a in(-2,2): put1(X+a,fl+1,Z+14,RA+'tidestone_pillar[axis=y]'); put1(X+a,fl+2,Z+14,RA+'glowing_tidestone')
    put1(X,fl+1,Z+14,RA+'treasure_chest[facing=north,open=true]'); put1(X-1,fl+1,Z+14,RA+'gold_coin_pile[layers=6]'); put1(X+1,fl+1,Z+14,RA+'gold_coin_pile[layers=4]'); put1(X-1,fl+1,Z+13,RA+'gold_coin_pile[layers=2]'); put1(X+2,fl+1,Z+12,RA+'ship_anchor[facing=west]')
    label(X+.5,fl+4.45,Z+8.3,'north','TIDE SEAL: THE TIDEWARDEN KEY OPENS IT','#8ff6ff',.4)
def portholes():
    """round windows in the hull of the galleon, warm light behind them"""
    n=0
    for z in range(-154,-114,5):
        for y in range(63,70):
            c=[x for x in range(-116,-97) if get(x,y,z)]
            if not c: continue
            for x,o in((c[0],-1),(c[-1],1)):
                i=get(x,y,z)
                if y==66 and B.get(name(i),{}).get('full') and any(q in name(i) for q in('plank','wood','log')) and get(x+o,y,z)==0: put1(x,y,z,RA+'porthole'); n+=1; soft(x-o,y,z,'sea_lantern') if 0 else None
    return n
def cove(): surf(); vessel(); harbour(); seal(); portholes()
# ------------------------------------------------------------------ The Deep
def mining():
    """Quarry Mod, Quarry Plus and the raft quarry on display in the mining hub, the explosives behind bars"""
    FY=118; LOG_='stripped_dark_oak_log'; LMP='magic_vibe_decorations:ender_amethyst_crystal_lamp'
    # west bay: a drill above its lit shaft, ores in the walls
    x,z=53,11; ORE=['deepslate_diamond_ore','deepslate_gold_ore','techreborn:deepslate_ruby_ore','deepslate_emerald_ore','deepslate_copper_ore','techreborn:deepslate_sapphire_ore','deepslate_lapis_ore','mythicupgrades:deepslate_ametrine_ore']; ORE=[o for o in ORE if o in B or 'minecraft:'+o in B]; k=0
    for a in range(-2,3):
        for b in range(-2,3):
            e=max(abs(a),abs(b))
            if e==2:
                put1(x+a,FY,z+b,'factory_blocks:hazard'); put1(x+a,FY+1,z+b,'iron_bars')
                for y in range(FY-6,FY):
                    k+=1; put1(x+a,y,z+b,ORE[(k*5)%len(ORE)] if (a*3+b*5+y*7)%4==0 else 'deepslate')
            else: fill(x+a,FY-5,z+b,x+a,FY+1,z+b,'air'); put1(x+a,FY-6,z+b,LMP if (a+b)%2 else 'deepslate_diamond_ore' if a==0==b else 'budding_amethyst')
    for s in(-2,2): fill(x+s,FY+1,z,x+s,FY+3,z,LOG_+'[axis=y]')
    for s in(-1,1): put1(x+s,FY+3,z,LOG_+'[axis=x]')
    put1(x,FY+3,z,'quarrymod:quarry[active=false,facing=north,state=off]'); fill(x,FY-4,z,x,FY+2,z,'quarrymod:drill_tube'); put1(x,FY+4,z,'barrel[facing=up]'); put1(x-1,FY+4,z,'lantern[hanging=false]'); put1(x+1,FY+4,z,'lantern[hanging=false]')
    label(x+.5,FY+5.35,z-.1+.5,'north','QUARRY MOD','#ffd76a',.62); label(x+.5,FY+5.1,z-.1+.5,'north','digs a square shaft down to the bedrock','#ffffff',.3,False)
    # east bay: markers of Quarry Plus stake out the area
    x,z=66,11; M='quarryplus:marker[facing=up]'
    for a,b in((-2,-2),(-2,2),(2,-2)): put1(x+a,FY+1,z+b,M)
    for a in range(-1,2): put1(x+a,FY,z-2,'redstone_lamp[lit=false]' if 0 else 'red_concrete'); put1(x-2,FY,z+a,'red_concrete')
    for a,b in((-2,-2),(-2,2),(2,-2)): put1(x+a,FY,z+b,'chiseled_deepslate')
    fill(x-1,FY,z-1,x+2,FY,z+2,'rooted_dirt'); [put1(x+a,FY,z+b,'grass_block') for a,b in((0,0),(1,-1),(2,1),(-1,2),(0,2))]
    exhibit(x-3 if get(x-3,FY+1,z-2)==0 else x-2,FY+1,z-3 if get(x-2,FY+1,z-3)==0 else z-2,'quarryplus:quarry[facing=south,working=false]')
    label(x+2.7,FY+2.6,z-2+.1,'north','QUARRY PLUS: THREE MARKERS STAKE OUT THE AREA','#ffd76a',.34)
    # south: the quarry of Beach Craft
    x,z=60,21; fill(x-1,FY+1,z,x+1,FY+1,z,'polished_deepslate'); put1(x-1,FY+1,z,'polished_deepslate_stairs[facing=east,half=bottom]'); put1(x+1,FY+1,z,'polished_deepslate_stairs[facing=west,half=bottom]'); put1(x,FY+2,z,RA+'quarry[facing=north]')
    for s in(-2,2): put1(x+s,FY+1,z,'lantern[hanging=false]')
    label(x+.5,FY+3.35,z+.4,'north','BEACH CRAFT QUARRY','#8ff6ff',.45); label(x+.5,FY+3.15,z+.4,'north','runs on coal, drops into the chest beside it','#ffffff',.26,False)
    # explosives store
    for zz in range(10,15):
        for y in(1,2): put1(73,FY+y,zz,'iron_bars'); put1(74,FY+y,zz,'air')
    for zz,y in((11,1),(12,1),(13,1),(12,2)): put1(74,FY+y,zz,'tnt')
    label(73.5-.52,FY+3.3,12.5,'west','DANGER - TNT','#ff6b5a',.4)
# ------------------------------------------------------------------ Voltage Hall
def volt():
    """where every machine begins: the frames of both tech mods, a ring of belts brings the parts"""
    GY=150; x,z=190,200; it_=['minecraft:iron_ingot','techreborn:electronic_circuit','minecraft:redstone','energizedpower:iron_gear','minecraft:copper_ingot','energizedpower:basic_circuit','techreborn:silicon_plate','energizedpower:copper_wire']
    g=rect(x-3,z-3,x+3,z+3); g.fill(g.edge(),GY,GY,'factory_blocks:caution'); 
    belt([(x-2,GY+1,z-2),(x+2,GY+1,z-2),(x+2,GY+1,z+2),(x-2,GY+1,z+2)],'',it_,2,close=True)
    fill(x-1,GY+1,z-1,x+1,GY+1,z+1,'waxed_cut_copper'); fill(x,GY+2,z,x,GY+3,z,'rechiseled:copper_block_gears'); put1(x,GY+4,z,'energizedpower:powered_lamp[level=0]' if 0 else 'waxed_copper_bulb[lit=true,powered=false]')
    for (a,b),q in {(-1,-1):'energizedpower:basic_machine_frame',(1,-1):'energizedpower:advanced_machine_frame',(-1,1):'techreborn:basic_machine_frame',(1,1):'techreborn:advanced_machine_frame'}.items(): put1(x+a,GY+2,z+b,q)
    for f,o in((('north'),-1.62),('south',1.62)): label(x+.5,GY+3.62,z+.5+o*.34,f,'WHERE EVERY MACHINE BEGINS','#ffb347',.42)
    for a,b,t in((-1,-1,'Energized Power: basic frame'),(1,-1,'Energized Power: advanced frame')): label(x+a+.5,GY+3.12,z+b-.02,'north',t,'#ffffff',.17,False)
    for a,b,t in((-1,1,'Tech Reborn: basic frame'),(1,1,'Tech Reborn: advanced frame')): label(x+a+.5,GY+3.12,z+b+1.02,'south',t,'#ffffff',.17,False)
    # the teleporter of Energized Power in its safety ring
    x,z=190,216; g=rect(x-1,z-1,x+1,z+1); g.fill(g.m,GY,GY,'factory_blocks:hazard'); put1(x,GY+1,z,'energizedpower:teleporter[powered=false,triggered=false]','{energy:8000000L}'); label(x+.5,GY+2.5,z+.5,'north','TELEPORTER','#ffc76a',.34); label(x+.5,GY+2.32,z+.5,'north','put in a linked Teleporter Matrix and right-click','#ffffff',.2,False)
# ------------------------------------------------------------------ RFTools lab
def lab():
    """the four shield projectors with their templates, a space chamber, power cells for other dimensions"""
    GY=150; D='rftoolsdim:dimensional_pattern2_block'; BU='rftoolsbuilder:'
    for k,(z,c) in enumerate(zip((154,155,163,164),('blue','green','yellow','red'))):
        put1(217,GY+1,z,D); put1(217,GY+2,z,BU+f'shield_block{k+1}'); put1(217,GY+3,z,BU+f'{c}_shield_template_block'); label(218.03,GY+4.22,z+.5,'east',('I','II','III','IV')[k],'#7dffd0',.4)
    for z in(155,164): label(218.03,GY+4.62,z,'east','SHIELD PROJECTORS AND TEMPLATES','#7dffd0',.27)
    x,z,H=217,158,157   # H: the block below the chamber
    for a in range(3):
        for b in range(3):
            for v in range(3):
                e=(a!=1)+(b!=1)+(v!=1)
                if e==3: put1(x+a,H+1+v,z+b,BU+'space_chamber_controller')
                elif e==2: put1(x+a,H+1+v,z+b,BU+'space_chamber[facing=up]')
                else: put1(x+a,H+1+v,z+b,'air')
    put1(x+1,H+1,z+1,'moss_block'); put1(x+1,H+2,z+1,'flowering_azalea'); label(x+.09,H+.6,z+1.5,'east','SPACE CHAMBER','#7dffd0',.6); label(x+.09,H+.25,z+1.5,'east','a card stores everything inside, the builder sets it down elsewhere','#ffffff',.3,False)
    x,z=235,164
    put1(x,GY+1,z,D)
    for v,q in((2,'dimensionalcell_simple'),(3,'dimensionalcell'),(4,'dimensionalcell_advanced')):
        b='rftoolspower:'+q; put1(x,GY+v,z,b)
    label(x+.5,GY+5.35,z-.05,'north','DIMENSIONAL CELLS','#7dffd0',.32); label(x+.5,GY+5.17,z-.05,'north','one power store, tapped in every dimension','#ffffff',.18,False)
# ------------------------------------------------------------------ farm isle
def ontop(x,z,s,lo=138,hi=156,be=None):
    y=surf_(x,z,lo,hi); put1(x,y+1,z,s,be); return y+1
def yard():
    """hen house on stilts with nests and trough, kitchen garden with rich soil and sprinkler, rubber nursery, log bridge"""
    GY=146; O='oak'
    x0,x1,z0,z1=54,64,171,177; g=rect(x0,z0,x1,z1); g.fill(g.m,GY+1,GY+9,'air'); g.fill(g.m,GY,GY,Mix(('grass_block',4),('coarse_dirt',1.4),('dirt_path',.8),noise=3,seed=5)); g.fill(g.edge(),GY+1,GY+1,'oak_fence')
    put1(x1,GY+1,175,'oak_fence_gate[facing=east]')
    # the house: front (nest side) to the south, stands on four posts
    F=Fr(57,GY,172,'south') if 0 else Fr(57,GY,174,'south'); W_='spruce_planks'
    for u in(-2,2):
        for w in(0,2): F.fill(u,1,w,u,5,w,'stripped_oak_log[axis=y]')
    F.fill(-2,2,0,2,2,2,'spruce_slab[type=top]'); F.fill(-1,3,2,1,5,2,W_); F.fill(-2,3,1,-2,5,1,W_); F.fill(2,3,1,2,5,1,W_); F.fill(-1,5,0,1,5,0,W_)
    F.set(0,3,0,'mcwdoors:oak_barn_door[facing={b},half=lower,hinge=left,open=true]'); F.set(0,4,0,'mcwdoors:oak_barn_door[facing={b},half=upper,hinge=left,open=true]')
    for u in(-1,1): F.set(u,3,0,W_); F.set(u,4,0,'mcwwindows:oak_window[facing=north,part=single_m]')
    for u in(-1,0,1): F.set(u,3,1,'farmingforblockheads:chicken_nest[facing={f}]') if u else F.set(u,3,1,'air')
    F.set(-1,3,1,'farmingforblockheads:chicken_nest[facing={f}]'); F.set(1,3,1,'farmingforblockheads:chicken_nest[facing={f}]')
    for u in range(-3,4): F.set(u,6,-1,'mcwroofs:oak_roof[facing={b},half=bottom,shape=straight]'); F.set(u,6,3,'mcwroofs:oak_roof[facing={f},half=bottom,shape=straight]'); F.set(u,7,0,'mcwroofs:oak_roof[facing={b},half=bottom,shape=straight]'); F.set(u,7,2,'mcwroofs:oak_roof[facing={f},half=bottom,shape=straight]'); F.set(u,8,1,'spruce_slab[type=bottom]'); F.set(u,7,1,W_) if abs(u)<3 else None
    F.fill(-2,6,0,2,6,2,W_)
    for k in range(2): F.set(0,2-k,-1-k,'oak_stairs[facing={b},half=bottom]')
    for u in(-1,1): F.set(u,1,1,'hay_block')
    put1(61,GY+1,172,'farmingforblockheads:feeding_trough'); put1(62,GY+1,172,'farmingforblockheads:feeding_trough'); put1(62,GY,176,'water'); put1(61,GY,176,'water'); put1(60,GY+1,173,'composter[level=5]')
    for k,(x,z) in enumerate(((60,175),(62,174),(61,175),(58,176),(63,176))): ent('minecraft:chicken',x+.5,GY+1.,z+.5,'{Tags:["dcbase"],PersistenceRequired:1b,Rotation:[%df,0f]%s}'%(k*67%360,',variant:"minecraft:%s"'%('temperate','warm','cold')[k%3]))
    label(57.5,GY+5.25,175.1,'south','HEN HOUSE','#ffe9a8',.45)
    # kitchen garden: rich soil from organic compost, sprinkler, scarecrow
    x0,x1,z0,z1=57,64,179,183; g=rect(x0,z0,x1,z1); g.fill(g.m,GY+1,GY+7,'air'); g.fill(g.m,GY,GY,'farmersdelight:rich_soil_farmland[moisture=7]'); g.fill(g.edge(),GY,GY,'farmersdelight:rich_soil'); g.fill(g.edge(),GY+1,GY+1,'mcwfences:oak_picket_fence' if 'mcwfences:oak_picket_fence' in B else 'oak_fence')
    put1(x1,GY+1,181,'oak_fence_gate[facing=east]')
    C=['farmersdelight:cabbages[age=7]','farmersdelight:onions[age=7]','croptopia:strawberry_crop[age=7]','farmersdelight:tomatoes' if 0 else 'croptopia:bellpepper_crop[age=7]','croptopia:broccoli_crop[age=7]','minecraft:carrots[age=7]']
    for k,x in enumerate(range(x0+1,x1)):
        for z in range(z0+1,z1): put1(x,GY+1,z,C[k%len(C)])
    put1(60,GY,181,'water'); put1(60,GY+1,181,'farmingforblockheads:sprinkler[lit=false]'); put1(62,GY,180,'farmersdelight:rich_soil'); put1(62,GY+1,180,RA+'scarecrow[facing=east,half=lower]'); put1(62,GY+2,180,RA+'scarecrow[facing=east,half=upper]')
    for q in(0,1): put1(x0-1,GY+1,z0+q,'farmersdelight:organic_compost[composting=%d]'%(q*4)); 
    put1(x0-1,GY+1,z0+2,'farmersdelight:rich_soil'); put1(x0-1,GY+2,z0,'brown_mushroom')
    label(65.1,GY+2.4,181.5,'east','KITCHEN GARDEN','#ffe9a8',.45); label(65.1,GY+2.17,181.5,'east','rich soil needs no bone meal','#ffffff',.26,False)
    # rubber nursery below glass (the glass keeps them small)
    for x in range(53,56):
        put1(x,GY+1,185,'spruce_planks'); put1(x,GY+2,185,'techreborn:rubber_sapling[stage=0]'); put1(x,GY+3,185,'glass'); put1(x,GY+1,184,'spruce_trapdoor[facing=north,half=bottom,open=true]') if get(x,GY+1,184)==0 else None
        put1(x,GY+1,185,'dirt')
    for x in(52,56):
        for v in(1,2,3): put1(x,GY+v,185,'stripped_spruce_log[axis=y]' if v<3 else 'spruce_slab[type=bottom]')
    label(54.5,GY+3.4,184.9,'north','RUBBER TREES','#ffe9a8',.36)
    # rice bags beside the paddy, log bridge over the pond
    for k,(x,z) in enumerate(((24,194),(24,195),(25,195))):
        y=ontop(x,z,'farmersdelight:rice_bag'); (put1(x,y+1,z,'farmersdelight:rice_bag') if k==1 else None)
    bx=30; zs=[z for z in range(172,194) if 'water' in name(get(bx,surf_(bx,z,136,150)+1,z)) or 'water' in name(get(bx,surf_(bx,z,136,150)+2,z))]
    if zs:
        a,b=min(zs)-1,max(zs)+1; y=max(surf_(bx,a,136,150),surf_(bx,b,136,150))
        for z in range(a,b+1):
            for x in(bx,): put1(x,y+1,z,'mcwbridges:oak_log_bridge_middle[connection=middle_ns]'); [put1(x,y+1+v,z,'air') for v in(1,2,3)]
        print('log bridge',bx,a,b,'y',y+1)
def glass():
    """plant growth chamber of Energized Power in the glass house, on the current of the lamps"""
    x,y,z=92,148,187
    if get(x,y,z) or get(x,y+1,z): print('growth chamber: place taken',name(get(x,y,z)),name(get(x,y+1,z))); return
    put1(x,y,z,'techreborn:basic_machine_casing'); ep(x,y+1,z,'west','plant_growth_chamber',4000,((0,'minecraft:wheat_seeds',64),(6,'minecraft:farmland' if 0 else 'minecraft:dirt',1)),'fluid:{Fluid:{id:"minecraft:water",amount:8000L}}')
    label(x-.05,y+2.25,z+.5,'west','PLANT GROWTH CHAMBER','#c9ff9a',.3); label(x-.05,y+2.08,z+.5,'west','grows seeds to a harvest with water and power','#ffffff',.18,False)
# ------------------------------------------------------------------ Beacon Hill
def trail(P,w,pal,edge,lo=150,hi=166):
    """a path over the real ground (without the island object)"""
    Q=[]
    for (a,b),(c,d) in zip(P,P[1:]):
        n=int(max(abs(c-a),abs(d-b))*2)+1; Q+=[(a+(c-a)*i/n,b+(d-b)*i/n) for i in range(n+1)]
    X0,X1=int(min(q[0] for q in Q)-w-2),int(max(q[0] for q in Q)+w+2); Z0,Z1=int(min(q[1] for q in Q)-w-2),int(max(q[1] for q in Q)+w+2)
    for x in range(X0,X1+1):
        for z in range(Z0,Z1+1):
            d=min(math.hypot(x-a,z-b) for a,b in Q)
            if d>w+.9: continue
            y=surf_(x,z,lo,hi)
            if y<=lo or get(x,y+3,z) and B.get(name(get(x,y+3,z)),{}).get('full') and 'blossom' not in name(get(x,y+3,z)) and 'leaves' not in name(get(x,y+3,z)): continue
            if any(k in name(get(x,y,z)) for k in('quartz','stone_bricks','andesite','calcite','diorite')) : continue
            put1(x,y,z,pick(pal if d<=w else edge,x,y,z))
            for v in(1,2): 
                if get(x,y+v,z) and not B.get(name(get(x,y+v,z)),{}).get('full'): put1(x,y+v,z,'air')
def beacon():
    """a pyramid of the precious metals and gems of the pack; its beam marks the base from afar, the terminal at its foot serves wireless terminals in every dimension"""
    from d_citadel import PATHQ,EDGQ
    X,Z,Y=133,-52,159; GD='rechiseled:gold_block_polished'; c=circle(X,Z,8.6); d=np.hypot(c.X-X,c.Z-Z); a=np.arctan2(c.Z-Z,c.X-X)
    m=c.m; c.fill(m,Y+1,Y+22,'air'); c.fill(m,Y,Y,Mix(('smooth_quartz',4),('calcite',1.5),('polished_diorite',1),noise=3,seed=3)); c.fill(m&(d>7.7),Y,Y,'purpur_block'); c.fill(m&(d>6.1)&(d<=6.9),Y,Y,GD); c.fill(m&(np.abs(np.sin(a*4))<.13)&(d<=7.7)&(d>6.9),Y,Y,'purpur_pillar[axis=y]')
    under=Mix(('stone',4),('andesite',2),('stone_bricks',1),noise=3,seed=9)      # beyond the rim of the isle: a rock foot that tapers
    for x,z,q in zip(c.X[m].astype(int),c.Z[m].astype(int),d[m]):
        for v in range(1,2+int((8.8-q)*1.6)):
            if get(x,Y-v,z)==0: put1(x,Y-v,z,pick(under,x,Y-v,z))
    # the edge joins the lawn: a ring one lower where the ground is lower
    e=circle(X,Z,9.6); de=np.hypot(e.X-X,e.Z-Z)
    for x,z in zip(e.X[(de>8.6)&(de<=9.6)].astype(int),e.Z[(de>8.6)&(de<=9.6)].astype(int)):
        y=surf_(x,z,150,164)
        if y<Y-1 and y>150: fill(x,y,z,x,Y-1,z,'grass_block')
    R=random.Random(12)
    L=[(4,['netherite_block','rechiseled:netherite_block_decorated','rechiseled:netherite_block_bricks','rechiseled:netherite_block_smooth'],'advancednetherite:netherite_iron_block',dict(north='betterend:aeternium_block',east='betterend:terminite_block',south='betterend:thallasium_block',west='betternether:nether_ruby_block')),
       (3,['gold_block','rechiseled:gold_block_polished','rechiseled:gold_block_scales'],'advancednetherite:netherite_gold_block',{k:'additionaladditions:rose_gold_block' for k in D4}),
       (2,['emerald_block','rechiseled:emerald_block_polished','rechiseled:emerald_block_bordered_crosses'],'advancednetherite:netherite_emerald_block',{}),
       (1,['diamond_block','rechiseled:diamond_block_shiny_bordered'],'advancednetherite:netherite_diamond_block',{})]
    for k,(h,N,cor,mid_) in enumerate(L):
        y=Y+1+k; fill(X-h,y,Z-h,X+h,y,Z+h,N[0])
        for p in range(-h,h+1):
            for q in(-h,h):
                for x,z in((X+p,Z+q),(X+q,Z+p)): put1(x,y,z,cor if abs(p)==h else N[1+abs(p)%(len(N)-1)] if len(N)>1 else N[0])
        for f,(dx,dz) in D4.items():
            if f in mid_: put1(X+dx*h,y,Z+dz*h,mid_[f])
    put1(X,Y+5,Z,'beacon','{primary_effect:"minecraft:speed",secondary_effect:"minecraft:regeneration",Levels:4}'); put1(X,Y+6,Z,'magenta_stained_glass_pane')
    for a_,b_ in((-6,-6),(6,-6),(-6,6),(6,6)):
        a_,b_=round(a_*.83),round(b_*.83); x,z=X+a_,Z+b_; 
        put1(x,Y+1,z,'chiseled_quartz_block'); fill(x,Y+2,z,x,Y+4,z,'quartz_pillar[axis=y]'); put1(x,Y+5,z,GD); put1(x,Y+6,z,'magic_vibe_decorations:ametrine_crystal_lamp'); put1(x,Y+7,z,'amethyst_cluster[facing=up]')
    # storage terminal at the south foot, its cable climbs behind it
    z=Z+6; put1(X,Y+1,z,GD); put1(X,Y+2,z,'toms_storage:storage_terminal[facing=north,pos=center]'); put1(X,Y+3,z,'purpur_slab[type=bottom]')
    for v,q in((2,'rechiseled:gold_block_polished'),(1,'rechiseled:gold_block_polished'),(0,'minecraft:purpur_block')): VA.CABLES.add((X,Y+v,z-1)); VA.FRAMED[(X,Y+v,z-1)]='{id:"%s"}'%q
    VA.cable((X,Y,z-1),(X,Y-5,z-1)); put1(X,Y+3,z-1,'purpur_slab[type=bottom]')
    for s_,q in((-1,'toms_storage:wireless_terminal'),(1,'toms_storage:adv_wireless_terminal')):
        put1(X+s_,Y+1,z,'smooth_quartz'); put1(X+s_,Y+2,z,'smooth_quartz_slab[type=bottom]'); itemshow(X+s_+.5,Y+3.0,z+.5,q,.9)
    label(X+.5,Y+4.15,z+.6,'south','BEACON HILL','#ffd6ff',.8); label(X+.5,Y+3.86,z+.6,'south','sneak + right-click this terminal with an Advanced Wireless Terminal:','#ffffff',.25,False); label(X+.5,Y+3.68,z+.6,'south','the whole storage in your pocket, in every dimension','#ffffff',.25,False)
    trail([(125,-49),(118,-45.4),(111,-43.5)],1.7,PATHQ,EDGQ)
    for x,z_ in((122,-51),(116,-42)):
        y=surf_(x,z_,150,166)
        if y>150: LAMP(x,y+1,z_)
def LAMP(x,y,z): 
    from props import LAMP_Q
    LAMP_Q(x,y-1,z)
# ------------------------------------------------------------------ nether isle
GOLEM=[(2,1,-2,'s',''),(2,1,-3,'t',''),(1,1,-7,'b',''),(2,2,-3,'s',''),(2,2,-4,'t',''),(1,2,-6,'u',''),(1,2,-7,'b',''),(2,3,-4,'s',''),(2,3,-5,'b',''),(2,3,-6,'b',''),(1,3,-7,'S','south'),(0,3,-5,'b',''),(0,3,-6,'b',''),(2,4,-5,'S','in'),(2,4,-6,'S','in'),(0,4,-5,'b',''),(0,4,-6,'S','south'),(0,4,-4,'b',''),(0,5,-4,'l','')]
def altar():
    """altar of the Blackstone Golem (AdventureZ): four holders with their shards around the platform, the golem as it rises, banners of the piglins, a shadow chest.
    It wakes only in the Nether; here it is the model to copy."""
    X,Z,Y=204,52,142; PB='polished_blackstone'; R=random.Random(12)
    fill(X-5,Y+1,Z-5,X+5,Y+9,Z+5,'air'); fill(X-5,Y,Z-5,X+5,Y,Z+5,PB)
    for x in range(X-5,X+6):
        for z in range(Z-5,Z+6):
            for y in(Y-1,Y-2):
                if get(x,y,z)==0: put1(x,y,z,'blackstone')
    for x in range(X-4,X+5):
        for z in range(Z-4,Z+5):
            a,b=abs(x-X),abs(z-Z); put1(x,Y,z,'gilded_blackstone' if (a,b) in((4,4),(0,0),(2,2)) else PB if a==0 or b==0 or a==4 or b==4 else 'cracked_polished_blackstone_bricks' if R.random()<.18 else 'polished_blackstone_bricks')
    H='adventurez:chiseled_polished_blackstone_holder'
    for a,b in((0,-5),(0,5),(5,0),(-5,0)): put1(X+a,Y,Z+b,H,'{Items:[{Slot:0b,id:"adventurez:gilded_blackstone_shard",count:1}]}')
    # the golem halfway out of the ground, block for block as the altar builds it
    st='blackstone_stairs[facing=%s,half=%s,shape=straight,waterlogged=false]'
    for x,y,z,k,f in GOLEM:
        for s in((1,-1) if x else (1,)):
            q={'s':st%('north','bottom'),'t':st%('south','top'),'b':'blackstone','u':'blackstone_slab[type=top,waterlogged=false]','l':'blackstone_slab[type=bottom,waterlogged=false]','S':st%(f if f!='in' else 'west' if s>0 else 'east','bottom')}[k]; put1(X+s*x,Y+y,Z+5+z,q)
    for a in(-5,5):
        for b in(-5,5): put1(X+a,Y+1,Z+b,'chiseled_polished_blackstone'); fill(X+a,Y+2,Z+b,X+a,Y+3,Z+b,'polished_blackstone_brick_wall'); put1(X+a,Y+4,Z+b,'soul_lantern[hanging=false,waterlogged=false]')
    for a in range(-2,3):   # steps from the path
        x,z=X+a,Z-6; fill(x,Y,z,x,Y+3,z,'air'); put1(x,Y,z,'polished_blackstone_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]'); 
        if get(x,Y-1,z)==0: put1(x,Y-1,z,'blackstone')
    for s in(-1,1):
        x,z=X+4*s,Z-6; fill(x,Y,z,x+s,Y+2,z,'air'); put1(x,Y,z,'adventurez:piglin_flag[facing=%s]'%('east' if s>0 else 'west'))
    x,z=X+7,Z; y=surf_(x,z,136,150)+1; put1(x,y,z,'gilded_blackstone'); put1(x,y+1,z,'adventurez:shadow_chest[facing=west,waterlogged=false]','{Items:[%s]}'%','.join('{Slot:%db,id:"%s",count:%d}'%(k,i,c) for k,(i,c) in enumerate((('adventurez:gilded_blackstone_shard',16),('minecraft:gold_ingot',64),('minecraft:netherite_scrap',12),('minecraft:ghast_tear',24),('minecraft:blaze_rod',64),('minecraft:magma_cream',64),('minecraft:gilded_blackstone',64),('minecraft:quartz',64),('minecraft:glowstone_dust',64)))))
    for s in(-1,1): put1(x,surf_(x,z+s,136,150)+1,z+s,'polished_blackstone_stairs[facing=%s,half=bottom,shape=straight,waterlogged=false]'%('north' if s>0 else 'south'))
    label(X+.5,Y+3.1,Z-5+.1,'north','ALTAR OF THE BLACKSTONE GOLEM','#ffcf5a',.5); label(X+.5,Y+2.75,Z-5+.1,'north','a gilded shard on each of the four holders wakes it, but only in the Nether','#ffffff',.26,False)
def chalk_():
    """glowing chalk arrows in the mining hub: from the lift to the portal"""
    n=0
    for x,z,o in((51,3,2),(53,1,2),(55,0,5),(57,0,5),(59,0,1)):
        if get(x,119,z)==0 and get(x,118,z)!=0: put1(x,119,z,f'chalk:white_glow_chalk_mark[facing=up,orientation={o}]'); n+=1
    return n
# ------------------------------------------------------------------ single pieces
def bits():
    """dragon head at the gate of the End, shulker boxes, heater and hazard stripes in the machine hall, trophies"""
    # End tower: dragon heads look down from the pillars of the door
    n=0
    for x,z,r in((224,-157,4),(224,-151,4)):
        y=surf_(x,z,196,216)
        if get(x,y+1,z)==0: put1(x,y+1,z,f'dragon_head[powered=false,rotation={r}]'); n+=1
    # crypt: skull of the mutant skeleton between the trophies
    import d_crypt as C
    x,z=C.X0+4+5*3,C.Z1
    if get(x,C.FY+2,z)==0: put1(x,C.FY+1,z,'chiseled_deepslate'); put1(x,C.FY+2,z,'mutantmonsters:mutant_skeleton_skull[powered=false,rotation=0]'); n+=1
    x+=3   # and the cup of Lootr for a hundred opened treasure chests
    if get(x,C.FY+2,z)==0: put1(x,C.FY+1,z,'chiseled_deepslate'); put1(x,C.FY+2,z,'lootr:trophy[facing=north]'); n+=1
    # End tower, second floor: shulker boxes filled with the spoils of the End
    for (x,z),(lo,hi) in zip(((212,-158),(220,-158),(212,-150),(220,-150)),(('shulker_box','purple_shulker_box'),('magenta_shulker_box','shulker_box'),('purple_shulker_box','pink_shulker_box'),('shulker_box','magenta_shulker_box'))):
        for v,(q,it) in enumerate(((lo,'minecraft:chorus_fruit'),(hi,'minecraft:end_rod'))):
            if get(x,209+v,z)==0: put1(x,209+v,z,q+'[facing=up]','{Items:[%s]}'%','.join('{Slot:%db,id:"%s",count:64}'%(k,it if k%3 else 'minecraft:ender_pearl' if v else 'minecraft:shulker_shell') if k%3 or not v else '{Slot:%db,id:"minecraft:ender_pearl",count:16}'%k for k in range(9))); n+=1
    # machine hall: the heater of Iron Furnaces beside the wall of furnaces
    put1(82,136,42,'ironfurnaces:heater'); label(81.95,137.15,42.5,'west','HEATER','#ffb36b',.28); n+=1
    return n
def build(): cove(); mining(); volt(); lab(); yard(); glass(); beacon(); altar(); print('chalk arrows',chalk_()); print('single pieces',bits())
if __name__=='__main__':
    import time, sys
    t=time.time(); d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    build(); connect((-185,40,-225,-95,100,-105)); connect((100,100,-70,245,175,30)); connect((180,145,140,245,175,225)); connect((20,138,165,100,175,215)); connect((40,110,-10,80,135,30)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE',len(kit.ENT),'ENT'); np.savez_compressed('/dev/shm/show.npz',v=kit.V,s=np.array(kit.S))
