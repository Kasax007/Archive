"""Last additions: the walk of chapters in the covered walks of the citadel, the trinket cabinet in the jewel room and the sleigh over the winter market"""
import math
import kit
from kit import *
from rooms import frame, text
from d_citadel import CX, CZ, PL
from d_inside import TW
Q='questsicons:'
# (where in the story, title, icon, quests)
CH=[('Prologue','A Strange Dream',Q+'icon_moon',16),('Chapter 1','The Settler',Q+'icon_house',18),('Chapter 2','Into the Deep',Q+'icon_pickaxe',23),('Chapter 3','Sparks of Industry',Q+'icon_gear',41),('Chapter 4','Paths of Power',Q+'icon_magic',23),('Chapter 5','Through the Fire',Q+'quest_portal_two',16),
    ('Chapter 6','The Endless Sea',Q+'icon_raft',86),('Chapter 7','The End of the Dream',Q+'end_lock',31),('Epilogue','Lucid Dreamer',Q+'icon_trophy',19),('Side story','Kitchen & Farm',Q+'icon_food',18),('Side story','Croptopia','croptopia:tomato',16),('Side story','Island Life','raft:thatch_parasol',27),
    ('Side story','Energized Power','energizedpower:basic_machine_frame',20),('Side story','RFTools','rftoolsbase:smartwrench',26),('Side story','RFTools: Utility','rftoolsutility:screen',30),('Side story','RFTools: Builder & Control','rftoolsbuilder:builder',30),('Side story','RFTools: Dimensions','rftoolsdim:dimension_builder',21),('Side story','Quality of Life','upgraded-iron-chests:diamond_chest',46),
    ('Side story',"Builder's Dream",Q+'icon_house',20),('Side story',"Explorer's Atlas",Q+'icon_map',22),('Side story','Creatures & Companions',Q+'icon_heart',24),('Side story','Tamacraft','tamacraft:tamacraft_heart',27)]
def named(t): return ',components:{"minecraft:custom_name":{text:"%s",color:"#ffd76a",italic:0b}}'%t
def chapters():
    """24 glowing frames in the four covered walks: one for every chapter of the quest book, first the story, then the side stories"""
    total=sum(c[3] for c in CH); assert len(CH)==22 and total==600,(len(CH),total)
    L=CH+[('Side stories','Side by side with the story',Q+'icon_heart',None),('The whole book','%d quests in %d chapters'%(total,len(CH)),'questsicons:dream_star',None)]; L=iter(L)
    for name_,sx,sz,sub in(('NW',-1,-1,'Prologue to chapter 5'),('NE',1,-1,'The end of the story, food and islands'),('SE',1,1,'Machines and helpers'),('SW',-1,1,'Building, travelling, friends')):
        x=CX+22*sx; zw=CZ+9*sz; inside='south' if sz<0 else 'north'; q=.03 if sz<0 else -.03
        z=zw-sz+(1 if sz<0 else 0)+q; text(x+.5,PL+5.42,z,inside,'Walk of Chapters','#ffd76a',.62); text(x+.5,PL+5.2,z,inside,sub,'#ffffff',.36,bold=False)
        for i in(3,5,7):
            for u,f in((-1,'east'),(1,'west')):
                a,t,icon,n=next(L); c=zw+sz*(i-1); b=get(x+2*u,PL+3,c)
                assert b and B[name(b)]['full'],('no wall for a chapter',x+2*u,PL+3,c,name(b) if b else None)
                put1(x+u,PL+3,c,'air'); frame(x+u,PL+3,c,f,icon,extra=named((a+': ' if a.startswith(('Pro','Cha','Epi')) else '')+t)); X=x+u+(.03 if u<0 else .97)
                text(X,PL+3.02,c+.5,f,t,'#ffd76a',.34); text(X,PL+2.9,c+.5,f,a if n is None else '%s, %d quests'%(a,n),'#ffffff',.24,bold=False)
    return len(CH)
