# Release check V1.8.0

- Client: `Dreamcraft 26.3 V1.8.0.zip`
- Server: `Dreamcraft 26.3 V1.8.0 Server Pack.zip`
- Compared with: V1.7.3
- Result: **FAIL (3 of 114)**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version | PASS | client 'V1.8.0', server folder 'Dreamcraft 26.3 V1.8.0 Server' |
| release files | client and server pack carry the same quest book | PASS | 22 chapters, 597 quests |
| release files | config files in both packs are the same | PASS | 100 shared files |
| release files | no player files in the client pack (an update would overwrite them) | PASS | none |
| release files | no world or player files in the server pack | PASS | none |
| continuity | quest progress of V1.7.3 is kept (no chapter, quest or task id gone) | PASS | 463 quests before, 597 now |
| continuity | claimed rewards of V1.7.3 stay claimed (no reward id gone) | PASS | 530 rewards before |
| continuity | no mod of V1.7.3 is gone (client pack) | PASS | 321 mods before, 330 now |
| continuity | no mod of V1.7.3 is gone (server pack) | PASS | 263 mods before, 272 now |
| release files | client and server pack have the same version of every shared mod | PASS | 264 shared mods |
| release files | every language loads (no broken lang file of a mod stops a whole language) | PASS | the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by debugify-26.3.0.0.jar (not JSON (Expecting ',' delimiter: line 78 column 1 (char |
| new world (singleplayer) | a new world is created | PASS | in 91 s |
| new world (singleplayer) | the new world is drawn | PASS | after 106 s |
| new world (singleplayer) | worldgen of minecraft:overworld has the terralith biomes | PASS | NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90} |
| new world (singleplayer) | worldgen of minecraft:the_end has the betterend biomes | PASS | WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | worldgen of minecraft:the_nether has the betternether biomes | PASS | WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1} |
| new world (singleplayer) | the Endless Sea dimension exists | PASS | dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim] |
| new world (singleplayer) | J opens the quest book | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| new world (singleplayer) | the quest book has every chapter and quest of the release | PASS | 22 chapters, 597 quests (release files: 22, 597) |
| new world (singleplayer) | quest progress reaches the player | PASS | quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true |
| new world (singleplayer) | new chunks generate and draw in minecraft:overworld | PASS | at 2400 -1800: 49/49 chunks generated, drawn true, 15 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_nether | PASS | at 600 600: 49/49 chunks generated, drawn true, 24 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_end | PASS | at 1400 900: 49/49 chunks generated, drawn true, 6 s |
| new world (singleplayer) | new chunks generate and draw in raft:raftdim | PASS | at 300 300: 49/49 chunks generated, drawn true, 11 s |
| new world (singleplayer) | no unknown ERROR in the singleplayer log | PASS | 28 known |
| quest book | every item, mob, place and advancement the quest book names exists in the game | PASS | 854 ids |
| registries | no item of V1.7.3 is gone | PASS | 22507 before, 22828 now |
| registries | no block of V1.7.3 is gone | PASS | 19726 before, 19835 now |
| registries | no entity of V1.7.3 is gone | PASS | 472 before, 475 now |
| registries | no block entity type of V1.7.3 is gone | PASS | 490 before, 567 now |
| registries | no enchantment of V1.7.3 is gone | PASS | 84 before, 84 now |
| registries | no mob effect of V1.7.3 is gone | PASS | 157 before, 157 now |
| registries | no potion of V1.7.3 is gone | PASS | 102 before, 102 now |
| registries | no villager profession of V1.7.3 is gone | PASS | 35 before, 35 now |
| registries | no biome of V1.7.3 is gone | PASS | 242 before, 242 now |
| registries | no structure of V1.7.3 is gone | PASS | 1090 before, 1090 now |
| registries | no dimension of V1.7.3 is gone | PASS | 5 before, 5 now |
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
| singleplayer crafting | every crafting recipe is found by the recipe manager | **FAIL** | 31 not found: [rftoolsutility:blindness_module, rftoolsutility:crafter2, rftoolsutility:crafter3, rftoolsdim:digit0, rftoolsdim:digit1, rftoolsdim:digit2, rftoolsdim:digit3, rftoolsdim:digit4, rftoolsdim:digit5, rftoolsdim:digit6, rftoolsdi |
| cooking table | Cooking for Blockheads cooking table | PASS | recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true |
| rejoin (singleplayer) | singleplayer: first join: the player stands | PASS | drawn true, y 112.0 -> 112.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 97, server: chunk loaded, entity-ticking, y, chunks = true,true,112.0,1310 |
| rejoin (singleplayer) | singleplayer: main menu and back 1: the player stands | PASS | drawn true, y 112.0 -> 112.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 196, server: chunk loaded, entity-ticking, y, chunks = true,true,112.0,1537 |
| rejoin (singleplayer) | singleplayer: main menu and back 2: the player stands | PASS | drawn true, y 112.0 -> 112.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 285, server: chunk loaded, entity-ticking, y, chunks = true,true,112.0,1749 |
| rejoin (singleplayer) | singleplayer: the trip takes the player to new land | PASS | at x -1376, z 1037 (trip to -1400, 1100) |
| rejoin (singleplayer) | singleplayer: after a trip to new land: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 399, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| rejoin (singleplayer) | singleplayer: main menu and back after the trip: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| loot crates | crates: empty inventory, one crate | PASS | 0 of 12 openings gave nothing |
| loot crates | crates: other cases | PASS | 0 of 8 openings gave nothing |
| key bindings | no unknown ERROR in the log of the new installation | PASS | 12 known |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-v |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | no key has a second binding that it did not have in V1.7.3 | **FAIL** | key.keyboard.c: chunkloaders.keys.open_screen + key.saveToolbarActivator, key.keyboard.c: chunkloaders.keys.open_screen + key.trade_cycling.cycle_trades, key.keyboard.c: chunkloaders.keys.open_screen + zoomify.key.zoom |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137) |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| key bindings | no unknown ERROR in the log of the update | PASS | 12 known |
| key bindings | every key migration of the pack ran on the update from V1.7.3 | PASS | journal of V1.7.3: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key'] |
| key bindings | every other key binding of V1.7.3 is kept | PASS | 258 bindings kept |
| key bindings | the keys the update moves are in place, also in options.txt | PASS | 1 bindings |
| key bindings | the update gives no key a second binding | PASS | same keys with more than one binding as a new installation |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570) |
| server list | the player's own servers stay, in their order | PASS | before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')] |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| continuity | the server knows every block and item of the test client (but those in continuity_allow.json client_only) | PASS | 41440 ids probed, 15 unknown to the server, 15 of them allowed |
| server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| server | the pack's data pack is active | PASS | asy Shulker Boxes)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [tectonic:tectonic (built-in: Tectonic)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [decocraft_dynamic_assets (built-in)], [wov |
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
| server | the server loads the whole quest book | PASS | 22 chapters, 597 quests (release files: 22 chapters, 597 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 38 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 52 s, 1 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 8 s, 0 known errors |
| continuity | the canary of this release is built (for the next release check) | PASS | CANARY-BUILT 18613 blocks, 22812 items in 845 chests |
| server | the world of V1.7.3 loads in V1.8.0 | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (3_last_release) | PASS | 0 known |
| continuity | every block of V1.7.3's canary is still there | PASS | 18503 blocks (1 more were already air in V1.7.3's own save: not checked) |
| continuity | every item in V1.7.3's canary chests is still there | PASS | 22491 items |
| server crafting | scene ran and reported | **FAIL** | no CHECK lines in the log |
| rejoin (server) | server: first join: the player stands | PASS | drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
| rejoin (server) | server: disconnect and join again 1: the player stands | PASS | drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
| rejoin (server) | server: disconnect and join again 2: the player stands | PASS | drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
| rejoin (server) | server: the trip takes the player to new land | PASS | at x -1376, z 1037 (trip to -1400, 1100) |
| rejoin (server) | server: after a trip to new land: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 373 |
| rejoin (server) | server: disconnect and join again after the trip: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |

## Changes since the last release

- quest book: 134 new quests
- mods added: McJtyLib, RFTools Base, RFTools Power, RFTools Builder, RFTools Control, RFTools Utility, RFTools Dimensions, RFTools Storage, Nameless Trinkets
- mods updated: [EMF] Entity Model Features [Fabric & Forge], [ETF] Entity Texture Features - [Fabric & Forge], Additional Lanterns, Architectury API, BSL Shaders, Carry On, Chunk Loaders, Collective, Death Backup, Double Doors, Durability Tooltip, Fabric API, Friends&Foes (Fabric), Fusion (Connected Textures), Item Collectors, Lost Relics, MNS - Moog's Nether Structures, Mutant Monsters, Ping Wheel, Polymorph+, Shoulder Surfing Reloaded, Starter Kit, Structure Layout Optimizer, SuperMartijn642's Core Lib, Wireless Chargers, Quest Icons, Beach Craft, MezzConfig, Particular ✨ Reforged, BaguetteLib (+4 more)
- server pack mod versions changed: additionallanterns 1.1.2 -> 1.2.0, architectury 22.1.7 -> 22.1.8, baguettelib 2.0.8 -> 2.0.9, carryon 2.12.2 -> 2.12.4, chunkloaders 1.2.9 -> 1.3.0, collective 9.2 -> 9.7, deathbackup 4.0 -> 5.0, doubledoors 7.5 -> 7.6, fabric-api 0.169.4+26.3 -> 0.170.0+26.3, friendsandfoes 5.0.8 -> 5.0.9, fusion 1.3.17.1 -> 1.3.18, itemcollectors 1.1.12 -> 1.1.13, lost_relics 26.3-r2 -> 26.3-r3, mezz_config 0.7.4 -> 0.7.6, mns 3.2.1 -> 3.2.2, mutantmonsters 26.3.3 -> 26.3.4, pingwheel 1.12.2 -> 1.13.1, polymorph_plus 1.6.0+26.3.0 -> 1.6.2+26.3.0, questsicons 1.3.13+26.3 -> 1.3.14+26.3, raft 3.4.14+26.3 -> 3.4.15+26.3, starterkit 9.2 -> 9.3, structure_layout_optimizer 1.1.5+26.3-fabric -> 1.1.7+26.3-fabric, supermartijn642corelib 1.1.28.1 -> 1.1.29, tiab 8.0.0 -> 8.0.1, veinminer 2.3.13+26.3-fabric -> 2.3.24+26.3-fabric, villagesandpillages 2.0.0 -> 2.0.1, wirelesschargers 1.0.10 -> 1.1.0
- client overrides: changed config/bcc-common.json, config/defaultoptions/keybindings.txt, config/questsicons/pack_options.json, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/prologue.snbt, config/questsicons/quests/chapters/qol.snbt, wover-packs/dreamcraft-fixes/README.txt; added config/fabric_loader_dependencies.json, config/minionade_mining_dimension.properties, config/nameless_trinkets/awakened_hourglass_acceleration.json, config/nameless_trinkets/awakened_hourglass_dilation.json, config/nameless_trinkets/awakened_hourglass_time_stop.json, config/nameless_trinkets/shattered_hourglass.json, config/nameless_trinkets/trinket_loot_configs/shattered_hourglass.json, config/questsicons/quests/chapters/rftools.snbt, config/questsicons/quests/chapters/rftools_builder.snbt, config/questsicons/quests/chapters/rftools_dimensions.snbt, config/questsicons/quests/chapters/rftools_utility.snbt, wover-packs/dreamcraft-fixes/data/c/tags/block/relocation_not_supported.json, wover-packs/dreamcraft-fixes/data/dreamcraft/advancement/link_button_module.json, wover-packs/dreamcraft-fixes/data/dreamcraft/function/link_button_module.mcfunction, wover-packs/dreamcraft-fixes/data/dreamcraft/function/link_button_module_set.mcfunction, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_acceleration.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_dilation.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_time_stop.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/recipes/misc/awakened_hourglass_acceleration.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/recipes/misc/awakened_hourglass_dilation.json (+8 more); removed -
- server pack files: changed README.txt, config/bcc-common.json, config/defaultoptions/keybindings.txt, config/questsicons/pack_options.json, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/prologue.snbt, config/questsicons/quests/chapters/qol.snbt, wover-packs/dreamcraft-fixes/README.txt; added config/fabric_loader_dependencies.json, config/minionade_mining_dimension.properties, config/nameless_trinkets/awakened_hourglass_acceleration.json, config/nameless_trinkets/awakened_hourglass_dilation.json, config/nameless_trinkets/awakened_hourglass_time_stop.json, config/nameless_trinkets/shattered_hourglass.json, config/nameless_trinkets/trinket_loot_configs/shattered_hourglass.json, config/questsicons/quests/chapters/rftools.snbt, config/questsicons/quests/chapters/rftools_builder.snbt, config/questsicons/quests/chapters/rftools_dimensions.snbt, config/questsicons/quests/chapters/rftools_utility.snbt, wover-packs/dreamcraft-fixes/data/c/tags/block/relocation_not_supported.json, wover-packs/dreamcraft-fixes/data/dreamcraft/advancement/link_button_module.json, wover-packs/dreamcraft-fixes/data/dreamcraft/function/link_button_module.mcfunction, wover-packs/dreamcraft-fixes/data/dreamcraft/function/link_button_module_set.mcfunction, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_acceleration.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_dilation.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_time_stop.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/recipes/misc/awakened_hourglass_acceleration.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/recipes/misc/awakened_hourglass_dilation.json (+8 more); removed -
- item: 321 new (nameless_trinkets:amphibious_hands, nameless_trinkets:awakened_hourglass_acceleration, nameless_trinkets:awakened_hourglass_dilation, nameless_trinkets:awakened_hourglass_time_stop, nameless_trinkets:blaze_nucleus, nameless_trinkets:blindfold, nameless_trinkets:broken_ankh, nameless_trinkets:broken_magnet (+313 more))
- block: 109 new (additionallanterns:vanilla_soul_lantern, raft:glowing_starfish_blue, raft:glowing_starfish_orange, raft:glowing_starfish_pink, raft:glowing_starfish_purple, raft:glowing_starfish_red, rftoolsbase:dimensionalshard_end, rftoolsbase:dimensionalshard_nether (+101 more))
- entity: 3 new (rftoolsdim:dimensional_blob_common, rftoolsdim:dimensional_blob_legendary, rftoolsdim:dimensional_blob_rare)
- block_entity_type: 77 new (rftoolsbase:information_screen, rftoolsbase:machine_infuser, rftoolsbuilder:builder, rftoolsbuilder:composer, rftoolsbuilder:invisible_mover, rftoolsbuilder:mover, rftoolsbuilder:mover_controller, rftoolsbuilder:projector (+69 more))
- key bindings, new installation: 263; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = chunkloaders.keys.open_screen, key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.f = key.jei.focusSearch, key.swapOffhand; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.o = key.friends, key.jei.toggleOverlay; key.keyboard.page.down = key.jei.nextCategory, key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousCategory, key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.mouse.left = key.attack, key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItem, key.jei.maxTransferRecipeBookmark, key.jei.quickMove, key.jei.showRecipe2, key.jei.toggleCheatModeConfigButton, key.jei.toggleHideIngredient, key.jei.transferRecipeBookmark; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.cheatOneItemToInventory, key.jei.clearSearchBar, key.jei.showUses2, key.jei.toggleHideIngredientsWhenNotSearching, key.jei.toggleWildcardHideIngredient, key.use

