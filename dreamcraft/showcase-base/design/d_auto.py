"""The Autoforge isle: a floating island of its own north of the reactor works.  In the hall on top a factory makes every high-end good of Tech Reborn by itself (d_forge.py),
in the vault below it lie the matter gallery (wood, minerals, plants, runes) and two rows of creature farms that feed it.  Local coordinates only."""
import math, random, ctypes, json, os
import numpy as np
import kit, fixkit, farms, rooms
import d_forge as FO
from kit import *; from land import *; from arch import *; from props import *; from tech import *; from rooms import *
from house import Fr
import d_tech as T
from d_tech import hall, W1, FRAME, HAZ, TEAL, CY, DARK, GL, CG, FLOOR, GREY
F=150; B0=140; X0,X1=156,233; ZM=78                         # floor of the hall, floor of the vault, ends of the hall, its middle line
P_=Mix(('light_gray_concrete',3),('smooth_stone',3),('polished_andesite',2),noise=4,seed=9,jit=.5); ED='white_concrete'
AMB='orange_concrete'; VW=Mix(('polished_deepslate',4),('deepslate_tiles',2),('cracked_deepslate_tiles',.5),noise=4,seed=71)
def lampost(x,y,z): put1(x,y+1,z,DARK); [put1(x,y+k,z,'iron_bars') for k in(2,3,4)]; put1(x,y+5,z,CY)
# ------------------------------------------------------------------ the island
def island():
    I=Isle(194,79,27,F,24,61,ex=2.1,ez=.8,amp=1.4,wob=.2,edge=.4)
    dx=np.abs(I.X-194.5)/54.; dz=np.abs(I.Z-78.5)/19.6; d=(dx**3+dz**3)**(1/3.); w=(n2(I.X,I.Z,17,3,611)-.5)*2; w2=(n2(I.X,I.Z,7,2,612)-.5)*2
    I.f=1-d+.13*w*smooth(.55,.95,d)+.035*w2; I.land=I.f>0
    I.top=F+1.2*(n2(I.X,I.Z,22,2,613)-.5)*2*smooth(.03,.3,I.f)-.6*(1-smooth(0,.08,I.f))
    t=np.clip(I.f*1.35,0,1); r=n2(I.X,I.Z,11,3,614); r2=1-np.abs(n2(I.X,I.Z,7,2,615)-.5)*2
    g=t**.6*(.5+.8*r**1.5+.4*r2**4); I.bot=F-5-23*g*1.15-3*(n2(I.X,I.Z,5,2,616)-.5)
    q=np.hypot(np.maximum(np.maximum(159-I.X,I.X-234),0),np.maximum(np.maximum(72-I.Z,I.Z-86),0)); I.bot=np.minimum(I.bot,B0-4.5+.95*q**1.12-1.5*(n2(I.X,I.Z,6,2,617)-.5))       # rock below and around the vault
    I.flatbox(154,65,235,92,F,5); I.flatbox(186,90,194,99,F,3); I.flatbox(141,73,157,84,F,3)
    b=(slice(100-Y0,170-Y0),slice(I.z[0]+HZ,I.z[-1]+HZ+1),slice(I.x[0]+HX,I.x[-1]+HX+1)); old=kit.V[b].copy()
    I.paint(top=Mix(('grass_block',6),('coarse_dirt',.4),noise=8,seed=4)); n=kit.V[b]; k=old!=0; n[k]=old[k]; print('island cells',int(((n!=0)&~k).sum()),'top',int(I.T[I.land].min()),int(I.T[I.land].max()),'bottom',int(I.B[I.land].min())); return I
