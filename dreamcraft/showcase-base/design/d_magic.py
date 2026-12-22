"""Wizard's isle: a crooked tower with a bent copper hat, crystal ring, rune circle and herb garden"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from house import *; from sculpt import crystal
CX,CZ,GY=-48,88,186
MV='magic_vibe_decorations:'
WALL=lambda y0,h:Grad(lambda x,y,z:np.clip((y-y0)/h,0,1),Mix(('mossy_cobblestone',3),('cobblestone',2),('mossy_stone_bricks',2),seed=1),Mix(('stone_bricks',4),('mossy_stone_bricks',1),('cracked_stone_bricks',1),('andesite',1),seed=2),Mix(('deepslate_bricks',4),('cracked_deepslate_bricks',1),('stone_bricks',1.3),('deepslate_tiles',1),seed=3),dither=.16)
CU=Mix(('waxed_oxidized_cut_copper',6),('waxed_weathered_cut_copper',1.4),('waxed_oxidized_copper',1),noise=3,seed=5)
def crooked(cx,cz,y0,H,rad,lean,pal,floor='dark_oak_planks',floors=()):
    """round tower whose axis bends; rad(t), lean(t)->(dx,dz)"""
    for v in range(H+1):
        t=v/H; r=rad(t); dx,dz=lean(t); f=circle(cx+dx,cz+dz,r); f.fill(f.m,y0+v,y0+v,'air'); e=f.edge()
        if v<H:
            r2=rad((v+1)/H); d2=lean((v+1)/H); n=np.hypot(f.X-cx-d2[0],f.Z-cz-d2[1])<=r2+.35; e=e|(f.m&~n)      # closes the skin where it narrows
            r0=rad(max(0,v-1)/H); d0=lean(max(0,v-1)/H); b=np.hypot(f.X-cx-d0[0],f.Z-cz-d0[1])<=r0+.35; e=e|(f.m&~b)
        f.fill(e,y0+v,y0+v,pal)
        if v in floors: f.fill(f.m&~e,y0+v,y0+v,floor)
def bent(cx,cz,y,r,h,lean,pal,brim=2.2,rim=None):
    """a witch's hat: wide brim, tip bent to the side"""
    for v in range(h+1):
        t=v/h; q=(r+brim)*(1-t)**1.9*(1 if t<.12 else 1)+(r*.62)*(1-t)*min(1,t*5)+.35*(1-t); 
        if v==0: q=r+brim
        s=t**1.9; dx,dz=lean[0]*s,lean[1]*s; f=circle(cx+dx,cz+dz,q); f.fill(f.m,y+v,y+v,pal)
        if v<h-3:
            t2=(v+1)/h; q2=(r+brim)*(1-t2)**1.9+(r*.62)*(1-t2)*min(1,t2*5)-1.2
            if q2>1: g=circle(cx+dx,cz+dz,q2); g.fill(g.m,y+v,y+v,'air')
    if rim: f=circle(cx,cz,r+brim); f.fill(f.edge(),y-1,y-1,rim); 
    return cx+lean[0],y+h,cz+lean[1]
def window(cx,cz,r,y,a,h=3,pal='purple_stained_glass_pane',frame='dark_oak_wood[axis=y]'):
    for v in range(-1,h+1):
        for o in(-1,0,1):
            x,z=round(cx+math.cos(a)*r-math.sin(a)*o),round(cz+math.sin(a)*r+math.cos(a)*o)
            if get(x,y+v,z)==0: continue
            put1(x,y+v,z,pal if o==0 and 0<=v<h else 'pearlescent_froglight[axis=y]' if o==0 and v==h else frame if (abs(o)==1 and v in(0,1,2)) or v in(-1,h) else get(x,y+v,z))
def ringcrystals(cx,cy,cz,R,n=10,seed=0,pal=('amethyst_block','light_blue_stained_glass','magenta_stained_glass')):
    """crystals that float in a ring around the tower"""
    Rn=random.Random(seed)
    for k in range(n):
        a=k*2*math.pi/n+Rn.uniform(-.12,.12); x,z=cx+math.cos(a)*R,cz+math.sin(a)*R; y=cy+math.sin(a*2)*3+Rn.uniform(-1,1); h=Rn.choice((4,5,7)); r=h*.24
        g=G(x-3,y-h,z-3,x+3,y+h,z+3); d=np.abs(g.x-x)+np.abs(g.z-z)*1.; m=d/(r*1.5)+np.abs(g.y-y)/h<=1; put(g,m,pal[k%len(pal)]); put1(round(x),round(y),round(z),'sea_lantern' if k%2 else 'pearlescent_froglight[axis=y]')
