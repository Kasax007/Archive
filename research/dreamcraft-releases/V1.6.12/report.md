# Release check V1.6.12

- Client: `Dreamcraft 26.3 V1.6.12.zip`
- Server: `Dreamcraft 26.3 V1.6.12 Server Pack.zip`
- Compared with: V1.6.11
- Result: **PASS**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version | PASS | client 'V1.6.12', server folder 'Dreamcraft 26.3 V1.6.12 Server' |
| release files | client and server pack carry the same quest book | PASS | 16 chapters, 372 quests |
| release files | config files in both packs are the same | PASS | 40 shared files |
| release files | no player files in the client pack (an update would overwrite them) | PASS | none |
| release files | no world or player files in the server pack | PASS | none |
| continuity | quest progress of V1.6.11 is kept (no chapter, quest or task id gone) | PASS | 372 quests before, 372 now |
| continuity | claimed rewards of V1.6.11 stay claimed (no reward id gone) | PASS | 434 rewards before |
| continuity | no mod of V1.6.11 is gone (client pack) | PASS | 253 mods before, 255 now |
| continuity | no mod of V1.6.11 is gone (server pack) | PASS | 211 mods before, 215 now |
| release files | client and server pack have the same version of every shared mod | PASS | 210 shared mods |
| key bindings | no unknown ERROR in the log of the new installation | PASS | 11 known |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key'] |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | no key has a second binding that it did not have in V1.6.11 | PASS | 26 keys with more than one binding, none of them new (continuity_allow.json allows 63 new pairs: key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItemToInventory, key.jei.focusSearch (+10 more)) |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137) |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| key bindings | no unknown ERROR in the log of the update | PASS | 10 known |
| key bindings | every key migration of the pack ran on the update from V1.6.11 | PASS | journal of V1.6.11: none; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key'] |
| key bindings | every other key binding of V1.6.11 is kept | PASS | 246 bindings kept |
| key bindings | the keys the update moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | the update gives no key a second binding | PASS | same keys with more than one binding as a new installation |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570) |
| server list | the player's own servers stay, in their order | PASS | before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')] |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| continuity | the server knows every block and item of the test client (but those in continuity_allow.json client_only) | PASS | 33455 ids probed, 15 unknown to the server, 15 of them allowed |
| server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| server | the pack's data pack is active | PASS | shulker_boxes (built-in: Easy Shulker Boxes)], [easyshulkerboxes:ender_chest (built-in: Easy Shulker Boxes)], [spell_engine:trinkets_compat (built-in: Spell Engine)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [wov |
| server commands | essential_commands: the commands players need are there | PASS | /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime |
| server commands | essential_commands: the commands that are switched off are off | PASS | 23 commands |
| server commands | openpartiesandclaims: the commands players need are there | PASS | /opac, /oparties, /oclaims |
| server | the server loads the whole quest book | PASS | 16 chapters, 372 quests (release files: 16 chapters, 372 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 30 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 14 s, 1 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 8 s, 0 known errors |
| continuity | the canary of this release is built (for the next release check) | PASS | CANARY-BUILT 15582 blocks, 17858 items in 662 chests |
| server | the world of V1.6.11 loads in V1.6.12 | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (3_last_release) | PASS | 0 known |
| continuity | every block of V1.6.11's canary is still there | PASS | 14795 blocks (255 more were already air in V1.6.11's own save: not checked) |
| continuity | every item in V1.6.11's canary chests is still there | PASS | 17395 items |
| server crafting | join the server | PASS | in the world |
| server crafting | the server sends the whole quest book | PASS | 16 chapters, 372 quests (release files: 16, 372) |
| server crafting | J opens the quest book on the server | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| server crafting | quests done in the last release's world are still done | PASS | 16 quests, not done any more: [] |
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

