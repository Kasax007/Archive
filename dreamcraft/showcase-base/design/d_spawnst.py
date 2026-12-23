"""The seven stations of 'First Light' (called by d_spawn.build). Local coordinates, 0/0 = world spawn.
Everything a visitor has to click stands outside of the 16 blocks around the spawn point (there the game itself blocks every click)."""
import math, random, re
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from rooms import *
from house import Fr, house, style, fam, TUDOR, snowtop
from d_home import Home, goods
from d_village import MF, offers, state, YAW
import d_spawn as S
P0,Q0,G0=109,103,107
XX,ZZ=S.XX,S.ZZ
CF='cobblefurnies:'; FD='farmersdelight:'; ML='mcwlights:'; T_='dawnoftimebuilder:'; DC='decocraft:'; HO='mcwholidays:'; MV='magic_vibe_decorations:'; BY='beautify:'; SD='storagedelight:'; CR='cratedelight:'
SLATE=fam('dawnoftimebuilder:roofing_slates'); GRAYT=fam('dawnoftimebuilder:gray_roof_tiles'); DOAK=fam('dark_oak_planks'); SPR=fam('spruce_planks')
POST='stripped_dark_oak_log[axis=y]'; BEAM='stripped_dark_oak_log[axis={a}]'; BEAMW='stripped_dark_oak_log[axis={n}]'
BASE=TUDOR['base']; WALL=TUDOR['wall']
PAVE=Mix(('polished_andesite',4),('stone_bricks',3),('andesite',1.5),('smooth_stone',1),noise=3,seed=51)
WOOD=Mix(('spruce_planks',5),('stripped_spruce_wood[axis=y]',.6),noise=2,seed=52)
YAWT={'south':0,'west':90,'north':180,'east':-90}
# ---------------------------------------------------------------- writing
def esc(t): return t.replace('\\','\\\\').replace('"','\\"')
def comp(line,base):
    out=[]
    for p in re.split(r'(\*[^*]+\*)',line):
        if not p: continue
        out.append('{text:"%s",color:"#ffcf5a",bold:1b}'%esc(p[1:-1]) if p[0]=='*' and p[-1]=='*' and len(p)>2 else '{text:"%s",color:"%s"}'%(esc(p),base))
    return out
def txt(x,y,z,f,lines,scale=1.,base='#f4efe4',align='left',bg=0,width=2000,bill='fixed',rng=None):
    """a text display; lines may hold *golden* words"""
    lines=[lines] if isinstance(lines,str) else lines; C=[]
    for k,l in enumerate(lines):
        if k: C.append('{text:"\\n"}')
        C+=comp(l,base)
    ent('minecraft:text_display',x,y,z,'{Tags:["dcbase"],billboard:"%s",alignment:"%s",background:%d,line_width:%d,shadow:1b,brightness:{sky:15,block:15},%sRotation:[%df,0f],transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[%.2ff,%.2ff,%.2ff]},text:{text:"",extra:[%s]}}'%(bill,align,bg,width,'view_range:%.1ff,'%rng if rng else '',YAWT[f],scale,scale,scale,','.join(C)))
