# Release check V1.8.0

- Client: `Dreamcraft 26.3 V1.8.0.zip`
- Server: `Dreamcraft 26.3 V1.8.0 Server Pack.zip`
- Compared with: V1.7.3
- Result: **FAIL (1 of 92)**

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
| key bindings | no unknown ERROR in the log of the new installation | PASS | 12 known |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-v |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | no key has a second binding that it did not have in V1.7.3 | PASS | 26 keys with more than one binding, none of them new |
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
| server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| server | the pack's data pack is active | PASS | built-in: Spell Engine)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [easyshulkerboxes:ender_chest (built-in: Easy Shulker Boxes)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [decocraft_dynami |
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
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 10 s, 0 known errors |
| server | the world of V1.7.3 loads in V1.8.0 | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (3_last_release) | PASS | 0 known |
| continuity | every block of V1.7.3's canary is still there | **FAIL** | 18503 blocks; gone: promenade:dark_amaranth_wall_sign, promenade:dark_oak_leaf_pile, promenade:fallen_fulvous_maple_leaves, promenade:fallen_mikado_maple_leaves, promenade:fallen_sap_maple_leaves, promenade:fallen_vermilion_maple_leaves, pr |
| continuity | every item in V1.7.3's canary chests is still there | PASS | 22491 items |
| server crafting | join the server | PASS | in the world |
| server crafting | the server sends the whole quest book | PASS | 22 chapters, 597 quests (release files: 22, 597) |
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

