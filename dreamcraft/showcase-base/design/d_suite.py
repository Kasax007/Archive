"""The Skylight Suite beside the north-west tower of the citadel: bedroom tower -> bridge -> armoury -> Gate of Dawn -> bedroom under a glass dome.  Canvas: d_mystic (everything floats in free air).
Local coordinates.  Floor blocks lie at y 203, one walks on 204, the height of the old bedroom.

The gate is the equipment station: a passage one block wide with four golden plates.  Beside every plate stands a dispenser on either side.  Whoever steps on the plate is dressed (dispensers put armour on
whoever stands before them), tools and the totem fly into the pockets.  Behind each dispenser: a network hopper takes exactly one fresh piece out of the storage -> charger -> hopper -> dispenser.
A charger only lets go of full pieces, so everything handed out is charged to the brim.
The fourteen products of the factory have drawers without a limit in the armoury; they are part of the great storage and come first in its order."""
import math, random
import numpy as np
import kit, fixkit
from kit import *; from arch import *; from rooms import *; from props import *; from tech import *
import d_citadel as CI
F=203; TX,TZ=36,-54; AX,AZ,AR=22,-68,8; BX,BZ,BR=22,-96,13; GX0,GX1,GZ0,GZ1=15,29,-83,-76
W=CI.W; Q='smooth_quartz'; QP='quartz_pillar[axis=y]'; GD='rechiseled:gold_block_polished'; LIL='purpur_block'; REED=CI.REED; MAR='dawnoftimebuilder:marble'
def ang(x,z,cx,cz): return math.atan2(z-cz,x-cx)
def glassfor(y,y0,h):
    """evening sky in glass: violet at the foot, then blue, then clear"""
    t=(y-y0)/h; return 'connectedglass:clear_glass_magenta' if t<.14 else 'connectedglass:clear_glass_purple' if t<.36 else 'connectedglass:clear_glass_blue' if t<.62 else 'connectedglass:clear_glass_light_blue' if t<.86 else 'connectedglass:clear_glass'
CRY=['amethyst_block','betterend:aurora_crystal','connectedglass:borderless_glass_purple','calcite','purpur_block','connectedglass:borderless_glass_magenta']
def underside(cx,cz,r,depth,y=F-1,seed=0,keep=None,power=.62):
    """a hanging crystal: marble at the rim, a golden ring, then amethyst that gets thinner and more ragged towards the tip"""
    R=random.Random(seed); g=G(cx-r-1,y-depth-2,cz-r-1,cx+r+1,y,cz+r+1); d=np.hypot(g.x-cx,g.z-cz); t=(y-g.y)/float(depth); a=np.arctan2(g.z-cz,g.x-cx)
    wob=.55*np.sin(a*5+seed)+.4*np.sin(a*9+2*seed); rr=(r+.35)*np.clip(1-t,0,1)**power+np.where(t>.25,wob*np.clip(t*2,0,1),0); m=(d<=rr)&(g.y<=y)
    inner=(d<=rr-1.6)&(t<.8)
    def pal(x,yy,z):
        dep=y-yy; n=rnd(x,yy,z,11+seed); out=np.empty(x.shape,np.uint16); L=[Q,GD,LIL,'amethyst_block','betterend:aurora_crystal','calcite','connectedglass:borderless_glass_purple','connectedglass:borderless_glass_magenta']; I=[sid(q) for q in L]
        out[:]=I[3]; out[n<.26]=I[4]; out[(n>=.26)&(n<.36)]=I[6]; out[(n>=.36)&(n<.46)]=I[2]; out[(n>=.46)&(n<.52)]=I[5]; out[(n>=.52)&(n<.58)]=I[7]; out[dep==0]=I[0]; out[dep==1]=I[1]; out[dep==2]=I[2]; return out
    put(g,m&~inner,pal); put(g,m&inner,'calcite')
    for k in range(int(r*3)):                                   # crystal tips
        b=R.random()*2*math.pi; q=R.random()*r*.85; x,z=round(cx+math.cos(b)*q),round(cz+math.sin(b)*q)
        for yy in range(y-depth-3,y):
            if get(x,yy,z): 
                if get(x,yy-1,z)==0: put1(x,yy-1,z,'amethyst_cluster[facing=down,waterlogged=false]'); 
                break
