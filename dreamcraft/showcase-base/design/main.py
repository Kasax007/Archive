"""The whole base: natural terrain, all districts, bridges between them"""
import time, sys, math, importlib
import numpy as np
import kit, terrain
from kit import *; from land import *; from arch import *; from props import *
Q=dict(deck=Mix(('smooth_quartz',4),('calcite',1.5),('polished_diorite',1),noise=3,seed=3),edge='purpur_block',under=Mix(('smooth_quartz',4),('calcite',2),noise=4,seed=4),rail='dawnoftimebuilder:marble_wall',slab='smooth_quartz_slab',eslab='purpur_slab')
NETH=dict(deck=Mix(('polished_blackstone_bricks',4),('cracked_polished_blackstone_bricks',1),seed=3),edge='red_nether_bricks',under=Mix(('polished_blackstone_bricks',3),('blackstone',2),seed=4),rail='red_nether_brick_wall',slab='polished_blackstone_brick_slab',eslab='red_nether_brick_slab')
SNOW=dict(deck=Mix(('spruce_planks',4),('stripped_spruce_wood[axis=x]',1),seed=3),edge='stripped_dark_oak_wood[axis=y]',under=Mix(('stone_bricks',3),('andesite',1),('snow_block',1),seed=4),rail='spruce_fence',slab='spruce_slab',eslab='dark_oak_slab')
TECH=dict(deck=Mix(('light_gray_concrete',3),('polished_andesite',2),seed=3),edge='waxed_copper_block',under=Mix(('gray_concrete',3),('polished_deepslate',1),seed=4),rail='iron_bars',slab='polished_andesite_slab',eslab='waxed_cut_copper_slab')
FARM=dict(deck=Mix(('oak_planks',4),('spruce_planks',1),seed=3),edge='stripped_oak_wood[axis=y]',under=Mix(('cobblestone',3),('mossy_cobblestone',2),('stone_bricks',1),seed=4),rail='oak_fence',slab='oak_slab',eslab='spruce_slab')
ENDS=dict(deck=Mix(('end_stone_bricks',4),('purpur_block',1),seed=3),edge='purpur_pillar[axis=y]',under=Mix(('end_stone_bricks',3),('end_stone',2),seed=4),rail='end_stone_brick_wall',slab='end_stone_brick_slab',eslab='purpur_slab')
SAK=dict(deck=Mix(('dawnoftimebuilder:red_painted_oak_planks',1),seed=3),edge='dawnoftimebuilder:red_painted_oak_planks',under='dawnoftimebuilder:red_painted_oak_planks',rail='dawnoftimebuilder:red_painted_railing',slab='dawnoftimebuilder:red_painted_oak_planks_slab')
DARKB=dict(deck=Mix(('deepslate_tiles',3),('cracked_deepslate_tiles',1),seed=3),edge='polished_deepslate',under=Mix(('deepslate_bricks',3),('cobbled_deepslate',2),seed=4),rail='deepslate_brick_wall',slab='deepslate_tile_slab',eslab='polished_deepslate_slab')
STONE=dict(deck=Mix(('stone_bricks',4),('mossy_stone_bricks',1),('cracked_stone_bricks',1),seed=3),edge='polished_andesite',under=Mix(('stone_bricks',3),('andesite',2),('mossy_stone_bricks',1),seed=4),rail='stone_brick_wall',slab='stone_brick_slab',eslab='polished_andesite_slab')
MOD=dict(deck=Mix(('smooth_stone',4),('stoneworks:andesite_plates',1),noise=2,seed=3),edge='white_concrete',under='white_concrete',rail='connectedglass:borderless_glass_pane',slab='smooth_stone_slab',eslab='smooth_quartz_slab')
def top(x,z,lo,hi):
    """height of the real ground (full block) between lo and hi"""
    for y in range(hi,lo-1,-1):
        i=get(x,y,z)
        if i and B.get(name(i),{}).get('full') and not any(q in name(i) for q in('leaves','log','wood','hedge')): return y
    return None