def board(F,u0,v0,u1,v1,w,title,lines,scale=.8,tscale=1.5,field='black_concrete',rim='stripped_spruce_log',side='f',legs=False,color='#ffcf5a'):
    """a chalk board: wooden frame, dark field, title and lines; w = its own layer; side f = readable from the front of F, b = from behind"""
    f=F.f if side=='f' else OPP[F.f]; o=D4[f]
    for u in range(u0,u1+1):
        for v in range(v0,v1+1):
            hz=v in(v0,v1); vt=u in(u0,u1); F.set(u,v,w,rim+'[axis=y]' if vt else rim+'[axis={a}]' if hz else field)
    if legs:
        for u in(u0,u1):
            for v in range(1,v0): F.set(u,v,w,rim+'[axis=y]')
    a=F.p((u0+u1)//2,0,w); r=RIGHT[F.f]; m=((u0+u1)/2-(u0+u1)//2); x=a[0]+.5+o[0]*.54+r[0]*m; z=a[2]+.5+o[1]*.54+r[1]*m; top=F.y+v1; bot=F.y+v0+1
    txt(x,top-.12-.25*tscale,z,f,title,tscale,color,'center'); h=.25*scale*len(lines); free=top-.2-.25*tscale-bot; txt(x,bot+max(.05,(free-h)/2),z,f,lines,scale)
def wboard(x,y,z,f,w,h,title,lines,**k):
    """the same on two legs, free standing; x/z = middle, y = ground block"""
    F=Fr(x,y,z,f); hw=w//2; board(F,-hw,k.pop('v0',2),hw,k.pop('v0_',2)+h-1,0,title,lines,legs=True,**k)
    for u in range(-hw-1,hw+2): F.set(u,2+h,0,'dark_oak_slab[type=bottom]'); 
    for u in(-hw,hw): F.set(u,3+h,0,'additionallanterns:amethyst_lantern')
def name_over(x,y,z,n,t,sub=None,scale=2.6):
    """the name of a station, floating over it and turning to whoever looks"""
    txt(x+.5,y,z+.5,'south',[f'*{n}*  {t}']+([sub] if sub else []),scale,'#ffffff','center',bill='center',rng=2.2,bg=0x50000000)
def box(x0,z0,x1,z1): return (XX>=x0)&(XX<=x1)&(ZZ>=z0)&(ZZ<=z1)
def terrace(m,y,top,open_=(),rail=True,lamp=5,wall=None):
    """a piece of ground at height y; where the land outside lies lower: a retaining wall with a parapet"""
    S.level(m,y,top); P=np.pad(m,1); wall=wall or S.STONE; k=0; G=S.GH.copy()
    for j,i in zip(*np.nonzero(m)):
        x,z=int(S.X[i]),int(S.Z[j]); out=[(x+a,z+b) for a,b in D4.values() if not P[j+1+b,i+1+a]]
        if not out: continue
        lo=min(int(G[min(95,max(0,b+48)),min(95,max(0,a+48))]) for a,b in out)
        if lo>=y-1: continue
        for yy in range(lo-1,y+1): put1(x,yy,z,pick(wall,x,yy,z))
        if rail and not any(q(x,z) for q in open_) and get(x,y+1,z)==0:
            k+=1; pier=(x+z)%lamp==0
            put1(x,y+1,z,'chiseled_stone_bricks' if pier else 'stone_brick_wall'); 
            if pier: put1(x,y+2,z,'additionallanterns:amethyst_lantern')
    S.GH[m]=y
def tree(x,y,z,h=9,r=2.4,seed=1): spruce(x,y+1,z,h,r,seed=seed,snow=.8)
def pot(x,y,z,p): put1(x,y,z,p)
# ---------------------------------------------------------------- the ground of all stations
OPN=[lambda x,z:math.hypot(x,z)<=S.R+2.2]
def grounds():
    side=lambda q:(lambda x,z:'snow_block' if q(x,z) else pick(PAVE,x,P0,z))
    terrace(box(-11,17,11,34)&(S.D>S.R),P0,side(lambda x,z:abs(x)>9 or z>32),OPN+[lambda x,z:x>9])
    terrace(box(14,11,30,27)&(S.D>S.R),P0,side(lambda x,z:x>28 or z>25 or z<13),OPN+[lambda x,z:x<17 and z<14])
    terrace(box(17,-10,33,10)&(S.D>S.R),P0,side(lambda x,z:x>31 or abs(z)>8),OPN)
    terrace(box(11,-17,17,-10)&(S.D>S.R),P0,side(lambda x,z:False),OPN+[lambda x,z:z<-14 or x>14])
    terrace(box(9,9,17,17)&(S.D>S.R),P0,side(lambda x,z:False),OPN+[lambda x,z:True])
    terrace((box(-7,-33,7,-17)|box(-14,-22,14,-16))&(S.D>S.R)&~box(12,-16,20,-10),P0,side(lambda x,z:False),OPN+[lambda x,z:x>=12 and z>=-18])
    m=box(16,-32,31,-17); S.level(m,G0,'snow_block'); S.GH[m]=G0
    f=np.hypot(XX+38,ZZ)<=9.2; S.level(f,Q0,lambda x,z:fcpat(x,z)); S.GH[f]=Q0
    f=np.hypot(XX+25,ZZ+23)<=8.6; S.level(f,Q0,Mix(('gravel',3),('coarse_dirt',2),('packed_mud',1),('snow_block',.8),noise=3,seed=55)); S.GH[f]=Q0
    f=np.hypot(XX+24,ZZ-22)<=10.4; S.level(f,Q0,Mix(('stone_bricks',3),('cobblestone',2),('polished_andesite',2),('snow_block',.9),noise=3,seed=56)); S.GH[f]=Q0
def fcpat(x,z):
    d=math.hypot(x+38,z); a=math.atan2(z,x+38); k=abs(((a/(2*math.pi)*8+.5)%1)-.5)*2*math.pi/8*d
    return 'polished_deepslate' if d>8.3 else 'smooth_quartz' if k<.7 and d>3 else 'polished_diorite' if abs(d-5.5)<.5 else pick(PAVE,x,Q0,z)
# ---------------------------------------------------------------- 1 the welcome hall
def hall():
    F=Fr(0,P0,20,'north'); g=F.fill
    g(-8,-1,0,8,-1,12,BASE); g(-8,0,0,8,0,12,'polished_andesite'); g(-7,0,0,7,0,11,WOOD); g(-9,1,-2,9,20,13,'air')
    for w in range(13):
        for s in(-8,8):
            for v in range(1,7): F.set(s,v,w,POST if w%4==0 else BASE if v==1 else BEAMW if v==6 else WALL)
    for u in range(-8,9):
        for v in range(1,7): F.set(u,v,12,POST if u%4==0 else BASE if v==1 else BEAM if v==6 else WALL)
        F.set(u,6,0,BEAM)
    for u in(-8,-4,4,8):
        F.set(u,1,0,'polished_andesite'); 
        for v in range(2,7): F.set(u,v,0,POST)
    for s in(-1,1):
        for u in(5,6,7):
            F.set(s*u,1,0,BASE); 
            for v in(2,3,4,5): F.set(s*u,v,0,'light_gray_stained_glass_pane' if False else 'glass_pane')
        F.set(s*3,5,0,st('dark_oak_stairs',facing=F_dir(F,'l' if s<0 else 'r'),half='top'))
        for w in(2,10):
            for v in(3,4,5): F.set(s*8,v,w,'glass_pane')
            F.set(s*9,2,w,'spruce_leaves[persistent=true]'); F.set(s*9,1,w,'spruce_planks')
    y=P0+7; gable(-8,20,8,32,y,'z',SLATE,steep=1.25,over=2,trim=DOAK); gable_wall(-8,20,8,32,y,'z',WALL,steep=1.25,over=2)
    for w in(0,12):                                                    # timber frame in both gables
        for u in range(-8,9):
            for v in range(7,19):
                if F.get(u,v,w) and name(F.get(u,v,w)).split(':')[-1] in('white_wattle_and_daub','calcite'):
                    if u%4==0 or v==10 or (v>10 and abs(abs(u)-(16-v))<1): F.set(u,v,w,POST if u%4==0 else BEAM)
    for v in(12,13): F.set(0,v,0,'glass_pane'); F.set(0,v,12,'glass_pane')
    for w in(4,8):                                                     # open roof: tie beams, king posts, braces
        for u in range(-7,8): F.set(u,6,w,BEAM)
        for v in range(7,17):
            if F.get(0,v,w)==0: F.set(0,v,w,POST)
        for s in(-1,1):
            F.set(s*7,5,w,st('dark_oak_stairs',facing=F_dir(F,'r' if s>0 else 'l'),half='top'))
            for k in range(1,5):
                if F.get(s*k,7+k,w)==0: F.set(s*k,7+k-1,w,st('dark_oak_stairs',facing=F_dir(F,'l' if s>0 else 'r'),half='bottom'))
        for u in((-5,0,5) if w==4 else(-5,5)): F.set(u,5,w,'additionallanterns:amethyst_lantern[hanging=true]')      # the middle one would hide the title of the board
        for u in(-3,3): F.set(u,7,w,'candle[candles=4,lit=true]')
    # inside: a runner, benches, books, three lecterns, three boards
    for w in range(0,9):
        for u in(-1,0,1): F.set(u,1,w,'red_carpet' if u==0 else 'gray_carpet') if not(w==0 and 0) else None
    for w in(2,4,6):
        for s in(-1,1):
            for u in(3,4,5): F.set(s*u,1,w,'spruce_stairs[facing={f},half=bottom,shape=straight]')
    for u in(-2,0,2): F.set(u,1,9,'lectern[facing={f},has_book=true]',BOOK)
    F.set(-1,1,9,'potted_fern'); F.set(1,1,9,'potted_fern')
    board(F,-5,2,5,7,11,'YOUR FIRST STEPS',['*1*  Press *J*. The quest book shows you the whole pack, step by step.','*2*  Look around: workshop, inn and market are here for everybody.','*3*  Walk through the *Wandering Gate* in the north.','     It carries you to a free place in the wild.','*4*  You like it there? Type */home set base* and come back','     any time with */home base*.','*5*  Make it yours: press *M*, hold the *right mouse button* and drag','     over the chunks around you, then *Claim Selected*.'],scale=.86)
    for s in(-1,1): bookcase(*[F.p(s*7,1,11)[k] for k in(0,1,2)],F.f,1,5,seed=s+3,top='dark_oak_slab[type=bottom]'); F.set(s*6,1,11,'potted_flowering_azalea_bush'); F.set(s*6,2,11,'air')
    L=Fr(-7,P0,26,'east'); board(L,-3,2,3,6,0,'GOOD TO KNOW',['*/spawn*  back to this place','*/back*  to where you were before','*/rtp*  a random place in the wild','*/tpa NAME*  visit a friend','*M* map   *B* waypoint   *J* quest book','*R* how to craft it   *U* what it is good for'],scale=.8)
    L=Fr(7,P0,26,'west'); board(L,-3,2,3,6,0,'YOU ARE SAFE HERE',['Monsters and players cannot hurt you at spawn.','','*Good neighbours*','Claimed land belongs to somebody: ask first.','Keep your animals on your own land.','Questions? Ask in chat, or on Discord:','discord.gg/zuZVtVvJaY'],scale=.74)
    for w in(1,11):
        for s in(-1,1): F.set(s*7,1,w,'potted_spruce_sapling') if F.get(s*7,1,w)==0 else None
    for u in(-4,4): F.set(u,4,-1,'lantern[hanging=false]') if False else None
    for s in(-1,1): put1(s*4,P0+5,19,ML+'tavern_lantern[hanging=true]'); put1(s*4,P0+6,19,'dark_oak_fence')
    B2=Fr(0,P0,19,'north'); 
    for u in range(-5,6):
        for v in(8,9): F.set(u,v,-1,'stripped_spruce_log[axis={a}]' if abs(u)<5 else 'stripped_spruce_log[axis=y]')
    x,_,z=F.p(0,0,-1); txt(x+.5,P0+8.28,z+.5-.55,'north','WELCOME TO DREAMCRAFT',2.1,'#ffffff','center'); name_over(0,P0+21,20,1,'Welcome Hall','first steps, commands, guide book')
def F_dir(F,d): return dirs('{'+d+'}',F.f)
# ---------------------------------------------------------------- 2 the workshop
def workshop():
    F=Fr(18,P0,19,'west'); g=F.fill
    g(-6,-1,0,6,-1,10,BASE); g(-6,0,0,6,0,10,'polished_andesite'); g(-5,0,0,1,0,9,Mix(('smooth_stone',2),('stone_bricks',3),('andesite',2),seed=61)); g(2,0,1,5,0,9,'dark_oak_planks'); g(-6,1,-1,6,14,10,'air')
    for u in(-6,-2,2,6):
        for w in(0,5,10):
            if w==5 and abs(u)<6: continue
            F.set(u,1,w,'polished_andesite'); [F.set(u,v,w,'stripped_spruce_log[axis=y]') for v in range(2,6)]
    for u in range(-6,7):
        F.set(u,5,0,'stripped_spruce_log[axis={a}]')
        for v in range(1,6): F.set(u,v,10,'stripped_spruce_log[axis=y]' if u%4==2 else BASE if v<3 else 'stripped_spruce_log[axis={a}]' if v==5 else WALL)
    for w in range(0,11):
        for s in(-6,6):
            F.set(s,5,w,'stripped_spruce_log[axis={n}]')
            for v in range(1,5):
                if w in(0,5,10): continue
                F.set(s,v,w,BASE if v==1 else (WALL if v<5 else BASE) if w>5 else ('spruce_fence' if v==2 else 'air'))
    y=P0+6; gable(18,13,28,25,y,'z',GRAYT,steep=1.15,over=1,trim=SPR); gable_wall(18,13,28,25,y,'z',WALL,steep=1.15,over=1)
    for u in(-6,-2,2,6):                                               # rafters
        for w in range(1,10): F.set(u,5,w,'stripped_spruce_log[axis={n}]') 
    # the smithy: furnaces under a hood, chimney through the roof
    for u,q in((-5,'furnace[facing={f},lit=false]'),(-4,'blast_furnace[facing={f},lit=false]'),(-3,'furnace[facing={f},lit=false]'),(-2,'smoker[facing={f},lit=false]'),(-1,'furnace[facing={f},lit=false]')): F.set(u,1,9,q); F.set(u,2,9,'bricks'); F.set(u,3,9,'brick_stairs[facing={b},half=bottom,shape=straight]')
    for v in range(3,17): F.set(-3,v,9,'bricks')
    F.set(-3,17,9,'campfire[facing={f},lit=true]'); F.set(-4,2,9,'campfire[facing={f},lit=true]') if False else None
    # the bench in the middle, tools at the left
    for u in(-1,0,1): F.set(u,1,4,'crafting_table')
    F.set(-1,1,5,'loom[facing={b}]'); F.set(0,1,5,'cartography_table'); F.set(1,1,5,'stonecutter[facing={b}]')
    F.set(-5,1,2,'anvil[facing={f}]'); F.set(-5,1,4,'grindstone[face=floor,facing={f}]'); F.set(-5,1,6,'smithing_table'); F.set(-5,1,7,'anvil[facing={f}]'); F.set(0,1,9,'ender_chest[facing={f}]'); F.set(-5,1,3,'barrel[facing=up,open=false]'); F.set(-5,1,5,CR+'coal_crate' if CR+'coal_crate' in B else 'coal_block')
    # enchanting in the right corner: shelves set into the walls
    F.set(4,1,8,'enchanting_table'); R=random.Random(4)
    for v in(1,2):
        for u in range(2,6): F.set(u,v,10,'bookshelf')
        for w in range(6,10): F.set(6,v,w,'bookshelf')
        F.set(6,v,10,'bookshelf'); F.set(2,v,10,'bookshelf')
    for w in range(6,10):
        for u in(3,4,5): F.set(u,1,w,'purple_carpet') if F.get(u,1,w)==0 and not(3<=u<=5 and 7<=w<=9) else None
    F.set(4,4,7,'additionallanterns:purple_amethyst_lantern[hanging=true]'); [F.set(4,v,7,'iron_chain[axis=y]') for v in range(5,9) if F.get(4,v,7)==0]      # up to the roof
    for u,w in((0,3),(-4,4),(0,7)):
        F.set(u,4,w,ML+'tavern_lantern[hanging=true]'); 
        for v in range(5,13):
            if F.get(u,v,w): break
            F.set(u,v,w,'iron_chain[axis=y]')
    W=F; board(W,1,3,5,5,10,'',[''],scale=.1,tscale=.1) if False else None
    # tips on a board beside the entrance, readable from the square
    board(F,-6,3,-3,4,0,'','',scale=.1) if False else None
    T1=Fr(17,P0,28,'west')
    B3=Fr(28,P0,19,'west'); x,yy,z=F.p(3,0,10); txt(x-.05,P0+3.35,z+1.0,'west',['*Vein miner*: hold the key left of *1*','while you mine or chop: the whole vein','or tree comes down at once.','*Recipes*: point at an item and press *R*.','*U* shows what you can make of it.'],.62)
    for u in range(-3,4): F.set(u,6,-1,'stripped_dark_oak_log[axis={a}]') if False else None
    for u in range(-3,4):
        for v in(6,7): F.set(u,v,-1,'stripped_dark_oak_log[axis={a}]')
    x,_,z=F.p(0,0,-1); txt(x+.5-.55,P0+6.42,z+.5,'west','WORKSHOP',2.,'#ffffff','center'); name_over(20,P0+16,19,2,'Workshop','tools, furnaces and enchanting for everybody')
# ---------------------------------------------------------------- 3 the inn
def inn():
    s=style(roof=SLATE,wall=Mix(('white_terracotta',5),('calcite',.6),seed=4),ground=Mix(('stone_bricks',4),('andesite',1),('cobblestone',1),seed=3),post='stripped_spruce_log[axis=y]',beam='stripped_spruce_log[axis={a}]',beamw='stripped_spruce_log[axis={n}]',trim=SPR)
    seed=next(k for k in range(50) if random.Random(k*977+20*13).random()<.5)       # chimney at the right end
    F=house(20,P0,0,'west',15,11,2,s,seed=seed,dormers=2,porch=True); H=Home(20,P0,0,'west','inn'); q,d=H.s,H.d
    for v in(1,2): F.set(-6,v,1,'air') if False else None
    # hearth in the back right corner
    for u in(3,4,5): 
        for v in(1,2,3,4): H.x(u,v,9,pick(Mix(('bricks',4),('stone_bricks',1),seed=77),*H.F.p(u,v,9)))
    for v in(1,2): q(3,v,8,'stone_bricks'); H.x(6,v,8,'stone_bricks')
    q(4,1,8,T_+'fireplace[axis={a},lit=true,horizontal_connection=right]'); q(5,1,8,T_+'fireplace[axis={a},lit=true,horizontal_connection=left]')
    for u in(3,4,5,6): q(u,3,8,'spruce_slab[type=bottom]')
    q(3,4,8,BY+'lamp_candelabra_orange[facing={f},hanging=false,on=true]'); q(5,4,8,'potted_red_tulip')
    d(5,1,6,'b','armchair_leather_brown'); d(3,1,6,'b','rocking_chair_spruce')
    # the bar with the innkeeper behind it
    for u in range(-4,1): H.mf(u,1,6,'dark_oak','counter','f')
    q(-3,2,6,FD+'honey_glazed_ham_block[facing={f},servings=4]'); q(-1,2,6,'cake[bites=0]'); q(0,2,6,BY+'lamp_candelabra_red[facing={f},hanging=false,on=true]')
    for u in(-4,-2,0): d(u,1,5,'b','stool_1_spruce')
    for u,k in((-4,'barrel[facing={f},open=false]'),(-3,FD+'stove[facing={f},lit=true]'),(-2,'smoker[facing={f},lit=false]'),(-1,'barrel[facing={f},open=false]'),(0,'barrel[facing={f},open=false]'),(1,CR+'apple_crate' if CR+'apple_crate' in B else 'hay_block[axis=y]')): q(u,1,9,k)
    q(-3,2,9,FD+'cooking_pot[facing={f},support=none]'); q(1,2,9,FD+'carrot_crate')
    H.shelf(-1,3,9,'f','spruce',('honey_bottle','bowl','farmersdelight:apple_cider')); H.shelf(0,3,9,'f','spruce',('farmersdelight:hot_cocoa','farmersdelight:melon_juice','honey_bottle'))
    keeper(H.F,-2,7,'west','butcher','Innkeeper','E*1>bread*6;E*1>baked_potato*8;E*2>cooked_beef*6;E*1>farmersdelight:hot_cocoa*4;wheat*20>E*1;potato*26>E*1;sweet_berries*10>E*1')
    # tables
    for m in(-1,1):
        for u in(3,4):
            for w in(2,3): q(m*u,1,w,CF+'spruce_table')
        for w in(2,3): q(m*5,1,w,CF+'spruce_chair[facing=%s]'%H.dir('l' if m>0 else 'r')); q(m*2,1,w,CF+'spruce_chair[facing=%s]'%H.dir('r' if m>0 else 'l'))
    q(4,2,2,BY+'lamp_candelabra_white[facing={r},hanging=false,on=true]'); q(3,2,3,FD+'roast_chicken_block[facing={r},servings=4]'); q(-4,2,3,FD+'shepherds_pie_block[facing={l},servings=4]'); q(-3,2,2,BY+'lamp_candelabra_white[facing={r},hanging=false,on=true]')
    for u,w in((-4,3),(4,3)): H.lamp(u,4,w,ML+'tavern_lantern[hanging=true]',ceil=5)
    H.rug(0,1,1,0,4,'red_carpet'); d(1,1,1,'b','coat_stand_spruce')
    # upstairs: six beds
    col=['red','blue','green','purple','yellow','cyan']
    for k,(u,w,h) in enumerate(((-4,9,'b'),(-2,9,'b'),(0,9,'b'),(2,9,'b'),(4,9,'b'),(6,6,'r'))):
        if h=='b': q(u,6,9,f'{col[k]}_bed[facing={{b}},part=head]'); q(u,6,8,f'{col[k]}_bed[facing={{b}},part=foot]'); q(u+1,6,9,'spruce_slab[type=top]'); q(u+1,7,9,'lantern' if k%2==0 else 'potted_fern')
        else: q(6,6,5,f'{col[k]}_bed[facing={{r}},part=head]'); q(5,6,5,f'{col[k]}_bed[facing={{r}},part=foot]')
    H.rug(-3,6,3,4,5,'light_gray_carpet','white_carpet'); q(3,6,1,'bookshelf'); q(4,6,1,'bookshelf'); q(3,7,1,'potted_red_tulip'); d(0,6,2,'b','armchair_leather_brown'); H.lamp(0,9,4,ML+'tavern_lantern[hanging=true]')
    X=H.F.p(0,0,9); txt(X[0]+.45,P0+9.1,X[2]+.5,'west',['*Sleep well!* A bed here makes the inn your home after a death.','Sleep in your own bed once and you will wake up there instead.'],.55,align='center')
    X=H.F.p(0,0,-1); txt(X[0]+.5-3.7,P0+4.95,X[2]+.5,'west','THE SNOWED INN',1.6,'#ffffff','center'); name_over(22,P0+20,0,3,'Inn','warm food downstairs, beds upstairs')
def keeper(F,u,w,look,prof,nm_,of,kind='snow',v=1,ws=None):
    x,y,z=F.p(u,v,w)
    ent('minecraft:villager',x+.5,y,z+.5,'{Tags:["dcbase"],PersistenceRequired:1b,Rotation:[%df,0f],Xp:250,CustomName:{text:"%s"},home_radius:2,home_pos:[I;%d,%d,%d],VillagerData:{profession:"minecraft:%s",level:5,type:"minecraft:%s"},Offers:%s}'%(YAWT[look],nm_,x,y,z,prof,kind,offers(of)))
# ---------------------------------------------------------------- 4 the claim garden: exactly one chunk, x 16..31, z -32..-17
def garden():
    x0,z0,x1,z1=16,-32,31,-17; y=G0
    for k in range(4):                                                 # steps down from the terrace to the gate of the garden
        pass
    for x in range(x0,x1+1):
        for z in(z0,z1): 
            if z==z1 and x in(19,20): continue
            put1(x,y+1,z,'spruce_fence' if x not in(x0,x1) else 'stripped_dark_oak_log[axis=y]')
    for z in range(z0,z1+1):
        for x in(x0,x1): put1(x,y+1,z,'spruce_fence' if z not in(z0,z1) else 'stripped_dark_oak_log[axis=y]')
    for x in(x0,x1):
        for z in(z0,z1):
            for v in(2,3,4): put1(x,y+v,z,'stripped_dark_oak_log[axis=y]')
            put1(x,y+5,z,'magic_vibe_decorations:ametrine_crystal_block'); put1(x,y+6,z,'amethyst_cluster[facing=up]')
    # the border of the claim as a thin wall of light
    def pane(x,z,sx,sz): ent('minecraft:block_display',x,y+2,z,'{Tags:["dcbase"],block_state:{id:"minecraft:purple_stained_glass"},brightness:{sky:15,block:15},transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[%.2ff,3f,%.2ff]}}'%(sx,sz))
    pane(x0+1,z0+.45,14,.04); pane(x0+1,z1+.45,2,.04); pane(x0+5,z1+.45,10,.04); pane(x0+.45,z0+1,.04,14); pane(x1+.45,z0+1,.04,14)
    for x in(18,21): put1(x,y+2,z1,'stripped_dark_oak_log[axis=y]'); put1(x,y+3,z1,'lantern')
    # a first base
    h=house(26,G0,-24,'south',7,6,1,dict(style(roof=SPR,wall='spruce_planks',post='stripped_spruce_log[axis=y]',beam='stripped_spruce_log[axis={a}]',beamw='stripped_spruce_log[axis={n}]',trim=DOAK),base=Mix(('cobblestone',3),('stone',1),seed=5)),seed=2,role=None,chimney=True)
    H=Home(26,G0,-24,'south','cottage'); H.s(-2,1,4,'red_bed[facing={b},part=head]'); H.s(-2,1,3,'red_bed[facing={b},part=foot]'); H.s(-1,1,4,'crafting_table'); H.s(0,1,4,'chest[facing={f}]'); H.s(1,1,4,'furnace[facing={f},lit=false]'); H.rug(-1,1,2,1,3,'brown_carpet')
    for x in range(18,23):
        for z in range(-30,-25): put1(x,y,z,'water[level=0]' if (x,z)==(20,-28) else 'farmland[moisture=7]'); put1(x,y+1,z,('wheat[age=%d]'%(4+int(rnd(x,1,z,3)*4)) if x<20 else 'carrots[age=%d]'%(3+int(rnd(x,1,z,3)*5))) if (x,z)!=(20,-28) else 'air')
    put1(20,y+1,-28,'lily_pad')
    for x in range(17,24): 
        for z in(-31,-25): put1(x,y,z,'spruce_log[axis=x]')
    for z in range(-31,-24):
        for x in(17,23): put1(x,y,z,'spruce_log[axis=z]')
    for x,z in((19,-18),(20,-18),(19,-19),(20,-19),(20,-20),(21,-20),(21,-21),(22,-21),(23,-22),(24,-22),(25,-22),(26,-22),(24,-21),(25,-21),(22,-22)): put1(x,y,z,'dirt_path')
    tree(29,y,-20,9,2.3,3); put1(17,y+1,-20,'barrel[facing=up,open=false]'); put1(17,y+1,-21,'composter[level=4]'); put1(18,y+1,-22,'hay_block[axis=x]')
    ent('minecraft:sheep',28.5,y+1,-19.5,'{Tags:["dcbase"],PersistenceRequired:1b,Color:0b,home_radius:5,home_pos:[I;27,%d,-20]}'%(y+1)); ent('minecraft:cat',24.5,y+1,-20.5,'{Tags:["dcbase"],PersistenceRequired:1b,variant:"minecraft:red",home_radius:5,home_pos:[I;25,%d,-21]}'%(y+1))
    wboard(27,G0+1,-15,'south',9,6,'CLAIM YOUR LAND',['*1*  Go to the place of your base and press *M* for the map.','*2*  Hold the *right mouse button* and drag over the chunks around you.','*3*  *Right-click* the selection and choose *Claim Selected*.','','Now nobody else can build, break or open your chests there.','This garden is exactly *one chunk*: 16 by 16 blocks. You have *500*.','Friends may join you: press *\'* and invite them to your *party*.'],scale=.68)
    name_over(23,G0+15,-24,4,'Claim Garden','how to protect your land')
# ---------------------------------------------------------------- 5 the wandering gate
GZ=-28; GY_=P0+6
def gate():
    x0=0
    for z in range(GZ-3,GZ+5):                                         # a dais of two half steps
        for x in range(-7,8):
            d=max(abs(x)-5.5,abs(z-GZ)-2,0)
            if d<=0: put1(x,P0+1,z,'smooth_quartz_slab[type=bottom]' if get(x,P0+1,z)==0 else kit.S[get(x,P0+1,z)])
    RUNE=['magic_vibe_decorations:ametrine_crystal_lamp','magic_vibe_decorations:diamond_crystal_lamp']
    for dz,ro,ri in((-1,5.9,4.7),(0,6.6,4.7),(1,5.9,4.7)):
        for x in range(-7,8):
            for yy in range(P0-1,GY_+8):
                d=math.hypot(x,yy-GY_)
                if ri<d<=ro:
                    a=math.degrees(math.atan2(yy-GY_,x))%360; k=min(a%30,30-a%30)
                    put1(x,yy,GZ+dz,('purpur_block' if d>5.7 else 'end_stone_bricks') if dz==0 else ('amethyst_block' if k<5 else pick(Mix(('quartz_bricks',4),('smooth_quartz',2),('chiseled_quartz_block',.7),seed=63),x,yy,GZ+dz)))
                elif d<=ri and yy>P0: put1(x,yy,GZ+dz,'air')
    for k in range(1,12):                                              # lamps in the ring
        a=math.radians(k*30-90); x,yy=round(math.cos(a)*5.3),round(GY_+math.sin(a)*5.3)
        if yy>P0+1:
            for dz in(-1,1): put1(x,yy,GZ+dz,RUNE[k%2])
    for a in range(0,181,30):
        q=math.radians(a); x,yy=round(math.cos(q)*7.4),round(GY_+math.sin(q)*7.4)
        if get(x,yy,GZ)==0: put1(x,yy,GZ,'amethyst_cluster[facing=%s]'%('up' if 45<=a<=135 else 'east' if a<45 else 'west'))
    put1(0,GY_+7,GZ,'amethyst_block'); put1(0,GY_+8,GZ,'end_rod[facing=up]')
    n=0
    for x in range(-4,5):                                              # the surface you walk through
        for yy in range(P0+1,GY_+5):
            if math.hypot(x,yy-GY_)<=4.72 and get(x,yy,GZ)==0:
                ent('minecraft:block_display',x,yy,GZ,'{Tags:["dcbase"],block_state:{id:"minecraft:nether_portal",properties:{axis:"x"}},brightness:{sky:15,block:15}}'); n+=1
                if (x+yy)%3==0: put1(x,yy,GZ,'light[level=11]')
    print('portal cells',n)
    for s in(-1,1):                                                    # two obelisks
        for v in range(1,8): put1(s*6,P0+v,-20,'quartz_pillar[axis=y]' if v>1 else 'chiseled_quartz_block')
        put1(s*6,P0+8,-20,'magic_vibe_decorations:ametrine_crystal_lamp'); put1(s*6,P0+9,-20,'end_rod[facing=up]')
    A=Fr(-5,P0,-22,'south'); 
    wboard(-10,P0,-21,'south',7,4,'INTO THE WILD',['Walk through the gate! It carries','you to a free place in the wild,','up to *10,000* blocks away.'],scale=.8,tscale=1.25) 
    wboard(10,P0,-21,'south',7,4,'BEFORE YOU GO',['Take food, tools and a *bed*.','*/spawn* brings you back here,','*/rtpback* to your landing place.'],scale=.8,tscale=1.25)
    name_over(0,GY_+10,GZ,5,'Wandering Gate','walk through: a random place in the wild')
# ---------------------------------------------------------------- 6 the camp fire
def camp():
    cx,cz,y=-25,-23,Q0
    for x in(-1,0,1):
        for z in(-1,0,1): put1(cx+x,y+1,cz+z,'cobblestone' if x and z else 'campfire[facing=north,lit=true]' if not(x or z) else 'cobblestone_slab[type=bottom]')
    for k in range(8):
        a=k*math.pi/4+.39; x,z=round(cx+math.cos(a)*4.6),round(cz+math.sin(a)*4.6); put1(x,y+1,z,'stripped_spruce_log[axis=%s]'%('z' if abs(math.cos(a))>.7 else 'x'))
    def tent(x,z,f,c):
        F=Fr(x,y,z,f)
        for w in range(0,5):
            for s in(-1,1): F.set(s*2,1,w,c+'_wool'); F.set(s,2,w,c+'_wool'); 
            F.set(0,3,w,'white_wool' if w%2 else c+'_wool')
        F.set(0,1,4,c+'_wool'); F.set(-1,1,4,c+'_wool'); F.set(1,1,4,c+'_wool'); F.set(0,2,4,c+'_wool'); F.set(-1,1,2,'brown_carpet'); F.set(-1,1,3,'white_carpet'); F.set(1,1,3,'lantern'); F.set(1,1,2,'barrel[facing=up,open=false]')
        F.set(0,3,-1,'spruce_fence'); F.set(0,2,-1,'lantern[hanging=true]')
    tent(cx-7,cz+1,'east','red'); tent(cx+3,cz-7,'south','blue') if False else None
    wboard(cx,y,cz-8,'south',9,5,'PLAY TOGETHER',["*'*  (apostrophe) opens your *party*. Invite friends:",'    they may build and open chests on your land.','*/quests team create NAME*  shares quests and rewards.','*/quests team invite NAME*  brings a friend into the team.','*/tpa NAME*  asks a player if you may come over.'],scale=.76)
    for a in(45,135,225,315): q=math.radians(a); S.lampost(round(cx+math.cos(q)*8),y,round(cz+math.sin(q)*8))
    for x,z in((cx+6,cz+4),(cx-5,cz+6)): put1(x,y+1,z,HO+'pile_of_oak_wood[facing=north]' if HO+'pile_of_oak_wood' in B else 'spruce_log[axis=x]')
    name_over(cx,y+9,cz,6,'Camp Fire','parties, quest teams, friends')
# ---------------------------------------------------------------- 7 the market
def stand2(x,y,z,f,ca,cb,prof,nm_,of,ws,G):
    """a stall: counter with goods, striped roof, trader between counter and workstation"""
    F=Fr(x,y,z,f)
    for u in(-2,2):
        for w in(0,3):
            for v in(1,2,3): F.set(u,v,w,'stripped_spruce_log[axis=y]' if v==1 or w else 'spruce_fence')
    for u in range(-2,3): F.set(u,1,0,'barrel[facing={f},open=false]' if u%2 else 'stripped_spruce_wood[axis=y]')
    for w in(1,2):
        for u in(-2,2): F.set(u,1,w,'spruce_planks')
    for u in(-1,1): F.set(u,1,3,'spruce_planks'); F.set(u,2,3,CR+'apple_crate' if CR+'apple_crate' in B and u<0 else 'hay_block[axis=y]' if u<0 else 'barrel[facing={f},open=false]')
    F.set(0,1,3,ws); F.set(-1,1,2,'spruce_planks'); F.set(1,1,2,'spruce_planks'); F.set(-1,1,1,'air'); F.set(1,1,1,'air')
    for w in range(-1,5):
        for u in range(-3,4):
            v=5-abs(w-1.5)//1.01; F.set(u,int(v),w,(ca if u%2==0 else cb)+'_wool')
    for k,q in enumerate(G): F.set(-2+k,2,0,q) if q else None
    F.set(0,3,1,'lantern[hanging=true]'); keeper(F,0,1,f,prof,nm_,of)
    X=F.p(0,0,-1); txt(X[0]+.5+D4[f][0]*-.35,y+3.35,X[2]+.5+D4[f][1]*-.35,f,nm_,1.0,'#ffffff','center',bg=0x60000000)
def market():
    cx,cz,y=-24,22,Q0
    stand2(cx,y,cz+7,'north','red','white','farmer','Provisions','wheat*20>E*1;potato*26>E*1;carrot*22>E*1;E*1>bread*6;E*1>apple*6;E*2>cooked_beef*6;E*3>golden_carrot*3','composter[level=8]',('cake[bites=0]',FD+'cabbage_crate' if FD+'cabbage_crate' in B else 'pumpkin','lantern','melon',FD+'apple_pie[bites=0,facing=north]'))
    stand2(cx-8,y,cz,'east','blue','white','toolsmith','Tools','coal*15>E*1;iron_ingot*4>E*1;oak_log*16>E*1;E*1>stone_pickaxe*1;E*3>iron_pickaxe*1;E*3>iron_axe*1;E*4>shield*1;E*1>torch*16','smithing_table',('anvil[facing=north]' if False else 'iron_block',None,'lantern',None,'coal_block'))
    stand2(cx,y,cz-7,'south','green','white','shepherd','Beds and Cloth','white_wool*18>E*1;string*20>E*1;E*2>white_bed*1;E*2>red_bed*1;E*1>white_wool*3;E*3>white_banner*1','loom[facing={f}]',('red_wool','light_blue_wool','lantern','yellow_wool','lime_wool'))
    # the market of Farming for Blockheads in the middle of the square, with a little roof
    x,z=cx+7,cz+1
    for a in(-2,2):
        for b in(-2,2):
            for v in(1,2,3): put1(x+a,y+v,z+b,'spruce_fence' if v>1 else 'stripped_spruce_log[axis=y]')
    for r_,v in((3,4),(2,5),(1,6),(0,7)):
        for a in range(-r_,r_+1):
            for b in range(-r_,r_+1):
                if max(abs(a),abs(b))==r_ or r_<1: put1(x+a,y+v,z+b,'purple_wool' if (a+b)%2 else 'white_wool')
    put1(x,y+1,z,'farmingforblockheads:market[facing=west,half=lower]'); put1(x,y+2,z,'farmingforblockheads:market[facing=west,half=upper]')
    for a,b in((1,-1),(1,0),(1,1)): put1(x+a,y+1,z+b,'hay_block[axis=y]' if b==0 else 'barrel[facing=up,open=false]')
    put1(x,y+3,z,'lantern[hanging=true]') if get(x,y+4,z) else None
    txt(x+.5-3.2,y+3.3,z+.5,'west','Seeds, Saplings and Animals',.9,'#ffffff','center',bg=0x60000000)
    # a well in the middle
    for a in(-1,0,1):
        for b in(-1,0,1): put1(cx+a,y,cz+b,'water[level=0]' if not(a or b) else 'stone_bricks'); put1(cx+a,y+1,cz+b,'stone_brick_wall' if a and b else 'air' if not(a or b) else 'stone_brick_slab[type=bottom]'); put1(cx+a,y+3,cz+b,'spruce_slab[type=bottom]'); 
    for a in(-1,1):
        for b in(-1,1): put1(cx+a,y+2,cz+b,'spruce_fence')
    put1(cx,y+4,cz,'spruce_slab[type=bottom]'); put1(cx,y+2,cz,'lantern[hanging=true]')
    for a in(35,145,215,325): q=math.radians(a); S.lampost(round(cx+math.cos(q)*9.4),y,round(cz+math.sin(q)*9.4))
    name_over(cx,y+11,cz,7,'Market','trade your first finds for tools, food and seeds')
# ---------------------------------------------------------------- the forecourt with the great tree, the west gate and the road
def greattree(x,y,z,h,r):
    """the great tree of the forecourt: snow, chains of light, a small star"""
    for i in range(h-1): put1(x,y+i,z,'spruce_wood[axis=y]')
    for a,b in D4.values(): put1(x+a,y,z+b,'spruce_wood[axis=y]'); put1(x+a,y+1,z+b,'spruce_wood[axis=y]')
    leaf=Mix(('spruce_leaves[persistent=true]',5),('mcwholidays:snowy_spruce_leaves[persistent=true]',2.4),seed=8); L=['magic_vibe_decorations:%s_crystal_lamp'%q for q in('rubellite','citrine','diamond','emerald','ametrine')]; T=h-4; y0=y+4
    for i in range(T+1):
        t=i/T; seg=(t*5)%1; R=r*(1-t)**.9*(1.12-.45*seg)+.35; g=G(x-R-2,y0+i,z-R-2,x+R+2,y0+i,z+R+2); d=np.hypot(g.x-x,g.z-z)+(rnd(g.x+0*g.z,y0+i,g.z+0*g.x,3)-.5)*1.0; put(g,(d<=R)&(d>max(R-2.6,-1))&(g.v==0),leaf)
        if R>1.6:
            for k in range(3):
                a=i*.5+k*2.094; px,pz=round(x+math.cos(a)*(R+.1)),round(z+math.sin(a)*(R+.1)); put1(px,y0+i,pz,L[(i+k)%5] if i%2 else 'glowstone')
    q=y0+T+2; put1(x,q-1,z,'glowstone'); put1(x,q,z,'magic_vibe_decorations:citrine_crystal_lamp')
    for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,0,1),(0,0,-1)): put1(x+a,q+b,z+c,'magic_vibe_decorations:citrine_crystal_lamp' if b else 'end_rod[facing=%s]'%NAME[(a,c)])
    put1(x,q+2,z,'end_rod[facing=up]')
