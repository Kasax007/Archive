"""The star tower from inside: void creatures, infusion ritual, gate of the lost eyes, flight deck"""
import math, json
import numpy as np
import kit
from kit import *; from arch import *; from rooms import *; from tech import *; from farms import *
import d_vault as VA
from d_harvest import node, SPD, ok, _I
import d_end as E
TX,TZ=E.CX+4,E.CZ-4; Y0=E.GY; PU='purpur_block'; EB='end_stone_bricks'; PP='purpur_pillar[axis=y]'; LA='magic_vibe_decorations:ender_amethyst_crystal_lamp'; R_=5
def disc(y,r,pal): c=circle(TX,TZ,r); c.fill(c.m,y,y,pal)
def floors():
    for k in(0,12,24,36):
        y=Y0+k; c=circle(TX,TZ,5.4); c.fill(c.m,y+1,y+11,'air'); c.fill(c.m,y,y,PU); c.fill(circle(TX,TZ,5.4).edge() if 0 else c.edge(),y,y,'betterend:violecite_tiles'); c2=circle(TX,TZ,2.4); c2.fill(c2.edge(),y,y,LA); c2.fill(c2.m&~c2.edge(),y,y,'betterend:violecite_tiles')
        # light: crystal ring under the ceiling
        for a in range(8):
            A=(a)*math.pi/4; x,z=round(TX+math.cos(A)*5),round(TZ+math.sin(A)*5); put1(x,y+11,z,LA) if get(x,y+11,z)==0 else None
            x,z=round(TX+math.cos(A)*5.4),round(TZ+math.sin(A)*5.4)
        put1(TX,y+11,TZ,'end_rod[facing=down]') if k<36 else None
    for k in(0,12,24,36): put1(TX+4,Y0+k,TZ,'elevatorid:elevator_magenta'); [put1(TX+4,Y0+k+v,TZ,'air') for v in(1,2,3)]
    # the crown above the last floor is reached the same way
    top=max((y for y in range(Y0+37,Y0+56) if name(get(TX+4,y,TZ))!='minecraft:air'),default=Y0+48)
    return top
def door():
    """portal on the south side"""
    for v in range(1,7):
        for u in range(-2,3):
            for q in(5,6,7,8):
                z=TZ+q; a=abs(u); 
                if a==2 or v>4-(a==1)+1: 
                    if q>=6: put1(TX+u,Y0+v,z,PP if a==2 else 'betterend:violecite_tiles') if v<6 or a<2 else None
                else: put1(TX+u,Y0+v,z,'air')
    for u in(-1,0,1):
        for q in(5,6,7,8): put1(TX+u,Y0,TZ+q,PU)
    put1(TX,Y0+6,TZ+8,LA); text(TX+.5,Y0+6.9,TZ+9.05,'south','STAR TOWER','#e6b3ff',1.2)
def creatures():
    F='end_farm'; K=SPD+('loot_enhancement',)
    L=[(F,'enderman',['ender_pearl'],K),(F,'shulker',['shulker_shell'],K),(F,'endermite',['chorus_fruit'],K)]
    for x in range(TX-4,TX+5): fill(x,Y0+1,TZ-5,x,Y0+5,TZ-5,EB)
    c=farmrow(TX-3,Y0,TZ-4,'south','east',L,wood='warped',lamp=LA,top='betterend:violecite_tiles',post=PP,col='#d9a6ff',cap=.45)
    text(TX+.5,Y0+6.2,TZ-3.4,'south','VOID CREATURES','#e6b3ff',.9)
    for sd in(-1,1): 
        put1(TX+sd*4,Y0+1,TZ-2,'ender_chest[facing=%s]'%('east' if sd<0 else 'west')) if sd<0 else None
    return c