- quest book: 134 new quests
- mods added: McJtyLib, RFTools Base, RFTools Power, RFTools Builder, RFTools Control, RFTools Utility, RFTools Dimensions, RFTools Storage, Nameless Trinkets
- mods updated: [EMF] Entity Model Features [Fabric & Forge], [ETF] Entity Texture Features - [Fabric & Forge], Additional Lanterns, Architectury API, BSL Shaders, Carry On, Chunk Loaders, Collective, Death Backup, Double Doors, Durability Tooltip, Fabric API, Friends&Foes (Fabric), Fusion (Connected Textures), Item Collectors, Lost Relics, MNS - Moog's Nether Structures, Mutant Monsters, Ping Wheel, Polymorph+, Shoulder Surfing Reloaded, Starter Kit, Structure Layout Optimizer, SuperMartijn642's Core Lib, Wireless Chargers, Quest Icons, Beach Craft, MezzConfig, Particular ✨ Reforged, BaguetteLib (+4 more)
- server pack mod versions changed: additionallanterns 1.1.2 -> 1.2.0, architectury 22.1.7 -> 22.1.8, baguettelib 2.0.8 -> 2.0.9, carryon 2.12.2 -> 2.12.4, chunkloaders 1.2.9 -> 1.3.0, collective 9.2 -> 9.7, deathbackup 4.0 -> 5.0, doubledoors 7.5 -> 7.6, fabric-api 0.169.4+26.3 -> 0.170.0+26.3, friendsandfoes 5.0.8 -> 5.0.9, fusion 1.3.17.1 -> 1.3.18, itemcollectors 1.1.12 -> 1.1.13, lost_relics 26.3-r2 -> 26.3-r3, mezz_config 0.7.4 -> 0.7.6, mns 3.2.1 -> 3.2.2, mutantmonsters 26.3.3 -> 26.3.4, pingwheel 1.12.2 -> 1.13.1, polymorph_plus 1.6.0+26.3.0 -> 1.6.2+26.3.0, questsicons 1.3.13+26.3 -> 1.3.14+26.3, raft 3.4.14+26.3 -> 3.4.15+26.3, starterkit 9.2 -> 9.3, structure_layout_optimizer 1.1.5+26.3-fabric -> 1.1.7+26.3-fabric, supermartijn642corelib 1.1.28.1 -> 1.1.29, tiab 8.0.0 -> 8.0.1, veinminer 2.3.13+26.3-fabric -> 2.3.24+26.3-fabric, villagesandpillages 2.0.0 -> 2.0.1, wirelesschargers 1.0.10 -> 1.1.0
- client overrides: changed config/bcc-common.json, config/defaultoptions/keybindings.txt, config/questsicons/pack_options.json, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/prologue.snbt, config/questsicons/quests/chapters/qol.snbt, wover-packs/dreamcraft-fixes/README.txt; added config/fabric_loader_dependencies.json, config/minionade_mining_dimension.properties, config/nameless_trinkets/awakened_hourglass_acceleration.json, config/nameless_trinkets/awakened_hourglass_dilation.json, config/nameless_trinkets/awakened_hourglass_time_stop.json, config/nameless_trinkets/shattered_hourglass.json, config/nameless_trinkets/trinket_loot_configs/shattered_hourglass.json, config/questsicons/quests/chapters/rftools.snbt, config/questsicons/quests/chapters/rftools_builder.snbt, config/questsicons/quests/chapters/rftools_dimensions.snbt, config/questsicons/quests/chapters/rftools_utility.snbt, wover-packs/dreamcraft-fixes/data/c/tags/block/relocation_not_supported.json, wover-packs/dreamcraft-fixes/data/dreamcraft/advancement/link_button_module.json, wover-packs/dreamcraft-fixes/data/dreamcraft/function/link_button_module.mcfunction, wover-packs/dreamcraft-fixes/data/dreamcraft/function/link_button_module_set.mcfunction, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_acceleration.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_dilation.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_time_stop.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/recipes/misc/awakened_hourglass_acceleration.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/recipes/misc/awakened_hourglass_dilation.json (+8 more); removed -
- server pack files: changed README.txt, config/bcc-common.json, config/defaultoptions/keybindings.txt, config/questsicons/pack_options.json, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/prologue.snbt, config/questsicons/quests/chapters/qol.snbt, wover-packs/dreamcraft-fixes/README.txt; added config/fabric_loader_dependencies.json, config/minionade_mining_dimension.properties, config/nameless_trinkets/awakened_hourglass_acceleration.json, config/nameless_trinkets/awakened_hourglass_dilation.json, config/nameless_trinkets/awakened_hourglass_time_stop.json, config/nameless_trinkets/shattered_hourglass.json, config/nameless_trinkets/trinket_loot_configs/shattered_hourglass.json, config/questsicons/quests/chapters/rftools.snbt, config/questsicons/quests/chapters/rftools_builder.snbt, config/questsicons/quests/chapters/rftools_dimensions.snbt, config/questsicons/quests/chapters/rftools_utility.snbt, wover-packs/dreamcraft-fixes/data/c/tags/block/relocation_not_supported.json, wover-packs/dreamcraft-fixes/data/dreamcraft/advancement/link_button_module.json, wover-packs/dreamcraft-fixes/data/dreamcraft/function/link_button_module.mcfunction, wover-packs/dreamcraft-fixes/data/dreamcraft/function/link_button_module_set.mcfunction, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_acceleration.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_dilation.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/awakened_hourglass_time_stop.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/recipes/misc/awakened_hourglass_acceleration.json, wover-packs/dreamcraft-fixes/data/nameless_trinkets/advancement/recipes/misc/awakened_hourglass_dilation.json (+8 more); removed -
- key bindings, new installation: 263; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.f = key.jei.focusSearch, key.swapOffhand; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.o = key.friends, key.jei.toggleOverlay; key.keyboard.page.down = key.jei.nextCategory, key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousCategory, key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.mouse.left = key.attack, key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItem, key.jei.maxTransferRecipeBookmark, key.jei.quickMove, key.jei.showRecipe2, key.jei.toggleCheatModeConfigButton, key.jei.toggleHideIngredient, key.jei.transferRecipeBookmark; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.cheatOneItemToInventory, key.jei.clearSearchBar, key.jei.showUses2, key.jei.toggleHideIngredientsWhenNotSearching, key.jei.toggleWildcardHideIngredient, key.use