def forecourt():
    greattree(-38,Q0+1,0,23,6.4)
    for a in range(0,360,45):
        q=math.radians(a+22.5); x,z=round(-38+math.cos(q)*8.6),round(math.sin(q)*8.6); S.lampost(x,Q0,z)
    for k,(x,z) in enumerate(((-39,-2),(-36,-2),(-40,1),(-37,2),(-36,1),(-39,2))): put1(x,Q0+1,z,HO+('big_red_present','big_blue_present','red_present','green_present','couple_red_presents','blue_present')[k]+'[facing=%s]'%('north','south','west','south','east','south')[k])
def westgate():
    y=Q0
    for zc in(-33,-24):
        for v in range(1,10):
            for a in(-1,0,1):
                for b in(-1,0,1): put1(-46+a,y+v,zc+b,pick(S.STONE,-46+a,y+v,zc+b) if (a or b) else 'cobblestone')
        for v in(4,7): put1(-44,y+v,zc,'pearlescent_froglight[axis=y]') if False else None
        cone(-46,zc,1.6,y+10,7,SLATE,over=1.2,tip=['end_rod[facing=up]'])
    for z in range(-31,-25):
        for x in(-47,-46,-45):
            for v in(5,6,7): put1(x,y+v,z,pick(S.STONE,x,y+v,z)) if (x,y+v,z) not in S.KEEP else None
            if v==7 and z%2: put1(x,y+8,z,'stone_brick_slab[type=bottom]')
        put1(-45,y+4,z,'iron_bars') if z not in(-29,-28) else None
    F=Fr(-45,y,-28,'east'); txt(-44+.05,y+6.0,-28+.5-.5,'east',['*THE WILD*','on foot, straight ahead'],.95,'#ffffff','center')