def ritual():
    """infusion: a pedestal in the middle, eight around it"""
    y=Y0+12; put1(TX,y+1,TZ,'betterend:infusion_pedestal') 
    for k,(dx,dz) in enumerate(((0,3),(2,2),(3,0),(2,-2),(0,-3),(-2,-2),(-3,0),(-2,2))): put1(TX+dx,y+1,TZ+dz,'betterend:quartz_pedestal' if k%2 else 'betterend:purple_pedestal')
    put1(TX,y+11,TZ,'air')
    for a in range(8):
        A=(a+.5)*math.pi/4; x,z=round(TX+math.cos(A)*4.6),round(TZ+math.sin(A)*4.6)
        if get(x,y+1,z)==0: put1(x,y+1,z,'betterend:smaragdant_crystal' if a%2 else 'amethyst_block'); put1(x,y+2,z,'betterend:smaragdant_crystal_shard[facing=up]' if 'betterend:smaragdant_crystal_shard' in B and 'facing' in B['betterend:smaragdant_crystal_shard']['p'] else 'amethyst_cluster[facing=up]')
    text(TX+.5,y+4.2,TZ-3.6,'south','INFUSION RITUAL','#a6ffe6',1.); 
    for i,(dx,dz) in zip(ok(['betterend:crystal_shards','betterend:ender_dust','betterend:amber_gem','betterend:raw_amber','betterend:ender_shard','betterend:aeternium_ingot','betterend:terminite_ingot','betterend:thallasium_ingot'])[:8],((0,3),(2,2),(3,0),(2,-2),(0,-3),(-2,-2),(-3,0),(-2,2))): itemshow(TX+.5+dx,y+2.45,TZ+.5+dz,mid(i),.45)
    itemshow(TX+.5,y+2.7,TZ+.5,'minecraft:nether_star' if 'betterend:eternal_crystal' not in _I else 'betterend:eternal_crystal',.8)
def gate():
    """the lost eyes in their frames; the gate itself stays shut"""
    y=Y0+24; eyes=[i for i in _I if i.startswith('endrem:') and i.endswith('_eye')]; eyes=sorted(eyes)
    c=circle(TX,TZ,2.4); c.fill(c.m,y,y,'black_concrete')
    for d in range(-1,2):
        for (x,z,f) in((TX+d,TZ-2,'south'),(TX+d,TZ+2,'north'),(TX-2,TZ+d,'east'),(TX+2,TZ+d,'west')): put1(x,y,z,st('endrem:ancient_portal_frame',**{k:v for k,v in dict(facing=f,eye='true').items() if k in B['endrem:ancient_portal_frame']['p']}))
    for x in(-2,2):
        for z in(-2,2): put1(TX+x,y,TZ+z,PU)
    n=len(eyes)
    for k,e in enumerate(eyes[:16]):
        A=math.pi*2*k/max(1,min(16,n)); itemshow(TX+.5+math.cos(A)*3.9,y+2.2+.25*(k%2),TZ+.5+math.sin(A)*3.9,e,.6)
    text(TX+.5,y+4.6,TZ-3.6,'south','GATE OF THE LOST EYES','#ffd6ff',.8)
def deck():
    y=Y0+36
    for a in range(8):
        A=(a+.5)*math.pi/4; x,z=round(TX+math.cos(A)*4.6),round(TZ+math.sin(A)*4.6); 
        if get(x,y+1,z)==0: put1(x,y+1,z,'chiseled_quartz_block' if a%2 else 'purpur_pillar[axis=y]')
    stand(TX-2,y+1,TZ-3,'south',None); kit.ENT.pop(); 
    ent('minecraft:armor_stand',TX+.5,y+1,TZ-2.5,'{Tags:["dcbase"],ShowArms:1b,NoBasePlate:1b,Invulnerable:1b,NoGravity:1b,Rotation:[0f,0f],equipment:{chest:{id:"minecraft:elytra",count:1},head:{id:"minecraft:dragon_head",count:1}}}')
    full4(TX-3,y+1,TZ-3,'south',['firework_rocket','elytra'][:1],1024,'warped'); put1(TX+3,y+1,TZ-3,'crafting_table'); text(TX+.5,y+4.,TZ-3.6,'south','FLIGHT DECK','#ffffff',.9)
def cables(c):
    VA.cable((c[0],c[1]-1,c[2]),(c[0],Y0-2,c[2]),(TX,Y0-2,c[2]),(TX,Y0-2,TZ+9))
def build(): t=floors(); door(); c=creatures(); ritual(); gate(); deck(); cables(c); return t
if __name__=='__main__':
    import time
    t=time.time(); d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    WIRES.clear(); VA.CABLES.clear(); print('crown',build()); lay_wires(); VA.lay_cables(); connect((205,190,-165,228,250,-140)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE',len(VA.CABLES),'cables'); np.savez_compressed('/dev/shm/void.npz',v=kit.V,s=np.array(kit.S))