## Log

```
13:07:06 V1.8.0: last release V1.7.3 (/tmp/claude-0/s/227496826151/scratchpad/arc/research/dreamcraft-releases/V1.7.3)
13:07:06 release files: PASS client and server pack have the same version - client 'V1.8.0', server folder 'Dreamcraft 26.3 V1.8.0 Server'
13:07:06 release files: PASS client and server pack carry the same quest book - 22 chapters, 597 quests
13:07:06 release files: PASS config files in both packs are the same - 100 shared files
13:07:06 release files: PASS no player files in the client pack (an update would overwrite them) - none
13:07:06 release files: PASS no world or player files in the server pack - none
13:07:06 continuity: PASS quest progress of V1.7.3 is kept (no chapter, quest or task id gone) - 463 quests before, 597 now
13:07:06 continuity: PASS claimed rewards of V1.7.3 stay claimed (no reward id gone) - 530 rewards before
13:07:06 continuity: PASS no mod of V1.7.3 is gone (client pack) - 321 mods before, 330 now
13:07:06 continuity: PASS no mod of V1.7.3 is gone (server pack) - 263 mods before, 272 now
13:07:06 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
13:07:06 lock taken
13:07:09 client: 325 jars (330 manifest files), 142 override files, own mods: ['QuestIcons-1.3.14+26.3.jar', 'raft-3.4.15+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
13:07:10 release files: PASS client and server pack have the same version of every shared mod - 264 shared mods
13:07:11 release files: PASS every language loads (no broken lang file of a mod stops a whole language) - the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by 
13:12:45 rc_world: 333 s
13:12:45 new world (singleplayer): PASS a new world is created - in 91 s
13:12:45 new world (singleplayer): PASS the new world is drawn - after 106 s
13:12:45 new world (singleplayer): PASS worldgen of minecraft:overworld has the terralith biomes - NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90}
13:12:45 new world (singleplayer): PASS worldgen of minecraft:the_end has the betterend biomes - WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1}
13:12:45 new world (singleplayer): PASS worldgen of minecraft:the_nether has the betternether biomes - WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1}
13:12:45 new world (singleplayer): PASS the Endless Sea dimension exists - dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim]
13:12:45 new world (singleplayer): PASS J opens the quest book - screen net.kasax.questsicons.client.gui.QuestBookScreen
13:12:45 new world (singleplayer): PASS the quest book has every chapter and quest of the release - 22 chapters, 597 quests (release files: 22, 597)
13:12:45 new world (singleplayer): PASS quest progress reaches the player - quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true
13:12:45 new world (singleplayer): PASS new chunks generate and draw in minecraft:overworld - at 2400 -1800: 49/49 chunks generated, drawn true, 15 s
13:12:45 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_nether - at 600 600: 49/49 chunks generated, drawn true, 24 s
13:12:45 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_end - at 1400 900: 49/49 chunks generated, drawn true, 6 s
13:12:45 new world (singleplayer): PASS new chunks generate and draw in raft:raftdim - at 300 300: 49/49 chunks generated, drawn true, 11 s
13:12:45 new world (singleplayer): PASS no unknown ERROR in the singleplayer log - 28 known
13:12:45 quest book: PASS every item, mob, place and advancement the quest book names exists in the game - 854 ids
13:12:45 registries: PASS no item of V1.7.3 is gone - 22507 before, 22828 now
13:12:45 registries: PASS no block of V1.7.3 is gone - 19726 before, 19835 now
13:12:45 registries: PASS no entity of V1.7.3 is gone - 472 before, 475 now
13:12:45 registries: PASS no block entity type of V1.7.3 is gone - 490 before, 567 now
13:12:45 registries: PASS no enchantment of V1.7.3 is gone - 84 before, 84 now
13:12:45 registries: PASS no mob effect of V1.7.3 is gone - 157 before, 157 now
13:12:45 registries: PASS no potion of V1.7.3 is gone - 102 before, 102 now
13:12:45 registries: PASS no villager profession of V1.7.3 is gone - 35 before, 35 now
13:12:45 registries: PASS no biome of V1.7.3 is gone - 242 before, 242 now
13:12:45 registries: PASS no structure of V1.7.3 is gone - 1090 before, 1090 now
13:12:45 registries: PASS no dimension of V1.7.3 is gone - 5 before, 5 now
13:19:59 rc_crafting: 434 s
13:19:59 singleplayer crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
13:19:59 singleplayer crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
13:19:59 singleplayer crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
13:19:59 singleplayer crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
13:19:59 singleplayer crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
13:19:59 singleplayer crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
13:19:59 singleplayer crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
13:19:59 singleplayer crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
13:19:59 singleplayer crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
13:19:59 singleplayer crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
13:19:59 singleplayer crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
13:19:59 singleplayer crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
13:19:59 singleplayer crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
13:19:59 singleplayer crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
13:19:59 singleplayer crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
13:19:59 singleplayer crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
13:19:59 singleplayer crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
13:19:59 singleplayer crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
13:19:59 singleplayer crafting: PASS every log gives something in the 2x2 grid - 179 logs, without a result: [croptopia:cinnamon_log, croptopia:stripped_cinnamon_log, croptopia:cinnamon_wood, croptopia:stripped_cinnamon_wood, betternether:gl
13:19:59 singleplayer crafting: PASS every plank pair gives sticks in the 2x2 grid - 58 planks, other results: []
13:19:59 singleplayer crafting: FAIL every crafting recipe is found by the recipe manager - 31 not found: [rftoolsutility:blindness_module, rftoolsutility:crafter2, rftoolsutility:crafter3, rftoolsdim:digit0, rftoolsdim:digit1, rftoolsdim:digit2, rftoo
13:24:49 rc_cooking: 290 s
13:24:49 cooking table: PASS Cooking for Blockheads cooking table - recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true
13:36:17 rc_rejoin: 687 s
13:36:17 rejoin (singleplayer): PASS singleplayer: first join: the player stands - drawn true, y 112.0 -> 112.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 97, server: chun
13:36:17 rejoin (singleplayer): PASS singleplayer: main menu and back 1: the player stands - drawn true, y 112.0 -> 112.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 196, server: chu
13:36:17 rejoin (singleplayer): PASS singleplayer: main menu and back 2: the player stands - drawn true, y 112.0 -> 112.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 285, server: chu
13:36:17 rejoin (singleplayer): PASS singleplayer: the trip takes the player to new land - at x -1376, z 1037 (trip to -1400, 1100)
13:36:17 rejoin (singleplayer): PASS singleplayer: after a trip to new land: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 399, server: chunk
13:36:17 rejoin (singleplayer): PASS singleplayer: main menu and back after the trip: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329, server: chunk
13:41:09 rc_crates: 291 s
13:41:09 loot crates: PASS crates: empty inventory, one crate - 0 of 12 openings gave nothing
13:41:09 loot crates: PASS crates: other cases - 0 of 8 openings gave nothing
13:43:21 rc_keys_new: 132 s
13:43:21 key bindings: PASS no unknown ERROR in the log of the new installation - 12 known
13:43:21 key bindings: PASS every key migration of the pack ran - pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; journal: ['dreamcraft-spell-keys'
13:43:21 key bindings: PASS the keys the pack moves are in place, also in options.txt - 10 bindings
13:43:21 key bindings: FAIL no key has a second binding that it did not have in V1.7.3 - key.keyboard.c: chunkloaders.keys.open_screen + key.saveToolbarActivator, key.keyboard.c: chunkloaders.keys.open_screen + key.trade_cycling.cycle_trades, key.ke
13:43:21 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137)
13:43:21 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
13:45:33 rc_keys_update: 131 s
13:45:33 key bindings: PASS no unknown ERROR in the log of the update - 12 known
13:45:33 key bindings: PASS every key migration of the pack ran on the update from V1.7.3 - journal of V1.7.3: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-p
13:45:33 key bindings: PASS every other key binding of V1.7.3 is kept - 258 bindings kept
13:45:33 key bindings: PASS the keys the update moves are in place, also in options.txt - 1 bindings
13:45:33 key bindings: PASS the update gives no key a second binding - same keys with more than one binding as a new installation
13:45:33 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570)
13:45:33 server list: PASS the player's own servers stay, in their order - before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friend
13:45:33 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
13:45:35 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/maj/rc180/server/Dreamcraft 26.3 V1.8.0 Server
13:47:18 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
13:47:18 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
13:47:29 continuity: PASS the server knows every block and item of the test client (but those in continuity_allow.json client_only) - 41440 ids probed, 15 unknown to the server, 15 of them allowed
13:47:29 canary: 18613 blocks, 22812 items in 845 chests (15 ids left out: unknown to the server)
13:48:57 server: PASS server starts again on its world - 0 ERROR lines in the boot log
13:48:57 server: PASS no unknown ERROR in the boot log (2_restart) - 0 known
13:48:59 server: PASS the pack's data pack is active - asy Shulker Boxes)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [tectonic:tectonic (built-in: Tectonic)], [t_and_t:resources/t_and_t_wayst
13:49:01 server commands: PASS essential_commands: the commands players need are there - /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp, /repair
13:49:01 server commands: PASS essential_commands: the commands that are switched off are off - 21 commands
13:49:01 server commands: PASS openpartiesandclaims: the commands players need are there - /opac, /oparties, /oclaims
13:49:01 server commands: PASS invview: the commands players need are there - /view
13:49:01 server commands: PASS vanish: the commands players need are there - /vanish
13:49:01 server commands: PASS deathbackup: the commands players need are there - /deathbackup
13:49:01 server commands: PASS death-log: the commands players need are there - /deathlog
13:49:01 server commands: PASS tiab: the commands players need are there - /tiab
13:49:01 server commands: PASS letmedespawn: the commands players need are there - /letmedespawn
13:49:23 continuity: PASS axolotls saved before More Axolotl Variants keep their colour (old "Variant" number) - wild -> minecraft:wild, gold -> minecraft:gold, cyan -> minecraft:cyan, blue -> minecraft:blue
13:49:23 server: PASS the server loads the whole quest book - 22 chapters, 597 quests (release files: 22 chapters, 597 quests)
13:50:01 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 38 s, 0 known errors
13:50:53 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 52 s, 1 known errors
13:50:59 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
13:51:07 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 8 s, 0 known errors
13:51:43 continuity: PASS the canary of this release is built (for the next release check) - CANARY-BUILT 18613 blocks, 22812 items in 845 chests
13:51:49 canary world of V1.8.0: 5697 KB, 22 quests marked done
13:53:10 server: PASS the world of V1.7.3 loads in V1.8.0 - 0 ERROR lines in the boot log
13:53:10 server: PASS no unknown ERROR in the boot log (3_last_release) - 0 known
13:53:16 continuity: PASS every block of V1.7.3's canary is still there - 18503 blocks (1 more were already air in V1.7.3's own save: not checked)
13:53:16 continuity: PASS every item in V1.7.3's canary chests is still there - 22491 items
13:56:38 rc_crafting_server: 201 s
13:56:38 server crafting: FAIL scene ran and reported - no CHECK lines in the log
14:06:21 rc_rejoin_server: 583 s
14:06:21 rejoin (server): PASS server: first join: the player stands - drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
14:06:21 rejoin (server): PASS server: disconnect and join again 1: the player stands - drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
14:06:21 rejoin (server): PASS server: disconnect and join again 2: the player stands - drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
14:06:21 rejoin (server): PASS server: the trip takes the player to new land - at x -1376, z 1037 (trip to -1400, 1100)
14:06:21 rejoin (server): PASS server: after a trip to new land: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 373
14:06:21 rejoin (server): PASS server: disconnect and join again after the trip: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
```
