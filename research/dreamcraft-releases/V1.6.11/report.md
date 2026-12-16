# V1.6.11 baseline: two runs on the released zips (16.12.2026)

Run 1 (world, keys, server) had 4 FAILs, all in the release check itself: two in the key phase (fixed in Modpack f87359d) and two from the canary, whose build function named items only the test client has (fixed in Modpack aa8c580). Run 2 (keys, server) with both fixes:

# Release check V1.6.11

- Client: `545167-10356649.zip`
- Server: `545167-10356652.zip`
- Compared with: -
- Result: **PASS**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version of every shared mod | PASS | 208 shared mods |
| key bindings | no unknown ERROR in the log of the new installation | PASS | 16 known |
| key bindings | every key migration of the pack ran | PASS | pack: none; journal: [] |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 0 bindings |
| server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| continuity | the server knows every block and item of the test client (but those in continuity_allow.json client_only) | PASS | 32460 ids probed, 15 unknown to the server, 15 of them allowed |
| server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| server | the pack's data pack is active | PASS | ], [spell_engine:trinkets_compat (built-in: Spell Engine)], [tectonic:tectonic (built-in: Tectonic)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [wov |
| server | the server loads the whole quest book | PASS | 16 chapters, 372 quests (release files: 16 chapters, 372 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 32 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 14 s, 1 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 8 s, 0 known errors |
| continuity | the canary of this release is built (for the next release check) | PASS | CANARY-BUILT 15050 blocks, 17395 items in 645 chests |
| server crafting | join the server | PASS | in the world |
| server crafting | the server sends the whole quest book | PASS | 16 chapters, 372 quests (release files: 16, 372) |
| server crafting | J opens the quest book on the server | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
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

- key bindings, new installation: 246; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.page.down = key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.keyboard.z = gui.xaero_enlarge_map, key.effortlessbuilding.undo.desc, key.travelersbackpack.cycle_tool; key.mouse.left = key.attack, key.jei.cheatOneItem, key.jei.showRecipe2; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.clearSearchBar, key.jei.showUses2, key.use

## Log

```
20:58:14 V1.6.11: last release none (None)
20:58:14 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
20:58:14 lock taken
20:58:15 client: 248 jars (253 manifest files), 74 override files, own mods: ['QuestIcons-1.3.7+26.3.jar', 'raft-3.4.13+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
20:58:16 release files: PASS client and server pack have the same version of every shared mod - 208 shared mods
20:58:16 registries: regdump.json of an earlier run in OUT
20:59:53 rc_keys_new: 96 s
20:59:53 key bindings: PASS no unknown ERROR in the log of the new installation - 16 known
20:59:53 key bindings: PASS every key migration of the pack ran - pack: none; journal: []
20:59:53 key bindings: PASS the keys the pack moves are in place, also in options.txt - 0 bindings
20:59:55 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/p1/rc1611b/server/Dreamcraft 26.3 V1.6.11 Server
21:01:06 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
21:01:06 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
21:01:11 continuity: PASS the server knows every block and item of the test client (but those in continuity_allow.json client_only) - 32460 ids probed, 15 unknown to the server, 15 of them allowed
21:01:11 canary: 15050 blocks, 17395 items in 645 chests (15 ids left out: unknown to the server)
21:02:01 server: PASS server starts again on its world - 0 ERROR lines in the boot log
21:02:01 server: PASS no unknown ERROR in the boot log (2_restart) - 0 known
21:02:03 server: PASS the pack's data pack is active - ], [spell_engine:trinkets_compat (built-in: Spell Engine)], [tectonic:tectonic (built-in: Tectonic)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Bo
21:02:03 server: PASS the server loads the whole quest book - 16 chapters, 372 quests (release files: 16 chapters, 372 quests)
21:02:35 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 32 s, 0 known errors
21:02:49 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 14 s, 1 known errors
21:02:55 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
21:03:03 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 8 s, 0 known errors
21:03:27 continuity: PASS the canary of this release is built (for the next release check) - CANARY-BUILT 15050 blocks, 17395 items in 645 chests
21:09:15 rc_crafting_server: 345 s
21:09:15 server crafting: PASS join the server - in the world
21:09:15 server crafting: PASS the server sends the whole quest book - 16 chapters, 372 quests (release files: 16, 372)
21:09:15 server crafting: PASS J opens the quest book on the server - screen net.kasax.questsicons.client.gui.QuestBookScreen
21:09:15 server crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
21:09:15 server crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
21:09:15 server crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
21:09:15 server crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
21:09:15 server crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
21:09:15 server crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
21:09:15 server crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
21:09:15 server crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
21:09:15 server crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
21:09:15 server crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
21:09:15 server crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
21:09:15 server crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
21:09:15 server crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
21:09:15 server crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
21:09:15 server crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
21:09:15 server crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
21:09:15 server crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
21:09:15 server crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
21:09:18 canary world of V1.6.11: 5119 KB, 16 quests marked done
```

---

## Run 1

# Release check V1.6.11

- Client: `545167-10356649.zip`
- Server: `545167-10356652.zip`
- Compared with: -
- Result: **FAIL (4 of 52)**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version of every shared mod | PASS | 208 shared mods |
| new world (singleplayer) | a new world is created | PASS | in 65 s |
| new world (singleplayer) | the new world is drawn | PASS | after 107 s |
| new world (singleplayer) | worldgen of minecraft:overworld has the terralith biomes | PASS | NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, terralith=90} |
| new world (singleplayer) | worldgen of minecraft:the_end has the betterend biomes | PASS | WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | worldgen of minecraft:the_nether has the betternether biomes | PASS | WoverChunkGenerator, biomes by mod: {betternether=23, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | the Endless Sea dimension exists | PASS | dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, raft:raftdim] |
| new world (singleplayer) | J opens the quest book | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| new world (singleplayer) | the quest book has every chapter and quest of the release | PASS | 16 chapters, 372 quests (release files: 16, 372) |
| new world (singleplayer) | quest progress reaches the player | PASS | quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true |
| new world (singleplayer) | new chunks generate and draw in minecraft:overworld | PASS | at 2400 -1800: 49/49 chunks generated, drawn true, 8 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_nether | PASS | at 600 600: 49/49 chunks generated, drawn true, 10 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_end | PASS | at 1400 900: 49/49 chunks generated, drawn true, 6 s |
| new world (singleplayer) | new chunks generate and draw in raft:raftdim | PASS | at 300 300: 49/49 chunks generated, drawn true, 12 s |
| new world (singleplayer) | no unknown ERROR in the singleplayer log | PASS | 20 known |
| quest book | every item, mob, place and advancement the quest book names exists in the game | PASS | 606 ids |
| key bindings | no unknown ERROR in the log of the new installation | PASS | 15 known |
| key bindings | every key migration of the pack ran | **FAIL** | pack: none; journal: []; options.txt existed before the start (not a new installation) |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 0 bindings |
|  | scene ran and reported | **FAIL** | no CHECK lines in the log |
| server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| server | server starts again on its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | **FAIL** | 0 known, unknown: [20:42:41] [main/ERROR]: Failed to load function dc_canary:build |
| server | the pack's data pack is active | PASS | ], [tectonic:tectonic (built-in: Tectonic)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [spell_engine:trinkets_compat (built-in: Spell Engine)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [wov |
| server | the server loads the whole quest book | PASS | 16 chapters, 372 quests (release files: 16 chapters, 372 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 32 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 14 s, 1 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 8 s, 0 known errors |
| continuity | the canary of this release is built (for the next release check) | **FAIL** | Unknown function dc_canary:build |
| server crafting | join the server | PASS | in the world |
| server crafting | the server sends the whole quest book | PASS | 16 chapters, 372 quests (release files: 16, 372) |
| server crafting | J opens the quest book on the server | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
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

- key bindings, new installation: 246; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.page.down = key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.keyboard.z = gui.xaero_enlarge_map, key.effortlessbuilding.undo.desc, key.travelersbackpack.cycle_tool; key.mouse.left = key.attack, key.jei.cheatOneItem, key.jei.showRecipe2; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.clearSearchBar, key.jei.showUses2, key.use

## Log

```
20:21:58 V1.6.11: last release none (None)
20:21:58 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
20:34:22 lock taken
20:34:23 client: 248 jars (253 manifest files), 74 override files, own mods: ['QuestIcons-1.3.7+26.3.jar', 'raft-3.4.13+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
20:34:24 release files: PASS client and server pack have the same version of every shared mod - 208 shared mods
20:39:11 rc_world: 287 s
20:39:11 new world (singleplayer): PASS a new world is created - in 65 s
20:39:11 new world (singleplayer): PASS the new world is drawn - after 107 s
20:39:11 new world (singleplayer): PASS worldgen of minecraft:overworld has the terralith biomes - NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, terralith=90}
20:39:11 new world (singleplayer): PASS worldgen of minecraft:the_end has the betterend biomes - WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1}
20:39:11 new world (singleplayer): PASS worldgen of minecraft:the_nether has the betternether biomes - WoverChunkGenerator, biomes by mod: {betternether=23, minecraft=5, mythicupgrades=1}
20:39:11 new world (singleplayer): PASS the Endless Sea dimension exists - dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, raft:raftdim]
20:39:11 new world (singleplayer): PASS J opens the quest book - screen net.kasax.questsicons.client.gui.QuestBookScreen
20:39:11 new world (singleplayer): PASS the quest book has every chapter and quest of the release - 16 chapters, 372 quests (release files: 16, 372)
20:39:11 new world (singleplayer): PASS quest progress reaches the player - quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true
20:39:11 new world (singleplayer): PASS new chunks generate and draw in minecraft:overworld - at 2400 -1800: 49/49 chunks generated, drawn true, 8 s
20:39:11 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_nether - at 600 600: 49/49 chunks generated, drawn true, 10 s
20:39:11 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_end - at 1400 900: 49/49 chunks generated, drawn true, 6 s
20:39:11 new world (singleplayer): PASS new chunks generate and draw in raft:raftdim - at 300 300: 49/49 chunks generated, drawn true, 12 s
20:39:11 new world (singleplayer): PASS no unknown ERROR in the singleplayer log - 20 known
20:39:11 quest book: PASS every item, mob, place and advancement the quest book names exists in the game - 606 ids
20:40:48 rc_keys_new: 96 s
20:40:48 key bindings: PASS no unknown ERROR in the log of the new installation - 15 known
20:40:48 key bindings: FAIL every key migration of the pack ran - pack: none; journal: []; options.txt existed before the start (not a new installation)
20:40:48 key bindings: PASS the keys the pack moves are in place, also in options.txt - 0 bindings
20:40:48 : FAIL scene ran and reported - no CHECK lines in the log
20:40:49 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/p1/rc1611b/server/Dreamcraft 26.3 V1.6.11 Server
20:41:55 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
20:41:55 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
20:41:58 canary: 15050 blocks, 17410 items in 645 chests
20:42:46 server: PASS server starts again on its world - 1 ERROR lines in the boot log
20:42:46 server: FAIL no unknown ERROR in the boot log (2_restart) - 0 known, unknown: [20:42:41] [main/ERROR]: Failed to load function dc_canary:build
20:42:48 server: PASS the pack's data pack is active - ], [tectonic:tectonic (built-in: Tectonic)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [spell_engine:trinkets_compat (built-in: Spell Eng
20:42:48 server: PASS the server loads the whole quest book - 16 chapters, 372 quests (release files: 16 chapters, 372 quests)
20:43:20 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 32 s, 0 known errors
20:43:34 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 14 s, 1 known errors
20:43:40 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
20:43:48 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 8 s, 0 known errors
20:44:12 continuity: FAIL the canary of this release is built (for the next release check) - Unknown function dc_canary:build
20:49:46 rc_crafting_server: 331 s
20:49:46 server crafting: PASS join the server - in the world
20:49:46 server crafting: PASS the server sends the whole quest book - 16 chapters, 372 quests (release files: 16, 372)
20:49:46 server crafting: PASS J opens the quest book on the server - screen net.kasax.questsicons.client.gui.QuestBookScreen
20:49:46 server crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
20:49:46 server crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
20:49:46 server crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
20:49:46 server crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
20:49:46 server crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
20:49:46 server crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
20:49:46 server crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
20:49:46 server crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
20:49:46 server crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
20:49:46 server crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
20:49:46 server crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
20:49:46 server crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
20:49:46 server crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
20:49:46 server crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
20:49:46 server crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
20:49:46 server crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
20:49:46 server crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
20:49:46 server crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
20:49:48 canary world of V1.6.11: 3663 KB, 16 quests marked done
```
