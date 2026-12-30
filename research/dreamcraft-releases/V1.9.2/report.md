# Release check V1.9.2

- Client: `Dreamcraft 26.3 V1.9.2.zip`
- Server: `Dreamcraft 26.3 V1.9.2 Server Pack.zip`
- Compared with: V1.9.1
- Result: **PASS** (140 of 140 checks, run in parts)

- Part A: 98 of 98, static, world, rejoin, server
- Part B: 42 of 42, crafting, cooking, crates, keys
- The packages of the check and the uploaded ones differ in one number: the file id of Quest Icons 1.3.18 in manifest.json
- Besides: a V1.9.2 player on a V1.9.1 server and a V1.9.1 player on the V1.9.2 server (4 of 4 each, 908 of 908 blocks
  right), the update steps for server owners (23 of 23)

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version | PASS | client 'V1.9.2', server folder 'Dreamcraft 26.3 V1.9.2 Server' |
| release files | client and server pack carry the same quest book | PASS | 23 chapters, 637 quests |
| release files | config files in both packs are the same | PASS | 117 shared files |
| release files | no player files in the client pack (an update would overwrite them) | PASS | none |
| release files | no world or player files in the server pack | PASS | none |
| continuity | quest progress of V1.9.1 is kept (no chapter, quest or task id gone) | PASS | 636 quests before, 637 now |
| continuity | claimed rewards of V1.9.1 stay claimed (no reward id gone) | PASS | 769 rewards before |
| continuity | no mod of V1.9.1 is gone (client pack) | PASS | 335 mods before, 335 now |
| continuity | no mod of V1.9.1 is gone (server pack) | PASS | 272 mods before, 272 now |
| release files | client and server pack have the same version of every shared mod | PASS | 264 shared mods |
| release files | the test client runs the Fabric API of the pack | PASS | test client 0.170.0+26.3 (fabric_version in gradle.properties), pack 0.170.0+26.3 |
| release files | every language loads (no broken lang file of a mod stops a whole language) | PASS | the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by debugify-26.3.0.0.jar (not JSON (Expecting ',' delimiter: line 78 column 1 (char |
| new world (singleplayer) | a new world is created | PASS | in 78 s |
| new world (singleplayer) | the new world is drawn | PASS | after 89 s |
| new world (singleplayer) | worldgen of minecraft:overworld has the terralith biomes | PASS | NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90} |
| new world (singleplayer) | worldgen of minecraft:the_end has the betterend biomes | PASS | WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | worldgen of minecraft:the_nether has the betternether biomes | PASS | WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1} |
| new world (singleplayer) | the Endless Sea dimension exists | PASS | dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim] |
| new world (singleplayer) | J opens the quest book | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| new world (singleplayer) | the quest book has every chapter and quest of the release | PASS | 23 chapters, 637 quests (release files: 23, 637) |
| new world (singleplayer) | quest progress reaches the player | PASS | quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true |
| new world (singleplayer) | new chunks generate and draw in minecraft:overworld | PASS | at 2400 -1800: 49/49 chunks generated, drawn true, 10 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_nether | PASS | at 600 600: 49/49 chunks generated, drawn true, 23 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_end | PASS | at 1400 900: 49/49 chunks generated, drawn true, 6 s |
| new world (singleplayer) | new chunks generate and draw in raft:raftdim | PASS | at 300 300: 49/49 chunks generated, drawn true, 8 s |
| new world (singleplayer) | no unknown ERROR in the singleplayer log | PASS | 26 known |
| quest book | every item, mob, place and advancement the quest book names exists in the game | PASS | 904 ids |
| registries | no item of V1.9.1 is gone | PASS | 23497 before, 23497 now |
| registries | no block of V1.9.1 is gone | PASS | 20082 before, 20082 now |
| registries | no entity of V1.9.1 is gone | PASS | 475 before, 475 now |
| registries | no block entity type of V1.9.1 is gone | PASS | 581 before, 581 now |
| registries | no enchantment of V1.9.1 is gone | PASS | 86 before, 86 now |
| registries | no mob effect of V1.9.1 is gone | PASS | 157 before, 157 now |
| registries | no potion of V1.9.1 is gone | PASS | 102 before, 102 now |
| registries | no villager profession of V1.9.1 is gone | PASS | 35 before, 35 now |
| registries | no biome of V1.9.1 is gone | PASS | 242 before, 242 now |
| registries | no structure of V1.9.1 is gone | PASS | 1090 before, 1090 now |
| registries | no dimension of V1.9.1 is gone | PASS | 5 before, 5 now |
| rejoin (singleplayer) | singleplayer: first join: the player stands | PASS | drawn true, y 112.0 -> 112.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 127, server: chunk loaded, entity-ticking, y, chunks = true,true,112.0,1337 |
| rejoin (singleplayer) | singleplayer: main menu and back 1: the player stands | PASS | drawn true, y 112.0 -> 112.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 237, server: chunk loaded, entity-ticking, y, chunks = true,true,112.0,1653 |
| rejoin (singleplayer) | singleplayer: main menu and back 2: the player stands | PASS | drawn true, y 112.0 -> 112.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 299, server: chunk loaded, entity-ticking, y, chunks = true,true,112.0,1823 |
| rejoin (singleplayer) | singleplayer: the trip takes the player to new land | PASS | at x -1376, z 1037 (trip to -1400, 1100) |
| rejoin (singleplayer) | singleplayer: after a trip to new land: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 393, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| rejoin (singleplayer) | singleplayer: main menu and back after the trip: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| continuity | the server knows every block and item of the test client (but those in continuity_allow.json client_only) | PASS | 42356 ids probed, 15 unknown to the server, 15 of them allowed |
| server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| server | the pack's data pack is active | PASS | riculture Tiered Crystals)], [spell_engine:trinkets_compat (built-in: Spell Engine)], [tectonic:tectonic (built-in: Tectonic)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [decocraft_dynamic_assets (built-in)], [wov |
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
| server | the server loads the whole quest book | PASS | 23 chapters, 637 quests (release files: 23 chapters, 637 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 38 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 56 s, 1 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 10 s, 0 known errors |
| continuity | the canary of this release is built (for the next release check) | PASS | CANARY-BUILT 18860 blocks, 23481 items in 870 chests |
| server | the world of V1.9.1 loads in V1.9.2 | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (3_last_release) | PASS | 0 known |
| continuity | every block of V1.9.1's canary is still there | PASS | 18675 blocks (185 more were already air in V1.9.1's own save: not checked) |
| continuity | every item in V1.9.1's canary chests is still there | PASS | 23481 items |
| server crafting | join the server | PASS | in the world |
| server crafting | the server sends the whole quest book | PASS | 23 chapters, 637 quests (release files: 23, 637) |
| server crafting | J opens the quest book on the server | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| server crafting | quests done in the last release's world are still done | PASS | 23 quests, not done any more: [] |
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
| release files | client and server pack have the same version of every shared mod | PASS | 264 shared mods |
| release files | the test client runs the Fabric API of the pack | PASS | test client 0.170.0+26.3 (fabric_version in gradle.properties), pack 0.170.0+26.3 |
| release files | every language loads (no broken lang file of a mod stops a whole language) | PASS | the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by debugify-26.3.0.0.jar (not JSON (Expecting ',' delimiter: line 78 column 1 (char |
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
| loot crates | crates: empty inventory, one crate | PASS | 0 of 12 openings gave nothing |
| loot crates | crates: other cases | PASS | 0 of 8 openings gave nothing |
| key bindings | no unknown ERROR in the log of the new installation | PASS | 11 known |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-v |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | no key has a second binding that it did not have in V1.9.1 | PASS | 26 keys with more than one binding, none of them new |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137) |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| key bindings | no unknown ERROR in the log of the update | PASS | 11 known |
| key bindings | every key migration of the pack ran on the update from V1.9.1 | PASS | journal of V1.9.1: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dre |
| key bindings | every other key binding of V1.9.1 is kept | PASS | 263 bindings kept |
| key bindings | the keys the update moves are in place, also in options.txt | PASS | 0 bindings |
| key bindings | the update gives no key a second binding | PASS | same keys with more than one binding as a new installation |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570) |
| server list | the player's own servers stay, in their order | PASS | before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')] |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
