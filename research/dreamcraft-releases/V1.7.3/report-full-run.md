# Release check V1.7.3

- Client: `Dreamcraft 26.3 V1.7.3.zip`
- Server: `Dreamcraft 26.3 V1.7.3 Server Pack.zip`
- Compared with: V1.7.0
- Result: **FAIL (4 of 135)**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version | PASS | client 'V1.7.3', server folder 'Dreamcraft 26.3 V1.7.3 Server' |
| release files | client and server pack carry the same quest book | PASS | 18 chapters, 463 quests |
| release files | config files in both packs are the same | PASS | 72 shared files |
| release files | no player files in the client pack (an update would overwrite them) | PASS | none |
| release files | no world or player files in the server pack | PASS | none |
| continuity | quest progress of V1.7.0 is kept (no chapter, quest or task id gone) | PASS | 461 quests before, 463 now |
| continuity | claimed rewards of V1.7.0 stay claimed (no reward id gone) | PASS | 528 rewards before |
| continuity | no mod of V1.7.0 is gone (client pack) | PASS | 319 mods before, 321 now |
| continuity | no mod of V1.7.0 is gone (server pack) | PASS | 261 mods before, 263 now |
| release files | client and server pack have the same version of every shared mod | PASS | 255 shared mods |
| release files | every language loads (no broken lang file of a mod stops a whole language) | PASS | the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by debugify-26.3.0.0.jar (not JSON (Expecting ',' delimiter: line 78 column 1 (char |
| new world (singleplayer) | a new world is created | PASS | in 79 s |
| new world (singleplayer) | the new world is drawn | PASS | after 91 s |
| new world (singleplayer) | worldgen of minecraft:overworld has the terralith biomes | PASS | NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90} |
| new world (singleplayer) | worldgen of minecraft:the_end has the betterend biomes | PASS | WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | worldgen of minecraft:the_nether has the betternether biomes | PASS | WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1} |
| new world (singleplayer) | the Endless Sea dimension exists | PASS | dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim] |
| new world (singleplayer) | J opens the quest book | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| new world (singleplayer) | the quest book has every chapter and quest of the release | PASS | 18 chapters, 463 quests (release files: 18, 463) |
| new world (singleplayer) | quest progress reaches the player | PASS | quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true |
| new world (singleplayer) | new chunks generate and draw in minecraft:overworld | PASS | at 2400 -1800: 49/49 chunks generated, drawn true, 11 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_nether | PASS | at 600 600: 49/49 chunks generated, drawn true, 19 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_end | PASS | at 1400 900: 49/49 chunks generated, drawn true, 7 s |
| new world (singleplayer) | new chunks generate and draw in raft:raftdim | PASS | at 300 300: 49/49 chunks generated, drawn true, 11 s |
| new world (singleplayer) | no unknown ERROR in the singleplayer log | **FAIL** | 27 known, unknown: [14:05:54] [Render thread/ERROR] (WorldMap) io exception while checking versions: Online mod data expired! Date: Sun Dec 20 09:35:27 UTC 2026 |
| quest book | every item, mob, place and advancement the quest book names exists in the game | PASS | 716 ids |
| registries | no item of V1.7.0 is gone | PASS | 22464 before, 22507 now |
| registries | no block of V1.7.0 is gone | PASS | 19712 before, 19726 now |
| registries | no entity of V1.7.0 is gone | PASS | 472 before, 472 now |
| registries | no block entity type of V1.7.0 is gone | PASS | 476 before, 490 now |
| registries | no enchantment of V1.7.0 is gone | PASS | 84 before, 84 now |
| registries | no mob effect of V1.7.0 is gone | PASS | 157 before, 157 now |
| registries | no potion of V1.7.0 is gone | PASS | 102 before, 102 now |
| registries | no villager profession of V1.7.0 is gone | PASS | 35 before, 35 now |
| registries | no biome of V1.7.0 is gone | PASS | 242 before, 242 now |
| registries | no structure of V1.7.0 is gone | PASS | 1090 before, 1090 now |
| registries | no dimension of V1.7.0 is gone | PASS | 5 before, 5 now |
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
| cooking table | Cooking for Blockheads cooking table | PASS | recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true |
| rejoin (singleplayer) | singleplayer: first join: the player stands | PASS | drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 90, server: chunk loaded, entity-ticking, y, chunks = true,true,119.0,1338 |
| rejoin (singleplayer) | singleplayer: main menu and back 1: the player stands | PASS | drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 173, server: chunk loaded, entity-ticking, y, chunks = true,true,119.0,1453 |
| rejoin (singleplayer) | singleplayer: main menu and back 2: the player stands | PASS | drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 258, server: chunk loaded, entity-ticking, y, chunks = true,true,119.0,1673 |
| rejoin (singleplayer) | singleplayer: the trip takes the player to new land | PASS | at x -1376, z 1037 (trip to -1400, 1100) |
| rejoin (singleplayer) | singleplayer: after a trip to new land: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 402, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| rejoin (singleplayer) | singleplayer: main menu and back after the trip: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| loot crates | crates: empty inventory, one crate | PASS | 0 of 12 openings gave nothing |
| loot crates | crates: other cases | PASS | 0 of 8 openings gave nothing |
| key bindings | no unknown ERROR in the log of the new installation | **FAIL** | 11 known, unknown: [14:36:28] [Render thread/ERROR] (WorldMap) io exception while checking versions: Online mod data expired! Date: Sun Dec 20 09:35:27 UTC 2026 |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key'] |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | no key has a second binding that it did not have in V1.7.0 | PASS | 26 keys with more than one binding, none of them new |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137) |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| key bindings | no unknown ERROR in the log of the update | **FAIL** | 11 known, unknown: [14:38:28] [Render thread/ERROR] (WorldMap) io exception while checking versions: Online mod data expired! Date: Sun Dec 20 09:35:27 UTC 2026 |
| key bindings | every key migration of the pack ran on the update from V1.7.0 | PASS | journal of V1.7.0: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key'] |
| key bindings | every other key binding of V1.7.0 is kept | PASS | 258 bindings kept |
| key bindings | the keys the update moves are in place, also in options.txt | PASS | 0 bindings |
| key bindings | the update gives no key a second binding | PASS | same keys with more than one binding as a new installation |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570) |
| server list | the player's own servers stay, in their order | PASS | before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')] |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| continuity | the server knows every block and item of the test client (but those in continuity_allow.json client_only) | PASS | 41010 ids probed, 15 unknown to the server, 15 of them allowed |
| server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| server | the pack's data pack is active | PASS | lt-in: Easy Shulker Boxes)], [tectonic:tectonic (built-in: Tectonic)], [spell_engine:trinkets_compat (built-in: Spell Engine)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [decocraft_dynamic_assets (built-in)], [wov |
| server commands | essential_commands: the commands players need are there | PASS | /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp |
| server commands | essential_commands: the commands that are switched off are off | **FAIL** | 22 commands; still there: /repair |
| server commands | openpartiesandclaims: the commands players need are there | PASS | /opac, /oparties, /oclaims |
| server commands | invview: the commands players need are there | PASS | /view |
| server commands | vanish: the commands players need are there | PASS | /vanish |
| server commands | deathbackup: the commands players need are there | PASS | /deathbackup |
| server commands | death-log: the commands players need are there | PASS | /deathlog |
| server commands | tiab: the commands players need are there | PASS | /tiab |
| server commands | letmedespawn: the commands players need are there | PASS | /letmedespawn |
| continuity | axolotls saved before More Axolotl Variants keep their colour (old "Variant" number) | PASS | wild -> minecraft:wild, gold -> minecraft:gold, cyan -> minecraft:cyan, blue -> minecraft:blue |
| server | the server loads the whole quest book | PASS | 18 chapters, 463 quests (release files: 18 chapters, 463 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 36 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 48 s, 1 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 8 s, 0 known errors |
| continuity | the canary of this release is built (for the next release check) | PASS | CANARY-BUILT 18504 blocks, 22491 items in 833 chests |
| server | the world of V1.7.0 loads in V1.7.3 | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (3_last_release) | PASS | 0 known |
| continuity | every block of V1.7.0's canary is still there | PASS | 18489 blocks (1 more were already air in V1.7.0's own save: not checked) |
| continuity | every item in V1.7.0's canary chests is still there | PASS | 22448 items |
| server crafting | join the server | PASS | in the world |
| server crafting | the server sends the whole quest book | PASS | 18 chapters, 463 quests (release files: 18, 463) |
| server crafting | J opens the quest book on the server | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| server crafting | quests done in the last release's world are still done | PASS | 18 quests, not done any more: [] |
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

