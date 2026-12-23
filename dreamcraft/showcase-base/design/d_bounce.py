"""Bounce Bay, south of the Coral Cove: jetty, slingshot range and jump tower for the Slime Boots, the Slime Slingshot and the Infinite Steak (Beach Craft 3.4.16)"""
import math, random
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from house import *
from rooms import text, frame, stand, itemshow, elevator
from d_beach import SEA, RA, THATCH
from d_sakura import jroof
Y=SEA+1; LX=-170; Z0_=-92; GREEN='#8dff6a'; GOLD='#ffd76a'; WHITE='#ffffff'
DECK=Mix((RA+'teak_planks',5),(RA+'driftwood_planks',1.2),(RA+'weathered_planks',.8),seed=4); RAFT=Mix((RA+'driftwood_planks',4),(RA+'weathered_planks',3),seed=6); POST=RA+'stripped_driftwood_log[axis=y]'; RAIL=RA+'rope_railing'; LAMP=RA+'ship_lantern'
WET=lambda x,y,z: name(get(x,y,z)) in('minecraft:water','minecraft:seagrass','minecraft:tall_seagrass','minecraft:kelp','minecraft:kelp_plant') or get(x,y,z)==0
def pile(x,z,y):
    """a post down to the sea bed"""
    for v in range(y,Y0,-1):
        if WET(x,v,z): put1(x,v,z,POST)
        else: break
def ground(x,z):
    for v in range(76,56,-1):
        n=name(get(x,v,z))
        if n.split(':')[1] in('shell_sand','sand','sandstone','coral_stone','stone','teak_planks','palm_planks','grass_block','moss_block'): return v
    return SEA
def floor(x0,z0,x1,z1,y,pal,rim=None):
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            e=(x in(x0,x1),z in(z0,z1))
            put1(x,y,z,(RA+'stripped_palm_log[axis=%s]'%('x' if e[1] else 'z')) if rim and any(e) else pick(pal,x,y,z))
            for v in(1,2,3): put1(x,y+v,z,'air') if get(x,y+v,z) else None
def railing(cells,y,skip):
    for x,z in cells:
        if (x,z) not in skip and get(x,y+1,z)==0: put1(x,y+1,z,RAIL)
def ring(x0,z0,x1,z1): return [(x,z) for x in range(x0,x1+1) for z in range(z0,z1+1) if x in(x0,x1) or z in(z0,z1)]
def lamp(x,y,z): put1(x,y+1,z,POST); put1(x,y+2,z,LAMP+'[hanging=false]')
def path():
    """from the terrace of the beach club over the dune to the jetty"""
    hs=[]; h=SEA+3
    for z in range(-119,-102): g=sorted(ground(x,z) for x in range(LX-1,LX+2))[1]; hs.append((z,g))
    H={}; h=SEA+3
    for z,g in hs:
        if z>-117: h=max(min(h,max(g,Y)),h-1,Y)
        H[z]=h
    H[-103]=min(H[-103],Y+1)
    def lay(x,y,z,q):
        put1(x,y,z,q)
        for v in range(1,4):
            if get(x,y+v,z): put1(x,y+v,z,'air')
        for v in range(1,4):       # the dune under the boards
            if WET(x,y-v,z): put1(x,y-v,z,RA+'shell_sand')
            else: break
    for x in range(-172,LX+2):
        for z in range(-119,-116): lay(x,SEA+3,z,pick(DECK,x,1,z))
    last=SEA+3
    for z in range(-116,-102):
        h=H[z]
        for x in range(LX-1,LX+2):
            lay(x,h,z,pick(DECK,x,1,z))
            if h<last: put1(x,h+1,z,RA+'teak_stairs[facing=north,half=bottom]')
        last=h
    print('path heights',H)
    for z in(-115,-110,-105):
        for x in(LX-2,LX+2):
            g=max(ground(x,z),SEA); 
            if name(get(x,g+1,z)).split(':')[1] not in('palm_wood','palm_log'): put1(x,g+1,z,RA+'tiki_torch[half=lower]'); put1(x,g+2,z,RA+'tiki_torch[half=upper,lit=true]')
    if last>Y: [put1(x,Y+1,-102,RA+'teak_stairs[facing=north,half=bottom]') for x in range(LX-1,LX+2)]
    x=-171.5; text(x,SEA+6.6,-116.4,'west','Bounce Bay  >',GREEN,1.1); text(x,SEA+6.3,-116.4,'west','Slime Boots, Slime Slingshot, Infinite Steak',WHITE,.5)
