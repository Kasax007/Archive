"""catalog.py OUT.npz: lays candidates for furniture on a floor, to see in the previewer what they look like (rows of 12, two blocks apart); prints which one stands where"""
import sys, numpy as np, kit
from kit import *; from rooms import deco_
def lay(rows,x0=0,z0=0,y=150):
    for r,L in enumerate(rows):
        for c,q in enumerate(L):
            x,z=x0+c*2,z0+r*3
            for a in(0,1):
                for b in(0,1,2): put1(x+a,y,z+b,'smooth_stone' if (r+c)%2 else 'calcite')
            if q is None: continue
            for v,p in enumerate(q if isinstance(q,(list,tuple)) else [q]):
                if p is None: continue
                if p.startswith('decocraft:'): deco_(x,y+1+v,z+1,'south',p[10:])
                else: put1(x,y+1+v,z+1,p)
        print(r,'z',z0+r*3,' | '.join((q if isinstance(q,str) else '+'.join(str(p) for p in q) if q else '-').replace('mcwholidays:','H:').replace('decocraft:','D:').replace('dawnoftimebuilder:','T:').replace('cobblefurnies:','C:').split('[')[0] for q in L))
if __name__=='__main__':
    H='mcwholidays:'; T='dawnoftimebuilder:'; C='cobblefurnies:'; Dc='decocraft:'; f='[facing=south]'
    R1=[[T+'stone_bricks_fireplace[lit=true,facing=south,horizontal_connection=none,vertical_connection=none]',T+'fireplace[axis=x,lit=true,horizontal_connection=none]',T+'irori_fireplace[lit=true]' if T+'irori_fireplace' in B else None,H+'pile_of_spruce_wood'+f,H+'pile_of_oak_wood'+f,H+'wooden_sled'+f,H+'snowman'+f,H+'snowman_with_top_hat'+f,H+'christmas_tree_base'+f,H+'pine_bottom'+f,H+'star_wall_deco'+f,H+'present_doormat'+f],
        [H+'garland_wall_deco'+f,H+'horizontal_garland_wall_deco'+f,H+'fairy_garland_wall_deco'+f,H+'vertical_garland_wall_deco'+f,H+'bottom_garland_wall_deco_1'+f,H+'garland_colorful_lights'+f,H+'orn_red_garland'+f,H+'couple_red_stockings'+f,H+'stocking_wall_deco_1'+f,H+'bells_wall_deco_1'+f,H+'santa_hat_wall_deco'+f,H+'mistletoe'],
        [T+'birch_couch'+f,T+'birch_footstool'+f,T+'persian_carpet_red',T+'persian_carpet_delicate_red',T+'candlestick[facing=down,lit=true]',T+'cast_iron_teapot_decorated'+f,T+'big_flower_pot',T+'waxed_oak_chair[facing=south,half=bottom]',T+'waxed_oak_table[half=bottom]',T+'waxed_oak_chandelier[lit=true]',T+'paper_lamp',T+'iron_fancy_lantern'],
        [C+'red_cabinetry'+f,[C+'red_stove'+f,'farmersdelight:cooking_pot[facing=south]'],C+'red_sink'+f,[None,C+'red_upper_cabinet[facing=south]'],C+'red_drawer'+f,C+'dark_fridge'+f,C+'red_armchair'+f,C+'red_lamp[mount_type=floor,lit=true,facing=south]',C+'potted_pothos'+f,C+'spruce_nightstand'+f,C+'spruce_cabinet'+f,C+'mini_topiary']]
    R2=[[Dc+'wine_cabinet_1_spruce',Dc+'wine_cabinet_2_spruce',Dc+'stool_1_spruce',Dc+'stool_2_spruce',Dc+'stool_3_spruce',Dc+'chair_1_spruce',Dc+'chair_2_spruce',Dc+'rocking_chair_spruce',Dc+'armchair_leather_brown',Dc+'coat_stand_spruce',Dc+'closet_6_spruce',Dc+'closet_4_spruce'],
        [Dc+'closet_1_spruce',Dc+'closet_3_spruce',Dc+'closet_5_spruce',Dc+'bottom_cabinet_1_spruce',Dc+'bottom_cabinet_2_spruce',[None,Dc+'top_cabinet_1_spruce'],[None,Dc+'top_cabinet_4_spruce'],Dc+'spice_rack_spruce',Dc+'cork_board',Dc+'modular_desk_drawers_spruce',Dc+'tall_book_stack_messy_1',Dc+'vanity_center_spruce'],
        ['farmersdelight:roast_chicken_block[facing=south,servings=4]','farmersdelight:honey_glazed_ham_block[facing=south,servings=4]','farmersdelight:shepherds_pie_block[facing=south,servings=4]','farmersdelight:stuffed_pumpkin_block[facing=south,servings=4]','raft:rum_bottles[bottles=3,facing=south]','magic_vibe_decorations:basket[stage=4,facing=south]','magic_vibe_decorations:cocoa[stage=3,facing=south]','magic_vibe_decorations:hanging_herbal_bundle'+f,'magic_vibe_decorations:small_book_pile[stage=3,facing=south]','magic_vibe_decorations:cat_plushie'+f,'naturalist:plush_bear'+f,'tamacraft:toy_box[facing=south,open=true]'],
        ['mcwfurnitures:spruce_counter[facing=north]','mcwfurnitures:spruce_cupboard_counter[facing=north]','mcwfurnitures:spruce_drawer_counter[facing=north]',[None,'mcwfurnitures:spruce_glass_kitchen_cabinet[facing=north]'],'mcwfurnitures:spruce_kitchen_sink[facing=north]','mcwfurnitures:spruce_stool_chair','mcwfurnitures:spruce_covered_desk[facing=east]','beautify:lamp_candelabra_red[facing=south,hanging=false,on=true]','beautify:hanging_pot[grown=true,hanging=false,potflower=5]','beautify:bookstack[bookstack_model=2,facing=south]','beautify:lamp_jar[hanging=false]','raft:steel_drum']]
    A=B
    def ok(L): return [[(q if q is None or not isinstance(q,str) else q if (q.split('[')[0] in A) else (print('missing',q) or None)) for q in r] for r in L]
    lay(ok(R1),0,0); lay(ok(R2),40,0); connect((-2,148,-2,70,156,20))
    np.savez_compressed(sys.argv[1],v=kit.V,s=np.array(kit.S)); print('unknown',kit.UNKNOWN)