def road():
    """lamps and a trodden way along the strip outside, as far as the claim is easy to walk"""
    PAL=Mix(('gravel',3),('cobblestone',2),('stone_bricks',1.5),('andesite',1),noise=3,seed=91); soft,_,_=S.table(); n=0
    for x in range(-88,-59):
        zc=-27.5+1.2*math.sin(x*.21)
        for z in range(int(zc)-2,int(zc)+4):
            col=[y for y in range(90,112) if get(x,y,z) and not soft[get(x,y,z)]]
            if not col: continue
            y=max(col); n_=name(get(x,y,z))
            if 'quarry' in n_ or abs(z-zc-.5)>2.3 or (abs(z-zc-.5)>1.4 and rnd(x,1,z,92)<.5): continue
            put1(x,y,z,pick(PAL,x,y,z)); n+=1
            for v in(1,2):
                i=get(x,y+v,z)
                if i and name(i).split(':')[-1] in('snow','short_grass','fern','leaf_litter'): put1(x,y+v,z,'air')
        if x%9==0:
            z=int(zc)+(4 if x%2 else -3); col=[y for y in range(90,112) if get(x,y,z) and not soft[get(x,y,z)]]
            if col and all(get(x,max(col)+v,z)==0 or 'snow' in name(get(x,max(col)+v,z)) for v in range(1,5)): S.lampost(x,max(col),z)
    print('road cells',n)
