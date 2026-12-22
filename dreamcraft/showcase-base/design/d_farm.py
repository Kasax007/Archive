"""South island: Harvest Haven - terraced fields, windmill, red barn, greenhouse, orchard, tavern"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from sculpt import *; from house import *
CX,CZ,GY=40,178,146
def crop(n):
    b=B.get(n) or B['minecraft:'+n]; a=b['p'].get('age'); return f'{n}[age={max(int(q) for q in a)}]' if a else n
def field(I,x0,z0,x1,z1,y,crops,along='x',edge='stripped_oak_log',water=4,seed=0):
    """one plot: raised log frame, farmland rows, water rows"""
    I.flatbox(x0-1,z0-1,x1+1,z1+1,y,5); return (x0,z0,x1,z1,y,crops,along,edge,water,seed)
def sow(I,P):
    x0,z0,x1,z1,y,crops,along,edge,water,seed=P
    for x in range(x0-1,x1+2):
        for z in range(z0-1,z1+2):
            if not I.on(x,z): continue
            for v in range(1,8): put1(x,y+v,z,'air')
            e=x in(x0-1,x1+1) or z in(z0-1,z1+1); u=(z-z0) if along=='x' else (x-x0)
            for v in(1,2,3): put1(x,y-v,z,'dirt') if get(x,y-v,z) else None
            if e: put1(x,y,z,f'{edge}[axis={"x" if z in(z0-1,z1+1) else "z"}]'); continue
            if u%(water+1)==water//2: put1(x,y,z,'water[level=0]'); put1(x,y-1,z,'mud'); (put1(x,y+1,z,'lily_pad') if rnd(x,y,z,seed)<.12 else None); continue
            row=(u//(water+1)*2+(u%(water+1)>water//2))%len(crops); c=crops[row]
            if c=='rice': put1(x,y-1,z,'mud'); put1(x,y,z,'farmersdelight:rice[age=3,supporting=true]'); put1(x,y+1,z,'farmersdelight:rice_panicles[age=3]'); continue   # rice stands in the water, its lower half is a water block itself
            put1(x,y,z,'farmland[moisture=7]'); put1(x,y+1,z,crop(c))
def windmill(x,y,z,f,h=26,r=6.2):
    st_=Mix(('stone_bricks',3),('cobblestone',2),('mossy_cobblestone',.7),('andesite',1),noise=4,seed=3); wl=Mix(('dawnoftimebuilder:white_wattle_and_daub',4),('calcite',1),seed=4)
    for k in range(-4,h+1):
        R=r-(max(0,k)/h)*2.1; c=octagon(x,z,R); e=c.edge(); c.fill(e,y+k,y+k,st_ if k<8 else wl if k%8 else 'stripped_dark_oak_log[axis=x]'); c.fill(c.m&~e,y+k,y+k,'air' if k>0 and k%8 else 'spruce_planks')
        if k>=8:
            for sx in(-1,1):
                for sz in(-1,1):
                    for (a,b) in((R,R*.414),(R*.414,R)): put1(round(x+sx*a),y+k,round(z+sz*b),'stripped_dark_oak_log[axis=y]')
    c=octagon(x,z,r+1.4); c.fill(c.edge()|c.m&~octagon_mask(c,x,z,r-1.),y+8,y+8,'spruce_slab[type=top]'); 
    for a,b in zip(*np.nonzero(c.edge())): put1(int(c.x[b]),y+9,int(c.z[a]),'spruce_fence')
    cone(x,z,r-1.6,y+h+1,9,('dawnoftimebuilder:thatch_wheat','dawnoftimebuilder:thatch_wheat_stairs','dawnoftimebuilder:thatch_wheat_slab'),over=1.6,flare=.5,tip=('stripped_dark_oak_log[axis=y]','lightning_rod'))
    F=Fr(x,y,z,f); q=round(r)+1
    for w in range(-q-1,0): F.set(0,h-1,w,'stripped_dark_oak_log[axis={n}]')
    for k in range(4):   # sails, turned by 20 degrees
        a=math.radians(20+90*k); ux,uy=math.cos(a),math.sin(a); vx,vy=-uy,ux
        for t in np.arange(0,17.5,.45):
            F.set(round(ux*t),h-1+round(uy*t),-q-1,'stripped_dark_oak_log[axis=y]')
            if t>3.5:
                for s in np.arange(.8,4.3,.45):
                    u,v=round(ux*t+vx*s),h-1+round(uy*t+vy*s)
                    if F.get(u,v,-q-1)==0: F.set(u,v,-q-1,'white_wool' if (int(t*.8)+int(s))%4 else 'spruce_fence')
    F.set(0,h-1,-q-2,'gold_block'); 
    F.fill(-1,1,-round(r),1,3,-round(r)+1,'air'); F.set(-1,4,-round(r),'dark_oak_planks')
    for u in(-1,0,1): F.set(u,4,-round(r)-0,'stripped_dark_oak_log[axis=x]')
    for s_ in(-1,1):
        for v in(3,4,12,13,20,21):
            for ww in(-round(r)+(0 if v<8 else 1 if v<16 else 1),): F.set(s_*0 if v>8 else s_*3,v,ww,'glass')
def octagon_mask(c,x,z,r): return (np.abs(c.X-x)<=r+.3)&(np.abs(c.Z-z)<=r+.3)&(np.abs(c.X-x)+np.abs(c.Z-z)<=r*1.4142+.3)
def barn(x,y,z,f,hw=8,d=25,wall=7):
    RED=Mix(('dawnoftimebuilder:red_painted_oak_planks',5),('mangrove_planks',1),noise=3,seed=5); WH='smooth_quartz'; RF=('dawnoftimebuilder:roofing_slates','dawnoftimebuilder:roofing_slates_stairs','dawnoftimebuilder:roofing_slates_slab')
    F=Fr(x,y,z,f); F.fill(-hw,-4,0,hw,0,d-1,'stone_bricks'); F.fill(-hw+1,0,1,hw-1,0,d-2,Mix(('packed_mud',2),('coarse_dirt',1),('spruce_planks',.0001),seed=4)); F.fill(-hw-1,1,-1,hw+1,wall+12,d,'air')
    prof=lambda u:(wall+(hw+1-abs(u))*1.7) if abs(u)>hw*.52 else wall+(hw+1-hw*.52)*1.7+(hw*.52-abs(u))*.62
    for w in range(d):
        for u in range(-hw,hw+1):
            top=int(prof(u))
            if abs(u)==hw or w in(0,d-1):
                for v in range(1,top if w in(0,d-1) else wall+1): F.set(u,v,w,WH if (abs(u)==hw and w%6==0) or (w in(0,d-1) and (abs(u)==hw or v==wall+1)) else 'stone_bricks' if v==1 else RED)
        for u in range(-hw-1,hw+2):
            p=prof(u); v=math.floor(p); 
            sd='{r}' if u<0 else '{l}'
            if w in(0,d-1) and False: continue
            nx=prof(abs(u)-1) if u else p; tr=w in(0,d-1)
            col=(WH,'smooth_quartz_stairs','smooth_quartz_slab') if tr else RF
            for q in range(v,int(math.floor(nx))+ (1 if u else 1)): F.set(u,q,w,col[0])
            F.set(u,max(v,int(math.floor(nx)-0)),w,dirs(st(col[1],facing=sd,half='bottom'),f) if u else col[0])
            if w==0: 
                for q in range(v,int(math.floor(nx))+1): F.set(u,q,-1,col[0]) if u else F.set(u,q,-1,col[0])
            if w==d-1:
                for q in range(v,int(math.floor(nx))+1): F.set(u,q,d,col[0])
    for u in range(-3,4):   # gate with white cross bracing
        for v in range(1,7): F.set(u,v,0,WH if abs(u)==3 or v==6 else 'air')
    for sd in(-1,1):
        for v in range(1,6):
            for k in range(3): F.set(sd*(4+k),v,-1,WH if v in(1,5) or k in(0,2) or (k==1 and v==3) else 'red_concrete')
    for v in range(9,13):
        for u in(-1,0,1): F.set(u,v,0,WH if v in(9,12) or abs(u)==1 else 'yellow_stained_glass')
    for w in range(3,d-2,6):
        for q in(0,1):
            for v in(4,5): F.set(-hw,v,w+q,'glass_pane'); F.set(hw,v,w+q,'glass_pane')
        F.set(0,wall+3,w,'lantern[hanging=true]'); 
        for u in range(-hw+1,hw): F.set(u,wall+4,w,'stripped_spruce_log[axis={a}]')
    return F
def silo(x,y,z,h=17,r=3):
    for k in range(-3,h): c=circle(x,z,r); e=c.edge(); c.fill(e,y+k,y+k,'smooth_quartz' if k%5==0 else 'light_gray_concrete'); c.fill(c.m&~e,y+k,y+k,'hay_block[axis=y]' if k>1 else 'stone_bricks')
    for k in range(4): c=circle(x,z,r*(1-(k/4)**2)); c.fill(c.m,y+h+k,y+h+k,'red_concrete')
def glasshouse(x,y,z,f,hw=8,d=26,wall=4):
    F=Fr(x,y,z,f); F.fill(-hw,-3,0,hw,0,d-1,'bricks'); F.fill(-hw+1,0,1,hw-1,0,d-2,'spruce_planks'); F.fill(-hw-1,1,-1,hw+1,wall+hw+3,d,'air')
    fr='white_concrete'
    for w in range(d):
        rb=w%5==0 or w==d-1
        for sd in(-1,1):
            for v in range(1,wall+1): F.set(sd*hw,v,w,'bricks' if v==1 else fr if rb else 'glass')
        for u in range(-hw,hw+1):
            v=wall+1+round((hw-abs(u))*.78); 
            for q in range(min(v,wall+1+round((hw-abs(u)-1)*.78)+1) if abs(u)<hw else wall+1,v+1): F.set(u,q,w,fr if rb or u==0 else 'glass')
            if w in(0,d-1):
                for q in range(1,v): F.set(u,q,w,'bricks' if q==1 else fr if (u%4==0 or q==wall+1) else 'glass')
    for u in(-1,0,1):
        for v in(1,2,3): F.set(u,v,0,'air')
    for u in(-2,2):
        for v in(1,2,3,4): F.set(u,v,0,fr)
    exo=['croptopia:coffee_crop','croptopia:vanilla_crop','croptopia:pineapple_crop','croptopia:tea_crop','croptopia:ginger_crop','croptopia:turmeric_crop','croptopia:kiwi_crop','ubesdelight:lemongrass_stalk_crop','ubesdelight:ube_crop','croptopia:chile_pepper_crop']
    for w in range(2,d-2):
        for sd in(-1,1):
            for k,u in enumerate((3,4,5,6,7)):
                if k in(0,): F.set(sd*2,1,w,'brick_slab[type=bottom]') if 0 else None
                if k==2: F.set(sd*u,0,w,'water[level=0]' if 3<w<d-4 else 'spruce_planks'); continue
                F.set(sd*u,0,w,'farmland[moisture=7]'); F.set(sd*u,1,w,crop(exo[(w//5*2+(k>2)+(sd>0)*5)%len(exo)]))
        if w%5==0: F.set(0,wall+5,w,'lantern[hanging=true]')
    return F
def fruittree(x,y,z,kind,R,seed=0):
    tree(x,y,z,h=R.uniform(5,7),crown=R.uniform(2.6,3.4),wood='oak_wood',leaf='oak_leaves[persistent=true]',seed=seed,trunk=.6,branches=3)
    s=f'croptopia:{kind}_crop[age=3,distance=1,persistent=true]'; n=0
    for _ in range(60):
        px,py,pz=x+R.randint(-4,4),y+R.randint(2,10),z+R.randint(-4,4)
        if 'oak_leaves' in name(get(px,py,pz)) and get(px,py-1,pz)==0: put1(px,py,pz,s); n+=1
        if n>9: break
def island():
    return Isle(CX,CZ,62,GY,46,16,amp=5,wob=.24,edge=.05)
def build():
    I=island(); I.add(50,121,9,.4); R=random.Random(10); F=[]
    # ring of terraces: (x0,z0,x1,z1,y,crops)
    F.append(field(I,8,150,25,165,GY+1,['wheat','farmersdelight:cabbages','carrots','croptopia:corn_crop','potatoes','farmersdelight:onions'],'z'))
    F.append(field(I,-6,170,9,187,GY+3,['croptopia:strawberry_crop','croptopia:pepper_crop','croptopia:eggplant_crop','beetroots','rusticdelight:bell_peppers','croptopia:lettuce_crop'],'x'))
    F.append(field(I,4,193,21,207,GY+1,['rice'],'x',water=4)); F.append(field(I,28,199,46,213,GY-1,['rusticdelight:cotton','croptopia:tomato_crop','croptopia:broccoli_crop','croptopia:blueberry_crop','croptopia:sweetpotato_crop','croptopia:pineapple_crop'],'z'))
    F.append(field(I,53,196,70,210,GY-1,['wheat','wheat','croptopia:barley_crop','croptopia:barley_crop','croptopia:oat_crop','croptopia:oat_crop'],'x'))
    I.flat(48,168,17,GY,8); I.flatbox(66,146,92,176,GY,8); I.flatbox(74,178,94,196,GY+1,6); I.pond(27,186,8,GY-1,3,seed=4,ex=1.2)
    I.paint(); W=lambda x,y,z:(put1(x,y+1,z,'spruce_fence'),put1(x,y+2,z,'spruce_fence'),put1(x,y+3,z,'spruce_fence'),put1(x,y+4,z,'lantern[hanging=false]'))
    DP=Mix(('dirt_path',5),('coarse_dirt',1.5),('packed_mud',1),noise=3,seed=5,jit=.6)
    for p in F: sow(I,p)
    plaza(I,46,168,9,('mud_bricks' if 0 else 'packed_mud','stripped_oak_log[axis=y]','bricks'))
    for P,w in(([(50,121),(48,140),(46,160)],2.4),([(46,168),(30,168),(14,168),(-10,167)],1.7),([(46,168),(44,184),(24,196),(24,206)],1.5),([(46,168),(49,186),(49,206),(50,222)],1.6),([(46,168),(62,166),(74,164)],1.9),([(62,166),(72,186),(82,194)],1.5)): path(I,P,w,DP,None,lamps=W,every=11)
    # tavern
    T=style(roof=tri('dawnoftimebuilder:flat_roof_tiles'),post='stripped_oak_log[axis=y]',beam='stripped_oak_log[axis={a}]',beamw='stripped_oak_log[axis={n}]',trim=fam('oak_planks'),wall=Mix(('dawnoftimebuilder:white_wattle_and_daub',4),('calcite',1),seed=4))
    house(58,GY,156,'west' if 0 else 'south',17,13,2,T,seed=3,role=None,dormers=3,porch=True) if 0 else house(34,GY,157,'south',15,11,2,T,seed=3,role=None,dormers=2,porch=True,over=1)
    fountain_well(46,I.h(46,168),168)
    barn(66,GY,160,'west'); silo(75,GY,147); glasshouse(76,GY+1,186,'west',7,19); windmill(-6,I.h(-6,206),206,'north' if 0 else 'east')
    kinds=['apple','orange','lemon','cherry','peach','plum','mango','pear','fig','lime','avocado','banana']; n=0
    for gx in range(4):
        for gz in range(3):
            x,z=20+gx*9-gz*2,134+gz*8-6
            if I.on(x,z) and I.f[I.i(x,z)]>.05 and not I.path[I.i(x,z)]: fruittree(x,I.h(x,z)+1,z,kinds[n%12],R,n); n+=1
    for k,(x,z) in enumerate(((58,134),(62,137),(66,134),(70,138))):   # apiary
        if I.on(x,z): y=I.h(x,z); put1(x,y+1,z,'spruce_fence'); put1(x,y+2,z,st('beehive' if k%2 else 'friendsandfoes:birch_beehive',facing='west',honey_level=str(k+1))); bed(I,x+1,z+4,2.2,['cornflower','poppy','dandelion','oxeye_daisy','allium'],edge='oak_slab',seed=k)
    for (x,z) in((16,158),(2,178),(38,206),(61,203)):   # scarecrows and hay
        if I.on(x,z): put1(x,I.T[I.i(x,z)]+1,z,'mcwholidays:scarecrow') if 0 else None
    scatter(I,MEADOW,.4,sc=9,seed=6); sp=[]
    for _ in range(400):
        a=R.uniform(0,6.28); q=60*math.sqrt(R.random()); x,z=CX+math.cos(a)*q,CZ+math.sin(a)*q
        if not I.on(x,z) or I.f[I.i(x,z)]<.05: continue
        i,j=I.i(x,z); y=I.h(x,z)
        if I.wet[i,j] or I.path[max(0,i-3):i+4,max(0,j-3):j+4].any() or any(math.hypot(x-p,z-w)<8 for p,w in sp) or any('grass' not in name(get(x+dx,I.h(x+dx,z+dz) if I.on(x+dx,z+dz) else 0,z+dz)) for dx in(-3,0,3) for dz in(-3,0,3) if I.on(x+dx,z+dz)) or any(get(x+dx,y+4,z+dz) for dx in(-4,0,4) for dz in(-4,0,4)): continue
        sp.append((x,z)); tree(round(x),y+1,round(z),h=R.uniform(7,11),crown=R.uniform(3.4,4.6),wood='oak_wood',leaf=Mix(('oak_leaves[persistent=true]',3),('mcwholidays:yellow_oak_leaves[persistent=true]' if 'persistent' in B['mcwholidays:yellow_oak_leaves']['p'] else 'oak_leaves[persistent=true]',.5),seed=len(sp)),seed=len(sp),trunk=.8,branches=5)
        if len(sp)>14: break
    I.rocks(10); return I
def fountain_well(x,y,z):
    c=circle(x,z,2); e=c.edge(); c.fill(c.m,y-1,y,'cobblestone'); c.fill(c.m&~e,y,y+0,'water[level=0]'); c.fill(e,y+1,y+1,'cobblestone_wall'); 
    for (dx,dz) in((-2,0),(2,0)):
        for k in(1,2,3): put1(x+dx,y+k,z+dz,'stripped_oak_log[axis=y]')
    for a in range(-3,4):
        for b in range(-2,3): put1(x+a,y+4+(2-abs(b))//1,z+b,st('dawnoftimebuilder:flat_roof_tiles_stairs',facing='south' if b<0 else 'north',half='bottom') if b else 'dawnoftimebuilder:flat_roof_tiles')
    put1(x,y+4,z,'iron_chain[axis=y]'); put1(x,y+5,z,'iron_chain[axis=y]'); put1(x,y+3,z,'lantern[hanging=true]')
if __name__=='__main__':
    t=time.time(); build(); connect((CX-70,GY-10,CZ-65,CX+68,230,247)); print(round(time.time()-t,1),kit.UNKNOWN)
    bx=(CX-72,GY-50,CZ-72,CX+72,240,247)
    shot('../pics/f_a.png',cam=(CX+12,226,CZ-88),look=(CX,150,CZ+4),box=bx,size=(1350,1000),fov=66)
    shot('../pics/f_b.png',cam=(CX+8,153,CZ-22),look=(CX-8,156,CZ+10),box=bx,size=(1250,850),fov=85)
    print(round(time.time()-t,1))