# ------------------------------------------------------------------ the vault below the hall
RX0,RX1=162,220                                             # ends of the vault; the rows of machines stand in z 76 and z 82
def vault():
    fill(RX0+1,B0+1,77,RX1,F-4,81,'air')
    for x in range(RX0,X1):
        for z in range(77,82):
            if x<=RX1: put1(x,B0,z,'polished_blackstone' if (z in(77,81)) and x>=186 else 'light_gray_concrete' if z in(77,81) else (FLOOR if x<186 else VW)(x,B0,z))
    for x in range(RX0+1,RX1+1):                            # front above the machines, with light in the ceiling
        for z in(76,82):
            for y in range(F-6,F-3): put1(x,y,z,(W1 if x<186 else VW)(x,y,z))
        for z in(77,81): put1(x,F-3,z,TEAL if x<186 else AMB)
        if x%4==2: put1(x,F-3,79,CY)
        elif x%4 in(1,3): put1(x,F-3,79,FRAME)
    for z in range(76,83):                                  # west end
        for y in range(B0+1,F-3): put1(RX0,y,z,W1(RX0,y,z) if y not in(143,144) or z in(76,82) else CG)
    for z in range(78,81): put1(RX0-1,143,z,CY); put1(RX0-1,144,z,CY)
def stairs():
    """ten steps from the hall down into the vault, three wide"""
    fill(222,F-3,78,229,F,80,'air')
    for x in range(221,231):
        y=B0+(x-220); 
        for z in range(77,82):
            side=z in(77,81)
            for q in range(B0,F+1):
                if side:
                    if q<F: put1(x,q,z,(CY if q==y+2 and x%4==1 else VW(x,q,z) if q<=y else W1(x,q,z)))
                elif q<y: put1(x,q,z,DARK)
                elif q==y: put1(x,q,z,'smooth_quartz_stairs[facing=east,half=bottom]')
                elif q<=y+4 or x>=222: put1(x,q,z,'air')
        if x<222: [put1(x,q,z,W1(x,q,z)) for q in range(F-3,F) for z in(78,79,80)] if 0 else None
    for x in range(221,231):                                # railing round the opening
        for z in(77,81): put1(x,F,z,HAZ); put1(x,F+1,z,'iron_bars')
    fill(221,F,78,221,F,80,DARK); fill(221,F+1,78,221,F+4,80,W1); fill(221,F+5,77,221,F+5,81,TEAL)
    for z in(77,81): fill(221,F+1,z,221,F+4,z,FRAME)
    text(221+1.06,F+3.55,79.5,'east','BELOW','#8ff0e4',.62); text(221+1.06,F+3.0,79.5,'east','Matter gallery & creature farms','#ffffff',.36); text(221+1.06,F+2.45,79.5,'east','wood · minerals · plants · runes · mob drops','#cfd8dc',.26)
# ------------------------------------------------------------------ creature farms
EN=lambda s:tuple(q+'_enhancement' for q in s.split()); L4=EN('loot loot loot loot'); S3=EN('sword loot loot loot'); V4=EN('speed speed speed speed'); X3=EN('experience experience experience loot'); FR=EN('frog_catalyst_temperate frog_catalyst_cold frog_catalyst_warm speed')
WI=('swamp_farm','witch',['redstone','glowstone_dust','glass_bottle','sugar'],['gunpowder','spider_eye','stick','endrem:witch_pupil'],L4); EV=('monster_plains_cave_farm','evoker',['emerald'],['totem_of_undying','endrem:magical_eye'],S3); SU=('nether_wastes_farm','adventurez:summoner',['diamond'],['diamond','book'],L4); PB=('nether_wastes_farm','adventurez:piglin_beast',['gold_ingot'],['netherite_scrap','adventurez:piglin_flag'],L4); IG=('iron_golem_farm','iron_golem',['iron_ingot'],['poppy','iron_ingot'],L4)
NORTH=[WI]*8+[PB]*2+[SU]*4+[EV,('nether_fortress_farm','magma_cube',['ochre_froglight','verdant_froglight','pearlescent_froglight','magma_cream'],['magma_cream'],FR)]
SOUTH=[IG,IG,('swamp_farm','slime',['slime_ball'],['slime_ball'],L4),('nether_fortress_farm','blaze',['blaze_rod'],['blaze_rod'],S3),EV,('nether_fortress_farm','wither',['nether_star','wither_rose'],['endrem:wither_eye'],V4),('end_farm','ender_dragon',['dragon_breath','nether_star'],['elytra','dragon_egg'],L4),
       ('monster_plains_cave_farm','phantom',['experience_bottle','phantom_membrane'],['feather','bone','gunpowder','phantom_membrane'],X3),('nether_fortress_farm','adventurez:soul_reaper',['wither_skeleton_skull'],['coal','bone'],L4),
       ('ocean_farm','elder_guardian',['prismarine_shard','prismarine_crystals','wet_sponge','tide_armor_trim_smithing_template'],['cod','salmon','endrem:guardian_eye','additionaladditions:trident_shard'],S3),('desert_farm','breeze',['breeze_rod'],['breeze_rod'],S3),
       ('nether_fortress_farm','adventurez:blackstone_golem',['ancient_debris','netherite_scrap','adventurez:gilded_netherite_fragment','adventurez:blackstone_golem_heart'],['blackstone'],L4),('nether_wastes_farm','graveyard:reaper',['soul_sand'],['graveyard:corruption','bone'],L4),
       ('monster_plains_cave_farm','adventurez:amethyst_golem',['amethyst_shard'],['amethyst_shard'],L4),('monster_plains_cave_farm','friendsandfoes:tuff_golem',['tuff'],['tuff'],L4),('monster_plains_cave_farm','warden',['sculk_catalyst'],['sculk_catalyst'],L4)]