# ---------------------------------------------------------------- the guide book
PAGES=['WELCOME TO DREAMCRAFT\n\nThis is the spawn of the community server. Monsters and other players cannot hurt you here.\n\nThe next pages help you to get going.',
 '1  YOUR START\n\nPress J for the quest book.\n\nIt leads you through the whole pack, step by step, and gives you rewards on the way.\n\nThis guide lies on the three lecterns in the hall: take one with you, a new one grows back.',
 '2  INTO THE WILD\n\nThe land right around spawn is taken. Walk through the Wandering Gate in the north of the square: it carries you to a free place, up to 10,000 blocks away.\n\n/rtp does the same.\n/rtpback returns you there.',
 '3  YOUR HOME\n\n/home set base\nremembers the place where you stand (3 homes).\n\n/home base\nbrings you back.\n\n/home list\n/home delete base',
 '4  YOUR LAND\n\nPress M for the map. Hold the right mouse button and drag over the chunks around you. Right-click them: Claim Selected.\n\nNow nobody else can build or open chests there. You have 500 chunks.',
 "5  FRIENDS\n\nPress ' (apostrophe), then My Party, Create and Invite Players. Your party may build on your land.\n\n/quests team create NAME\nshares quests.\n\n/tpa NAME\nasks for a visit.",
 '6  GOOD TO KNOW\n\n/spawn  back to spawn\n/back  to your last place\nM  map\nB  new waypoint\nY  list of waypoints\nR  recipe of an item\nU  what it is good for\nKey left of 1: vein miner (hold it while you mine)',
 '7  AROUND THE SQUARE\n\n1  Welcome Hall\n2  Workshop\n3  Inn\n4  Claim Garden\n5  Wandering Gate\n6  Camp Fire\n7  Market\n\nHave a good journey!']