- mods added: Open Parties and Claims, MezzConfig
- mods updated: [EMF] Entity Model Features [Fabric & Forge], [ETF] Entity Texture Features - [Fabric & Forge], Accelerated Decay, Additional Enchanted Miner, Architectury API, Athena, BadOptimizations, Balm, BCLib, Beautify: Refabricated, BetterEnd, BetterNether, Bobby, BSL Shaders, Carry On, Chat Heads, Chunky (Fabric), Cloth Config API (Fabric/Forge/NeoForge), Collective, Complementary Shaders - Reimagined, Crafting Tweaks, CreativeCore, Cupboard, Death Backup, Drippy Loading Screen, Dungeons and Taverns, Dynamic FPS, Easy Magic, Easy Shulker Boxes, Ecologics (+76 more)
- server pack mod versions changed: accelerateddecay 26.3.0.1 -> 26.3.0.2, architectury 22.0.5 -> 22.1.7, athena 4.7.4 -> 4.8.0, balm 26.3.0.3 -> 26.3.0.4, bclib 26.302.1 -> 26.302.2, beautify 3.6.0 -> 3.7.5, betterend 26.302.1 -> 26.302.2, betternether 26.302.1 -> 26.302.2, carryon 2.12.0 -> 2.12.2, chunky 1.5.3 -> 1.5.116, cloth-config 26.3.158 -> 26.3.172, collective 8.73 -> 9.1, connectiblechains 2.4.4+26.3 -> 2.7.0+26.3, craftingtweaks 26.3.0.1 -> 26.3.0.2, creativecore 2.14.24 -> 2.14.25, cupboard 26.3-4.2 -> 26.3-4.4.1, deathbackup 3.7 -> 4.0, easymagic 26.3.0 -> 26.3.1, easyshulkerboxes 26.3.3 -> 26.3.4, ecologics 2.7.2 -> 2.7.5, enchantinginfuser 26.3.0 -> 26.3.1, entityculling 1.11.3 -> 1.12.3, fabric-api 0.165.0+26.3 -> 0.169.4+26.3, fabric-language-kotlin 1.14.2+kotlin.2.4.21 -> 1.14.4+kotlin.2.5.0, fancymenu 3.9.14 -> 3.11.2, farmersdelight 26.3-3.6.30+refabricated -> 26.3-3.6.31+refabricated, farmingforblockheads 26.3.0.1 -> 26.3.0.2, friendsandfoes 5.0.4 -> 5.0.8, fusion 1.3.16 -> 1.3.17, healingcampfire 7.1 -> 7.2 (+50 more)
- client overrides: changed config/bhmenu/bhmenu.properties, config/questsicons/pack_options.json; added config/EssentialCommands.properties, config/servercore/config.yml; removed -
- server pack files: changed README.txt, config/bhmenu/bhmenu.properties, config/questsicons/pack_options.json; added config/EssentialCommands.properties, config/servercore/config.yml; removed -
- key bindings, new installation: 252; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.f = key.jei.focusSearch, key.swapOffhand; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.o = key.friends, key.jei.toggleOverlay; key.keyboard.page.down = key.jei.nextCategory, key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousCategory, key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.mouse.left = key.attack, key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItem, key.jei.maxTransferRecipeBookmark, key.jei.quickMove, key.jei.showRecipe2, key.jei.toggleCheatModeConfigButton, key.jei.toggleHideIngredient, key.jei.transferRecipeBookmark; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.cheatOneItemToInventory, key.jei.clearSearchBar, key.jei.showUses2, key.jei.toggleHideIngredientsWhenNotSearching, key.jei.toggleWildcardHideIngredient, key.use

## Log