RARE={'nether_star','wither_rose','dragon_breath','elytra','dragon_egg','totem_of_undying','wither_skeleton_skull','tide_armor_trim_smithing_template','ancient_debris','netherite_scrap','gilded_netherite_fragment','blackstone_golem_heart','sculk_catalyst','ochre_froglight','verdant_froglight','pearlescent_froglight','experience_bottle','witch_pupil','breeze_rod','magical_eye','wither_eye','guardian_eye','trident_shard','piglin_flag'}
HIGH='{"fabric:attachments":{"toms_storage:block_filter":{pos:@POS@,connected:[@POS@],skip:0b,side:"down",filter:{},priority:"high",keep_last:0b}}}'
FARMS=[]
def shelf_(x,y,z,f,L):
    n=1 if len(L)==1 else 2 if len(L)==2 else 4; q=['{Item:{id:"%s",count:1},Count:%d}'%(farms.mid(i),0 if i.split(':')[-1] in RARE else 64) for i in L]+['{}']*(n-len(L))
    put1(x,y,z,f'storagedrawers:dark_oak_full_drawers_{n}[facing={f}]','{Drawers:[%s],Upgrades:[{Slot:0b,id:"storagedrawers:emerald_storage_upgrade",count:1}],Lock:3b}'%','.join(q))
def row(z,f,L):
    """creature farms in the upper cells, their hoppers and drawers below; returns the cell of the storage connector behind the controller"""
    x=187; dz=1 if f=='south' else -1; back='north' if dz==1 else 'south'; IO='storagedrawers:controller_io'; y=B0
    farms.ctrl(x,y+1,z,f); put1(x,y+2,z,'storagedrawers:dark_oak_trim'); put1(x,y+3,z,CY)
    for i,(farm,mob,a_,b_,enh) in enumerate(L):
        a=x+1+2*i; b=a+1; put1(a,y+1,z,IO); put1(a,y+2,z,f'hopper[enabled=true,facing={back}]'); fixkit.wake(a,y+2,z-dz,'toms_storage:inventory_interface'); farms.mobfarm(a,y+3,z,f,farm,mob,enh); FARMS.append((a,y+3,z,mob))
        shelf_(b,y+1,z,f,a_); shelf_(b,y+2,z,f,b_); put1(b,y+3,z,CY if i<len(L)-1 else f'upgraded-iron-chests:netherite_chest[facing={f},type=single,waterlogged=false]'); text(a+1,y+4.3,z+.5+dz*.56,f,mob.split(':')[-1].replace('_',' ').upper(),'#ffd9a0',.46)
    e=x+2*len(L)+1; text(b+.5,y+3.12,z+.5+dz*.56,f,'RARE LOOT','#ffd76a',.42)
    for q in range(x-1,e+1): put1(q,y+4,z,'polished_blackstone' if q!=b else 'polished_blackstone_slab[type=top,waterlogged=false]')      # no full block above the chest, or its lid stays shut
    for q in(x-1,e):
        for v in range(1,5): put1(q,y+v,z,'gilded_blackstone' if v==4 else 'polished_blackstone')
    c=(x,y+1,z-dz); fixkit.wake(*c,f'toms_storage:inventory_cable_connector[facing={f}]'); fixkit.merge(*c,HIGH); return c
