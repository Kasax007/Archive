"""What lies in the storage vault: item lists by theme, checked against the item registry of the pack"""
import json, os, re, random
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_f=os.path.join(BASE,'items.json')
ITEMS=set(json.load(open(_f))) if os.path.exists(_f) else None
MISSING=[]
def L(ns,s):
    out=[]
    for i in s.split():
        i=i if ':' in i else f'{ns}:{i}'
        if ITEMS is not None and i not in ITEMS: MISSING.append(i); continue
        out.append(i)
    return out
WOODS='oak spruce birch jungle acacia dark_oak mangrove cherry pale_oak'.split()
COLORS='white light_gray gray black brown red orange yellow lime green cyan light_blue blue purple magenta pink'.split()
def building():
    a=L('minecraft',' '.join(f'{w}_log' for w in WOODS)+' bamboo_block crimson_stem warped_stem')+L('minecraft',' '.join(f'{w}_planks' for w in WOODS+['bamboo','crimson','warped']))
    a+=L('promenade','sakura_log maple_log palm_log sakura_planks maple_planks palm_planks')
    a+=L('betterend','mossy_glowshroom_log lacugrove_log end_lotus_log pythadendron_log dragon_tree_log tenanea_log helix_tree_log umbrella_tree_log jellyshroom_log lucernia_log')
    a+=L('minecraft','stone cobblestone mossy_cobblestone smooth_stone stone_bricks deepslate cobbled_deepslate polished_deepslate deepslate_bricks deepslate_tiles granite diorite andesite tuff polished_tuff tuff_bricks calcite dripstone_block sandstone red_sandstone prismarine prismarine_bricks dark_prismarine sea_lantern quartz_block quartz_bricks smooth_quartz purpur_block end_stone end_stone_bricks netherrack nether_bricks red_nether_bricks basalt smooth_basalt blackstone polished_blackstone_bricks gilded_blackstone obsidian crying_obsidian')
    a+=L('minecraft','bricks mud_bricks packed_mud resin_bricks dirt grass_block podzol mycelium moss_block pale_moss_block clay sand red_sand gravel soul_sand soul_soil glass tinted_glass ice packed_ice blue_ice snow_block bookshelf hay_block magma_block shroomlight glowstone ochre_froglight verdant_froglight pearlescent_froglight bone_block honeycomb_block slime_block honey_block sculk')
    a+=L('dawnoftimebuilder','marble travertine lava_stone_block red_sandstone_mosaic')+L('chisel','mosaic/quartz road/quartz mosaic/purpur')+L('','factory_blocks:rust factory_blocks:circuit factory_blocks:hazard factory_blocks:sturdy rechiseled:gold_block_polished rechiseled:iron_block_plated connectedglass:borderless_glass')
    return a
def rainbow():
    return [L('minecraft',' '.join(f'{c}_{k}' for c in COLORS)) for k in('wool','concrete','terracotta','stained_glass','glazed_terracotta')]
def ores():
    a=L('minecraft','coal charcoal coal_block raw_iron iron_ingot iron_block raw_copper copper_ingot copper_block raw_gold gold_ingot gold_block redstone redstone_block lapis_lazuli lapis_block diamond diamond_block emerald emerald_block quartz amethyst_shard amethyst_block ancient_debris netherite_scrap netherite_ingot flint glowstone_dust iron_nugget gold_nugget copper_nugget prismarine_crystals echo_shard')
    a+=L('techreborn','raw_tin tin_ingot tin_storage_block raw_silver silver_ingot silver_storage_block raw_lead lead_ingot lead_storage_block raw_iridium iridium_ingot iridium_storage_block raw_tungsten tungsten_ingot tungsten_storage_block aluminum_ingot brass_ingot bronze_ingot bronze_storage_block chrome_ingot chrome_storage_block electrum_ingot electrum_storage_block invar_ingot nickel_ingot platinum_ingot platinum_storage_block steel_ingot steel_storage_block titanium_ingot titanium_storage_block zinc_ingot refined_iron_ingot advanced_alloy_ingot mixed_metal_ingot hot_tungstensteel_ingot tungstensteel_ingot iridium_alloy_ingot ruby_gem sapphire_gem peridot_gem red_garnet_gem yellow_garnet_gem ruby_storage_block sapphire_storage_block peridot_storage_block red_garnet_storage_block yellow_garnet_storage_block')
    a+=L('techreborn','iron_dust gold_dust copper_dust tin_dust silver_dust lead_dust diamond_dust emerald_dust coal_dust saltpeter_dust sulfur_dust uranium_dust thorium_dust plutonium_dust uranium_ingot plutonium_ingot thorium_ingot iron_plate gold_plate copper_plate tin_plate steel_plate titanium_plate tungsten_plate tungstensteel_plate iridium_alloy_plate advanced_alloy_plate carbon_plate silicon_plate')
    a+=L('energizedpower','tin_ingot steel_ingot silicon redstone_alloy_ingot advanced_alloy_ingot energized_copper_ingot energized_gold_ingot energized_crystal_matrix saw_blade basic_circuit advanced_circuit processing_unit teleporter_matrix')
    a+=L('techreborn','electronic_circuit advanced_circuit industrial_circuit basic_machine_frame advanced_machine_frame industrial_machine_frame carbon_fiber carbon_mesh rubber sap synthetic_redstone_crystal data_storage_core data_storage_chip energy_flow_chip superconductor red_cell_battery lithium_ion_battery energy_crystal lapotron_crystal lapotronic_orb coolant_cell_60k')
    a+=L('rftoolsbase','dimensionalshard infused_diamond infused_enderpearl machine_frame')+L('betterend','thallasium_ingot terminite_ingot aeternium_ingot crystal_shards ender_dust')+L('betternether','cincinnasite_ingot nether_ruby')+L('mythicupgrades','')
    return a