```
21:51:33 V1.6.12: last release V1.6.11 (/tmp/claude-0/s/227496826151/scratchpad/arc/research/dreamcraft-releases/V1.6.11)
21:51:33 release files: PASS client and server pack have the same version - client 'V1.6.12', server folder 'Dreamcraft 26.3 V1.6.12 Server'
21:51:33 release files: PASS client and server pack carry the same quest book - 16 chapters, 372 quests
21:51:33 release files: PASS config files in both packs are the same - 40 shared files
21:51:33 release files: PASS no player files in the client pack (an update would overwrite them) - none
21:51:33 release files: PASS no world or player files in the server pack - none
21:51:33 continuity: PASS quest progress of V1.6.11 is kept (no chapter, quest or task id gone) - 372 quests before, 372 now
21:51:33 continuity: PASS claimed rewards of V1.6.11 stay claimed (no reward id gone) - 434 rewards before
21:51:33 continuity: PASS no mod of V1.6.11 is gone (client pack) - 253 mods before, 255 now
21:51:33 continuity: PASS no mod of V1.6.11 is gone (server pack) - 211 mods before, 215 now
21:51:33 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
21:51:33 lock taken
21:51:38 client: 250 jars (255 manifest files), 76 override files, own mods: ['QuestIcons-1.3.8+26.3.jar', 'raft-3.4.13+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
21:51:39 release files: PASS client and server pack have the same version of every shared mod - 210 shared mods
21:51:39 registries: regdump.json of an earlier run in OUT
21:53:08 rc_keys_new: 89 s
21:53:08 key bindings: PASS no unknown ERROR in the log of the new installation - 11 known
21:53:08 key bindings: PASS every key migration of the pack ran - pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key'
21:53:08 key bindings: PASS the keys the pack moves are in place, also in options.txt - 10 bindings
21:53:08 key bindings: PASS no key has a second binding that it did not have in V1.6.11 - 26 keys with more than one binding, none of them new (continuity_allow.json allows 63 new pairs: key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.
21:53:08 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137)
21:53:08 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
21:54:40 rc_keys_update: 91 s
21:54:40 key bindings: PASS no unknown ERROR in the log of the update - 10 known
21:54:40 key bindings: PASS every key migration of the pack ran on the update from V1.6.11 - journal of V1.6.11: none; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']
21:54:40 key bindings: PASS every other key binding of V1.6.11 is kept - 246 bindings kept
21:54:40 key bindings: PASS the keys the update moves are in place, also in options.txt - 10 bindings
21:54:40 key bindings: PASS the update gives no key a second binding - same keys with more than one binding as a new installation
21:54:40 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570)
21:54:40 server list: PASS the player's own servers stay, in their order - before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friend
21:54:40 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
21:54:41 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/p1/rc1612b/server/Dreamcraft 26.3 V1.6.12 Server
21:55:46 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
21:55:46 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
21:55:53 continuity: PASS the server knows every block and item of the test client (but those in continuity_allow.json client_only) - 33455 ids probed, 15 unknown to the server, 15 of them allowed
21:55:53 canary: 15582 blocks, 17858 items in 662 chests (15 ids left out: unknown to the server)
21:56:41 server: PASS server starts again on its world - 0 ERROR lines in the boot log
21:56:41 server: PASS no unknown ERROR in the boot log (2_restart) - 0 known
21:56:43 server: PASS the pack's data pack is active - shulker_boxes (built-in: Easy Shulker Boxes)], [easyshulkerboxes:ender_chest (built-in: Easy Shulker Boxes)], [spell_engine:trinkets_compat (built-in: Spell Eng
21:56:45 server commands: PASS essential_commands: the commands players need are there - /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime
21:56:45 server commands: PASS essential_commands: the commands that are switched off are off - 23 commands
21:56:45 server commands: PASS openpartiesandclaims: the commands players need are there - /opac, /oparties, /oclaims
21:56:45 server: PASS the server loads the whole quest book - 16 chapters, 372 quests (release files: 16 chapters, 372 quests)
21:57:15 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 30 s, 0 known errors
21:57:29 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 14 s, 1 known errors
21:57:35 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
21:57:43 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 8 s, 0 known errors
21:58:07 continuity: PASS the canary of this release is built (for the next release check) - CANARY-BUILT 15582 blocks, 17858 items in 662 chests
21:58:11 canary world of V1.6.12: 4692 KB, 16 quests marked done
21:59:10 server: PASS the world of V1.6.11 loads in V1.6.12 - 0 ERROR lines in the boot log
21:59:10 server: PASS no unknown ERROR in the boot log (3_last_release) - 0 known
21:59:18 continuity: PASS every block of V1.6.11's canary is still there - 14795 blocks (255 more were already air in V1.6.11's own save: not checked)
21:59:18 continuity: PASS every item in V1.6.11's canary chests is still there - 17395 items
22:04:30 rc_crafting_server: 311 s
22:04:30 server crafting: PASS join the server - in the world
22:04:30 server crafting: PASS the server sends the whole quest book - 16 chapters, 372 quests (release files: 16, 372)
22:04:30 server crafting: PASS J opens the quest book on the server - screen net.kasax.questsicons.client.gui.QuestBookScreen
22:04:30 server crafting: PASS quests done in the last release's world are still done - 16 quests, not done any more: []
22:04:30 server crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
22:04:30 server crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
22:04:30 server crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
22:04:30 server crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
22:04:30 server crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
22:04:30 server crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
22:04:30 server crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
22:04:30 server crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
22:04:30 server crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
22:04:30 server crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
22:04:30 server crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
22:04:30 server crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
22:04:30 server crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
22:04:30 server crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
22:04:30 server crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
22:04:30 server crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
22:04:30 server crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
22:04:30 server crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
```


## Before: the full check of the first V1.6.12 zips (RUN2, 16.12. 21:09-21:42 UTC)

The released zips (checked above, RUN3: release files, key bindings, server) differ from the zips of RUN2 only in
`config/questsicons/pack_options.json` (the migration that moves the Rechiseled chisel key from N to comma). The other
parts of RUN2 (new world, quest book, registries, crafting, cooking, loot crates, chunk generation in the client) hold
for the released zips as well. A look at the title screen and a world with shaders passed by eye (vis check).

RUN2: 111 of 115 passed. The 4 failures were fixed before the upload:

| Failure in RUN2 | Cause | Fix |
| --- | --- | --- |
| no key has a second binding that it did not have in V1.6.11 | JEI 31.25 binds 14 actions to a key plus a modifier (only the base key was compared); Rechiseled 1.3 put its new chisel key on N, where voice chat and Tech Reborn's night vision are | 160c681: `continuity_allow.json` "keys" allows the JEI bindings by name; the pack moves the chisel key to comma |
| essential_commands: no answer for back, afk, gametime | `help <command>` prints nothing for a command without arguments | 966d73a: the commands are read from one `help` list |
| commands that are switched off are off: /extinguish | WorldEdit's own op-only `/extinguish`, not Essential Commands' | 966d73a: removed from the list |
| every block of V1.6.11's canary is still there: 255 gone | they were already air in V1.6.11's own save (plants, sand and the like fell or broke while the canary was built) | afdadd3: blocks that are air in the last release's save are not checked |

### Release check V1.6.12, first zips (RUN2)

- Client: `Dreamcraft 26.3 V1.6.12.zip`
- Server: `Dreamcraft 26.3 V1.6.12 Server Pack.zip`
- Compared with: V1.6.11
- Result: **FAIL (4 of 115)**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version | PASS | client 'V1.6.12', server folder 'Dreamcraft 26.3 V1.6.12 Server' |
| release files | client and server pack carry the same quest book | PASS | 16 chapters, 372 quests |
| release files | config files in both packs are the same | PASS | 40 shared files |
| release files | no player files in the client pack (an update would overwrite them) | PASS | none |
| release files | no world or player files in the server pack | PASS | none |
| continuity | quest progress of V1.6.11 is kept (no chapter, quest or task id gone) | PASS | 372 quests before, 372 now |
| continuity | claimed rewards of V1.6.11 stay claimed (no reward id gone) | PASS | 434 rewards before |
| continuity | no mod of V1.6.11 is gone (client pack) | PASS | 253 mods before, 255 now |
| continuity | no mod of V1.6.11 is gone (server pack) | PASS | 211 mods before, 215 now |
| release files | client and server pack have the same version of every shared mod | PASS | 210 shared mods |
| new world (singleplayer) | a new world is created | PASS | in 48 s |
| new world (singleplayer) | the new world is drawn | PASS | after 74 s |
| new world (singleplayer) | worldgen of minecraft:overworld has the terralith biomes | PASS | NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, terralith=90} |
| new world (singleplayer) | worldgen of minecraft:the_end has the betterend biomes | PASS | WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | worldgen of minecraft:the_nether has the betternether biomes | PASS | WoverChunkGenerator, biomes by mod: {betternether=23, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | the Endless Sea dimension exists | PASS | dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, raft:raftdim] |
| new world (singleplayer) | J opens the quest book | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| new world (singleplayer) | the quest book has every chapter and quest of the release | PASS | 16 chapters, 372 quests (release files: 16, 372) |
| new world (singleplayer) | quest progress reaches the player | PASS | quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true |
| new world (singleplayer) | new chunks generate and draw in minecraft:overworld | PASS | at 2400 -1800: 49/49 chunks generated, drawn true, 8 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_nether | PASS | at 600 600: 49/49 chunks generated, drawn true, 12 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_end | PASS | at 1400 900: 49/49 chunks generated, drawn true, 6 s |
| new world (singleplayer) | new chunks generate and draw in raft:raftdim | PASS | at 300 300: 49/49 chunks generated, drawn true, 14 s |
| new world (singleplayer) | no unknown ERROR in the singleplayer log | PASS | 14 known |
| quest book | every item, mob, place and advancement the quest book names exists in the game | PASS | 606 ids |
| registries | no item of V1.6.11 is gone | PASS | 17411 before, 17874 now |
| registries | no block of V1.6.11 is gone | PASS | 15054 before, 15586 now |
| registries | no entity of V1.6.11 is gone | PASS | 414 before, 415 now |
| registries | no block entity type of V1.6.11 is gone | PASS | 304 before, 309 now |
| registries | no enchantment of V1.6.11 is gone | PASS | 83 before, 83 now |
| registries | no mob effect of V1.6.11 is gone | PASS | 154 before, 154 now |
| registries | no potion of V1.6.11 is gone | PASS | 102 before, 102 now |
| registries | no villager profession of V1.6.11 is gone | PASS | 32 before, 32 now |
| registries | no biome of V1.6.11 is gone | PASS | 229 before, 229 now |
| registries | no structure of V1.6.11 is gone | PASS | 881 before, 891 now |
| registries | no dimension of V1.6.11 is gone | PASS | 4 before, 4 now |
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
| singleplayer crafting | every log gives something in the 2x2 grid | PASS | 159 logs, without a result: [betternether:gloomwood_transition_log, betternether:gloomwood_transition_stripped_log] (by design: {betternether:gloomwood_transition_log=crafted together with a gloomwood log, betternether:gloomwood_transition_ |
| singleplayer crafting | every plank pair gives sticks in the 2x2 grid | PASS | 54 planks, other results: [] |
| singleplayer crafting | every crafting recipe is found by the recipe manager | PASS | 0 not found: [] |
| cooking table | Cooking for Blockheads cooking table | PASS | recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true |
| loot crates | crates: empty inventory, one crate | PASS | 0 of 12 openings gave nothing |
| loot crates | crates: other cases | PASS | 0 of 8 openings gave nothing |
| key bindings | no unknown ERROR in the log of the new installation | PASS | 10 known |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key'] |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 9 bindings |
| key bindings | no key has a second binding that it did not have in V1.6.11 | **FAIL** | key.keyboard.f: key.jei.focusSearch + key.swapOffhand, key.keyboard.n: key.disable_voice_chat + rechiseled.keys.open_chisel, key.keyboard.n: key.techreborn.suitNightVision + rechiseled.keys.open_chisel, key.keyboard.o: key.friends + key.jei |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137) |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| key bindings | no unknown ERROR in the log of the update | PASS | 10 known |
| key bindings | every key migration of the pack ran on the update from V1.6.11 | PASS | journal of V1.6.11: none; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key'] |
| key bindings | every other key binding of V1.6.11 is kept | PASS | 246 bindings kept |
| key bindings | the keys the update moves are in place, also in options.txt | PASS | 9 bindings |
| key bindings | the update gives no key a second binding | PASS | same keys with more than one binding as a new installation |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570) |
| server list | the player's own servers stay, in their order | PASS | before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')] |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| continuity | the server knows every block and item of the test client (but those in continuity_allow.json client_only) | PASS | 33455 ids probed, 15 unknown to the server, 15 of them allowed |
| server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| server | the pack's data pack is active | PASS | ], [spell_engine:trinkets_compat (built-in: Spell Engine)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [tectonic:tectonic (built-in: Tectonic)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [wov |
| server commands | essential_commands: the commands players need are there | **FAIL** | /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime; no answer for: back, afk, gametime |
| server commands | essential_commands: the commands that are switched off are off | **FAIL** | 24 commands; still there: /extinguish |
| server commands | openpartiesandclaims: the commands players need are there | PASS | /opac, /oparties, /oclaims |
| server | the server loads the whole quest book | PASS | 16 chapters, 372 quests (release files: 16 chapters, 372 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 30 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 14 s, 1 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 8 s, 0 known errors |
| continuity | the canary of this release is built (for the next release check) | PASS | CANARY-BUILT 15582 blocks, 17858 items in 662 chests |
| server | the world of V1.6.11 loads in V1.6.12 | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (3_last_release) | PASS | 0 known |
| continuity | every block of V1.6.11's canary is still there | **FAIL** | 15050 blocks; gone: additionaladditions:amber_blossom, additionaladditions:amber_blossom_crop, additionaladditions:bulbus, additionaladditions:bulbus_crop, additionaladditions:copper_patina, additionaladditions:cottonshiver, additionaladdit |
| continuity | every item in V1.6.11's canary chests is still there | PASS | 17395 items |
| server crafting | join the server | PASS | in the world |
| server crafting | the server sends the whole quest book | PASS | 16 chapters, 372 quests (release files: 16, 372) |
| server crafting | J opens the quest book on the server | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| server crafting | quests done in the last release's world are still done | PASS | 16 quests, not done any more: [] |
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

- mods added: Open Parties and Claims, MezzConfig
- mods updated: [EMF] Entity Model Features [Fabric & Forge], [ETF] Entity Texture Features - [Fabric & Forge], Accelerated Decay, Additional Enchanted Miner, Architectury API, Athena, BadOptimizations, Balm, BCLib, Beautify: Refabricated, BetterEnd, BetterNether, Bobby, BSL Shaders, Carry On, Chat Heads, Chunky (Fabric), Cloth Config API (Fabric/Forge/NeoForge), Collective, Complementary Shaders - Reimagined, Crafting Tweaks, CreativeCore, Cupboard, Death Backup, Drippy Loading Screen, Dungeons and Taverns, Dynamic FPS, Easy Magic, Easy Shulker Boxes, Ecologics (+76 more)
- server pack mod versions changed: accelerateddecay 26.3.0.1 -> 26.3.0.2, architectury 22.0.5 -> 22.1.7, athena 4.7.4 -> 4.8.0, balm 26.3.0.3 -> 26.3.0.4, bclib 26.302.1 -> 26.302.2, beautify 3.6.0 -> 3.7.5, betterend 26.302.1 -> 26.302.2, betternether 26.302.1 -> 26.302.2, carryon 2.12.0 -> 2.12.2, chunky 1.5.3 -> 1.5.116, cloth-config 26.3.158 -> 26.3.172, collective 8.73 -> 9.1, connectiblechains 2.4.4+26.3 -> 2.7.0+26.3, craftingtweaks 26.3.0.1 -> 26.3.0.2, creativecore 2.14.24 -> 2.14.25, cupboard 26.3-4.2 -> 26.3-4.4.1, deathbackup 3.7 -> 4.0, easymagic 26.3.0 -> 26.3.1, easyshulkerboxes 26.3.3 -> 26.3.4, ecologics 2.7.2 -> 2.7.5, enchantinginfuser 26.3.0 -> 26.3.1, entityculling 1.11.3 -> 1.12.3, fabric-api 0.165.0+26.3 -> 0.169.4+26.3, fabric-language-kotlin 1.14.2+kotlin.2.4.21 -> 1.14.4+kotlin.2.5.0, fancymenu 3.9.14 -> 3.11.2, farmersdelight 26.3-3.6.30+refabricated -> 26.3-3.6.31+refabricated, farmingforblockheads 26.3.0.1 -> 26.3.0.2, friendsandfoes 5.0.4 -> 5.0.8, fusion 1.3.16 -> 1.3.17, healingcampfire 7.1 -> 7.2 (+50 more)
- client overrides: changed config/bhmenu/bhmenu.properties, config/questsicons/pack_options.json; added config/EssentialCommands.properties, config/servercore/config.yml; removed -
- server pack files: changed README.txt, config/bhmenu/bhmenu.properties, config/questsicons/pack_options.json; added config/EssentialCommands.properties, config/servercore/config.yml; removed -
- item: 463 new (beautify:multi_flower_pot, beautify:poplar_blinds, beautify:poplar_picture_frame, beautify:poplar_trellis, quarryplus:solid_fuel_quarry, rechiseled:exposed_copper_block_bars, rechiseled:exposed_copper_block_bars_connecting, rechiseled:exposed_copper_block_bars_slab (+455 more))
- block: 532 new (beautify:multi_flower_pot, beautify:poplar_blinds, beautify:poplar_picture_frame, beautify:poplar_trellis, betterend:potted_aeridium, betterend:potted_amber_grass, betterend:potted_amber_root_seed, betterend:potted_blooming_cooksonia (+524 more))
- entity: 1 new (wover:ball)
- block_entity_type: 5 new (beautify:multi_flower_pot, quarryplus:solid_fuel_quarry, wover:challenge_controller, wover:disco_controller, wover:disco_lamp)
- structure: 10 new (mes:bloody_mary, mes:royalty_mega_ship, mes:royalty_mega_ship_3, mes:royalty_mega_ship_crashed, mns:crimson_library, mns:crimson_manor, mns:giant_ribcage, mns:hanging_spire (+2 more))
- key bindings, new installation: 252; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.f = key.jei.focusSearch, key.swapOffhand; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision, rechiseled.keys.open_chisel; key.keyboard.o = key.friends, key.jei.toggleOverlay; key.keyboard.page.down = key.jei.nextCategory, key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousCategory, key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.mouse.left = key.attack, key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItem, key.jei.maxTransferRecipeBookmark, key.jei.quickMove, key.jei.showRecipe2, key.jei.toggleCheatModeConfigButton, key.jei.toggleHideIngredient, key.jei.transferRecipeBookmark; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.cheatOneItemToInventory, key.jei.clearSearchBar, key.jei.showUses2, key.jei.toggleHideIngredientsWhenNotSearching, key.jei.toggleWildcardHideIngredient, key.use

## Log

```
21:09:21 V1.6.12: last release V1.6.11 (/tmp/claude-0/s/227496826151/scratchpad/arc/research/dreamcraft-releases/V1.6.11)
21:09:21 release files: PASS client and server pack have the same version - client 'V1.6.12', server folder 'Dreamcraft 26.3 V1.6.12 Server'
21:09:21 release files: PASS client and server pack carry the same quest book - 16 chapters, 372 quests
21:09:21 release files: PASS config files in both packs are the same - 40 shared files
21:09:21 release files: PASS no player files in the client pack (an update would overwrite them) - none
21:09:21 release files: PASS no world or player files in the server pack - none
21:09:21 continuity: PASS quest progress of V1.6.11 is kept (no chapter, quest or task id gone) - 372 quests before, 372 now
21:09:21 continuity: PASS claimed rewards of V1.6.11 stay claimed (no reward id gone) - 434 rewards before
21:09:21 continuity: PASS no mod of V1.6.11 is gone (client pack) - 253 mods before, 255 now
21:09:21 continuity: PASS no mod of V1.6.11 is gone (server pack) - 211 mods before, 215 now
21:09:21 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
21:09:21 lock taken
21:09:22 client: 250 jars (255 manifest files), 76 override files, own mods: ['QuestIcons-1.3.8+26.3.jar', 'raft-3.4.13+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
21:09:23 release files: PASS client and server pack have the same version of every shared mod - 210 shared mods
21:13:19 rc_world: 236 s
21:13:20 new world (singleplayer): PASS a new world is created - in 48 s
21:13:20 new world (singleplayer): PASS the new world is drawn - after 74 s
21:13:20 new world (singleplayer): PASS worldgen of minecraft:overworld has the terralith biomes - NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, terralith=90}
21:13:20 new world (singleplayer): PASS worldgen of minecraft:the_end has the betterend biomes - WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1}
21:13:20 new world (singleplayer): PASS worldgen of minecraft:the_nether has the betternether biomes - WoverChunkGenerator, biomes by mod: {betternether=23, minecraft=5, mythicupgrades=1}
21:13:20 new world (singleplayer): PASS the Endless Sea dimension exists - dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, raft:raftdim]
21:13:20 new world (singleplayer): PASS J opens the quest book - screen net.kasax.questsicons.client.gui.QuestBookScreen
21:13:20 new world (singleplayer): PASS the quest book has every chapter and quest of the release - 16 chapters, 372 quests (release files: 16, 372)
21:13:20 new world (singleplayer): PASS quest progress reaches the player - quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true
21:13:20 new world (singleplayer): PASS new chunks generate and draw in minecraft:overworld - at 2400 -1800: 49/49 chunks generated, drawn true, 8 s
21:13:20 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_nether - at 600 600: 49/49 chunks generated, drawn true, 12 s
21:13:20 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_end - at 1400 900: 49/49 chunks generated, drawn true, 6 s
21:13:20 new world (singleplayer): PASS new chunks generate and draw in raft:raftdim - at 300 300: 49/49 chunks generated, drawn true, 14 s
21:13:20 new world (singleplayer): PASS no unknown ERROR in the singleplayer log - 14 known
21:13:20 quest book: PASS every item, mob, place and advancement the quest book names exists in the game - 606 ids
21:13:20 registries: PASS no item of V1.6.11 is gone - 17411 before, 17874 now
21:13:20 registries: PASS no block of V1.6.11 is gone - 15054 before, 15586 now
21:13:20 registries: PASS no entity of V1.6.11 is gone - 414 before, 415 now
21:13:20 registries: PASS no block entity type of V1.6.11 is gone - 304 before, 309 now
21:13:20 registries: PASS no enchantment of V1.6.11 is gone - 83 before, 83 now
21:13:20 registries: PASS no mob effect of V1.6.11 is gone - 154 before, 154 now
21:13:20 registries: PASS no potion of V1.6.11 is gone - 102 before, 102 now
21:13:20 registries: PASS no villager profession of V1.6.11 is gone - 32 before, 32 now
21:13:20 registries: PASS no biome of V1.6.11 is gone - 229 before, 229 now
21:13:20 registries: PASS no structure of V1.6.11 is gone - 881 before, 891 now
21:13:20 registries: PASS no dimension of V1.6.11 is gone - 4 before, 4 now
21:19:10 rc_crafting: 350 s
21:19:10 singleplayer crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
21:19:10 singleplayer crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
21:19:10 singleplayer crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
21:19:10 singleplayer crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
21:19:10 singleplayer crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
21:19:10 singleplayer crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
21:19:10 singleplayer crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
21:19:10 singleplayer crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
21:19:10 singleplayer crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
21:19:10 singleplayer crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
21:19:10 singleplayer crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
21:19:10 singleplayer crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
21:19:10 singleplayer crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
21:19:10 singleplayer crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
21:19:10 singleplayer crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
21:19:10 singleplayer crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
21:19:10 singleplayer crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
21:19:10 singleplayer crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
21:19:10 singleplayer crafting: PASS every log gives something in the 2x2 grid - 159 logs, without a result: [betternether:gloomwood_transition_log, betternether:gloomwood_transition_stripped_log] (by design: {betternether:gloomwood_transiti
21:19:10 singleplayer crafting: PASS every plank pair gives sticks in the 2x2 grid - 54 planks, other results: []
21:19:10 singleplayer crafting: PASS every crafting recipe is found by the recipe manager - 0 not found: []
21:22:50 rc_cooking: 219 s
21:22:50 cooking table: PASS Cooking for Blockheads cooking table - recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true
21:26:20 rc_crates: 210 s
21:26:20 loot crates: PASS crates: empty inventory, one crate - 0 of 12 openings gave nothing
21:26:20 loot crates: PASS crates: other cases - 0 of 8 openings gave nothing
21:27:52 rc_keys_new: 91 s
21:27:52 key bindings: PASS no unknown ERROR in the log of the new installation - 10 known
21:27:52 key bindings: PASS every key migration of the pack ran - pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key']
21:27:52 key bindings: PASS the keys the pack moves are in place, also in options.txt - 9 bindings
21:27:52 key bindings: FAIL no key has a second binding that it did not have in V1.6.11 - key.keyboard.f: key.jei.focusSearch + key.swapOffhand, key.keyboard.n: key.disable_voice_chat + rechiseled.keys.open_chisel, key.keyboard.n: key.techreborn.suit
21:27:52 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137)
21:27:52 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
21:29:23 rc_keys_update: 90 s
21:29:23 key bindings: PASS no unknown ERROR in the log of the update - 10 known
21:29:23 key bindings: PASS every key migration of the pack ran on the update from V1.6.11 - journal of V1.6.11: none; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key']
21:29:23 key bindings: PASS every other key binding of V1.6.11 is kept - 246 bindings kept
21:29:23 key bindings: PASS the keys the update moves are in place, also in options.txt - 9 bindings
21:29:23 key bindings: PASS the update gives no key a second binding - same keys with more than one binding as a new installation
21:29:23 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570)
21:29:23 server list: PASS the player's own servers stay, in their order - before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friend
21:29:23 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
21:29:24 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/p1/rc1612/server/Dreamcraft 26.3 V1.6.12 Server
21:30:31 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
21:30:31 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
21:30:37 continuity: PASS the server knows every block and item of the test client (but those in continuity_allow.json client_only) - 33455 ids probed, 15 unknown to the server, 15 of them allowed
21:30:37 canary: 15582 blocks, 17858 items in 662 chests (15 ids left out: unknown to the server)
21:31:25 server: PASS server starts again on its world - 0 ERROR lines in the boot log
21:31:25 server: PASS no unknown ERROR in the boot log (2_restart) - 0 known
21:31:27 server: PASS the pack's data pack is active - ], [spell_engine:trinkets_compat (built-in: Spell Engine)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [tectonic:tectonic (built-in: Tecto
21:33:57 server commands: FAIL essential_commands: the commands players need are there - /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime; no answer for: back, afk, gametime
21:33:57 server commands: FAIL essential_commands: the commands that are switched off are off - 24 commands; still there: /extinguish
21:34:03 server commands: PASS openpartiesandclaims: the commands players need are there - /opac, /oparties, /oclaims
21:34:03 server: PASS the server loads the whole quest book - 16 chapters, 372 quests (release files: 16 chapters, 372 quests)
21:34:33 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 30 s, 0 known errors
21:34:47 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 14 s, 1 known errors
21:34:53 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
21:35:01 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 8 s, 0 known errors
21:35:25 continuity: PASS the canary of this release is built (for the next release check) - CANARY-BUILT 15582 blocks, 17858 items in 662 chests
21:35:29 canary world of V1.6.12: 4695 KB, 16 quests marked done
21:36:23 server: PASS the world of V1.6.11 loads in V1.6.12 - 0 ERROR lines in the boot log
21:36:23 server: PASS no unknown ERROR in the boot log (3_last_release) - 0 known
21:36:29 continuity: FAIL every block of V1.6.11's canary is still there - 15050 blocks; gone: additionaladditions:amber_blossom, additionaladditions:amber_blossom_crop, additionaladditions:bulbus, additionaladditions:bulbus_crop, addi
21:36:29 continuity: PASS every item in V1.6.11's canary chests is still there - 17395 items
21:42:18 rc_crafting_server: 348 s
21:42:18 server crafting: PASS join the server - in the world
21:42:18 server crafting: PASS the server sends the whole quest book - 16 chapters, 372 quests (release files: 16, 372)
21:42:18 server crafting: PASS J opens the quest book on the server - screen net.kasax.questsicons.client.gui.QuestBookScreen
21:42:18 server crafting: PASS quests done in the last release's world are still done - 16 quests, not done any more: []
21:42:18 server crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
21:42:18 server crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
21:42:18 server crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
21:42:18 server crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
21:42:18 server crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
21:42:18 server crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
21:42:18 server crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
21:42:18 server crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
21:42:18 server crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
21:42:18 server crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
21:42:18 server crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
21:42:18 server crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
21:42:18 server crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
21:42:18 server crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
21:42:18 server crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
21:42:18 server crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
21:42:18 server crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
21:42:18 server crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
```