def ring(cx,cz,r,w=.5): return [(x,z) for x in range(int(cx-r-1),int(cx+r+2)) for z in range(int(cz-r-1),int(cz+r+2)) if abs(math.hypot(x-cx,z-cz)-r)<=w]
def bedroom_shell():
    f=circle(BX,BZ,BR); w=f.edge(); ter=circle(BX,BZ,BR+4); H=10
    # terrace: a saucer round the hall
    ring_=ter.m.copy(); inner=(np.hypot(ter.X-BX,ter.Z-BZ)<=BR+.35); band=ring_&~inner
    ter.fill(band,F,F,Mix((Q,5),('quartz_bricks',2),('polished_diorite',2),noise=5,seed=5)); ed=ter.edge(); ter.fill(ed,F,F,GD); ter.fill(ed,F+1,F+1,'dawnoftimebuilder:marble_wall')
    ter.fill(band&~ed,F-1,F-1,'smooth_quartz_stairs[facing=north,half=top,shape=straight]') if 0 else ter.fill(band&~ed,F-1,F-1,LIL)
    # floor
    def fl(x,y,z):
        d=np.hypot(x-BX,z-BZ); a=np.arctan2(z-BZ,x-BX); n=rnd(x,y,z,3); I=[sid(q) for q in('dawnoftimebuilder:moraq_mosaic_pattern','smooth_quartz','purpur_block',GD,'dark_oak_planks','chisel:mosaic/purpur','polished_diorite')]
        o=np.full(x.shape,I[1],np.uint16); st8=np.abs(((a/(2*math.pi)*16+.5)%1)-.5)*2*math.pi/16*np.maximum(d,.1)
        o[(d<10.4)]=I[5]; o[(d<10.4)&(st8<.55)]=I[1]; o[(d>=10.4)&(d<11.4)]=I[3]; o[(d<4.6)]=I[1]; o[(d>=4.6)&(d<5.5)]=I[0]; o[(d>=7.4)&(d<8.2)]=I[1]; return o
    f.fill(f.m,F,F,fl)
    # wall: sixteen pillars, glass between them, higher and wider in the north
    for a_,b_ in zip(*np.nonzero(w)):
        x,z=int(f.x[b_]),int(f.z[a_]); a=ang(x,z,BX,BZ); k=(a/(2*math.pi)*16)%1; pil=min(k,1-k)*2*math.pi/16*BR<.62
        for y in range(F,F+H):
            v=y-F; s=QP if pil else (glassfor(y,F+1,H) if v>=2 else (GD if v==1 else Q))
            if v==0: s=Q
            if v==1: s=LIL if not pil else Q
            if pil and v in(1,H-1): s=GD
            put1(x,y,z,s)
    g1=f.grow()&~f.m; f.fill(w,F+H,F+H,GD); f.fill(g1,F+H,F+H,'smooth_quartz_slab[type=bottom]'); f.fill(g1,F+H-1,F+H-1,LIL)
    for x,z in ring(BX,BZ,BR+1,.6):
        a=ang(x,z,BX,BZ); k=(a/(2*math.pi)*16)%1
        if min(k,1-k)*2*math.pi/16*BR<.5: put1(x,F+H+1,z,'smooth_quartz'); put1(x,F+H+2,z,'end_rod[facing=up]'); put1(x,F+H,z,Q)
    # dome of glass with golden ribs; an open crown lets the column of light out
    y0=F+H+1; h=11; g=G(BX-BR-1,y0,BZ-BR-1,BX+BR+1,y0+h+1,BZ+BR+1); d=np.hypot(g.x-BX,g.z-BZ); q=(d/(BR+.4))**2+((g.y-y0)/(h+.4))**2; i=(d/(BR-.6))**2+((g.y-y0)/(h-.6))**2; m=(q<=1)&(i>1)
    a=np.arctan2(g.z-BZ,g.x-BX); rib8=np.abs(((a/(2*math.pi)*8+.5)%1)-.5)*2*math.pi/8*np.maximum(d,.1); rib16=np.abs(((a/(2*math.pi)*16+.5)%1)-.5)*2*math.pi/16*np.maximum(d,.1)
    def dg(x,y,z):
        aa=np.arctan2(z-BZ,x-BX); t=(y-y0)/float(h)+.10*np.sin(aa*3+y*.5)+.05*np.sin(aa*7); I=[sid('connectedglass:clear_glass'+q) for q in('_light_blue','_cyan','_blue','_purple','_magenta','')]; o=np.full(x.shape,I[5],np.uint16)
        for lo,hi,c in((-.3,.10,3),(.10,.24,2),(.24,.40,0),(.40,.52,1)): o[(t>=lo)&(t<hi)]=I[c]
        return o
    put(g,m,dg); put(g,m&(rib16<.55)&(g.y<y0+h*.62),QP.replace('axis=y','axis=y')); put(g,m&(rib8<.62),GD); put(g,m&(np.abs(g.y-(y0+int(h*.62)))<.5),GD)
    put(g,(d<=2.4)&(g.y>=y0+h-1),'air')
    for x,z in ring(BX,BZ,3,.55): put1(x,y0+h-1,z,GD); put1(x,y0+h,z,GD)
    for k in range(8):
        a=k*math.pi/4; x,z=round(BX+3.2*math.cos(a)),round(BZ+3.2*math.sin(a))
        for v,s in enumerate((GD,QP if k%2 else GD,'gold_block' if k%2==0 else 'end_rod[facing=up]')): put1(x,y0+h+1+v,z,s)
        if k%2==0: put1(x,y0+h+4,z,'end_rod[facing=up]')
def light():
    """the aura: a full beacon under the floor.  Its column of light rises through the middle of the hall and out of the crown of the dome"""
    for v,r in enumerate((1,2,3,4)): fill(BX-r,F-2-v,BZ-r,BX+r,F-2-v,BZ+r,'gold_block')
    put1(BX,F-1,BZ,'beacon','{primary_effect:"minecraft:regeneration",secondary_effect:"minecraft:regeneration",Levels:4}'); put1(BX,F,BZ,'connectedglass:borderless_glass_magenta')
    for x,z in ring(BX,BZ,1.2,.75):
        if (x,z)!=(BX,BZ): put1(x,F,z,GD if abs(x-BX)+abs(z-BZ)==1 else Q)
    for x,z in ring(BX,BZ,3.05,.95): put1(x,F,z,'water'); put1(x,F-1,z,'sea_lantern' if (x+z)%2 else 'amethyst_block')
    for x,z in ring(BX,BZ,4.35,.5): put1(x,F,z,GD); 
def tower_door_and_bridge():
    C=[(x,z) for x in range(24,34) for z in range(-66,-56)]
    def d(x,z): return (x-TX)-(z-TZ)
    out=lambda x,z: math.hypot(x-TX,z-TZ)>7.6 and math.hypot(x-AX,z-AZ)>AR+.4
    for x,z in C:
        k=abs(d(x,z))
        if not out(x,z) or k>3: continue
        put1(x,F,z,(GD if k==0 else 'chisel:mosaic/purpur') if k<=1 else Q if k==2 else LIL); put1(x,F-1,z,Q if k<3 else 'smooth_quartz_stairs[facing=north,half=top,shape=straight]'); 
        if k<=2: put1(x,F-2,z,'smooth_quartz_slab[type=top]')
        if k==3:
            for v in(1,2,3): put1(x,F+v,z,LIL if v==1 else 'connectedglass:clear_glass_purple' if v==2 else 'connectedglass:clear_glass_blue')
            put1(x,F+4,z,GD)
        else:
            put1(x,F+5 if k<2 else F+4,z,'connectedglass:clear_glass_light_blue' if k<2 else GD if k==2 and 0 else 'connectedglass:clear_glass_blue')
            for v in range(1,5 if k<2 else 4): put1(x,F+v,z,'air')
    for x,z in((30,-58),(31,-59),(32,-60)):
        for v in(1,2,3): put1(x,F+v,z,'air')
        put1(x,F+4,z,GD); put1(x,F,z,GD)
    for x,z in((29,-57),(33,-61)):
        for v in range(1,5): put1(x,F+v,z,QP if v<4 else GD)
def armoury_shell():
    f=circle(AX,AZ,AR); H=9
    CI.rtower(AX,AZ,AR,F,H,15,wins=0,R=REED,tip=('gold_block','gold_block','end_rod[facing=up]'),ring=True,pil=8,over=1.4)
    f.fill(f.m,F,F,Mix(('purpur_block',1),seed=1)); w=f.edge()
    def fl(x,y,z):
        d=np.hypot(x-AX,z-AZ); a=np.arctan2(z-AZ,x-AX); I=[sid(q) for q in('chisel:mosaic/purpur',Q,GD,'polished_blackstone','dawnoftimebuilder:moraq_mosaic_geometric')]; o=np.full(x.shape,I[1],np.uint16)
        o[d<6.4]=I[0]; o[(d>=4.4)&(d<5.3)]=I[2]; o[d<2.5]=I[4]; o[(d>=2.5)&(d<3.4)]=I[2]; return o
    f.fill(f.m,F,F,fl)
    for x,z,dx,dz in((AX+AR,AZ,0,1),(AX-AR,AZ,0,1)):                        # windows to the east and west
        for u in(-2,-1,0,1,2):
            top=7 if abs(u)<2 else 6
            for v in range(2,top+1): put1(x+dx*u if dx else x,F+v,z+dz*u,glassfor(F+v,F+2,6)) if name(get(x+dx*u,F+v,z+dz*u))!='minecraft:air' else None
    # door to the bridge (south-east)
    for x in range(AX,AX+AR+2):
        for z in range(AZ,AZ+AR+2):
            k=abs((x-AX)-(z-AZ)) if 0 else abs((x-TX)-(z-TZ))
            if math.hypot(x-AX,z-AZ)>AR-.9 and k<=2 and math.hypot(x-AX,z-AZ)<=AR+1.6:
                for v in(1,2,3): put1(x,F+v,z,'air')
                put1(x,F,z,GD if k==0 else Q); put1(x,F+4,z,GD) if math.hypot(x-AX,z-AZ)<=AR+.4 else None
