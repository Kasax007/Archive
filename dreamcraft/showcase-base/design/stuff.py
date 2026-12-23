"""What lies in the barrels, chests, cupboards and shelves of the base: contents by place and kind of furniture, real books for shelves that only showed some,
and small notes to find.  fill() is called at the end of d_home.build().  A container is only filled later on when it is still empty (addpack.py).
Left alone: everything that touches machines, hoppers or the storage net, ovens and fires, the furnaces, the owner's own little island."""
import json, os, random, re, collections
import kit
from kit import *
HERE=os.path.dirname(os.path.abspath(__file__)); LIST=HERE+'/../out/ct1.kinds.json'; RES=json.load(open(HERE+'/../out/ct1.res.json')); STACK=HERE+'/../out/stack.json'
SEEN=collections.Counter(); SKIP=collections.Counter(); USED=set(); BADITEM=set(); NOTED=set(); LOST=[]; WHERE={}
# ------------------------------------------------------------------ pools: item*from-to, potion:kind, ench:kind:level, dye:leather piece
P_={
'desk':'paper*4-18 ink_sac*1-5 feather*2-9 writable_book map*1-3 name_tag compass clock spyglass candle*1-4 glow_ink_sac*1-3 string*2-6 amethyst_shard*1-4 book*1-3 brush lead chalk:white_chalk item_frame*1-4',
'books':'book*1-5 book*2-6 paper*3-12 writable_book ink_sac*1-3 feather*1-4 ench:unbreaking:1 ench:efficiency:1 ench:protection:1 ench:feather_falling:1 ench:respiration:1 ench:looting:1 map*1-2 candle*1-3 leather*1-4',
'night':'candle*1-2 book clock cookie*2-5 glow_berries*2-6 amethyst_shard feather*1-3 tamacraft:golden_biscuit raft:shell_candle poppy croptopia:tea potion:regeneration nameless_trinkets:sleeping_pills honey_bottle paper*1-4 pink_petals*2-5',
'clothes':'dye:leather_helmet dye:leather_chestplate dye:leather_chestplate dye:leather_leggings dye:leather_leggings dye:leather_boots dye:leather_boots white_wool*2-6 light_blue_wool*1-4 pink_wool*1-4 string*3-9 leather*1-5 raft:wetsuit raft:flippers',
'winterclothes':'dye:leather_helmet dye:leather_chestplate dye:leather_chestplate dye:leather_leggings dye:leather_boots dye:leather_boots mcwholidays:red_stocking*1-2 mcwholidays:green_stocking*1-2 mcwholidays:blue_stocking*1-2 white_wool*2-7 red_wool*1-5 naturalist:fur*2-5 string*2-7 leather*1-4',
'kitchen':'croptopia:flour*4-16 sugar*4-16 croptopia:salt*3-12 croptopia:butter*2-6 egg*3-9 milk_bucket bowl*3-9 farmersdelight:iron_knife croptopia:frying_pan croptopia:olive_oil*1-4 croptopia:cinnamon*1-5 croptopia:pepper*2-6 croptopia:garlic*1-5 croptopia:onion*2-6 glass_bottle*2-6 croptopia:vanilla*1-4 farmersdelight:cooking_pot ubesdelight:rolling_pin_wood',
'pantry':'bread*2-7 apple*3-9 carrot*4-12 potato*4-14 beetroot*3-8 farmersdelight:tomato*3-9 farmersdelight:onion*3-9 farmersdelight:cabbage*1-5 croptopia:cheese*1-5 croptopia:strawberry_jam*1-4 croptopia:apricot_jam*1-4 croptopia:oat*3-9 raft:rice*4-12 honey_bottle*1-4 cookie*3-9 pumpkin_pie*1-3 croptopia:raisins*2-7 croptopia:walnut*2-7 dried_kelp*3-9',
'fridge':'milk_bucket egg*4-12 croptopia:butter*2-7 croptopia:cheese*2-6 croptopia:yoghurt*1-4 beef*2-7 chicken*2-6 salmon*2-6 farmersdelight:bacon*3-8 croptopia:lemonade*1-3 croptopia:orange_juice*1-3 croptopia:apple_juice*1-3 farmersdelight:tomato*2-7 croptopia:lettuce*2-6 croptopia:cucumber*2-6 croptopia:strawberry*3-9 cake croptopia:whipping_cream*1-3 croptopia:vanilla_ice_cream*1-3 farmersdelight:fruit_salad',
'china':'bowl*3-9 glass_bottle*3-9 candle*2-6 farmersdelight:iron_knife flower_pot*1-3 croptopia:tea*2-5 croptopia:coffee*1-4 honey_bottle*1-3 cookie*3-8 white_wool*1-3 sugar*2-8 croptopia:macaron*3-8 rusticdelight:cherry_blossom_cookie*2-6 croptopia:lemon*1-4',
'tools':'iron_pickaxe iron_axe iron_shovel shears flint_and_steel iron_nugget*8-30 iron_ingot*3-11 stick*5-18 string*3-9 leather*2-6 flint*2-7 coal*5-16 lantern*1-3 iron_chain*2-7 bucket*1-2 farmersdelight:rope*3-9 rechiseled:chisel constructionwand:stone_wand',
'smith':'iron_ingot*6-19 gold_ingot*2-6 copper_ingot*8-22 coal*9-28 iron_nugget*7-25 techreborn:bronze_ingot*3-9 techreborn:steel_ingot*2-7 iron_sword iron_helmet iron_boots shield anvil flint*3-8 leather*2-6 jewelry:iron_ring',
'arms':'arrow*12-40 bow crossbow archers:small_quiver archers:flint_spear rogues:iron_dagger rogues:iron_sickle paladins:iron_kite_shield paladins:iron_mace string*3-9 feather*4-13 flint*4-11 stick*5-14 target leather*2-6 iron_sword',
'leatherworker':'leather*5-17 rabbit_hide*3-9 dye:leather_helmet dye:leather_chestplate dye:leather_boots saddle lead*1-3 item_frame*2-5 book*1-4 string*3-9 bundle naturalist:hide*2-6 naturalist:fur*2-6',
'butcher':'beef*4-12 porkchop*4-11 chicken*3-9 mutton*3-9 farmersdelight:bacon*4-11 farmersdelight:ham*1-3 croptopia:sausage*3-8 croptopia:beef_jerky*4-11 croptopia:salt*5-14 croptopia:pepper*3-8 farmersdelight:iron_knife rabbit*2-5 cooked_beef*2-6',
'veg':'carrot*7-22 potato*7-24 beetroot*5-15 pumpkin*1-4 melon_slice*5-13 farmersdelight:cabbage*3-9 farmersdelight:tomato*5-14 farmersdelight:onion*5-15 croptopia:corn*4-12 croptopia:cucumber*3-9 croptopia:leek*3-8 croptopia:broccoli*2-8 croptopia:lettuce*2-8 croptopia:bellpepper*3-9 croptopia:zucchini*2-7 croptopia:radish*4-11 croptopia:garlic*3-9',
'fruit':'apple*6-18 croptopia:orange*4-12 croptopia:banana*3-9 croptopia:strawberry*5-15 croptopia:grape*4-13 croptopia:lemon*3-9 croptopia:pear*3-9 croptopia:peach*3-8 croptopia:cherry*5-14 croptopia:kiwi*2-7 croptopia:mango*2-6 croptopia:pineapple*1-4 croptopia:blueberry*5-16 sweet_berries*5-14 melon_slice*4-11 raft:coconut*1-4',
'flowers':'poppy*3-9 dandelion*3-9 blue_orchid*2-6 allium*2-7 azure_bluet*3-8 red_tulip*2-6 orange_tulip*2-6 white_tulip*2-6 pink_tulip*2-6 oxeye_daisy*3-8 cornflower*3-8 lily_of_the_valley*2-5 flower_pot*2-6 bone_meal*5-14 shears sunflower*1-3 lilac*1-3 peony*1-3 rose_bush*1-3',
'fish':'cod*5-14 salmon*4-12 tropical_fish*2-7 pufferfish*1-2 croptopia:tuna*3-8 croptopia:shrimp*4-11 croptopia:oyster*3-8 croptopia:crab*1-4 fishing_rod string*2-8 raft:fish_bait*4-12 croptopia:salt*4-12 kelp*4-13 ice*2-8 farmersdelight:cod_slice*3-8 farmersdelight:salmon_slice*3-8 raft:crab_claw*1-4',
'sea':'nautilus_shell*1-2 prismarine_shard*2-8 prismarine_crystals*1-5 kelp*4-12 sea_pickle*2-6 raft:seashell*3-9 raft:starfish_orange*1-3 raft:starfish_purple*1-3 raft:conch_shell raft:sea_glass_shard*2-9 raft:pearl turtle_scute*1-2 ink_sac*2-6 cod*2-7 raft:shark_tooth*1-4',
'cook':'bread*3-8 croptopia:pizza farmersdelight:hamburger*1-4 farmersdelight:beef_stew farmersdelight:chicken_soup farmersdelight:shepherds_pie croptopia:fried_chicken*1-4 croptopia:sushi*2-6 cooked_beef*2-7 baked_potato*3-9 croptopia:taco*1-4 farmersdelight:dumplings*2-7 bowl*3-8 croptopia:salt*3-8 croptopia:olive_oil*1-3 croptopia:french_fries*2-7',
'bee':'honeycomb*4-14 honey_bottle*3-9 glass_bottle*4-11 shears campfire candle*2-7 dandelion*2-7 poppy*2-7 cornflower*2-6 lilac bone_meal*3-9 honeycomb_block',
'mine':'raw_iron*4-13 raw_copper*5-16 raw_gold*2-6 coal*8-24 torch*9-32 iron_pickaxe redstone*4-13 lapis_lazuli*3-9 tnt*1-3 lantern*1-3 bread*2-5 cobblestone*10-30 minecart rail*6-18 ladder*4-12 techreborn:raw_tin*3-9 flint*2-6',
'ores':'raw_iron*6-19 raw_copper*7-22 raw_gold*3-9 coal*12-34 torch*12-40 redstone*6-18 lapis_lazuli*4-12 techreborn:raw_tin*5-14 techreborn:raw_lead*3-9 techreborn:raw_silver*3-8 techreborn:ruby_gem*1-3 techreborn:sapphire_gem*1-3 cobblestone*14-40 cobbled_deepslate*10-32 iron_pickaxe amethyst_shard*2-7',
'endgoods':'end_stone*7-20 chorus_fruit*4-11 popped_chorus_fruit*3-9 ender_pearl*1-4 end_rod*2-6 purpur_block*5-14 shulker_shell betterend:crystal_shards*2-6 betterend:end_lily_leaf*2-6 obsidian*2-6 raw_iron*3-9 coal*5-14 torch*6-18 iron_pickaxe',
'nethergoods':'netherrack*8-20 nether_brick*7-18 quartz*5-15 glowstone_dust*4-13 magma_cream*1-4 nether_wart*4-12 blaze_powder*1-4 soul_sand*3-9 crimson_fungus*1-3 warped_fungus*1-3 gold_nugget*7-20 betternether:cincinnasite_ingot*2-6 betternether:black_apple*2-5 shroomlight*1-4',
'engine':'energizedpower:copper_wire*5-15 energizedpower:iron_gear*2-7 energizedpower:steel_gear*1-4 energizedpower:basic_circuit*1-4 techreborn:electronic_circuit*1-3 techreborn:insulated_copper_cable*6-18 techreborn:rubber*4-13 redstone*7-22 coal*9-26 techreborn:wrench energizedpower:iron_plate*3-9 energizedpower:copper_plate*4-11 iron_nugget*8-26 techreborn:cell*2-7 lantern*1-2',
'factory':'techreborn:steel_ingot*6-19 techreborn:bronze_ingot*7-20 energizedpower:iron_plate*8-22 energizedpower:copper_plate*8-24 energizedpower:steel_gear*3-9 energizedpower:iron_gear*5-13 techreborn:rubber*8-24 techreborn:electronic_circuit*2-6 energizedpower:basic_circuit*3-8 techreborn:insulated_copper_cable*9-28 iron_ingot*11-32 copper_ingot*12-36 coal*16-44 redstone*9-28 techreborn:cell*4-14 energizedpower:sawdust*8-22 stone_bricks*14-36',
'alchemy':'nether_wart*5-15 blaze_powder*2-6 glass_bottle*5-14 magma_cream*1-5 ghast_tear*1-2 spider_eye*2-7 fermented_spider_eye*1-3 glistering_melon_slice*1-4 golden_carrot*1-4 sugar*4-12 redstone*4-13 glowstone_dust*3-10 gunpowder*3-9 rabbit_foot phantom_membrane*1-3 breeze_rod*1-2 potion:healing potion:swiftness potion:night_vision',
'witch':'spider_eye*2-7 bone*3-9 rotten_flesh*2-7 red_mushroom*2-7 brown_mushroom*2-7 fermented_spider_eye*1-3 cobweb*1-4 mcwholidays:single_potion mcwholidays:witch_hat potion:slow_falling potion:invisibility nether_wart*3-9 glass_bottle*3-8 candle*1-4 lily_of_the_valley*1-3 rabbit_foot string*3-8',
'crypt':'bone*3-9 bone_meal*3-8 graveyard:diary_page graveyard:bone_remains graveyard:dark_iron_ingot*1-3 gold_nugget*4-12 candle*1-3 string*2-6 coal*1-4 rotten_flesh*2-5 arrow*2-8',
'runes':'runes:arcane_stone*6-18 runes:fire_stone*6-18 runes:frost_stone*6-18 runes:healing_stone*5-14 runes:lightning_stone*5-14 runes:soul_stone*4-11 runes:small_rune_pouch lapis_lazuli*6-19 amethyst_shard*3-9 experience_bottle*2-6 paper*4-12 wizards:wand_novice book*1-4 ench:sharpness:1 ench:power:1 ench:mending:1',
'jewel':'jewelry:ruby jewelry:sapphire jewelry:jade jewelry:topaz jewelry:citrine jewelry:tanzanite jewelry:copper_ring jewelry:iron_ring jewelry:gold_ring jewelry:jade_ring jewelry:topaz_necklace jewelry:jewelers_kit gold_nugget*5-14 amethyst_shard*2-7 copper_ingot*2-7 string*2-5 raft:pearl*1-2',
'curios':'nameless_trinkets:unknown_fragment nameless_trinkets:wooden_stick nameless_trinkets:lucky_rock nameless_trinkets:callus betterarcheology:unidentified_artifact betterarcheology:artifact_shards*1-3 snout_armor_trim_smithing_template brush echo_shard goat_horn amethyst_shard*2-6 heart_pottery_sherd burn_pottery_sherd raft:ancient_broken_ring music_disc_cat clock',
'archeology':'brush betterarcheology:iron_brush betterarcheology:unidentified_artifact*1-2 betterarcheology:artifact_shards*1-4 bone*3-8 suspicious_gravel*1-3 suspicious_sand*1-3 angler_pottery_sherd archer_pottery_sherd friend_pottery_sherd brick*4-12 bone_block*1-3 paper*2-7 gravel*4-12 candle*1-3',
'treasure':'raft:gold_coin*7-26 raft:gold_coin*5-19 raft:pearl*1-4 gold_ingot*1-5 emerald*1-4 gold_nugget*8-24 raft:sea_glass_shard*3-9 jewelry:ruby jewelry:sapphire jewelry:gold_ring raft:conch_shell nautilus_shell prismarine_crystals*2-6 raft:ancient_crystal map lapis_lazuli*4-11 golden_apple raft:shark_tooth*2-5',
'hold':'raft:rope*4-13 raft:cannonball*4-12 raft:sail_canvas*2-6 gunpowder*4-13 raft:coconut*2-6 croptopia:salt*5-15 dried_kelp*6-18 cod*4-11 raft:message_in_a_bottle raft:gold_coin*1-5 raft:ship_lantern lead*1-2 lantern*1-3 bread*3-8 raft:raft_lantern*1-2 oak_planks*7-20 croptopia:lime*3-8 croptopia:rum*1-3 potato*5-14',
'crew':'dye:leather_boots dye:leather_leggings raft:cutlass raft:gold_coin*1-4 bread*2-6 croptopia:beef_jerky*3-8 cod*2-6 string*2-6 candle*1-3 raft:shark_tooth*1-3 raft:driftwood_fishing_rod immersive_melodies:lute feather*1-3 paper*1-4 croptopia:rum*1-2 raft:rope*2-6',
'galley':'potato*6-18 carrot*4-13 cod*4-12 salmon*3-8 bread*4-9 raft:rice*5-16 croptopia:salt*4-12 dried_kelp*5-14 bowl*3-8 croptopia:lime*3-9 croptopia:onion*3-9 cooked_cod*2-6 farmersdelight:iron_knife raft:coconut*1-4 croptopia:rum*1-3 coal*4-12 egg*2-7',
'beach':'raft:beach_towel_red raft:beach_towel_blue raft:beach_towel_yellow raft:coconut*1-4 raft:banana*1-4 raft:seashell*2-7 raft:starfish_orange*1-2 raft:starfish_red*1-2 raft:conch_shell raft:aloe_vera*1-3 raft:flippers raft:sea_glass_shard*2-7 croptopia:lemonade*1-2 raft:tropical_smoothie raft:hibiscus*1-3 book',
'surf':'raft:beach_towel_red raft:beach_towel_yellow honeycomb*2-6 string*2-6 raft:shark_tooth*1-3 raft:coconut*1-3 raft:tropical_smoothie raft:seashell*2-7 raft:banana*1-4 raft:wetsuit raft:flippers raft:surfboard_blue croptopia:orange_juice*1-2 raft:rope*1-4',
'dock':'raft:rope*4-14 raft:plastic*4-14 raft:scrap_metal*3-9 raft:driftwood_planks*6-18 raft:net raft:fish_bait*3-9 raft:sail_canvas*1-4 raft:buoy_red raft:oxygen_tank raft:diving_helmet raft:harpoon raft:coconut*1-4 raft:palm_planks*5-15 string*4-12 raft:sea_glass_shard*2-7 raft:life_ring',
'harbour':'raft:scrap_metal*4-14 raft:rope*4-13 raft:plastic*5-18 raft:circuit_board*1-4 iron_ingot*4-13 raft:titanium_nugget*4-12 raft:cargo_net raft:corrugated_metal*4-13 raft:rusted_plate*4-12 lantern*1-3 raft:hurricane_lantern raft:metal_detector iron_chain*3-9 coal*6-18 raft:makeshift_battery',
'fishery':'cod*4-13 salmon*4-12 tropical_fish*2-6 raft:fish_bait*5-16 raft:golden_lure raft:angler_lure fishing_rod raft:driftwood_fishing_rod string*4-12 raft:fishing_net raft:crab_claw*2-6 kelp*4-12 raft:shark_meat*1-4 raft:eel_fillet*1-4 raft:barnacles*2-6 croptopia:salt*3-9',
'grain':'wheat*13-38 croptopia:oat*8-24 croptopia:barley*8-24 croptopia:corn*7-20 raft:rice*8-26 wheat_seeds*9-28 farmersdelight:straw*7-20 hay_block*2-7 croptopia:flour*8-24 beetroot_seeds*5-15 pumpkin_seeds*4-12 bread*2-6',
'seeds':'wheat_seeds*8-26 beetroot_seeds*6-18 pumpkin_seeds*4-13 melon_seeds*4-13 farmersdelight:cabbage_seeds*4-12 farmersdelight:tomato_seeds*4-12 croptopia:corn_seed*4-12 croptopia:strawberry_seed*4-11 croptopia:grape_seed*3-9 bone_meal*7-22 wooden_hoe farmersdelight:organic_compost*2-6 farmersdelight:straw*4-13 rusticdelight:cotton_seeds*3-9 torchflower_seeds*1-3',
'garden':'bone_meal*7-22 flower_pot*2-6 additionaladditions:watering_can shears farmersdelight:organic_compost*2-6 oak_sapling*1-3 cherry_sapling*1-3 azalea*1-3 fern*3-8 allium*2-6 blue_orchid*2-6 moss_block*3-9 glow_lichen*2-7 torchflower_seeds*1-3 pitcher_pod*1-2 bamboo*4-13 lily_pad*1-4 clay_ball*4-12 coarse_dirt*5-15',
'stable':'hay_block*3-9 wheat*8-24 apple*4-13 carrot*5-16 golden_carrot*1-3 saddle lead*2-5 farmersdelight:horse_feed*2-6 farmersdelight:straw*6-18 dye:leather_horse_armor name_tag brush water_bucket',
'taproom':'croptopia:beer*4-11 croptopia:mead*3-9 farmersdelight:apple_cider*3-8 croptopia:wine*2-7 bread*3-9 croptopia:cheese*2-7 potato*5-15 croptopia:sausage*3-9 glass_bottle*5-14 apple*4-12 croptopia:hops*5-15 croptopia:barley*5-16 pumpkin_pie*1-4 cooked_porkchop*2-6 candle*2-6',
'wine':'croptopia:wine*4-13 croptopia:grape*8-24 croptopia:grape_juice*3-9 glass_bottle*6-18 croptopia:mead*2-7 croptopia:cherry*4-12 farmersdelight:apple_cider*3-9 croptopia:cheese*2-7 oak_planks*3-9 candle*1-4 croptopia:elderberry*4-13 croptopia:beer*3-9',
'market':'cookie*5-16 croptopia:candied_nuts*4-12 croptopia:candy_corn*4-13 mcwholidays:candy_cane*2-7 ubesdelight:cookie_ginger*4-13 croptopia:doughnut*2-7 farmersdelight:hot_cocoa croptopia:roasted_nuts*4-13 croptopia:caramel*3-9 candle*2-6 croptopia:nutty_cookie*3-9 croptopia:fruit_cake croptopia:brownies*2-7',
'markettill':'emerald*2-7 gold_nugget*6-19 iron_nugget*8-24 paper*3-9 mcwholidays:single_bell*1-2 candle*2-6 cookie*3-9 lantern*1-2 red_wool*1-4 white_wool*1-4 string*4-12 name_tag',
'trinketstall':'mcwholidays:red_ornament*2-6 mcwholidays:blue_ornament*2-6 mcwholidays:silver_ornament*2-6 mcwholidays:yellow_ornament*2-6 candle*3-9 amethyst_shard*2-7 mcwholidays:single_bell*1-3 glass_bottle*2-6 poppy*2-5 flower_pot*1-4 tamacraft:squeaky_ball glow_berries*3-9',
'frost':'snowball*7-16 packed_ice*3-9 mcwholidays:unmeltable_snow*3-9 mcwholidays:icicle*2-7 powder_snow_bucket spruce_log*4-13 candle*2-6 bread*2-6 rusticdelight:chocolate_coffee farmersdelight:hot_cocoa cookie*3-9 naturalist:fur*2-5 mcwholidays:snowman_with_top_hat coal*4-13 book*1-3',
'knits':'white_wool*5-17 red_wool*3-11 green_wool*3-11 blue_wool*3-11 yellow_wool*2-8 light_gray_wool*3-9 string*8-26 shears red_dye*2-7 green_dye*2-7 blue_dye*2-7 white_carpet*3-9 mcwholidays:red_stocking*1-3 mcwholidays:white_stocking*1-3 rusticdelight:cotton_boll*5-16',
'gingerbread':'croptopia:flour*7-22 sugar*7-22 ubesdelight:cookie_ginger*4-13 ubesdelight:ginger*3-9 croptopia:cinnamon*3-9 honey_bottle*1-5 egg*4-13 croptopia:butter*3-9 mcwholidays:candy_cane*2-7 cookie*5-16 cocoa_beans*3-9 milk_bucket croptopia:candied_nuts*2-7 croptopia:vanilla*2-6 farmersdelight:honey_cookie*3-9',
'candles':'honeycomb*7-22 string*8-24 candle*3-9 white_candle*3-9 red_candle*3-9 blue_candle*3-9 green_candle*2-7 yellow_candle*2-7 purple_candle*2-7 red_dye*2-6 yellow_dye*2-6 honeycomb_block*1-3 glass_bottle*2-6 shears coal*3-9',
'lodge':'spruce_log*6-19 cooked_beef*2-7 cooked_porkchop*2-6 farmersdelight:hot_cocoa croptopia:trail_mix*3-9 bread*2-7 croptopia:cheese*2-6 potato*5-14 naturalist:fur*2-6 leather*2-6 torch*8-22 snowball*5-14 lead*1-2 mcwholidays:wooden_sled coal*5-16 honey_bottle*1-3',
'icefisher':'cod*4-12 salmon*4-13 ice*3-11 fishing_rod raft:fish_bait*4-12 string*4-12 bucket*1-2 croptopia:salt*4-12 cooked_salmon*2-6 cooked_cod*2-6 coal*4-12 lantern*1-2 naturalist:fur*1-4 bread*2-5 spruce_log*3-9',
'toyshop':'spruce_planks*8-24 red_dye*2-7 blue_dye*2-7 yellow_dye*2-7 string*4-13 white_wool*4-12 slime_ball*2-6 tamacraft:squeaky_ball tamacraft:feather_wand paper*4-13 iron_nugget*6-19 leather*2-6 shears stick*5-14 naturalist:plush_bear immersive_melodies:tiny_drum',
'toys':'tamacraft:void_kitten_plush tamacraft:tide_dragon_plush tamacraft:pebble_golem_plush tamacraft:ember_pup_plush tamacraft:frost_penguin_plush tamacraft:hex_toad_plush tamacraft:mimic_plush naturalist:plush_bear tamacraft:squeaky_ball tamacraft:squeaky_ball tamacraft:rock_candy*2-5 slime_ball*1-3 snowball*2-6 immersive_melodies:tiny_drum tamacraft:feather_wand firework_star',
'pets':'tamacraft:pet_kibble*5-16 tamacraft:fish_crackers*3-9 tamacraft:ember_jerky*2-7 tamacraft:glow_gummy*2-7 tamacraft:rock_candy*2-7 tamacraft:golden_biscuit*1-3 tamacraft:pet_brush tamacraft:squeaky_ball tamacraft:feather_wand tamacraft:laser_pointer string*2-6 cod*2-7 bone*2-6 name_tag',
'treats':'tamacraft:pet_kibble*9-28 tamacraft:pet_kibble*6-19 tamacraft:fish_crackers*4-13 tamacraft:ember_jerky*3-9 tamacraft:glow_gummy*3-9 tamacraft:rock_candy*3-9',
'laundry':'white_wool*2-6 light_blue_carpet*2-6 dye:leather_leggings dye:leather_chestplate water_bucket glass_bottle*2-5 mcwholidays:white_stocking sponge*1-2 string*2-6 slime_ball*1-3',
'bath':'sponge*1-3 potion:healing glass_bottle*2-6 white_carpet*2-6 pink_petals*3-9 honeycomb*2-5 white_candle*2-5 water_bucket raft:aloe_vera*1-3 croptopia:lemon*1-3 mcwholidays:pink_ornament',
'tea':'croptopia:tea*3-9 bowl*3-8 raft:rice*5-16 sugar*3-9 croptopia:tofu*2-6 dried_kelp*4-13 croptopia:sushi*2-7 farmersdelight:salmon_roll*2-6 rusticdelight:cherry_blossom_roll*1-3 croptopia:ginger*2-6 pink_petals*4-13 croptopia:tuna_roll*2-6 honey_bottle*1-3 bamboo*4-12 white_candle*1-4',
'explore':'map*1-3 compass spyglass torch*8-24 bread*3-9 cooked_beef*2-7 raft:rope*3-9 bucket bundle ladder*4-13 iron_pickaxe waystones:warp_scroll lead clock apple*3-9 lantern*1-3 paper*2-7 additionaladditions:barometer',
'herbs':'fern*3-9 sweet_berries*4-13 glow_berries*3-9 croptopia:basil*3-9 croptopia:tea*2-6 honey_bottle*1-5 glass_bottle*3-9 potion:healing potion:regeneration betternether:herbal_medicine red_mushroom*2-6 brown_mushroom*2-6 azure_bluet*3-9 cornflower*2-7 moss_block*2-6 croptopia:ginger*2-6 farmersdelight:tree_bark*3-9',
'ranger':'arrow*9-28 bow torch*7-22 cooked_beef*2-6 croptopia:trail_mix*3-9 raft:rope*3-9 lead*1-2 map compass leather*2-6 string*3-9 shears apple*3-9 naturalist:hide*1-4 spyglass flint_and_steel',
'birds':'wheat_seeds*8-24 beetroot_seeds*4-13 feather*5-16 egg*3-9 paper*4-13 ink_sac*1-3 spyglass sweet_berries*4-12 bread*2-5 stick*4-12 croptopia:walnut*3-9 naturalist:capture_net string*2-6 candle*1-3',
'dreams':'white_wool*3-9 cyan_carpet*2-6 candle*2-6 book*1-3 amethyst_shard*2-7 phantom_membrane feather*3-9 croptopia:tea*1-4 cookie*3-9 nameless_trinkets:fragile_cloud string*3-9 glow_berries*3-9 immersive_melodies:flute paper*2-6',
'kitty':'croptopia:popcorn*4-13 croptopia:potato_chips*4-13 croptopia:pizza*1-2 croptopia:lemonade*2-6 croptopia:nougat*3-9 cookie*4-13 croptopia:melon_juice*2-5 music_disc_cat music_disc_chirp snowball*4-16 arrow*8-24 croptopia:nutty_cookie*3-9 gold_nugget*5-16 paper*3-9',
'shells':'raft:seashell raft:conch_shell raft:starfish_orange raft:starfish_purple raft:starfish_red raft:coconut raft:pineapple raft:banana raft:sea_glass_shard raft:pearl raft:tropical_smoothie raft:shell_candle raft:pina_colada nautilus_shell raft:coconut_ice_cream raft:hibiscus',
'potitem':'amethyst_shard*3-9 raft:gold_coin*3-9 feather*2-6 emerald*1-3 cookie*4-12 flint*3-9 glow_berries*4-12 gold_nugget*6-18 croptopia:candied_nuts*4-12',
}
POOL={k:v.split() for k,v in P_.items()}
# ------------------------------------------------------------------ notes: key -> (title, author, pages)
N_={
'quill':("Captain's Log",'Navigator Quill',["Day 1\nClear sky, warm wind. We follow the balloons and count the islands below.\n\nSixteen so far. One of them was a whale.","Day 9\nCaptain Crackers ate the map of the south. We now call the south 'crumbs'.\n\nDay 10\nBought a new map in Marketstead.","Day 23\nMoored for repairs. The boiler hums, the cake is gone and nobody wants to leave.\n\nMaybe we stay a little longer."]),
'galleon':('The Last Voyage','The Old Captain',["If you can read this, the old lady did not sink after all.\n\nWe came home from the Endless Sea with a hull full of holes and a hold full of gold.","The good coins are below deck. Take one, leave one.\n\nAnd please be nice to the crabs. They were here first."]),
'rules':('House Rules','Marla',["The Golden Pumpkin\n\n1. Boots off the tables.\n2. No creepers at the bar.\n3. Whoever eats the last slice bakes the next pie.\n4. The dog is called Biscuit. He HAS eaten already."]),
'guests':('Guest Book','The Golden Pumpkin',["Room 1\nSlept like a stone.\n- Brann\n\nRoom 2\nThe rooster is early. Very early.\n- Ada","Room 3\nBest pie on all the islands.\n- Old Tamo\n\nRoom 3 again\nIt was only one slice. A big one.\n- Old Tamo"]),
'ginger':('Gingerbread, Done Right','Grandma Ginger',["Take more ginger than you dare.\n\nAdd sugar until you smile.\n\nBake until the whole street stands at your door. Then it is ready."]),
'toys':("The Toymaker's List",'The Toymaker',["Cat with a button eye: done.\n\nTwo snowmen: melted, do again.\n\nA dragon that does not burn the shelf: still trying.\n\nA sled for a very small penguin: done!"]),
'candle':('Which Light for Whom','The Candle Maker',["White for writing.\nRed for stories.\nBlue for those who cannot sleep.\nGreen for the garden door.\n\nAnd a yellow one for whoever is still on the way home."]),
'knits':('Order Book','Wool & Knits',["Grandpa Frost: one scarf, very long.\n\nThe lodge: nine socks, all left.\n\nThe Ice Fisher: a hat with ears, and one glove.\n\nThe llama: says she has a coat already."]),
'snow':('Snow Report','Snowy Peak Lodge',["Monday: snow.\nTuesday: snow.\nWednesday: a little sun, then snow.\n\nThe fire is lit, the cocoa is hot, and the sled stands at the door."]),
'bigone':('The Big One','The Ice Fisher',["It was THIS long. No, longer.\n\nIt looked at me, took the bait, the hook and my left glove, and swam away.\n\nI will be back tomorrow. With a new glove."]),
'frost':('Letters to Answer','Grandpa Frost',["Dear Grandpa Frost,\nwhy does snow crunch?\n\nBecause it is laughing, very quietly.\n\nYours,\nFrost","Dear Grandpa Frost,\nwhere do snowmen go in summer?\n\nTo the north, my dear. They come back round and well rested.\n\nYours,\nFrost"]),
'stars':('Star Journal','Zephyrine',["The stars are easy to count from up here. I always stop at seven hundred, because the tea gets cold.\n\nThe crooked floor is no mistake. It lets the thoughts roll to one side.","If the telescope points at the moon, do not turn it.\n\nMidnight sits behind it and waits for the moon to come down and play."]),
'mix':('Do Not Mix','Zephyrine',["Never stir twice to the left.\n\nNever leave the toad alone with the ladle.\n\nIf it turns green, add sugar. If it turns pink, run.\n\nIf it sings, call me."]),
'soups':('Soups for Bad Weather','The Widow of the Hill',["Fog Soup\nOne handful of fog, picked before sunrise. Salt.\n\nBone Broth\nAsk the bones first. Most of them do not mind.","Cobweb Noodles\nServe warm, and never alone.\n\nMushroom Something\nThe red ones are for looking at."]),
'mail':('Dear Neighbour','Zephyrine',["We just moved in over there, in the crooked tower.\n\nIf you hear singing at midnight, that is only the lab. If you see smoke, that is only lunch.\n\nCome by for tea!\nZephyrine"]),
'herbal':('Little Herbal','The Herbalist',["Mint for the head.\nFern for the bath.\nHoney for everything else.\nGlow berries for the way home.\n\nMoss goes wherever it wants. I have stopped arguing with it."]),
'trail':('Trail Notes','The Ranger',["The deer know me by now. The squirrels know my sandwiches.\n\nThe ladder holds. The rope at the lookout wants a new knot.\n\nSaw nobody all day. Very good day."]),
'dream':('Dream Diary','A Dreamer',["Last night I could fly, and far below me lay a whole world of islands with a light in every window.\n\nThen I woke up and looked outside.\n\nIt was still there."]),
'enchant':('On Enchanting','Elowen',["Books whisper. Fifteen of them whisper loud enough to teach you something.\n\nLapis for the ink, patience for the rest.\n\nAnd never enchant a thing you are angry with."]),
'compass':('The Isles by Compass','Elowen',["As seen from the Citadel\n\nNorth: the Winter Market, the airship on the way.\n\nNorth-west: Marketstead. Coral Cove lies far below it.\n\nNorth-east: the End Spire.","East: Beacon Hill, then the Ember Forge.\n\nSouth-east: Tech Isle.\n\nSouth: Harvest Isle.\n\nSouth-west: the Crooked Tower, then Hollow Hill.\n\nWest: the Villa, then the Sakura Garden.","And the Wild Island? West and a little south, where the treetops are higher than the roofs.\n\nIf you are lost, look for the balloons."]),
'town':('Marketstead Chronicle','The Librarian',["First there was one tent, and in it a man who sold carrots. He said this would never be a town.\n\nToday he has a house with two chimneys and a very big hat."]),
'power':('Shift Book: Power','Engineer Ada',["The fusion reactor on Tech Isle runs day and night and fills one shared store.\n\nBlack Interdimensional SUs take from that store, wherever a machine needs it.\n\nThe tall tower in this hall is the reserve."]),
'store':('Shift Book: Storage','Engineer Ada',["Everything ends up in the vault: farms, quarries, workshops.\n\nAny terminal shows all of it. An Advanced Wireless Terminal from Beacon Hill shows it anywhere in this world."]),
'halls':('Shift Book: Halls','Engineer Ada',["The teal hall and the steelworks wake up when somebody walks in, and rest again afterwards.\n\nThe refinery waits for its levers.\n\nThe nuclear plant starts when you step inside. Be polite to it."]),
'stops':('Shift Book: It Stopped!','Engineer Ada',["1. Is the stock full? Take some out.\n\n2. Is nobody there? Halls sleep when they are empty.\n\n3. Did the server just start? Give the terminals a minute.\n\n4. Have a cookie. Look again."]),
'boiler':('Boiler Manual','The Stoker',["Red needle: good.\n\nRed needle and smoke: still good.\n\nRed needle, smoke and a whistle: tell the captain.\n\nNo needle at all: tell everybody."]),
'deep':('Rules of The Deep','The Foreman',["Helmet on. TNT off.\n\nIf the floor is missing, the quarry was here first.\n\nIf the wall glitters, say thank you before you dig."]),
'cellar':('Cellar Book','The Cellar Master',["First barrel: apple, sweet.\nSecond barrel: grape, dry.\nThird barrel: nobody knows. It hums.\n\nPlease do not knock on the third barrel."]),
'tea':('The Way of Tea','Hana',["First the water.\nThen the leaves.\nThen silence, as long as a cloud needs to cross the pond.\n\nThen cake."]),
'waves':('Wave Report','The Surf Shack',["Small waves, big coconuts.\n\nBoards: one shell a day.\nThe red one is fast.\nThe blue one is faster.\nThe yellow one is mine."]),
'keeper':("Keeper's Notes",'Keeper Fenn',["The lamp turns by itself now. I still climb up every evening.\n\nSomebody has to say good night to the ships."]),
'price':('Barter List','Marketstead',["One good story: one apple.\nTwo good stories: one pie.\nA song: warm soup.\nA song with a dance: warm soup and a chair.\n\nEmeralds are fine, too."]),
'birds':('Feather Count','The Bird Watcher',["Monday: nine parrots.\nTuesday: nine parrots and a hat.\n\nWednesday: eight parrots. The hat is gone as well.\n\nI have a suspicion."]),
'farm':('Miller’s Almanac','The Miller',["Sow when the swallows come. Mill when the wind comes. Sleep when neither comes.\n\nThe grain goes up, the flour comes down, and I am always on the wrong floor."]),
}
# books that stand in the shelves of the library: one page each
LIB=[("A Short History of Slime",'P. Bounce',"In the beginning it was green. Then it hopped.\n\nNot much has happened since, and nobody has complained."),("Knots",'Old Tamo',"There are forty-one good knots and one bad one.\n\nThe bad one is in your shoelace."),
 ("The Polite Creeper",'Anonymous',"He always knocked first. That was the problem."),("Fifty Soups",'Marla',"Soup one: water, and a good stone.\n\nSoup two: as before, without the stone.\n\nThe other forty-eight have vegetables."),
 ("Stars over the Citadel",'Zephyrine',"The Pickaxe, the Sleeping Cat, the Little Boat.\n\nWhoever finds all three may make a wish. Whoever finds a fourth may name it."),("Bees and Manners",'The Beekeeper',"Hum when you come near. Say what you want. Never take the last comb.\n\nThis works with people, too."),
 ("How to Tame a Cloud",'Cloudberry',"Lie down in the grass. Wait.\n\nThe rest is up to the cloud."),("The Art of the Door",'A Builder',"A house begins with its door. Two blocks high and one wide, that is the rule.\n\nThe rest of this book is about the exceptions."),
 ("Songs of the Endless Sea",'Teo',"Heave, ho, the wind is slow,\nthe shark is under the bow, oh!\nHe wants the raft, he wants the pie,\nhe gets the oar between the eye."),("101 Uses for a Stick",'The Ranger',"1. Torch.\n2. Fishing rod.\n3. Pointing at things.\n\nThe others are left to the reader."),
 ("Where the Wind Sleeps",'Elowen',"Under the bridges, in empty bottles, and behind the third balloon.\n\nTread softly."),("Moss: A Love Story",'The Herbalist',"It was a small stone. It was a patient moss.\n\nTwo hundred years later they are very happy.")]
