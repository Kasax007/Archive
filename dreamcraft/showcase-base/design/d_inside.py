"""Inside the citadel: great hall, throne, crossing with orrery, library, dining hall and kitchen, towers, star chamber"""
import math, random, time
import numpy as np
import kit
from kit import *; from land import *; from arch import *; from props import *; from rooms import *
from d_citadel import CX,CZ,GY,PL,W,WG,Q,QP,QT,GD,LIL,GL,REED,window,rtower,cornice
F0=PL+1            # first free level of the main floor
TW=dict(NW=(CX-24,CZ-24),NE=(CX+24,CZ-24),SW=(CX-24,CZ+24),SE=(CX+24,CZ+24)); EL='purple'
LAMP='additionallanterns:amethyst_lantern[hanging=true]'; GCH='additionallanterns:gold_chain[axis=y]'
def lattice(x,y,z):
    """white tiles, lilac lines, gold crossings"""
    a=((x-CX)%4==0); b=((z-CZ)%4==0); return np.where(a&b,sid('magic_vibe_decorations:citrine_crystal_lamp'),np.where(a|b,sid('chisel:mosaic/purpur'),sid('chisel:road/quartz'))).astype(np.uint16)
def nave_foot(): return Foot(CX-36,CZ-46,CX+36,CZ+32,lambda X,Z:((np.abs(X-CX)<=9)&(Z>=CZ-34)&(Z<=CZ+30))|((np.abs(Z-CZ)<=9)&(np.abs(X-CX)<=34))|((np.hypot(X-CX,Z-(CZ-34))<=9.4)&(Z<CZ-33)))
def pattern(patterns): return '{patterns:[%s]}'%','.join(f'{{pattern:"minecraft:{p}",color:"{c}"}}' for p,c in patterns)
MOON=pattern([('gradient_up','magenta'),('circle','yellow'),('border','yellow')])
def banner(x,y,z,f,c='purple',be=MOON): put1(x,y,z,f'{c}_wall_banner[facing={f}]',be) if air(x,y,z) else None
def floors():
    f=nave_foot(); w=f.edge(n=2,diag=True); inn=f.m&~w; f.fill(inn,PL,PL,lattice); e=f.edge(inn); f.fill(e,PL,PL,'chisel:mosaic/deepslate'); e2=f.edge(inn&~e); f.fill(e2,PL,PL,Q); f.fill(inn,PL-1,PL-1,'stone')
    o1=f.edge(n=1,diag=True); lay=w&~o1; g=G(f.x[0],F0,f.z[0],f.x[-1],PL+34,f.z[-1]); IN=Mix(('quartz_bricks',5),('chisel:small_bricks/quartz',3),('dawnoftimebuilder:marble',2),noise=5,seed=31,jit=.5)
    wall=np.array([s.split('[')[0] in('minecraft:quartz_bricks','chisel:small_bricks/quartz','dawnoftimebuilder:marble','minecraft:calcite','chisel:cracked_bricks/quartz','minecraft:diorite','minecraft:polished_diorite','minecraft:smooth_quartz') for s in kit.S])
    m=np.broadcast_to(lay[None],g.v.shape)&wall[g.v]; put(g,m,IN); put(g,m&(g.y<=F0+2),'chisel:encased_bricks/quartz'); put(g,m&(g.y==F0),'chisel:mosaic/purpur'); put(g,m&(g.y==F0+3),'purpur_block'); put(g,m&(g.y==PL+14),GD)
    # oculus and star in the crossing
    g=G(CX-9,PL,CZ-9,CX+9,PL,CZ+9); d=np.hypot(g.x-CX,g.z-CZ); a=np.arctan2(g.z-CZ,g.x-CX); st8=np.abs(((a/(2*math.pi)*8)%1)-.5)*2; ray=4.4+4.6*st8**1.6*(.72+.28*(np.abs(((a/(2*math.pi)*4)%1)-.5)*2>.5))
    put(g,d<=8.6,'chisel:mosaic/quartz'); put(g,(d<=8.9)&(d>7.9),'chisel:mosaic/purpur'); put(g,d<=ray,lambda x,y,z:np.where(np.arctan2(z-CZ,x-CX)*8/math.pi%2<1,sid(GD),sid('purpur_block')).astype(np.uint16)); put(g,d<=4.6,GD); put(g,d<=3.6,'connectedglass:borderless_glass')
    # carpets
    for z in list(range(CZ+10,CZ+29))+list(range(CZ-25,CZ-9)):
        for x in range(CX-2,CX+3): soft(x,F0,z,'purple_carpet' if abs(x-CX)<2 else 'yellow_carpet')
    for x in list(range(CX-20,CX-9))+list(range(CX+10,CX+18)):
        for z in range(CZ-1,CZ+2): soft(x,F0,z,'purple_carpet' if z==CZ else 'yellow_carpet')
def pilaster(x,z,f,y0=None,y1=PL+15):
    y0=y0 or F0
    put1(x,y0,z,Q)
    for y in range(y0+1,y1): put1(x,y,z,QP if (y-y0)%8 else GD)
    put1(x,y1,z,GD); ox,oz=D4[f]; put1(x+ox,y1,z+oz,F('smooth_quartz_stairs',OPP[f],half='top')); 
def vaults():
    """pilasters and pointed ribs in all four arms, chandeliers in between"""
    for z in(CZ-33,CZ-26,CZ-19,CZ-12,CZ+12,CZ+19,CZ+26):
        pilaster(CX-7,z,'east'); pilaster(CX+7,z,'west'); rib((CX-7,z),(CX+7,z),PL+16,14,Q,1.6,cap=GD)
    for x in(CX-33+2,CX-26,CX-19,CX-12,CX+12,CX+19,CX+26,CX+31):
        pilaster(x,CZ-7,'south'); pilaster(x,CZ+7,'north'); rib((x,CZ-7),(x,CZ+7),PL+16,14,Q,1.6,cap=GD)
    for z in(CZ+15,CZ+23,CZ-22,CZ-30): chandelier(CX,PL+13,z,3,PL+30)
    for x in(CX-29,CX-22,CX-15,CX+15,CX+22): chandelier(x,PL+13,CZ,3 if abs(x-CX)<29 else 2,PL+30)
    for z in(CZ-26,CZ-19,CZ-12,CZ+12,CZ+19,CZ+26):
        for s in(-1,1): soft(CX+6*s,F0+6,z,F('mcwlights:golden_wall_candle_holder','east' if s<0 else 'west'))
    for x in(CX-26,CX-19,CX-12,CX+12,CX+19,CX+26):
        for s in(-1,1): soft(x,F0+6,CZ+6*s,F('mcwlights:golden_wall_candle_holder','south' if s<0 else 'north'))
    # great arches of the crossing
    for s in(-1,1):
        rib((CX-8,CZ+9*s),(CX+8,CZ+9*s),PL+9,11,GD,1.7); rib((CX-8,CZ+8*s),(CX+8,CZ+8*s),PL+9,11,Q,1.7); rib((CX+9*s,CZ-8),(CX+9*s,CZ+8),PL+9,11,GD,1.7); rib((CX+8*s,CZ-8),(CX+8*s,CZ+8),PL+9,11,Q,1.7)
        for t in(-1,1):
            for a,b in((8,8),(7,8),(8,7)):
                for y in range(F0,PL+21): put1(CX+a*s,y,CZ+b*t,(QP if (y-F0)%8 else GD) if y>F0 else Q)