def jetty():
    x0,z0,x1,z1=-181,-102,-160,-90; floor(x0,z0,x1,z1,Y,DECK,True)
    for x in(x0,-174,-166,x1):
        for z in(z0,-96,z1): pile(x,z,Y-1)
    skip={(x,z0) for x in range(LX-1,LX+2)}|{(x,z1) for x in range(-176,-163)}|{(x0,z) for z in(-97,-96,-95)}|{(x,z1) for x in range(-162,-159)}
    for x,z in((x0,z0),(x1,z0),(x0,z1),(x1,-95),(LX-3,z0),(LX+3,z0),(-177,z1),(-163,z1)): lamp(x,Y,z)
    railing(ring(x0,z0,x1,z1),Y,skip)
    # start places: green light to stand on, target to look at
    for x in(LX-3,LX,LX+3): put1(x,Y,Z0_,'verdant_froglight[axis=y]'); put1(x,Y,Z0_-2,'target[power=0]')
    for x in range(LX-4,LX+5):
        for z in(Z0_+1,Z0_-3): put1(x,Y,z,'lime_concrete' if (x+z)%2 else 'white_concrete')
    # the board: welcome on the side of the path, how it works on the side of the range
    z=-98
    for s in(-5,5):
        for v in range(1,6): put1(LX+s,Y+v,z,POST)
        put1(LX+s,Y+6,z,LAMP+'[hanging=false]')
    for u in range(-4,5):
        for v in(2,3,4): put1(LX+u,Y+v,z,RA+'palm_planks')
        put1(LX+u,Y+5,z,RA+'stripped_driftwood_log[axis=x]')
    c=LX+.5; n=z-.03; s=z+1.03
    text(c,Y+3.75,n,'north','BOUNCE BAY',GREEN,3.4); text(c,Y+3.25,n,'north','Slime Boots, Slime Slingshot and Infinite Steak',WHITE,1.05); text(c,Y+2.75,n,'north','new in Beach Craft 3.4.16',GOLD,.8); text(c,Y+2.3,n,'north','walk around the board to the range',WHITE,.7)
    text(c,Y+4.35,s,'south','SLINGSHOT RANGE',GREEN,2.1); text(c,Y+3.85,s,'south','1  Stand on a green light and hold the Slime Slingshot.',WHITE,.95); text(c,Y+3.5,s,'south','2  Look down at the target in front of your feet.',WHITE,.95); text(c,Y+3.15,s,'south','3  Hold right-click for a second, then let go.',WHITE,.95)
    text(c,Y+2.7,s,'south','You fly backwards over the sea to the slime target!',GOLD,.95); text(c,Y+2.3,s,'south','It throws you on to the second one. Slime Boots: land anywhere!',GOLD,.75)