def gate_shell():
    """the hall between armoury and bedroom: fifteen wide, two side passages, the Gate of Dawn in the middle"""
    fill(GX0,F+1,GZ0,GX1,F+7,GZ1,'air')
    for x in range(GX0,GX1+1):
        for z in range(GZ0,GZ1+1):
            u=abs(x-AX); put1(x,F,z,GD if u==0 else Q if u in(1,4,7) else 'chisel:mosaic/purpur' if u in(5,6) else 'polished_blackstone'); put1(x,F-1,z,LIL if u==7 else Q); put1(x,F-2,z,'smooth_quartz_slab[type=top]' if u<7 else 'smooth_quartz_stairs[facing=%s,half=top,shape=straight]'%('west' if x>AX else 'east'))
    for z in range(GZ0,GZ1+1):
        for x in(GX0,GX1):
            p=(z-GZ0)%3==0
            for v in range(1,6): put1(x,F+v,z,(GD if v in(1,5) else QP) if p else LIL if v==1 else glassfor(F+v,F+2,5))
            put1(x,F+6,z,GD)
        for x in range(GX0,GX1+1):                                             # barrel roof of dark reed with a glass ridge
            u=abs(x-AX); y=F+6+round(3.2*math.sqrt(max(0,1-(u/7.5)**2)))
            for yy in range(F+6,y+1):
                if yy==y or (u>=6): put1(x,yy,z,'connectedglass:clear_glass_light_blue' if u<=2 else REED[0]) if x not in(GX0,GX1) or yy>F+6 else None
            for yy in range(F+6,y): put1(x,yy,z,'air') if u<6 else None
            if (z-GZ0)%3==0 and u<=6: put1(x,y,z,GD)
def cut_doors():
    """openings between the gate hall and the two round rooms"""
    for x in range(GX0+1,GX1):
        u=abs(x-AX)
        for z in list(range(GZ1-2,AZ-3))+list(range(BZ+BR-3,GZ0+3)):
            dA=math.hypot(x-AX,z-AZ); dB=math.hypot(x-BX,z-BZ)
            wa=AR-.9<dA<=AR+1.6; wb=BR-.9<dB<=BR+4.6
            if not(wa or wb): continue
            if u in(5,6) or u<=1:
                for v in range(1,5): 
                    if name(get(x,F+v,z)).split(':')[1]!='air': put1(x,F+v,z,'air')
                put1(x,F,z,'chisel:mosaic/purpur' if u in(5,6) else GD if u==0 else Q)
# ------------------------------------------------------------------ the Gate of Dawn
TRQ='techreborn:'; TRIM='storagedrawers:pale_oak_trim'
GATE=[(-81,TRQ+'quantum_boots',TRQ+'quantum_leggings'),(-80,TRQ+'quantum_chestplate',TRQ+'quantum_helmet'),(-79,TRQ+'nanosaber',TRQ+'omni_tool'),(-78,TRQ+'rock_cutter','minecraft:totem_of_undying')]
FIRST='{"fabric:attachments":{"toms_storage:block_filter":{pos:@POS@,connected:[@POS@],skip:0b,side:"down",filter:{},priority:"highest",keep_last:0b}}}'
NET=set(); LOOK={}; CORE=[]         # cells of the storage cable; how painted ones look
def paint(c,s): NET.add(c); LOOK[c]=s
def gate():
    """x 22 is the passage, y 204/205.  From the passage outwards, the same on both sides:
       y 206  network hopper -> charger <- storage unit        (cable runs over the passage)
       y 205  checker           hopper down
       y 204  dispenser      <- hopper
    The checker looks into the second slot of the dispenser below it; while something lies there it stops the network hopper above it: two pieces wait, two are on their way, the rest stays in the storage."""
    Z0,Z1=-82,-77
    for x in range(19,26):
        for z in range(Z0,Z1+1):
            for y in range(F+1,F+6): put1(x,y,z,'air')
            put1(x,F,z,GD if x==22 else Q if x in(19,25) else 'polished_blackstone')
    for z in range(Z0,Z1+1):
        end=z in(Z0,Z1)
        for s in(-1,1):
            for u in(1,2,3):
                for y in range(F+1,F+5): 
                    if end: put1(22+s*u,y,z,(QP if u in(1,3) else MAR) if y<F+4 else GD)
                put1(22+s*u,F+4,z,MAR if not end else GD) if False else None
            put1(22+s*4,F+4,z,'smooth_quartz_slab[type=bottom]') if False else None
        put1(22,F+1,z,'air'); put1(22,F+2,z,'air')
    for z,w,e in GATE:
        for s,item in((-1,w),(1,e)):
            cor,out=('east','west') if s<0 else ('west','east'); X=lambda u:22+s*u; totem=not item.startswith(TRQ)
            put1(X(1),F+1,z,f'dispenser[facing={cor},triggered=false]')
            put1(X(1),F+2,z,f'rftoolsutility:invchecker[logic_facing={out}_todown]','{"fabric:attachments":{"rftoolsutility:invchecker_data":{amount:1,slot:1,useDamage:"Ignore"}}}')
            put1(X(1),F+3,z,f'toms_storage:basic_inventory_hopper[enabled=true,facing={out}]','{Filter:{id:"%s",count:1}}'%item)
            put1(X(2),F+1,z,f'hopper[facing={cor},enabled=true]'); put1(X(2),F+2,z,'hopper[facing=down,enabled=true]')
            if totem: put1(X(2),F+3,z,'hopper[facing=down,enabled=true]'); put1(X(3),F+3,z,'gold_block')
            else: ep(X(2),F+3,z,cor,'advanced_charger',0,()); su(X(3),F+3,z,cor)
            put1(X(3),F+1,z,'polished_blackstone'); put1(X(3),F+2,z,'polished_blackstone')
        put1(22,F,z,'soul_sand'); put1(22,F+1,z,'polished_blackstone_pressure_plate[powered=false]')       # the sand holds back: nobody runs past a dispenser
    # roof of the block, the cable over the passage, a shell towards the side passages
    for z in range(Z0,Z1+1):
        end=z in(Z0,Z1)
        for x in range(19,26):
            put1(x,F+4,z,GD if end or x in(19,25) else MAR)
        for x in(20,21,22,23,24): put1(x,F+5,z,GD if end and x in(20,24) else MAR if end else 'smooth_quartz_slab[type=bottom]' if x in(20,24) else 'connectedglass:borderless_glass_magenta')
        for x in(21,22,23): put1(x,F+6,z,GD if end else 'smooth_quartz_slab[type=bottom]')
    for z in(Z0,Z1): put1(22,F+7,z,'magic_vibe_decorations:ender_amethyst_crystal_lamp'); put1(22,F+8,z,'end_rod[facing=up]')
    for z in range(-81,-77): put1(22,F+4,z,'pearlescent_froglight[axis=y]')
    for z in range(Z0,Z1+1): paint((22,F+3,z),GD if z in(Z0,Z1) else 'polished_blackstone')
    for c in((23,F+3,Z1),(24,F+3,Z1)): paint(c,GD)
    for y,s in((F+2,MAR),(F+1,MAR),(F,Q),(F-1,Q)): paint((24,y,Z1),s)
    for s in(-1,1):                                               # what the steps give, on the walls of the side passages
        for (z,w,e) in GATE:
            item=w if s<0 else e; frame(22+s*4,F+2,z,'west' if s<0 else 'east',item)
            put1(22+s*3,F+1,z,'polished_blackstone'); put1(22+s*3,F+2,z,'rechiseled:gold_block_polished' if (z%2) else 'polished_blackstone')