## Log

```
14:08:03 V1.8.0: last release V1.7.3 (/tmp/claude-0/s/227496826151/scratchpad/arc/research/dreamcraft-releases/V1.7.3)
14:08:03 release files: PASS client and server pack have the same version - client 'V1.8.0', server folder 'Dreamcraft 26.3 V1.8.0 Server'
14:08:03 release files: PASS client and server pack carry the same quest book - 22 chapters, 597 quests
14:08:03 release files: PASS config files in both packs are the same - 100 shared files
14:08:03 release files: PASS no player files in the client pack (an update would overwrite them) - none
14:08:03 release files: PASS no world or player files in the server pack - none
14:08:03 continuity: PASS quest progress of V1.7.3 is kept (no chapter, quest or task id gone) - 463 quests before, 597 now
14:08:03 continuity: PASS claimed rewards of V1.7.3 stay claimed (no reward id gone) - 530 rewards before
14:08:03 continuity: PASS no mod of V1.7.3 is gone (client pack) - 321 mods before, 330 now
14:08:03 continuity: PASS no mod of V1.7.3 is gone (server pack) - 263 mods before, 272 now
14:08:03 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
14:08:03 lock taken
14:08:07 client: 325 jars (330 manifest files), 142 override files, own mods: ['QuestIcons-1.3.14+26.3.jar', 'raft-3.4.15+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
14:08:08 release files: PASS client and server pack have the same version of every shared mod - 264 shared mods
14:08:10 release files: PASS every language loads (no broken lang file of a mod stops a whole language) - the Quest Icons pack fix lang_skip_broken_files skips: ko_kr by chalk-3.2.0+26.3.jar (not JSON (Expecting ',' delimiter: line 7 column 3 (char 180))); vi_vn by 
14:14:54 rc_crafting: 404 s
14:14:54 singleplayer crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
14:14:54 singleplayer crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
14:14:54 singleplayer crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
14:14:54 singleplayer crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
14:14:54 singleplayer crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
14:14:54 singleplayer crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
14:14:54 singleplayer crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
14:14:54 singleplayer crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
14:14:54 singleplayer crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
14:14:54 singleplayer crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
14:14:54 singleplayer crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
14:14:54 singleplayer crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
14:14:54 singleplayer crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
14:14:54 singleplayer crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
14:14:54 singleplayer crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
14:14:54 singleplayer crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
14:14:54 singleplayer crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
14:14:54 singleplayer crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
14:14:54 singleplayer crafting: PASS every log gives something in the 2x2 grid - 179 logs, without a result: [croptopia:cinnamon_log, croptopia:stripped_cinnamon_log, croptopia:cinnamon_wood, croptopia:stripped_cinnamon_wood, betternether:gl
14:14:54 singleplayer crafting: PASS every plank pair gives sticks in the 2x2 grid - 58 planks, other results: []
14:14:54 singleplayer crafting: PASS every crafting recipe is found by the recipe manager - 0 not found: []
14:17:08 rc_keys_new: 133 s
14:17:08 key bindings: PASS no unknown ERROR in the log of the new installation - 12 known
14:17:08 key bindings: PASS every key migration of the pack ran - pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key', 'dreamcraft-vein-miner-key']; journal: ['dreamcraft-spell-keys'
14:17:08 key bindings: PASS the keys the pack moves are in place, also in options.txt - 10 bindings
14:17:08 key bindings: PASS no key has a second binding that it did not have in V1.7.3 - 26 keys with more than one binding, none of them new
14:17:08 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137)
14:17:08 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
14:19:22 rc_keys_update: 133 s
14:19:22 key bindings: PASS no unknown ERROR in the log of the update - 12 known
14:19:22 key bindings: PASS every key migration of the pack ran on the update from V1.7.3 - journal of V1.7.3: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-p
14:19:22 key bindings: PASS every other key binding of V1.7.3 is kept - 258 bindings kept
14:19:22 key bindings: PASS the keys the update moves are in place, also in options.txt - 1 bindings
14:19:22 key bindings: PASS the update gives no key a second binding - same keys with more than one binding as a new installation
14:19:22 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570)
14:19:22 server list: PASS the player's own servers stay, in their order - before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friend
14:19:22 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
14:19:23 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/maj/rc180b/server/Dreamcraft 26.3 V1.8.0 Server
14:20:57 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
14:20:57 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
14:22:25 server: PASS server starts again on its world - 0 ERROR lines in the boot log
14:22:25 server: PASS no unknown ERROR in the boot log (2_restart) - 0 known
14:22:27 server: PASS the pack's data pack is active - built-in: Spell Engine)], [easyshulkerboxes:shulker_boxes (built-in: Easy Shulker Boxes)], [easyshulkerboxes:ender_chest (built-in: Easy Shulker Boxes)], [t_and
14:22:29 server commands: PASS essential_commands: the commands players need are there - /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp, /repair
14:22:29 server commands: PASS essential_commands: the commands that are switched off are off - 21 commands
14:22:29 server commands: PASS openpartiesandclaims: the commands players need are there - /opac, /oparties, /oclaims
14:22:29 server commands: PASS invview: the commands players need are there - /view
14:22:29 server commands: PASS vanish: the commands players need are there - /vanish
14:22:29 server commands: PASS deathbackup: the commands players need are there - /deathbackup
14:22:29 server commands: PASS death-log: the commands players need are there - /deathlog
14:22:29 server commands: PASS tiab: the commands players need are there - /tiab
14:22:29 server commands: PASS letmedespawn: the commands players need are there - /letmedespawn
14:22:51 continuity: PASS axolotls saved before More Axolotl Variants keep their colour (old "Variant" number) - wild -> minecraft:wild, gold -> minecraft:gold, cyan -> minecraft:cyan, blue -> minecraft:blue
14:22:51 server: PASS the server loads the whole quest book - 22 chapters, 597 quests (release files: 22 chapters, 597 quests)
14:23:29 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 38 s, 0 known errors
14:24:21 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 52 s, 1 known errors
14:24:27 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
14:24:37 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 10 s, 0 known errors
14:26:07 server: PASS the world of V1.7.3 loads in V1.8.0 - 0 ERROR lines in the boot log
14:26:07 server: PASS no unknown ERROR in the boot log (3_last_release) - 0 known
14:26:15 continuity: FAIL every block of V1.7.3's canary is still there - 18503 blocks; gone: promenade:dark_amaranth_wall_sign, promenade:dark_oak_leaf_pile, promenade:fallen_fulvous_maple_leaves, promenade:fallen_mikado_maple_leaves
14:26:15 continuity: PASS every item in V1.7.3's canary chests is still there - 22491 items
14:32:56 rc_crafting_server: 401 s
14:32:56 server crafting: PASS join the server - in the world
14:32:56 server crafting: PASS the server sends the whole quest book - 22 chapters, 597 quests (release files: 22, 597)
14:32:56 server crafting: PASS J opens the quest book on the server - screen net.kasax.questsicons.client.gui.QuestBookScreen
14:32:56 server crafting: PASS quests done in the last release's world are still done - 18 quests, not done any more: []
14:32:56 server crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
14:32:56 server crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
14:32:56 server crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
14:32:56 server crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
14:32:56 server crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
14:32:56 server crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
14:32:56 server crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
14:32:56 server crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
14:32:56 server crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
14:32:56 server crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
14:32:56 server crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
14:32:56 server crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
14:32:56 server crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
14:32:56 server crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
14:32:56 server crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
14:32:56 server crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
14:32:56 server crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
14:32:56 server crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
```
