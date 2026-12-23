import sys,numpy as np,kit
from kit import *; from rooms import deco_
from catalog import lay
H='mcwholidays:'; T='dawnoftimebuilder:'; f='[facing=south]'
FP=lambda h,v:T+f'stone_bricks_fireplace[lit=true,facing=south,horizontal_connection={h},vertical_connection={v}]'
TR=lambda c:[H+f'{c}christmas_tree_{k}[facing=south]' for k in('base','bottom','middle','top')]
lay([[TR('colorful_decorated_'),TR('red_decorated_'),TR(''),[H+'colorful_decorated_christmas_tree_base'+f,H+'colorful_decorated_christmas_tree_top'+f],[H+'snowman_bottom'+f,H+'snowman_with_top_hat'+f],H+'wooden_sled'+f,H+'couple_red_presents'+f,H+'big_green_present'+f,H+'blue_present'+f,H+'unmeltable_snow' if H+'unmeltable_snow' in B else None,H+'red_candy_cane_block',H+'red_candy_cane_slim'+f],
 [[FP('none','above'),FP('none','under')],[FP('none','under'),FP('none','above')],None,None,'loom[facing=south]','minecraft:cauldron','farmersdelight:rice_bag' if 'farmersdelight:rice_bag' in B else None,'cobblefurnies:spruce_table','cobblefurnies:spruce_chair[facing=south]','mcwfurnitures:spruce_table','cobblefurnies:red_sofa[facing=south,type=single]','cobblefurnies:red_curtain[facing=south,horizontal_part=single,vertical_part=top,open=true,hinge=left]']])
# pairs of fireplaces side by side
for i,(a,b) in enumerate((('left','right'),('right','left'))): put1(4+i*3,151,4,FP(a,'none')); put1(5+i*3,151,4,FP(b,'none'))
for i,(a,b) in enumerate((('left','right'),('right','left'))):
    for v,k in((0,'above'),(1,'under')): put1(24+i*3,151+v,4,FP(a,k)); put1(25+i*3,151+v,4,FP(b,k))
for x in range(23,30):
    for z in(3,4,5): put1(x,150,z,'smooth_stone')
np.savez_compressed('../cat2.npz',v=kit.V,s=np.array(kit.S)); print('unknown',kit.UNKNOWN)
