"""The Mystic Fields: a floating island of its own on which the whole Mystical Agriculture chapter can be played.
An amphitheatre open to the south: the infusion altar in the middle, six fields in the colours of the six essences on three steps around it, the awakening altar under a dragon on the summit,
behind the waterfall the ore grotto, two glass houses for machines and souls.  Local coordinates only; u = x-CX (east), w = z-CZ (south)."""
import math, random
import numpy as np
import kit, fixkit
from kit import *; from land import *; from arch import *; from props import *; from tech import *; from rooms import *
import sculpt as SC
CX,CZ=-48,-98
LG,LP,LA,LB,LC,LS=154,156,158,161,164,170            # ground blocks: front lawn, altar place, the three steps of fields, summit
M='mysticalagriculture:'; MD='mysticalagradditions:'; DT='dawnoftimebuilder:'
TIER=['inferium','prudentium','tertium','imperium','supremium','insanium']; COL=['lime','green','orange','light_blue','red','purple']; HEX=['#b8e020','#35d04a','#ff9a3c','#4db4ff','#ff5a4a','#c46bff']
MARB=DT+'marble'; COPE=DT+'marble'; WALL=Mix(('stone_bricks',5),('mossy_stone_bricks',2.4),('cracked_stone_bricks',1),('andesite',1),noise=4,seed=711,jit=.5)
CLIFF=Mix(('stone',4),('andesite',2.5),('tuff',2),('mossy_cobblestone',1),noise=5,seed=712,jit=.5)
# fields: centre (u,w), ground height
FIELD=[(-14,16,LA),(14,16,LA),(-20,2,LB),(20,2,LB),(-18,-17,LC),(18,-17,LC)]
SUM=(0,-24,9.4)                                        # summit: centre and radius
def P1(u,y,w,s,be=None): put1(CX+u,y,CZ+w,s,be)
def GT(u,y,w): return get(CX+u,y,CZ+w)
def F1(u0,y0,w0,u1,y1,w1,p): fill(CX+u0,y0,CZ+w0,CX+u1,y1,CZ+w1,p)
def level(X,Z):
    """height of the steps, without stairs: walls between them in the middle, soft slopes further out"""
    u,w=X-CX,Z-CZ; a=np.abs(u); r=np.hypot(u,w); bow=np.maximum(a-25,0); so=.02+3.4*smooth(26,31,a); wob=1.6*(n2(X,Z,9,2,720)-.5)*2*smooth(26,32,a)
    q=lambda b:smooth(-so,so,b+wob-w)
    L=LG+(LA-LG)*q(21.4-.03*np.maximum(a-19,0)**2)+(LB-LA)*q(7.4+.2*bow)+(LC-LB)*q(-11.4-.55*bow)
    L[(a<=7.4)&(w>6)]=LG; L[(a<=7.4)&(w>6)&(w<=14.4)]=LP; L[(a<=7.4)&(w>14.4)&(w<=15.4)]=LP-1
    L[r<=10.6]=LP; L[(a<=6.4)&(w<=-8)&(w>=-14.4)]=LP
    d=np.hypot(u-SUM[0],np.where(w<SUM[1],.6,1.)*(w-SUM[1])); L[(d<=SUM[2])&(w<-14.4)]=LS
    back=(w<-24)&(d>SUM[2]); q_=np.clip(1-(d-SUM[2])/6.5,0,1); L[back]=np.maximum(L[back],np.round(LC+(LS-LC)*q_[back]**1.3+1.2*(n2(X,Z,5,2,721)[back]-.5)*2*q_[back]))
    return L
