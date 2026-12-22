"""The vault under the citadel: storage core, drawer walls by theme, rainbow gallery, treasuries, lobbies below the towers"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from rooms import *
import stock
from d_citadel import CX,CZ,PL
VY=140; F1=VY+1; GAL=148; R=21; GD='rechiseled:gold_block_polished'; CAB='toms_storage:inventory_cable'
DW=Mix(('deepslate_tiles',6),('deepslate_bricks',2),('cracked_deepslate_tiles',.8),('chisel:tiles_medium/deepslate',1.5),noise=4,seed=41,jit=.6)
VIO='magic_vibe_decorations:ender_amethyst_crystal_lamp'; CIT='magic_vibe_decorations:citrine_crystal_lamp'; PANE='purple_stained_glass_pane'
SIDE={'north':(0,-1),'east':(1,0),'south':(0,1),'west':(-1,0)}
DIA=dict(NE=(1,-1),NW=(-1,-1),SE=(1,1),SW=(-1,1))
CABLES=set()
LOCAL=set()   # cells of small networks of their own (never joined to the trunk)
FRAMED={}   # cable cells that look like another block: cell -> block state as data, e.g. {id:"minecraft:stone"}
def cable(*P):
    """straight cable runs between the points (axis by axis)"""
    for (a,b,c),(d,e,f) in zip(P,P[1:]):
        x,y,z=a,b,c; CABLES.add((x,y,z))
        for tx,ty,tz in((d,b,c),(d,b,f),(d,e,f)):
            while(x,y,z)!=(tx,ty,tz): x+=int(np.sign(tx-x)); y+=int(np.sign(ty-y)); z+=int(np.sign(tz-z)); CABLES.add((x,y,z))
def lay_cables(framed='toms_storage:inventory_cable'):
    for x,y,z in CABLES:
        n=name(get(x,y,z))
        if n.startswith('toms_storage:') and n not in('toms_storage:inventory_cable','toms_storage:inventory_cable_framed'): continue
        wet=n in('minecraft:water','minecraft:seagrass','minecraft:tall_seagrass','minecraft:kelp','minecraft:kelp_plant','minecraft:bubble_column')
        p={d:'true' if (x+dx,y+dy,z+dz) in CABLES or (name(get(x+dx,y+dy,z+dz)).startswith('toms_storage:') and not name(get(x+dx,y+dy,z+dz)).endswith('trim')) else 'false' for d,(dx,dy,dz) in dict(north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0),up=(0,1,0),down=(0,-1,0)).items()}
        if (x,y,z) in FRAMED: put1(x,y,z,st('toms_storage:inventory_cable_framed',**p),'{block:%s}'%FRAMED[(x,y,z)]); continue
        put1(x,y,z,st(framed,waterlogged='true' if wet else 'false',**{k:v for k,v in p.items() if k in B['toms_storage:inventory_cable']['p']}))
def floorpat(x,y,z):
    dx=x-CX; dz=z-CZ; r=np.hypot(dx,dz); a=np.arctan2(dz,dx); u=((a/(2*math.pi)*8)%1); q=np.minimum(u,1-u)*2*math.pi/8*np.maximum(r,.1); out=np.where(((x-CX)%4==0)|((z-CZ)%4==0),sid('polished_blackstone'),sid('chisel:mosaic/deepslate'))
    out=np.where((np.abs(r-13.4)<.6)|(np.abs(r-17.4)<.5),sid('purpur_block'),out); out=np.where((r>5.2)&(r<9.6)&(q>1.6),sid('purple_stained_glass'),out)
    out=np.where(q<1.55,sid(GD),out); out=np.where(q<.75,sid('chisel:mosaic/purpur'),out); out=np.where((np.abs(r-9.6)<.6)|(np.abs(r-4.9)<.6),sid(GD),out); out=np.where((np.abs(r-13.4)<.6)&(q<.9),sid(CIT),out); out=np.where(r<4.3,sid('polished_blackstone'),out); return out.astype(np.uint16)
def shell():
    o=octagon(CX,CZ,R); outer=o.grow(3)&~o.m; o.fill(outer,VY-1,PL-8,DW); o.fill(o.grow(3),VY-2,VY-1,'deepslate_tiles'); o.fill(o.m,VY,VY,floorpat)
    g=G(o.x[0],VY-1,o.z[0],o.x[-1],VY-1,o.z[-1]); r=np.hypot(g.x-CX,g.z-CZ); put(g,np.broadcast_to((r>4)&(r<10.4),g.v.shape),'pearlescent_froglight[axis=y]')
    g=G(o.x[0],F1,o.z[0],o.x[-1],PL-1,o.z[-1]); r=np.hypot(g.x-CX,g.z-CZ); H=155.4+7*np.sqrt(np.clip(1-(r/22.6)**2,0,1)); m=np.broadcast_to(o.m[None],g.v.shape); out=np.broadcast_to(o.grow(1)[None],g.v.shape)
    put(g,m&(g.y<=H),'air'); a=np.arctan2(g.z-CZ,g.x-CX); u=((a/(2*math.pi)*8+.5)%1); q=np.minimum(u,1-u)*2*math.pi/8*r; ce=out&(g.y>H)&(g.y<=H+2.2)&(g.y<PL-1)
    sky=Grad(lambda x,y,z:1-np.hypot(x-CX,z-CZ)/22,'black_concrete','blue_concrete','blue_concrete','purple_concrete','magenta_concrete',dither=.1,seed=9); put(g,ce,sky)
    s=rnd(np.arange(g.b[0],g.b[3]+1)[None,None,:]+0*g.v.astype(np.int64),0*g.v.astype(np.int64)+np.arange(g.b[1],g.b[4]+1)[:,None,None],0*g.v.astype(np.int64)+np.arange(g.b[2],g.b[5]+1)[None,:,None],77); put(g,ce&(s<.045),'sea_lantern'); put(g,ce&(s>.985),'pearlescent_froglight[axis=y]'); put(g,ce&(q<.8),GD)
    # the shaft up to the oculus
    g=G(CX-6,F1+10,CZ-6,CX+6,PL-1,CZ+6); r=np.hypot(g.x-CX,g.z-CZ); H=155.4+7*np.sqrt(np.clip(1-(r/22.6)**2,0,1)); put(g,np.broadcast_to(r<=3.6,g.v.shape)&(g.y>H-1),'air'); put(g,(r>3.6)&(r<=4.9)&(g.y>H)&(g.y<PL-1),GD); put(g,(r>3.6)&(r<=4.9)&(g.y>H)&(g.y==PL-2),'purpur_block')
def gallery():
    o=octagon(CX,CZ,R); i=octagon(CX,CZ,16.6); mi=np.zeros_like(o.m)
    for a in range(i.m.shape[0]):
        for b in range(i.m.shape[1]):
            if i.m[a,b]: mi[i.z[a]-o.z[0],i.x[b]-o.x[0]]=True
    ring=o.m&~mi; e=ring&~(~np.pad(~mi,0)) ; P=np.pad(mi,1); near=P[2:,1:-1]|P[:-2,1:-1]|P[1:-1,2:]|P[1:-1,:-2]|P[2:,2:]|P[:-2,2:]|P[2:,:-2]|P[:-2,:-2]; edge=ring&near; wall=np.pad(~o.m,1)
    o.fill(ring,GAL,GAL,Mix(('polished_blackstone_bricks',3),('chisel:mosaic/deepslate',2),noise=3,seed=4)); o.fill(ring&((o.X+o.Z)%5==0)&~edge,GAL,GAL,VIO); o.fill(edge,GAL,GAL,GD); o.fill(edge,GAL-1,GAL-1,'purpur_block'); o.fill(edge,GAL+1,GAL+1,PANE); o.fill(edge&((o.X-CX)%4==0)&((o.Z-CZ)%4==0),GAL+1,GAL+1,GD)
    # inner ring with four bridges, stairs and columns
    c=circle(CX,CZ,9.2); d=np.hypot(c.X-CX,c.Z-CZ); ring2=(d>5.4)&(d<=9.4); e2=c.edge(ring2); c.fill(ring2,GAL,GAL,'chisel:mosaic/quartz'); c.fill(e2,GAL,GAL,GD); c.fill(ring2&~e2&(np.abs(d-7.4)<.5),GAL,GAL,'chisel:mosaic/purpur'); c.fill(e2,GAL+1,GAL+1,PANE); c.fill(ring2&~e2,GAL-1,GAL-1,'purpur_slab[type=top]')
    for k in range(8):
        a=(k+.5)*math.pi/4; x,z=round(CX+math.cos(a)*7.6),round(CZ+math.sin(a)*7.6); fill(x,F1,z,x,GAL-1,z,'quartz_pillar[axis=y]'); put1(x,F1,z,GD); put1(x,GAL-1,z,GD); put1(x,GAL-4,z,VIO)
    for f,(dx,dz) in SIDE.items():
        for s in range(8,18):
            for l in range(-2,3):
                x,z=CX+dx*s+dz*l,CZ+dz*s+dx*l
                if abs(l)==2: put1(x,GAL,z,GD); put1(x,GAL+1,z,PANE)
                else: put1(x,GAL,z,'purple_stained_glass' if l else 'chisel:mosaic/purpur'); put1(x,GAL+1,z,'air')
        for s in(8,9,16,17):
            for l in(-1,0,1): put1(CX+dx*s+dz*l,GAL+1,CZ+dz*s+dx*l,'air')
    for a0 in(-math.pi/4+.12,3*math.pi/4+.12):
        sweep(CX,CZ,9.6,12.6,a0,a0+1.52,VY,GAL,'smooth_quartz','smooth_quartz_slab',GD,PANE,under='purpur_block')
        # landing
        f=circle(CX,CZ,13); d=np.hypot(f.X-CX,f.Z-CZ); a=(np.arctan2(f.Z-CZ,f.X-CX)-a0-1.52)%(2*math.pi); m=(d>=9.25)&(d<=12.95)&(a<.36); f.fill(m,GAL,GAL,GD); f.fill(m&(d<12)&(a<.27),GAL,GAL,'smooth_quartz'); f.fill(m,GAL+1,GAL+3,'air'); f.fill(m&((d>12)|(a>.27)),GAL+1,GAL+1,PANE)
        c.fill((d2:=np.hypot(c.X-CX,c.Z-CZ))*0+((d2>8.3)&(d2<=9.4)&(((np.arctan2(c.Z-CZ,c.X-CX)-a0-1.52)%(2*math.pi))<.27))>0,GAL+1,GAL+1,'air')
def core():
    c=circle(CX,CZ,4.3); c.fill(c.m,F1,F1,'polished_blackstone'); 
    b=circle(CX,CZ,3.4); 
    for f,(dx,dz) in SIDE.items():
        for l in(-1,0,1):
            x,z=CX+dx*3+dz*l,CZ+dz*3+dx*l; put1(x,F1,z,GD); put1(x,F1+1,z,f'toms_storage:{"crafting_terminal" if l==0 else "storage_terminal"}[facing={OPP[f]},pos=center]'); put1(x,F1+2,z,GD if l==0 else 'purpur_slab[type=bottom]')
            q=(CX+dx*4+dz*l,F1,CZ+dz*4+dx*l); put1(*q,dirs('purpur_stairs[facing={b},half=bottom]',f)); cable((CX,F1+1,CZ),(CX+dx*2+dz*l,F1+1,CZ+dz*2+dx*l))
    for dx in(-1,1):
        for dz in(-1,1):
            for q in((2,2),(3,2),(2,3)): x,z=CX+dx*q[0],CZ+dz*q[1]; put1(x,F1,z,GD); put1(x,F1+1,z,'purpur_pillar[axis=y]' if q!=(2,2) else GD); put1(x,F1+2,z,VIO if q==(2,2) else GD)
    c=circle(CX,CZ,2.4); c.fill(c.m,F1+2,F1+2,GD); cable((CX,VY-1,CZ),(CX,F1+1,CZ)); 
    # the heart: a glass column with a star sphere and two tilted rings
    for y in range(F1+3,PL-1):
        c=circle(CX,CZ,1.0); c.fill(c.m,y,y,'magenta_stained_glass'); put1(CX,y,CZ,'pearlescent_froglight[axis=y]')
    yy=153; g=G(CX-4,yy-4,CZ-4,CX+4,yy+4,CZ+4); r=np.sqrt((g.x-CX)**2+(g.y-yy)**2+(g.z-CZ)**2); put(g,r<=3.3,'purple_stained_glass'); put(g,r<=2.4,'pearlescent_froglight[axis=y]')
    tiltring(CX,yy,CZ,4.9,.42,.3,GD)
CAP={'north':('BUILDING BLOCKS','#ffd76a'),'east':('ORES & METALS','#7de8ff'),'south':('FOOD & FARMING','#b7f07a'),'west':('MOBS & MAGIC','#ff9be8')}
WOOD={'north':'oak','east':'warped','south':'cherry','west':'crimson'}
def count(R_): return lambda it:int(R_.choice((512,768,1024,1536,2048,3072,4096))*(1 if 'block' not in it else .5))+R_.randrange(64)
def wallcell(f,l,d): dx,dz=SIDE[f]; return CX+dx*d+dz*l*(-1 if f in('north','south') else 1)*(1 if f in('north','west') else 1),CZ+dz*d+dx*l
def walls():
    lists={'north':stock.building(),'east':stock.ores(),'south':stock.food(),'west':stock.mobs()}
    for f in SIDE:
        inn=OPP[f]; R_=random.Random(len(f)*7); c=count(R_); it=iter(lists[f]); cols=[l for l in range(-7,8) if f!='south' or abs(l)>=4]; ctl=[(0,1)] if f!='south' else [(-6,1),(6,1)]
        for l in(-8,8)+((-3,3) if f=='south' else ()):
            x,z=wallcell(f,l,R+(0 if abs(l)==8 else 0)); fill(x,F1,z,x,GAL-1,z,'purpur_pillar[axis=y]'); put1(x,F1,z,GD); put1(x,GAL-1,z,GD); put1(x,F1+3,z,CIT)
        for row,(y,n) in enumerate(((142,2),(143,1),(144,1),(145,2),(146,4))):
            for l in cols:
                x,z=wallcell(f,l,R+1)
                if (l,row) in ctl: put1(x,y,z,f'storagedrawers:controller[facing={inn}]'); continue
                s,b=drawers(WOOD[f],n,[next(it,None) for _ in range(n)],c,f=inn); put1(x,y,z,s,b)
        for l in cols: x,z=wallcell(f,l,R+1); put1(x,F1,z,VIO if l%3==0 else GD); put1(x,GAL-1,z,'purpur_block')
        for l,row in ctl:
            y=142+row; x,z=wallcell(f,l,R+2); put1(x,y,z,f'toms_storage:inventory_cable_connector[facing={inn}]'); ax,az=wallcell(f,l,R+3); cable((x,y,z),(ax,y,az),(ax,VY-1,az)); dx,dz=SIDE[f]; cable((ax,VY-1,az),*( ((CX,VY-1,az),(CX,VY-1,CZ)) if dz else ((ax,VY-1,CZ),(CX,VY-1,CZ))))
        x,z=wallcell(f,0,R-.4); text(x+.5 if SIDE[f][0]==0 else (CX+SIDE[f][0]*(R-.45)+.5),GAL-1.15 if f!='south' else GAL-1.1,z+.5 if SIDE[f][1]==0 else CZ+SIDE[f][1]*(R-.45)+.5,inn,CAP[f][0],CAP[f][1],2.)
def unit(kind,item,n): return '{unitType:"%s",storedStack:{id:"%s",count:64},storedQuantity:%d}'%(kind,item,n)
def tank(kind,fluid,n): return '{unitType:"%s",TankStorage:{fluid:{fluid:"%s"},amount:{value:%dL}}}'%(kind,fluid,n*81000)
UNIT=[unit('CRUDE','minecraft:cobblestone',1800),unit('BASIC','minecraft:dirt',7000),unit('ADVANCED','minecraft:cobbled_deepslate',30000),unit('INDUSTRIAL','minecraft:netherrack',60000),unit('QUANTUM','minecraft:stone',250000),tank('BASIC','minecraft:water',20),tank('ADVANCED','minecraft:lava',50),tank('INDUSTRIAL','techreborn:diesel',90),tank('QUANTUM','techreborn:deuterium',800)]
def upper():
    """gallery walls: rainbow, machine storage, chests, cabinets"""
    R_=random.Random(5); c=count(R_); rows=stock.rainbow(); f='north'; inn='south'; sp=[-8,-7,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,7,8]
    for l in range(-9,10):
        for v in range(1,6): x,z=wallcell(f,l,R+1); put1(x,GAL+v,z,DW.i[0])
    for k,l in enumerate(sp):
        for v,row in enumerate(rows[:4]): x,z=wallcell(f,l,R+1); s,b=drawers('dark_oak',1,[row[k]],c,f=inn); put1(x,GAL+2+v,z,s,b)
        x,z=wallcell(f,l,R+1); put1(x,GAL+1,z,GD); put1(x,GAL+6,z,GD)
    for v in range(1,7): x,z=wallcell(f,0,R+1); put1(x,GAL+v,z,'storagedrawers:controller[facing=south]' if v==3 else 'storagedrawers:dark_oak_trim' if v in(2,4,5) else CIT)
    x,z=wallcell(f,0,R+2); put1(x,GAL+3,z,'toms_storage:inventory_cable_connector[facing=south]'); ax,az=wallcell(f,0,R+3); cable((x,GAL+3,z),(ax,GAL+3,az),(ax,VY-1,az))
    # east: Tech Reborn storage and tank units, silos; south: iron chests; west: filing cabinets and book walls
    f='east'; inn='west'
    U=['crude','basic','advanced','industrial','quantum']; K=[f'techreborn:{u}_storage_unit' for u in U]+[f'techreborn:{u}_tank_unit' for u in U[1:]]
    for i,l in enumerate(range(-8,9,2)):
        x,z=wallcell(f,l,R+1); put1(x,GAL+1,z,GD); put1(x,GAL+2,z,st(K[i],facing=inn) if 'facing' in B[K[i]]['p'] else K[i],UNIT[i]); put1(x,GAL+3,z,'factory_blocks:circuit'); 
        s=('energizedpower:item_silo_'+['tiny','small','medium','large','giant'][i%5]) if i<5 else ('energizedpower:fluid_tank_'+['small','medium','large','large'][i-5]); put1(x,GAL+4,z,st(s,facing=inn) if 'facing' in B[s]['p'] else s); put1(x,GAL+5,z,VIO)
        x,z=wallcell(f,l+1,R+1) if l<8 else (None,None)
        if x is not None: fill(x,GAL+1,z,x,GAL+5,z,'purpur_pillar[axis=y]')
    f='south'; inn='north'; CH=['iron','gold','diamond','netherite','safe']; 
    for i,l in enumerate([-8,-7,-6,-5,-4,4,5,6,7,8]):
        x,z=wallcell(f,l,R+1)
        for v in range(1,6): put1(x,GAL+v,z,'air' if v in(2,4) else 'dark_oak_planks' if v!=5 else GD)
        k=CH[i%5]; put1(x,GAL+2,z,st(f'upgraded-iron-chests:{k}_chest',facing=inn)); put1(x,GAL+4,z,st(f'upgraded-iron-chests:{CH[(i+2)%5]}_chest',facing=inn))
    f='west'; inn='east'
    for l in range(-8,9):
        x,z=wallcell(f,l,R+1)
        if l%4==0: fill(x,GAL+1,z,x,GAL+5,z,'purpur_pillar[axis=y]'); put1(x,GAL+3,z,CIT); continue
        put1(x,GAL+1,z,'toms_storage:filing_cabinet[facing=east]' if 'facing' in B['toms_storage:filing_cabinet']['p'] else 'toms_storage:filing_cabinet')
        for v in(2,3,4): put1(x,GAL+v,z,book(inn,R_) if v>2 else 'bookshelf')
        put1(x,GAL+5,z,GD)
def diagonals():
    """gates to the tower lobbies below, treasure windows above"""
    HO=dict(NE=(('gold_block',6),('raw_gold_block',2),(GD,2),('chisel:smallingot/gold_block',2)),NW=(('diamond_block',3),('emerald_block',3),('lapis_block',2),('amethyst_block',3),('redstone_block',1.4)),SE=(('netherite_block',2),('ancient_debris[axis=y]' if 'axis' in B['minecraft:ancient_debris']['p'] else 'ancient_debris',3),('crying_obsidian',2),('gilded_blackstone',2)),SW=(('copper_block',2),('techreborn:iridium_storage_block',2),('techreborn:titanium_storage_block',2),('techreborn:tungstensteel_storage_block',2),('iron_block',2)))
    COL=dict(NW='blue',NE='magenta',SW='red',SE='lime')
    for k,(ax,az) in DIA.items():
        tx,tz=CX+24*ax,CZ+24*az; f=Foot(CX-32,CZ-32,CX+32,CZ+32,lambda X,Z:0*X>1); s=((f.X-CX)*ax+(f.Z-CZ)*az)/math.sqrt(2); t=((f.X-CX)*ax-(f.Z-CZ)*az)/math.sqrt(2); o=octagon(CX,CZ,R); inside=(np.abs(f.X-CX)<=R+.3)&(np.abs(f.Z-CZ)<=R+.3)&(np.abs(f.X-CX)+np.abs(f.Z-CZ)<=R*1.4142+.3)
        cor=(s>18)&(s<34)&(np.abs(t)<=2.3)&~inside; sh=(s>18)&(s<34)&(np.abs(t)<=4)&~inside&~cor
        f.fill(sh,VY,F1+5,DW); f.fill(cor,VY,VY,'chisel:mosaic/deepslate'); f.fill(cor&(np.abs(t)<.8),VY,VY,'chisel:mosaic/purpur'); f.fill(cor,F1,F1+3,'air'); f.fill(cor&(np.abs(t)<1.5),F1+4,F1+4,'air'); f.fill(cor&(np.abs(t)<1.5),F1+5,F1+5,'purpur_block'); f.fill(cor&(np.abs(t)>=1.5),F1+4,F1+4,'purpur_block'); f.fill(cor&(np.round(s)%5==0)&(np.abs(t)<1.5),F1+5,F1+5,VIO)
        fr=(s>18)&(s<22.6)&(np.abs(t)>2.3)&(np.abs(t)<=3.6)&~inside; f.fill(fr,F1,F1+4,'purpur_pillar[axis=y]'); f.fill(fr,F1+5,F1+5,GD); f.fill(fr,F1,F1,GD); 
        L=circle(tx,tz,4.4); L.fill(L.grow(2),VY-1,F1+6,DW); L.fill(L.m,VY,VY,'chisel:mosaic/deepslate'); L.fill(L.edge(),VY,VY,GD); L.fill(L.m,F1,F1+4,'air'); L.fill(circle(tx,tz,4.4).m&(np.hypot(L.X-tx,L.Z-tz)<3),F1+5,F1+5,'air'); f.fill(cor,F1,F1+3,'air')
        for q in range(8):
            a=q*math.pi/4+math.pi/8; x,z=round(tx+math.cos(a)*4.2),round(tz+math.sin(a)*4.2)
            if get(x,F1,z)==0 and abs(((x-CX)*ax-(z-CZ)*az)/math.sqrt(2))>2.6: fill(x,F1,z,x,F1+4,z,'purpur_pillar[axis=y]'); put1(x,F1+2,z,CIT)
        for v in(1,2,3): put1(tx,VY+v,tz,'air')
        put1(tx,VY,tz,f'elevatorid:elevator_{COL[k]}')
        # treasury behind glass
        n=(np.abs(t)<=5)&(s>18)&(s<27)&~inside; sh=(np.abs(t)<=6.2)&(s>18)&(s<28.4)&~inside&~n; f.fill(sh,GAL-1,GAL+7,DW); f.fill(n,GAL,GAL,'polished_blackstone'); f.fill(n,GAL+1,GAL+5,'air'); f.fill(n,GAL+6,GAL+6,'sea_lantern')
        g=G(f.x[0],GAL+1,f.z[0],f.x[-1],GAL+5,f.z[-1]); hh=GAL+.4+(s-20.5)*.75+(np.vectorize(lambda a_,b_:rnd(a_,3,b_,8))(f.X,f.Z)-.5)*1.7; put(g,np.broadcast_to((n&(s>22.2))[None],g.v.shape)&(g.y<=hh[None]),Mix(*HO[k],noise=2,seed=6,jit=.8))
        P=np.pad(inside,1); front=n&(P[2:,1:-1]|P[:-2,1:-1]|P[1:-1,2:]|P[1:-1,:-2]); f.fill(front,GAL+1,GAL+4,'connectedglass:borderless_glass'); f.fill(front,GAL+5,GAL+5,GD); f.fill(front,GAL+1,GAL+1,GD)
        e=(np.abs(t)>5)&(np.abs(t)<=6.4)&(s<24)&(s>18)&~inside; f.fill(e,GAL+1,GAL+5,'purpur_pillar[axis=y]'); f.fill(e,GAL+6,GAL+6,GD)
def southgate():
    """the way into the machine hall: a gate in the south wall"""
    f='south'; z0=CZ+R
    for z in range(z0,z0+4):
        for l in range(-3,4):
            for y in range(VY,F1+7):
                top_=F1+5-(1 if abs(l)==2 else 0); e=abs(l)==3 or y>top_
                put1(CX+l,y,z,'chisel:mosaic/purpur' if y==VY and abs(l)<2 else GD if y==VY else 'air' if not e else 'purpur_pillar[axis=y]' if abs(l)==3 and z==z0 else GD if z==z0 and y==top_+1 else DW.i[0])
    for l in(-3,3): put1(CX+l,F1+3,z0,CIT); put1(CX+l,F1,z0,GD)
    text(CX+.5,F1+6.05,z0-.05,'north','THE GREAT WORKS','#ffb45c',1.3)
def networks():
    """storage links for the walls of the gallery: one connector block per wall, trims carry the link along behind the chests"""
    TB='toms_storage:trim'; IC='toms_storage:inventory_connector'
    def head(f,l,y):
        x,z=wallcell(f,l,R+2); put1(x,y,z,IC); ax,az=wallcell(f,l,R+3); cable((ax,y,az),(ax,VY-1,az))
    # south: two groups of ten chests in two rows
    for m in(-6,6):
        x,z=wallcell('south',m,R+2); put1(x,GAL+2,z,TB); put1(x,GAL+4,z,TB); head('south',m,GAL+3)
    # east: storage units below, silos above (the tanks keep their fluids to themselves)
    for l in range(-8,1): x,z=wallcell('east',l,R+2); put1(x,GAL+2,z,TB); put1(x,GAL+4,z,TB)
    head('east',0,GAL+3)
    # west: twelve filing cabinets
    for l in range(-7,8): x,z=wallcell('west',l,R+2); put1(x,GAL+1,z,TB)
    head('west',0,GAL+1)
    # the head of the network: one inventory connector that touches nothing but cables
    put1(CX,VY-2,CZ,IC); cable((CX,VY-1,CZ))
def decor():
    for k in range(8):
        a=(k+.5)*math.pi/4; x,z=round(CX+math.cos(a)*15.6),round(CZ+math.sin(a)*15.6); put1(x,F1,z,GD); fill(x,F1+1,z,x,F1+3,z,'purpur_pillar[axis=y]'); put1(x,F1+4,z,VIO); put1(x,F1+5,z,'amethyst_cluster[facing=up]')
    from d_inside import EL
    elevator(CX+5,CZ-5,(VY,GAL),EL)
def build():
    shell(); gallery(); core(); walls(); upper(); diagonals(); decor(); southgate(); networks(); lay_cables()
if __name__=='__main__':
    import sys
    t=time.time(); d=np.load('/dev/shm/inside.npz',allow_pickle=True); kit.V[:]=0; m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]; print('loaded',round(time.time()-t,1))
    fill(20,120,-76,100,164,20,'stone') if '--rock' in sys.argv else None
    build(); connect((20,130,-80,100,PL,10)); print('built',round(time.time()-t,1),kit.UNKNOWN,stock.MISSING[:5],len(CABLES),'cables',len([1 for b in kit.BE if b[1]<165]),'BE')
    np.savez_compressed('/dev/shm/vault.npz',v=kit.V,s=np.array(kit.S)); print(round(time.time()-t,1))