def island():
    I=Isle(CX,CZ,33,GY,40,31,ex=1.1,ez=.95,wob=.4,amp=5,rim=5); I.flat(CX,CZ-3,13,GY+1,7); I.flat(CX-20,CZ+10,8,GY,5); I.flat(CX+19,CZ+13,8,GY-1,5)
    PUR=Mix(('grass_block',5),('moss_block',2),('mycelium',1.8),('podzol',1.2),noise=8,seed=6); under=rock(31,GY,42,[Mix(('stone',4),('andesite',2),('tuff',1.5),noise=7,seed=1),Mix(('deepslate',3),('tuff',2),('stone',1.5),noise=8,seed=2),Mix(('deepslate',4),('smooth_basalt',2),('amethyst_block',.7),noise=6,seed=3),Mix(('amethyst_block',4),('calcite',1),('smooth_basalt',2),noise=5,seed=4)])
    I.paint(top=PUR,under=under); I.rocks(8,3,top=PUR); return I
def build(load=True):
    I=island(); y=GY+1; R=random.Random(9); H=46; lean=lambda t:(math.sin(t*3.2)*2.6,-math.sin(t*2.2)*1.6)
    rad=lambda t:5.6+2.6*max(0,1-t*7)-.9*math.sin(min(1,t/.62)*math.pi)*.9+(3.0*smooth(.60,.74,t))*1.
    fl=(1,9,17,25,33,40); crooked(CX,CZ-3,y-1,H,rad,lean,WALL(y,H),floors=fl)
    top=lean(1.); tx,tz=CX+top[0],CZ-3+top[1]; r1=rad(1.)
    # beams under the wide top floor, balcony
    for k in range(16):
        a=k*math.pi/8; t=.62
        for j in range(5): l=lean(.60+j*.03); rr=rad(.60)+j*.75; put1(round(CX+l[0]+math.cos(a)*rr),y-1+int(H*.60)+j,round(CZ-3+l[1]+math.sin(a)*rr),'stripped_warped_hyphae[axis=y]')
    tip=bent(tx,tz,y+H,r1,25,(5.5,-3.5),CU,brim=2.6,rim='warped_planks'); put1(round(tip[0]),round(tip[1])+1,round(tip[2]),'amethyst_block'); put1(round(tip[0]),round(tip[1])+2,round(tip[2]),'end_rod[facing=up]')
    # windows spiral up the tower
    for k in range(18):
        t=.10+k*.045; l=lean(t); window(CX+l[0],CZ-3+l[1],rad(t),y+int(t*H),.9+k*1.25,h=3 if k<13 else 4,pal='purple_stained_glass_pane' if k%2 else 'light_blue_stained_glass_pane')
    # floors: library, potions, runes, enchanting
    def ring(t,items,rr=1.,n=16,dy=1,a0=0.):
        l=lean(t/H)
        for k in range(n):
            a=a0+k*2*math.pi/n; px,pz=round(CX+l[0]+math.cos(a)*(rad(t/H)-rr)),round(CZ-3+l[1]+math.sin(a)*(rad(t/H)-rr)); q=items[k%len(items)]
            if q and get(px,y-1+t+dy,pz)==0: put1(px,y-1+t+dy,pz,q)
    ring(9,['bookshelf','bookshelf',MV+'large_book_pile','bookshelf',None]); ring(9,['bookshelf','bookshelf',None,'bookshelf',None],dy=2); ring(17,['brewing_stand','cauldron',None,'barrel[facing=up]',MV+'small_book_pile',None]); ring(25,[MV+'nature_rune',None,MV+'air_rune',None,MV+'fire_rune',None,MV+'water_rune',None,MV+'galaxy_rune',None])
    l=lean(33/H); ex,ez=round(CX+l[0]),round(CZ-3+l[1]); put1(ex,y+33,ez,'enchanting_table'); ring(33,['bookshelf','bookshelf',None,'bookshelf'],n=22,rr=1.1); ring(33,['bookshelf',None,'bookshelf'],n=22,rr=1.1,dy=2); put1(ex+3,y+33,ez,'enchantinginfuser:advanced_enchanting_infuser') if get(ex+3,y+33,ez)==0 else None
    l=lean(40/H); ox,oz=round(CX+l[0]),round(CZ-3+l[1]); put1(ox,y+40,oz,'lectern[facing=south]'); ring(40,['lost_relics:jungle_altar',None,'jewelry:jewelers_kit',None,'smithing_table',None,'archers:archers_workbench',None,'cartography_table',None],n=14,rr=1.3)
    # winding stair along the wall from floor to floor; whatever stands in its way makes room
    wall={sid(q) for q in ('mossy_cobblestone','cobblestone','mossy_stone_bricks','stone_bricks','cracked_stone_bricks','andesite','deepslate_bricks','cracked_deepslate_bricks','deepslate_tiles','dark_oak_wood[axis=y]','purple_stained_glass_pane','light_blue_stained_glass_pane','pearlescent_froglight[axis=y]')}
    band=[min(rad(v/H) for v in range(fl[i],fl[i+1]+1))-1.2 for i in range(len(fl)-1)]      # one radius per storey
    helix(CX,CZ-3,lambda h:band[max(0,sum(h-y>v for v in fl[:-1])-1)],y+1,y+fl[-1],('dark_oak_planks','dark_oak_stairs','dark_oak_slab'),(fl[-1]-1)/9.24,a0=0,width=2.2,axis=lambda h:lean((h-y)/H),keep=lambda a,v,b:get(a,v,b) in wall)
    for t in fl[1:]:
        l=lean((t-1)/H); 
        for k in range(3): a=k*2.1; px,pz=round(CX+l[0]+math.cos(a)*2),round(CZ-3+l[1]+math.sin(a)*2); put1(px,y-2+t,pz,'soul_lantern[hanging=true]') if get(px,y-2+t,pz)==0 else None
    # door with steps
    F=Fr(CX,y,CZ-3+8,'south'); F.fill(-1,1,-1,1,4,3,'air'); 
    for u in(-2,2): F.fill(u,1,0,u,4,0,'stripped_warped_hyphae[axis=y]')
    F.fill(-2,5,0,2,5,0,'stripped_warped_hyphae[axis={a}]'); F.fill(-1,0,-1,1,0,3,'dark_oak_planks'); F.fill(-1,0,-2,1,0,-2,'dark_oak_stairs[facing={b}]'); F.set(-2,4,-1,'soul_lantern[hanging=true]') if 0 else None; F.set(0,4,-1,'soul_lantern[hanging=true]') if F.get(0,5,-1) else F.set(0,4,0,'soul_lantern[hanging=true]')
    # little side tower with its own hat
    sx,sz=CX-9,CZ-8; crooked(sx,sz,y+14,16,lambda t:.6+2.8*smooth(0,.38,t),lambda t:(0,0),WALL(y-6,34),floors=(7,)); bent(sx,sz,y+30,3.4,14,(-3,2),CU,brim=1.6,rim='warped_planks'); [window(sx,sz,3.4,y+24,a,3,'magenta_stained_glass_pane') for a in(2.2,3.6,5.0)]
    fill(sx+3,y+22,sz+2,sx+5,y+24,sz+3,'air')
    ringcrystals(tx,y+H-3,tz,18,12,seed=4)
    # rune circle with waystone
    wx,wz=CX-21,CZ+10; wy=I.h(wx,wz); f=circle(wx,wz,6); f.fill(f.m,wy,wy,Mix(('deepslate_tiles',4),('polished_deepslate',2),('amethyst_block',.6),seed=4)); f.fill(f.edge(),wy,wy,'chiseled_deepslate'); f.fill(f.m,wy+1,wy+6,'air')
    for k in range(8):
        a=k*math.pi/4; px,pz=round(wx+math.cos(a)*6),round(wz+math.sin(a)*6); h=(4,3)[k%2]
        for v in range(1,h+1): put1(px,wy+v,pz,'deepslate_bricks' if v<h else 'chiseled_deepslate')
        put1(px,wy+h+1,pz,MV+('ender_amethyst_crystal' if k%2 else 'aquamarine_crystal'))
    # crystals, giant mushrooms, trees
    for (dx,dz,h,r,p,l) in((22,-12,13,2.4,'amethyst_block',(.22,-.15)),(25,-9,8,1.6,'light_blue_stained_glass',(.3,.1)),(19,-16,7,1.5,'magenta_stained_glass',(-.1,-.3)),(-22,-13,10,2.,'amethyst_block',(-.25,-.2)),(-26,-10,6,1.4,'purple_stained_glass',(-.3,.1))):
        if I.on(CX+dx,CZ+dz): crystal(CX+dx,I.h(CX+dx,CZ+dz)-1,CZ+dz,h,r,p,lean=l,seed=h)
    for (dx,dz,h,c,cap) in((14,14,11,4.6,'red_mushroom_block'),(22,17,7,3.2,'red_mushroom_block'),(-9,21,8,3.6,'brown_mushroom_block'),(27,6,6,2.6,'brown_mushroom_block')):
        x,z=CX+dx,CZ+dz
        if not I.on(x,z): continue
        yy=I.h(x,z); tube(bez([(x,yy,z),(x+.6,yy+h*.5,z),(x+1,yy+h,z+.6)],h*2),lambda t:1.0-.3*t,'mushroom_stem'); g=G(x-c-2,yy+h-2,z-c-2,x+c+4,yy+h+c,z+c+4); q=np.hypot(g.x-x-1,g.z-z-.6)/c; k=(g.y-yy-h+1)/(c*.75); m=(q**2+np.maximum(k,0)**2<=1)&(k>=-.45); inn=((q*1.35)**2+np.maximum(k*1.45,0)**2<=1); put(g,m&~inn,Mix((cap,1),seed=1)); sp=noise3(g.x+0.*g.y+0.*g.z,g.y+0.*g.x,g.z+0.*g.x,2.2,h)>.72; put(g,m&~inn&sp,'mushroom_stem') if 'red' in cap else None
        put1(x+1,yy+h-1,z,'shroomlight')
    for (dx,dz,s) in((-14,-19,1),(9,-23,2),(-31,2,3)):
        if I.on(CX+dx,CZ+dz): tree(CX+dx,I.h(CX+dx,CZ+dz),CZ+dz,h=9,crown=3.6,wood='warped_hyphae[axis=y]',leaf=Mix(('promenade:sakura_leaves[persistent=true]' if 0 else 'cherry_leaves[persistent=true]',1),('azalea_leaves[persistent=true]',.0001),seed=1),seed=s,trunk=.8,branches=4)
    path(I,[(CX,CZ+8),(CX+1,CZ+16),(CX+6,CZ+24),(CX+16,CZ+27)],1.4,pal=Mix(('deepslate_tiles',3),('cobbled_deepslate',2),('gravel',2),('amethyst_block',.3),noise=3,seed=5),n=20); path(I,[(CX-1,CZ+11),(CX-9,CZ+13),(wx+6,wz)],1.3,pal=Mix(('deepslate_tiles',3),('cobbled_deepslate',2),('gravel',2),noise=3,seed=6),n=16)
    # herb garden: beds with pack flowers
    for k,(dx,dz) in enumerate(((10,2),(10,7),(14,2),(14,7))):
        x0,z0=CX+dx,CZ+dz; yy=I.h(x0+1,z0+1)
        for x in range(x0,x0+3):
            for z in range(z0,z0+4): 
                put1(x,yy,z,'farmland[moisture=7]'); put1(x,yy+1,z,['additionaladditions:cottonshiver_crop[age=2]','additionaladditions:frostleaf_crop[age=2]','torchflower_crop[age=1]','additionaladditions:snapdragon_crop[age=2]'][k]); [put1(x,yy+v,z,'air') for v in(2,3)]
    for dx,dz in((13,6),(9,4)): yy=I.h(CX+dx,CZ+dz); put1(CX+dx,yy,CZ+dz,'water[level=0]'); put1(CX+dx,yy+1,CZ+dz,'lily_pad')     # water for the herb beds
    SC=[('short_grass',5),('fern',3),('allium',2),('blue_orchid',1.5),('red_mushroom',1),('brown_mushroom',1),('large_fern[half=lower]',1,'large_fern[half=upper]'),('azure_bluet',1),('lilac[half=lower]',1,'lilac[half=upper]')]
    scatter(I,SC,.42,seed=3,ok=('grass_block','moss_block','mycelium','podzol')); return I
if __name__=='__main__':
    t=time.time(); build(); bx=(-110,120,30,15,290,150); connect(bx); print(round(time.time()-t,1),kit.UNKNOWN)
    shot('../pics/m_a.png',cam=(CX+46,226,CZ+58),look=(CX-1,213,CZ-2),box=bx,size=(1000,1200),fov=78)
    shot('../pics/m_b.png',cam=(CX-34,199,CZ+34),look=(CX-6,199,CZ-2),box=bx,size=(1200,900),fov=80)
    print(round(time.time()-t,1))