def hall():
    """south nave: guard of honour, banners, benches"""
    SETS=['betterend:aeternium','techreborn:quantum','betternether:flaming_ruby','mythicupgrades:sapphire','minecraft:netherite','raft:titanium']; ARM=['betterend:aeternium_sword','techreborn:nanosaber','rogues:ruby_glaive','mythicupgrades:sapphire_sword','minecraft:netherite_sword','minecraft:trident']; k=0
    for z in(CZ+12,CZ+19,CZ+26):
        for s in(-1,1):
            x=CX+s*6; f='east' if s<0 else 'west'; put1(x,F0,z,'chisel:mosaic/purpur'); stand(x,F0+1,z,f,SETS[k],ARM[k]); k+=1
    for z in(CZ+15,CZ+16,CZ+22,CZ+23):
        for s in(-1,1): put1(CX+s*7,F0,z,F('cobblefurnies:purple_sofa','east' if s<0 else 'west',type='single'))
    for z in(CZ+13,CZ+17,CZ+20,CZ+24):
        for s in(-1,1): soft(CX+s*7,F0,z,'dawnoftimebuilder:marble_big_flower_pot'); 
    for z in(CZ+12,CZ+19,CZ+26,CZ-12,CZ-19,CZ-26):
        for s in(-1,1): banner(CX+s*6,PL+10,z,'east' if s<0 else 'west')
    # raised portcullis in the portal
    for x in range(CX-2,CX+3):
        for y in range(F0+7,F0+10):
            if air(x,y,CZ+29): put1(x,y,CZ+29,'dawnoftimebuilder:iron_portcullis[axis=x,open=false]')
def throne():
    zc=CZ-37
    for r,y in((8.2,F0),(7.0,F0+1),(5.8,F0+2)):
        c=Foot(CX-9,zc-9,CX+9,zc+10,lambda X,Z:(np.abs(X-CX)<=7)&(np.hypot((X-CX)*.86,Z-zc)<=r)&(np.hypot(X-CX,Z-(CZ-34))<=8.0)|((np.abs(X-CX)<=7)&(np.hypot((X-CX)*.86,Z-zc)<=r)&(Z>=CZ-34)))
        c.fill(c.m,y,y,'chisel:road/quartz'); e=c.edge(); c.fill(e,y,y,'purpur_block')
        for a,b in zip(*np.nonzero(e)):
            x,z=int(c.x[b]),int(c.z[a])
            if a+1<c.m.shape[0] and not c.m[a+1,b] and z>zc: put1(x,y,z,F('purpur_stairs' if abs(x-CX)<=1 else 'smooth_quartz_stairs','north'))
    y=F0+3
    for z in range(zc+9,zc+14):
        for x in range(CX-2,CX+3): soft(x,F0,z,'purple_carpet' if abs(x-CX)<2 else 'yellow_carpet')
    for z in range(zc-1,zc+9):
        for x in range(CX-1,CX+2):
            for yy in range(F0,F0+5):
                if air(x,yy,z) and not air(x,yy-1,z) and 'stairs' not in name(get(x,yy-1,z)): put1(x,yy,z,'purple_carpet'); break
    # the throne
    stamp(CX,y,zc-4,'south',{0:"""
     g
    ggg
   ggmgg
  ggpppgg
 ggppmppgg
 gppppppPg
 gpppppppg
 gpppppppg
 gpppppppg
 gpppppppg
 gpppppppg""".replace('P','p'),1:"""




    g
   gmg
   ppp
   ppp
  gpppg
  gpppg
  gpppg""",2:"""








  g   g
  Q   Q
  QsssQ""",3:"""









  l   l
  q   q"""},{'g':GD,'p':'purpur_block','m':'pearlescent_froglight[axis=y]','Q':Q,'s':'purpur_stairs[facing={b}]','q':'dawnoftimebuilder:marble_wall','l':'additionallanterns:amethyst_lantern[hanging=false]'})
    for s in(-1,1):
        for z,h in((zc+2,4),(zc-1,5)):
            x=CX+s*5; 
            for v in range(h): put1(x,y+v,z,QP if v else Q)
            put1(x,y+h,z,GD); 
        put1(CX+s*5,y+5,zc+2-0,'graveyard:soul_fire_brazier[lit=true]') if s<0 else put1(CX+s*5,y+5,zc+2,'graveyard:soul_fire_brazier[lit=true]')
        put1(CX+s*5,y+6,zc-1,'dragon_egg' if s<0 else 'minecraft:conduit[waterlogged=false]')
        put1(CX+s*4,y,zc+1,'amethyst_cluster[facing=up]')
def northnave():
    """council table on both sides of the carpet"""
    for s in(-1,1):
        f='east' if s<0 else 'west'; x=CX+s*6
        for z in(CZ-12,CZ-19): put1(x,F0,z,'chisel:mosaic/purpur')
        stand(x,F0+1,CZ-12,f,'paladins:netherite_crusader_armor' if s<0 else 'wizards:netherite_arcane_robe','paladins:netherite_claymore' if s<0 else 'wizards:staff_netherite_arcane'); stand(x,F0+1,CZ-19,f,'rogues:netherite_assassin_armor' if s<0 else 'archers:netherite_ranger_armor','rogues:netherite_dagger' if s<0 else 'archers:netherite_longbow')
        for z in(CZ-15,CZ-16,CZ-22,CZ-23): put1(CX+s*7,F0,z,F('cobblefurnies:purple_sofa',f,type='single'))
        for z in(CZ-14,CZ-17,CZ-21,CZ-24): soft(CX+s*7,F0,z,'cobblefurnies:mini_topiary')