LOW=HIGH.replace('"high"','"lowest"')
def chute():
    """what the creatures drop runs through a small storage net of its own: first into the drawers; what has no drawer (rare weapons, jewellery) into the chest at the end of each row;
    only what no longer fits there into a trash can.  No other net looks into this one, so nothing that is stored elsewhere can ever get into the trash can"""
    y=B0+2; N=[]; C=[]
    for z,dz in((76,1),(82,-1)):
        p,q=z-dz,z-2*dz; f='south' if dz==1 else 'north'; N+=[(x,y,q) for x in range(188,220)]+[(218,y-1,q),(219,y+1,q)]; C+=[((218,y-1,p),f,HIGH),((219,y+1,p),f,None)]
    N+=[(203,v,q) for q in(74,84) for v in(y-1,y-2,y-3)]+[(203,y-3,q) for q in range(75,84)]; C.append(((190,y+1,74),'up',LOW))
    put1(190,y+2,74,'trashcans:item_trash_can[waterlogged=false]'); fixkit.wake(187,y,74,'toms_storage:inventory_connector')
    for c,f,w in C: fixkit.wake(*c,f'toms_storage:inventory_cable_connector[facing={f}]')
    fixkit.tom(N)
    for c,f,w in C:
        if w: fixkit.merge(*c,w)
def trophies():
    """the two chests with rare loot show up in every terminal: painted connectors in the pillars beside them, the cables inside the pillars and over the ceiling"""
    N=[(220,B0+7,76),(220,B0+7,82)]+[(220,B0+8,z) for z in range(76,83)]+[(219,B0+8,78)]+[(220,B0+5,z) for z in range(83,89)]+[(219,B0+5,88)]      # 219/78: below the port of the factory, 219/88: above the end of the main line
    tops=[(220,B0+3,z) for z in(76,82)]; l={c:'{block:%s}'%fixkit.look(c) for c in tops}; fr={(220,B0+v,z):fixkit.look((220,B0+v,z)) for z in(76,82) for v in(4,5,6)}; K='toms_storage:inventory_cable_connector_framed'
    for c in tops: fixkit.wake(*c,K+'[facing=west]',l[c])
    fixkit.tom(N+list(fr),fr)
    for c in tops: fixkit.wake(*c,st(K,facing='west',**{k:v for k,v in fixkit.tomstate(c).items() if k!='west'}),l[c])
    HUB.update(N,fr,tops,[FO.PORT[1]])
HUB=set()          # cells of the big storage that stand before its main line arrives
def views():
    """the big storage looks into the two rows of creature drawers through the last port of each row; it never looks into the supply net, so nothing is counted twice"""
    for z in(76,82): c=(218,B0,z); assert name(get(218,B0+1,z))=='storagedrawers:controller_io'; fixkit.wake(*c,'toms_storage:inventory_cable_connector[facing=up]'); fixkit.merge(*c,HIGH); HUB.add(c)