def island():
    global I
    I=Isle(CX,CZ-1,30,LB,26,701,ex=1.4,ez=1.22,amp=1,wob=.2,edge=.4); u,w=I.X-CX,I.Z-CZ
    d=(np.abs(u/43.)**2.4+np.abs((w+.5)/36.5)**2.4)**(1/2.4); I.f=1-d+.13*(n2(I.X,I.Z,14,3,702)-.5)*2*smooth(.5,.95,d)+.035*(n2(I.X,I.Z,5,2,703)-.5)*2; I.land=I.f>0
    for s in(-1,1): I.add(CX+s*36,CZ-7,9,.35); I.add(CX+s*36,CZ+3,9,.35)
    I.add(CX+25,CZ+27,6,.3); I.add(CX-22,CZ+27,7,.3); I.add(CX,CZ-34,10,.35)
    I.lev=level(I.X,I.Z); soft=np.where(I.lev<LG+.5,1.,0)*smooth(17,26,np.abs(u))
    I.top=I.lev+soft*1.2*(n2(I.X,I.Z,14,2,704)-.5)*2-1.0*(1-smooth(0,.035,I.f))
    t=np.clip(I.f*1.3,0,1); r=n2(I.X,I.Z,11,3,705); r2=1-np.abs(n2(I.X,I.Z,7,2,706)-.5)*2; g=t**.6*(.5+.8*r**1.5+.42*r2**4)
    I.bot=np.minimum(I.top-6,LG-4)-25*g*1.15-3*(n2(I.X,I.Z,5,2,707)-.5)
    q=np.hypot(u/17.,(w+20)/17.); I.bot=np.where(q<1.25,np.minimum(I.bot,133+14*np.clip(q-.35,0,1)**1.5+2*(n2(I.X,I.Z,5,2,708)-.5)),I.bot)      # rock around the grotto
    I.paint(top='grass_block'); print('island cells',int((kit.V>0).sum()-BASE0),'land',int(I.land.sum()),'top',int(I.T[I.land].min()),int(I.T[I.land].max()),'bottom',int(I.B[I.land].min())); return I
def walls():
    """retaining walls where the ground drops by two blocks or more: pilasters, coping, balustrade"""
    T=np.where(I.land,I.T,-99); P_=np.pad(T,1,constant_values=-99); n=0; RAIL=[]
    for a,b in zip(*np.nonzero(I.land)):
        h=T[a,b]; N=[P_[a+1+dz,b+1+dx] for dx,dz in((1,0),(-1,0),(0,1),(0,-1))]; lo=min([q for q in N if q>-50],default=h)
        if h-lo<2 or I.f[a,b]<.03: continue
        x,z=int(I.x[b]),int(I.z[a]); u,w=x-CX,z-CZ; crag=math.hypot(u-SUM[0],w-SUM[1])<=SUM[2]+7.5 and w<=-14
        for y in range(lo,h+1): put1(x,y,z,pick(CLIFF if crag else WALL,x,y,z))
        if not crag:
            if (x+z)%6==0:
                for y in range(lo+1,h): put1(x,y,z,'dawnoftimebuilder:marble')
            put1(x,h,z,COPE); RAIL.append((x,h,z))
        n+=1
    I.rail=RAIL; print('wall columns',n)
def stairs():
    """steps between the levels, three wide, on both sides"""
    ST=DT+'marble_stairs'
    def run(u0,w0,du,dw,y,n,half=1):
        """n steps up from (u0,w0) in direction (du,dw); y = ground height before the first step"""
        f=NAME[(du,dw)]
        for k in range(-1,n+1):
            for s in range(-half-1,half+2):
                u,w=u0+du*k+(dw and s),w0+dw*k+(du and s); top_=y+k+1; side=abs(s)==half+1
                if side:
                    if 0<=k<n:
                        for yy in range(y,y+n+1):
                            if yy<=y+n and (GT(u,yy,w)==0 or yy<=top_): P1(u,yy,w,pick(WALL,CX+u,yy,CZ+w) if yy<top_ else COPE) if yy<=top_ else None
                    continue
                if k<0: g0=y
                elif k>=n: g0=y+n
                else: g0=top_
                for yy in range(g0+1,g0+5): P1(u,yy,w,'air')
                if 0<=k<n: P1(u,g0,w,st(ST,facing=f,half='bottom')); [P1(u,yy,w,pick(WALL,CX+u,yy,CZ+w)) for yy in range(y-1,g0)]
                else: P1(u,g0,w,MARB)
                I.stair.add((CX+u,CZ+w))
    I.stair=set()
    for s in(-1,1):
        run(s*11,-5,s,0,LP,LB-LP)                         # altar place -> middle step
        run(s*8,9,s,0,LP,LA-LP)                           # altar place -> lower step
        run(s*13,7,0,-1,LA,LB-LA)                         # lower -> middle
        run(s*10,-9,0,-1,LB,LC-LB)                        # middle -> upper
        run(s*10,-16,0,-1,LC,LS-LC)                       # upper -> summit
def front_steps():
    """the way down to the lawn; after lawn(), whose path would lie over it"""
    ST=DT+'marble_stairs'
    for k,w in enumerate((14,15)):
        for u in range(-3,4): P1(u,LP-k,w,st(ST,facing='north',half='bottom')); [P1(u,y,w,'air') for y in range(LP-k+1,LP+4)]