def bookitem(): return '{id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:"First Light",author:"Dreamcraft",pages:[%s]}}}'%','.join('{raw:"%s"}'%esc(p).replace('\n','\\n') for p in PAGES)
BOOK='{Book:%s,Page:0}'%bookitem()
def signpost(x,y,z):
    """names of all stations beside the place where people arrive"""
    put1(x,y+1,z,'chiseled_stone_bricks'); [put1(x,y+v,z,'dark_oak_fence') for v in(2,3,4)]; put1(x,y+5,z,'additionallanterns:amethyst_lantern')
    txt(x+.5,y+6.2,z+.5,'south',['*1* Welcome Hall','*2* Workshop','*3* Inn','*4* Claim Garden','*5* Wandering Gate','*6* Camp Fire','*7* Market'],.8,'#ffffff','left',bill='center',bg=0x50000000)
def ways():
    W=S.way
    W([(-38,-8),(-41,-17),(-44,-26),(-48,-28.5)],2.0,Q0,seed=1); W([(-34,-7),(-29,-14)],1.8,Q0,seed=2); W([(-33,-24),(-41,-27)],1.6,Q0,seed=3); W([(-34,7),(-29,13)],1.8,Q0,seed=4); W([(-30,0),(-33,0)],3.2,Q0,seed=5)