def food():
    a=L('minecraft','wheat wheat_seeds carrot potato baked_potato beetroot beetroot_seeds pumpkin pumpkin_seeds melon_slice melon_seeds sugar_cane sugar cactus bamboo kelp dried_kelp dried_kelp_block cocoa_beans sweet_berries glow_berries apple golden_apple golden_carrot nether_wart brown_mushroom red_mushroom chorus_fruit popped_chorus_fruit egg honeycomb honey_bottle bread cookie pumpkin_pie bone_meal lily_pad sea_pickle pitcher_plant torchflower beef cooked_beef porkchop cooked_porkchop chicken cooked_chicken mutton cooked_mutton cod salmon cooked_cod cooked_salmon tropical_fish')
    a+=L('farmersdelight','cabbage tomato onion rice rice_panicle cabbage_seeds tomato_seeds straw canvas tree_bark organic_compost rich_soil tomato_sauce wheat_dough raw_pasta milk_bottle cooked_rice bacon ham smoked_ham fried_egg')
    a+=L('croptopia','artichoke asparagus avocado banana barley basil bellpepper blackbean blackberry blueberry broccoli cherry cinnamon coconut coffee_beans corn cranberry cucumber eggplant garlic ginger grape greenbean greenonion hops kiwi leek lemon lettuce lime mango mustard nectarine nutmeg oat olive orange papaya peach peanut pear pepper pineapple plum radish raspberry rhubarb rice salt soybean spinach strawberry sweetpotato tea_leaves tomatillo turmeric turnip vanilla walnut yam zucchini')
    a+=L('rusticdelight','bell_pepper_green bell_pepper_yellow bell_pepper_red cotton_boll coffee_beans')+L('ubesdelight','ube garlic ginger lemongrass')+L('raft','coconut')
    return a
def mobs():
    a=L('minecraft','rotten_flesh bone string gunpowder spider_eye fermented_spider_eye ender_pearl ender_eye blaze_rod blaze_powder breeze_rod wind_charge ghast_tear magma_cream slime_ball phantom_membrane ink_sac glow_ink_sac prismarine_shard shulker_shell nautilus_shell heart_of_the_sea leather rabbit_hide rabbit_foot feather armadillo_scute turtle_scute arrow spectral_arrow totem_of_undying experience_bottle wither_skeleton_skull skeleton_skull zombie_head creeper_head dragon_breath paper book glass_bottle lead name_tag saddle clay_ball snowball firework_rocket candle disc_fragment_5 trial_key ominous_trial_key nether_star goat_horn')
    a+=L('runes','arcane_stone fire_stone frost_stone healing_stone lightning_stone soul_stone arcane_rune fire_rune frost_rune healing_rune lightning_rune soul_rune arcane_small fire_small frost_small')
    a+=L('naturalist','')+L('mutantmonsters','')+L('adventurez','')
    return a
if __name__=='__main__':
    for f in(building,ores,food,mobs): q=f(); print(f.__name__,len(q),len(set(q)))
    print('missing',MISSING)