# ------------------------------------------------------------------ armoury
KIT_W=[('quantum_helmet',15,206,-70),('quantum_chestplate',15,205,-70),('quantum_leggings',15,206,-66),('quantum_boots',15,205,-66)]
KIT_E=[('nano_helmet',29,206,-70),('nano_chestplate',29,205,-70),('nano_leggings',29,206,-66),('nano_boots',29,205,-66)]
KIT_S=[('nanosaber',20,206,-61),('omni_tool',20,205,-61),('industrial_drill',22,206,-61),('industrial_chainsaw',22,205,-61),('industrial_jackhammer',24,206,-61),('rock_cutter',24,205,-61)]
PROV=[(16,-72,'east','minecraft:golden_carrot'),(16,-64,'east','minecraft:firework_rocket'),(17,-63,'east','minecraft:ender_pearl'),(18,-62,'north','minecraft:spectral_arrow'),(28,-72,'west','minecraft:cooked_beef'),(17,-73,'south','minecraft:bread'),(27,-73,'south','minecraft:wind_charge')]
def line(a,b):
    """the cells of an L from a to b (x first, then z), both on one level"""
    (x0,y,z0),(x1,_,z1)=a,b; s=lambda p,q:range(p,q+(1 if q>=p else -1),1 if q>=p else -1); return [(x,y,z0) for x in s(x0,x1)]+[(x1,y,z) for z in s(z0,z1)]
def armoury():
    big='{Drawers:[{Item:{id:"%s",count:1},Count:0}],Upgrades:[{Slot:0b,id:"storagedrawers:creative_storage_upgrade",count:1}],Lock:3b,Qua:1b}'
    for L,f in((KIT_W,'east'),(KIT_E,'west'),(KIT_S,'north')):
        for i,x,y,z in L: put1(x,y,z,f'storagedrawers:pale_oak_full_drawers_1[facing={f}]',big%(TRQ+i))
        for x,z in {(q[1],q[3]) for q in L}:
            put1(x,F+4,z,GD); put1(x,F+5,z,'magic_vibe_decorations:ender_amethyst_crystal[facing=%s,waterlogged=false]'%f if f!='north' else 'magic_vibe_decorations:ametrine_crystal[face=floor,facing=north,waterlogged=false]')
            for y in(F+1,F,F-1,F-2): put1(x,y,z,TRIM)
    TR=set()
    for a,b in(((15,F-2,-70),(15,F-2,-66)),((15,F-2,-66),(29,F-2,-66)),((29,F-2,-66),(29,F-2,-70)),((22,F-2,-66),(22,F-2,-61)),((20,F-2,-61),(24,F-2,-61))): TR|=set(line(a,b))
    for c in TR: put1(*c,TRIM)
    put1(22,F-2,-66,'storagedrawers:controller[facing=north]')
    CORE.append((22,F-1,-66))                                       # connector of the big storage on the controller: comes first in the order
    # the two suits before the windows
    for x,look,suit in((16,'east',TRQ+'quantum'),(28,'west',TRQ+'nano')):
        sx=-1 if x<22 else 1
        for z in(-69,-68,-67): put1(x,F+1,z,'smooth_quartz_stairs[facing=%s,half=bottom,shape=straight]'%('west' if x<22 else 'east')) if z!=-68 else put1(x,F+1,z,GD); put1(x+sx,F+1,z,Q)
        stand(x,F+2,-68,look,suit); put1(x+sx,F+2,-68,'betterend:aurora_crystal')
        for z in(-69,-67): put1(x+sx,F+2,z,'amethyst_cluster[facing=up,waterlogged=false]')
    for x in(21,23): put1(x,F+1,-61,'polished_blackstone'); put1(x,F+2,-61,'magic_vibe_decorations:ender_amethyst_crystal_lamp'); put1(x,F+3,-61,'polished_blackstone'); put1(x,F+4,-61,GD)
    # provisions: one stack each, a network hopper in the floor under every drawer
    for x,z,f,i in PROV:
        put1(x,F+1,z,f'storagedrawers:pale_oak_full_drawers_1[facing={f}]','{Drawers:[{Item:{id:"%s",count:1},Count:0}],Upgrades:[{Slot:0b,id:"storagedrawers:one_stack_upgrade",count:1}],Lock:3b,Qua:1b}'%i)
        put1(x,F,z,'toms_storage:basic_inventory_hopper[enabled=true,facing=up]','{Filter:{id:"%s",count:1}}'%i); NET.add((x,F-1,z)); put1(x,F+2,z,'smooth_quartz_slab[type=bottom]')
    # terminals beside the gate
    for x,b in((19,'storage_terminal'),(25,'crafting_terminal')):
        put1(x,F+2,-74,f'toms_storage:{b}[facing=south,pos=center,waterlogged=false]'); paint((x,F+2,-75),GD); paint((x,F+1,-75),MAR); paint((x,F,-75),Q); NET.add((x,F-1,-75))
    # storage cable under the floor: from the bridge to the controller, the terminals, the provisions, the gate
    y=F-1; hub=(22,y,-66); L=[line(hub,(19,y,-75)),line(hub,(25,y,-75)),line((25,y,-75),(24,y,-77))]
    for x,z,f,i in PROV: L.append(line((22,y,z),(x,y,z)) if abs(z+68)<=5 else line((19 if x<22 else 25,y,z),(x,y,z)))
    L+=[line((22,y,-66),(22,y,-62)),line((22,y,-66),(22,y,-73))]
    for q in L: NET.update(q)
    # light, charging points, captions
    chandelier(AX,F+7,AZ,3,F+9)
    for x,z in((19,-71),(25,-71),(19,-65),(25,-65)): put1(x,F,z,'pearlescent_froglight[axis=y]')
    text(22.5,F+8.1,-74.9+.3,'south','THE ARMOURY','#ffd76a',1.0); text(22.5,F+7.75,-74.6,'south','Everything the factory makes ends here, without a limit','#e9d8ff',.42)
    text(16.02+.05,F+6.4,-67.5,'east','QUANTUM','#c9a6ff',.7); text(28.95,F+6.4,-67.5,'west','NANO','#8fd8ff',.7); text(22.5,F+6.2,-60.96-.3+.2,'north','TOOLS','#ffd76a',.7)