def shack():
    F=Fr(-177,Y,-96,'east'); W=Mix((RA+'palm_planks',3),('stripped_bamboo_block[axis=y]',1),seed=3); L=RA+'stripped_palm_log'
    F.fill(-4,1,0,4,4,4,'air')
    for v in range(1,5):
        for u in range(-4,5):
            for w in range(0,5):
                if u in(-4,4) and w in(0,4): F.set(u,v,w,L+'[axis=y]')
                elif w==4 or (u in(-4,4) and w in(1,2,3)):
                    q=W if v!=2 or w==4 else RA+'aqua_sea_glass_pane'
                    F.set(u,v,w,L+('[axis={a}]' if w==4 else '[axis={n}]') if v==4 else q)
    for u in range(-3,4): F.set(u,4,0,L+'[axis={a}]')
    X=F.box(-4,0,4,4); jroof(X[0],X[1],X[2],X[3],Y+5,4,1,0,R=THATCH,pw=1.05); F.fill(-3,1,1,3,4,3,'air')
    for u in range(-3,4): F.set(u,3,-1,RA+'bunting_rainbow[facing={f}]') if 0 else None
    for u,i,t,L_ in((-2,'raft:slime_boots','Slime Boots',('no fall damage; a fall of','three blocks or more','bounces. Sneak to stop.')),(0,'raft:slime_slingshot','Slime Slingshot',('pull, let go, and it','shoots you away from','the block you look at')),(2,'raft:infinite_steak','Infinite Steak',('one bite, and','20 seconds later it is','whole again, for ever'))):
        p=F.p(u,2,3); frame(*p,F.f,i); x,z=p[0]+.06,p[2]+.5
        text(x,Y+3.66,z,F.f,t,GREEN,.72); [text(x,Y+3.45-.155*k,z,F.f,q,WHITE,.42) for k,q in enumerate(L_)]
    F.set(0,1,3,RA+'treasure_chest[facing={f},open=false]'+'{Items:[%s]}'%','.join('{Slot:%db,id:"raft:%s",count:1}'%(k,i) for k,i in enumerate(['slime_boots']*4+['slime_slingshot']*4+['infinite_steak'])))  if 0 else None
    p=F.p(0,1,3); put1(*p,RA+'treasure_chest[facing=%s,open=false]'%F.f,'{Items:[%s]}'%','.join('{Slot:%db,id:"raft:%s",count:1}'%(k,i) for k,i in enumerate(['slime_boots']*4+['slime_slingshot']*4+['infinite_steak'])))
    p=F.p(2,1,3); stand(p[0],p[1],p[2],F.f,armor=['','','','raft:slime_boots'],main='raft:slime_slingshot'); F.set(-2,1,3,RA+'wicker_basket[facing={f}]'); F.set(-3,1,3,RA+'potted_monstera'); F.set(3,1,3,RA+'potted_monstera')
    for u in(-2,2): F.set(u,4,2,RA+'paper_lantern_lime[hanging=true]')
    F.fill(-1,1,1,1,1,2,RA+'rope_rug')
    for u,c in((-3,'red'),(3,'blue')):      # surfboards at the back of the hut, seen from the bridge
        for v,h in((1,'lower'),(2,'upper')): F.set(u,v,5,RA+f'surfboard_{c}[facing={{b}},half={h}]') if get(*F.p(u,v,5))==0 else None
def barbecue():
    x,z=-162,-99
    for dz in(0,1): put1(x+1,Y+1,z+dz,RA+'simple_grill[facing=west,lit=false]')
    put1(x+1,Y+1,z-1,RA+'bamboo_table'); put1(x+1,Y+1,z+2,RA+'bamboo_table'); put1(x+1,Y+2,z-1,RA+'serving_plate'); put1(x+1,Y+2,z+2,RA+'serving_plate')
    itemshow(x+1.5,Y+2.35,z-.5,'raft:infinite_steak',.7); itemshow(x+1.5,Y+2.35,z+2.5,'raft:infinite_steak',.7)
    for dz in(-1,1): put1(x-1,Y+1,z+dz,RA+'bar_stool')
    put1(x-2,Y+1,z+3,RA+'beach_umbrella_yellow[half=lower]'); put1(x-2,Y+2,z+3,RA+'beach_umbrella_yellow[half=upper]'); put1(x-3,Y+1,z+3,RA+'sun_lounger[facing=south]'); put1(x-1,Y+1,z+3,RA+'sun_lounger[facing=south]')
    text(x+1.4,Y+3.6,z+.9,'west','The Endless Barbecue',GOLD,.95); text(x+1.4,Y+3.35,z+.9,'west','one Infinite Steak feeds the whole beach',WHITE,.5)
def tank():
    """three harmless little slimes, the mascots"""
    x,z=-165,-101
    for a in range(0,4):
        for b in range(0,3):
            e=a in(0,3) or b in(0,2)
            put1(x+a,Y+1,z+b,'moss_block' if not e else RA+'tidestone_bricks')
            for v in(2,3): put1(x+a,Y+v,z+b,'glass' if e else 'air')
            put1(x+a,Y+4,z+b,'glass' if not e else RA+'tidestone_brick_slab[type=bottom]')
    put1(x+1,Y+1,z+1,'verdant_froglight[axis=y]')
    for k,(n,dx) in enumerate((('Boing',1.3),('Bloop',1.9),('Jelly',2.5))): ent('minecraft:slime',x+dx,Y+2.05,z+1.5,'{Tags:["dcbase"],Size:0,PersistenceRequired:1b,Silent:1b,Invulnerable:1b,CustomName:"%s"}'%n)
    text(x+2,Y+4.75,z+3.05,'south','Boing, Bloop and Jelly',GREEN,.7)
