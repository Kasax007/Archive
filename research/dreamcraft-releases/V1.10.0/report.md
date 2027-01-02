# Release check V1.10.0

- Client: `Dreamcraft 26.3 V1.10.0.zip`
- Server: `Dreamcraft 26.3 V1.10.0 Server Pack.zip`
- Compared with: V1.9.2
- Result: **PASS** (143 of 143 checks, run in parts)

- Part A: 38 of 38, static, world
- Part B: 48 of 48, crafting, cooking, rejoin, crates, keys
- Part D: 57 of 57, server, leaving and joining again on the server
- The packages of the check and the uploaded ones differ in three numbers: the file ids of Quest Icons 1.3.19, Beach Craft 3.4.18 and
  Tamacraft 1.3.9 in manifest.json
- The server part ran twice. The first run had 54 of 57: all three were the line "failed to connect to mojang session server" of a library,
  which V1.9.2 writes on this test machine as well (no way out to Mojang). It is on the list of known messages now; the second run is part D
- Besides: a V1.10.0 player on a V1.9.2 server (4 of 4, 908 of 908 blocks right) and a V1.9.2 player on the V1.10.0 server (refused with
  "Received 2540 registry entries that are unknown to this client", as the changelog says)

| Part | Group | Check | Result | Details |
| --- | --- | --- | --- | --- |
| A | release files | client and server pack have the same version | PASS | client 'V1.10.0', server folder 'Dreamcraft 26.3 V1.10.0 Server' |
| A | release files | client and server pack carry the same quest book | PASS | 24 chapters, 659 quests |
| A | release files | config files in both packs are the same | PASS | 118 shared files |
| A | release files | no player files in the client pack (an update would overwrite them) | PASS | none |
| A | release files | no world or player files in the server pack | PASS | none |
| A | continuity | quest progress of V1.9.2 is kept (no chapter, quest or task id gone) | PASS | 637 quests before, 659 now |
| A | continuity | claimed rewards of V1.9.2 stay claimed (no reward id gone) | PASS | 770 rewards before |
| A | continuity | no mod of V1.9.2 is gone (client pack) | PASS | 335 mods before, 337 now |
| A | continuity | no mod of V1.9.2 is gone (server pack) | PASS | 272 mods before, 274 now |
| A | release files | client and server pack have the same version of every shared mod | PASS | 266 shared mods |
| A | release files | the test client runs the Fabric API of the pack | PASS | test client 0.170.0+26.3 (fabric_version in gradle.properties), pack 0.170.0+26.3 |
| A | release files | every language loads (no broken lang file of a mod stops a whole language) | PASS | the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by debugify-26.3.0.0.jar (not JSON (Expecting ',' delimiter: line 78 column 1 (char |
| A | new world (singleplayer) | a new world is created | PASS | in 50 s |
| A | new world (singleplayer) | the new world is drawn | PASS | after 58 s |
| A | new world (singleplayer) | worldgen of minecraft:overworld has the terralith biomes | PASS | NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90} |
| A | new world (singleplayer) | worldgen of minecraft:the_end has the betterend biomes | PASS | WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1} |
| A | new world (singleplayer) | worldgen of minecraft:the_nether has the betternether biomes | PASS | WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1} |
| A | new world (singleplayer) | the Endless Sea dimension exists | PASS | dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim] |
| A | new world (singleplayer) | J opens the quest book | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| A | new world (singleplayer) | the quest book has every chapter and quest of the release | PASS | 24 chapters, 659 quests (release files: 24, 659) |
| A | new world (singleplayer) | quest progress reaches the player | PASS | quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true |
| A | new world (singleplayer) | new chunks generate and draw in minecraft:overworld | PASS | at 2400 -1800: 49/49 chunks generated, drawn true, 8 s |
| A | new world (singleplayer) | new chunks generate and draw in minecraft:the_nether | PASS | at 600 600: 49/49 chunks generated, drawn true, 18 s |
| A | new world (singleplayer) | new chunks generate and draw in minecraft:the_end | PASS | at 1400 900: 49/49 chunks generated, drawn true, 6 s |
| A | new world (singleplayer) | new chunks generate and draw in raft:raftdim | PASS | at 300 300: 49/49 chunks generated, drawn true, 8 s |
| A | new world (singleplayer) | no unknown ERROR in the singleplayer log | PASS | 27 known |
| A | quest book | every item, mob, place and advancement the quest book names exists in the game | PASS | 948 ids |
| A | registries | no item of V1.9.2 is gone | PASS | 23497 before, 24745 now |
| A | registries | no block of V1.9.2 is gone | PASS | 20082 before, 21287 now |
| A | registries | no entity of V1.9.2 is gone | PASS | 475 before, 479 now |
| A | registries | no block entity type of V1.9.2 is gone | PASS | 581 before, 609 now |
| A | registries | no enchantment of V1.9.2 is gone | PASS | 86 before, 88 now |
| A | registries | no mob effect of V1.9.2 is gone | PASS | 157 before, 170 now |
| A | registries | no potion of V1.9.2 is gone | PASS | 102 before, 102 now |
| A | registries | no villager profession of V1.9.2 is gone | PASS | 35 before, 36 now |
| A | registries | no biome of V1.9.2 is gone | PASS | 242 before, 242 now |
| A | registries | no structure of V1.9.2 is gone | PASS | 1090 before, 1090 now |
| A | registries | no dimension of V1.9.2 is gone | PASS | 5 before, 5 now |
| B | release files | client and server pack have the same version of every shared mod | PASS | 266 shared mods |
| B | release files | the test client runs the Fabric API of the pack | PASS | test client 0.170.0+26.3 (fabric_version in gradle.properties), pack 0.170.0+26.3 |
| B | release files | every language loads (no broken lang file of a mod stops a whole language) | PASS | the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by debugify-26.3.0.0.jar (not JSON (Expecting ',' delimiter: line 78 column 1 (char |
| B | singleplayer crafting | 2x2 log shows planks | PASS | result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty] |
| B | singleplayer crafting | 2x2 planks taken out | PASS | minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty |
| B | singleplayer crafting | 2x2 two planks show sticks | PASS | result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty] |
| B | singleplayer crafting | 2x2 sticks taken out | PASS | minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty |
| B | singleplayer crafting | 2x2 four planks show a crafting table | PASS | result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks] |
| B | singleplayer crafting | 2x2 crafting table taken out | PASS | minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty |
| B | singleplayer crafting | 2x2 birch logs show planks | PASS | result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty] |
| B | singleplayer crafting | 2x2 shift-click crafts all logs | PASS | minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty |
| B | singleplayer crafting | crafting table opens | PASS | net.minecraft.client.gui.screens.inventory.CraftingScreen |
| B | singleplayer crafting | 3x3 log shows planks | PASS | result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty] |
| B | singleplayer crafting | 3x3 planks taken out | PASS | minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty |
| B | singleplayer crafting | 3x3 planks and sticks show a wooden pickaxe | PASS | result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:stick empty] |
| B | singleplayer crafting | 3x3 pickaxe taken out | PASS | minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty |
| B | singleplayer crafting | 3x3 Graveyard white bone staff after owning a staff | PASS | result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:lower_bone_staff empty] |
| B | singleplayer crafting | 2x2 Graveyard charred log shows planks | PASS | result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty] |
| B | singleplayer crafting | 2x2 charred planks taken out | PASS | graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty |
| B | singleplayer crafting | 2x2 two charred planks show sticks | PASS | result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty] |
| B | singleplayer crafting | 2x2 Graveyard stripped scorched wood shows planks | PASS | result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood] |
| B | singleplayer crafting | every log gives something in the 2x2 grid | PASS | 215 logs, without a result: [croptopia:cinnamon_log, croptopia:stripped_cinnamon_log, croptopia:cinnamon_wood, croptopia:stripped_cinnamon_wood, betternether:gloomwood_transition_log, betternether:gloomwood_transition_stripped_log] (by desi |
| B | singleplayer crafting | every plank pair gives sticks in the 2x2 grid | PASS | 68 planks, other results: [] |
| B | singleplayer crafting | every crafting recipe is found by the recipe manager | PASS | 0 not found: [] |
| B | singleplayer crafting | every crafting recipe gives something | PASS | 0 give nothing: [] |
| B | cooking table | Cooking for Blockheads cooking table | PASS | recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true |
| B | rejoin (singleplayer) | singleplayer: first join: the player stands | PASS | drawn true, y 117.0 -> 117.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 115, server: chunk loaded, entity-ticking, y, chunks = true,true,117.0,1299 |
| B | rejoin (singleplayer) | singleplayer: main menu and back 1: the player stands | PASS | drawn true, y 117.0 -> 117.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 206, server: chunk loaded, entity-ticking, y, chunks = true,true,117.0,1511 |
| B | rejoin (singleplayer) | singleplayer: main menu and back 2: the player stands | PASS | drawn true, y 117.0 -> 117.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 295, server: chunk loaded, entity-ticking, y, chunks = true,true,117.0,1819 |
| B | rejoin (singleplayer) | singleplayer: the trip takes the player to new land | PASS | at x -1376, z 1037 (trip to -1400, 1100) |
| B | rejoin (singleplayer) | singleplayer: after a trip to new land: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 393, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| B | rejoin (singleplayer) | singleplayer: main menu and back after the trip: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329, server: chunk loaded, entity-ticking, y, chunks = true,true,64.5,2578 |
| B | loot crates | crates: empty inventory, one crate | PASS | 0 of 12 openings gave nothing |
| B | loot crates | crates: other cases | PASS | 0 of 8 openings gave nothing |
| B | key bindings | no unknown ERROR in the log of the new installation | PASS | 12 known |
| B | key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-v |
| B | key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| B | key bindings | no key has a second binding that it did not have in V1.9.2 | PASS | 26 keys with more than one binding, none of them new |
| B | server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137) |
| B | server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| B | key bindings | no unknown ERROR in the log of the update | PASS | 12 known |
| B | key bindings | every key migration of the pack ran on the update from V1.9.2 | PASS | journal of V1.9.2: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dre |
| B | key bindings | every other key binding of V1.9.2 is kept | PASS | 263 bindings kept |
| B | key bindings | the keys the update moves are in place, also in options.txt | PASS | 0 bindings |
| B | key bindings | the update gives no key a second binding | PASS | same keys with more than one binding as a new installation |
| B | server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570) |
| B | server list | the player's own servers stay, in their order | PASS | before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')] |
| B | server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| D | release files | client and server pack have the same version of every shared mod | PASS | 266 shared mods |
| D | release files | the test client runs the Fabric API of the pack | PASS | test client 0.170.0+26.3 (fabric_version in gradle.properties), pack 0.170.0+26.3 |
| D | release files | every language loads (no broken lang file of a mod stops a whole language) | PASS | the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by debugify-26.3.0.0.jar (not JSON (Expecting ',' delimiter: line 78 column 1 (char |
| D | server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| D | server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| D | continuity | the server knows every block and item of the test client (but those in continuity_allow.json client_only) | PASS | 44809 ids probed, 15 unknown to the server, 15 of them allowed |
| D | server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| D | server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| D | server | the pack's data pack is active | PASS | c:overrides (built-in: Mystical Agriculture Tiered Crystals)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [decocraft_dynamic_assets (built-in)], [wov |
| D | server commands | essential_commands: the commands players need are there | PASS | /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp, /repair |
| D | server commands | essential_commands: the commands that are switched off are off | PASS | 21 commands |
| D | server commands | openpartiesandclaims: the commands players need are there | PASS | /opac, /oparties, /oclaims |
| D | server commands | invview: the commands players need are there | PASS | /view |
| D | server commands | vanish: the commands players need are there | PASS | /vanish |
| D | server commands | deathbackup: the commands players need are there | PASS | /deathbackup |
| D | server commands | death-log: the commands players need are there | PASS | /deathlog |
| D | server commands | tiab: the commands players need are there | PASS | /tiab |
| D | server commands | letmedespawn: the commands players need are there | PASS | /letmedespawn |
| D | continuity | axolotls saved before More Axolotl Variants keep their colour (old "Variant" number) | PASS | wild -> minecraft:wild, gold -> minecraft:gold, cyan -> minecraft:cyan, blue -> minecraft:blue |
| D | server | the server loads the whole quest book | PASS | 24 chapters, 659 quests (release files: 24 chapters, 659 quests) |
| D | chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 30 s, 0 known errors |
| D | chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 42 s, 1 known errors |
| D | chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| D | chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 8 s, 0 known errors |
| D | continuity | the canary of this release is built (for the next release check) | PASS | CANARY-BUILT 20065 blocks, 24729 items in 916 chests |
| D | server | the world of V1.9.2 loads in V1.10.0 | PASS | 0 ERROR lines in the boot log |
| D | server | no unknown ERROR in the boot log (3_last_release) | PASS | 0 known |
| D | continuity | every block of V1.9.2's canary is still there | PASS | 18656 blocks (204 more were already air in V1.9.2's own save: not checked) |
| D | continuity | every item in V1.9.2's canary chests is still there | PASS | 23481 items |
| D | server crafting | join the server | PASS | in the world |
| D | server crafting | the server sends the whole quest book | PASS | 24 chapters, 659 quests (release files: 24, 659) |
| D | server crafting | J opens the quest book on the server | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| D | server crafting | quests done in the last release's world are still done | PASS | 23 quests, not done any more: [] |
| D | server crafting | 2x2 log shows planks | PASS | result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty] |
| D | server crafting | 2x2 planks taken out | PASS | minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty |
| D | server crafting | 2x2 two planks show sticks | PASS | result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty] |
| D | server crafting | 2x2 sticks taken out | PASS | minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty |
| D | server crafting | 2x2 four planks show a crafting table | PASS | result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks] |
| D | server crafting | 2x2 crafting table taken out | PASS | minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty |
| D | server crafting | 2x2 birch logs show planks | PASS | result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty] |
| D | server crafting | 2x2 shift-click crafts all logs | PASS | minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty |
| D | server crafting | crafting table opens | PASS | net.minecraft.client.gui.screens.inventory.CraftingScreen |
| D | server crafting | 3x3 log shows planks | PASS | result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty] |
| D | server crafting | 3x3 planks taken out | PASS | minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty |
| D | server crafting | 3x3 planks and sticks show a wooden pickaxe | PASS | result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:stick empty] |
| D | server crafting | 3x3 pickaxe taken out | PASS | minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty |
| D | server crafting | 3x3 Graveyard white bone staff after owning a staff | PASS | result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:lower_bone_staff empty] |
| D | server crafting | 2x2 Graveyard charred log shows planks | PASS | result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty] |
| D | server crafting | 2x2 charred planks taken out | PASS | graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty |
| D | server crafting | 2x2 two charred planks show sticks | PASS | result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty] |
| D | server crafting | 2x2 Graveyard stripped scorched wood shows planks | PASS | result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood] |
| D | rejoin (server) | server: first join: the player stands | PASS | drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
| D | rejoin (server) | server: disconnect and join again 1: the player stands | PASS | drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
| D | rejoin (server) | server: disconnect and join again 2: the player stands | PASS | drawn true, y 100.0 -> 100.0 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
| D | rejoin (server) | server: the trip takes the player to new land | PASS | at x -1376, z 1037 (trip to -1400, 1100) |
| D | rejoin (server) | server: after a trip to new land: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 472 |
| D | rejoin (server) | server: disconnect and join again after the trip: the player stands | PASS | drawn true, y 64.5 -> 64.5 after 10 s, on ground true, chunk at the player loaded (net.minecraft.world.level.chunk.LevelChunk), client chunks 329 |