# ------------------------------------------------------------------ bedroom
def block_show(x,y,z,state,sx,sy,sz,q=(0,0,0,1)):
    """a block of any size, middle at x,y,z, turned by the quaternion q"""
    X,Y,Z,W_=q; vx,vy,vz=-sx/2,-sy/2,-sz/2
    tx,ty,tz=2*(Y*vz-Z*vy),2*(Z*vx-X*vz),2*(X*vy-Y*vx); rx=vx+W_*tx+Y*tz-Z*ty; ry=vy+W_*ty+Z*tx-X*tz; rz=vz+W_*tz+X*ty-Y*tx
    ent('minecraft:block_display',x,y,z,'{Tags:["dcbase"],block_state:{id:"minecraft:%s"},brightness:{sky:15,block:15},transformation:{left_rotation:[%.4ff,%.4ff,%.4ff,%.4ff],right_rotation:[0f,0f,0f,1f],translation:[%.4ff,%.4ff,%.4ff],scale:[%.3ff,%.3ff,%.3ff]}}'%(state,X,Y,Z,W_,rx,ry,rz,sx,sy,sz))
def turn(v):
    """the quaternion that turns the x axis to the direction v"""
    n=math.sqrt(sum(q*q for q in v)); a,b,c=(q/n for q in v)
    if a<-.99999: return(0,1,0,0)
    q=(0,-c,b,1+a); m=math.sqrt(sum(w*w for w in q)); return tuple(w/m for w in q)
def hoop(cx,cy,cz,r,tilt,az,n,w,state):
    """a thin ring of n straight pieces, tilted and turned"""
    P=[]
    for k in range(n):
        a=2*math.pi*k/n; x,y,z=math.cos(a)*r,0,math.sin(a)*r; y,z=z*math.sin(tilt),z*math.cos(tilt); x,z=x*math.cos(az)-z*math.sin(az),x*math.sin(az)+z*math.cos(az); P.append((x,y,z))
    for p,q in zip(P,P[1:]+P[:1]):
        d=[b-a for a,b in zip(p,q)]; L=math.sqrt(sum(v*v for v in d)); m=[(a+b)/2 for a,b in zip(p,q)]; block_show(cx+m[0],cy+m[1],cz+m[2],state,L*1.06,w,w,turn(d))
    return P
def inside(x,z,r=12.4): return math.hypot(x-BX,z-BZ)<=r
def fish(k):
    R=random.Random(k*31+7); C=['magenta','purple','light_blue','yellow','orange','pink','cyan','white','lime','blue']; T=['kob','sunstreak','snooper','dasher','brinely','spotty','flopper','stripey','glitter','blockfish','betty','clayfish']
    if k%7==3: return 'id:"minecraft:axolotl_bucket",count:1,components:{"minecraft:axolotl/variant":"%s"}'%R.choice(['lucy','cyan','gold','wild'])
    return 'id:"minecraft:tropical_fish_bucket",count:1,components:{"minecraft:tropical_fish/pattern":"%s","minecraft:tropical_fish/base_color":"%s","minecraft:tropical_fish/pattern_color":"%s"}'%(R.choice(T),R.choice(C),R.choice(C))
DECOR=['minecraft:brain_coral','minecraft:tube_coral','minecraft:fire_coral','minecraft:horn_coral','minecraft:bubble_coral','raft:sea_anemone_purple','raft:sea_anemone_glow','raft:glow_kelp','raft:sea_grapes','raft:glowing_starfish_purple','raft:giant_clam','raft:glowing_starfish_blue','raft:tube_worms','minecraft:sea_pickle','raft:coral_vase','raft:pearl']
def bed():
    """the dais in the north: canopy bed before the high window"""
    f=Foot(BX-7,-109,BX+7,-101,lambda X,Z:(np.hypot(X-BX,Z+108)<=5.7)&(np.hypot(X-BX,Z-BZ)<=12.4)); st_=Foot(BX-8,-109,BX+8,-100,lambda X,Z:(np.hypot(X-BX,Z+108)<=6.8)&(np.hypot(X-BX,Z+108)>5.7)&(np.hypot(X-BX,Z-BZ)<=12.4))
    f.fill(f.m,F+1,F+1,'chisel:mosaic/purpur'); e=(np.hypot(f.X-BX,f.Z+108)>4.6)&f.m; f.fill(e,F+1,F+1,GD); st_.fill(st_.m,F+1,F+1,'smooth_quartz_slab[type=bottom]')
    y=F+2
    for x in(21,22,23): put1(x,y,-106,'purple_bed[facing=north,part=foot,occupied=false]'); put1(x,y,-107,'purple_bed[facing=north,part=head,occupied=false]'); put1(x,y,-105,'magenta_carpet'); put1(x,y,-104,'purple_carpet')
    # headboard: quilted in violet, a crown of crystal above
    for x in range(20,25):
        for v in range(0,4): put1(x,y+v,-108,QP if x in(20,24) else 'purple_wool')
        put1(x,y+4,-108,GD)
    for x,h,s in((20,2,'amethyst_block'),(21,3,'betterend:aurora_crystal'),(22,4,'amethyst_block'),(23,3,'betterend:aurora_crystal'),(24,2,'amethyst_block')):
        for v in range(h): put1(x,y+5+v,-108,s)
        put1(x,y+5+h,-108,'amethyst_cluster[facing=up,waterlogged=false]')
    # canopy
    for x in(20,24):
        for v in range(0,6): put1(x,y+v,-104,'dawnoftimebuilder:marble_wall[up=true,north=none,south=none,east=none,west=none,waterlogged=false]')
        for v in range(1,6):
            for z in(-107,-105): put1(x,y+v,z,'mcwwindows:purple_curtain[facing=%s,tied=%s]'%('west' if x==20 else 'east','none'))
    for x in range(20,25):
        for z in range(-107,-103): put1(x,y+6,z,GD if x in(20,24) or z==-104 else 'connectedglass:clear_glass_purple')
    for x in(20,24): put1(x,y+7,-104,'magic_vibe_decorations:ametrine_crystal[face=floor,facing=north,waterlogged=false]')
    put1(22,y+7,-104,'magic_vibe_decorations:ender_amethyst_crystal[facing=south,waterlogged=false]')
    put1(22,y+5,-106,'additionallanterns:amethyst_lantern[hanging=true,on=true,waterlogged=false]' if 'waterlogged' in (B['additionallanterns:amethyst_lantern'].get('p') or {}) else 'additionallanterns:amethyst_lantern[hanging=true,on=true]')
    for x in(19,25): deco_(x,y,-107,'south','bedside_table_white'); deco_(x,y+1,-107,'south','table_lamp_tall_white_on')
    for x in(18,26): put1(x,y,-106,'minecraft:potted_azalea_bush')