def pontoon():
    x0,x1=-162,-160
    for z in range(-89,-31):
        for x in range(x0,x1+1): put1(x,SEA,z,pick(RAFT,x,1,z)); put1(x,SEA-1,z,RA+'raft_foundation') if z%5==0 and WET(x,SEA-1,z) else None
        put1(x1,SEA+1,z,RAIL)
    for x in range(x0,x1+1): put1(x,SEA+1,-89,RA+'teak_stairs[facing=north,half=bottom]')
    for z in range(-84,-31,8): lamp(x1,SEA,z)
    for x in range(-164,-157):        # the far end
        for z in range(-31,-26):
            if abs(x+161)==3 and z in(-31,-27): continue
            put1(x,SEA,z,pick(RAFT,x,1,z)); e=abs(x+161)==3 or z==-27; put1(x,SEA+1,z,RAIL) if e and x>-164 else None
    for x in(-163,-159): put1(x,SEA-1,-29,RA+'raft_foundation')
    put1(-161,SEA+1,-28,RA+'teak_bench[facing=north]'); lamp(-159,SEA,-28)
    text(-160.5,SEA+3.9,-27.1,'north','60 blocks',GOLD,1.5); text(-160.5,SEA+3.55,-27.1,'north','Slime Boots, a good shot and a bit of luck',WHITE,.6)
def goal(cz,rim,label,rz=6):
    """slime raft on the water (oval if rz is not 6: the second bounce spreads along the range); the light shines through the slime"""
    f=Foot(LX-6,cz-rz,LX+6,cz+rz,lambda X,Z:np.hypot((X-LX)/6.35,(Z-cz)/(rz+.35))<=1); e=f.edge(); r=6*np.hypot((f.X-LX)/6,(f.Z-cz)/rz)
    for i,j in zip(*np.nonzero(f.m)):
        x,z=int(f.x[j]),int(f.z[i]); q=r[i,j]
        put1(x,SEA,z,rim if e[i,j] else 'slime_block'); put1(x,SEA-1,z,RA+'raft_foundation' if e[i,j] else 'ochre_froglight[axis=y]' if q<1.2 or (3<=q<3.9 and (x+z)%2==0) else 'lime_concrete' if q<3 else 'white_concrete' if q<4 else 'lime_concrete')
        for v in(1,2,3): put1(x,SEA+v,z,'air') if get(x,SEA+v,z) else None
    for z in(cz-1,cz,cz+1): put1(-163,SEA,z,pick(RAFT,-163,1,z))
    text(-162.9,SEA+2.6,cz+.5,'east',label,GREEN,1.1)
def marks():
    for k in range(1,7):
        z=Z0_+10*k; x=LX-8; put1(x,SEA+1,z,RA+('buoy_red' if k%2 else 'buoy_green'))
        for f,d in(('north',-.02),('south',.02)): text(x+.5,SEA+2.5,z+.5+d,f,str(10*k),GOLD if k in(4,5,6) else WHITE,3.2)
