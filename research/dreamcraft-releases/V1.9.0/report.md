# Release check V1.9.0

- Client: `Dreamcraft 26.3 V1.9.0.zip`
- Server: `Dreamcraft 26.3 V1.9.0 Server Pack.zip`
- Compared with: V1.8.1
- Result: **PASS**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version | PASS | client 'V1.9.0', server folder 'Dreamcraft 26.3 V1.9.0 Server' |
| release files | client and server pack carry the same quest book | PASS | 23 chapters, 636 quests |
| release files | config files in both packs are the same | PASS | 117 shared files |
| release files | no player files in the client pack (an update would overwrite them) | PASS | none |
| release files | no world or player files in the server pack | PASS | none |
| continuity | quest progress of V1.8.1 is kept (no chapter, quest or task id gone) | PASS | 600 quests before, 636 now |
| continuity | claimed rewards of V1.8.1 stay claimed (no reward id gone) | PASS | 716 rewards before |
| continuity | no mod of V1.8.1 is gone (client pack) | PASS | 330 mods before, 335 now |
| continuity | no mod of V1.8.1 is gone (server pack) | PASS | 269 mods before, 272 now |
| release files | client and server pack have the same version of every shared mod | PASS | 264 shared mods |
| release files | the test client runs the Fabric API of the pack | PASS | test client 0.170.0+26.3 (fabric_version in gradle.properties), pack 0.170.0+26.3 |
| release files | every language loads (no broken lang file of a mod stops a whole language) | PASS | the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by debugify-26.3.0.0.jar (not JSON (Expecting ',' delimiter: line 78 column 1 (char |
| new world (singleplayer) | a new world is created | PASS | in 91 s |
| new world (singleplayer) | the new world is drawn | PASS | after 103 s |
| new world (singleplayer) | worldgen of minecraft:overworld has the terralith biomes | PASS | NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90} |
| new world (singleplayer) | worldgen of minecraft:the_end has the betterend biomes | PASS | WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | worldgen of minecraft:the_nether has the betternether biomes | PASS | WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1} |
| new world (singleplayer) | the Endless Sea dimension exists | PASS | dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim] |
| new world (singleplayer) | J opens the quest book | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| new world (singleplayer) | the quest book has every chapter and quest of the release | PASS | 23 chapters, 636 quests (release files: 23, 636) |
| new world (singleplayer) | quest progress reaches the player | PASS | quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true |
| new world (singleplayer) | new chunks generate and draw in minecraft:overworld | PASS | at 2400 -1800: 49/49 chunks generated, drawn true, 11 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_nether | PASS | at 600 600: 49/49 chunks generated, drawn true, 24 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_end | PASS | at 1400 900: 49/49 chunks generated, drawn true, 7 s |
| new world (singleplayer) | new chunks generate and draw in raft:raftdim | PASS | at 300 300: 49/49 chunks generated, drawn true, 10 s |
| new world (singleplayer) | no unknown ERROR in the singleplayer log | PASS | 28 known |
| quest book | every item, mob, place and advancement the quest book names exists in the game | PASS | 903 ids |
| registries | no item of V1.8.1 is gone | PASS | 22831 before, 23497 now |
| registries | no block of V1.8.1 is gone | PASS | 19835 before, 20082 now |
| registries | no entity of V1.8.1 is gone | PASS | 475 before, 475 now |
| registries | no block entity type of V1.8.1 is gone | PASS | 567 before, 581 now |
| registries | no enchantment of V1.8.1 is gone | PASS | 84 before, 86 now |
| registries | no mob effect of V1.8.1 is gone | PASS | 157 before, 157 now |
| registries | no potion of V1.8.1 is gone | PASS | 102 before, 102 now |
| registries | no villager profession of V1.8.1 is gone | PASS | 35 before, 35 now |
| registries | no biome of V1.8.1 is gone | PASS | 242 before, 242 now |
| registries | no structure of V1.8.1 is gone | PASS | 1090 before, 1090 now |
| registries | no dimension of V1.8.1 is gone | PASS | 5 before, 5 now |
| singleplayer crafting | 2x2 log shows planks | PASS | result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty] |
| singleplayer crafting | 2x2 planks taken out | PASS | minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty |
| singleplayer crafting | 2x2 two planks show sticks | PASS | result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty] |
| singleplayer crafting | 2x2 sticks taken out | PASS | minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty |
| singleplayer crafting | 2x2 four planks show a crafting table | PASS | result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks] |
| singleplayer crafting | 2x2 crafting table taken out | PASS | minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty |
| singleplayer crafting | 2x2 birch logs show planks | PASS | result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty] |
| singleplayer crafting | 2x2 shift-click crafts all logs | PASS | minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty |
| singleplayer crafting | crafting table opens | PASS | net.minecraft.client.gui.screens.inventory.CraftingScreen |
| singleplayer crafting | 3x3 log shows planks | PASS | result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty] |
| singleplayer crafting | 3x3 planks taken out | PASS | minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty |
| singleplayer crafting | 3x3 planks and sticks show a wooden pickaxe | PASS | result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:stick empty] |
| singleplayer crafting | 3x3 pickaxe taken out | PASS | minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty |
| singleplayer crafting | 3x3 Graveyard white bone staff after owning a staff | PASS | result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:lower_bone_staff empty] |
| singleplayer crafting | 2x2 Graveyard charred log shows planks | PASS | result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty] |
| singleplayer crafting | 2x2 charred planks taken out | PASS | graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty |
| singleplayer crafting | 2x2 two charred planks show sticks | PASS | result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty] |
| singleplayer crafting | 2x2 Graveyard stripped scorched wood shows planks | PASS | result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood] |
| singleplayer crafting | every log gives something in the 2x2 grid | PASS | 179 logs, without a result: [croptopia:cinnamon_log, croptopia:stripped_cinnamon_log, croptopia:cinnamon_wood, croptopia:stripped_cinnamon_wood, betternether:gloomwood_transition_log, betternether:gloomwood_transition_stripped_log] (by desi |
| singleplayer crafting | every plank pair gives sticks in the 2x2 grid | PASS | 58 planks, other results: [] |
| singleplayer crafting | every crafting recipe is found by the recipe manager | PASS | 0 not found: [] |
| singleplayer crafting | every crafting recipe gives something | PASS | 0 give nothing: [] |
| cooking table | Cooking for Blockheads cooking table | PASS | recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true |
| rejoin (singleplayer) | singleplayer: first join: the player stands | PASS | drawn true, y 123.0 -> 123.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 96, server: chunk loaded, entity-ticking, y, chunks = true,true,123.0,1310 |
| rejoin (singleplayer) | singleplayer: main menu and back 1: the player stands | PASS | drawn true, y 123.0 -> 123.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 184, server: chunk loaded, entity-ticking, y, chunks = true,true,123.0,1499 |
| rejoin (singleplayer) | singleplayer: main menu and back 2: the player stands | PASS | drawn true, y 123.0 -> 123.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 255, server: chunk loaded, entity-ticking, y, chunks = true,true,123.0,1675 |
| rejoin (singleplayer) | singleplayer: the trip takes the player to new land | PASS | at x -1376, z 1037 (trip to -1400, 1100) |
| rejoin (singleplayer) | singleplayer: after a trip to new land: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 399, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| rejoin (singleplayer) | singleplayer: main menu and back after the trip: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| loot crates | crates: empty inventory, one crate | PASS | 0 of 12 openings gave nothing |
| loot crates | crates: other cases | PASS | 0 of 8 openings gave nothing |
| key bindings | no unknown ERROR in the log of the new installation | PASS | 12 known |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-v |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | no key has a second binding that it did not have in V1.8.1 | PASS | 26 keys with more than one binding, none of them new |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137) |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| key bindings | no unknown ERROR in the log of the update | PASS | 12 known |
| key bindings | every key migration of the pack ran on the update from V1.8.1 | PASS | journal of V1.8.1: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dre |
| key bindings | every other key binding of V1.8.1 is kept | PASS | 263 bindings kept |
| key bindings | the keys the update moves are in place, also in options.txt | PASS | 0 bindings |
| key bindings | the update gives no key a second binding | PASS | same keys with more than one binding as a new installation |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570) |
| server list | the player's own servers stay, in their order | PASS | before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')] |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| continuity | the server knows every block and item of the test client (but those in continuity_allow.json client_only) | PASS | 42356 ids probed, 15 unknown to the server, 15 of them allowed |
| server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| server | the pack's data pack is active | PASS |  Easy Shulker Boxes)], [easyshulkerboxes:ender_chest (built-in: Easy Shulker Boxes)], [tectonic:tectonic (built-in: Tectonic)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [decocraft_dynamic_assets (built-in)], [wov |
| server commands | essential_commands: the commands players need are there | PASS | /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp, /repair |
| server commands | essential_commands: the commands that are switched off are off | PASS | 21 commands |
| server commands | openpartiesandclaims: the commands players need are there | PASS | /opac, /oparties, /oclaims |
| server commands | invview: the commands players need are there | PASS | /view |
| server commands | vanish: the commands players need are there | PASS | /vanish |
| server commands | deathbackup: the commands players need are there | PASS | /deathbackup |
| server commands | death-log: the commands players need are there | PASS | /deathlog |
| server commands | tiab: the commands players need are there | PASS | /tiab |
| server commands | letmedespawn: the commands players need are there | PASS | /letmedespawn |
| continuity | axolotls saved before More Axolotl Variants keep their colour (old "Variant" number) | PASS | wild -> minecraft:wild, gold -> minecraft:gold, cyan -> minecraft:cyan, blue -> minecraft:blue |
| server | the server loads the whole quest book | PASS | 23 chapters, 636 quests (release files: 23 chapters, 636 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 44 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 62 s, 1 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 10 s, 0 known errors |
| continuity | the canary of this release is built (for the next release check) | PASS | CANARY-BUILT 18860 blocks, 23481 items in 870 chests |
| server | the world of V1.8.1 loads in V1.9.0 | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (3_last_release) | PASS | 0 known |
| continuity | every block of V1.8.1's canary is still there | PASS | 18584 blocks (29 more were already air in V1.8.1's own save: not checked) |
| continuity | every item in V1.8.1's canary chests is still there | PASS | 22815 items |
| server crafting | join the server | PASS | in the world |
| server crafting | the server sends the whole quest book | PASS | 23 chapters, 636 quests (release files: 23, 636) |
| server crafting | J opens the quest book on the server | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| server crafting | quests done in the last release's world are still done | PASS | 22 quests, not done any more: [] |
| server crafting | 2x2 log shows planks | PASS | result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty] |
| server crafting | 2x2 planks taken out | PASS | minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty |
| server crafting | 2x2 two planks show sticks | PASS | result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty] |
| server crafting | 2x2 sticks taken out | PASS | minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty |
| server crafting | 2x2 four planks show a crafting table | PASS | result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks] |
| server crafting | 2x2 crafting table taken out | PASS | minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty |
| server crafting | 2x2 birch logs show planks | PASS | result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty] |
| server crafting | 2x2 shift-click crafts all logs | PASS | minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty |
| server crafting | crafting table opens | PASS | net.minecraft.client.gui.screens.inventory.CraftingScreen |
| server crafting | 3x3 log shows planks | PASS | result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty] |
| server crafting | 3x3 planks taken out | PASS | minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty |
| server crafting | 3x3 planks and sticks show a wooden pickaxe | PASS | result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:stick empty] |
| server crafting | 3x3 pickaxe taken out | PASS | minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty |
| server crafting | 3x3 Graveyard white bone staff after owning a staff | PASS | result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:lower_bone_staff empty] |
| server crafting | 2x2 Graveyard charred log shows planks | PASS | result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty] |
| server crafting | 2x2 charred planks taken out | PASS | graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty |
| server crafting | 2x2 two charred planks show sticks | PASS | result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty] |
| server crafting | 2x2 Graveyard stripped scorched wood shows planks | PASS | result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood] |
| rejoin (server) | server: first join: the player stands | PASS | drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
| rejoin (server) | server: disconnect and join again 1: the player stands | PASS | drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
| rejoin (server) | server: disconnect and join again 2: the player stands | PASS | drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
| rejoin (server) | server: the trip takes the player to new land | PASS | at x -1376, z 1037 (trip to -1400, 1100) |
| rejoin (server) | server: after a trip to new land: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 472 |
| rejoin (server) | server: disconnect and join again after the trip: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |

## Changes since the last release

- quest book: 36 new quests
- mods added: Cucumber Library (Fabric), Mystical Agriculture (Fabric), Mystical Agradditions (Fabric), Mystical Customization (Fabric), Mystical Agriculture Tiered Crystals (Fabric)
- mods updated: Tesseract, Quest Icons, Beach Craft, Tamacraft
- server pack mod versions changed: questsicons 1.3.15+26.3 -> 1.3.16+26.3, raft 3.4.16+26.3 -> 3.4.17+26.3, tamacraft 1.3.7 -> 1.3.8, tesseract 1.0.40 -> 1.0.41
- client overrides: changed config/bcc-common.json, config/questsicons/pack_options.json, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/croptopia.snbt, config/questsicons/quests/chapters/energized.snbt, config/questsicons/quests/chapters/epilogue.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/kitchen.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/power.snbt, config/questsicons/quests/chapters/qol.snbt, config/questsicons/quests/chapters/rftools.snbt, config/questsicons/quests/chapters/rftools_builder.snbt, config/questsicons/quests/chapters/rftools_dimensions.snbt, config/questsicons/quests/chapters/rftools_utility.snbt, config/rpg_series/loot_equipment_v2.json; added config/cucumber-tags.json, config/inventoryprofilesnext/integrationHints/mysticalagriculture.json, config/mysticalcustomization/configure-crops.json, config/questsicons/quests/chapters/mystic.snbt, config/rpg_series/tag_cache.json, config/squatgrow-common.json5, wover-packs/dreamcraft-fixes/data/c/tags/item/rubber.json, wover-packs/dreamcraft-fixes/data/c/tags/item/rubbers.json, wover-packs/dreamcraft-fixes/data/minecraft/tags/block/grows_crops.json, wover-packs/dreamcraft-fixes/data/minecraft/tags/block/supports_crops.json, wover-packs/dreamcraft-fixes/data/mysticalagriculture/loot_table/blocks/soul_glass.json, wover-packs/dreamcraft-fixes/data/mysticalagriculture/recipe/essence/chisel/limestone.json, wover-packs/dreamcraft-fixes/data/mysticalagriculture/recipe/essence/chisel/marble.json, wover-packs/dreamcraft-fixes/data/mysticalagriculture/recipe/essence/common/uranium_ingot.json, wover-packs/dreamcraft-fixes/data/questsicons/recipe/dream_star.json; removed -
- server pack files: changed README.txt, config/bcc-common.json, config/questsicons/pack_options.json, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/croptopia.snbt, config/questsicons/quests/chapters/energized.snbt, config/questsicons/quests/chapters/epilogue.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/kitchen.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/power.snbt, config/questsicons/quests/chapters/qol.snbt, config/questsicons/quests/chapters/rftools.snbt, config/questsicons/quests/chapters/rftools_builder.snbt, config/questsicons/quests/chapters/rftools_dimensions.snbt, config/questsicons/quests/chapters/rftools_utility.snbt, config/rpg_series/loot_equipment_v2.json; added config/cucumber-tags.json, config/inventoryprofilesnext/integrationHints/mysticalagriculture.json, config/mysticalcustomization/configure-crops.json, config/questsicons/quests/chapters/mystic.snbt, config/rpg_series/tag_cache.json, config/squatgrow-common.json5, wover-packs/dreamcraft-fixes/data/c/tags/item/rubber.json, wover-packs/dreamcraft-fixes/data/c/tags/item/rubbers.json, wover-packs/dreamcraft-fixes/data/minecraft/tags/block/grows_crops.json, wover-packs/dreamcraft-fixes/data/minecraft/tags/block/supports_crops.json, wover-packs/dreamcraft-fixes/data/mysticalagriculture/loot_table/blocks/soul_glass.json, wover-packs/dreamcraft-fixes/data/mysticalagriculture/recipe/essence/chisel/limestone.json, wover-packs/dreamcraft-fixes/data/mysticalagriculture/recipe/essence/chisel/marble.json, wover-packs/dreamcraft-fixes/data/mysticalagriculture/recipe/essence/common/uranium_ingot.json, wover-packs/dreamcraft-fixes/data/questsicons/recipe/dream_star.json; removed -
- item: 666 new (matc:imperium_crystal, matc:inferium_crystal, matc:prudentium_crystal, matc:supremium_crystal, matc:tertium_crystal, mysticalagradditions:awakened_draconium_crux, mysticalagradditions:awakened_supremium_paxel, mysticalagradditions:creative_essence (+658 more))
- block: 247 new (diagonalwalls:mysticalagriculture/soulstone_bricks_wall, diagonalwalls:mysticalagriculture/soulstone_cobble_wall, mysticalagradditions:awakened_draconium_crux, mysticalagradditions:dragon_egg_crux, mysticalagradditions:end_inferium_ore, mysticalagradditions:end_prosperity_ore, mysticalagradditions:gaia_spirit_crux, mysticalagradditions:imperium_coal_block (+239 more))
- block_entity_type: 14 new (mysticalagriculture:awakening_altar, mysticalagriculture:awakening_pedestal, mysticalagriculture:enchanter, mysticalagriculture:essence_vessel, mysticalagriculture:furnace, mysticalagriculture:harvester, mysticalagriculture:infusion_altar, mysticalagriculture:infusion_pedestal (+6 more))
- enchantment: 2 new (mysticalagriculture:mystical_enlightenment, mysticalagriculture:soul_siphoner)
- key bindings, new installation: 263; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.f = key.jei.focusSearch, key.swapOffhand; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.o = key.friends, key.jei.toggleOverlay; key.keyboard.page.down = key.jei.nextCategory, key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousCategory, key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.mouse.left = key.attack, key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItem, key.jei.maxTransferRecipeBookmark, key.jei.quickMove, key.jei.showRecipe2, key.jei.toggleCheatModeConfigButton, key.jei.toggleHideIngredient, key.jei.transferRecipeBookmark; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.cheatOneItemToInventory, key.jei.clearSearchBar, key.jei.showUses2, key.jei.toggleHideIngredientsWhenNotSearching, key.jei.toggleWildcardHideIngredient, key.use

