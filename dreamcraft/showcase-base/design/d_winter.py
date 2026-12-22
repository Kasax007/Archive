"""North island: Winterfair, the builders' village"""
import math, random, time, sys
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from house import *
CX,CZ,GY=75,-185,176
SNOWT=Mix(('snow_block',7),('mcwholidays:snowy_grass_block',2),('powder_snow',0.0001),noise=6,seed=31)
WROCK=lambda s,y,d:rock(s,y,d,[Mix(('stone',4),('andesite',2),('packed_ice',1.2),noise=7,seed=s),Mix(('stone',4),('packed_ice',2),('blue_ice',.6),noise=8,seed=s+1),Mix(('blue_ice',2),('packed_ice',2.5),('tuff',2),noise=8,seed=s+2),Mix(('blue_ice',3),('deepslate',2),noise=8,seed=s+3)])
def slates(x,z): return None
def island():
    I=Isle(CX,CZ,48,GY,44,12,amp=4,wob=.28); I.flat(CX,CZ,22,GY,14); I.pond(CX+27,CZ+16,9,GY-1,2,seed=2,ex=1.2); I.add(70,-137,9,.4); return I
def bigtree(x,y,z,h=34,r=11):
    """the Christmas tree"""
    for i in range(h-2): ball(x,y+i,z,1.0 if i<h*.6 else .6,'spruce_wood') if i<h*.7 else put1(x,y+i,z,'spruce_wood')
    leaf=Mix(('spruce_leaves[persistent=true]',5),('mcwholidays:snowy_spruce_leaves[persistent=true]' if 'persistent' in B['mcwholidays:snowy_spruce_leaves']['p'] else 'mcwholidays:snowy_spruce_leaves',2),seed=8)
    lamps=['magic_vibe_decorations:rubellite_crystal_lamp','magic_vibe_decorations:citrine_crystal_lamp','magic_vibe_decorations:diamond_crystal_lamp','magic_vibe_decorations:emerald_crystal_lamp','magic_vibe_decorations:ametrine_crystal_lamp']
    y0=y+4; T=h-4; tiers=7
    for i in range(T+1):
        t=i/T; seg=(t*tiers)%1; R=r*(1-t)**.92*(1.12-.42*seg)+.4; g=G(x-R-2,y0+i,z-R-2,x+R+2,y0+i,z+R+2); d=np.hypot(g.x-x,g.z-z)+(rnd(g.x+0*g.z,y0+i,g.z+0*g.x,3)-.5)*1.1; put(g,(d<=R)&(d>max(R-2.6,-1))&(g.v==0),leaf)
        if R>2:   # chains of light winding down
            for k in range(3):
                a=i*.42+k*2.094; px,pz=round(x+math.cos(a)*(R+.1)),round(z+math.sin(a)*(R+.1)); put1(px,y0+i,pz,lamps[(i+k)%5] if i%2 else 'glowstone')
    star(x,y0+T+4,z,5,'magic_vibe_decorations:citrine_crystal_lamp',core='glowstone')
def stall(x,y,z,f,a,b,goods,seed=0):
    """market stall with a striped canopy"""
    F=Fr(x,y,z,f)
    for u in(-2,2):
        for w in(0,3):
            for v in(1,2,3): F.set(u,v,w,'spruce_fence')
    for u in range(-2,3): F.set(u,1,0,'barrel[facing=up]' if u%2 else 'spruce_slab[type=top]'); 
    for w in range(-1,5):
        for u in range(-3,4):
            v=5-abs(w-1.5)//1.01; F.set(u,int(v),w,st(('red' if (u%2==0) else 'white')+'_wool') if a is None else (a if u%2==0 else b))
    for k,g_ in enumerate(goods): F.set(-2+k,2,0,g_) if k<5 else None
    F.set(0,3,1,'lantern[hanging=true]'); F.set(-1,1,3,'chest[facing={f}]'); F.set(1,1,3,'mcwholidays:big_red_present' if seed%2 else 'mcwholidays:big_blue_present')