# ------------------------------------------------------------------ hall: doors, boards, showroom
def doors():
    """the way in from the south, between the two halves of the last wall of machines"""
    for x in range(188,193):
        for y in range(F+1,F+5):
            for z in(89,90): put1(x,y,z,'air')
        for z in range(86,91): put1(x,F,z,P_(x,F,z))
    for x in(187,193):
        for y in range(F+1,F+6):
            for z in(89,90): put1(x,y,z,HAZ if z==90 else FRAME)
            for z in(87,88): put1(x,y,z,W1(x,y,z) if y<F+5 else TEAL)
    for x in range(187,194): put1(x,F+5,90,HAZ); put1(x,F+5,89,FRAME); put1(x,F+6,90,TEAL)
    for x in(188,190,192): put1(x,F+5,89,CY)
    for x in range(188,193): 
        for z in(87,88): put1(x,F+5,z,GL)
    text(190.5,F+6.95,91.08,'south','AUTOFORGE','#8ff0e4',2.2); text(190.5,F+6.35,91.08,'south','everything makes itself: power, water and matter go in, quantum gear comes out','#ffffff',.55)
def cover(x,y,z,s):
    """a block of the wall.  Where a storage cable runs, the cable takes the look of that block instead"""
    import d_trunk as TR
    if name(get(x,y,z)) in('toms_storage:inventory_cable','toms_storage:inventory_cable_framed'): fixkit.tom([(x,y,z)],{(x,y,z):TR.data(s if isinstance(s,str) else kit.S[s])})
    else: put1(x,y,z,s)
def boards():
    """names over the groups of machines; cover over the cables between walls 2 and 3"""
    for x in range(160,221):
        if x!=190: put1(x,F+3,79,DARK)
        put1(x,F+4,79,CY if x%6==4 else DARK)
        for z in(78,80): put1(x,F+4,z,W1(x,F+4,z))
    for a,b in((157,186),(194,223)):
        for x in range(a,b+1): cover(x,F+4,86,W1(x,F+4,86)); cover(x,F+4,87,CY if x%6==4 else DARK); put1(x,F+3,87,DARK) if get(x,F+3,87)==0 else None
    pos={q['id']:q['p'] for q in FO.MACH}
    def cap(ids,t,z,f,y=F+4.32,col='#8ff0e4',s=.62,sub=None):
        X=[pos[i][0] for i in ids if i in pos]; x=(min(X)+max(X))/2+.5; zz=z+.5+(.56 if f=='south' else -.56); text(x,y,zz,f,t,col,s); text(x,y-.22,zz,f,sub,'#ffffff',.3) if sub else None
    G2=[('raw_tin clay_ball','CRUSHING & PULP'),('rubber invar_ingot','SMELTING & ALLOYS'),('copper_plate magnalium_plate','PLATES'),]
    def rng(L): return [c.id for c in L]
    W2=rng(FO.W2); A=rng(FO.W3a); B_=rng(FO.W3b); C_=rng(FO.W4a); D_=rng(FO.W4b)
    kind=lambda L,*k:[i for i in L if FO.C[i].kind in k]
    x_=lambda L:[pos[i][0] for i in L if i in pos]
    groups=[]
    # wall 2: by kind of machine, neighbours of one kind form a group
    run=[]; 
    for i in sorted((i for i in W2 if i in pos),key=lambda i:pos[i][0]):
        k={'G':'GRINDING','C':'COMPRESSING','F':'SMELTING','A':'ALLOYS','X':'EXTRACTING','E':'ELECTROLYSIS','Z':'CENTRIFUGES','R':'CHEMISTRY','T':'CRAFTING','M':'ASSEMBLY','S':'CANNING','N':'FREEZING','Q':'CRUSHING','L':'WIRE'}.get(FO.C[i].kind,'')
        if run and run[-1][0]==k: run[-1][1].append(i)
        else: run.append([k,[i]])
    for k,L in run:
        if len(L)>=3 and k: cap(L,k,78,'north'); groups.append((k,len(L)))
    cap(A,'CIRCUITS & CRYSTALS',80,'south'); cap(B_,'FRAMES, SHIELDS & PARTS',80,'south'); cap(C_[:9],'TOOLS',86,'north',sub='drills, chainsaws, omni tool, rock cutter, nanosaber'); cap(C_[9:],'NANO ARMOUR',86,'north'); cap(D_[:4],'QUANTUM ARMOUR',86,'north'); cap(D_[4:],'SOLAR · IDSU · TESSERACT',86,'north')
    a,b=FO.MARK['import']; text((a+b)/2+.5,F+4.32,85.94,'north','FROM THE CREATURE FARMS','#ffd9a0',.55)
    a,b=FO.MARK['halls']; text((a+b)/2+.5,F+4.32,85.94,'north','FOR THE OLDER HALLS','#8ff0e4',.55)
    text(161.5,F+6.6,73.06,'south','MATTER FROM NOTHING','#8ff0e4',.8); text(161.5,F+6.2,73.06,'south','water > snow > scrap > UU matter','#ffffff',.42)
    print('boards',groups)