## Log

```
11:50:49 V1.9.0: last release V1.8.1 (/tmp/claude-0/s/227496826151/scratchpad/arc/research/dreamcraft-releases/V1.8.1)
11:50:49 release files: PASS client and server pack have the same version - client 'V1.9.0', server folder 'Dreamcraft 26.3 V1.9.0 Server'
11:50:49 release files: PASS client and server pack carry the same quest book - 23 chapters, 636 quests
11:50:49 release files: PASS config files in both packs are the same - 117 shared files
11:50:49 release files: PASS no player files in the client pack (an update would overwrite them) - none
11:50:49 release files: PASS no world or player files in the server pack - none
11:50:49 continuity: PASS quest progress of V1.8.1 is kept (no chapter, quest or task id gone) - 600 quests before, 636 now
11:50:49 continuity: PASS claimed rewards of V1.8.1 stay claimed (no reward id gone) - 716 rewards before
11:50:49 continuity: PASS no mod of V1.8.1 is gone (client pack) - 330 mods before, 335 now
11:50:49 continuity: PASS no mod of V1.8.1 is gone (server pack) - 269 mods before, 272 now
11:50:49 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
11:57:13 lock taken
11:57:16 client: 330 jars (335 manifest files), 159 override files, own mods: ['QuestIcons-1.3.16+26.3.jar', 'raft-3.4.17+26.3.jar', 'tamacraft-1.3.8.jar'], missing jars: []
11:57:17 release files: PASS client and server pack have the same version of every shared mod - 264 shared mods
11:57:17 release files: PASS the test client runs the Fabric API of the pack - test client 0.170.0+26.3 (fabric_version in gradle.properties), pack 0.170.0+26.3
11:57:19 release files: PASS every language loads (no broken lang file of a mod stops a whole language) - the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by 
12:02:52 rc_world: 332 s
12:02:52 new world (singleplayer): PASS a new world is created - in 91 s
12:02:52 new world (singleplayer): PASS the new world is drawn - after 103 s
12:02:52 new world (singleplayer): PASS worldgen of minecraft:overworld has the terralith biomes - NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90}
12:02:52 new world (singleplayer): PASS worldgen of minecraft:the_end has the betterend biomes - WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1}
12:02:52 new world (singleplayer): PASS worldgen of minecraft:the_nether has the betternether biomes - WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1}
12:02:52 new world (singleplayer): PASS the Endless Sea dimension exists - dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim]
12:02:52 new world (singleplayer): PASS J opens the quest book - screen net.kasax.questsicons.client.gui.QuestBookScreen
12:02:52 new world (singleplayer): PASS the quest book has every chapter and quest of the release - 23 chapters, 636 quests (release files: 23, 636)
12:02:52 new world (singleplayer): PASS quest progress reaches the player - quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true
12:02:52 new world (singleplayer): PASS new chunks generate and draw in minecraft:overworld - at 2400 -1800: 49/49 chunks generated, drawn true, 11 s
12:02:52 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_nether - at 600 600: 49/49 chunks generated, drawn true, 24 s
12:02:52 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_end - at 1400 900: 49/49 chunks generated, drawn true, 7 s
12:02:52 new world (singleplayer): PASS new chunks generate and draw in raft:raftdim - at 300 300: 49/49 chunks generated, drawn true, 10 s
12:02:52 new world (singleplayer): PASS no unknown ERROR in the singleplayer log - 28 known
12:02:52 quest book: PASS every item, mob, place and advancement the quest book names exists in the game - 903 ids
12:02:52 registries: PASS no item of V1.8.1 is gone - 22831 before, 23497 now
12:02:52 registries: PASS no block of V1.8.1 is gone - 19835 before, 20082 now
12:02:52 registries: PASS no entity of V1.8.1 is gone - 475 before, 475 now
12:02:52 registries: PASS no block entity type of V1.8.1 is gone - 567 before, 581 now
12:02:52 registries: PASS no enchantment of V1.8.1 is gone - 84 before, 86 now
12:02:52 registries: PASS no mob effect of V1.8.1 is gone - 157 before, 157 now
12:02:52 registries: PASS no potion of V1.8.1 is gone - 102 before, 102 now
12:02:52 registries: PASS no villager profession of V1.8.1 is gone - 35 before, 35 now
12:02:52 registries: PASS no biome of V1.8.1 is gone - 242 before, 242 now
12:02:52 registries: PASS no structure of V1.8.1 is gone - 1090 before, 1090 now
12:02:52 registries: PASS no dimension of V1.8.1 is gone - 5 before, 5 now
12:10:21 rc_crafting: 448 s
12:10:21 singleplayer crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
12:10:21 singleplayer crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
12:10:21 singleplayer crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
12:10:21 singleplayer crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
12:10:21 singleplayer crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
12:10:21 singleplayer crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
12:10:21 singleplayer crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
12:10:21 singleplayer crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
12:10:21 singleplayer crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
12:10:21 singleplayer crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
12:10:21 singleplayer crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
12:10:21 singleplayer crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
12:10:21 singleplayer crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
12:10:21 singleplayer crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
12:10:21 singleplayer crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
12:10:21 singleplayer crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
12:10:21 singleplayer crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
12:10:21 singleplayer crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
12:10:21 singleplayer crafting: PASS every log gives something in the 2x2 grid - 179 logs, without a result: [croptopia:cinnamon_log, croptopia:stripped_cinnamon_log, croptopia:cinnamon_wood, croptopia:stripped_cinnamon_wood, betternether:gl
12:10:21 singleplayer crafting: PASS every plank pair gives sticks in the 2x2 grid - 58 planks, other results: []
12:10:21 singleplayer crafting: PASS every crafting recipe is found by the recipe manager - 0 not found: []
12:10:21 singleplayer crafting: PASS every crafting recipe gives something - 0 give nothing: []
12:15:24 rc_cooking: 303 s
12:15:24 cooking table: PASS Cooking for Blockheads cooking table - recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true
12:26:48 rc_rejoin: 683 s
12:26:48 rejoin (singleplayer): PASS singleplayer: first join: the player stands - drawn true, y 123.0 -> 123.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 96, server: chun
12:26:48 rejoin (singleplayer): PASS singleplayer: main menu and back 1: the player stands - drawn true, y 123.0 -> 123.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 184, server: chu
12:26:48 rejoin (singleplayer): PASS singleplayer: main menu and back 2: the player stands - drawn true, y 123.0 -> 123.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 255, server: chu
12:26:48 rejoin (singleplayer): PASS singleplayer: the trip takes the player to new land - at x -1376, z 1037 (trip to -1400, 1100)
12:26:48 rejoin (singleplayer): PASS singleplayer: after a trip to new land: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 399, server: chunk
12:26:48 rejoin (singleplayer): PASS singleplayer: main menu and back after the trip: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329, server: chunk
12:31:58 rc_crates: 309 s
12:31:58 loot crates: PASS crates: empty inventory, one crate - 0 of 12 openings gave nothing
12:31:58 loot crates: PASS crates: other cases - 0 of 8 openings gave nothing
12:34:32 rc_keys_new: 154 s
12:34:32 key bindings: PASS no unknown ERROR in the log of the new installation - 12 known
12:34:32 key bindings: PASS every key migration of the pack ran - pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; journal: ['dreamcraft-spell-keys'
12:34:32 key bindings: PASS the keys the pack moves are in place, also in options.txt - 10 bindings
12:34:32 key bindings: PASS no key has a second binding that it did not have in V1.8.1 - 26 keys with more than one binding, none of them new
12:34:32 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137)
12:34:32 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
12:37:03 rc_keys_update: 151 s
12:37:03 key bindings: PASS no unknown ERROR in the log of the update - 12 known
12:37:03 key bindings: PASS every key migration of the pack ran on the update from V1.8.1 - journal of V1.8.1: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; now: ['dreamcraft-sp
12:37:03 key bindings: PASS every other key binding of V1.8.1 is kept - 263 bindings kept
12:37:03 key bindings: PASS the keys the update moves are in place, also in options.txt - 0 bindings
12:37:03 key bindings: PASS the update gives no key a second binding - same keys with more than one binding as a new installation
12:37:03 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570)
12:37:03 server list: PASS the player's own servers stay, in their order - before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friend
12:37:03 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
12:37:06 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/rel190/rc_final/server/Dreamcraft 26.3 V1.9.0 Server
12:38:55 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
12:38:55 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
12:39:07 continuity: PASS the server knows every block and item of the test client (but those in continuity_allow.json client_only) - 42356 ids probed, 15 unknown to the server, 15 of them allowed
12:39:07 canary: 18860 blocks, 23481 items in 870 chests (15 ids left out: unknown to the server)
12:40:37 server: PASS server starts again on its world - 0 ERROR lines in the boot log
12:40:37 server: PASS no unknown ERROR in the boot log (2_restart) - 0 known
12:40:39 server: PASS the pack's data pack is active -  Easy Shulker Boxes)], [easyshulkerboxes:ender_chest (built-in: Easy Shulker Boxes)], [tectonic:tectonic (built-in: Tectonic)], [t_and_t:resources/t_and_t_wayst
12:40:41 server commands: PASS essential_commands: the commands players need are there - /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp, /repair
12:40:41 server commands: PASS essential_commands: the commands that are switched off are off - 21 commands
12:40:41 server commands: PASS openpartiesandclaims: the commands players need are there - /opac, /oparties, /oclaims
12:40:41 server commands: PASS invview: the commands players need are there - /view
12:40:41 server commands: PASS vanish: the commands players need are there - /vanish
12:40:41 server commands: PASS deathbackup: the commands players need are there - /deathbackup
12:40:41 server commands: PASS death-log: the commands players need are there - /deathlog
12:40:41 server commands: PASS tiab: the commands players need are there - /tiab
12:40:41 server commands: PASS letmedespawn: the commands players need are there - /letmedespawn
12:41:03 continuity: PASS axolotls saved before More Axolotl Variants keep their colour (old "Variant" number) - wild -> minecraft:wild, gold -> minecraft:gold, cyan -> minecraft:cyan, blue -> minecraft:blue
12:41:03 server: PASS the server loads the whole quest book - 23 chapters, 636 quests (release files: 23 chapters, 636 quests)
12:41:47 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 44 s, 0 known errors
12:42:49 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 62 s, 1 known errors
12:42:55 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
12:43:05 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 10 s, 0 known errors
12:43:41 continuity: PASS the canary of this release is built (for the next release check) - CANARY-BUILT 18860 blocks, 23481 items in 870 chests
12:43:48 canary world of V1.9.0: 6005 KB, 23 quests marked done
12:45:10 server: PASS the world of V1.8.1 loads in V1.9.0 - 0 ERROR lines in the boot log
12:45:10 server: PASS no unknown ERROR in the boot log (3_last_release) - 0 known
12:45:34 continuity: PASS every block of V1.8.1's canary is still there - 18584 blocks (29 more were already air in V1.8.1's own save: not checked)
12:45:34 continuity: PASS every item in V1.8.1's canary chests is still there - 22815 items
12:52:57 rc_crafting_server: 443 s
12:52:57 server crafting: PASS join the server - in the world
12:52:57 server crafting: PASS the server sends the whole quest book - 23 chapters, 636 quests (release files: 23, 636)
12:52:57 server crafting: PASS J opens the quest book on the server - screen net.kasax.questsicons.client.gui.QuestBookScreen
12:52:57 server crafting: PASS quests done in the last release's world are still done - 22 quests, not done any more: []
12:52:57 server crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
12:52:57 server crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
12:52:57 server crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
12:52:57 server crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
12:52:57 server crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
12:52:57 server crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
12:52:57 server crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
12:52:57 server crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
12:52:57 server crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
12:52:57 server crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
12:52:57 server crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
12:52:57 server crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
12:52:57 server crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
12:52:57 server crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
12:52:57 server crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
12:52:57 server crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
12:52:57 server crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
12:52:57 server crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
13:00:12 rc_rejoin_server: 435 s
13:00:12 rejoin (server): PASS server: first join: the player stands - drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
13:00:12 rejoin (server): PASS server: disconnect and join again 1: the player stands - drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
13:00:12 rejoin (server): PASS server: disconnect and join again 2: the player stands - drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
13:00:12 rejoin (server): PASS server: the trip takes the player to new land - at x -1376, z 1037 (trip to -1400, 1100)
13:00:12 rejoin (server): PASS server: after a trip to new land: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 472
13:00:12 rejoin (server): PASS server: disconnect and join again after the trip: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
```