def crossing():
    put1(CX-5,F0,CZ-5,'waystones:purpur_waystone[facing=south,half=lower]'); put1(CX-5,F0+1,CZ-5,'waystones:purpur_waystone[facing=south,half=upper]')
    for dx,dz in((1,0),(-1,0),(0,1),(0,-1)): put1(CX+5+dx,PL,CZ-5+dz,GD)
    for dx in(-1,1):
        for dz in(-1,1): put1(CX+5+dx,PL,CZ-5+dz,'chisel:mosaic/purpur')
    # quest lectern and storage desk
    put1(CX-5,F0,CZ+5,'lectern[facing=north,has_book=false]'); 
    # tower galleries
    for y,h in((PL+31,3),(PL+43,3)):
        o=octagon(CX,CZ,9.4); i=octagon(CX,CZ,6.2); m=o.m.copy(); X,Z=o.X,o.Z; hole=(np.abs(X-CX)<=6.5)&(np.abs(Z-CZ)<=6.5)&(np.abs(X-CX)+np.abs(Z-CZ)<=6.2*1.4142+.3); m&=~hole
        o.fill(m,y,y,Mix(('dark_oak_planks',3),('stripped_dark_oak_wood[axis=x]',1),seed=2),only_air=True); o.fill(m,y-1,y-1,'chisel:mosaic/purpur',only_air=True)
        P=np.pad(hole,1); e=m&(P[2:,1:-1]|P[:-2,1:-1]|P[1:-1,2:]|P[1:-1,:-2]); o.fill(e,y+1,y+1,'dawnoftimebuilder:marble_wall',only_air=True); o.fill(e,y,y,GD)
        R=random.Random(y)
        for d,(dx,dz) in D4.items():      # bookcases and shelves left and right of the windows
            for s in(-1,1):
                rx,rz=RIGHT[d]
                for t in(3,4):
                    x,z=CX+dx*9+rx*s*t,CZ+dz*9+rz*s*t
                    for v in range(1,5):
                        if air(x,y+v,z): put1(x,y+v,z,book(OPP[d],R))
        for k in range(4):
            a=(k+.5)*math.pi/2; x,z=round(CX+math.cos(a)*9.6),round(CZ+math.sin(a)*9.6); 
            for rr in(9.6,9.0,8.4):
                x,z=round(CX+math.cos(a)*rr),round(CZ+math.sin(a)*rr)
                if air(x,y+1,z) and not(x==CX+5 and z==CZ-5): put1(x,y+1,z,['cartography_table','minecraft:enchanting_table','raft:steel_drum','cobblefurnies:bonsai_plant'][k]); break
    # the orrery
    cx,cy,cz=CX,PL+37,CZ; ball(cx,cy,cz,2.3,Mix(('ochre_froglight[axis=y]',4),('shroomlight',2),('magma_block',.5),seed=8))
    for y in range(cy+3,PL+61): soft(cx,y,cz,GCH)
    PLN=[('blue_ice','packed_ice',1.0),('magma_block','netherrack',1.0),('emerald_block','moss_block',1.0),('amethyst_block','purple_concrete',1.35)]
    for k,(r,t,az,(a,b,pr)) in enumerate(((4.1,.25,.4,PLN[0]),(5.3,-.32,1.9,PLN[1]),(6.6,.42,3.1,PLN[2]),(7.8,-.18,5.0,PLN[3]))):
        P=tiltring(cx,cy,cz,r,t,az,'chain' if 0 else GD if k%2 else 'additionallanterns:gold_chain[axis=x]' if 0 else 'waxed_cut_copper'); p=P[(k*47+20)%len(P)]; ball(*map(round,p),pr,Mix((a,2),(b,1),seed=k))
def star_chamber():
    y=PL+61; f=octagon(CX,CZ,8); g=G(CX-9,y,CZ-9,CX+9,y,CZ+9); d=np.hypot(g.x-CX,g.z-CZ); a=np.arctan2(g.z-CZ,g.x-CX)
    put(g,(d<=8.5),lambda x,yy,z:np.where((np.arctan2(z-CZ,x-CX)*8/math.pi)%2<1,sid('chisel:road/quartz'),sid('chisel:mosaic/purpur')).astype(np.uint16)); put(g,(d<=5.6)&(d>4.5),GD); put(g,(d<=4.5)&(d>2.4),'connectedglass:borderless_glass_purple' if 'connectedglass:borderless_glass_purple' in B else 'purple_stained_glass'); put(g,d<=2.4,GD)
    for r,h in((2.4,1),(1.3,2)): c=circle(CX,CZ,r); c.fill(c.m,y+h,y+h,Q); c.fill(c.edge(),y+h,y+h,'purpur_block')
    put1(CX,y+3,CZ,'questsicons:dream_star_pedestal[has_star=true]')
    for k in range(8):
        a=k*math.pi/4; x,z=round(CX+math.cos(a)*7),round(CZ+math.sin(a)*7); f_=max(D4,key=lambda q:-(D4[q][0]*math.cos(a)+D4[q][1]*math.sin(a)))
        if k%2==0 and air(x,y+1,z): put1(x,y+1,z,F('cobblefurnies:purple_sofa',f_,type='single'))
        elif (x,z)!=(CX+5,CZ-5) and air(x,y+1,z): put1(x,y+1,z,'magic_vibe_decorations:ametrine_crystal_lamp'); put1(x,y+2,z,'amethyst_cluster[facing=up]')
    chandelier(CX,y+16,CZ,4,y+34,light='end_rod[facing=down]',n=12)
    R=random.Random(9)
    for _ in range(60):
        a=R.uniform(0,6.28); r=R.uniform(1,8); x,z=round(CX+math.cos(a)*r),round(CZ+math.sin(a)*r)
        for yy in range(y+18,y+52):
            if get(x,yy,z)==0 and get(x,yy+1,z): put1(x,yy,z,'end_rod[facing=down]'); break