def showroom():
    """the finished gear on stands, and a terminal of the big storage"""
    for x in range(224,233):
        for z in range(86,89): put1(x,F,z,'white_concrete' if (x+z)%2 else 'light_gray_concrete')
        put1(x,F+4,88,TEAL)
    for k,(a,m) in enumerate((('techreborn:quantum','techreborn:nanosaber'),('techreborn:nano','techreborn:industrial_drill'))):
        x=230+0*k if 0 else 229+2*k; put1(x,F+1,87,'smooth_quartz'); stand(x,F+2,87,'north',a,m)
    text(230.5,F+4.32,87.94,'north','QUANTUM · NANO','#8ff0e4',.5)
    put1(226,F+1,88,W1(226,F+1,88)); put1(226,F+2,88,'toms_storage:crafting_terminal[facing=south,pos=center]'); put1(226,F+3,88,CY)
    for x in(225,227): [put1(x,y,88,W1(x,y,88)) for y in(F+1,F+2,F+3)]
    text(226.5,F+3.86,87.94,'north','THE WHOLE STORAGE','#ffd76a',.36)
# ------------------------------------------------------------------ way in from the reactor works
BR=dict(deck=Mix(('light_gray_concrete',3),('polished_andesite',2),seed=3),edge='white_concrete',under=Mix(('gray_concrete',3),('polished_deepslate',1),seed=4),rail='iron_bars',slab='polished_andesite_slab',eslab='smooth_quartz_slab')
def topof(x,z,lo=140,hi=158):
    for y in range(hi,lo-1,-1):
        i=get(x,y,z)
        if i and B.get(name(i),{}).get('full') and not any(q in name(i) for q in('leaves','log','wood')): return y
def ways(I):
    path(I,[(190,91),(190,95),(190,100)],2.4,P_,ED,n=8)
    path(I,[(154,78),(150,79),(148,84),(153,92),(166,94),(180,94),(190,94),(204,94),(222,94),(236,92),(242,82),(240,72)],1.7,P_,ED,n=10,lamps=lampost,every=15)
    path(I,[(154,78),(150,76),(149,70),(154,64),(168,62),(186,61.5),(206,61.5),(224,62.5),(238,66),(240,72)],1.5,P_,ED,n=10,lamps=lampost,every=15)
    fill(153,F,74,155,F,82,P_)
    s=max(z for z in range(90,103) if topof(190,z,F-4,F+2) is not None and all(topof(190,q,F-4,F+2) is not None for q in range(90,z+1))); n=min(z for z in range(s+2,120) if topof(190,z,146,154) is not None and topof(189,z,146,154) is not None and topof(191,z,146,154) is not None)
    a,b=topof(190,s-1,F-4,F+2),topof(190,n+1,146,154); print('bridge z',s-1,'..',n+1,'heights',a,b); bridge((190,a+1,s-1),(190,b+1,n+1),4,BR,rise=max(0,min(1.,(n+2-s)*.09)),step=5,thin=.7); return n+1,b