def heart():
    """round the column of light: crystals, an armillary sphere of gold and stars on golden chains"""
    for sx in(-1,1):
        for sz in(-1,1):
            x,z=BX+4*sx,BZ+4*sz; put1(x,F+1,z,GD); put1(x,F+2,z,QP); put1(x,F+3,z,GD); put1(x,F+4,z,'magic_vibe_decorations:ametrine_crystal[face=floor,facing=north,waterlogged=false]')
    c=(BX+.5,F+10.5,BZ+.5)
    A=hoop(*c,3.3,0.41,0.3,20,.17,'gold_block'); B_=hoop(*c,2.75,1.15,1.4,18,.14,'amethyst_block'); C=hoop(*c,2.2,-0.75,2.6,16,.12,'gold_block'); hoop(*c,3.75,0.0,0.0,24,.10,'sea_lantern')
    for P,k,s,w in((A,3,'lapis_block',.62),(A,13,'pearlescent_froglight',.40),(B_,7,'magenta_glazed_terracotta',.5),(C,2,'diamond_block',.34),(C,10,'verdant_froglight',.3)): block_show(c[0]+P[k][0],c[1]+P[k][1],c[2]+P[k][2],s,w,w,w,turn((1,.4,.6)))
    n=0
    for r,off,cnt,lv in((9.4,.5,8,(12,14)),(6.4,0,4,(16,17))):
        for k in range(cnt):
            a=(k+off)*2*math.pi/cnt; x,z=round(BX+r*math.cos(a)),round(BZ+r*math.sin(a)); top=next((y for y in range(F+24,F+9,-1) if get(x,y,z)),None)
            if top is None: continue
            low=F+lv[k%len(lv)]-2
            while top-1<=low: low-=1
            for y in range(low+1,top): put1(x,y,z,'additionallanterns:gold_chain[axis=y,waterlogged=false]')
            put1(x,low,z,'additionallanterns:amethyst_lantern[hanging=true,on=true]'); n+=1
    print('suite: hanging lanterns',n)
def lounge():
    """a sunken corner with blue fire in the east"""
    for x in range(27,34):
        for z in range(-99,-92):
            u,w=x-30,z+96
            if max(abs(u),abs(w))==3: 
                if abs(u)+abs(w)<6: put1(x,F,z,GD)
                continue
            put1(x,F-1,z,'chisel:mosaic/purpur' if max(abs(u),abs(w))==2 else 'polished_blackstone' if (u,w)!=(0,0) else 'soul_soil'); put1(x,F-2,z,'calcite'); put1(x,F,z,'air')
    S=lambda x,z,f,t: put1(x,F,z,f'cobblefurnies:purple_sofa[facing={f},type={t}]')
    for x,t in((29,'right'),(30,'middle'),(31,'middle')): S(x,-98,'south',t)
    for x,t in((29,'left'),(30,'middle'),(31,'middle')): S(x,-94,'north',t)
    for z in(-97,-96,-95): S(32,z,'west','middle')
    S(32,-98,'south','inner_left'); S(32,-94,'north','inner_right')
    for z in(-97,-96,-95): put1(28,F,z,'smooth_quartz_stairs[facing=west,half=bottom,shape=straight]')
    for z in(-98,-94): put1(28,F,z,GD); put1(28,F+1,z,'magic_vibe_decorations:ametrine_crystal[face=floor,facing=north,waterlogged=false]')
    put1(30,F,-96,'soul_campfire[facing=west,lit=true,signal_fire=false]')
    for x,z in((29,-97),(31,-97),(29,-95),(31,-95)): put1(x,F,z,'polished_blackstone_slab[type=bottom]')
def bath():
    """a warm round pool in the west: light from below, bubbles, candles on the rim"""
    cx,cz=14,-96; f=Foot(cx-5,cz-5,cx+5,cz+5,lambda X,Z:(np.hypot(X-cx,Z-cz)<=3.95)&(np.hypot(X-BX,Z-BZ)<=12.4)); d=np.hypot(f.X-cx,f.Z-cz); w=f.m&(d<=3.05); rim=f.m&~w
    f.fill(f.m,F-3,F-1,'calcite'); f.fill(w,F-2,F-2,Mix(('sea_lantern',2),('dark_prismarine',2),('prismarine_bricks',3),('amethyst_block',1),noise=1,seed=12)); f.fill(w,F-1,F,'water[level=0]'); f.fill(rim,F,F,GD)
    for x,z in((13,-97),(15,-95),(13,-95),(15,-97)): put1(x,F-2,z,'soul_sand'); put1(x,F-1,z,'bubble_column[drag=false]'); put1(x,F,z,'bubble_column[drag=false]')
    for a,s in((.55,'purple_candle[candles=3,lit=true,waterlogged=false]'),(1.25,'potted_azalea_bush'),(-.55,'purple_candle[candles=4,lit=true,waterlogged=false]'),(-1.25,'potted_azalea_bush'),(2.4,'purple_candle[candles=2,lit=true,waterlogged=false]'),(-2.4,'purple_candle[candles=3,lit=true,waterlogged=false]')):
        x,z=round(cx+3.6*math.cos(a)),round(cz+3.6*math.sin(a)); put1(x,F+1,z,s) if name(get(x,F,z))==GD else None
    for x,z in((14,-98),(12,-95)): put1(x,F+1,z,'lily_pad')
def reef():
    """an aquarium wall five wide and three high between bath and bed"""
    X=range(12,17); Z=-103; Y=range(F+2,F+5); A={(x,y) for x in X for y in Y}; k=0
    for x in X: put1(x,F+1,Z,'dark_prismarine'); put1(x,F+5,Z,GD); put1(x,F+6,Z,'smooth_quartz_slab[type=bottom]')
    for x in(11,17):
        if inside(x,Z):
            for y in range(F+1,F+6): put1(x,y,Z,QP if y<F+5 else GD)
            put1(x,F+6,Z,'magic_vibe_decorations:ametrine_crystal[face=floor,facing=north,waterlogged=false]')
    for x,y in sorted(A):
        b=lambda q:'true' if q in A else 'false'; low=y==F+2; I=[(0,fish(k)),(1,fish(k+20))]+([(2,fish(k+40))] if k%2 else []); D=[(3+j,'id:"%s",count:1'%DECOR[(k*3+j*5)%len(DECOR)]) for j in range(3 if low else 1)] if low or k%3==0 else []
        s=st('raft:aquarium',east=b((x+1,y)),west=b((x-1,y)),up=b((x,y+1)),down=b((x,y-1)),north='false',south='false',north_east='false',north_west='false',south_east='false',south_west='false',fish='true',decoration='true' if D else 'false')
        put1(x,y,Z,s,'{Items:[%s]}'%','.join('{Slot:%db,%s}'%(a,q) for a,q in I+D)); k+=1
    for x in range(12,17): put1(x,F+5,Z-1,'sea_lantern') if inside(x,Z-1) else None