ENCH=['unbreaking','efficiency','protection','feather_falling','respiration','sharpness','power','lure','luck_of_the_sea','projectile_protection','fire_protection','smite','thorns']
DYES=[0x9933CC,0x3AB3DA,0xF38BAA,0x80C71F,0xFED83D,0xF9801D,0xB02E26,0x3C44AA,0x835432,0x5E7C16,0x9D9D97,0xF9FFFE,0x169C9C]
def esc(t): return t.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
def bookitem(title,author,pages): return 'id:"minecraft:written_book",count:1,components:{"minecraft:written_book_content":{title:"%s",author:"%s",pages:[%s]}}'%(esc(title),esc(author),','.join('{raw:"%s"}'%esc(p) for p in pages))
def note(k): NOTED.add(k); return bookitem(*N_[k])
MAXS=json.load(open(STACK)) if os.path.exists(STACK) else {}
def item(R,t):
    """one entry of a pool as item data"""
    if t.startswith('potion:'): return 'id:"minecraft:potion",count:1,components:{"minecraft:potion_contents":{potion:"minecraft:%s"}}'%t[7:]
    if t.startswith('ench:'): _,k,l=t.split(':'); return 'id:"minecraft:enchanted_book",count:1,components:{"minecraft:stored_enchantments":{"minecraft:%s":%s}}'%(k,l)
    if t.startswith('dye:'): return 'id:"minecraft:%s",count:1,components:{"minecraft:dyed_color":%d}'%(t[4:],R.choice(DYES))
    i,_,n=t.partition('*'); i=i if ':' in i else 'minecraft:'+i; USED.add(i); a,b=([int(q) for q in n.split('-')] if n else (1,1)); c=R.randint(a,b); return 'id:"%s",count:%d'%(i,min(c,MAXS.get(i,64)))
