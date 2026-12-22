"""Sakura kitchen in the tea house: Cooking for Blockheads kitchen with electric ovens, a bar with dishes, storage terminal"""
import json
import kit, d_vault as VA
from kit import *; from arch import *; from rooms import *; from tech import *
from house import Fr
from d_harvest import node, ok
C='cookingforblockheads:black_'; CB='cookingforblockheads:'; FD='farmersdelight:'; D='dawnoftimebuilder:'
def mid(i): return i if ':' in i else 'minecraft:'+i
def hold(L,extra='',key='ItemHandler'):
    L=ok(L); return '{%s:{Items:[%s]}%s}'%(key,','.join('{Slot:%db,id:"%s",count:%d}'%(k,mid(i),16 if i in('egg','honey_bottle','croptopia:butter') else 1 if 'bucket' in i or 'knife' in i or 'pan' in i or 'press' in i or 'mortar' in i or i=='croptopia:cooking_pot' else 64) for k,i in enumerate(L)),extra)
def frame():
    for y in range(172,164,-1):
        if 'tatami' in name(get(-220,y,-3)): return Fr(-220,y-1,-4,'north')
    raise SystemExit('tea house not found')
def build():
    F=frame(); W_=7
    # hearth and tables move to the front half
    F.set(0,1,4,D+'small_tatami_floor[axis={a}]'); F.set(0,5,4,'air'); F.set(0,1,2,D+'irori_fireplace[lit=true]'); F.set(0,5,2,D+'red_round_paper_lantern')
    F.fill(-5,2,3,5,4,7,'air'); F.fill(-5,2,1,-1,2,4,'air'); 
    for s in(-1,1):
        F.set(s*3,2,2,D+'spruce_low_table[axis={n}]'); F.set(s*3,2,1,D+'white_cushion[facing={b}]'); F.set(s*3,2,3,D+'white_cushion[facing={f}]'); F.set(s*4,2,2,D+'white_cushion[facing={%s}]'%('l' if s>0 else 'r'))
    # kitchen along the back wall
    up=['milk_bucket','egg','croptopia:butter','croptopia:cheese','beef','porkchop','chicken','mutton','cod','salmon','farmersdelight:bacon','farmersdelight:ham','croptopia:tofu','raft:starfish_stew','croptopia:whipping_cream','croptopia:chocolate']
    lo=['apple','carrot','potato','farmersdelight:tomato','farmersdelight:onion','farmersdelight:cabbage','croptopia:corn','croptopia:bellpepper','croptopia:garlic','croptopia:ginger','croptopia:lettuce','croptopia:strawberry','croptopia:lemon','croptopia:lime','croptopia:banana','croptopia:orange','croptopia:mango','croptopia:grape','croptopia:cucumber','ubesdelight:ube','raft:coconut','raft:chili_pepper']
    F.set(-5,2,W_,C+'fridge[facing={f},model=large_lower,preservation_chamber=true]',hold(lo,',HasPreservationUpgrade:1b')); F.set(-5,3,W_,C+'fridge[facing={f},model=large_upper,preservation_chamber=true]',hold(up,',HasPreservationUpgrade:1b'))
    dry=['wheat','croptopia:flour','sugar','croptopia:salt','farmersdelight:rice','croptopia:soybean','honey_bottle','cocoa_beans','croptopia:noodle','farmersdelight:raw_pasta','croptopia:olive_oil','bowl']; tools=['croptopia:food_press','croptopia:cooking_pot','croptopia:frying_pan','croptopia:mortar_and_pestle','croptopia:knife','farmersdelight:netherite_knife','bowl','glass_bottle']
    row={-4:'counter',-3:'oven',-2:'counter',-1:'sink',0:'cooking_table',1:'counter',2:'oven',3:'counter'}
    for u,q in row.items():
        be={'counter':hold(dry if u<0 else tools),'oven':'{HasPowerUpgrade:1b,EnergyStored:10000,ItemHandler:{Items:[]}}','sink':'{FluidTank:{Amount:0,Fluid:"minecraft:empty",Unit:"droplets"}}','cooking_table':None}[q]
        F.set(u,2,W_,C+q+('[facing={f}]' if q!='oven' else '[facing={f},active=false]'),be)
    F.set(-4,3,W_,CB+'coffee_machine[facing={f}]'); F.set(-3,3,W_,CB+'toaster[facing={f}]'); F.set(-2,3,W_,CB+'cutting_board[facing={f}]'); F.set(1,3,W_,CB+'milk_jar[facing={f}]','{FluidTank:{Amount:81000,Fluid:"minecraft:milk",Unit:"droplets"}}' if 0 else None); F.set(2,3,W_,CB+'cookie_jar[facing={f}]',hold(['cookie']*4)); F.set(3,3,W_,CB+'fruit_basket[facing={f}]',hold(['apple','croptopia:orange','croptopia:banana','croptopia:grape','croptopia:lemon','croptopia:strawberry','croptopia:mango','croptopia:lime']))
    for u in range(-5,6): F.set(u,5,W_,C+'cabinet[facing={f},model=small]',hold([]))
    F.set(-5,4,W_,C+'cabinet[facing={f},model=small]',hold([]))
    for u,q in((-3,'tool_rack'),(-2,'spice_rack'),(-1,'spice_rack'),(0,'tool_rack'),(1,'spice_rack'),(2,'spice_rack'),(3,'tool_rack')):
        F.set(u,4,W_,CB+q+'[facing={f}]',hold(['croptopia:frying_pan','farmersdelight:iron_knife'] if q=='tool_rack' else ['croptopia:salt','croptopia:cinnamon','croptopia:paprika','croptopia:vanilla','croptopia:ginger','croptopia:turmeric','croptopia:pepper'] if u<0 else ['cocoa_beans','sugar','croptopia:garlic','croptopia:tea_leaves','croptopia:coffee_beans']))
    # stove corner of Farmer's Delight
    for u,q in((4,FD+'cooking_pot[facing={f}]'),(5,FD+'skillet[facing={f}]')): F.set(u,2,W_,FD+'stove[facing={f},lit=true]'); F.set(u,3,W_,q)
    F.set(5,2,6,FD+'cherry_cabinet[facing={l}]' if 0 else FD+'spruce_cabinet[facing={l}]'); F.set(5,3,6,FD+'cutting_board[facing={l}]')
    # bar with the dishes of the day
    dish={-4:FD+'roast_chicken_block[facing={f}]',-3:'ubesdelight:halo_halo_feast[facing={f}]',-2:FD+'stuffed_pumpkin_block[facing={f}]',2:FD+'rice_roll_medley_block[facing={f}]',3:'ubesdelight:ube_cake',4:FD+'honey_glazed_ham_block[facing={f}]'}
    for u,q in dish.items():   # the feasts of Farmer's Delight need a solid cabinet below them
        if q.startswith(FD): F.set(u,2,5,FD+'spruce_cabinet[facing={f}]')
        else: F.set(u,2,5,C+'counter[facing={f}]',hold([]))
        F.set(u,3,5,q)
    F.set(-5,2,5,FD+'spruce_cabinet[facing={f}]'); F.set(-5,3,5,FD+'gleaming_salad_block[facing={f}]')
    for u in(-1,1): F.set(u*5,5,4,D+'red_paper_lantern'); F.set(u*3,5,4,D+'red_paper_lantern')
    F.set(-5,2,1,'barrel[facing=up]'); F.set(-5,3,1,D+'cast_iron_teapot_decorated'); F.set(5,2,1,'barrel[facing=up]'); F.set(5,3,1,D+'sake_bottle'); F.set(4,2,1,D+'ikebana_flower_pot[facing={b}]')
    # storage terminal at the post of the right wall, cable inside the post and below the floor
    K='{id:"dawnoftimebuilder:charred_spruce_log_stripped",properties:{axis:"y"}}'; r=[k for k in D4 if D4[k]==F.r][0]
    F.set(5,3,4,f'toms_storage:crafting_terminal[facing={r},pos=center]')
    for v in(3,2,1): VA.CABLES.add(F.p(6,v,4)); VA.FRAMED[F.p(6,v,4)]=K
    VA.cable(F.p(6,1,4),F.p(6,-1,4))
    # power for the ovens: shared storage below the cooking table
    wire('glassfiber',F.p(-3,1,W_),F.p(2,1,W_)); node(*F.p(0,0,W_),'up')
    x,y,z=F.p(0,4,6); text(x+.5,y+.55,z+.5+.45*(-1),F.f,'Sakura Kitchen','#ff9ecb',.8)
    return F.p(6,-1,4)
if __name__=='__main__':
    import sys, d_sakura as S, time
    t=time.time(); S.build(); WIRES.clear(); VA.CABLES.clear(); n0=len(kit.BE); print('cable end',build()); lay_wires(); VA.lay_cables(); kit.connect(); print(kit.UNKNOWN,len(kit.BE)-n0,'BE',round(time.time()-t,1))
    np.savez_compressed('/dev/shm/cook.npz',v=kit.V,s=np.array(kit.S))
