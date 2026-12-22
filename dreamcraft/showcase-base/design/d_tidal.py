"""Coral Cove at work: a third dome with ocean farms, fishing stations at the raft, diving locker, lift to the balloon station"""
import math
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from rooms import *; from tech import *; from farms import *
import d_vault as VA
from d_harvest import node, SPD, ok, _I
import d_beach as BC
RA='raft:'; CX,CZ,SEA=BC.CX,BC.CZ,BC.SEA; FL=52; DX,DZ=CX+13,CZ-21; TX,TZ=CX-2,CZ-2; GT=RA+'glowing_tidestone'
TB=Mix((RA+'tidestone_bricks',5),(RA+'mossy_tidestone_bricks',1.5),(RA+'cracked_tidestone_bricks',1),noise=3,seed=26)
def water(i): return S[i].startswith('minecraft:water')
def farmdome():
    BC.dome2(DX,DZ,FL,8,8,RA+'sanctum_glass',RA+'tidestone_pillar[axis=y]',TB); L_=[(p[0],p[2]) for p in line3((TX,0,TZ),(DX,0,DZ),.4)]
    for (x,z) in L_:   # glass tunnel from the sanctum
        if math.hypot(x-TX,z-TZ)<8.5 or math.hypot(x-DX,z-DZ)<7.5: continue
        for u in range(-3,4):
            for v in range(0,6):
                for w in range(-3,4):
                    d=math.hypot(u,w); qx,qz=round(x+u),round(z+w); k=get(qx,FL+v,qz)
                    if v==0 and d<=2.4: put1(qx,FL,qz,RA+'polished_coral_stone')
                    elif d<=1.6 and v<=3: put1(qx,FL+v,qz,'air')
                    elif d<=2.6 and v<=4 and (water(k) or 'coral' in S[k]): put1(qx,FL+v,qz,RA+'aqua_sea_glass')
    for (x,z) in L_:   # openings in both shells
        for (cx,cz,r) in((TX,TZ,9),(DX,DZ,8)):
            q=math.hypot(x-cx,z-cz)
            if r-2.2<=q<=r+1.6:
                for u in range(-1,2):
                    for w in range(-1,2):
                        for v in(1,2,3): put1(round(x+u),FL+v,round(z+w),'air')
                        put1(round(x+u),FL,round(z+w),RA+'polished_coral_stone')
    c=circle(DX,DZ,8.6); g=circle(DX,DZ,6.2); g.fill(g.edge(),FL,FL,GT); g=circle(DX,DZ,3); g.fill(g.m,FL,FL,RA+'polished_coral_stone')
    F='ocean_farm'; K=SPD+('loot_enhancement',)
    L=[(F,'cod',['cod','bone_meal'],K),(F,'salmon',['salmon'],K),(F,'squid',['ink_sac'],K),(F,'guardian',['prismarine_shard','prismarine_crystals'],K)]
    q=farmrow(DX-4,FL,DZ-4,'south','east',L,wood='warped',lamp=GT,top=RA+'polished_coral_stone',post=RA+'tidestone_pillar[axis=y]',col='#9df1ff',cap=.42)
    text(DX+.5,FL+6.,DZ-3.4,'south','OPEN SEA FARM','#9df1ff',.8)
    # an aquarium bench opposite
    for k,i in enumerate(('aquarium','barrel_tank','aquarium')):
        n=RA+i
        if n in B: put1(DX-2+2*k,FL+1,DZ+5,st(n,**({'facing':'north'} if 'facing' in B[n]['p'] else {})))
    return q
def locker():
    """diving gear next to the lab"""
    A=[('raft:diving','raft:harpoon' if 'raft:harpoon' in _I else 'minecraft:trident'),('raft:titanium','minecraft:trident'),('raft:explorer','raft:titanium_sword' if 'raft:titanium_sword' in _I else 'minecraft:spyglass'),('raft:shell',None)]
    for (a,w),(dx,dz,l) in zip(A,((-3,-6,'south'),(3,-6,'south'),(-6,3,'east'),(6,3,'west'))):
        x,z=TX+dx,TZ+dz; put1(x,FL+1,z,RA+'polished_coral_stone'); P=[a+s for s in('_helmet','_chestplate','_leggings','_boots')]; robot_=[p if p in _I else None for p in P]; stand(x,FL+2,z,l,robot_,w)