# the four hourglasses stay out: they are switched off in the pack
TRINKETS='''missing_page reverse_card experience_battery broken_ankh experience_magnet broken_magnet super_magnet what_magnet callus speed_force vampire_blood lucky_rock puffer_fish_liver rage_mind tick blindfold explosion_proof_jacket
    cracked_crown ghast_eye wooden_stick blaze_nucleus ice_cube sigil_of_baphomet creeper_sense fertilizer tear_of_the_sea gills amphibious_hands true_heart_of_the_sea moon_stone sleeping_pills gods_crown dubious_dust glowing_dust
    ultimate_dust nelumbo dark_nelumbo ethereal_wings spider_legs reforger electric_paddle fractured_nullstone miners_soul pocket_lightning_rod fragile_cloud scarab_amulet mysterious_trinket unknown_fragment fate_emerald light_gloves
    dragons_eye four_leaf_clover shrinking_veil titans_mark woundbearer resonant_heart dying_star trinket_bundle lunar_crest eclipse_ashes parasite_hive'''.split()
def cabinet():
    """two rows of glowing frames round the jewel room at the top of the north-east tower; whoever looks at a trinket reads its name"""
    cx,cz=TW['NE']; y=PL+38; cells={}
    for z in range(cz-6,cz+7):
        for x in range(cx-6,cx+7):
            if math.hypot(x-cx,z-cz)>6.9: continue
            for f,(a,b) in D4.items():
                if math.hypot(x-a-cx,z-b-cz)<=5.9: continue
                w=[get(x-a,y+v,z-b) for v in(3,4)]
                if all(w) and all(B[name(k)]['full'] and 'glass' not in name(k) for k in w) and all(get(x,y+v,z)==0 for v in(3,4)) and (x,z) not in cells: cells[x,z]=f
    order=sorted(cells,key=lambda c:math.atan2(c[0]-cx,-(c[1]-cz))%(2*math.pi)); T=TRINKETS; assert len(T)==61 and len(order)*2>=61,(len(T),len(order))
    k=0
    for x,z in order:
        for v in(4,3):
            if k<len(T): frame(x,y+v,z,cells[x,z],'nameless_trinkets:'+T[k]); k+=1
    text(cx+.5,y+5.35,cz-6+.03,'south','Cabinet of Curiosities','#ffd76a',.62); text(cx+.5,y+5.13,cz-6+.03,'south','61 trinkets. Look at one to read its name','#ffffff',.36,bold=False)
    text(cx+.5,y+5.35,cz+7-.03,'north','Cabinet of Curiosities','#ffd76a',.62)
    return k
# ---- the sleigh: model coordinates u = forward (to the east), v = up, w = across
def deer(px,py,pz,red=False):
    """a leaping reindeer, two blocks wide; px/py/pz = lower rear corner of its body"""
    S=lambda u,v,w,b: put1(px+u,py+v,pz+w,b)
    fur='stripped_spruce_wood[axis=x]'; dark='brown_terracotta'; leg='mud_brick_wall'; ant='birch_fence'
    for w in(0,1):
        o=-1 if w==0 else 1
        for u in range(5): S(u,0,w,'smooth_sandstone' if u in(1,2,3) else fur); S(u,1,w,fur)
        S(-1,1,w,'white_wool'); S(5,1,w,fur); S(4,2,w,'magic_vibe_decorations:citrine_crystal_lamp'); S(5,2,w,fur); S(5,3,w,fur)
        for u,v,b in((5,4,fur),(6,4,fur),(6,3,fur),(7,3,'stripped_oak_wood[axis=x]'),(5,5,dark),(6,5,fur)): S(u,v,w,b)
        S(8,3,w,'mcwlights:red_paper_lamp[lit=true]' if red else 'black_concrete')
        S(6,4,w+o,'polished_blackstone_button[face=wall,facing=%s]'%('north' if o<0 else 'south'))
        for u in(1,2,3): S(u,2,w,'yellow_carpet' if u==2 else 'red_carpet')
        # legs: the front ones reach forward, the hind ones push back
        for u,v in((4,-1),(5,-1),(6,-2),(0,-1),(-1,-2),(-2,-2)): S(u,v,w,leg)
        S(5,6,w,ant)
        for u,v in((5,6),(5,7),(4,7),(5,8),(6,8)): S(u,v,w+o,ant)
