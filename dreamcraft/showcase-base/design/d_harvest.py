"""Harvest Haven at work: creature farms in the barn, field robots with harvest shelves, the lit greenhouse"""
import math, json
import numpy as np
import kit
from kit import *; from arch import *; from rooms import *; from tech import *; from farms import *
import d_vault as VA
_I=set(json.load(open(BASE+'/items.json')))
def ok(L):
    bad=[i for i in L if mid(i) not in _I]
    if bad: print('unknown items',bad)
    return [i for i in L if mid(i) in _I]
P_=json.load(open(BASE+'/private.json')); OWNER=P_.get('owner','00000000-0000-0000-0000-000000000000')
def node(x,y,z,f): put1(x,y,z,f'techreborn:interdimensional_su[facing={f}]' if 'facing' in B['techreborn:interdimensional_su']['p'] else 'techreborn:interdimensional_su','{ownerUdid:"%s"}'%OWNER)
SPD=('speed_enhancement',)*3
def barn():
    y=146; W='spruce_planks'
    # the farms on the north side, back wall behind them
    fill(68,y+1,153,84,y+5,153,'stripped_spruce_wood[axis=x]'); L=[('animal_plains_farm','cow',['beef','leather'],SPD+('knife_enhancement',)),('animal_plains_farm','sheep',['mutton','white_wool'],SPD+('sheep_enhancement',)),('animal_plains_farm','pig',['porkchop'],SPD+('knife_enhancement',)),
       ('animal_plains_farm','chicken',['chicken','feather','egg'],SPD+('egg_collector_enhancement',)),('desert_farm','rabbit',['rabbit','rabbit_hide','rabbit_foot'],SPD+('luck_enhancement',)),('bee_hive_farm','bee',['honeycomb','honey_bottle'],SPD+('honey_extractor_enhancement',)),('jungle_farm','panda',['bamboo'],SPD+('luck_enhancement',))]
    bad=[e for q in L for e in q[3] if 'easy_mob_farm:'+e not in _I]
    if bad: print('unknown enhancements',sorted(set(bad)),[i for i in _I if i.startswith('easy_mob_farm:') and 'enhance' in i or 'extractor' in i and 'easy' in i][:20])
    L=[(a,b,ok(c),tuple(e for e in d if 'easy_mob_farm:'+e in _I)) for a,b,c,d in L]
    c=farmrow(69,y,154,'south','east',L,wood='oak',lamp='shroomlight',top='stripped_spruce_wood[axis=x]',post='stripped_dark_oak_log[axis=y]')
    text(76.5,y+6.1,154.56,'south','HARVEST HAVEN LIVESTOCK','#ffe9a8',1.2)
    # stalls on the south side with a few animals
    for k,(x0,mob,n) in enumerate(((68,'cow',2),(73,'sheep',2),(78,'pig',2),(83,'horse',1))):
        for z in range(163,168): put1(x0+4,y+1,z,'spruce_fence')
        for x in range(x0,x0+5): put1(x,y+1,163,'spruce_fence_gate[facing=north]' if x==x0+2 else 'spruce_fence')
        for x in range(x0,x0+4):
            for z in range(164,168): put1(x,y,z,'hay_block[axis=y]' if (x*3+z)%5==0 else 'packed_mud'); 
        put1(x0,y+1,167,'hay_block[axis=x]'); put1(x0+1,y+1,167,'water_cauldron[level=3]'); put1(x0,y+2,167,'hay_block[axis=z]' if k%2 else 'air')
        for q in range(n): ent('minecraft:'+mob,x0+1.5+q,y+1,165.5,'{Tags:["dcbase"],PersistenceRequired:1b}' if mob!='sheep' else '{Tags:["dcbase"],PersistenceRequired:1b,Color:%db}'%(0 if q else 6))
    for x in range(69,89,5):
        for z in(156,164): put1(x,y+7,z,'lantern[hanging=true]') if get(x,y+8,z) else (put1(x,y+10,z,'iron_chain[axis=y]'),put1(x,y+9,z,'iron_chain[axis=y]'),put1(x,y+8,z,'iron_chain[axis=y]'),put1(x,y+7,z,'lantern[hanging=true]'))
    for x,z in((88,154),(88,155),(87,154),(88,166),(88,165)): put1(x,y+1,z,'hay_block[axis=y]')
    put1(88,y+2,154,'hay_block[axis=x]'); put1(88,y+2,166,'barrel[facing=west]'); return c
def fields():
    out=[]; R=(None,'spruce_slab[type=bottom]')
    A=ok(['wheat','wheat_seeds','farmersdelight:cabbage','farmersdelight:cabbage_seeds','carrot','croptopia:corn','croptopia:corn_seed','potato','farmersdelight:onion','poisonous_potato'])
    for x in(12,21): out.append(robot(x,148,166,'south',A,roof=R))
    C=ok(['croptopia:strawberry','croptopia:strawberry_seed','croptopia:pepper','croptopia:pepper_seed','croptopia:eggplant','croptopia:eggplant_seed','beetroot','beetroot_seeds','croptopia:lettuce','croptopia:lettuce_seed','rusticdelight:bell_pepper_green','rusticdelight:bell_pepper_seeds'])
    for z in(174,183): out.append(robot(10,150,z,'east',C,roof=R))
    D=ok(['rusticdelight:cotton_boll','rusticdelight:cotton_seeds','croptopia:tomato','croptopia:tomato_seed','croptopia:broccoli','croptopia:broccoli_seed','croptopia:blueberry','croptopia:blueberry_seed','croptopia:sweetpotato','croptopia:sweetpotato_seed','croptopia:pineapple','croptopia:pineapple_seed'])
    for z in(203,209): out.append(robot(47,146,z,'east',D,roof=R))
    E=ok(['wheat','wheat_seeds','croptopia:barley','croptopia:barley_seed','croptopia:oat','croptopia:oat_seed'])
    for z in(200,206): out.append(robot(52,146,z,'west',E,roof=R))
    return out
