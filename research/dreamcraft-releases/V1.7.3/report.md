# Release check V1.7.3

- Client: `Dreamcraft 26.3 V1.7.3.zip`
- Server: `Dreamcraft 26.3 V1.7.3 Server Pack.zip`
- Compared with: V1.7.0
- Result: **PASS**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version of every shared mod | PASS | 255 shared mods |
| release files | every language loads (no broken lang file of a mod stops a whole language) | PASS | the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by debugify-26.3.0.0.jar (not JSON (Expecting ',' delimiter: line 78 column 1 (char |
| new world (singleplayer) | a new world is created | PASS | in 85 s |
| new world (singleplayer) | the new world is drawn | PASS | after 101 s |
| new world (singleplayer) | worldgen of minecraft:overworld has the terralith biomes | PASS | NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90} |
| new world (singleplayer) | worldgen of minecraft:the_end has the betterend biomes | PASS | WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | worldgen of minecraft:the_nether has the betternether biomes | PASS | WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1} |
| new world (singleplayer) | the Endless Sea dimension exists | PASS | dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim] |
| new world (singleplayer) | J opens the quest book | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| new world (singleplayer) | the quest book has every chapter and quest of the release | PASS | 18 chapters, 463 quests (release files: 18, 463) |
| new world (singleplayer) | quest progress reaches the player | PASS | quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true |
| new world (singleplayer) | new chunks generate and draw in minecraft:overworld | PASS | at 2400 -1800: 49/49 chunks generated, drawn true, 12 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_nether | PASS | at 600 600: 49/49 chunks generated, drawn true, 24 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_end | PASS | at 1400 900: 49/49 chunks generated, drawn true, 7 s |
| new world (singleplayer) | new chunks generate and draw in raft:raftdim | PASS | at 300 300: 49/49 chunks generated, drawn true, 11 s |
| new world (singleplayer) | no unknown ERROR in the singleplayer log | PASS | 28 known |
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
| key bindings | no unknown ERROR in the log of the new installation | PASS | 12 known |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key'] |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | no key has a second binding that it did not have in V1.7.0 | PASS | 26 keys with more than one binding, none of them new |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137) |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| key bindings | no unknown ERROR in the log of the update | PASS | 13 known |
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
| server | the pack's data pack is active | PASS | lt-in: Easy Shulker Boxes)], [spell_engine:trinkets_compat (built-in: Spell Engine)], [tectonic:tectonic (built-in: Tectonic)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [decocraft_dynamic_assets (built-in)], [wov |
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
| server | the server loads the whole quest book | PASS | 18 chapters, 463 quests (release files: 18 chapters, 463 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 36 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 50 s, 1 known errors |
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

## Changes since the last release

- item: 43 new (ironfurnaces:allthemodium_furnace, ironfurnaces:augment_blasting, ironfurnaces:augment_factory, ironfurnaces:augment_fuel, ironfurnaces:augment_generator, ironfurnaces:augment_smoking, ironfurnaces:augment_speed, ironfurnaces:copper_furnace (+35 more))
- block: 14 new (ironfurnaces:allthemodium_furnace, ironfurnaces:copper_furnace, ironfurnaces:crystal_furnace, ironfurnaces:diamond_furnace, ironfurnaces:emerald_furnace, ironfurnaces:gold_furnace, ironfurnaces:heater, ironfurnaces:iron_furnace (+6 more))
- block_entity_type: 14 new (ironfurnaces:allthemodium_furnace, ironfurnaces:copper_furnace, ironfurnaces:crystal_furnace, ironfurnaces:diamond_furnace, ironfurnaces:emerald_furnace, ironfurnaces:gold_furnace, ironfurnaces:heater, ironfurnaces:iron_furnace (+6 more))
- key bindings, new installation: 258; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.f = key.jei.focusSearch, key.swapOffhand; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.o = key.friends, key.jei.toggleOverlay; key.keyboard.page.down = key.jei.nextCategory, key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousCategory, key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.mouse.left = key.attack, key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItem, key.jei.maxTransferRecipeBookmark, key.jei.quickMove, key.jei.showRecipe2, key.jei.toggleCheatModeConfigButton, key.jei.toggleHideIngredient, key.jei.transferRecipeBookmark; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.cheatOneItemToInventory, key.jei.clearSearchBar, key.jei.showUses2, key.jei.toggleHideIngredientsWhenNotSearching, key.jei.toggleWildcardHideIngredient, key.use

## Log

```
14:59:30 V1.7.3: last release V1.7.0 (/home/user/Archive/research/dreamcraft-releases/V1.7.0)
14:59:30 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
14:59:30 lock taken
14:59:35 client: 316 jars (321 manifest files), 114 override files, own mods: ['QuestIcons-1.3.13+26.3.jar', 'raft-3.4.14+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
14:59:36 release files: PASS client and server pack have the same version of every shared mod - 255 shared mods
14:59:37 release files: PASS every language loads (no broken lang file of a mod stops a whole language) - the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by 
15:04:35 rc_world: 297 s
15:04:35 new world (singleplayer): PASS a new world is created - in 85 s
15:04:35 new world (singleplayer): PASS the new world is drawn - after 101 s
15:04:35 new world (singleplayer): PASS worldgen of minecraft:overworld has the terralith biomes - NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90}
15:04:35 new world (singleplayer): PASS worldgen of minecraft:the_end has the betterend biomes - WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1}
15:04:35 new world (singleplayer): PASS worldgen of minecraft:the_nether has the betternether biomes - WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1}
15:04:35 new world (singleplayer): PASS the Endless Sea dimension exists - dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim]
15:04:35 new world (singleplayer): PASS J opens the quest book - screen net.kasax.questsicons.client.gui.QuestBookScreen
15:04:35 new world (singleplayer): PASS the quest book has every chapter and quest of the release - 18 chapters, 463 quests (release files: 18, 463)
15:04:35 new world (singleplayer): PASS quest progress reaches the player - quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true
15:04:35 new world (singleplayer): PASS new chunks generate and draw in minecraft:overworld - at 2400 -1800: 49/49 chunks generated, drawn true, 12 s
15:04:35 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_nether - at 600 600: 49/49 chunks generated, drawn true, 24 s
15:04:35 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_end - at 1400 900: 49/49 chunks generated, drawn true, 7 s
15:04:35 new world (singleplayer): PASS new chunks generate and draw in raft:raftdim - at 300 300: 49/49 chunks generated, drawn true, 11 s
15:04:35 new world (singleplayer): PASS no unknown ERROR in the singleplayer log - 28 known
15:04:35 quest book: PASS every item, mob, place and advancement the quest book names exists in the game - 716 ids
15:04:35 registries: PASS no item of V1.7.0 is gone - 22464 before, 22507 now
15:04:35 registries: PASS no block of V1.7.0 is gone - 19712 before, 19726 now
15:04:35 registries: PASS no entity of V1.7.0 is gone - 472 before, 472 now
15:04:35 registries: PASS no block entity type of V1.7.0 is gone - 476 before, 490 now
15:04:35 registries: PASS no enchantment of V1.7.0 is gone - 84 before, 84 now
15:04:35 registries: PASS no mob effect of V1.7.0 is gone - 157 before, 157 now
15:04:35 registries: PASS no potion of V1.7.0 is gone - 102 before, 102 now
15:04:35 registries: PASS no villager profession of V1.7.0 is gone - 35 before, 35 now
15:04:35 registries: PASS no biome of V1.7.0 is gone - 242 before, 242 now
15:04:35 registries: PASS no structure of V1.7.0 is gone - 1090 before, 1090 now
15:04:35 registries: PASS no dimension of V1.7.0 is gone - 5 before, 5 now
15:07:01 rc_keys_new: 146 s
15:07:01 key bindings: PASS no unknown ERROR in the log of the new installation - 12 known
15:07:01 key bindings: PASS every key migration of the pack ran - pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key'
15:07:01 key bindings: PASS the keys the pack moves are in place, also in options.txt - 10 bindings
15:07:01 key bindings: PASS no key has a second binding that it did not have in V1.7.0 - 26 keys with more than one binding, none of them new
15:07:01 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137)
15:07:01 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
15:09:31 rc_keys_update: 149 s
15:09:31 key bindings: PASS no unknown ERROR in the log of the update - 13 known
15:09:31 key bindings: PASS every key migration of the pack ran on the update from V1.7.0 - journal of V1.7.0: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-p
15:09:31 key bindings: PASS every other key binding of V1.7.0 is kept - 258 bindings kept
15:09:31 key bindings: PASS the keys the update moves are in place, also in options.txt - 0 bindings
15:09:31 key bindings: PASS the update gives no key a second binding - same keys with more than one binding as a new installation
15:09:31 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570)
15:09:31 server list: PASS the player's own servers stay, in their order - before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friend
15:09:31 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
15:09:34 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/maj/rc173b/server/Dreamcraft 26.3 V1.7.3 Server
15:11:17 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
15:11:17 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
15:11:26 continuity: PASS the server knows every block and item of the test client (but those in continuity_allow.json client_only) - 41010 ids probed, 15 unknown to the server, 15 of them allowed
15:11:26 canary: 18504 blocks, 22491 items in 833 chests (15 ids left out: unknown to the server)
15:12:52 server: PASS server starts again on its world - 0 ERROR lines in the boot log
15:12:52 server: PASS no unknown ERROR in the boot log (2_restart) - 0 known
15:12:54 server: PASS the pack's data pack is active - lt-in: Easy Shulker Boxes)], [spell_engine:trinkets_compat (built-in: Spell Engine)], [tectonic:tectonic (built-in: Tectonic)], [t_and_t:resources/t_and_t_wayst
15:12:56 server commands: PASS essential_commands: the commands players need are there - /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp, /repair
15:12:56 server commands: PASS essential_commands: the commands that are switched off are off - 21 commands
15:12:56 server commands: PASS openpartiesandclaims: the commands players need are there - /opac, /oparties, /oclaims
15:12:56 server commands: PASS invview: the commands players need are there - /view
15:12:56 server commands: PASS vanish: the commands players need are there - /vanish
15:12:56 server commands: PASS deathbackup: the commands players need are there - /deathbackup
15:12:56 server commands: PASS death-log: the commands players need are there - /deathlog
15:12:56 server commands: PASS tiab: the commands players need are there - /tiab
15:12:56 server commands: PASS letmedespawn: the commands players need are there - /letmedespawn
15:13:18 continuity: PASS axolotls saved before More Axolotl Variants keep their colour (old "Variant" number) - wild -> minecraft:wild, gold -> minecraft:gold, cyan -> minecraft:cyan, blue -> minecraft:blue
15:13:18 server: PASS the server loads the whole quest book - 18 chapters, 463 quests (release files: 18 chapters, 463 quests)
15:13:54 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 36 s, 0 known errors
15:14:44 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 50 s, 1 known errors
15:14:50 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
15:14:58 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 8 s, 0 known errors
15:15:28 continuity: PASS the canary of this release is built (for the next release check) - CANARY-BUILT 18504 blocks, 22491 items in 833 chests
15:15:33 canary world of V1.7.3: 5573 KB, 18 quests marked done
15:16:48 server: PASS the world of V1.7.0 loads in V1.7.3 - 0 ERROR lines in the boot log
15:16:48 server: PASS no unknown ERROR in the boot log (3_last_release) - 0 known
15:16:56 continuity: PASS every block of V1.7.0's canary is still there - 18489 blocks (1 more were already air in V1.7.0's own save: not checked)
15:16:56 continuity: PASS every item in V1.7.0's canary chests is still there - 22448 items
15:23:25 rc_crafting_server: 389 s
15:23:25 server crafting: PASS join the server - in the world
15:23:25 server crafting: PASS the server sends the whole quest book - 18 chapters, 463 quests (release files: 18, 463)
15:23:25 server crafting: PASS J opens the quest book on the server - screen net.kasax.questsicons.client.gui.QuestBookScreen
15:23:25 server crafting: PASS quests done in the last release's world are still done - 18 quests, not done any more: []
15:23:25 server crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
15:23:25 server crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
15:23:25 server crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
15:23:25 server crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
15:23:25 server crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
15:23:25 server crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
15:23:25 server crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
15:23:25 server crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
15:23:25 server crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
15:23:25 server crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
15:23:25 server crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
15:23:25 server crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
15:23:25 server crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
15:23:25 server crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
15:23:25 server crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
15:23:25 server crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
15:23:25 server crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
15:23:25 server crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
```