def library():
    """east arm: books on two floors, enchanting in the middle, globe, reading corner at the big window"""
    x0,x1=CX+11,CX+32; zn,zs=CZ-7,CZ+7; R=random.Random(12); y2=PL+9
    # gallery along both long walls and the east end
    fl=Foot(x0,zn,x1,zs,lambda X,Z:(X>=x0)&(X<=x1)&(Z>=zn)&(Z<=zs)&((np.abs(Z-CZ)>=5)|(X>=x1-1)))
    fl.fill(fl.m,y2,y2,'dark_oak_planks',only_air=True); hole=Foot(x0,zn,x1,zs,lambda X,Z:(X>=x0)&(X<=x1-2)&(np.abs(Z-CZ)<=4))
    for x in range(x0,x1-1):
        for s in(-1,1): put1(x,y2,CZ+5*s,'stripped_dark_oak_log[axis=x]'); put1(x,y2+1,CZ+5*s,'dark_oak_fence'); put1(x,y2+2,CZ+5*s,'candle[candles=3,lit=true]') if x%4==0 else None
    for z in range(CZ-4,CZ+5): put1(x1-1,y2,z,'stripped_dark_oak_log[axis=z]'); put1(x1-1,y2+1,z,'dark_oak_fence')
    for x in(CX+12,CX+19,CX+26):
        for s in(-1,1):
            for y in range(F0,y2): put1(x,y,CZ+5*s,'stripped_dark_oak_log[axis=y]')
            for dx in(-1,1): put1(x+dx,y2-1,CZ+5*s,F('dark_oak_stairs','east' if dx<0 else 'west',half='top'))
    for z,f in((zn,'south'),(zs,'north')):
        for x in range(x0,x1+1):
            if get(x,F0+3,z) and 'pillar' in name(get(x,F0+3,z)): continue
            glass='glass' in name(get(x,F0+4,z+(-1 if z<CZ else 1))) or 'glass' in name(get(x,F0+5,z))
            win=any(abs(x-(CX+q))<=1 for q in(15,22,29))
            if abs(x-(CX+22))<=2: continue          # doors to the towers
            if win:
                put1(x,F0,z,st('storagedelight:dark_oak_drawer_with_books',facing=f)); soft(x,F0+1,z,R.choice(['potted_allium','beautify:bookstack','magic_vibe_decorations:large_book_pile[facing=%s]'%f,'candle[candles=3,lit=true]']) if 'beautify:bookstack' in B else 'candle[candles=3,lit=true]')
                put1(x,y2+1,z,F('cobblefurnies:purple_sofa',f,type='single')) if abs(x-(CX+22))>2 else None
            else:
                for v in range(0,y2-F0): put1(x,F0+v,z,book(f,R))
                for v in range(1,6): put1(x,y2+v,z,book(f,R))
                put1(x,y2+6,z,'dark_oak_slab[type=bottom]')
    # stairs to the gallery along the west end (next to the crossing)
    for i in range(9):
        for zz in(zs-1,):
            pass
    for s in(-1,1):
        z=CZ+s*6
        for i in range(y2-F0+1):
            x=x0+1+i; 
            if s<0: continue
        
    helix(CX+29,CZ+4,2.2,F0,y2+1,('dark_oak_planks','dark_oak_stairs','dark_oak_slab'),1.5,a0=-math.pi/2,turn=-1,core='stripped_dark_oak_log[axis=y]')     # comes up through the south-east corner of the gallery
    # enchanting circle
    ex,ez=CX+20,CZ; c=circle(ex,ez,3.6); c.fill(c.m,PL,PL,'chisel:mosaic/deepslate'); c.fill(c.edge(),PL,PL,GD); put1(ex,PL,ez,'magic_vibe_decorations:ametrine_crystal_lamp')
    put1(ex,F0,ez,'enchanting_table')
    for dx in range(-2,3):
        for dz in range(-2,3):
            if max(abs(dx),abs(dz))!=2 or dz==0: continue
            put1(ex+dx,F0,ez+dz,'bookshelf'); 
            if abs(dx)==2 and abs(dz)==2: put1(ex+dx,F0+1,ez+dz,'bookshelf'); put1(ex+dx,F0+2,ez+dz,'beautify:lamp_candelabra_purple[on=true]')
            elif dx==0: put1(ex+dx,F0+1,ez+dz,'bookshelf')
            else: put1(ex+dx,F0+1,ez+dz,'candle[candles=4,lit=true]')
    put1(ex+4,F0,CZ+3,'enchantinginfuser:advanced_enchanting_infuser'); put1(ex+4,F0,CZ-3,'anvil[facing=north]'); put1(ex+5,F0,CZ+3,'grindstone[face=floor,facing=north]'); put1(ex+5,F0,CZ-3,'spell_engine:spell_binding')
    # globe
    gx,gz=CX+13,CZ; 
    for dx,dz in((2,0),(-2,0),(0,2),(0,-2)): pass
    put1(gx,F0,gz,'dark_oak_planks'); put1(gx,F0+1,gz,GD); ball(gx,F0+4,gz,2.2,Mix(('blue_concrete',3),('lapis_block',1.6),('moss_block',2.6),('sand',.6),noise=2.6,seed=79,jit=.12)); put1(gx,F0+7,gz,GD); put1(gx,F0+8,gz,'end_rod[facing=up]')
    for dx,dz,f_ in((1,0,'west'),(-1,0,'east'),(0,1,'north'),(0,-1,'south')): put1(gx+dx,F0,gz+dz,F('dark_oak_stairs',f_))
    # reading corner below the east window
    for z in(CZ-1,CZ,CZ+1): put1(x1-1,F0,z,'cobblefurnies:dark_oak_table')
    put1(x1-1,F0+1,CZ,'beautify:lamp_candelabra[on=true]'); put1(x1-1,F0+1,CZ-1,'beautify:bookstack'); 
    for z in(CZ-1,CZ+1): put1(x1-3,F0,z,F('cobblefurnies:purple_armchair','east')); put1(x1,F0,z,F('cobblefurnies:purple_armchair','west')) if air(x1,F0,z) else None