- quest book: 2 new quests
- mods added: Profet's Veinminer, Iron Furnaces (Fabric & NeoForge)
- mods updated: Quest Icons, Beach Craft
- server pack mod versions changed: questsicons 1.3.8+26.3 -> 1.3.13+26.3, raft 3.4.13+26.3 -> 3.4.14+26.3
- client overrides: changed config/EssentialCommands.properties, config/bcc-common.json, config/questsicons/pack_options.json, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/prologue.snbt, config/questsicons/quests/chapters/settler.snbt, wover-packs/dreamcraft-fixes/README.txt; added config/farmingforblockheads-common.toml, config/fwa-blacklist.json, wover-packs/dreamcraft-fixes/data/minecraft/dimension_type/the_nether.json; removed -
- server pack files: changed README.txt, config/EssentialCommands.properties, config/bcc-common.json, config/questsicons/pack_options.json, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/prologue.snbt, config/questsicons/quests/chapters/settler.snbt, wover-packs/dreamcraft-fixes/README.txt; added config/farmingforblockheads-common.toml, config/fwa-blacklist.json, wover-packs/dreamcraft-fixes/data/minecraft/dimension_type/the_nether.json; removed -
- item: 43 new (ironfurnaces:allthemodium_furnace, ironfurnaces:augment_blasting, ironfurnaces:augment_factory, ironfurnaces:augment_fuel, ironfurnaces:augment_generator, ironfurnaces:augment_smoking, ironfurnaces:augment_speed, ironfurnaces:copper_furnace (+35 more))
- block: 14 new (ironfurnaces:allthemodium_furnace, ironfurnaces:copper_furnace, ironfurnaces:crystal_furnace, ironfurnaces:diamond_furnace, ironfurnaces:emerald_furnace, ironfurnaces:gold_furnace, ironfurnaces:heater, ironfurnaces:iron_furnace (+6 more))
- block_entity_type: 14 new (ironfurnaces:allthemodium_furnace, ironfurnaces:copper_furnace, ironfurnaces:crystal_furnace, ironfurnaces:diamond_furnace, ironfurnaces:emerald_furnace, ironfurnaces:gold_furnace, ironfurnaces:heater, ironfurnaces:iron_furnace (+6 more))
- key bindings, new installation: 258; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.f = key.jei.focusSearch, key.swapOffhand; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.o = key.friends, key.jei.toggleOverlay; key.keyboard.page.down = key.jei.nextCategory, key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousCategory, key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.mouse.left = key.attack, key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItem, key.jei.maxTransferRecipeBookmark, key.jei.quickMove, key.jei.showRecipe2, key.jei.toggleCheatModeConfigButton, key.jei.toggleHideIngredient, key.jei.transferRecipeBookmark; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.cheatOneItemToInventory, key.jei.clearSearchBar, key.jei.showUses2, key.jei.toggleHideIngredientsWhenNotSearching, key.jei.toggleWildcardHideIngredient, key.use