def link(a,b,lo,hi,w,style,rise,lamp=None,step=7,thin=1.):
    P=[]
    for (x,z),(l,h) in zip((a,b),(lo,hi)): y=top(x,z,l,h); P.append((x,(y if y is not None else (l+h)//2)+1,z)); 
    bridge(P[0],P[1],w,style,rise=rise,lamp=lamp,step=step,thin=thin); return P
INNER=('d_inside','d_vault','d_works','d_mine')
OUTER=('d_harvest','d_ember','d_void','d_crypt','d_tidal','d_cook','d_lab','d_volt','d_rft','d_sky','d_extra','d_show','d_grid','d_cabin','d_ward','d_guide')   # everything that works on the islands
def build(quick=()):
    terrain.load(); T=time.time(); out={}; kit.TER=kit.V.copy()     # the ground as it was before
    for m in('d_beach','d_wild'):
        if m not in quick: out[m]=importlib.import_module(m).build(load=False)
    for m in('d_citadel','d_winter','d_end','d_nether','d_tech','d_farm','d_sakura','d_magic','d_grave','d_air','d_village','d_villa'):
        if m not in quick: out[m]=importlib.import_module(m).build(); print(m,round(time.time()-T,1),flush=True)
        if m=='d_citadel' and 'inner' not in quick:
            for q in INNER: out[q]=importlib.import_module(q).build(); print(q,round(time.time()-T,1),len(kit.BE),'BE',flush=True)
    bridges()
    for q in OUTER:
        if q not in quick: n=len(kit.BE); out[q]=importlib.import_module(q).build(); print(q,round(time.time()-T,1),len(kit.BE)-n,'BE',flush=True)
    import d_trunk; out['trunk']=d_trunk.build(); print('trunk',round(time.time()-T,1),flush=True)
    return out
def bridges():
    import d_wild as W, d_air as A
    soul=lambda x,y,z:(put1(x,y+1,z,'soul_lantern'))
    link((68,-90),(70,-137),(150,172),(165,185),7,[Q,Q,SNOW],7,LAMP_Q); link((139,2),(181,4),(150,172),(130,152),7,[Q,NETH],6,LAMP_Q); link((117,51),(140,131),(150,172),(140,160),7,[Q,Q,TECH],8,LAMP_Q); link((52,70),(47,122),(150,172),(136,156),7,[Q,FARM],7,LAMP_Q); link((-17,-34),(-67,-6),(150,172),(160,180),7,[Q,STONE],6,LAMP_Q)
    link((-92,-6),(-184,-18),(160,180),(158,178),6,[STONE,SAK,SAK],10,None,8,.7); link((-76,11),(-52,59),(160,180),(176,196),5,[STONE,DARKB],5,None); link((-58,119),(-72,163),(176,198),(162,184),5,[DARKB],5,soul); link((-45,190),(-19,181),(162,184),(136,156),5,[DARKB,FARM],5,None); link((117,-176),(174,-116),(168,188),(186,206),6,[SNOW,ENDS,ENDS],7,None)
    link((-91,-12),(-116,-36),(160,180),(166,180),5,[STONE,MOD],4,None)
    # hanging bridges to the wild island and the balloons
    for p,q,sag in(((-101,171,-157),(-145,169,-132),4),((-61,171,-197),(33,175,-192),7)):
        W.ropebridge(p,q,sag,1)
        for e,o in((p,q),(q,p)):   # a gap in railings where the bridge arrives
            L=math.hypot(o[0]-e[0],o[2]-e[2])
            for t in np.arange(-3,3,.4):
                for w in(-1,-.5,0,.5,1):
                    x=round(e[0]+(o[0]-e[0])/L*t-(o[2]-e[2])/L*w); z=round(e[2]+(o[2]-e[2])/L*t+(o[0]-e[0])/L*w)
                    for v in(0,1,2):
                        i=get(x,int(e[1])+v,z)
                        if i and any(k in name(i) for k in('fence','_wall','railing','leaves','snow')): put1(x,int(e[1])+v,z,'air')
    W.ropebridge((-83,188,90),(-131,192,72),4,1); W.ropebridge((-107,175,190),(-134,194,174),2.5,1); W.ropebridge((-200,169,-58),(-157,169,-122),5,1); W.ropebridge((31,177,-182),(-12,197,-150),3,1)
    # winding stair from the waypoint islet down to the first little base
    x,z=-80,-23; spiral(x,z,4,151,170,fam_('spruce_planks'),core='stripped_dark_oak_log[axis=y]',width=3,a0=1.57); [put1(x+dx,170,z+dz,'spruce_planks') for dx in range(-1,2) for dz in range(2,9) if get(x+dx,170,z+dz)==0]
def fam_(n): return tri(n)
if __name__=='__main__':
    t=time.time(); build(); print('built',round(time.time()-t,1),kit.UNKNOWN,flush=True); import d_soil; print('plants moved to good ground, removed, snowy',d_soil.fix(),flush=True); import tech, d_vault, d_works, d_settle; X_=(set(tech.WIRES)|set(tech.EPW))&d_vault.CABLES; assert not X_,('power and storage lines in one cell',sorted(X_)[:20])
    tech.lay_wires(); d_vault.lay_cables(); d_works.lsu(); connect(); print('hanging things',d_soil.hang()); d_settle.build(); import d_lamp; d_lamp.build(kit.TER); import d_signs; d_signs.build(); print('connected',round(time.time()-t,1),kit.UNKNOWN,flush=True)
    import os, json
    if os.environ.get('BASE_TERRAIN')=='live':      # what players have built in the claim stays, whatever the design wants there
        K=json.load(open('../terrain/keep.json')); C=[]
        for x,y,z,new,old in K:
            if new.split('[')[0].split(':')[-1] in('air','cave_air','void_air') or kit.S[get(x,y,z)]==new: continue
            C.append((x,y,z,new.split('[')[0],kit.S[get(x,y,z)].split('[')[0])); kit.BE.pop((x,y,z),None); put1(x,y,z,new); kit.BE.pop((x,y,z),None)
        print('built by players',len(K),'kept against the design',len(C),C[:40],flush=True)
    import pickle; pickle.dump(dict(BE=kit.BE,ENT=kit.ENT,CABLES=d_vault.CABLES,FRAMED=d_vault.FRAMED,WIRES=tech.WIRES,EPW=tech.EPW),open('../full.pkl','wb'))
    np.savez_compressed('../full.npz',v=kit.V,s=np.array(kit.S)); print('saved',round(time.time()-t,1),flush=True)