def dressing():
    """north-east: wardrobes, a vanity table and a mirror"""
    for x,z,f,n in((29,-105,'south','closet_6_white'),(30,-105,'south','closet_6_white'),(31,-104,'south','closet_6_white'),(33,-101,'west','vanity_right_white'),(33,-100,'west','vanity_center_white'),(33,-99,'west','vanity_left_white'),(28,-105,'south','standing_mirror_white')): deco_(x,F+1,z,f,n)
    deco_(32,F+1,-100,'east','stool_3_white'); deco_(33,F+2,-101,'west','brush_and_comb') if get(33,F+2,-101)==0 else None
    for x,z,c in((29,-103,'white'),(30,-103,'magenta'),(29,-102,'magenta'),(30,-102,'white'),(30,-101,'magenta'),(29,-101,'white')): put1(x,F+1,z,c+'_carpet')
    stand(32,F+1,-103,'west',('nameless_trinkets:none',)*0 or None) if 0 else None
def study():
    """south-east: books along the wall, a desk and the book that says where everything is"""
    R=random.Random(5)
    for x,z,f in((33,-92,'west'),(33,-91,'west'),(32,-90,'west'),(32,-89,'west'),(31,-88,'west'),(31,-87,'north'),(30,-87,'north')):
        if not inside(x,z,12.6): continue
        for v in range(4): put1(x,F+1+v,z,book(f,R))
        put1(x,F+5,z,GD); put1(x,F+6,z,R.choice(['magic_vibe_decorations:ametrine_crystal[face=floor,facing=north,waterlogged=false]','minecraft:potted_azalea_bush','amethyst_cluster[facing=up,waterlogged=false]']))
    for z,s in((-90,'south'),(-89,'north')): put1(30,F+1,z,st('cobblefurnies:dark_oak_table',**{'south':'true' if s=='south' else 'false','north':'true' if s=='north' else 'false','east':'false','west':'false'}))
    put1(30,F+2,-90,'beautify:lamp_candelabra[facing=west,hanging=false,on=true,waterlogged=false]'); put1(29,F+1,-90,'cobblefurnies:purple_armchair[facing=east]')
    put1(27,F+1,-89,'lectern[facing=west,has_book=true,powered=false]',BOOK()); put1(27,F,-89,GD)
def tree():
    """south-west: a small cherry tree with chimes in it"""
    cx,cz=15,-90; R=random.Random(9)
    for x in range(cx-2,cx+3):
        for z in range(cz-2,cz+3):
            a,b=abs(x-cx),abs(z-cz)
            if a+b>3 or not inside(x,z): continue
            if max(a,b)==2: put1(x,F+1,z,'dawnoftimebuilder:marble_slab[type=bottom,waterlogged=false]')
            else: put1(x,F+1,z,'rooted_dirt'); put1(x,F+2,z,'pink_petals[facing=%s,flower_amount=%d]'%(R.choice(['north','south','west','east']),R.randint(2,4))) if a+b else None
    for v in range(2,7): put1(cx,F+v,cz,'cherry_log[axis=y]')
    for x,y,z,a in((cx+1,F+5,cz,'x'),(cx,F+6,cz-1,'z'),(cx-1,F+6,cz,'x')): put1(x,y,z,f'cherry_log[axis={a}]')
    for x in range(cx-4,cx+5):
        for z in range(cz-4,cz+5):
            for y in range(F+5,F+11):
                q=((x-cx)/3.3)**2+((z-cz)/3.3)**2+((y-F-7.4)/2.3)**2
                if q<=1+.25*(rnd(x,y,z,4)-.5) and get(x,y,z)==0 and math.hypot(x-BX,z-BZ)<=11.9: put1(x,y,z,'cherry_leaves[distance=1,persistent=true,waterlogged=false]')
    for x,z,s in((cx+2,cz-1,'raft:wind_chime[waterlogged=false]'),(cx-1,cz+2,'raft:wind_chime[waterlogged=false]'),(cx+1,cz+2,'additionallanterns:amethyst_lantern[hanging=true,on=true]'),(cx-2,cz-1,'additionallanterns:amethyst_lantern[hanging=true,on=true]')):
        y=next((y for y in range(F+4,F+9) if 'leaves' in name(get(x,y,z)) and get(x,y-1,z)==0),None)
        if y: put1(x,y-1,z,s)
def balcony():
    """doors to the terrace in the east and west; a telescope for the stars, loungers for the sun"""
    for s in(-1,1):
        for z in(-97,-96,-95):
            for x in range(BX+s*12,BX+s*15,s):
                if math.hypot(x-BX,z-BZ)>12.4:
                    for v in(1,2,3): put1(x,F+v,z,'air')
                    put1(x,F,z,GD if z==-96 else Q); put1(x,F+4,z,GD) if math.hypot(x-BX,z-BZ)<=13.4 else None
        for z in(-98,-94): put1(BX+s*13,F+1,z,GD); [put1(BX+s*13,F+v,z,QP) for v in(2,3)]; put1(BX+s*13,F+4,z,GD)
    put1(38,F+1,-96,'raft:spyglass_stand[facing=east,waterlogged=false]')
    for x,z in((37,-99),(37,-93)): put1(x,F+1,z,'potted_azalea_bush')
    for z in(-99,-93): put1(6,F+1,z,'raft:sun_lounger[facing=west]')
    put1(6,F+1,-96,'raft:thatch_parasol[canopy=true,half=lower]') if 0 else None
    for a in range(12):                                                 # lights on the railing
        b=(a+.5)*2*math.pi/12; x,z=round(BX+16.7*math.cos(b)),round(BZ+16.7*math.sin(b))
        if name(get(x,F+1,z))=='dawnoftimebuilder:marble_wall': put1(x,F+2,z,'additionallanterns:amethyst_lantern[hanging=false,on=true]')
def power():
    """charging points out of sight: whoever is in the armoury or the bedroom fills up everything carried"""
    for x,y,z in((22,F-4,-71),(28,F-4,-101)):
        ep(x,y,z,'north','charging_station',262144,(),'upgrade_module_inventory:%s'%fixkit.slots((0,'energizedpower:energy_capacity_upgrade_module_8',1),(1,'energizedpower:range_upgrade_module_3',1)))
        for k in('west','east','down'):
            a,b,c=VEC[k]; assert get(x+a,y+b,z+c),('charging point stands free',x,y,z,k); su(x+a,y+b,z+c,INV[k])