def dining():
    """west arm: long table, fireplace, kitchen of Cooking for Blockheads"""
    x0,x1=CX-32,CX-11; zn,zs=CZ-7,CZ+7
    # warm floor
    g=G(x0,PL,zn+0,x1,PL,zs); put(g,np.ones(g.v.shape,bool),lambda x,y,z:np.where(((x-CX)%2==0)&((z-CZ)%2==0),sid('dawnoftimebuilder:mosaic_floor_rosette'),sid('dawnoftimebuilder:mosaic_floor')).astype(np.uint16))
    for z in range(CZ-4,CZ+2):
        for x in range(CX-28,CX-12): put1(x,F0,z,'air')
    T0,T1=CX-27,CX-14; table(T0,CZ-2,T1,CZ-1,F0)
    foods=['farmersdelight:roast_chicken_block[servings=4]','farmersdelight:gleaming_salad_block[servings=4]','candle[candles=4,lit=true]','farmersdelight:honey_glazed_ham_block[servings=4]','cake','beautify:lamp_candelabra[on=true]','farmersdelight:shepherds_pie_block[servings=4]','farmersdelight:rice_roll_medley_block','candle[candles=4,lit=true]','farmersdelight:stuffed_pumpkin_block[servings=4]','ubesdelight:ube_cake','beautify:lamp_candelabra[on=true]','rusticdelight:honey_pancakes','rusticdelight:cherry_blossom_cheesecake']
    for i,x in enumerate(range(T0,T1+1)):
        a=foods[i%len(foods)]; b=foods[(i*5+3)%len(foods)]
        for z,q in((CZ-2,a),(CZ-1,b)):
            if q.split('[')[0] in B or 'minecraft:'+q.split('[')[0] in B: put1(x,F0+1,z,q)
        if i%2==0: put1(x,F0,CZ-3,'cobblefurnies:purple_dark_chair[facing=south]'); put1(x,F0,CZ,'cobblefurnies:purple_dark_chair[facing=north]')
    for z in(CZ-2,CZ-1): put1(T0-1,F0,z,F('cobblefurnies:purple_armchair','east')); 
    # fireplace on the north wall
    fx=CX-18; 
    stamp(fx,F0,CZ-7,'south',{0:"""
  sss
  sss
 sssss
sssssss
ss...ss
ss...ss
ssbbbss""",1:"""



ttttttt
s     s
s     s
s     s"""},{'s':Mix(('stone_bricks',4),('chisel:small_bricks/andesite',2),('polished_andesite',1),seed=3),'b':'nether_bricks','t':'smooth_quartz_slab[type=top]'})
    for u in(-1,0,1): put1(fx+u,F0+1,CZ-7,'campfire[lit=true,facing=south]'); put1(fx+u,F0+1,CZ-8,'nether_bricks'); put1(fx+u,F0+2,CZ-8,'nether_bricks')
    banner(fx,F0+8,CZ-6,'south')
    for u in(-3,3): soft(fx+u,F0+4,CZ-6,'candle[candles=3,lit=true]')
    # kitchen along the south wall: counters, sink, oven, fridge, cooking table, cabinets above
    K='cookingforblockheads:'; f='north'; y=F0; z=zs-1; col='white'
    L=['fridge','counter','sink','fruit','cooking_table','oven','counter','fridge']     # the door to the covered walk begins at CX-23
    x=CX-32
    g=G(x,PL,CZ+3,CX-13,PL,zs); put(g,np.ones(g.v.shape,bool),lambda x,y,z:np.where((x+z)%2==0,sid('smooth_quartz'),sid('chisel:mosaic/deepslate')).astype(np.uint16))
    FOOD=items((0,'minecraft:beef',64),(1,'minecraft:chicken',64),(2,'minecraft:cod',64),(3,'minecraft:egg',16),(4,'minecraft:milk_bucket',1),(5,'minecraft:carrot',64),(6,'minecraft:potato',64),(7,'farmersdelight:tomato',64),(8,'farmersdelight:onion',64),(9,'farmersdelight:rice',64),(10,'minecraft:sugar',64),(11,'minecraft:wheat',64),(12,'farmersdelight:cabbage',64))
    for i,q in enumerate(L):
        px=x+i
        if q=='fruit': put1(px,y,z,st(K+col+'_counter',facing=f)); put1(px,y+1,z,F(K+'fruit_basket',f)); continue
        if q=='fridge': put1(px,y,z,st(K+col+'_fridge',facing=f,model='large_lower'),FOOD); put1(px,y+1,z,st(K+col+'_fridge',facing=f,model='large_upper')); continue
        put1(px,y,z,F(K+(q if q=='cooking_table' else col+'_'+q),f))
        if q=='counter': put1(px,y+2,z,st(K+col+'_cabinet',facing=f)); put1(px,y+1,z,R_(['toaster','coffee_machine','milk_jar','cow_jar'],i,f))
        elif q=='oven': put1(px,y+2,z,F(K+'spice_rack',f) if 'spice_rack' else None)
        elif q=='cooking_table': put1(px,y+2,z,F(K+'tool_rack',f))
    for i in range(len(L)):     # filled wall behind the counters
        for v in range(0,4): soft(x+i,y+v,zs,'dawnoftimebuilder:marble')
    # island with stoves and pots of Farmer's Delight
    for i,q in enumerate(['farmersdelight:stove[facing=south,lit=true]','farmersdelight:stove[facing=south,lit=true]','farmersdelight:dark_oak_cabinet[facing=south]','farmersdelight:dark_oak_cabinet[facing=south]','farmersdelight:stove[facing=south,lit=true]']):
        px=CX-28+i; put1(px,y,CZ+3,q); put1(px,y+1,CZ+3,['farmersdelight:cooking_pot[facing=south]','farmersdelight:skillet[facing=south]','farmersdelight:cutting_board[facing=south]','cobblefurnies:mini_topiary','farmersdelight:cooking_pot[facing=south]'][i])
    # wine and barrels in the corner to the crossing
    for i,(q) in enumerate(['barrel[facing=north]','farmersdelight:tomato_crate','farmersdelight:rice_bale','barrel[facing=north]','farmersdelight:cabbage_crate']):
        put1(CX-17+i,y,zs-0,q); put1(CX-17+i,y+1,zs,['farmersdelight:onion_crate','barrel[facing=north]','cratedelight:apple_crate','farmersdelight:carrot_crate','barrel[facing=north]'][i]) if i!=2 else None
def R_(L,i,f):
    q='cookingforblockheads:'+L[i%len(L)]; return F(q,f) if 'facing' in B[q]['p'] else q