def sleigh():
    """Father Christmas over the market: a sleigh full of presents behind nine reindeer, climbing to the east"""
    X0,Y0,Z0=42,205,-164; S=lambda u,v,w,b,be=None: put1(X0+u,Y0+v,Z0+w,b,be)
    RED,CANE,GO,WH,BK='red_concrete','mcwholidays:red_candy_cane_block','gold_block','white_wool','black_concrete'; YC='mcwholidays:yellow_candy_cane_block'
    for w in(-4,3):             # runners with their curl
        for u in range(-1,13): S(u,0,w,GO)
        for u,v in((13,1),(14,2),(14,3),(13,4),(12,4)): S(u,v,w,GO)
        for u in(1,6,11): S(u,1,w,YC)
    # body: high behind, low in the middle, curved up in front
    prof={0:7,1:7,2:6,3:5,4:4,5:4,6:4,7:4,8:4,9:5,10:6,11:7}
    for u,h in prof.items():
        for w in range(-4,4):
            side=w in(-4,3); S(u,2,w,RED if side else 'dark_oak_planks')
            if side or u in(0,11):
                for v in range(3,h+1): S(u,v,w,CANE if v==3 else RED)
                S(u,h+1,w,GO)
    for w in(-1,0):             # a golden star on the back
        for v in(5,6): S(-1,v,w,YC)
        S(-1,7,w,'end_rod[facing=up]'); S(-1,4,w,'end_rod[facing=down]')
    for w,f in((-2,'north'),(1,'south')): S(-1,5,w,'end_rod[facing=%s]'%f); S(-1,6,w,'end_rod[facing=%s]'%f)
    for u in(0,11):
        for w in(-4,3): S(u,9,w,'lantern[hanging=false]')
    # the sack and its presents
    for u in range(1,6):
        for w in range(-3,3):
            for v in range(3,11):
                r=math.hypot(u-2.5,(w+.5)*.85,(v-5.5)*.62)
                if r<=2.35: S(u,v,w,'brown_wool' if r>1.2 or v>7 else 'glowstone')
    for u,w,b in((1,-2,'big_green_present'),(1,1,'big_blue_present'),(2,-1,'big_red_present'),(2,0,'big_yellow_present'),(3,-2,'big_purple_present'),(3,1,'big_green_present'),(4,-1,'big_blue_present'),(4,0,'big_red_present')):
        v=next((v for v in range(12,2,-1) if get(X0+u,Y0+v,Z0+w)),2); S(u,v+1,w,'mcwholidays:%s[facing=%s]'%(b,'south' if w>=0 else 'north'))
    # the driver on his bench
    for w in range(-3,3):
        for u in(6,7): S(u,3,w,'dark_oak_planks'); S(u,4,w,'purple_wool')
    for w in(-1,0):
        for u,v,b in((6,5,RED),(7,5,RED),(8,5,RED),(9,3,BK),(9,4,BK),(9,5,BK),(6,6,BK),(7,6,GO),(6,7,RED),(7,7,WH),(6,8,WH),(7,8,WH),(6,9,WH),(7,9,'white_terracotta'),(6,10,WH),(7,10,WH),(6,11,RED),(7,11,RED),(6,12,RED),(5,12,RED),(5,11,WH),(8,9,'polished_blackstone_button[face=wall,facing=east]')): S(u,v,w,b)
    for w in(-2,1):
        for u,v,b in((6,7,RED),(7,7,RED),(8,7,RED),(8,6,RED),(9,6,WH),(10,6,'additionallanterns:gold_chain[axis=x]')): S(u,v,w,b)
    # the team: four pairs and the one with the red nose, each two blocks higher than the one behind; reins of gold between them
    for k in range(4):
        for w in(-3,1): deer(X0+19+10*k,Y0+4+2*k,Z0+w)
    deer(X0+19+40,Y0+12,Z0-1,red=True)
    for u in range(12,58):
        y=Y0+5+2*max(0,min(4,(u-17)//10))
        for w in(-1,0):
            if get(X0+u,y,Z0+w)==0: put1(X0+u,y,Z0+w,'additionallanterns:gold_chain[axis=x]')
    n=0                         # star dust behind the sleigh
    for i in range(170):
        t=rnd(i,1,1,71)**1.35; r=.7+t*4.2; a=rnd(i,2,1,71)*2*math.pi; q=r*rnd(i,3,1,71)**.5; c=(round(X0-3-t*24),round(Y0+2.5-t*t*13+q*math.sin(a)),round(Z0-.5+q*math.cos(a)*1.2))
        if any(get(c[0]+d,c[1]+e,c[2]+g) for d in(-1,0,1) for e in(-1,0,1) for g in(-1,0,1)): continue
        put1(*c,'end_rod[facing=%s]'%('up','down','north','south','east','west')[int(rnd(i,4,1,71)*6)]); n+=1
    return n
def build(load=True):
    a=chapters(); b=cabinet(); c=sleigh(); print('chapters',a,'trinkets',b,'star dust',c,flush=True)