def items(R,pool,n,size,notes=()):
    """n different things of a pool in random places; notes come on top"""
    L=POOL[pool][:]; R.shuffle(L); L=L[:n]; q=[item(R,t) for t in L]+[note(k) for k in notes]; q=q[-size:]; S=sorted(R.sample(range(size),len(q))); R.shuffle(q)
    return list(zip(S,q))
def data(L): return '[%s]'%','.join('{Slot:%db,%s}'%(s,q) for s,q in L)
# ------------------------------------------------------------------ which kind of furniture: regex -> role
ROLE=[(r'chiseled_bookshelf$','shelfbooks'),(r'raft:(palm|teak)_shelf$','three'),(r'decorated_pot$','pot'),(r'brewing_stand$','brew'),(r'lectern$','lectern'),(r'farmersdelight:cutting_board$','board'),(r'farmersdelight:cooking_pot$','stew'),(r'serving_plate$','plate'),
 (r'pet_portrait$','portrait'),(r'food_bowl$','bowl'),(r'mailbox','mail'),(r'treat_dispenser$','treats'),(r'toy_box$','toys'),(r'_urn$','urn'),(r'fruit_basket$','fruitbowl'),(r'fridge','fridge'),(r'wardrobe|closet','clothes'),(r'nightstand|bedside','night'),
 (r'desk|drawer_with_books','desk'),(r'bookshelf','books'),(r'counter|kitchen_cabinet|(top|bottom|middle|sink)_cabinet','kitchen'),(r'wine_cabinet','wine'),(r'drawer','drawer'),(r'cabinet','china'),(r'barrel$|crate$|basket$|chest$','goods')]
