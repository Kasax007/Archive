"""South-west: the wild island. The natural island stays; giant trees carry a treetop village, a pet sanctuary stands in the clearing"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from house import *
SOFT=('leaves','_log','_wood','vine','short_grass','fern','dandelion','daisy','sunflower','wildflower','poppy','bush','bamboo','cactus','moss_carpet','azalea','melon','cocoa','tulip','orchid','bluet','allium','cornflower','lily','sapling','flower','mushroom','stem')
def soft(i): n=name(i); return n!='minecraft:air' and any(q in n for q in SOFT) and 'flowering_azalea_planks' not in n
def ground(x,z,y0=140,y1=240):
    """top of the real ground, below trees and plants"""
    c=V[y0-Y0:y1-Y0+1,int(z)+HZ,int(x)+HX]
    for y in range(len(c)-1,-1,-1):
        if c[y] and not soft(int(c[y])): return y+y0
    return None
REED=fam('betternether:nether_reed_roof'); GREEN=Mix(('jungle_leaves[persistent=true]',5),('oak_leaves[persistent=true]',2),('azalea_leaves[persistent=true]',1.4),('flowering_azalea_leaves[persistent=true]',.5),noise=5,seed=8)
LANT='additional_lights:fire_for_standing_torch_s' if 0 else 'lantern[hanging=true]'
def giant(x,z,h=40,crown=11,trunk=2.6,seed=0,wood='jungle_wood',leaf=GREEN):
    """a giant tree on the natural ground, returns trunk positions by height"""
    y=ground(x,z); R=random.Random(seed); n=9; tree(x,y,z,h=h,crown=crown,wood=wood,leaf=leaf,seed=seed,trunk=trunk,branches=9,flat=.5,lean=.8,roots=True)
    for k in range(7):   # buttress roots reaching into the ground
        a=k*.9+seed; P=[]
        for i in range(9):
            q=trunk*1.1+i*.75; px,pz=x+math.cos(a+i*.05)*q,z+math.sin(a+i*.05)*q; g=ground(px,pz); 
            if g is None or abs(g-y)>7: break
            P.append((px,max(g+1.2*(1-i/8)+.2*(9-i)*.35,y+3.2-i*.8 if i<4 else g),pz))
        if len(P)>2: tube(P,lambda t:1.15-.7*t,wood)
    # hanging vines and lights below the crown
    for k in range(26):
        a=R.uniform(0,6.28); q=R.uniform(.45,1.25)*crown; px,pz=round(x+math.cos(a)*q),round(z+math.sin(a)*q)
        for yy in range(y+h+4,y+h-16,-1):
            if get(px,yy,pz)==0 and get(px,yy+1,pz) and 'leaves' in name(get(px,yy+1,pz)):
                m=R.randint(2,6)
                for j in range(m):
                    if get(px,yy-j,pz): break
                    put1(px,yy-j,pz,'cave_vines_plant[berries='+('true' if R.random()<.45 else 'false')+']' if j<m-1 else 'cave_vines[berries=true,age=25]')
                break
    return x,y,z
def treehouse(x,z,y,r=6,seed=0,R=REED,h=5,doors=('south','north'),big=False,wood='spruce'):
    """a round hut around the trunk on a railed deck"""
    RND=random.Random(seed*7+1); d=r+3; f=circle(x,z,d); keep=lambda m:m
    P=Mix((f'{wood}_planks',5),('stripped_spruce_log[axis=x]',.0001),('dark_oak_planks',1),seed=seed); tr=circle(x,z,2.4)
    W=Mix(('ecologics:azalea_planks' if seed%2 else 'ecologics:maple_planks',5),('stripped_oak_wood[axis=y]',.8),seed=seed+2); POST='stripped_dark_oak_log[axis=y]' 
    f.fill(f.m,y,y,P); f.fill(f.edge(),y,y,'stripped_dark_oak_wood[axis=y]'); trunkm=np.hypot(f.X-x,f.Z-z)<=2.45
    f.fill(f.m&~trunkm,y+1,y+h+8,'air'); f.fill(f.edge(),y+1,y+1,'dark_oak_fence')
    # struts from the trunk
    for k in range(8):
        a=k*math.pi/4+.39
        for t in np.linspace(0,1,14): put1(round(x+math.cos(a)*(2.2+t*(d-2.6))),round(y-6+t*5.4),round(z+math.sin(a)*(2.2+t*(d-2.6))),'dark_oak_wood[axis=y]')
    w=circle(x,z,r); e=w.edge(); ang=np.arctan2(w.Z-z,w.X-x); w.fill(e,y+1,y+h,W)
    post=np.abs(((ang/(2*math.pi)*12+.5)%1)-.5)*2*math.pi/12*r<.55; w.fill(e&post,y+1,y+h,POST); w.fill(e,y+h,y+h,'stripped_dark_oak_wood[axis=y]')
    win=e&~post&(np.abs(((ang/(2*math.pi)*12)%1)-.5)<.30); w.fill(win,y+2,y+3,'glass_pane')
    w.fill(w.m&trunkm[1:-1,1:-1] if 0 else w.m&(np.hypot(w.X-x,w.Z-z)<=2.45),y+1,y+h+6,'jungle_wood')
    for dn in doors:
        dx,dz=D4[dn]; px,pz=x+dx*r,z+dz*r
        for v in(1,2,3): put1(px,y+v,pz,'air')
        put1(px,y+1,pz,f'dark_oak_door[facing={OPP[dn]},half=lower]'); put1(px,y+2,pz,f'dark_oak_door[facing={OPP[dn]},half=upper]'); put1(px,y+3,pz,'dark_oak_wood')
        for s in(-1,1): qx,qz=px+dx+(s if dz else 0),pz+dz+(s if dx else 0); put1(qx,y+3,qz,f'wall_torch[facing={dn}]' if 0 else 'air')
        put1(px+dx,y+h,pz+dz,'lantern[hanging=true]')
    cone(x,z,r,y+h+1,9 if not big else 12,R,over=2.4,flare=.55); w.fill(w.m&(np.hypot(w.X-x,w.Z-z)<=2.45),y+h,y+h+12,'jungle_wood')
    # lanterns under the eaves, furniture on the deck and inside
    for k in range(8):
        a=k*math.pi/4+.2; px,pz=round(x+math.cos(a)*(r+2)),round(z+math.sin(a)*(r+2))
        for yy in range(y+h+3,y+h-2,-1):
            if get(px,yy,pz)==0 and get(px,yy+1,pz): put1(px,yy,pz,'lantern[hanging=true]'); break
    items=['bookshelf','crafting_table','barrel[facing=up]','potted_fern','raft:driftwood_lamp','ecologics:azalea_cabinet[facing=north]','tamacraft:plush' if 0 else 'cartography_table','composter','potted_azalea_bush','loom[facing=north]']
    for k in range(10):
        a=k*math.pi*2/10+.31; px,pz=round(x+math.cos(a)*(r-1.2)),round(z+math.sin(a)*(r-1.2))
        if get(px,y+1,pz)==0 and all(math.hypot(px-(x+D4[q][0]*r),pz-(z+D4[q][1]*r))>1.6 for q in doors): put1(px,y+1,pz,items[(k*3+seed)%len(items)])
    for k in range(3): a=k*2.1+seed; put1(round(x+math.cos(a)*(r-2)),y+h,round(z+math.sin(a)*(r-2)),'lantern[hanging=true]')
def ropebridge(p,q,sag=3.,w=1,slab='spruce_slab',rail='raft:rope_railing',post='stripped_dark_oak_log[axis=y]',lamp='lantern[hanging=true]'):
    """hanging bridge: a chain of slabs that sags in the middle"""
    (x0,y0,z0),(x1,y1,z1)=p,q; L=math.hypot(x1-x0,z1-z0); nx,nz=-(z1-z0)/L,(x1-x0)/L; cells={}
    for i in range(int(L*3)+1):
        t=i/(L*3); h=y0+(y1-y0)*t-sag*4*t*(1-t)
        for o in np.arange(-w-.0,w+.01,.5): k=(round(x0+(x1-x0)*t+nx*o),round(z0+(z1-z0)*t+nz*o)); cells.setdefault(k,[]).append((h,abs(o)))
    C={k:sum(a for a,_ in v)/len(v) for k,v in cells.items()}
    for (x,z),h in C.items():
        k=int(round(h*2)); top=(k-1)//2 if k%2 else k//2-1
        for v in range(1,5): 
            if get(x,top+v,z) and soft(get(x,top+v,z)): put1(x,top+v,z,'air')
        if get(x,top,z) and not soft(get(x,top,z)): continue
        put1(x,top,z,st(slab,type='bottom' if k%2 else 'top'))
        if any((x+a,z+b) not in C for a,b in((1,0),(-1,0),(0,1),(0,-1))) and get(x,top+1,z)==0 and rail: 
            if all(math.hypot(x-e[0],z-e[2])>1.7 for e in(p,q)): put1(x,top+1,z,rail)
    if lamp and L>14:      # lanterns hang below it, all of them about as far apart: nobody has to walk in the dark, and nothing appears on the boards
        n=max(1,round(L/8.5))
        for i in range(n):
            t=(i+.5)/n; c=(x0+(x1-x0)*t,z0+(z1-z0)*t); N=sorted((math.hypot(x-c[0],z-c[1]),x,z) for (x,z) in C)
            for _,x,z in N[:9]:
                k=int(round(C[(x,z)]*2)); top=(k-1)//2 if k%2 else k//2-1
                if slab not in name(get(x,top,z)) or get(x,top-1,z) or get(x,top-2,z): continue
                if k%2==0: put1(x,top,z,st(slab,type='double'))      # an upper slab: only a whole block has an underside a lantern can hang from in this place
                put1(x,top-1,z,'soul_lantern[hanging=true]' if math.hypot(x-75,z+176)<62 and lamp.startswith('lantern') else lamp); break      # soul lanterns do not melt the snow of the winter isle
    return C
def stairs_around(x,z,y0,y1,r,slab='spruce_slab',a0=0.,turn=1,deck=None):
    """a wooden stair that winds up around a trunk; deck=(inner radius, outer radius): it comes up through a railed deck whose boards are at y1"""
    n=(y1-y0)*2+(1 if deck else 0); per=.92/r; way={}
    for i in range(n+1):
        a=a0+turn*i*per; y=y0+i/2; yy=int(math.floor(y)); half=(y-yy)>=.5
        for q in np.arange(r-.6,r+1.3,.5):
            px,pz=round(x+math.cos(a)*q),round(z+math.sin(a)*q); way.setdefault((px,pz),(i,yy,half))
    for (px,pz),(i,yy,half) in way.items():
        for v in(1,2,3):
            c=get(px,yy+v,pz)
            if c and (deck and yy+v>=y1-9 and (i<n-1 or yy+v>y1) or soft(c) and 'jungle_wood' not in name(c)): put1(px,yy+v,pz,'air')      # head room, also through the struts and the boards of the deck
        c=get(px,yy,pz)
        if c==0 or soft(c) or deck and yy>=y1-9: put1(px,yy,pz,st(slab,type='top' if half else 'bottom'))
    for i in range(0,n+1):
        a=a0+turn*i*per; yy=int(math.floor(y0+i/2))
        if i%4==0 and yy+1<y1:
            px,pz=round(x+math.cos(a)*(r+1.7)),round(z+math.sin(a)*(r+1.7))
            if get(px,yy,pz)==0 and (px,pz) not in way: put1(px,yy,pz,'dark_oak_fence'); put1(px,yy+1,pz,'dark_oak_fence'); (put1(px,yy+2,pz,'lantern') if i%16==0 else None)
        if deck and i%6==3:      # a beam from the trunk carries every sixth step
            for q in np.arange(1.5,r+.8,.5):
                px,pz=round(x+math.cos(a)*q),round(z+math.sin(a)*q); c=get(px,yy-1,pz)
                if c==0 or soft(c): put1(px,yy-1,pz,'dark_oak_wood[axis=y]')
    if deck:      # railing around the opening in the deck: across at its low end, and along the open edge
        lo=[(px,pz) for (px,pz),(i,yy,half) in way.items() if y0+i/2+3.1>y1]; L=set(lo); m=min(way[q][0] for q in lo); a=a0+turn*(m-1.2)*per
        for q in np.arange(deck[0]+.6,deck[1]+.1,.4):
            px,pz=round(x+math.cos(a)*q),round(z+math.sin(a)*q)
            if (px,pz) not in L and get(px,y1,pz) and get(px,y1+1,pz)==0: put1(px,y1+1,pz,'dark_oak_fence')
        for (px,pz) in lo:
            for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
                q=(px+dx,pz+dz); d=math.hypot(q[0]-x,q[1]-z)
                if q in L or q in way or not deck[0]+.6<d<deck[1]-.6: continue
                if way[(px,pz)][0]<n-2 and get(q[0],y1,q[1]) and get(q[0],y1+1,q[1])==0: put1(q[0],y1+1,q[1],'dark_oak_fence')
    return a0+turn*n*per
RK=Mix(('stone',5),('andesite',2),('mossy_cobblestone',2),('tuff',1),noise=5,seed=12)
def terrace(cx,cz,r,y,seed=0,up=34,ex=1.,ez=1.,top=None):
    """an organic clearing: evens the ground out to y, rock below, grass on top; natural trees inside are taken away"""
    top=top or Mix(('grass_block',7),('moss_block',1.5),noise=6,seed=3); m=int(r*1.35*max(ex,ez))+2; cells=[]
    for x in range(cx-m,cx+m+1):
        for z in range(cz-m,cz+m+1):
            d=math.hypot((x-cx)/ex,(z-cz)/ez)/(r*(1+.42*(float(n2(np.float32(x),np.float32(z),r*.8,2,seed+40))-.5)))
            if d>=1.12: continue
            g=ground(x,z); 
            for yy in range(y+up,y,-1):
                q=get(x,yy,z)
                if q and (d<1 and (yy>y) or soft(q)): put1(x,yy,z,'air')
            if d>=1:
                if g is not None and g<y: [put1(x,yy,z,pick(RK,x,yy,z)) for yy in range(g,int(y-1-rnd(x,1,z,seed)*2)+1)]
                elif g is not None and g>y+1: pass
                continue
            bot=min(g,y) if g is not None else y-int(3+(1-d)*16*(.6+.8*float(n2(np.float32(x),np.float32(z),6,2,seed+9))))
            for yy in range(bot,y): put1(x,yy,z,pick(RK,x,yy,z) if yy<y-1 or d>.93 else 'dirt')
            put1(x,y,z,pick(top,x,y,z)); cells.append((x,z,d))
    return cells
def orphans(x0,y0,z0,x1,y1,z1):
    """natural leaves whose trunk is gone disappear, as they would in the game"""
    g=G(x0,y0,z0,x1,y1,z1); leaf=np.array(['leaves' in q and 'persistent=false' in q for q in S]); log=np.array([('_log' in q or '_wood' in q) for q in S]); L=leaf[g.v]; D=log[g.v]
    for _ in range(6):
        p=np.pad(D,1); D=D|((p[2:,1:-1,1:-1]|p[:-2,1:-1,1:-1]|p[1:-1,2:,1:-1]|p[1:-1,:-2,1:-1]|p[1:-1,1:-1,2:]|p[1:-1,1:-1,:-2])&L)
    g.v[L&~D]=0
def ringfence(cx,cz,r,y,fence='mcwfences:spruce_picket_fence',gate='north'):
    f=circle(cx,cz,r); e=f.edge()
    for a,b in zip(*np.nonzero(e)):
        x,z=int(f.x[b]),int(f.z[a]); g=ground(x,z)
        if g is not None and get(x,g+1,z)==0 and abs(g-y)<=2: put1(x,g+1,z,fence)
    dx,dz=D4[gate]; put1(cx+dx*r,y+1,cz+dz*r,f'spruce_fence_gate[facing={gate}]')
def egg(x,y,z,h=11,seed=0):
    """a huge spotted egg in a nest"""
    g=G(x-6,y,z-6,x+6,y+h,z+6); v=(g.y-y)/h; rr=h*.40*np.sqrt(np.clip(1-(2*np.clip(v,0,1)-1)**2,0,1))*(1.12-.42*v); d=np.hypot(g.x-x,g.z-z); m=(d<=rr+.2); a=np.arctan2(g.z-z,g.x-x)
    put(g,m,Mix(('white_concrete',5),('calcite',1),seed=seed)); band=np.abs((g.y-y)-h*.45-1.1*np.abs(((a/(2*math.pi)*7)%1)-.5)*3+.8)<.9; put(g,m&band,'lime_concrete'); put(g,m&(np.abs((g.y-y)-h*.45-1.1*np.abs(((a/(2*math.pi)*7)%1)-.5)*3-1.1)<.9),'light_blue_concrete')
    sp=noise3(g.x+0.*g.y+0.*g.z,g.y+0.*g.x,g.z+0.*g.x,2.6,seed+3)>.70; put(g,m&sp&(v>.62),'pink_concrete'); put(g,m&sp&(v<.3),'yellow_concrete')
    f=circle(x,z,6); d=np.hypot(f.X-x,f.Z-z); f.fill(f.m&(d>3.2),y,y,'hay_block'); f.fill(f.m&(d>4.2),y+1,y+1,'hay_block'); f.fill(f.edge(),y+2,y+2,'dawnoftimebuilder:thatch_wheat_slab[type=bottom]'); f.fill(f.edge(),y,y,'dawnoftimebuilder:thatch_wheat')
def aviary(x,z,y,r=13,h=14):
    """a glass house of froglass on a copper frame with a jungle garden and a pond"""
    f=circle(x,z,r); f.fill(f.m,y,y,Mix(('moss_block',4),('grass_block',3),('podzol',1),noise=4,seed=4)); f.fill(f.m,y+1,y+h+2,'air'); f.fill(f.edge(),y+1,y+2,'weathered_cut_copper'); f.fill(f.edge(),y,y,'stone_bricks')
    dome(x,z,r,y+3,h,Mix(('connectedglass:borderless_glass',8),('naturalist:verdant_froglass',1.),noise=3,seed=3),ribs='waxed_weathered_copper',nrib=12)
    for q in(5,10):
        rr=(r+.4)*math.sqrt(max(0,1-((q)/(h+.4))**2)); c=circle(x,z,rr); c.fill(c.edge()&(np.hypot(c.X-x,c.Z-z)<=rr+.6),y+3+q,y+3+q,'waxed_weathered_copper')
    lathe(x,z,y+3+h,[(0,2.2),(1,1.2)],'waxed_weathered_copper'); put1(x,y+h+5,z,'waxed_weathered_copper'); put1(x,y+h+6,z,'lightning_rod[facing=up]')
    for dn,(dx,dz) in D4.items():
        if dn in('west','north'):
            for o in range(-2,3):
                for v in range(1,5):
                    for k in range(-2,3):
                        px,pz=x+dx*(r+k)+(o if dz else 0),z+dz*(r+k)+(o if dx else 0); fr=abs(o)==2 or v==4
                        if k<=0 and math.hypot(px-x,pz-z)<r-1: continue
                        put1(px,y+v,pz,('waxed_weathered_cut_copper' if fr else 'air') if k<=1 else (get(px,y+v,pz)))
                    if v==1: put1(px,y,pz,'stone_bricks')
    # pond with a little fall, jungle plants
    p=circle(x+4,z+4,4.2); p.fill(p.m,y,y,'water[level=0]'); p.fill(p.m,y-1,y-1,'clay'); 
    for (dx,dz) in((2,2),(5,6),(6,2)): put1(x+dx,y+1,z+dz,'lily_pad')
    rockball(x+8,y+5,z+7,2.6,4,3,cap=True,top='moss_block'); [put1(x+7,yy,z+6,'water[level=8]') for yy in range(y+1,y+5) if get(x+7,yy,z+6)==0]
    tree(x-5,y,z+4,h=8,crown=3.2,wood='jungle_wood',leaf=GREEN,seed=5,trunk=.8,branches=3); tree(x+3,y,z-6,h=7,crown=2.8,wood='promenade:maple_wood' if 'promenade:maple_wood' in B else 'acacia_wood',leaf='flowering_azalea_leaves[persistent=true]',seed=6,trunk=.7,branches=3)
    Rn=random.Random(4); PL=['raft:hibiscus','raft:tropical_fern','fern','raft:bird_of_paradise','raft:plumeria','raft:tropical_orchid','blue_orchid','large_fern','raft:heliconia','short_grass','raft:spider_lily','allium']
    for _ in range(230):
        a=Rn.uniform(0,6.28); q=Rn.uniform(2,r-1.5); px,pz=round(x+math.cos(a)*q),round(z+math.sin(a)*q)
        if get(px,y+1,pz)==0 and name(get(px,y,pz)).split(':')[1] in('moss_block','grass_block','podzol') and abs(pz-z)>1 and abs(px-x)>1:
            c=Rn.choice(PL)
            if c in('raft:bird_of_paradise','large_fern','raft:heliconia'):
                if get(px,y+2,pz)==0: put1(px,y+1,pz,c+'[half=lower]'); put1(px,y+2,pz,c+'[half=upper]')
            else: put1(px,y+1,pz,c)
    for o in range(-r+2,r-1):
        for (px,pz) in((x+o,z),(x,z+o)): 
            for w in(0,):
                if get(px,y+1,pz)==0 or 'raft' in name(get(px,y+1,pz)): put1(px,y,pz,'stone_bricks' if (o%3) else 'mossy_stone_bricks'); put1(px,y+1,pz,'air')
    for a in range(6): px,pz=round(x+math.cos(a*1.05)*(r-3)),round(z+math.sin(a*1.05)*(r-3)); put1(px,y+7,pz,'lantern[hanging=true]') if get(px,y+8,pz) else None
def paddock(x0,z0,x1,z1,y,fence='mcwfences:spruce_picket_fence',gate=None):
    for x in range(x0,x1+1):
        for z in(z0,z1): put1(x,y+1,z,fence)
    for z in range(z0,z1+1):
        for x in(x0,x1): put1(x,y+1,z,fence)
    if gate: put1(gate[0],y+1,gate[1],f'spruce_fence_gate[facing={gate[2]}]')
MAPLE=dict(style(wall=Mix(('ecologics:maple_planks',4),('ecologics:azalea_planks',1),seed=3),post='stripped_dark_oak_log[axis=y]',roof=REED,trim=fam('dark_oak_planks'),floor='ecologics:walnut_planks'),base=Mix(('mossy_cobblestone',3),('cobblestone',3),('stone_bricks',1),noise=3,seed=2))
T='tamacraft:'
def sanctuary(x,z,y):
    """pet hall with paddocks and playground; x/z = middle of the front, looks east"""
    F=Fr(x,y,z,'east'); hw,d=9,14
    house(x,y,z,'east',w=19,d=13,floors=1,s=MAPLE,seed=5,fh=6,porch=False,chimney=True,door=False,jetty=False,ridge='u',steep=1.15)
    F.fill(-8,1,1,8,5,11,'air'); F.fill(-3,1,0,3,4,0,'air'); F.fill(-3,5,0,3,5,0,'stripped_dark_oak_log[axis={a}]'); F.fill(-8,0,1,8,0,11,Mix(('ecologics:walnut_planks',4),('ecologics:maple_planks',1),noise=3,seed=5))
    col=['lime','pink','light_blue','yellow','orange','purple','cyan','white']
    for k,u in enumerate(range(-7,8,2)):
        F.set(u,1,11,T+'pet_house[facing={f}]' if k%2==0 else T+f'pet_bed[color={col[k]}]'); F.set(u,3,11,T+f'pet_portrait[backdrop={col[(k+3)%8]},facing={{f}}]') if u%2 else None
    for k,w in enumerate((2,4,6,8)): F.set(-8,1,w,T+'pet_incubator[facing={r},lit=true]'); F.set(-8,2,w,T+f'egg_lamp[color={col[k*2%8]},facing={{r}},lit=true]') if k%2 else None; F.set(8,1,w,[T+'treat_dispenser[facing={l}]',T+'toy_box[facing={l}]',T+'scratching_post',T+'running_wheel[facing={l},running=true]'][k])
    pl=['desert_dragon','jungle_dragon','tide_dragon','frost_penguin','ember_pup','sculk_wisp','void_kitten','pebble_golem','hex_toad','mimic']
    for k,p in enumerate(pl): F.set(-6+k%5*3,1,5 if k<5 else 8,T+f'{p}_plush[rotation={(k*3)%16}]')
    for u in(-5,0,5): F.set(u,5,3,'lantern[hanging=true]'); F.set(u,5,8,'lantern[hanging=true]')
    # dragon nests on hay in the middle, playground in front
    F.set(-1,1,3,T+'food_bowl[fill=3]'); F.set(1,1,3,T+'food_bowl[fill=2]'); F.set(-6,1,-4,T+'pet_bath[filled=true]')
    for (u,w,q) in((-5,-3,T+'running_wheel[facing={f}]'),(-7,-6,T+'bouncy_mushroom'),(-4,-7,T+'bouncy_mushroom'),(5,-3,T+'scratching_post'),(7,-5,T+'dragon_nest'),(4,-7,T+'dragon_nest'),(8,-8,T+'pet_house[facing={f}]'),(-8,-9,T+'pet_basket[color=pink,facing={f}]')): F.set(u,1,w,q)
def build(load=True):
    if load: import terrain; terrain.load()
    R=random.Random(3); foot=ground(-160,70)      # before the trees stand there
    A=[(-166,64,44,12,3.0,1),(-141,53,40,10,2.6,2),(-144,82,42,11,2.8,3),(-170,97,38,10,2.6,4)]; T_=[giant(*a[:3],crown=a[3],trunk=a[4],seed=a[5]) for a in A]
    H=[(0,220,7,('south','east'),True),(1,217,5,('west','south'),False),(2,223,6,('north','west'),False),(3,214,5,('north','east'),False)]
    for i,y,r,dr,big in H: treehouse(A[i][0],A[i][1],y,r,seed=i,doors=dr,big=big)
    pt=lambda i,a,ex=0:(A[i][0]+math.cos(math.radians(a))*(H[i][2]+3+ex),H[i][1]+1,A[i][1]+math.sin(math.radians(a))*(H[i][2]+3+ex))
    def link(i,j,sag=2.5):
        a=math.degrees(math.atan2(A[j][1]-A[i][1],A[j][0]-A[i][0])); p,q=pt(i,a),pt(j,a+180); ropebridge(p,q,sag)
        for (k,b) in((i,a),(j,a+180)):   # opening in the railing
            for o in(-.13,0,.13): e=(A[k][0]+math.cos(math.radians(b)+o)*(H[k][2]+3),A[k][1]+math.sin(math.radians(b)+o)*(H[k][2]+3)); 
            for dx in(-1,0,1):
                for dz in(-1,0,1):
                    x,z=round(pt(k,b)[0])+dx,round(pt(k,b)[2])+dz
                    if 'fence' in name(get(x,H[k][1]+1,z)): put1(x,H[k][1]+1,z,'air')
    link(0,1); link(1,2); link(0,2,3); link(0,3)
    stairs_around(A[0][0],A[0][1],foot+1,H[0][1],8.4,a0=.80,deck=(H[0][2],H[0][2]+3))      # from the forest path up to the deck of the first house, next to its east door
    # the south: pet hall, giant egg, aviary, two paddocks
    sx,sz,sy=-190,165,194; terrace(-186,165,20,sy,seed=2,ex=1.05,ez=.85); av=(-147,170,193); terrace(av[0],av[1],17,av[2],seed=5)
    p1=(-170,146,194); terrace(p1[0],p1[1],10,p1[2],seed=7); p2=(-171,184,192); terrace(p2[0],p2[1],10,p2[2],seed=9)
    orphans(-225,170,130,-120,240,205); sanctuary(sx,sz,sy); egg(-175,sy+1,166); aviary(*[av[0],av[1],av[2]])
    for (x,z,y),g in((p1,'south'),(p2,'north')):
        ringfence(x,z,8,y,gate=g); dz=-5 if g=='south' else 5
        for (dx,h) in((-2,3),(2,3)): [put1(x+dx,y+v,z+dz,'stripped_dark_oak_log[axis=y]') for v in range(1,h+1)]; [put1(x+dx,y+v,z+dz+(3 if dz<0 else -3),'dark_oak_fence') for v in range(1,h)]
        X=(x-2,z+dz,x+2,z+dz+3) if dz<0 else (x-2,z+dz-3,x+2,z+dz); gable(*X,y+4,'x',REED,steep=.7,over=1); fill(X[0]+1,y+1,X[1]+(0 if dz<0 else 3),X[2]-1,y+1,X[1]+(0 if dz<0 else 3),'hay_block'); put1(x+4,y+1,z,'water_cauldron[level=3]'); put1(x-4,y+1,z,'composter')
    # a path through the forest links village and sanctuary
    C=smoothline([(-160,70),(-166,84),(-172,106),(-172,124),(-172,136),(-176,150),(-176,157)],26); W=Mix(('dirt_path',5),('gravel',2),('coarse_dirt',2),('packed_mud',1.5),noise=3,seed=5); C2=smoothline([(-172,163),(-168,172),(-161,170)],14)
    for (cx,cz) in C+C2:
        for dx in(-1,0,1):
            for dz in(-1,0,1):
                x,z=round(cx)+dx,round(cz)+dz; g=ground(x,z)
                if g is None or 'wood' in name(get(x,g,z)) or get(x,g,z)==0: continue
                if name(get(x,g,z)).split(':')[1] in('grass_block','moss_block','dirt','sand','stone','coarse_dirt','podzol','packed_mud','rooted_dirt'):
                    put1(x,g,z,pick(W,x,g,z)); [put1(x,g+v,z,'air') for v in(1,2,3) if soft(get(x,g+v,z)) and '_wood' not in name(get(x,g+v,z))]
    return A,H
if __name__=='__main__':
    t=time.time(); build(); bx=(-240,140,20,-100,300,215); connect(bx); print(round(time.time()-t,1),kit.UNKNOWN)
    shot('../pics/wi_a.png',cam=(-92,246,36),look=(-158,212,78),box=bx,size=(1300,950),fov=68)
    shot('../pics/wi_b.png',cam=(-122,232,206),look=(-176,196,160),box=bx,size=(1300,900),fov=66)
    shot('../pics/wi_c.png',cam=(-157,223,57),look=(-140,217,54),box=bx,size=(900,650),fov=85)
    shot('../pics/wi_d.png',cam=(-157,196,170),look=(-140,199,170),box=bx,size=(900,650),fov=85)
    print(round(time.time()-t,1))