def fishery():
    """three fishing stations on a platform beside the raft; the catch goes up into the shelf, junk into the bin, the shelf hangs on the network"""
    X,Z=CX+11,CZ+26; y=SEA+1; D=RA+'driftwood_planks'
    f=rect(X-4,Z-3,X+5,Z+3); f.fill(f.m,y,y+7,'air'); f.fill(f.m,y-1,y-1,Mix((D,4),(RA+'weathered_planks',2),noise=2,seed=8)); f.fill(f.edge(),y-1,y-1,RA+'driftwood_log[axis=z]')
    for a in(-4,5):
        for b in(-3,3):
            for v in range(-7,4): put1(X+a,y+v,Z+b,RA+'driftwood_log[axis=y]')
    for v,(a,b) in enumerate(((5,4),(4,3),(2,2),(1,0))): fill(X-a,y+4+v,Z-b,X+a+1,y+4+v,Z+b,RA+'palm_thatch')
    fill(X-3,y+4,Z-2,X+4,y+4,Z+2,'air'); fill(X-2,y+5,Z-1,X+3,y+5,Z+1,'air')
    wx=X-4; L=[['cod','salmon','pufferfish','tropical_fish'],['nautilus_shell','lily_pad','string','stick'],['bone','ink_sac','leather','bowl']]
    for k,dz in enumerate((-2,0,2)):
        z=Z+dz; bin_='south' if dz<2 else 'north'; io={s:{'up':'out',bin_:'out'} for s in range(6)}
        tr(wx,y,z,'west','fishing_station',1000,(),io,7); full4(wx,y+1,z,'east',L[k],512,'jungle'); put1(wx,y+2,z,RA+'palm_thatch_slab[type=bottom]'); 
        for q in(y-1,): put1(wx-1,q,z,'water[level=0]') if get(wx-1,q,z)==0 else None
    for dz in(-1,1): put1(wx,y,Z+dz,'trashcans:item_trash_can')
    ctrl(wx,y+1,Z-1,'east'); put1(wx,y+1,Z+1,'storagedrawers:jungle_trim'); put1(wx,y+2,Z-1,RA+'hurricane_lantern[hanging=false,lit=true]'); put1(wx,y+2,Z+1,RA+'hurricane_lantern[hanging=false,lit=true]')
    # the shelf's line runs over the lintel to the mooring line of the balloon station
    put1(wx-1,y+1,Z-1,'toms_storage:inventory_cable_connector[facing=east]'); mx,mz=X+4,Z+3; VA.cable((wx-1,y+1,Z-2),(wx-1,y-2,Z-2)); VA.CABLES.add((wx-1,y+1,Z-2)); VA.cable((wx-1,y-2,Z-2),(mx,y-2,Z-2)); VA.cable((mx,y-2,Z-2),(mx,y-2,mz+1))
    node(X+4,y,Z-2,'down'); C='{id:"raft:driftwood_planks"}'; wire('insulated_copper',(X+4,y-1,Z-2),(X+4,y-1,Z),(wx,y-1,Z),cover=C); wire('insulated_copper',(wx,y-1,Z-2),(wx,y-1,Z+2),cover=C)
    for (a,b,q) in((3,2,'supply_barrel'),(2,2,'fish_trophy' if 0 else 'wooden_crate'),(4,2,'wicker_basket'),(1,-2,'fishing_net'),(2,-2,'deck_chair')):
        n=RA+q
        if n in B and get(X+a,y,Z+b)==0: put1(X+a,y,Z+b,st(n,**({'facing':'west'} if 'facing' in B[n]['p'] else {})))
    text(wx+.98,y+2.75,Z+.5,'east','FISHERY','#9df1ff',.8); return (mx,mz+1)
def mooring(q,m):
    """the line that ties the balloon station to the cove carries the goods up to the bridges"""
    x,z=m; VA.cable((x,166,z),(x,47,z)); VA.cable((x,47,z),(x,47,q[2])); VA.cable((x,47,q[2]),(q[0],47,q[2])); VA.cable((q[0],47,q[2]),(q[0],q[1]-1,q[2])); return (x,166,z)
def lift():
    """light blue lift: beach <-> balloon station"""
    x,z=-150,-128; y=surf(x,z,SEA-2,110); f=circle(x,z,3.4); f.fill(f.m,y+1,y+7,'air'); f.fill(f.m,y,y,RA+'polished_coral_stone'); f.fill(f.edge(),y,y,RA+'coral_stone_bricks'); f.fill(f.m,y-3,y-1,RA+'coral_stone'); put1(x,y,z,'elevatorid:elevator_light_blue')
    for a in range(4):
        px,pz=round(x+math.cos(a*math.pi/2+.785)*3),round(z+math.sin(a*math.pi/2+.785)*3); [put1(px,y+v,pz,RA+'palm_log[axis=y]') for v in(1,2,3)]; put1(px,y+4,pz,RA+'raft_lantern' if RA+'raft_lantern' in B else GT)
    text(x+.5,y+3.4,z+.5,'south','TO THE BALLOON STATION','#bff3ff',.55); return y
def build():
    q=farmdome(); locker(); m=fishery(); lift(); return mooring(q,m)
if __name__=='__main__':
    import time
    t=time.time(); d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    WIRES.clear(); VA.CABLES.clear(); print(build()); lay_wires(); VA.lay_cables(); connect((-200,40,-215,-120,75,-130)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE',len(VA.CABLES),'cables'); np.savez_compressed('/dev/shm/tidal.npz',v=kit.V,s=np.array(kit.S))