def build():
    I=island(); I.paint(top=SNOWT,sub=Mix(('snow_block',2),('dirt',4),('packed_ice',.6),noise=5,seed=5),under=WROCK(12,GY,44),bed='packed_ice'); R=random.Random(5)
    g=I; w=I.wet; 
    for a,b in zip(*np.nonzero(I.wet)): put1(int(I.x[b]),I.water[a,b],int(I.z[a]),'ice' if rnd(int(I.x[b]),0,int(I.z[a]),3)<.75 else 'packed_ice')
    PAL=Mix(('mcwpaths:cobblestone_square_paving' if 'mcwpaths:cobblestone_square_paving' in B else 'cobblestone',0.001),('stone_bricks',3),('cobblestone',2),('polished_andesite',2),('snow_block',1.6),noise=3,seed=8)
    plaza(I,CX,CZ,14,('stone_bricks','polished_andesite','red_nether_bricks'))
    ring=[(CX+math.cos(a)*18,CZ+math.sin(a)*18) for a in np.linspace(0,2*math.pi,17)]
    path(I,ring,1.8,PAL,None,n=6); path(I,[(CX-2,CZ+14),(CX-6,CZ+30),(70,-137)],2.4,PAL,Mix(('stone_brick_slab',1),('snow_block',3),seed=1),lamps=None)
    bigtree(CX,GY,CZ)
    slate=fam('dawnoftimebuilder:roofing_slates'); snowr=fam('stoneworks:calcite_shingles'); 
    WS=[style(roof=slate),style(roof=fam('dawnoftimebuilder:gray_roof_tiles'),post='stripped_spruce_log[axis=y]',beam='stripped_spruce_log[axis={a}]',beamw='stripped_spruce_log[axis={n}]',trim=fam('spruce_planks'),wall=Mix(('dawnoftimebuilder:yellow_wattle_and_daub',4),('dawnoftimebuilder:wattle_and_daub',1),seed=4)),
        style(roof=fam('betternether:willow_roof') if 'betternether:willow_roof' in B else slate,wall=Mix(('bricks',4),('dawnoftimebuilder:flat_roof_tiles',.0001),seed=2),ground=Mix(('stone_bricks',3),('cobblestone',1),seed=3)),style(roof=slate,wall='dawnoftimebuilder:lime_wattle_and_daub'),style(roof=fam('betternether:nether_reed_roof'),wall=Mix(('dawnoftimebuilder:white_wattle_and_daub',4),('calcite',1),seed=4))]
    H=[]; n=7
    for k in range(n):
        a=math.pi*.5+ (k+1)*2*math.pi/(n+1); x,z=CX+math.cos(a)*27,CZ+math.sin(a)*27; f=max(D4,key=lambda d:-(D4[d][0]*math.cos(a)+D4[d][1]*math.sin(a))); y=I.h(x,z); w_,d_=[(11,9),(9,11),(13,9),(9,9),(11,11),(11,9),(9,11)][k]
        I2=house(round(x),max(y,GY),round(z),f,w_,d_,2+(k%3==2),WS[k%5],seed=k,role='home',dormers=2 if w_>=11 and w_>=d_ else 0,porch=k%2==0,balcony=k%2==1); H.append(I2)
    goods=[['cake','potted_red_tulip','mcwholidays:red_present','mcwholidays:couple_green_presents','mcwholidays:snowman_with_santa_hat'],['mcwholidays:blue_present','lantern','mcwholidays:yellow_present','candle[candles=3,lit=true]','cake'],['mcwholidays:couple_red_presents','magic_vibe_decorations:crystal_ball','mcwholidays:green_present','magic_vibe_decorations:rubellite_star_ball','potted_poppy']]
    for k,(a,c1,c2) in enumerate(((.2,'red_wool','white_wool'),(1.0,'green_wool','white_wool'),(2.5,'blue_wool','white_wool'),(3.3,'red_wool','yellow_wool'),(4.1,'purple_wool','white_wool'),(5.5,'lime_wool','white_wool'))):
        x,z=CX+math.cos(a)*11.4,CZ+math.sin(a)*11.4; f=max(D4,key=lambda d:-(D4[d][0]*math.cos(a)+D4[d][1]*math.sin(a))); stall(round(x),GY,round(z),f,c1,c2,goods[k%3],k)
    # trees around the rim
    sp=[]
    for _ in range(700):
        a=R.uniform(0,6.28); d=50*math.sqrt(R.random()); x,z=CX+math.cos(a)*d,CZ+math.sin(a)*d
        if not I.on(x,z) or d<33 and True: continue
        i,j=I.i(x,z)
        if I.f[i,j]<.05 or I.wet[max(0,i-3):i+4,max(0,j-3):j+4].any() or I.path[max(0,i-3):i+4,max(0,j-3):j+4].any() or any(math.hypot(x-p,z-q)<6 for p,q in sp): continue
        y=I.h(x,z)
        if any(get(x+dx,y+2,z+dz) or get(x+dx,y+7,z+dz) for dx in(-3,0,3) for dz in(-3,0,3)): continue
        sp.append((x,z)); spruce(round(x),y+1,round(z),R.randint(11,20),R.uniform(3,4.6),seed=len(sp),leaf='spruce_leaves[persistent=true]')
        if len(sp)>26: break
    snowtop(CX-60,GY-6,CZ-60,CX+60,GY+60,CZ+60,.8,layers=(1,1,2,3))
    for k in range(9):   # snowmen and presents
        a=R.uniform(0,6.28); d=R.uniform(15,23); x,z=round(CX+math.cos(a)*d),round(CZ+math.sin(a)*d); y=I.h(x,z)
        if 'snow' in name(get(x,y+1,z)) or get(x,y+1,z)==0:
            if get(x,y+2,z)==0 and k%2==0: put1(x,y+1,z,'mcwholidays:snowman_bottom'); put1(x,y+2,z,R.choice(['mcwholidays:snowman_with_santa_hat','mcwholidays:snowman_with_top_hat','mcwholidays:snowman']))
            else: put1(x,y+1,z,R.choice(['mcwholidays:big_red_present','mcwholidays:big_green_present','mcwholidays:big_yellow_present']))
    I.rocks(6,pal=WROCK(12,GY,44),top='snow_block'); return I
if __name__=='__main__':
    t=time.time(); build(); connect((CX-70,120,CZ-63,CX+70,260,CZ+70)); print(round(time.time()-t,1),kit.UNKNOWN)
    bx=(CX-70,110,-248,CX+70,250,CZ+75)
    shot('../pics/w_a.png',cam=(CX+48,232,CZ+72),look=(CX,186,CZ),box=bx,size=(1300,1000),fov=70)
    shot('../pics/w_b.png',cam=(CX+2,181,CZ+21),look=(CX-12,186,CZ-10),box=bx,size=(1300,800),fov=85)
    print(round(time.time()-t,1))