def cloister(sx,sz):
    """covered walk from the transept to a corner tower"""
    x=CX+22*sx; zw=CZ+9*sz; tz=CZ+24*sz; d=sz; inside='south' if sz<0 else 'north'; out=OPP[inside]
    # close the window above, open a door below
    for u in range(-3,4):
        for y in range(F0,PL+10):
            for k in(0,1): put1(x+u,y,zw-d*k,pick(W,x+u,y,zw-d*k))
    for y in range(PL+10,PL+12):
        for u in(-1,0,1): put1(x+u,y,zw-d,pick(GL,x+u,y,zw-d))
    zend=zw
    while abs(zend-tz)>0 and math.hypot(x-(CX+24*sx),zend-tz)>6.6: zend+=d
    n=abs(zend-zw)
    for i in range(0,n+3):
        z=zw+d*(i-1); 
        for u in range(-2,3):
            wall=abs(u)==2; put1(x+u,PL,z,'chisel:mosaic/purpur' if wall else ('chisel:road/quartz' if (i+u)%2 else GD if u==0 and i%4==0 else 'chisel:road/quartz'))
            for v in range(1,6):
                if wall and 1<i<n+1: 
                    win=v in(2,3) and i%2==0; put1(x+u,PL+v,z,pick(GL,x+u,PL+v,z) if win else pick(W,x+u,PL+v,z))
                elif not wall: put1(x+u,PL+v,z,'air' if v<5-(1 if abs(u)==1 else 0) else pick(W,x+u,PL+v,z) if (i<=1 or i>=n+1) else 'air')
    z0,z1=sorted((zw+d,zend-d)); gable(x-2,z0,x+2,z1,PL+6,'z',REED,steep=1.2,over=1)
    for z in range(z0,z1+1):
        for u in range(-1,2): soft(x+u,PL+6,z,'purpur_slab[type=top]')
    put1(x,PL+5,(z0+z1)//2,LAMP); 
    for z in(zw-d*2,): 
        for u in(-2,2): soft(x+u,F0+2,z,F('mcwlights:golden_wall_candle_holder',inside) if 'facing' in B['mcwlights:golden_wall_candle_holder']['p'] else 'mcwlights:golden_wall_candle_holder')
    return x,zend
def L_(*a): return list(a)
def towers():
    """four towers with four rooms each; levels: 165 (door), 180, 194, 203"""
    LV=(PL,PL+15,PL+29,PL+38)
    for k,(cx,cz) in TW.items():
        inn=circle(cx,cz,5.4)
        for y in LV[1:]:
            inn.fill(inn.m,y,y,'dark_oak_planks'); inn.fill(inn.m,y-1,y-1,'stripped_dark_oak_wood[axis=x]'); inn.fill(inn.edge(),y-1,y-1,'chisel:mosaic/purpur')
        inn.fill(inn.m,PL,PL,lambda x,y,z:np.where((x+z)%2==0,sid('chisel:road/quartz'),sid('chisel:mosaic/purpur')).astype(np.uint16))
        for a,b in((1,0),(-1,0),(0,1),(0,-1)): 
            for y in LV: put1(cx+a,y,cz+b,GD)
    bad=np.array([s.split('[')[0] in('minecraft:diorite','minecraft:polished_diorite','minecraft:calcite') for s in kit.S]); IN=Mix(('quartz_bricks',5),('chisel:small_bricks/quartz',3),('dawnoftimebuilder:marble',2),noise=5,seed=31,jit=.5)
    for k,(cx,cz) in TW.items(): g=G(cx-8,F0,cz-8,cx+8,PL+48,cz+8); put(g,bad[g.v]&(np.hypot(g.x-cx,g.z-cz)<=7.3),IN)
    for k,(cx,cz) in TW.items(): elevator(cx,cz,LV,dict(NW='blue',NE='magenta',SW='red',SE='lime')[k])
    def light(cx,cz,y,ytop): chandelier(cx,y,cz,2,ytop,light='additionallanterns:amethyst_lantern[hanging=true]',n=4)
    for k,(cx,cz) in TW.items():
        light(cx,cz,PL+10,PL+13); light(cx,cz,PL+24,PL+27); put1(cx,PL+36,cz,'mcwlights:golden_chandelier[lit=true]'); light(cx,cz,PL+45,PL+50)
    D='storagedelight:dark_oak_'; SHELF=[D+'drawer_with_books[facing={f}]','chiseled_bookshelf[facing={f},slot_0_occupied=true,slot_2_occupied=true,slot_3_occupied=true,slot_5_occupied=true]','bookshelf']
    wn=[('north',1),('south',1),('west',1),('east',1)]
    # ---- NW: private rooms: lounge, wardrobe, bath, bedroom
    cx,cz=TW['NW']; y=PL+1
    roundroom(cx,cz,5.4,y,[['cobblefurnies:purple_sofa[facing={f},type=single]']]*4+[SHELF]*2+[['cobblefurnies:potted_pothos']]+[['barrel[facing={f}]','raft:expedition_radio[facing={f}]']]+[SHELF]*2+[['cobblefurnies:tv[facing={f}]'] if 0 else [D+'drawer[facing={f}]','cobblefurnies:tv[facing={f}]']]+[SHELF]*2+[['cobblefurnies:bonsai_plant']]+[['cobblefurnies:purple_sofa[facing={f},type=single]']]*3+[SHELF]*6,skip=[('south',2)],start=2.2,carpet=[(3.6,'purple_carpet'),(1.4,'yellow_carpet')])
    y=LV[1]+1
    W_=['cobblefurnies:dark_oak_cabinet[facing={f}]','cobblefurnies:dark_oak_cabinet[facing={f}]']
    roundroom(cx,cz,5.4,y,[W_,W_,['cobblefurnies:dark_oak_nightstand[facing={f}]','candle[candles=3,lit=true]'],W_,W_,['minecraft:loom[facing={f}]'],W_,W_,['cobblefurnies:potted_pothos'],W_,W_,['upgraded-iron-chests:diamond_chest[facing={f}]'],W_,W_,['upgraded-iron-chests:netherite_chest[facing={f}]'],W_,W_]+[W_]*8,skip=wn,start=.4,carpet=[(3.6,'magenta_carpet'),(1.4,'white_carpet')])
    for dx,dz,f,s in((3,3,'north','mythicupgrades:ruby'),(-3,3,'north','betterend:crystalite'),(-3,-3,'south','techreborn:nano'),(3,-3,'south','advancednetherite:netherite_diamond')): stand(cx+dx,y,cz+dz,f,s)
    y=LV[2]+1; inn=circle(cx,cz,5.4); inn.fill(inn.m,y-1,y-1,lambda x,yy,z:np.where((x+z)%2==0,sid('dawnoftimebuilder:moraq_mosaic_geometric'),sid('dawnoftimebuilder:moraq_mosaic_pattern')).astype(np.uint16)); put1(cx,y-1,cz,'elevatorid:elevator_blue')
    # sunken bath in the south half
    for x in range(cx-3,cx+4):
        for z in range(cz+1,cz+5):
            if math.hypot(x-cx,z-cz)<=4.6: put1(x,y,z,'dawnoftimebuilder:moraq_mosaic_border' if (abs(x-cx)==3 or z==cz+1 or math.hypot(x-cx,z+1-cz)>4.6 or math.hypot(abs(x-cx)+1,z-cz)>4.6) else 'water[level=0]')
    roundroom(cx,cz,5.4,y,[['cobblefurnies:light_toilet[facing={f}]'],['cobblefurnies:potted_pothos'],['cobblefurnies:light_blue_sink[facing={f}]'],['cobblefurnies:light_blue_cabinetry[facing={f}]','candle[candles=4,lit=true]'],['cobblefurnies:light_blue_sink[facing={f}]'],['cobblefurnies:mini_topiary'],['cobblefurnies:light_blue_cabinetry[facing={f}]','amethyst_cluster[facing=up]']],skip=[('south',9)],start=3.3)
    y=LV[3]+1
    # bed with canopy against the north wall
    for s in(0,1): put1(cx-1+s,y,cz-4,'purple_bed[facing=north,part=head]'); put1(cx-1+s,y,cz-3,'purple_bed[facing=north,part=foot]')
    for u in(-2,1): 
        for v in range(4): put1(cx+u,y+v,cz-4,'stripped_dark_oak_log[axis=y]' if v<3 else GD)
    for u in(-1,0): put1(cx+u,y+3,cz-4,'purple_wool'); put1(cx+u,y+3,cz-3,'purpur_slab[type=top]')
    roundroom(cx,cz,5.4,y,[None]*2+[SHELF[:2]]*2+[['cobblefurnies:purple_armchair[facing={f}]']]+[['cobblefurnies:bonsai_plant']]+[['upgraded-iron-chests:diamond_chest[facing={f}]']]+[['cobblefurnies:purple_sofa[facing={f},type=single]']]*3+[['cobblefurnies:purple_lamp[lit=true]' if 'lit' in B['cobblefurnies:purple_lamp']['p'] else 'cobblefurnies:purple_lamp']]+[SHELF[:2]]*3,skip=[('north',3)],start=5.2,carpet=[(4.2,'purple_carpet'),(1.4,'yellow_carpet')])
    # ---- NE: magic: alchemist, herbs, spells, jewels
    cx,cz=TW['NE']; y=PL+1; BR=['chisel:encased_bricks/deepslate','brewing_stand[has_bottle_0=true,has_bottle_1=true,has_bottle_2=true]']; POT=['chisel:encased_bricks/deepslate','magic_vibe_decorations:%s_crystal']
    CR=['ametrine','aquamarine','citrine','emerald','rubellite','diamond']
    roundroom(cx,cz,5.4,y,[BR,['water_cauldron[level=3]'],BR,SHELF,['barrel[facing={f}]','decorated_pot'],BR,['lava_cauldron'],BR,SHELF,['chisel:encased_bricks/deepslate','magic_vibe_decorations:rubellite_crystal'],BR,SHELF,['upgraded-iron-chests:gold_chest[facing={f}]'],BR,['chisel:encased_bricks/deepslate','magic_vibe_decorations:aquamarine_crystal'],SHELF,SHELF,SHELF,SHELF,SHELF],skip=[('south',2)],start=2.2,carpet=[(1.4,'magenta_carpet')])
    y=LV[1]+1; HB=['potted_blue_orchid','potted_allium','potted_wither_rose','potted_warped_fungus','potted_crimson_fungus','potted_red_mushroom','potted_torchflower','potted_bamboo']
    roundroom(cx,cz,5.4,y,[['beautify:botanist_workbench[facing={f}]']]+[['barrel[facing={f}]',HB[i%8]] if i%3 else ['composter[level=5]'] for i in range(20)],skip=wn,start=.4,carpet=[(3.6,'lime_carpet'),(1.4,'white_carpet')])
    for i,(a,b) in enumerate(((2,2),(-2,2),(2,-2),(-2,-2),(3,0),(-3,0),(0,3),(0,-3))): soft(cx+a,LV[2]-2,cz+b,['magic_vibe_decorations:hanging_herbal_bundle','magic_vibe_decorations:hanging_herbal_bundles','beautify:hanging_pot'][i%3])
    y=LV[2]+1
    roundroom(cx,cz,5.4,y,[['spell_engine:spell_binding'],SHELF,['runes:crafting_altar[facing={f}]' if 'facing' in B['runes:crafting_altar']['p'] else 'runes:crafting_altar'],SHELF,['enchantinginfuser:enchanting_infuser'],SHELF,['easymagic:minecraft/enchanting_table'],SHELF,['minecraft:lectern[facing={f}]'],SHELF,SHELF,SHELF],start=.4,carpet=[(3.6,'blue_carpet'),(1.4,'white_carpet')])
    y=LV[3]+1
    roundroom(cx,cz,5.4,y,[['jewelry:jewelers_kit'],[D+'drawer[facing={f}]','magic_vibe_decorations:diamond_crystal'],['upgraded-iron-chests:diamond_chest[facing={f}]'],[D+'drawer[facing={f}]','magic_vibe_decorations:emerald_crystal'],['smithing_table'],[D+'drawer[facing={f}]','magic_vibe_decorations:citrine_crystal'],['stonecutter[facing={f}]'],[D+'drawer[facing={f}]','magic_vibe_decorations:rubellite_crystal'],['grindstone[face=floor,facing={f}]'],[D+'drawer[facing={f}]','magic_vibe_decorations:lapis_lazuli_crystal'],['cobblefurnies:magenta_sofa[facing={f},type=single]'],['cobblefurnies:magenta_sofa[facing={f},type=single]'],['cobblefurnies:bonsai_plant'],[D+'drawer[facing={f}]','magic_vibe_decorations:ametrine_crystal'],['cartography_table']],start=.0,carpet=[(3.6,'magenta_carpet'),(1.4,'yellow_carpet')])
    # ---- SW: armoury: smithy, armour, museum, map room
    cx,cz=TW['SW']; y=PL+1
    roundroom(cx,cz,5.4,y,[['smithing_table'],['anvil[facing={f}]'],['blast_furnace[facing={f}]'],['paladins:monk_workbench[facing={f}]' if 'facing' in B['paladins:monk_workbench']['p'] else 'paladins:monk_workbench'],['rogues:arms_workbench[facing={f}]' if 'facing' in B['rogues:arms_workbench']['p'] else 'rogues:arms_workbench'],['archers:archers_workbench[facing={f}]' if 'facing' in B['archers:archers_workbench']['p'] else 'archers:archers_workbench'],['grindstone[face=floor,facing={f}]'],['upgraded-iron-chests:iron_chest[facing={f}]'],['barrel[facing={f}]','barrel[facing={f}]'],['fletching_table'],['target'],['water_cauldron[level=3]'],['lava_cauldron'],['smithing_table'],['upgraded-iron-chests:obsidian_chest[facing={f}]' if 'upgraded-iron-chests:obsidian_chest' in B else 'barrel[facing={f}]']],skip=[('north',2)],start=5.3,carpet=[(1.4,'red_carpet')])
    y=LV[1]+1; A=['archers:netherite_ranger_armor','paladins:netherite_crusader_armor','rogues:netherite_berserker_armor','wizards:netherite_fire_robe','wizards:netherite_frost_robe','paladins:netherite_prior_robe','advancednetherite:netherite_emerald','betterend:terminite']; M=['archers:netherite_longbow','paladins:netherite_great_hammer','rogues:netherite_glaive','wizards:staff_netherite_fire','wizards:staff_netherite_frost','paladins:netherite_mace','minecraft:netherite_axe','betterend:terminite_sword']
    for i in range(8):
        a=(i+.5)*math.pi/4; x,z=round(cx+math.cos(a)*4.4),round(cz+math.sin(a)*4.4); f=max(D4,key=lambda q:-(D4[q][0]*math.cos(a)+D4[q][1]*math.sin(a))); put1(x,y,z,'chisel:mosaic/red_concrete'); stand(x,y+1,z,f,A[i],M[i])
    circle(cx,cz,3.4).fill(circle(cx,cz,3.4).m,y,y,'red_carpet',only_air=True)
    y=LV[2]+1; FO=['guardian','villager','ocelot','sheep','chicken','creeper','wolf']
    roundroom(cx,cz,5.4,y,[[ 'chisel:mosaic/sandstone','betterarcheology:%s_fossil[facing={f}]'%FO[i//2]] if i%2==0 and i//2<7 else (['betterarcheology:archeology_table'] if i==3 else ['decorated_pot[facing={f}]'] if i%4==1 else ['betterarcheology:vase'] if i%4==3 else None) for i in range(22)],start=.2,carpet=[(3.6,'orange_carpet'),(1.4,'white_carpet')])
    y=LV[3]+1
    roundroom(cx,cz,5.4,y,[['cartography_table'],['lectern[facing={f}]'],SHELF,SHELF,['cobblefurnies:red_sofa[facing={f},type=single]'],['cobblefurnies:red_sofa[facing={f},type=single]'],SHELF,['cobblefurnies:bonsai_plant'],['cartography_table'],['upgraded-iron-chests:gold_chest[facing={f}]'],SHELF,SHELF,['cobblefurnies:red_sofa[facing={f},type=single]'],['cobblefurnies:red_sofa[facing={f},type=single]'],SHELF],start=.0,carpet=[(4.2,'red_carpet'),(1.4,'yellow_carpet')])
    # ---- SE: companions and guests: pet room, music, guest rooms
    cx,cz=TW['SE']; y=PL+1; T='tamacraft:'
    roundroom(cx,cz,5.4,y,[[T+'pet_incubator[facing={f},lit=true]'],[T+'pet_bed[color=pink]'],[T+'pet_house[facing={f}]'],[T+'food_bowl[fill=3]' if '3' in B[T+'food_bowl']['p'].get('fill',[]) else T+'food_bowl'],[T+'pet_bed[color=light_blue]'],[T+'pet_bath[filled=true]'],[T+'scratching_post'],[T+'running_wheel[facing={f}]'],[T+'toy_box'],[T+'egg_lamp[color=pink,facing={f},lit=true]'],[T+'pet_basket[color=lime,facing={f}]'],[T+'dragon_nest'],[T+'treat_dispenser[facing={f}]' if 'facing' in B[T+'treat_dispenser']['p'] else T+'treat_dispenser'],[T+'pet_bed[color=yellow]'],[T+'bouncy_mushroom'],['cobblefurnies:pink_sofa[facing={f},type=single]'],['cobblefurnies:pink_sofa[facing={f},type=single]']],skip=[('north',2)],start=5.3,carpet=[(3.6,'pink_carpet'),(1.4,'white_carpet')])
    y=LV[1]+1
    roundroom(cx,cz,5.4,y,[['raft:steel_drum'],['note_block'],['note_block'],['bell[attachment=floor,facing={f}]'],['cobblefurnies:lime_sofa[facing={f},type=single]'],['cobblefurnies:lime_sofa[facing={f},type=single]'],['note_block'],['note_block'],['cobblefurnies:potted_pothos'],['barrel[facing={f}]','raft:expedition_radio[facing={f}]'],['cobblefurnies:lime_sofa[facing={f},type=single]'],['cobblefurnies:lime_sofa[facing={f},type=single]'],['cobblefurnies:bonsai_plant']],skip=wn,start=.4,carpet=[(3.6,'lime_carpet'),(1.4,'yellow_carpet')])
    for lv,c in((2,'light_blue'),(3,'yellow')):
        y=LV[lv]+1
        for s in(-1,1): put1(cx+3*s,y,cz-3,f'{c}_bed[facing=north,part=head]'); put1(cx+3*s,y,cz-2,f'{c}_bed[facing=north,part=foot]')
        roundroom(cx,cz,5.4,y,[['cobblefurnies:dark_oak_nightstand[facing={f}]','candle[candles=2,lit=true]'],[D+'drawer[facing={f}]'],SHELF[:2],[f'cobblefurnies:{c}_armchair[facing={{f}}]'],['cobblefurnies:mini_topiary'],W_,W_,['barrel[facing={f}]'],[f'cobblefurnies:{c}_armchair[facing={{f}}]'],SHELF[:2],['cobblefurnies:dark_oak_nightstand[facing={f}]','candle[candles=2,lit=true]']],skip=[('north',3)],start=5.9,carpet=[(4.2,f'{c}_carpet'),(1.4,'white_carpet')])
def build():
    floors()
    for sx in(-1,1):
        for sz in(-1,1): cloister(sx,sz)
    vaults(); hall(); throne(); northnave(); crossing(); star_chamber(); library(); dining(); towers()
    elevator(CX+5,CZ-5,(PL,PL+31,PL+43,PL+61),EL)
if __name__=='__main__':
    import d_citadel, sys
    t=time.time(); d_citadel.plinth(); d_citadel.body(); d_citadel.corners(); d_citadel.turrets(); d_citadel.facade(); d_citadel.central(); d_citadel.stairs(); build(); connect((-60,150,-130,170,319,95)); print('built',round(time.time()-t,1),'s',kit.UNKNOWN,len(ENT),'entities',len(BE),'block entities')
    np.savez_compressed('/dev/shm/inside.npz',v=kit.V,s=np.array(kit.S)); print(round(time.time()-t,1))