NOT=re.compile(r'filing_cabinet|ender_chest|upgraded-iron|oven|smoker|furnace|campfire|pedestal|milk_jar|counter_left|supply_barrel|barrel_tank|fishing_barrel|laundry_basket|pet_basket|traveler|present|stocking|sofa|chair|sink$|cookingforblockheads:cutting|coral_vase|vase$|_crop$|desk_fan|hopper')
# places: name, x0,x1, z0,z1, y0,y1, pools by role ('goods' for barrels and the like), notes by role
def B_(*a,**k): return a,k
PLACES=[
 # Citadel and what lies below
 ('deep mine',70,74,15,19,117,121,dict(goods='ores'),dict(goods='deep')),('works west',40,55,58,70,133,138,dict(goods='factory'),{}),('works east',68,80,58,70,133,138,dict(goods='factory'),{}),
 ('game room',30,42,-60,-48,139,145,dict(goods='kitty',drawer='curios',desk='kitty',kitchen='kitty'),{}),('expedition',30,42,-12,0,139,145,dict(goods='explore',desk='explore'),{}),('wine cellar',78,90,-12,0,139,145,dict(goods='wine',wine='wine'),dict(goods='cellar')),
 ('kitchen',26,48,-28,-22,165,170,dict(goods='pantry'),{}),('study',78,92,-60,-48,165,170,dict(goods='alchemy',desk='desk'),{}),('lounge',30,42,-60,-48,165,170,dict(goods='pantry',drawer='curios'),{}),('workshop',30,42,-13,0,165,170,dict(goods='tools'),{}),
 ('pet parlour',82,92,-12,0,165,170,{},{}),('garden room',78,90,-61,-47,180,184,dict(goods='garden'),{}),('store room',30,42,-61,-47,180,184,dict(china='pantry',goods='tools'),{}),('music room',78,90,-12,0,180,184,dict(goods='kitty'),{}),('jewel room',78,92,-61,-47,202,208,dict(drawer='jewel'),{}),
 ('enchanting',78,92,-61,-47,194,198,{},{}),('gallery bath',30,42,-61,-47,194,198,dict(china='bath'),{}),('map room',30,42,-12,0,202,208,dict(desk='desk'),{}),('bedrooms',78,92,-12,0,194,208,dict(goods='pantry',china='clothes'),{}),
 # Coral Cove
 ('sunken vault',-172,-160,-160,-150,50,58,dict(goods='treasure'),{}),('raft Wanderer',-172,-158,-192,-178,60,70,dict(goods='hold'),{}),('raft base',-158,-136,-162,-145,60,70,dict(goods='dock'),{}),('fishery',-158,-145,-144,-130,60,68,dict(goods='fishery'),{}),('container yard',-128,-114,-136,-124,60,70,dict(goods='harbour'),{}),
 ('harbour',-124,-110,-180,-166,64,72,dict(goods='dock'),dict(goods='keeper')),('captain',-112,-100,-121,-110,64,72,dict(goods='treasure',night='night'),dict(goods='galleon')),('galley deck',-112,-100,-148,-140,58,64,dict(goods='galley'),{}),('crew deck',-112,-100,-140,-121,58,64,dict(goods='crew'),{}),('treasure room',-112,-100,-121,-110,58,64,dict(goods='treasure'),{}),
 ('gun deck',-112,-100,-150,-110,64,72,dict(goods='hold'),{}),('surf shack',-172,-154,-220,-208,64,74,dict(goods='surf'),dict(goods='waves')),('huts',-200,-180,-190,-148,62,70,dict(goods='beach'),{}),('beach bar',-192,-174,-122,-112,64,72,dict(goods='beach'),{}),
 # Harvest Isle
 ('tavern',24,44,144,160,145,151,dict(goods='taproom',kitchen='taproom',wine='wine'),dict(goods='rules')),('tavern rooms',24,46,144,160,151,158,dict(),dict(night='guests')),('mill',-14,2,196,216,146,150,dict(goods='grain'),dict(goods='farm')),('granary',-14,2,196,216,153,159,dict(goods='seeds'),{}),('miller',-14,2,196,216,161,176,dict(goods='pantry'),{}),('barn',84,92,160,170,146,152,dict(goods='stable'),{}),
 # Hollow Hill, manor
 ('manor kitchen',-80,-64,178,190,174,180,dict(goods='witch',china='witch'),{}),('manor',-95,-64,178,196,174,190,dict(desk='witch',books='books',goods='witch'),{}),
 # Marketstead: stalls below, flats above
 ('smith',-113,-108,-212,-206,172,176,dict(kitchen='smith'),{}),('archeologist',-107,-102,-212,-206,172,176,dict(kitchen='archeology'),{}),('librarian',-101,-96,-212,-206,172,176,dict(kitchen='desk'),{}),('cleric',-95,-90,-212,-206,172,176,dict(kitchen='alchemy'),{}),('enderian',-89,-84,-212,-206,172,176,dict(kitchen='endgoods'),{}),
 ('butcher',-120,-111,-206,-198,172,176,dict(kitchen='leatherworker',goods='butcher'),{}),('farmer',-120,-111,-198,-192,172,176,dict(kitchen='flowers',goods='veg'),{}),('fisher',-120,-111,-192,-184,172,176,dict(kitchen='sea',goods='fish'),{}),('fletcher',-84,-78,-203,-198,172,176,dict(kitchen='arms'),{}),('netherian',-84,-78,-198,-192,172,176,dict(kitchen='nethergoods'),{}),('miner',-84,-78,-192,-186,172,176,dict(kitchen='mine'),{}),
 ('digger',-104,-101,-206,-200,172,176,dict(goods='archeology'),{}),('jeweler',-109,-104,-206,-200,172,176,dict(goods='jewel'),{}),('cook',-108,-102,-189,-183,172,176,dict(goods='cook'),{}),('beekeeper',-94,-88,-189,-183,172,176,dict(goods='bee'),{}),('inn',-84,-76,-186,-170,172,176,dict(goods='taproom',kitchen='taproom'),dict(goods='price')),('arms',-108,-102,-168,-162,172,176,dict(goods='arms'),{}),
 # Sakura, airship, tower
 ('sakura kitchen',-232,-208,-8,6,168,174,dict(goods='tea',china='tea'),dict(goods='tea')),('pagoda',-242,-226,-32,-14,176,200,dict(goods='tea'),{}),('ship cabin',-29,-20,-153,-143,191,196,dict(goods='explore'),{}),('engine room',-20,-12,-153,-143,191,196,dict(goods='engine'),dict(goods='boiler')),('ship galley',-46,-30,-153,-143,191,196,dict(goods='galley',china='china'),{}),('ship deck',-46,-12,-156,-140,196,202,dict(goods='hold'),{}),
 ('tower hall',-58,-38,78,94,186,193,dict(goods='herbs',kitchen='herbs'),{}),('tower lab',-58,-38,78,94,202,208,dict(goods='alchemy'),dict(goods='mix')),('observatory',-58,-38,78,94,226,232,dict(desk='desk'),{}),
 # Wild Island
 ('dreamers',-180,-160,92,104,213,222,dict(goods='dreams',china='dreams'),dict(goods='dream')),('herbalist',-150,-134,44,60,216,224,dict(goods='herbs',china='herbs'),dict(goods='herbal')),('ranger',-176,-156,56,72,219,227,dict(goods='ranger',china='explore',kitchen='galley'),dict(goods='trail')),('watcher',-152,-134,76,90,222,230,dict(goods='birds',china='birds'),dict(goods='birds')),
 # Winter Market: seven houses, six stalls
 ('gingerbread',48,62,-172,-154,175,181,dict(goods='gingerbread',kitchen='gingerbread',books='books'),dict(kitchen='ginger')),('gingerbread up',48,62,-172,-154,181,190,dict(clothes='winterclothes',goods='winterclothes'),{}),('knits',36,50,-193,-180,175,181,dict(goods='knits',kitchen='knits'),dict(goods='knits')),('knits up',36,50,-193,-180,181,190,dict(clothes='winterclothes',goods='knits'),{}),
 ('frost',46,60,-214,-196,175,181,dict(goods='frost'),{}),('frost up',46,60,-214,-196,181,186,dict(clothes='winterclothes',goods='winterclothes'),dict(goods='frost')),('frost attic',46,60,-214,-196,186,192,dict(kitchen='toyshop',desk='toyshop'),{}),('candles',70,82,-222,-210,175,181,dict(goods='candles',kitchen='candles'),dict(goods='candle')),('candles up',70,82,-222,-210,181,190,dict(clothes='winterclothes',goods='winterclothes'),{}),
 ('lodge',86,102,-216,-202,175,181,dict(goods='lodge'),{}),('lodge up',86,102,-216,-202,181,190,dict(clothes='winterclothes',goods='winterclothes'),dict(goods='snow')),('toymaker',98,114,-194,-176,176,182,dict(goods='toyshop',kitchen='toyshop'),{}),('toymaker up',98,114,-194,-176,182,187,dict(clothes='winterclothes',goods='winterclothes'),dict(goods='toys')),('toymaker attic',98,114,-194,-176,187,194,dict(goods='toyshop',kitchen='toyshop'),{}),
 ('icefisher',92,106,-170,-158,175,181,dict(goods='icefisher'),dict(goods='bigone')),('icefisher up',92,106,-170,-158,181,190,dict(clothes='winterclothes',goods='winterclothes'),{}),('winter stall',58,92,-200,-168,175,180,dict(goods='market'),{}),
 # Villa
 ('villa laundry',-152,-148,-42,-38,172,177,dict(kitchen='laundry'),{}),('villa bath',-150,-142,-48,-42,177,182,dict(kitchen='bath',clothes='bath'),{}),('villa kitchen',-152,-144,-63,-51,172,177,dict(kitchen='kitchen'),{}),
]
BIG=dict(goods=(7,13),kitchen=(4,8),fridge=(9,14),clothes=(4,8),night=(2,4),desk=(3,7),books=(5,10),drawer=(4,8),china=(5,9),wine=(5,9),toys=(5,8),treats=(3,5),urn=(2,4),fruitbowl=(7,10))
DEF=dict(goods='pantry',kitchen='kitchen',fridge='fridge',clothes='clothes',night='night',desk='desk',books='books',drawer='clothes',china='china',wine='wine',toys='toys',treats='treats',urn='crypt',fruitbowl='fruit')
def role(k):
    if NOT.search(k): return None
    r=next((r for p,r in ROLE if re.search(p,k)),None)
    return r if r not in BIG or RES.get(k,{}).get('n',0)>0 or re.match(r'cookingforblockheads:(\w+_)?(counter|cabinet|fridge|fruit_basket)$',k) else None      # only what the game itself calls a container