def balustrade():
    R=DT+'marble_wall'
    for x,h,z in I.rail:
        if (x,z) in I.stair or get(x,h+1,z): continue
        u,w=x-CX,z-CZ
        if any(abs(u-a)<=5 and abs(w-b)<=5 for a,b,_ in FIELD): continue
        if any((x+i,z+j) in I.stair for i,j in((1,0),(-1,0),(0,1),(0,-1))): put1(x,h+1,z,MARB); put1(x,h+2,z,'betterend:iron_bulb_lantern_white' if 'betterend:iron_bulb_lantern_white' in B else 'lantern'); continue
        put1(x,h+1,z,R)
def field(k):
    """field number k (0..5): essence farmland over four layers of growth accelerators, seen through a glass front; water and lamp in the middle; a harvester on the north rim that hands everything to the store"""
    cu,cw,y=FIELD[k]; t=TIER[k]; c=COL[k]; FL=(MD if k==5 else M)+t+'_farmland[moisture=7]'; AC=M+(t if k<5 else 'awakened_supremium')+'_growth_accelerator'; LAN='betterend:iron_bulb_lantern_'+c
    for du in range(-5,6):
        for dw in range(-5,6):
            u,w=cu+du,cw+dw; ring=max(abs(du),abs(dw))==5
            for yy in range(y+1,y+6): P1(u,yy,w,'air')
            if ring:
                front=dw==5; P1(u,y,w,MARB if (du+dw)%2==0 else 'smooth_quartz')
                for yy in range(y-4,y):
                    if front: P1(u,yy,w,('dawnoftimebuilder:marble' if abs(du)==5 or du in(-2,2) else 'glass') if yy>=y-3 else pick(WALL,CX+u,yy,CZ+w))
                    else: P1(u,yy,w,pick(WALL,CX+u,yy,CZ+w))
            elif du==0 and dw==0:
                P1(u,y,w,'smooth_quartz_slab[type=bottom,waterlogged=true]'); [P1(u,yy,w,'sea_lantern' if yy==y-1 else MARB) for yy in range(y-4,y)]
                P1(u,y+1,w,DT+'marble_wall'); P1(u,y+2,w,DT+'marble_wall'); P1(u,y+3,w,LAN)
            else: P1(u,y,w,FL); [P1(u,yy,w,AC) for yy in range(y-(10 if k<2 else 4),y)]
    for du in(-5,5):
        for dw in(-5,5): P1(cu+du,y+1,cw+dw,DT+'marble_wall'); P1(cu+du,y+2,cw+dw,LAN)
