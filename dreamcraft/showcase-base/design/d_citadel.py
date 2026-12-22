"""Main island: the Dreamkeeper's Citadel"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *
CX,CZ,GY=60,-30,160; PL=165   # plinth top
W=Mix(('quartz_bricks',5),('chisel:small_bricks/quartz',2.2),('dawnoftimebuilder:marble',1.6),('calcite',1.3),('chisel:cracked_bricks/quartz',1),noise=4,seed=101,jit=.6)
WL=Mix(('polished_diorite',3),('diorite',1.5),('calcite',3),('quartz_bricks',2),noise=4,seed=102,jit=.6)
def WG(x,y,z):   # greyer at the foot, white above
    t=(y-PL)/9+ (rnd(x,y,z,7)-.5)*.5; return np.where(t<.35,WL(x,y,z),W(x,y,z)).astype(np.uint16)
STB=Mix(('stone_bricks',6),('cracked_stone_bricks',1.5),('andesite',1.6),('polished_andesite',1.2),('mossy_stone_bricks',1),noise=5,seed=103,jit=.6)
Q='smooth_quartz'; QP='quartz_pillar[axis=y]'; QT=('smooth_quartz','smooth_quartz_stairs','smooth_quartz_slab'); GD='rechiseled:gold_block_polished'
RF=Mix(('betternether:nether_reed_roof',1),seed=1); REED=('betternether:nether_reed_roof','betternether:nether_reed_roof_stairs','betternether:nether_reed_roof_slab')
GLASS=lambda x,y,z:GL(x,y,z)
_gl=['connectedglass:clear_glass_blue','connectedglass:clear_glass_purple','connectedglass:clear_glass_magenta','connectedglass:clear_glass_light_blue']
GL=Grad(lambda x,y,z:((y%13)/13.),*_gl[:3],dither=.18)
def window(x,y,z,f,w=3,h=11,glass=None,frame='purpur_block',mull=QP,point=1.25,deep=1,sill=True,trace=True):
    """pointed window: opening in the outer wall layer, glass behind it"""
    rx,rz=RIGHT[f]; ox,oz=D4[f]; glass=glass or GL; k=w//2
    top=lambda u:h-1-int(round(abs(u)*point)) if abs(u)<=k else -1
    for u in range(-k-1,k+2):
        for v in range(-1,h+1):
            px,pz=x+rx*u,z+rz*u; ins=abs(u)<=k and 0<=v<=top(u)
            if ins:
                put1(px,y+v,pz,'air'); q=(px-ox*deep,y+v,pz-oz*deep); put1(*q,mull if (w>=5 and u==0 and v<top(0)-1) or (w>=5 and abs(u)==k-0 and False) else pick(glass,*q))
            elif abs(u)<=k+1 and v<=max(top(u),top(u-1),top(u+1))+1: put1(px,y+v,pz,frame if isinstance(frame,str) else pick(frame,px,y+v,pz))
    if sill:
        for u in range(-k,k+1): put1(x+rx*u+ox,y-1,z+rz*u+oz,dirs('smooth_quartz_stairs[facing={b},half=top]',f))
def buttress(x,y0,z,f,h,pal=None,wid=1,pin=True):
    rx,rz=RIGHT[f]; ox,oz=D4[f]; pal=pal or WG
    for u in range(-(wid//2),wid-wid//2):
        for d,t in((1,h-3),(2,h-9),(3,h-15)):
            if t<=2: continue
            px,pz=x+rx*u+ox*d,z+rz*u+oz*d
            for y in range(y0,y0+t): put1(px,y,pz,pick(pal,px,y,pz) if (y-y0)%8 else Q)
            put1(px,y0+t,pz,dirs('smooth_quartz_stairs[facing={b},half=bottom]',f))
    if pin:
        px,pz=x+ox,z+oz; put1(px,y0+h-2,pz,Q)
def pinnacle(x,y,z,h=4):
    for i in range(h): put1(x,y+i,z,Q if i==0 else QP)
    put1(x,y+h,z,GD); put1(x,y+h+1,z,'quartz_block' if 0 else 'end_rod[facing=up]')
def cornice(foot,y,pal='smooth_quartz_stairs',band=GD,wallm=None):
    """a band and a row of upside-down stairs around a footprint, under the eaves"""
    m=foot.m if wallm is None else wallm; e=foot.edge(m); foot.fill(e,y-1,y-1,band)
    P=np.pad(m,1)
    out=foot.grow() & ~m if wallm is None else None
    if out is None: return
    for a,b in zip(*np.nonzero(out)):
        x,z=int(foot.x[b]),int(foot.z[a])
        for d,(dx,dz) in D4.items():
            if P[a+1+dz,b+1+dx]: put1(x,y,z,st(pal,facing=d,half='top')); break
LIL='purpur_block'; LILT=('purpur_block','purpur_stairs','purpur_slab'); LANT='additionallanterns:quartz_lantern'
def face_at(cx,cz,r,d,y):
    """outermost wall cell of a round tower in direction d"""
    dx,dz=D4[d]; k=round(r)+3
    while k>0 and get(cx+dx*k,y,cz+dz*k)==0: k-=1
    return cx+dx*k,cz+dz*k
def rwindow(cx,cz,r,d,y,w,h,glass=None,frame=LIL,sill=True):
    dx,dz=D4[d]; rx,rz=RIGHT[d]; k=w//2; X,Z=face_at(cx,cz,r,d,y)
    for u in range(-k-1,k+2):
        t=h-1-int(round(abs(u)*1.2)); tn=h-1-int(round((abs(u)-1)*1.2))
        for v in range(-1,h+1):
            px,pz=X+rx*u,Z+rz*u
            for dd in range(3):
                if get(px-dx*dd,y+v,pz-dz*dd): break
            px-=dx*dd; pz-=dz*dd
            if abs(u)<=k and 0<=v<=t: put1(px,y+v,pz,pick(glass or GL,px,y+v,pz))
            elif v<=max(t,tn)+1: put1(px,y+v,pz,frame)
        if sill and abs(u)<=k+1: put1(px+dx,y-1,pz+dz,dirs('purpur_stairs[facing={b},half=top]',d)) if get(px+dx,y-1,pz+dz)==0 else None
def dormer(cx,cz,r,d,y,R=REED,w=1):
    """a little gabled window on a roof"""
    dx,dz=D4[d]; rx,rz=RIGHT[d]; X,Z=face_at(cx,cz,r+2,d,y)
    for dep in range(-1,5):
        for u in range(-w-1,w+2):
            top=y+3+w-abs(u); px,pz=X-dx*dep+rx*u,Z-dz*dep+rz*u
            for yy in range(y-1,top): 
                if abs(u)<=w and (dep>=0): put1(px,yy,pz,'air' if dep>0 and yy>=y else (pick(GL,px,yy,pz) if abs(u)<w+0 and dep==0 and y<=yy<top-1 else Q))
            if abs(u)<=w+1: put1(px,top,pz,dirs(st(R[1],facing='{l}' if u>0 else '{r}'),d) if u else R[0])
def rtower(cx,cz,r,y0,h,roofh,wins=4,win=(3,8),floors=None,pal=None,R=REED,bands=(),over=1.4,tip=('gold_block','gold_block','end_rod[facing=up]'),a0=0,glass=None,crown=0,flare=.5,dorm=0,ring=True,pil=8):
    f=circle(cx,cz,r); pal=pal or WG; w=f.edge(n=1)
    f.fill(f.m,y0,y0+h,'air'); f.fill(w,y0,y0+h-1,pal)
    n=pil; rr=r+.5
    for k in range(n):
        a=a0+(k+.5)*2*math.pi/n; x,z=round(cx+math.cos(a)*rr),round(cz+math.sin(a)*rr)
        for y in range(y0,y0+h-(crown+1 if crown else 0)): put1(x,y,z,QP if (y-y0)%9 else Q)
    g1=f.grow()&~f.m
    if ring:
        f.fill(g1,y0-1,y0,'polished_diorite',only_air=True)
        for b in bands: f.fill(w,y0+b,y0+b,LIL); f.fill(w,y0+b-1,y0+b-1,GD); f.fill(g1,y0+b,y0+b,'smooth_quartz_slab[type=top]',only_air=True)
    for fl in(floors or [2]):
        for k,d in enumerate(D4):
            if k<wins: rwindow(cx,cz,r,d,y0+fl,win[0],win[1],glass)
    y=y0+h; rad=r
    if crown:   # wider top storey on corbels
        c0=y-crown; F=circle(cx,cz,r+1); E=F.edge(); P=np.pad(f.m,1)
        for a,b in zip(*np.nonzero(E)):
            x,z=int(F.x[b]),int(F.z[a]); an=math.atan2(z-cz,x-cx); d=max(D4,key=lambda q:D4[q][0]*(cx-x)+D4[q][1]*(cz-z)); put1(x,c0-1,z,st('smooth_quartz_stairs',facing=d,half='top'))
        F.fill(E,c0,y-1,W); F.fill(E,c0,c0,LIL); F.fill(E,y-1,y-1,GD); F.fill(F.m&~E,c0+1,y-1,'air')
        m=16
        for k in range(m):
            a=(k+.5)*2*math.pi/m; x,z=round(cx+math.cos(a)*(r+1)),round(cz+math.sin(a)*(r+1))
            for yy in range(c0+2,y-2): put1(x,yy,z,pick(glass or GL,x,yy,z) if k%2 else QP)
        rad=r+1
    else: cornice(f,y-1)
    top=cone(cx,cz,rad,y,roofh,R,over=over,flare=flare,tip=tip)
    if dorm:
        for d in list(D4)[:4]: dormer(cx,cz,rad,d,y+dorm,R)
    return top
def island():
    I=Isle(60,-10,82,GY,64,11,amp=3.5,wob=.30); I.flat(CX,CZ,50,GY,12); I.flat(60,40,24,GY-1,14); return I
def plinth():
    f=octagon(CX,CZ,42); e=f.edge(n=2,diag=True); f.fill(f.m,GY-3,PL-1,'stone'); f.fill(e,GY-3,PL-1,STB); f.fill(f.m,PL,PL,Mix(('polished_andesite',4),('stone_bricks',3),('chisel:small_bricks/andesite' if 'chisel:small_bricks/andesite' in B else 'andesite',2),noise=6,seed=9))
    o=f.edge(); f.fill(o,PL,PL,Q); f.fill(o,GY+1,GY+1,'polished_deepslate')
    g=f.grow()&~f.m
    # blind arches and buttresses in the retaining wall
    for k in range(8):
        a=k*math.pi/4; 
        for s in(-12,-6,0,6,12):
            nx,nz=math.cos(a),math.sin(a); x,z=CX+nx*42.5-nz*s,CZ+nz*42.5+nx*s
            if k==2 and abs(s)<=9: continue
            for y in range(GY-2,PL): put1(round(x),y,round(z),pick(STB,round(x),y,round(z)))
            put1(round(x),PL,round(z),Q)
    # balustrade
    P=np.pad(o,1)
    for a,b in zip(*np.nonzero(o)):
        x,z=int(f.x[b]),int(f.z[a]); s=(x+z)%5==0
        put1(x,PL+1,z,'dawnoftimebuilder:marble_wall' if 'dawnoftimebuilder:marble_wall' in B else 'diorite_wall')
        if (abs(x-CX)*3+abs(z-CZ))%7==0: put1(x,PL+1,z,Q); put1(x,PL+2,z,'additionallanterns:quartz_lantern' if 'additionallanterns:quartz_lantern' in B else 'lantern')
    return f
def body():
    # nave, transept, apse
    y0=PL+1; H=20; top=y0+H
    nave=rect(CX-9,CZ-34,CX+9,CZ+30); tr=rect(CX-34,CZ-9,CX+34,CZ+9)
    f=Foot(CX-36,CZ-46,CX+36,CZ+32,lambda X,Z:((np.abs(X-CX)<=9)&(Z>=CZ-34)&(Z<=CZ+30))|((np.abs(Z-CZ)<=9)&(np.abs(X-CX)<=34))|((np.hypot(X-CX,Z-(CZ-34))<=9.4)&(Z<CZ-33)))
    w=f.edge(n=2,diag=True); f.fill(f.m,y0,top+18,'air'); f.fill(w,y0,top-1,WG); f.fill(f.edge(),y0,y0,'polished_diorite'); f.fill(f.edge(),y0+13,y0+13,Q)
    cornice(f,top-1)
    # windows and buttresses
    for sx in(-1,1):
        fc='east' if sx>0 else 'west'
        for zc in(CZ-29,CZ-22,CZ-15,CZ+15,CZ+22):
            window(CX+9*sx,y0+3,zc,fc,3,13)
        for zc in(CZ-33,CZ-26,CZ-19,CZ-12,CZ+12,CZ+19,CZ+26): buttress(CX+9*sx,y0,zc,fc,H-1); pinnacle(CX+10*sx,top-3,zc)
    for sz in(-1,1):
        fc='south' if sz>0 else 'north'
        for xc in(CX-29,CX-22,CX-15,CX+15,CX+22,CX+29): window(xc,y0+3,CZ+9*sz,fc,3,13)
        for xc in(CX-33,CX-26,CX-19,CX-12,CX+12,CX+19,CX+26,CX+33): buttress(xc,y0,CZ+9*sz,fc,H-1); pinnacle(xc,top-3,CZ+10*sz)
    # roofs
    TR=('rechiseled:gold_block_polished','smooth_quartz_stairs','smooth_quartz_slab')
    gable(CX-34,CZ-9,CX+34,CZ+9,top,'x',REED,steep=1.55,trim=QT); gable_wall(CX-34,CZ-9,CX+34,CZ+9,top,'x',W,steep=1.55)
    gable(CX-9,CZ-34,CX+9,CZ+30,top,'z',REED,steep=1.55,trim=QT); gable_wall(CX-9,CZ-34,CX+9,CZ+30,top,'z',W,steep=1.55)
    # hollow under the roofs
    # rose windows in the gables
    for (x,z,fc) in((CX+34,CZ,'east'),(CX-34,CZ,'west')):
        window(x,y0+3,z,fc,5,15,point=1.1); buttress(x,y0,z-6,fc,H+2); buttress(x,y0,z+6,fc,H+2); rose(x,top+4,z,fc,3)
    # apse
    for k in range(5):
        a=math.pi+ (k+.5)*math.pi/5; x,z=round(CX+math.cos(a)*9.4),round(CZ-34+math.sin(a)*9.4)
        fc=max(D4,key=lambda d:D4[d][0]*math.cos(a)+D4[d][1]*math.sin(a))
        if k in(0,4,2): window(x,y0+3,z,fc,3,13)
    ap=Foot(CX-12,CZ-46,CX+12,CZ-33,lambda X,Z:(np.hypot(X-CX,Z-(CZ-34))<=10.6)&(Z<CZ-33)); roof(ap,lambda X,Z:top+17*np.clip(1-np.hypot(X-CX,Z-(CZ-34))/11.4,0,1),*REED)
    return top
def rose(x,y,z,f,r):
    rx,rz=RIGHT[f]; ox,oz=D4[f]
    for u in range(-r-1,r+2):
        for v in range(-r-1,r+2):
            d=math.hypot(u,v); px,pz=x+rx*u,z+rz*u
            if d<=r+.3:
                spoke=(u==0 or v==0 or abs(u)==abs(v)) and d>=1.2; put1(px,y+v,pz,Q if spoke and r>2 else pick(GL,px,y+v*2,pz)); 
                if d<1: put1(px,y+v,pz,'gold_block')
            elif d<=r+1.35: put1(px,y+v,pz,GD if (u+v)%2 else Q)
def facade():
    y0=PL+1; z=CZ+30
    for sx in(-1,1): rtower(CX+11*sx,z,4.4,y0,46,22,floors=[4,16],win=(1,7),bands=(13,26),crown=10)
    # portal: three receding arches
    for d,(w,h) in enumerate(((9,13),(7,12),(5,11))):
        arch(CX,y0,z+2-d,'south',w,h,None,point=.35,trim=Q if d!=1 else GD)
    for d in range(3): arch(CX,y0,z-d,'south',5,10,None,point=.35)
    for u in range(-6,7):
        for v in range(0,18):
            for d in(1,2):
                if get(CX+u,y0+v,z+d)==0 and abs(u)>4 or (v>12 and abs(u)<=6 and v<=17-abs(u)*.7+1): put1(CX+u,y0+v,z+d,pick(W,CX+u,y0+v,z+d))
    rose(CX,y0+19,z,'south',4); rose(CX,PL+1+20+6,z,'south',2)
def central():
    y0=PL+1+20; f=octagon(CX,CZ,11); w=f.edge(n=2,diag=True); H=40
    f.fill(f.m,y0-2,y0+H+16,'air'); f.fill(w,y0-1,y0+H-1,W); cornice(f,y0+H-1); f.fill(f.edge(),y0+17,y0+17,Q); f.fill(f.edge(),y0+18,y0+18,GD)
    for d,(dx,dz) in D4.items():
        x,z=CX+dx*11,CZ+dz*11; window(x,y0+21,z,d,5,16,point=1.1); 
        for s in(-1,1):
            rx,rz=RIGHT[d]; bx,bz=x+rx*s*5,z+rz*s*5
            for y in range(y0-1,y0+H+3): put1(bx+dx,y,bz+dz,QP if (y-y0)%9 else Q); 
            pinnacle(bx+dx,y0+H+3,bz+dz,3)
    # star chamber: open gallery with arches
    y1=y0+H; f2=octagon(CX,CZ,11); f2.fill(f2.m,y1,y1,'chisel:layer/quartz' if 'chisel:layer/quartz' in B else Q); f2.fill(f2.edge(),y1,y1,GD)
    o=octagon(CX,CZ,9); e=o.edge()
    for k in range(8):
        a=(k+.5)*math.pi/4; x,z=round(CX+math.cos(a)*9.2),round(CZ+math.sin(a)*9.2)
        for y in range(y1+1,y1+13): put1(x,y,z,QP if y-y1 not in(1,12) else GD)
        for (dx,dz) in((1,0),(-1,0),(0,1),(0,-1)): put1(x+dx,y1+1,z+dz,'smooth_quartz_slab') if get(x+dx,y1+1,z+dz)==0 else None
    o2=octagon(CX,CZ,10); o2.fill(o2.edge(n=2),y1+13,y1+14,W); cornice(o2,y1+14)
    top=cone(CX,CZ,10,y1+15,38,REED,over=1.6,flare=.62,tip=('gold_block','gold_block','end_rod[facing=up]'))
    f2e=f2.edge()
    for a,b in zip(*np.nonzero(f2e)):
        x,z=int(f2.x[b]),int(f2.z[a])
        if get(x,y1+1,z)==0: put1(x,y1+1,z,'dawnoftimebuilder:marble_wall' if 'dawnoftimebuilder:marble_wall' in B else 'diorite_wall')
    return y1,top
def corners():
    for sx in(-1,1):
        for sz in(-1,1): rtower(CX+24*sx,CZ+24*sz,6.4,PL+1,48,26,floors=[4,18],win=(3,8),bands=(14,28),crown=11,dorm=4)
def turrets():
    for k in range(8):
        a=(k+.5)*math.pi/4; x,z=round(CX+math.cos(a)*44),round(CZ+math.sin(a)*44)
        rtower(x,z,3.4,GY-2,24,14,floors=[10],win=(1,5),bands=(7,),crown=6,pal=lambda x,y,z:np.where(y<PL,STB(x,y,z),W(x,y,z)).astype(np.uint16),over=1.1)
def stairs():
    # grand stairs to the south
    n=(PL-GY); z0=CZ+42
    for i in range(n*2+2):
        z=z0+i; h=PL-i/2
        for x in range(CX-9,CX+10):
            top=h; k=int(round(top*2)); yy=(k)//2; half=k%2
            for y in range(GY-3,yy+1): put1(x,y,z,Q if abs(x-CX)>=8 else pick(STB,x,y,z))
            for y in range(yy+1,yy+6): put1(x,y,z,'air')
            if abs(x-CX)>=8: put1(x,yy+1,z,Q); put1(x,yy+2,z,'dawnoftimebuilder:marble_wall' if 'dawnoftimebuilder:marble_wall' in B else 'diorite_wall') if i%4 else put1(x,yy+2,z,Q)
            elif half: put1(x,yy+1,z,'smooth_quartz_slab')
    for x in range(CX-7,CX+8):
        for y in(PL+1,PL+2,PL+3): put1(x,y,z0,'air')
def moon(y,r=19,c2=(8,5)):
    """a crescent moon holding the Dream Star above the highest spire"""
    cx,cz=CX,CZ; g=G(cx-r-1,y-r-1,cz-3,cx+r+1,y+r+1,cz+3); d=np.hypot(g.x-cx,g.y-y); d2=np.hypot(g.x-(cx+c2[0]),g.y-(y+c2[1])); th=2.6*np.clip((r-d)/7,0,1)**.5
    m=(d<=r)&(d2>=r*.80)&(np.abs(g.z-cz)<=th)
    put(g,m,Mix(('pearlescent_froglight',3),('smooth_quartz',2),('ochre_froglight',1.2),('magic_vibe_decorations:quartz_crystal_lamp',1.4),noise=5,seed=5,jit=.5))
def dreamstar(y):
    cx,cy,cz=CX+7,y+4,CZ
    star(cx,cy,cz,9,Mix(('magic_vibe_decorations:citrine_crystal_lamp',2),('magic_vibe_decorations:diamond_crystal_lamp',1.4),('sea_lantern',1),seed=4),core='magic_vibe_decorations:rubellite_crystal_lamp')
    R=random.Random(4)
    for k in range(26):   # little stars around the moon
        a=R.uniform(0,6.28); d=R.uniform(23,40); x,yy,z=round(CX+math.cos(a)*d),round(y+math.sin(a)*d*.62),round(CZ+R.uniform(-20,20))
        if yy<250 or yy>316: continue
        put1(x,yy,z,R.choice(['magic_vibe_decorations:citrine_crystal_lamp','magic_vibe_decorations:diamond_crystal_lamp','magic_vibe_decorations:rubellite_crystal_lamp','magic_vibe_decorations:ametrine_crystal_lamp']))
        for (dx,dy,dz,f) in((1,0,0,'east'),(-1,0,0,'west'),(0,1,0,'up'),(0,-1,0,'down'),(0,0,1,'south'),(0,0,-1,'north')):
            if R.random()<.8: put1(x+dx,yy+dy,z+dz,f'end_rod[facing={f}]')
PATHQ=Mix(('chisel:small_bricks/andesite' if 'chisel:small_bricks/andesite' in B else 'andesite',2),('polished_andesite',3),('stone_bricks',2),('smooth_stone',1.5),('calcite',1.2),noise=3,seed=41,jit=.6)
EDGQ=Mix(('smooth_quartz',3),('polished_diorite',2),('calcite',1),seed=43)
BR=dict(W=(-19,-34),N=(68,-92),E=(141,2),SE=(118,52),S=(52,72))   # where the bridges start
def sakura(x,y,z,R,s=0):
    k=R.random(); leaf=Mix(('promenade:blush_sakura_blossoms[persistent=true]' if 'persistent' in B['promenade:blush_sakura_blossoms']['p'] else 'promenade:blush_sakura_blossoms',3),('cherry_leaves[persistent=true]',2),seed=s) if k<.5 else Mix(('promenade:cotton_sakura_blossoms[persistent=true]' if 'persistent' in B['promenade:cotton_sakura_blossoms']['p'] else 'promenade:cotton_sakura_blossoms',4),('cherry_leaves[persistent=true]',1),seed=s)
    tree(x,y,z,h=R.uniform(7,11),crown=R.uniform(3.6,5.2),wood='promenade:sakura_wood' if k<.5 else 'cherry_wood',leaf=leaf,seed=s,trunk=.8,branches=5)
def gardens(I):
    R=random.Random(77); GQ=GY
    ring=[(CX+math.cos(a)*54,CZ+math.sin(a)*54) for a in np.linspace(math.pi*.5,math.pi*2.5,25)]
    plaza(I,60,40,12); path(I,[(60,12),(60,28)],4.6,PATHQ,EDGQ); path(I,ring,2.2,PATHQ,EDGQ,n=8,lamps=LAMP_Q,every=16)
    nd=lambda p:min(ring,key=lambda q:math.hypot(q[0]-p[0],q[1]-p[1]))
    for k,(x,z) in BR.items():
        if k=='S': path(I,[(60,50),(58,60),(x,z)],2.6,PATHQ,EDGQ,lamps=LAMP_Q,every=10)
        else: q=nd((x,z)); path(I,[q,((q[0]+x)/2+2,(q[1]+z)/2),(x,z)],2.4,PATHQ,EDGQ,lamps=LAMP_Q,every=11)
    fy=I.h(60,40); fountain(60,fy,40,6)
    for k in range(8):
        a=(k+.5)*math.pi/4; x,z=60+math.cos(a)*10.6,40+math.sin(a)*10.6; f=max(D4,key=lambda d:-(D4[d][0]*math.cos(a)+D4[d][1]*math.sin(a))); bench(round(x),fy+1,round(z),f)
    for sx in(-1,1):
        gx,gz=60+sx*34,46; gazebo(gx,I.h(gx,gz),gz,4,REED); path(I,[(60+sx*12,41),(60+sx*22,45),(gx-sx*5,gz)],1.4,PATHQ,None)
        for (bx,bz,br) in((60+sx*19,33,3.4),(60+sx*18,52,3),(60+sx*11,24,2.6)): bed(I,bx,bz,br,['allium','pink_tulip','lilac','azure_bluet','lily_of_the_valley',('peony[half=lower]','peony[half=upper]'),'allium','pink_petals[flower_amount=4]'] if 0 else ['allium','pink_tulip','azure_bluet','lily_of_the_valley',('peony[half=lower]','peony[half=upper]'),'allium',('lilac[half=lower]','lilac[half=upper]')],seed=int(bx))
    # trees
    spots=[]
    for _ in range(900):
        a=R.uniform(0,6.28); d=82*math.sqrt(R.random())*1.05; x,z=60+math.cos(a)*d,-10+math.sin(a)*d
        if not I.on(x,z): continue
        i,j=I.i(x,z); 
        if I.f[i,j]<.045 or I.wet[i,j] or math.hypot(x-CX,z-CZ)<59 or math.hypot(x-60,z-40)<19: continue
        if I.path[max(0,i-3):i+4,max(0,j-3):j+4].any() or any(math.hypot(x-p,z-q)<(8.5) for p,q in spots) or any(math.hypot(x-60-s*34,z-46)<9 for s in(-1,1)): continue
        spots.append((x,z))
        if len(spots)>=46: break
    for n,(x,z) in enumerate(spots):
        y=I.h(x,z)+1
        if n%3!=0: sakura(round(x),y,round(z),R,n)
        else: tree(round(x),y,round(z),h=R.uniform(8,13),crown=R.uniform(4,5.5),wood='oak_wood' if n%2 else 'birch_wood',leaf=Mix(('oak_leaves[persistent=true]',3),('azalea_leaves[persistent=true]',1),('flowering_azalea_leaves[persistent=true]',.5),seed=n),seed=n,trunk=.9,branches=5)
    scatter(I,FLOW,dens=.42,sc=12,seed=1)
    ids=[sid(f'pink_petals[facing={f},flower_amount={n}]') for f in D4 for n in(2,3,4)]
    for (x,z) in spots:
        for _ in range(26):
            px,pz=round(x+R.gauss(0,3)),round(z+R.gauss(0,3))
            if I.on(px,pz):
                y=I.h(px,pz)
                if name(get(px,y,pz)) in('minecraft:grass_block','minecraft:moss_block') and get(px,y+1,pz)==0: put1(px,y+1,pz,S[R.choice(ids)])
def build():
    I=island()
    for p in BR.values(): I.add(*p,9,.3)
    I.pond(100,28,9,GY-2,3,seed=3,ex=1.3); I.paint(); plinth(); body(); corners(); turrets(); facade(); y1,top=central(); stairs(); moon(top+16); dreamstar(top+16); gardens(I); I.rocks(12); return I,y1,top
if __name__=='__main__':
    t=time.time(); I,y1,top=build(); print('built',round(time.time()-t,1),'s; star chamber',y1,'spire',top,kit.UNKNOWN); connect((-60,150,-130,170,319,95)); print(round(time.time()-t,1))
    bx=(-60,88,-130,175,319,100)
    shot('../pics/c_a.png',cam=(175,225,150),look=(60,195,-20),box=bx,size=(1300,1200),fov=70)
    shot('../pics/c_b.png',cam=(38,170,72),look=(66,186,-10),box=bx,size=(1300,900),fov=80)
    print(round(time.time()-t,1))