## Log

```
14:04:29 V1.7.3: last release V1.7.0 (/home/user/Archive/research/dreamcraft-releases/V1.7.0)
14:04:30 release files: PASS client and server pack have the same version - client 'V1.7.3', server folder 'Dreamcraft 26.3 V1.7.3 Server'
14:04:30 release files: PASS client and server pack carry the same quest book - 18 chapters, 463 quests
14:04:30 release files: PASS config files in both packs are the same - 72 shared files
14:04:30 release files: PASS no player files in the client pack (an update would overwrite them) - none
14:04:30 release files: PASS no world or player files in the server pack - none
14:04:30 continuity: PASS quest progress of V1.7.0 is kept (no chapter, quest or task id gone) - 461 quests before, 463 now
14:04:30 continuity: PASS claimed rewards of V1.7.0 stay claimed (no reward id gone) - 528 rewards before
14:04:30 continuity: PASS no mod of V1.7.0 is gone (client pack) - 319 mods before, 321 now
14:04:30 continuity: PASS no mod of V1.7.0 is gone (server pack) - 261 mods before, 263 now
14:04:30 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
14:04:30 lock taken
14:04:31 client: 316 jars (321 manifest files), 114 override files, own mods: ['QuestIcons-1.3.13+26.3.jar', 'raft-3.4.14+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
14:04:32 release files: PASS client and server pack have the same version of every shared mod - 255 shared mods
14:04:33 release files: PASS every language loads (no broken lang file of a mod stops a whole language) - the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by 
14:09:18 rc_world: 285 s
14:09:18 new world (singleplayer): PASS a new world is created - in 79 s
14:09:18 new world (singleplayer): PASS the new world is drawn - after 91 s
14:09:18 new world (singleplayer): PASS worldgen of minecraft:overworld has the terralith biomes - NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90}
14:09:18 new world (singleplayer): PASS worldgen of minecraft:the_end has the betterend biomes - WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1}
14:09:18 new world (singleplayer): PASS worldgen of minecraft:the_nether has the betternether biomes - WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1}
14:09:18 new world (singleplayer): PASS the Endless Sea dimension exists - dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim]
14:09:18 new world (singleplayer): PASS J opens the quest book - screen net.kasax.questsicons.client.gui.QuestBookScreen
14:09:18 new world (singleplayer): PASS the quest book has every chapter and quest of the release - 18 chapters, 463 quests (release files: 18, 463)
14:09:18 new world (singleplayer): PASS quest progress reaches the player - quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true
14:09:18 new world (singleplayer): PASS new chunks generate and draw in minecraft:overworld - at 2400 -1800: 49/49 chunks generated, drawn true, 11 s
14:09:18 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_nether - at 600 600: 49/49 chunks generated, drawn true, 19 s
14:09:18 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_end - at 1400 900: 49/49 chunks generated, drawn true, 7 s
14:09:18 new world (singleplayer): PASS new chunks generate and draw in raft:raftdim - at 300 300: 49/49 chunks generated, drawn true, 11 s
14:09:18 new world (singleplayer): FAIL no unknown ERROR in the singleplayer log - 27 known, unknown: [14:05:54] [Render thread/ERROR] (WorldMap) io exception while checking versions: Online mod data expired! Date: Sun Dec 20 09:35:27 UTC 2026
14:09:18 quest book: PASS every item, mob, place and advancement the quest book names exists in the game - 716 ids
14:09:18 registries: PASS no item of V1.7.0 is gone - 22464 before, 22507 now
14:09:18 registries: PASS no block of V1.7.0 is gone - 19712 before, 19726 now
14:09:18 registries: PASS no entity of V1.7.0 is gone - 472 before, 472 now
14:09:18 registries: PASS no block entity type of V1.7.0 is gone - 476 before, 490 now
14:09:18 registries: PASS no enchantment of V1.7.0 is gone - 84 before, 84 now
14:09:18 registries: PASS no mob effect of V1.7.0 is gone - 157 before, 157 now
14:09:18 registries: PASS no potion of V1.7.0 is gone - 102 before, 102 now
14:09:18 registries: PASS no villager profession of V1.7.0 is gone - 35 before, 35 now
14:09:18 registries: PASS no biome of V1.7.0 is gone - 242 before, 242 now
14:09:18 registries: PASS no structure of V1.7.0 is gone - 1090 before, 1090 now
14:09:18 registries: PASS no dimension of V1.7.0 is gone - 5 before, 5 now
14:16:05 rc_crafting: 406 s
14:16:05 singleplayer crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
14:16:05 singleplayer crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
14:16:05 singleplayer crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
14:16:05 singleplayer crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
14:16:05 singleplayer crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
14:16:05 singleplayer crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
14:16:05 singleplayer crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
14:16:05 singleplayer crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
14:16:05 singleplayer crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
14:16:05 singleplayer crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
14:16:05 singleplayer crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
14:16:05 singleplayer crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
14:16:05 singleplayer crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
14:16:05 singleplayer crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
14:16:05 singleplayer crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
14:16:05 singleplayer crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
14:16:05 singleplayer crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
14:16:05 singleplayer crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
14:16:05 singleplayer crafting: PASS every log gives something in the 2x2 grid - 179 logs, without a result: [croptopia:cinnamon_log, croptopia:stripped_cinnamon_log, croptopia:cinnamon_wood, croptopia:stripped_cinnamon_wood, betternether:gl
14:16:05 singleplayer crafting: PASS every plank pair gives sticks in the 2x2 grid - 58 planks, other results: []
14:16:05 singleplayer crafting: PASS every crafting recipe is found by the recipe manager - 0 not found: []
14:20:27 rc_cooking: 262 s
14:20:27 cooking table: PASS Cooking for Blockheads cooking table - recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true
14:31:02 rc_rejoin: 634 s
14:31:02 rejoin (singleplayer): PASS singleplayer: first join: the player stands - drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 90, server: chun
14:31:02 rejoin (singleplayer): PASS singleplayer: main menu and back 1: the player stands - drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 173, server: chu
14:31:02 rejoin (singleplayer): PASS singleplayer: main menu and back 2: the player stands - drawn true, y 119.0 -> 119.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 258, server: chu
14:31:02 rejoin (singleplayer): PASS singleplayer: the trip takes the player to new land - at x -1376, z 1037 (trip to -1400, 1100)
14:31:02 rejoin (singleplayer): PASS singleplayer: after a trip to new land: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 402, server: chunk
14:31:02 rejoin (singleplayer): PASS singleplayer: main menu and back after the trip: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329, server: chunk
14:35:13 rc_crates: 250 s
14:35:13 loot crates: PASS crates: empty inventory, one crate - 0 of 12 openings gave nothing
14:35:13 loot crates: PASS crates: other cases - 0 of 8 openings gave nothing
14:37:13 rc_keys_new: 120 s
14:37:13 key bindings: FAIL no unknown ERROR in the log of the new installation - 11 known, unknown: [14:36:28] [Render thread/ERROR] (WorldMap) io exception while checking versions: Online mod data expired! Date: Sun Dec 20 09:35:27 UTC 2026
14:37:13 key bindings: PASS every key migration of the pack ran - pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key'
14:37:13 key bindings: PASS the keys the pack moves are in place, also in options.txt - 10 bindings
14:37:13 key bindings: PASS no key has a second binding that it did not have in V1.7.0 - 26 keys with more than one binding, none of them new
14:37:13 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137)
14:37:13 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
14:39:13 rc_keys_update: 120 s
14:39:13 key bindings: FAIL no unknown ERROR in the log of the update - 11 known, unknown: [14:38:28] [Render thread/ERROR] (WorldMap) io exception while checking versions: Online mod data expired! Date: Sun Dec 20 09:35:27 UTC 2026
14:39:13 key bindings: PASS every key migration of the pack ran on the update from V1.7.0 - journal of V1.7.0: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-p
14:39:13 key bindings: PASS every other key binding of V1.7.0 is kept - 258 bindings kept
14:39:13 key bindings: PASS the keys the update moves are in place, also in options.txt - 0 bindings
14:39:13 key bindings: PASS the update gives no key a second binding - same keys with more than one binding as a new installation
14:39:13 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570)
14:39:13 server list: PASS the player's own servers stay, in their order - before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friend
14:39:13 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
14:39:15 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/maj/rc173/server/Dreamcraft 26.3 V1.7.3 Server
14:40:44 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
14:40:44 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
14:40:53 continuity: PASS the server knows every block and item of the test client (but those in continuity_allow.json client_only) - 41010 ids probed, 15 unknown to the server, 15 of them allowed
14:40:53 canary: 18504 blocks, 22491 items in 833 chests (15 ids left out: unknown to the server)
14:42:05 server: PASS server starts again on its world - 0 ERROR lines in the boot log
14:42:05 server: PASS no unknown ERROR in the boot log (2_restart) - 0 known
14:42:07 server: PASS the pack's data pack is active - lt-in: Easy Shulker Boxes)], [tectonic:tectonic (built-in: Tectonic)], [spell_engine:trinkets_compat (built-in: Spell Engine)], [t_and_t:resources/t_and_t_wayst
14:42:09 server commands: PASS essential_commands: the commands players need are there - /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp
14:42:09 server commands: FAIL essential_commands: the commands that are switched off are off - 22 commands; still there: /repair
14:42:09 server commands: PASS openpartiesandclaims: the commands players need are there - /opac, /oparties, /oclaims
14:42:09 server commands: PASS invview: the commands players need are there - /view
14:42:09 server commands: PASS vanish: the commands players need are there - /vanish
14:42:09 server commands: PASS deathbackup: the commands players need are there - /deathbackup
14:42:09 server commands: PASS death-log: the commands players need are there - /deathlog
14:42:09 server commands: PASS tiab: the commands players need are there - /tiab
14:42:09 server commands: PASS letmedespawn: the commands players need are there - /letmedespawn
14:42:31 continuity: PASS axolotls saved before More Axolotl Variants keep their colour (old "Variant" number) - wild -> minecraft:wild, gold -> minecraft:gold, cyan -> minecraft:cyan, blue -> minecraft:blue
14:42:31 server: PASS the server loads the whole quest book - 18 chapters, 463 quests (release files: 18 chapters, 463 quests)
14:43:07 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 36 s, 0 known errors
14:43:55 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 48 s, 1 known errors
14:44:01 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
14:44:09 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 8 s, 0 known errors
14:44:39 continuity: PASS the canary of this release is built (for the next release check) - CANARY-BUILT 18504 blocks, 22491 items in 833 chests
14:44:44 canary world of V1.7.3: 5572 KB, 18 quests marked done
14:45:55 server: PASS the world of V1.7.0 loads in V1.7.3 - 0 ERROR lines in the boot log
14:45:55 server: PASS no unknown ERROR in the boot log (3_last_release) - 0 known
14:46:03 continuity: PASS every block of V1.7.0's canary is still there - 18489 blocks (1 more were already air in V1.7.0's own save: not checked)
14:46:03 continuity: PASS every item in V1.7.0's canary chests is still there - 22448 items
14:52:09 rc_crafting_server: 366 s
14:52:09 server crafting: PASS join the server - in the world
14:52:09 server crafting: PASS the server sends the whole quest book - 18 chapters, 463 quests (release files: 18, 463)
14:52:09 server crafting: PASS J opens the quest book on the server - screen net.kasax.questsicons.client.gui.QuestBookScreen
14:52:09 server crafting: PASS quests done in the last release's world are still done - 18 quests, not done any more: []
14:52:09 server crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
14:52:09 server crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
14:52:09 server crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
14:52:09 server crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
14:52:09 server crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
14:52:09 server crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
14:52:09 server crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
14:52:09 server crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
14:52:09 server crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
14:52:09 server crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
14:52:09 server crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
14:52:09 server crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
14:52:09 server crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
14:52:09 server crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
14:52:09 server crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
14:52:09 server crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
14:52:09 server crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
14:52:09 server crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
14:58:17 rc_rejoin_server: 367 s
14:58:17 rejoin (server): PASS server: first join: the player stands - drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
14:58:17 rejoin (server): PASS server: disconnect and join again 1: the player stands - drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
14:58:17 rejoin (server): PASS server: disconnect and join again 2: the player stands - drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
14:58:17 rejoin (server): PASS server: the trip takes the player to new land - at x -1376, z 1037 (trip to -1400, 1100)
14:58:17 rejoin (server): PASS server: after a trip to new land: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 472
14:58:17 rejoin (server): PASS server: disconnect and join again after the trip: the player stands - drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329
```