def plaza():
    """the altar place: mosaic floor, ring of water, open colonnade, the infusion altar with its eight pedestals"""
    f=circle(CX,CZ,10.2); D=np.hypot(f.X-CX,f.Z-CZ); AN=np.degrees(np.arctan2(f.Z-CZ,f.X-CX))%360; SEC={0:3,1:1,2:0,3:2,4:4,5:5}
    GOLD='chisel:gold/bolted' if 'chisel:gold/bolted' in B else 'gold_block_polished'
    for a,b in zip(*np.nonzero(f.m)):
        x,z=int(f.x[b]),int(f.z[a]); d=D[a,b]; an=AN[a,b]; u,w=x-CX,z-CZ
        k=2.5 if 0 else int(((an+30)%360)//60)                 # six sectors; each has the colour of the field it points to
        c=COL[{0:3,1:1,2:0,3:2,4:4,5:5}[k]]
        s=MARB if (u+w)%2 else 'smooth_quartz'
        if d<=1.5: s='rechiseled:gold_block_polished'
        elif 4.4<d<=5.3: s=c+'_concrete'
        elif d<=4.4: s='polished_diorite' if (u*u+w*w)%3 else 'smooth_quartz'
        elif 8.5<d<=9.5 and not(abs(u)<=2 or abs(w)<=1): s='water[level=0]'
        put1(x,LP,z,s); put1(x,LP-1,z,'stone_bricks' if s!='water[level=0]' else 'prismarine_bricks')
        for y in range(LP+1,LP+4):
            if get(x,y,z): put1(x,y,z,'air')
    P1(0,LP+1,0,M+'infusion_altar')
    for u,w in((3,0),(-3,0),(0,3),(0,-3),(2,2),(2,-2),(-2,2),(-2,-2)): P1(u,LP+1,w,M+'infusion_pedestal')
    PIL=[(round(7.4*math.cos(math.radians(a))),round(7.4*math.sin(math.radians(a)))) for a in np.arange(22.5,360,45)]
    for i,(u,w) in enumerate(PIL):
        P1(u,LP+1,w,'chiseled_quartz_block'); [P1(u,LP+k,w,'quartz_pillar[axis=y]') for k in range(2,8)]; P1(u,LP+8,w,'chiseled_quartz_block')
    for a in range(0,360,2):
        u,w=round(7.4*math.cos(math.radians(a))),round(7.4*math.sin(math.radians(a))); P1(u,LP+9,w,MARB); P1(u,LP+10,w,'smooth_quartz_slab[type=bottom]')
    for i,(u,w) in enumerate(PIL): P1(u,LP+10,w,'rechiseled:gold_block_polished'); P1(u,LP+11,w,'pearlescent_froglight')
def octa(cx,cy,cz,r,h,shell,core):
    g=G(cx-r-1,cy-h-1,cz-r-1,cx+r+1,cy+h+1,cz+r+1); d=np.abs(g.x-cx)/r+np.abs(g.z-cz)/r+np.abs(g.y-cy)/h; put(g,(d<=1.02)&(g.v==0),shell); put(g,d<=.45,core)
def crystals():
    """six floating crystals in the colours of the essences over the ring of pillars; the middle stays open to the waterfall and the dragon"""
    for k,a in enumerate((135,45,180,0,225,-45)):
        x,z=CX+round(8.2*math.cos(math.radians(a))),CZ+round(8.2*math.sin(math.radians(a))); octa(x,LP+16+(k//2),z,1.7,3.2,COL[k]+'_stained_glass','glowstone')
def cliff():
    """summit front: an overhang from which the water falls into the pool; a ledge behind the water leads to the grotto"""
    for w in range(-15,-9):
        for u in range(-6,7):
            if math.hypot(u,w)<=9.6: continue
            deep=abs(u)<=5 and -13<=w<=-11
            if deep: P1(u,LP,w,'water[level=0]'); P1(u,LP-1,w,'water[level=0]'); P1(u,LP-2,w,'prismarine_bricks')
            else: P1(u,LP,w,'mossy_stone_bricks'); P1(u,LP-1,w,'stone_bricks'); P1(u,LP-2,w,'stone_bricks')
            for y in range(LP+1,LS+3): P1(u,y,w,'air')
    for w in(-14,-15):
        for u in range(-4,5):
            for y in range(LS-2-(w==-15),LS): P1(u,y,w,pick(CLIFF,CX+u,y,CZ+w))
            P1(u,LS,w,'water[level=0]' if abs(u)<=2 else 'mossy_stone_bricks')
    for u in range(-2,3): P1(u,LS,-16,'water[level=0]'); P1(u,LS,-13,'water[level=1]'); [P1(u,y,-13,'water[level=8]') for y in range(LP+1,LS)]
def grotto():
    """the cave of ores behind the water, a stair down to the heart of the island"""
    g=G(CX-13,LP-3,CZ-36,CX+13,LS-1,CZ-14); u,w=g.x-CX,g.z-CZ; no=.16*(n3(g.x,g.y,g.z,5,2,731)-.5)*2 if 'n3' in globals() else .16*(n2(g.x+g.y*1.7,g.z-g.y*.9,5,2,731)-.5)*2
    d=np.sqrt((u/9.6)**2+((w+25.2)/8.0)**2+(np.maximum(g.y-(LP+1),0)/9.2)**2)+no
    inside=(d<=1)&(g.y>LP)&(g.y<=LP+9); tun=(np.abs(u)<=1.2)&(w>=-20)&(w<=-15)&(g.y>LP)&(g.y<=LP+4-(np.abs(u)>.5)); rock_=(g.v>0)&~inside&~tun
    shell=rock_&(d<=1.42)&(g.y>LP)&(w<=-17); q=n2(g.x+g.y*2.3,g.z+g.y*1.1,3.2,2,741); zone=np.arctan2(w+25.2,u)       # west: inferium, north: prosperity, east: souls
    west=u<-3.2; east=u>4.2; put(g,shell&east,Mix((M+'soulstone',5),(M+'soulstone_cobble',1),noise=3,seed=742)); put(g,shell&west&(q>.56),M+'inferium_ore'); put(g,shell&~west&~east&(q>.53),M+'prosperity_ore'); put(g,shell&east&(q>.58),M+'soulium_ore')
    floor=rock_&(g.y==LP)&(d<=1.3)&(w<=-16); put(g,floor,Mix(('stone_bricks',4),('mossy_stone_bricks',2),('cracked_stone_bricks',1.5),('andesite',1),noise=3,seed=743)); put(g,inside|tun,'air')
    n={k:int((g.v==sid(M+k)).sum()) for k in('inferium_ore','prosperity_ore','soulium_ore')}; print('ores',n)
    for k in range(1,9):                                                                 # stair down on the west side
        for u_ in(-6,-5):
            w_=-24+k; gr=LP-k; P1(u_,gr,w_,st('stone_brick_stairs',facing='north',half='bottom')); P1(u_,gr-1,w_,'stone_bricks')
            for y in range(gr+1,max(gr+4,LP+1)): P1(u_,y,w_,'air')
    for w_ in range(-15,-3):
        for u_ in(-6,-5):
            P1(u_,LP-8,w_,'stone_bricks'); [P1(u_,y,w_,'air') for y in range(LP-7,LP-4)]
    for w_ in range(-24,-17): P1(-4,LP+1,w_,'stone_brick_wall')
    for w_ in(-24,-21,-18): P1(-4,LP+2,w_,'waxed_oxidized_copper_lantern[hanging=false]')
    for w_ in(-14,-10,-6): P1(-6,LP-5,w_,'waxed_oxidized_copper_lantern[hanging=true]') if GT(-6,LP-4,w_) else None
    n=0                                                                                  # glow berries hang from the roof of the cave and light it
    for u_,w_ in((-6,-27),(-3,-30),(-3,-24),(0,-27),(0,-21),(3,-29),(3,-23),(6,-26),(7,-22),(-7,-31),(6,-31)):
        top=next((y for y in range(LP+3,LP+12) if GT(u_,y,w_)),None)
        if top is None or top-LP<6 or GT(u_,LP+1,w_): continue
        L=min(3,top-LP-4)
        for k in range(1,L+1): P1(u_,top-k,w_,'cave_vines[age=25,berries=true]' if k==L else 'cave_vines_plant[berries=true]')
        n+=1
    for L_ in(((7,-21),(6,-21),(6,-20)),((8,-25),(7,-25),(7,-26)),((7,-29),(6,-29),(6,-30))):   # lamps on posts in front of the dark soul stone in the east
        u_,w_=next(((a,b) for a,b in L_ if GT(a,LP,b) and GT(a,LP+1,b)==0 and GT(a,LP+2,b)==0),(None,None))
        if u_ is None: print('no room for a post',L_); continue
        P1(u_,LP+1,w_,'stone_brick_wall'); P1(u_,LP+2,w_,'waxed_oxidized_copper_lantern[hanging=false]'); n+=1
    print('hanging lights and posts in the grotto',n)
def heart():
    """round room under the altar: the three tesseracts"""
    f=circle(CX,CZ,6.4); y=148; f.fill(f.m,y,y,Mix(('polished_deepslate',3),('deepslate_tiles',2),noise=3,seed=751)); f.fill(f.m,y+1,y+5,'air')
    for a,b in zip(*np.nonzero(f.grow()&~f.m)):
        for yy in range(y,y+7):
            i=get(int(f.x[b]),yy,int(f.z[a]))
            if i: put1(int(f.x[b]),yy,int(f.z[a]),'deepslate_bricks')
    for a,b in zip(*np.nonzero(f.m)):                                                    # ceiling: dark tiles with a ring of copper and lamps on chains
        X,Z=int(f.x[b]),int(f.z[a]); r=math.hypot(X-CX,Z-CZ)
        if get(X,y+6,Z): put1(X,y+6,Z,'waxed_oxidized_cut_copper' if 3.4<r<=4.4 else 'chiseled_deepslate' if r<=1 else 'deepslate_tiles')
    for u,w in((3,2),(-3,2),(0,-4),(4,-1)): P1(u,y+5,w,'waxed_oxidized_copper_lantern[hanging=true]')
    for u in(-6,-5): [P1(u,yy,-4,'air') for yy in range(y+1,y+4)]; [P1(u,yy,-3,'air') for yy in range(y+1,y+4)]
    for u in(-2,0,2): P1(u,y,0,'rechiseled:gold_block_polished'); P1(u,y+1,0,'tesseract:tesseract')
    for a in range(6):
        u,w=round(5.4*math.cos(math.radians(a*60+30))),round(5.4*math.sin(math.radians(a*60+30)))
        if (u,w) in((-5,-3),): continue
        for yy in range(y+1,y+6): P1(u,yy,w,'quartz_pillar[axis=y]' if yy in(y+1,y+5) else 'sea_lantern' if yy==y+3 else COL[(1,0,2,4,5,3)[a]]+'_stained_glass')
def summit():
    """the awakening altar between air, earth, water and fire, under the dragon"""
    cu,cw,r=SUM; f=circle(CX+cu,CZ+cw,7.4); D=np.hypot(f.X-CX-cu,f.Z-CZ-cw)
    for a,b in zip(*np.nonzero(f.m)):
        x,z=int(f.x[b]),int(f.z[a]); d=D[a,b]; u,w=x-CX-cu,z-CZ-cw
        if CZ+cw+7>z>=CZ-17 and abs(x-CX)<=3 and z>=CZ-17: 
            if z>=CZ-16: continue
        s=MARB if (u+w)%2 else 'smooth_quartz'
        if d>6.5: s='polished_blackstone'
        elif 4.2<d<=5.2: s='polished_blackstone_bricks'
        elif d<=1.4: s='rechiseled:gold_block_polished'
        put1(x,LS,z,s); put1(x,LS-1,z,'stone_bricks'); [put1(x,y,z,'air') for y in range(LS+1,LS+5)]
    y=LS+1; P1(cu,y,cw,M+'awakening_altar')
    for u,w in((3,0),(-3,0),(0,3),(0,-3)): P1(cu+u,y,cw+w,M+'awakening_pedestal')
    EL=[((-2,-2),'white_stained_glass','air'),((2,-2),'lime_stained_glass','earth'),((-2,2),'light_blue_stained_glass','water'),((2,2),'orange_stained_glass','fire')]
    for (u,w),gl,_ in EL: P1(cu+u,LS,cw+w,gl); P1(cu+u,LS-1,cw+w,'sea_lantern'); P1(cu+u,y,cw+w,M+'essence_vessel')
def dragon_():
    """the black dragon behind the awakening altar: it sits upright, wings spread, its tail around the summit, its head looks over the waterfall"""
    DK=Mix(('black_concrete',5),('blackstone',2.2),('obsidian',1.4),('polished_blackstone',1.4),noise=2.4,seed=761,jit=.5); BE_=Mix(('purple_terracotta',2),('crying_obsidian',1),('purpur_block',1.2),noise=2,seed=762); y=LS
    P=[(9.5,y+1,-26.5,.5),(12,y+1.1,-29.5,.8),(12.2,y+1.3,-33.5,1.2),(8.6,y+1.8,-37,1.7),(3.6,y+2.8,-38.3,2.4),(0,y+4.4,-37.6,3.1),(0,y+7.6,-36.2,3.2),(0,y+10.8,-34.4,2.7),(0,y+13.2,-32,2.0),(0,y+14.8,-29.4,1.6),(0,y+15.2,-26.8,1.4)]
    Q=lambda a,b,c,r:(CX+a,b,CZ+c,r)
    for s in(-1,1):
        SC.ell(np.array([CX+s*3.2,y+2.8,CZ-35.6]),(2.6,2.4,1.8),DK,90,0); SC.body([Q(s*3.6,y+2.2,-35,1.4),Q(s*4,y+1.2,-32.6,1.0)],DK)
        SC.body([Q(s*2.3,y+9.6,-33.4,1.3),Q(s*4.6,y+6.2,-31.6,1.05),Q(s*3.8,y+1.6,-31.6,.9)],DK)
        for k in(-1,0,1): put1(CX+s*4+k,y+1,CZ-30,'bone_block[axis=z]'); put1(CX+s*4+k,y+1,CZ-31,'polished_blackstone')
    S_=SC.dragon([Q(*q) for q in P],.6,DK,BE_,'purple_stained_glass','polished_blackstone',eye='pearlescent_froglight[axis=y]',spike='obsidian',head=(90,-20),wings=((WT,1),(WT,-1)),span=21,up=.45,legs=False)
    if 0: print('dragon spine',[(i,round(float(q[0]-CX),1),round(float(q[1]-y),1),round(float(q[2]-CZ),1)) for i,q in enumerate(S_)][::6])
WT=.72
def glasshouse(s,name_,tint):
    """a long glass house on the middle step; s = -1 west, 1 east; its door looks to the altar"""
    cu,cw=s*36,-2; y=LB; CO='waxed_oxidized_cut_copper'; RIB='waxed_oxidized_copper'; post=(-8,-5,-2,2,5,8); hv={4:2,3:3,2:4,1:4,0:5}
    for du in range(-5,6):
        for dw in range(-9,10):
            for yy in range(y+1,y+13): P1(cu+du,yy,cw+dw,'air')
            if max(abs(du)-4,abs(dw)-8)>0: P1(cu+du,y,cw+dw,'stone_bricks' if (du+dw)%3 else 'mossy_stone_bricks'); continue
            e=abs(du)==4; g_=abs(dw)==8; P1(cu+du,y,cw+dw,CO if e or g_ else ('smooth_quartz' if (du+dw)%2 else 'polished_diorite')); P1(cu+du,y-1,cw+dw,'stone_bricks')
            if abs(du)==4 or g_:
                po=(abs(du)==4 and dw in post) or (g_ and abs(du) in(2,4)); P1(cu+du,y+1,cw+dw,MARB)
                for yy in range(y+2,y+5): P1(cu+du,yy,cw+dw,RIB if po else 'glass')
                P1(cu+du,y+5,cw+dw,CO)
            top=y+5+hv[abs(du)]; low=y+6 if abs(du)==4 else y+5+hv[abs(du)+1]+1; rib=dw in post
            for yy in range(min(low,top),top+1): P1(cu+du,yy,cw+dw,CO if rib or du==0 else 'glass')
            if g_ and abs(du)<4:
                for yy in range(y+6,min(low,top)): P1(cu+du,yy,cw+dw,tint+'_stained_glass' if abs(du)+abs(yy-y-7)<=1 else 'glass')
    for dw in post: P1(cu,y+11,cw+dw,'waxed_oxidized_copper_chain[axis=y]') if 0 else P1(cu,y+11,cw+dw,'waxed_oxidized_cut_copper_slab[type=bottom]')
    for dw in(-8,8): P1(cu,y+11,cw+dw,CO); P1(cu,y+12,cw+dw,'waxed_oxidized_lightning_rod[facing=up]' if 'minecraft:waxed_oxidized_lightning_rod' in B else 'lightning_rod[facing=up]')
    for dw in(-1,0,1):                                                                      # door to the altar side
        for yy in range(y+1,y+4): P1(cu-s*4,yy,cw+dw,'air')
        P1(cu-s*4,y+4,cw+dw,CO)
    for du in(-1,0,1):                                                                      # door at the south end
        for yy in range(y+1,y+4): P1(cu+du,yy,cw+8,'air')
        P1(cu+du,y+4,cw+8,CO)
    for dw in(-5,0,5): P1(cu,y+9,cw+dw,'waxed_oxidized_copper_chain[axis=y]'); P1(cu,y+8,cw+dw,'waxed_oxidized_copper_lantern[hanging=true]')
def lawn():
    """garden in front: pond with fountain, paths, crafting pavilion in the west, gate and bridge in the east"""
    PAL=Mix(('calcite',4),('smooth_quartz',2),('polished_diorite',1.5),('diorite',1),noise=3,seed=771); ED=Mix(('stone_bricks',2),('mossy_stone_bricks',1),noise=3,seed=772)
    path(I,[(CX,CZ+15),(CX,CZ+23)],2.2,PAL,ED); path(I,[(CX,CZ+22),(CX+9,CZ+24),(CX+18,CZ+26),(CX+25,CZ+27)],1.6,PAL,ED,seed=1); path(I,[(CX,CZ+22),(CX-9,CZ+24),(CX-16,CZ+26),(CX-21,CZ+27)],1.6,PAL,ED,seed=2)
    path(I,[(CX,CZ+30),(CX,CZ+35)],1.8,PAL,ED,seed=3); path(I,[(CX+9,CZ+24),(CX+6,CZ+30),(CX,CZ+33),(CX-6,CZ+30),(CX-9,CZ+24)],1.3,PAL,ED,seed=4)
    fountain(CX,LG,CZ+27,3,tiers=2); gazebo(CX-22,LG,CZ+27,r=4,R=('waxed_oxidized_cut_copper','waxed_oxidized_cut_copper_stairs','waxed_oxidized_cut_copper_slab'),h=4,roofh=5)
def gate():
    x,z=CX+26,CZ+28; Q=dict(deck=Mix(('smooth_quartz',4),('calcite',1.5),('polished_diorite',1),noise=3,seed=3),edge='waxed_oxidized_cut_copper',under=Mix(('smooth_quartz',4),('calcite',2),noise=4,seed=4),rail=DT+'marble_wall',slab='smooth_quartz_slab',eslab='waxed_oxidized_cut_copper_slab')
    bridge((x,LG+1,z),(-3,159,-62),3,Q,rise=1.2,step=5)
def underside():
    """crystals that hang from the rock"""
    R=random.Random(781); n=0
    for _ in range(400):
        a=R.uniform(0,6.283); q=R.uniform(.25,.9); x,z=round(CX+math.cos(a)*43*q),round(CZ+math.sin(a)*36*q)
        if not I.on(x,z): continue
        b=int(I.B[I.i(x,z)]); u,w=x-CX,z-CZ; k=(1 if u>0 else 0) if w>9 else ((3 if u>0 else 2) if w>-10 else (5 if u>0 else 4)); h=R.uniform(4,9); r=R.uniform(1.1,1.9)
        SC.crystal(x,b+2,z,-h,r,'x') if 0 else None
        for yy in range(int(h)+1):
            rr=r*(1-yy/h)**.8
            for i in(-1,0,1):
                for j in(-1,0,1):
                    if abs(i)+abs(j)<=rr+.2 and get(x+i,b-yy,z+j)==0: put1(x+i,b-yy,z+j,COL[k]+'_stained_glass' if (i or j) else ('glowstone' if yy%3==1 else COL[k]+'_stained_glass'))
        n+=1
        if n>=26: break
def flora():
    """trees in the colours of the fields, hedges and flower beds"""
    LEAF=['promenade:mikado_maple_leaves','promenade:sap_maple_leaves','promenade:fulvous_maple_leaves','betternether:rubeus_leaves','promenade:vermilion_maple_leaves','betterend:pythadendron_leaves']; WOOD=['birch_wood','oak_wood','spruce_wood','dark_oak_wood','dark_oak_wood','dark_oak_wood']
    HALF=[[(-28,16,10,3.6),(-31,24,8,3),(-37,14,8,2.8)],[(28,16,10,3.6),(36,21,8,2.8),(37,13,8,2.8)],[(-28,-8,9,3.0),(-41,-14,8,2.8)],[(28,-8,9,3.0),(41,-14,8,2.8)],[(-28,-20,11,4),(-20,-28,9,3.4),(-35,-20,8,3)],[(28,-20,11,4),(20,-28,9,3.4),(35,-20,8,3)]]
    for k,L in enumerate(HALF):
        lf=st(LEAF[k],persistent='true') if 'persistent' in B[LEAF[k]]['p'] else LEAF[k]
        for i,(u,w,h,c) in enumerate(L):
            x,z=CX+u,CZ+w
            if not I.on(x,z): print('tree off land',k,u,w); continue
            tree(x,int(I.T[I.i(x,z)])+1,z,h=h,crown=c,wood=WOOD[k],leaf=lf,seed=730+k*7+i,trunk=.8,branches=4)
    FL=[[('dandelion',3),('sunflower[half=lower]',1,'sunflower[half=upper]'),('short_grass',3)],[('fern',3),('lily_of_the_valley',2),('short_grass',4)],[('orange_tulip',3),('torchflower',2),('short_grass',3)],[('blue_orchid',3),('cornflower',3),('short_grass',3)],[('poppy',3),('red_tulip',2),('rose_bush[half=lower]',1,'rose_bush[half=upper]'),('short_grass',3)],[('allium',4),('lilac[half=lower]',1,'lilac[half=upper]'),('short_grass',3)]]
    for k in range(6):
        s=1 if k%2 else -1; lo,hi=((8.5,40),(-11,8.5),(-40,-11))[k//2]
        scatter(I,FL[k],dens=.42,sc=8,seed=k,where=lambda X,Z,s=s,lo=lo,hi=hi:((X-CX)*s>0)&(Z-CZ>lo)&(Z-CZ<=hi))
def build(parts='all'):
    global BASE0
    BASE0=int((kit.V>0).sum())
    island(); walls(); stairs(); plaza(); summit(); cliff(); grotto(); heart(); [field(k) for k in range(6)]; balustrade(); glasshouse(-1,'Workshop','lime'); glasshouse(1,'Soul House','purple'); lawn(); front_steps(); gate(); dragon_(); crystals(); flora(); underside()
    if parts=='all': import d_mystic2 as M2; M2.build(globals())
if __name__=='__main__':
    import sys, view, time; t=time.time(); view.load(kit.BASE+'/d_caps.npz'); old=kit.V.copy(); BEo=dict(kit.BE); build(); connect((CX-50,120,CZ-45,CX+50,200,CZ+45))
    d=(kit.V!=old); taken=d&(old>0); print('changed cells',int(d.sum()),'over old blocks',int(taken.sum()),'unknown',kit.UNKNOWN,round(time.time()-t,1),'s'); np.savez_compressed(kit.BASE+'/d_mystic.npz',v=kit.V,s=np.array(kit.S))
