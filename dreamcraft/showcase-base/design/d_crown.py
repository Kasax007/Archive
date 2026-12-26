"""The Sun Crown on the roof of the factory: one great solar panel with a module for moonlight and one for yield feeds a glowing column of storage units.
The panel gives far more than one storage unit can take (8,192 per side and tick).  So the column is a bundle: cables in the middle and in the corners, storage units between them, each of
them touches three cables.  14 floors of 4 units are 172 contacts, that is room for 1.4 million E per tick, day and night."""
import math, kit
from kit import *
from arch import *
from rooms import *
from tech import *
CX,CZ=196,78; R0=166; LOW,HIGH=169,182       # ridge of the roof, first and last floor of the core
GOLD='rechiseled:gold_block_polished'; WHITE='minecraft:white_concrete'; GLASS='connectedglass:clear_glass_light_blue'; GLOW='minecraft:pearlescent_froglight'; PIL='minecraft:quartz_pillar[axis=y]'; BR='minecraft:quartz_bricks'
def core():
    for y in range(LOW,HIGH+1):
        for a,b in((0,0),(1,1),(1,-1),(-1,1),(-1,-1)): epwire('superconductive',(CX+a,y,CZ+b))
        for a,b in((1,0),(-1,0),(0,1),(0,-1)): su(CX+a,y,CZ+b,'down')
    for a in(-1,0,1):
        for b in(-1,0,1): epwire('superconductive',(CX+a,HIGH+1,CZ+b))
    put1(CX,HIGH+2,CZ,'energizedpower:solar_panel_7','{upgrade_module_inventory:{Items:[{Slot:0b,id:"energizedpower:energy_capacity_upgrade_module_8",count:1},{Slot:1b,id:"energizedpower:moon_light_upgrade_module_5",count:1},{Slot:2b,id:"energizedpower:energy_production_upgrade_module_8",count:1}]}}')
def shell():
    for x in range(CX-4,CX+5):
        for z in range(CZ-4,CZ+5):
            a,b=abs(x-CX),abs(z-CZ); d=math.hypot(a,b)
            if d<=4.3 and get(x,R0+1,z)==0: put1(x,R0+1,z,GOLD if 3.4<d else BR)
            if d<=3.2: put1(x,R0+2,z,GOLD if max(a,b)<=1 else GLOW if a==b==2 else BR)
    for y in range(LOW,HIGH+2):
        for a in(-2,-1,0,1,2):
            for b in(-2,2):
                for x,z in((CX+a,CZ+b),(CX+b,CZ+a)): put1(x,y,z,(GLOW if (y-LOW)%5 else GOLD) if abs(a)==2 else GOLD if y==HIGH+1 else GLASS)
    for x in range(CX-3,CX+4):
        for z in range(CZ-3,CZ+4):
            a,b=abs(x-CX),abs(z-CZ)
            if max(a,b)==3 and a+b<=4: put1(x,HIGH+1,z,GOLD)
            if 1<=max(a,b)<=2: put1(x,HIGH+2,z,GOLD if max(a,b)==2 else BR)
def crown():
    """rings and rays"""
    y0=HIGH+1
    for k in range(16):
        w=k*math.pi/8; big=k%2==0; n=7 if big else 4
        for i in range(n):
            r=3.6+i*(.55 if big else .45); x,z=round(CX+r*math.cos(w)),round(CZ+r*math.sin(w)); y=y0+i
            if get(x,y,z)==0: put1(x,y,z,GOLD if i<n-1 else GLOW)
            if i and get(x,y-1,z)==0 and big: put1(x,y-1,z,GOLD)
        if big: put1(x,y+1,z,'minecraft:end_rod[facing=up]')
    for k in range(120):
        w=k*math.pi/60; x,z=round(CX+7.6*math.cos(w)),round(CZ+7.6*math.sin(w))
        if get(x,LOW+5,z)==0: put1(x,LOW+5,z,GLOW if k%15==0 else GOLD)
    # two orbits around the core, one that shines and one of gold and white, tilted against each other
    P=tiltring(CX,LOW+6,CZ,11.4,.5,.5,WHITE,n=320); tiltring(CX,LOW+6,CZ,13.6,-.42,2.3,'connectedglass:borderless_glass_cyan',n=380)
    for i in range(0,320,40): x,y,z=[round(q) for q in P[i]]; put1(x,y,z,GLOW)
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        for i in range(3,8):
            if get(CX+a*i,LOW+5,CZ+b*i)==0: put1(CX+a*i,LOW+5,CZ+b*i,GOLD)
def build():
    shell(); core(); crown(); lay_wires()
    n=sum(1 for y in range(LOW,HIGH+1))*4; print('storage units',n,'contacts',n*3+4,'room for',(n*3+4)*8192,'E per tick; cables',len(EPW))