def garden(I):
    R=random.Random(9); sp=[]
    for _ in range(700):
        x,z=R.uniform(143,247),R.uniform(59,98)
        if not I.on(x,z) or 152<x<237 and 64<z<93: continue
        i,j=I.i(x,z)
        if I.f[i,j]<.045 or I.path[max(0,i-1):i+2,max(0,j-1):j+2].any() or any(math.hypot(x-p,z-w)<5.5 for p,w in sp): continue
        y=I.h(x,z)
        if any(get(x+dx,y+k,z+dz) for dx in(-2,0,2) for dz in(-2,0,2) for k in(1,3,6)): continue
        sp.append((x,z)); tree(round(x),y+1,round(z),h=R.uniform(5.5,8.5),crown=R.uniform(2.2,3.1),wood='birch_wood',leaf=Mix(('birch_leaves[persistent=true]',3),('azalea_leaves[persistent=true]',1),seed=len(sp)),seed=len(sp)+40,trunk=.7,branches=4)
        if len(sp)>13: break
    scatter(I,MEADOW,.3,sc=9,seed=6,where=lambda X,Z:~((X>=153)&(X<=236)&(Z>=64)&(Z<=92))); print('trees',len(sp))
# ------------------------------------------------------------------ the lines of the storage
def join(cc):
    """supply net: the connectors of the two farm rows, the row of import hoppers, the beam to the second fusion reactor"""
    a,b=cc; N=[(187,B0,75)]+[(187,B0-1,z) for z in range(75,89)]+[(187,B0,83)]+[(x,B0-1,88) for x in range(188,217)]+[(216,y,88) for y in range(B0,F+5)]+[(217,F+4,88)]
    for c in[(216,F+5,88),(216,F+6,88)]: BEAM[c]='minecraft:white_concrete'
    for x in range(216,228): BEAM[(x,F+6,89)]=kit.S[get(x,F+6,89)]
    for z in range(88,76,-1): BEAM[(FX,FY+1,z)]=IRON
    BEAM[(FX,FY,FZ-2)]=BEAM[(FX,FY,FZ+2)]=IRON; return N+list(BEAM)
FX,FY,FZ=227,F+5,79; IRON='rechiseled:iron_block_reinforced'; BEAM={}
def fusion2():
    """a second, small fusion reactor over the stairs: helium-3 of the big one and deuterium of the factory become the helium plasma that the plasma generator burns"""
    import d_trunk as TR
    x,y,z=FX,FY,FZ; n=0
    for a in range(-3,4):
        for b in range(-3,4):
            if abs(3-math.hypot(a,b))<.3: put1(x+a,y,z+b,'techreborn:fusion_coil'); n+=1
    assert n==16; fixkit.tom(list(BEAM),{c:TR.data(s) for c,s in BEAM.items()})
    for q in range(68,77): put1(x,y+1,q,IRON)
    for q in(224,225,228,229,230): put1(q,y+1,z,IRON)
    tr(x,y,z,'south','fusion_control_computer',60000000,((0,'techreborn:helium3_cell',16),(1,'techreborn:deuterium_cell',16)),{0:{'north':'in'},1:{'south':'in'},2:{'west':'out'}},3,'size:6')
    intake(x,y,z-1,'techreborn:helium3_cell','south'); intake(x,y,z+1,'techreborn:deuterium_cell','north'); su(x+1,y,z,'west'); put1(x,y-1,z,CY)
    put1(x-1,y,z,'storagedrawers:pale_oak_full_drawers_1[facing=west]','{Drawers:[{Item:{id:"techreborn:heliumplasma_cell",count:1},Count:0}],Upgrades:[{Slot:0b,id:"storagedrawers:iron_storage_upgrade",count:1}],Lock:3b}')
    c=(x-1,y+1,z); fixkit.wake(*c,'toms_storage:inventory_cable_connector[facing=down]'); fixkit.resee((x,y+1,z)); fixkit.wake(*c,st('toms_storage:inventory_cable_connector',facing='down',**{k:v for k,v in fixkit.tomstate(c).items() if k!='down'}))
    for f,a,b in(('south',.5,4.06),('north',.5,-3.06),('east',4.06,.5),('west',-3.06,.5)): text(x+a,y+.42,z+b,f,'FUSION II','#8ff0ff',.62); text(x+a,y+.14,z+b,f,'helium-3 + deuterium = helium plasma','#ffffff',.27)