def place(x,y,z): return next((q for q in PLACES if q[1]<=x<=q[2] and q[3]<=z<=q[4] and q[5]<=y<=q[6]),None)
TECH=re.compile(r'hopper|cable|connector|pipe|conveyor|proxy|interface|chute|dropper|comparator|observer|repeater|redstone|quarry|crusher|pulver|generator|collector|terminal|trim$|toms_storage|storagedrawers|techreborn|energizedpower|rftools|easy_mob|rail$|piston|crafter')
def busy(x,y,z):
    """touches a machine, a hopper or, through other containers, the storage net"""
    todo=[(x,y,z)]; seen={(x,y,z)}
    while todo and len(seen)<60:
        a,b,c=todo.pop()
        for i,j,k in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
            p=(a+i,b+j,c+k)
            if p in seen: continue
            n=name(get(*p)) or ''
            if TECH.search(n) and 'railing' not in n: return n
            if role(n) in BIG or role(n)=='shelfbooks': seen.add(p); todo.append(p)
    return ''
LECT={(50,136,6):'power',(55,136,6):'store',(65,136,6):'halls',(70,136,6):'stops',(-100,173,-209):'town',(-68,176,187):'soups',(-25,193,-151):'quill',(82,195,-49):'enchant',(41,204,-5):'compass',(-47,227,83):'stars'}
PORT={158:('tide_dragon','Splash'),160:('void_kitten','Luna'),162:('pebble_golem','Rocky'),164:('ember_pup','Cinder'),166:('desert_dragon','Sandy'),168:('mimic','Chompy'),170:('jungle_dragon','Kiwi'),172:('sculk_wisp','Echo')}
STEW={(31,148,148):'farmersdelight:beef_stew',(32,167,-27):'farmersdelight:vegetable_soup',(36,167,-27):'farmersdelight:pumpkin_soup',(-224,171,3):'farmersdelight:noodle_soup',(-106,173,-187):'farmersdelight:chicken_soup',(94,178,-213):'farmersdelight:beef_stew',(49,178,-203):'farmersdelight:chicken_soup',(-161,222,60):'farmersdelight:fish_stew',(56,178,-159):'farmersdelight:pumpkin_soup'}
BOARD={(-107,61,-128):'cod',(33,148,148):'bread',(34,167,-27):'farmersdelight:cabbage',(-225,171,2):'salmon',(-161,222,61):'carrot'}
def set_(x,y,z,nb): assert (x,y,z) not in kit.BE or not kit.BE[(x,y,z)],(x,y,z); kit.BE[(x,y,z)]=nb
def fill():
    K=json.load(open(LIST)); HOME=set(); done=collections.Counter(); left=collections.Counter(); noted=set()
    for k in K:
        r=role(k)
        if not r: SKIP[k]+=len(K[k]); continue
        for x,y,z in K[k]:
            if name(get(x,y,z))!=k or kit.BE.get((x,y,z)): left[k]+=1; continue
            R=random.Random(f'{x},{y},{z}'); q=place(x,y,z); w=busy(x,y,z) if r in BIG else ''
            if w: SKIP[f'{k} at {w}']+=1; continue
            st_=kit.S[get(x,y,z)]; what=None
            if r=='shelfbooks':
                L=[]
                for i in range(6):
                    if f'slot_{i}_occupied=true' not in st_: continue
                    t=R.random(); L.append((i,bookitem(*(lambda b:(b[0],b[1],[b[2]]))(R.choice(LIB))) if t<.13 else 'id:"minecraft:enchanted_book",count:1,components:{"minecraft:stored_enchantments":{"minecraft:%s":1}}'%R.choice(ENCH) if t<.27 else 'id:"minecraft:book",count:1'))
                if L: set_(x,y,z,'{Items:%s}'%data(L)); what='books'
            elif r=='three': set_(x,y,z,'{Items:%s}'%data([(i,item(R,t)) for i,t in enumerate(R.sample(POOL['shells'],3))])); what='shells'
            elif r=='pot': set_(x,y,z,'{item:{%s}}'%item(R,R.choice(POOL['potitem']))); what='potitem'
            elif r=='brew':
                n=[i for i in range(3) if f'has_bottle_{i}=true' in st_] or [0,2]; set_(x,y,z,'{Fuel:16b,Items:%s}'%data([(i,item(R,'potion:'+R.choice(['healing','swiftness','night_vision','slow_falling','regeneration','water_breathing','fire_resistance','leaping']))) for i in n]+[(4,'id:"minecraft:blaze_powder",count:%d'%R.randint(1,5))])); what='potions'
            elif r=='board': set_(x,y,z,'{Inventory:{Items:[{Slot:0b,%s}]}}'%item(R,BOARD.get((x,y,z),'bread'))); what='board'
            elif r=='stew':
                if (x,y,z) in STEW: set_(x,y,z,'{Inventory:{Items:[{Slot:6b,id:"%s",count:%d}]},Container:{id:"minecraft:bowl",count:1}}'%(STEW[(x,y,z)],R.randint(4,9))); what='stew'
            elif r=='plate': set_(x,y,z,'{food:{%s}}'%item(R,R.choice(['raft:seafood_chowder','raft:island_curry','raft:chili_crab']))); what='plate'
            elif r=='portrait' and x==-201 and z in PORT: set_(x,y,z,'{species:"%s",name:"%s",backpack:0b}'%PORT[z]); what='portrait'
            elif r=='bowl': put1(x,y,z,'tamacraft:food_bowl[fill=3]'); what='bowl'
            elif r=='mail': set_(x,y,z,'{Items:[{Slot:0b,%s}]}'%note('mail')); what='mail'
            elif r=='lectern' and (x,y,z) in LECT: put1(x,y,z,st_.replace('has_book=false','has_book=true'),'{Book:{%s},Page:0}'%note(LECT[(x,y,z)])); what='lectern'
            elif r=='lectern' and (x,y,z)==(55,166,-25):
                import d_guide; put1(x,y,z,st_.replace('has_book=false','has_book=true'),d_guide.book()); what='lectern'
            elif r in BIG:
                o=q[7] if q else {}; P=o.get(r) or (o.get('clothes') if r=='drawer' else None) or DEF[r]; ns=[]; key=(q[8] if q else {}).get(r)
                if key and key not in noted: noted.add(key); ns=[key]; WHERE[key]=(k.split(':')[1],x,y,z)
                size=RES.get(k,{}).get('n') or 27; a,b=BIG[r]; n=max(1,min(R.randint(a,b),size-len(ns)-(2 if size>9 else 0))); L=items(R,P,n,size,ns)
                if k=='minecraft:chest' and q and q[0]=='winter stall': L=items(R,'markettill',R.randint(5,8),size)
                set_(x,y,z,('{ItemHandler:{Items:%s}}' if k.startswith('cookingforblockheads:') else '{Items:%s}')%data(L)); what=P
            if what: SEEN[what]+=1; done[(q[0] if q else '-',r)]+=1; LOST.append((k,x,y,z)) if not q and r=='goods' else None
            else: left[k+' ('+r+')']+=1
    # the metal chests in the citadel's rooms (those of the storage hall stay empty: they belong to the storage net)
    for p,(P,m) in {(32,181,-57):('ores',12),(34,181,-59):('tools',14),(41,204,-52):('dreams',9),(89,204,-52):('jewel',12),(83,166,-59):('alchemy',12),(35,204,-1):('explore',14),(41,166,-4):('tools',12)}.items():
        assert (name(get(*p)) or '').startswith('upgraded-iron-chests:') and not busy(*p),(p,busy(*p)); R=random.Random(str(p)); set_(*p,'{Items:%s}'%data(items(R,P,m,54))); SEEN[P]+=1
    # two fridges of the citadel kitchen: the lower halves were written with the wrong key
    for p in((28,166,-24),(35,166,-24)):
        if 'white_fridge' in (name(get(*p)) or ''): R=random.Random(str(p)); set_(*p,'{ItemHandler:{Items:%s}}'%data(items(R,'fridge',12,27))); SEEN['fridge']+=1
    I=json.load(open(HERE+'/../../maj/rc181/regdump.json'))['items']; bad=sorted(i for i in USED if i not in I)
    print('filled',sum(SEEN.values()),dict(SEEN.most_common())); print('left alone',dict(SKIP.most_common(60))); print('not filled',dict(left)); print('no such item',bad); print('notes not placed',sorted(set(N_)-NOTED))
    print('without a place of their own',{k:v for k,v in done.items() if k[0]=='-'},LOST[:12]); print('notes at',WHERE)
    return done
if __name__=='__main__':
    import d_guide
    for k,(t,a,P) in N_.items():
        for i,p in enumerate(P):
            n=d_guide.lines(p); print(('TOO LONG ' if n>14 else '')+f'{k} {i+1}: {n} lines') if n>12 else None
        assert len(t)<=32,(k,t)
    for t,a,p in LIB: assert len(t)<=32 and d_guide.lines(p)<=14,t
    I=json.load(open(HERE+'/../../maj/rc181/regdump.json')); A=set()
    for k,L in POOL.items():
        for t in L:
            if t.split(':')[0] in('potion','ench','dye'): continue
            i=t.split('*')[0]; A.add(i if ':' in i else 'minecraft:'+i)
    print(len(A),'items; unknown:',sorted(i for i in A if i not in I['items'])); json.dump(sorted(i for i in A if i in I['items']),open(HERE+'/../out/stuff.items.json','w'))