def dome():
    """greenhouse: one nine by nine bed with nine lamps, harvested and boosted by the controller"""
    y=147; X,Z=79,186; EXO=['croptopia:coffee_crop','croptopia:vanilla_crop','croptopia:pineapple_crop','croptopia:tea_crop','croptopia:ginger_crop','croptopia:turmeric_crop','croptopia:kiwi_crop','ubesdelight:lemongrass_stalk_crop','ubesdelight:ube_crop']
    fill(77,y+1,180,93,y+4,192,'air'); fill(77,y,180,93,y,192,'spruce_planks')
    for x in range(X,X+11):
        for z in range(Z-5,Z+6):
            e=x in(X,X+10) or z in(Z-5,Z+5); 
            if e: put1(x,y,z,'bricks')
            else: put1(x,y,z,'water[level=0]' if (x-X-5)==0 and (z-Z)==0 else 'farmland[moisture=7]'); put1(x,y-1,z,'dirt'); (put1(x,y+1,z,f'{EXO[z-Z+4]}[age={(x*7+z*5)%(1+max(int(q) for q in B[EXO[z-Z+4]]['p']['age']))}]') if (x-X-5,z-Z)!=(0,0) else put1(x,y+1,z,'lily_pad'))
    # the narrow beds along the glass get their water from under the walk
    for x in(81,88):
        for z in(180,192): put1(x,y,z,'spruce_slab[type=top,waterlogged=true]')
    C=ok(['croptopia:coffee_beans','croptopia:coffee_seed','croptopia:vanilla','croptopia:vanilla_seeds','croptopia:pineapple','croptopia:pineapple_seed','croptopia:tea_leaves','croptopia:tea_seed','croptopia:ginger','croptopia:ginger_seed','croptopia:turmeric','croptopia:turmeric_seed','croptopia:kiwi','croptopia:kiwi_seed','ubesdelight:lemongrass','ubesdelight:lemongrass_seeds','ubesdelight:ube','ubesdelight:garlic'])
    c=robot(X,y+1,Z,'west',C,panel='industrial_solar_panel',roof=(None,'spruce_slab[type=bottom]'))
    for i in(2,5,8):
        for j in(-3,0,3): put1(X+i,y+4,Z+j,'techreborn:lamp_led[active=false,facing=down]'); wire('insulated_copper',(X+i,y+5,Z+j))
        wire('insulated_copper',(X+i,y+5,Z-3),(X+i,y+5,Z+3))
    wire('insulated_copper',(X+2,y+5,Z),(X+13,y+5,Z),(X+13,y+2,Z)); node(X+13,y+1,Z,'up'); put1(X+13,y,Z,'techreborn:basic_machine_casing')
    # feed the controller from the same line, down along its back is the bed: use the panel's side
    wire('insulated_copper',(X+2,y+5,Z),(X,y+5,Z+1),(X,y+1,Z+1))
    text(X+13.5,y+2.7,Z-.06+0,'west','POWER NODE','#8fe8ff',.6)
    for x in(77,78,91,92):
        for z in(181,191): put1(x,y+1,z,'potted_azalea_bush' if x%2 else 'composter[level=7]')
    return c
def cables(cb,cs,cd):
    """isle trunk: from the bridge past the plaza into the barn, along the field alley and to the greenhouse"""
    T=[(47,122),(48,140),(46,160),(46,168)]; run(T,152); run([(46,168),(49,186),(49,214)],147); run([(46,168),(30,168),(14,168),(11,168)],147); run([(46,168),(62,167),(64,177),(74,186),(77,186)],147)
    tap(cb,[(cb[0],159),(60,159),(60,167)],cb[1]-1,0); tap(cd,[(77,186)])
    for c in cs[:2]: tap(c,[(c[0],168)])
    for c in cs[2:4]: tap(c,[(12,c[2]),(12,168)])
    for c in cs[4:]: tap(c,[(49,c[2])])
def tap(c,P,y=None,up=4):
    """from the connector block c down into the ground and along the points to the trunk"""
    y=c[1] if y is None else y; F=[p for p in P if p!=(c[0],c[2])]
    a,b=run([(c[0],c[2])]+F,y,up=up); a=(c[0],min(a[1],c[1]-1),c[2]); VA.cable((c[0],c[1]-1,c[2]),a); return b
def build(): cb=barn(); cs=fields(); cd=dome(); cables(cb,cs,cd)
if __name__=='__main__':
    import time
    t=time.time(); d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(s)) for s in d['s']],np.uint16); kit.V[:]=m[d['v']]
    WIRES.clear(); VA.CABLES.clear(); build(); lay_wires(); VA.lay_cables(); connect((-10,130,110,100,175,220)); print('built',round(time.time()-t,1),kit.UNKNOWN,len(kit.BE),'BE',len(VA.CABLES),'cables'); np.savez_compressed('/dev/shm/harvest.npz',v=kit.V,s=np.array(kit.S))