def tower():
    tx,tz=-194,-96; x0,z0,x1,z1=tx-3,tz-3,tx+3,tz+3
    floor(x0,z0,x1,z1,Y,DECK,True); floor(x1+1,-97,-182,-95,Y,DECK)
    skip={(x1,z) for z in(-97,-96,-95)}|{(x,z1) for x in range(tx-1,tx+2)}
    railing(ring(x0,z0,x1,z1),Y,skip)
    for x in range(x1+1,-181):
        for z in(-98,-94): put1(x,Y,z,RA+'stripped_palm_log[axis=x]'); put1(x,Y+1,z,RAIL)
    for x in(-186,): pile(x,-98,Y-1); pile(x,-94,Y-1); lamp(x,Y,-98); lamp(x,Y,-94)
    C=[(tx+a,tz+b) for a in(-2,2) for b in(-2,2)]
    for x,z in C:
        for v in range(Y,98): put1(x,v,z,POST)
        pile(x,z,Y-1)
    LV=[(68,2,5),(73,3,10),(83,4,20),(93,5,30)]
    for y,l,h in LV:
        for a in range(-2,3):
            for b in range(-2,3):
                if (tx+a,tz+b) in C: continue
                put1(tx+a,y,tz+b,pick(DECK,tx+a,y,tz+b))
                if abs(a)==2 or abs(b)==2: put1(tx+a,y-1,tz+b,RA+'stripped_palm_log[axis=%s]'%('x' if abs(b)==2 else 'z')); put1(tx+a,y+1,tz+b,RAIL) if not(b==2 and a==0) else None
        for k in range(1,l+1): put1(tx,y,tz+2+k,RA+'teak_slab[type=top]')
        put1(tx,y-1,tz+3,RA+'teak_stairs[facing=north,half=top]')
        for a,b in((-1,1),(1,1),(1,-1)): put1(tx+a,y-1,tz+b,RA+'paper_lantern_lime[hanging=true]')
        text(tx+.5,y+2.3,tz+2.4,'north',f'{h} blocks down',GREEN,.8); text(tx+3.05,y+.5,tz+.5,'east',str(h),GOLD,3.)
    elevator(tx,tz,[Y]+[q[0] for q in LV],'lime')
    for v in range(Y+1,94): put1(tx-1,v,tz-2,RA+'rope_ladder[facing=east]')      # on the inner side of the north-west mast
    put1(tx-1,94,tz-2,'air')
    jroof(tx-2,tz-2,tx+2,tz+2,98,4,1,0,R=THATCH,pw=1.05)
    for a in(-1,0,1): fill(tx+3,76,tz+a,tx+3,81,tz+a,'lime_wool' if a else 'white_wool') if 0 else None
    # slime pad under the boards
    cz=-87; f=circle(tx,cz,5); e=f.edge(); r=np.hypot(f.X-tx,f.Z-cz)
    for i,j in zip(*np.nonzero(f.m)):
        x,z=int(f.x[j]),int(f.z[i])
        if z<=z1: continue
        put1(x,SEA,z,'white_concrete' if e[i,j] else 'slime_block'); put1(x,SEA-1,z,RA+'raft_foundation' if e[i,j] else 'ochre_froglight[axis=y]' if r[i,j]<1.2 or (2.6<=r[i,j]<3.6 and (x+z)%2==0) else 'lime_concrete')
    # how high did it bounce?
    px,pz=tx+7,cz
    for v in range(SEA-1,SEA+22): put1(px,v,pz,'white_concrete' if ((v-SEA-1)//5)%2 else 'lime_concrete')
    put1(px,SEA+22,pz,LAMP+'[hanging=false]')
    for h in(5,10,15,20):
        for f_,d in(('west',-.03),('east',1.03)): text(px+d,SEA+h+.35,pz+.5,f_,str(h),GOLD,2.2)
    x=tx+3.4; text(tx+.5,Y+3.6,z0-.03,'north','JUMP TOWER',GREEN,1.6) if 0 else None
    text(x,Y+3.9,tz+.5,'east','JUMP TOWER',GREEN,1.7); text(x,Y+3.55,tz+.5,'east','lime elevator: jump = up, sneak = down',WHITE,.65); text(x,Y+3.3,tz+.5,'east','walk off a board: the slime throws you back up',WHITE,.65); text(x,Y+3.05,tz+.5,'east','with Slime Boots every floor does that',GOLD,.65)
def build():
    path(); jetty(); shack(); barbecue(); tank(); pontoon(); goal(-54,'white_concrete','Target 1: the slingshot'); goal(-37,'yellow_concrete','Target 2: the second bounce',rz=8); marks(); tower()
    connect((-203,58,-122,-154,104,-24))
    import d_guide      # the guide book mentions the bay now
    for x,y,z,f in((60,160,24,'south'),(-83,171,4,'north')): put1(x,y,z,f'lectern[facing={f},has_book=true]',d_guide.book())