# --- the book on the lectern: where every thing of the great storage lies, if a terminal should ever stay empty.  Positions are local here; the numbers in the book are those of the F3 screen.
WHERE=[('THE VAULT',(60,143,-30),'Nearly 400 kinds in the walls round the great table. Loose things: 20 chests in the south gallery and 12 filing cabinets behind the west wall.'),
 ('THE FACTORY',(190,151,78),'In every hall below the machines what they make, above them what they need. Two chests with rare loot below, at the east end.'),
 ('THE TREASURY',(185,131,79),'Under the factory. 145 drawers without a limit: gems, ingots, circuits, armour, tools.'),
 ('THE TANK HALL',(187,141,68),'One great tank for each fluid, its name above it.'),
 ('MILL AND FORGE',(187,141,89),'Matter in the towers, ores in the forge, stone on the north side, the Lucky Wall at the east end.'),
 ('MOB FARMS',(204,140,79),'Two rows of drawers in the gallery between factory and treasury.'),
 ('THIS ARMOURY',(22,204,-66),'14 drawers with armour and tools, 7 with food and small things.'),
 ('YOUR FIRST ISLAND',(-80,142,-46),'17 chests and 10 diamond chests, as you left them.')]
FAR=[('Coolant lab',(144,151,181)),('Tech Isle',(184,151,209)),('Fusion lab',(142,150,169)),('Mob tower',(-77,160,187)),('Barn',(76,147,155)),('Nether farms',(205,143,8)),('End farm',(216,197,-157)),
 ('Reef',(-152,53,-189)),('Fishery',(-157,64,-139)),('Ember isle',(212,144,22)),('Sawmill',(210,151,211)),('Fields, west',(12,149,175)),('Fields, middle',(50,146,204)),('Fields, east',(77,148,186)),('Workshop',(71,137,34))]
WID={**{c:6 for c in 'abcdeghjmnopqrsuvwxyzABCDEFGHJKLMNOPQRSTUVWXYZ0123456789?/=+-#&'},**dict(i=2,l=3,t=4,f=5,k=5,I=4),' ':4,'.':2,',':2,':':2,'!':2,"'":2,'(':4,')':4,'"':4}
def lines(s,bold=False):
    """lines a text takes on a page of a book (114 pixels wide)"""
    n=0
    for part in s.split('\n'):
        w=0; k=1
        for word in part.split(' '):
            q=sum(WID.get(c,6)+bold for c in word)
            if w and w+4+q>114: k+=1; w=q
            else: w+=(4 if w else 0)+q
        n+=k
    return n
def BOOK():
    import json,os
    P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','private.json'))); W=lambda p:'%d %d %d'%(p[0]+P['ox'],p[1],p[2]+P['oz'])
    Q=lambda s:s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n'); pages=[]
    def page(*parts):
        # the first piece is empty: every other piece would take over its colour and its weight
        n=sum(lines(a,c) for a,b,c in parts)-len(parts)+1; assert n<=14,(n,parts); pages.append('{raw:[{text:""},'+','.join('{text:"%s"%s}'%(Q(a),(',color:"%s"'%b if b else '')+(',bold:1b' if c else '')) for a,b,c in parts)+']}')
    page(('WHERE EVERYTHING IS\n\n','dark_purple',True),('Nothing is kept in a terminal. Every single thing lies in a drawer, a chest or a tank that you can open by hand.\n\nThis book tells you where. The numbers are x, y, z of the F3 screen.',None,False))
    for a in range(0,len(WHERE),2):
        parts=[]
        for k,(n,p,s) in enumerate(WHERE[a:a+2]): parts+=[(('\n\n' if k else '')+n+'\n','dark_purple',True),(W(p)+'\n','dark_aqua',False),(s,None,False)]
        if sum(lines(x[0],x[2]) for x in parts)-len(parts)+1<=14: page(*parts)
        else:
            for n,p,s in WHERE[a:a+2]: page((n+'\n','dark_purple',True),(W(p)+'\n\n','dark_aqua',False),(s,None,False))
    for a in range(0,len(FAR),6):
        parts=[('OUT ON THE ISLANDS\n','dark_purple',True)]
        for n,p in FAR[a:a+6]: parts+=[(n+'\n',None,False),(W(p)+'\n','dark_aqua',False)]
        parts[-1]=(parts[-1][0].rstrip(),*parts[-1][1:]); page(*parts)
    page(('IF A TERMINAL STAYS EMPTY\n\n','dark_purple',True),('Do not break anything. Go to the drawers: a hit takes one, sneak and hit takes a stack, a right click puts things in.',None,False))
    page(('TO FIX IT\n\n','dark_purple',True),('Look for a gap in the storage cables where somebody dug last. An Inventory Connector on any wall of drawers and a Storage Terminal on the connector: that wall works again at once.',None,False))
    page(('IF YOU FALL\n\n','dark_purple',True),('Sleep in this bed once, then you wake up here. Walk through the gate: armour, blade, tools and a totem jump to you. Food and rockets are next door.',None,False))
    return '{Book:{id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:"Where Everything Is",author:"The Architect",pages:['+','.join(pages)+']}}},Page:0}'
def bedroom(): bed(); heart(); lounge(); bath(); reef(); dressing(); study(); tree(); balcony(); power()
def build():
    underside(BX,BZ,BR+3,15,seed=3); underside(AX,AZ,AR,9,seed=8); armoury_shell(); gate_shell(); bedroom_shell(); light(); tower_door_and_bridge(); cut_doors(); gate(); armoury(); bedroom(); cables()
def link():
    """the great storage reaches the suite: hidden in the rock below the tower, up inside its wall and through the bridge"""
    import d_feed as FE
    C=FE.nets(); big=max((c for c in C if any(abs(x-60)<=30 and abs(z+30)<=30 and 136<=y<=156 for x,y,z in c)),key=len); print('suite: great storage has',len(big),'cables')
    new,fr=FE.way([c for c in big if 20<=c[0]<=100 and -70<=c[2]<=10],[(22,F-1,-62)],set(big),130,206,'storage to the suite'); fixkit.tom([c for c in new if c!=(22,F-1,-62)],{c:l for c,l in fr.items() if c!=(22,F-1,-62)}); return new
def cables():
    link()
    fixkit.tom(sorted(NET),{c:'{id:"%s"}'%(s if ':' in s else 'minecraft:'+s).split('[')[0] for c,s in LOOK.items()})
    for c in CORE: fixkit.wake(*c,'toms_storage:inventory_cable_connector[facing=down]'); fixkit.merge(*c,FIRST)
    print('suite: storage cable',len(NET),'painted',len(LOOK))