IC=(217,144,88)
def supply():
    """the main line of the storage: from the reactor works over the bridge to the factory and to the terminal in the hall"""
    import d_trunk as TR
    TR.T_=TR.table(); fixkit.wake(*IC,'toms_storage:inventory_connector'); fixkit.resee((216,144,88)); views()
    y0,y1=120,170; hub=hubcells(); own={c for c in alltoms() if c not in hub and c not in HUB}
    for tgt in((219,144,88),(226,F+2,89),(218,B0-1,76),(218,B0-1,82)):
        cost,hid=TR.costs(y0,y1); ny,nz,nx=cost.shape; idx=lambda c:((c[1]-y0)*nz+(c[2]+248))*nx+(c[0]+272)
        for x,y,z in own|{IC}:                              # never beside another net
            for d in((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
                if y0<=y+d[1]<y1: cost[y+d[1]-y0,z+d[2]+248,x+d[0]+272]=0
        for x,y,z in FO.GROUP: 
            if y0<=y<y1: cost[y-y0,z+248,x+272]=0
        cost[tgt[1]-y0,tgt[2]+248,tgt[0]+272]=2; src=np.array([idx(c) for c in hub if y0<=c[1]<y1],np.uint32); t=np.zeros(ny*nz*nx,np.uint8); t[idx(tgt)]=1; out=np.zeros(20000,np.uint32); tot=ctypes.c_int64()
        n=TR.LIB.route(cost.ctypes.data,ny,nz,nx,src.ctypes.data,len(src),t.ctypes.data,out.ctypes.data,len(out),ctypes.byref(tot)); assert n>0,('no way',tgt)
        W=[(int(q%nx)-272,int(q//(nx*nz))+y0,int(q//nx%nz)-248) for q in out[:n]]; new=[c for c in W if c not in hub]; fr={}; vis=0
        for c in new:
            i=get(*c)
            if i: fr[c]=fixkit.look(c); vis+=not hid[c[1]-y0,c[2]+248,c[0]+272]
            else: 
                l=TR.near(c); fr[c]=TR.data(l) if l else fixkit.look((190,F,95))
        print('storage line',len(new),'cells, seen',vis,'in the air',sum(not get(*c) for c in new),'price',tot.value,'from',W[-1],'to',W[0]); fixkit.tom(new,fr); hub|=set(new); LINE.append(new)
LINE=[]
def alltoms():
    T_=[i for i,s in enumerate(kit.S) if s.startswith('toms_storage:') and any(q in s for q in('cable','inventory_connector','terminal','interface','proxy','emitter','hopper'))]
    return {(int(x)-HX,int(y)+Y0,int(z)-HZ) for y,z,x in np.argwhere(np.isin(kit.V,np.array(T_,kit.V.dtype)))}
def hubcells():
    import d_trunk as TR
    T_=[i for i,s in enumerate(kit.S) if s.startswith('toms_storage:inventory_cable') and 'connector' not in s]; C={(int(x)-HX,int(y)+Y0,int(z)-HZ) for y,z,x in np.argwhere(np.isin(kit.V,np.array(T_,kit.V.dtype)))}
    g=next(g for g in TR.comps(C) if (60,139,-30) in g); print('main line of the storage',len(g),'cables'); return g
def build(parts='all'):
    I=island(); hall(X0,F,ZM,'west',11,78,accent=TEAL); vault(); stairs(); doors()
    a=row(82,'north',NORTH); b=row(76,'south',SOUTH); chute(); r=FO.build(out=join((a,b))); trophies(); boards(); fusion2(); showroom(); n=ways(I); garden(I); supply(); fixkit.pulse(); I.rocks(5,seed=3) if 0 else None
    print('farms',len(FARMS),'hoppers in the net',len(FO.NET)); FO.expo('../out/auto_forge.json'); json.dump(dict(farms=[[*q[:3],q[3],dz] for q,dz in zip(FARMS,['north']*len(NORTH)+['south']*len(SOUTH))],link=[*IC,*FO.PORT[1]],depot={i:list(p) for i,p in FO.DEP.items()}),open('../out/auto_farms.json','w')); return I