def gardensteps():
    """from the terrace (109) down to the garden (107): four half steps"""
    for k in range(4):
        z=-13-k; h=P0-(k+1)*.5
        for x in range(18,22):
            for v in range(1,8): put1(x,G0+v,z,'air') if get(x,G0+v,z) else None
            y=int(math.floor(h)); full=h==y
            for yy in range(G0-2,y+(1 if full else 1)): put1(x,yy,z,pick(S.STONE,x,yy,z))
            if not full: put1(x,y+1,z,'polished_andesite_slab[type=bottom]')
            else: put1(x,y,z,'polished_andesite')
CONV={'crafting_table':'visualworkbench:minecraft/crafting_table','enchanting_table':'easymagic:minecraft/enchanting_table'}
def convert():
    """some mods swap these blocks for their own at the first click; put theirs at once"""
    c={**CONV,**{'anvil[facing=%s]'%f:'easyanvils:minecraft/anvil[facing=%s]'%f for f in NAME.values()}}; n=0
    for a,b in c.items():
        m=kit.V==sid(st(a) if '[' not in a else a); n+=int(m.sum()); kit.V[m]=sid(b)
    return n
def build(stage=9):
    grounds(); ways(); forecourt(); hall(); workshop(); inn(); garden(); gardensteps(); gate(); camp(); market(); westgate(); road(); signpost(9,P0,-7); signpost(-8,P0,8); print('work blocks swapped',convert())
    import d_home,d_village; print('HIT',getattr(d_home,'HIT',None)); print('MISS',getattr(d_village,'MISS',None))
