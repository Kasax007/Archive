# Release check V1.7.0

- Client: `Dreamcraft 26.3 V1.7.0.zip`
- Server: `Dreamcraft 26.3 V1.7.0 Server Pack.zip`
- Compared with: V1.6.12
- Result: **FAIL (1 of 45)**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version | PASS | client 'V1.7.0', server folder 'Dreamcraft 26.3 V1.7.0 Server' |
| release files | client and server pack carry the same quest book | PASS | 17 chapters, 438 quests |
| release files | config files in both packs are the same | PASS | 109 shared files |
| release files | no player files in the client pack (an update would overwrite them) | PASS | none |
| release files | no world or player files in the server pack | PASS | none |
| continuity | quest progress of V1.6.12 is kept (no chapter, quest or task id gone) | PASS | 372 quests before, 438 now |
| continuity | claimed rewards of V1.6.12 stay claimed (no reward id gone) | PASS | 434 rewards before |
| continuity | no mod of V1.6.12 is gone (client pack) | PASS | 255 mods before, 319 now |
| continuity | no mod of V1.6.12 is gone (server pack) | PASS | 215 mods before, 274 now |
| release files | client and server pack have the same version of every shared mod | PASS | 266 shared mods |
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
| key bindings | no unknown ERROR in the log of the new installation | PASS | 11 known |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key'] |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | no key has a second binding that it did not have in V1.6.12 | **FAIL** | key.keyboard.left.alt: key.adventurez.dragonflydown + key.effortlessbuilding.open_radial_menu, key.keyboard.left.alt: key.adventurez.dragonflydown + key.shouldersurfing.free_look, key.keyboard.left.alt: key.adventurez.dragonflydown + keybin |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137) |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |
| key bindings | no unknown ERROR in the log of the update | PASS | 11 known |
| key bindings | every key migration of the pack ran on the update from V1.6.12 | PASS | journal of V1.6.12: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key'] |
| key bindings | every other key binding of V1.6.12 is kept | PASS | 252 bindings kept |
| key bindings | the keys the update moves are in place, also in options.txt | PASS | 0 bindings |
| key bindings | the update gives no key a second binding | PASS | same keys with more than one binding as a new installation |
| server list | the pack's servers are in the multiplayer list once, where the pack wants them | PASS | list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570) |
| server list | the player's own servers stay, in their order | PASS | before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')] |
| server list | the journal names every default server (a deleted one is not added again) | PASS | journal: ['dreamcraft-community-server'] |

## Changes since the last release

- quest book: 66 new quests
- mods added: Totem Slot, Better Compatibility Checker, OpenBlocks Elevator, Chunk Sending, Let Me Despawn, Almanac Lib, Dungeon Config, ChoiceTheorem's Overhauled Village, Particular ✨ Reforged, BaguetteLib, Connected Glass, XP Tome, Formations Nether, Formations Overworld, Villages&Pillages, Crafting on a stick, Snow Under Trees, Macaw's Holidays, Biome Music, Immersive Melodies, End Remastered [NeoForge/Fabric], Chisel Reborn [Forge/Fabric/NeoForge], Cryonic Config, Time in a Bottle, Bartering Station, Dark Paintings, Croptopia, Incendium, Krypton, Chimes (+34 more)
- mods updated: Collective, Farmer's Delight Refabricated, Fusion (Connected Textures), SuperMartijn642's Core Lib, Trash Cans
- server pack mod versions changed: collective 9.1 -> 9.2, farmersdelight 26.3-3.6.31+refabricated -> 26.3-3.6.32+refabricated, fusion 1.3.17 -> 1.3.17.1, supermartijn642corelib 1.1.28 -> 1.1.28.1, trashcans 1.1.2+a -> 1.1.3
- client overrides: changed config/EssentialCommands.properties, config/fancymenu/customizablemenus.txt, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/end.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/kitchen.snbt, config/questsicons/quests/chapters/nether.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/qol.snbt; added config/EndRemastered-Fabric/Eyes/black_eye.json, config/EndRemastered-Fabric/Eyes/cold_eye.json, config/EndRemastered-Fabric/Eyes/corrupted_eye.json, config/EndRemastered-Fabric/Eyes/cryptic_eye.json, config/EndRemastered-Fabric/Eyes/cursed_eye.json, config/EndRemastered-Fabric/Eyes/evil_eye.json, config/EndRemastered-Fabric/Eyes/exotic_eye.json, config/EndRemastered-Fabric/Eyes/guardian_eye.json, config/EndRemastered-Fabric/Eyes/lost_eye.json, config/EndRemastered-Fabric/Eyes/magical_eye.json, config/EndRemastered-Fabric/Eyes/nether_eye.json, config/EndRemastered-Fabric/Eyes/old_eye.json, config/EndRemastered-Fabric/Eyes/rogue_eye.json, config/EndRemastered-Fabric/Eyes/undead_eye.json, config/EndRemastered-Fabric/Eyes/witch_eye.json, config/EndRemastered-Fabric/Eyes/wither_eye.json, config/EndRemastered-Fabric/endrem.json, config/bcc-common.json, config/defaultoptions/keybindings.txt, config/dungeonconfig/dungeonconfig.json5 (+13 more); removed -
- server pack files: changed README.txt, config/EssentialCommands.properties, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/end.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/kitchen.snbt, config/questsicons/quests/chapters/nether.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/qol.snbt; added config/EndRemastered-Fabric/Eyes/black_eye.json, config/EndRemastered-Fabric/Eyes/cold_eye.json, config/EndRemastered-Fabric/Eyes/corrupted_eye.json, config/EndRemastered-Fabric/Eyes/cryptic_eye.json, config/EndRemastered-Fabric/Eyes/cursed_eye.json, config/EndRemastered-Fabric/Eyes/evil_eye.json, config/EndRemastered-Fabric/Eyes/exotic_eye.json, config/EndRemastered-Fabric/Eyes/guardian_eye.json, config/EndRemastered-Fabric/Eyes/lost_eye.json, config/EndRemastered-Fabric/Eyes/magical_eye.json, config/EndRemastered-Fabric/Eyes/nether_eye.json, config/EndRemastered-Fabric/Eyes/old_eye.json, config/EndRemastered-Fabric/Eyes/rogue_eye.json, config/EndRemastered-Fabric/Eyes/undead_eye.json, config/EndRemastered-Fabric/Eyes/witch_eye.json, config/EndRemastered-Fabric/Eyes/wither_eye.json, config/EndRemastered-Fabric/endrem.json, config/bcc-common.json, config/defaultoptions/keybindings.txt, config/drippyloadingscreen/options.txt (+49 more); removed -
- key bindings, new installation: 258; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.f = key.jei.focusSearch, key.swapOffhand; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.adventurez.dragonflydown, key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.o = key.friends, key.jei.toggleOverlay; key.keyboard.page.down = key.jei.nextCategory, key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousCategory, key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = crafting_on_a_stick.key.open_curios, key.constructionwand.menu_key, key.energizedpower.teleporter.use, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.mouse.left = key.attack, key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItem, key.jei.maxTransferRecipeBookmark, key.jei.quickMove, key.jei.showRecipe2, key.jei.toggleCheatModeConfigButton, key.jei.toggleHideIngredient, key.jei.transferRecipeBookmark; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.cheatOneItemToInventory, key.jei.clearSearchBar, key.jei.showUses2, key.jei.toggleHideIngredientsWhenNotSearching, key.jei.toggleWildcardHideIngredient, key.use

## Log

```
23:27:50 V1.7.0: last release V1.6.12 (/home/user/Archive/research/dreamcraft-releases/V1.6.12)
23:27:50 release files: PASS client and server pack have the same version - client 'V1.7.0', server folder 'Dreamcraft 26.3 V1.7.0 Server'
23:27:50 release files: PASS client and server pack carry the same quest book - 17 chapters, 438 quests
23:27:50 release files: PASS config files in both packs are the same - 109 shared files
23:27:50 release files: PASS no player files in the client pack (an update would overwrite them) - none
23:27:50 release files: PASS no world or player files in the server pack - none
23:27:50 continuity: PASS quest progress of V1.6.12 is kept (no chapter, quest or task id gone) - 372 quests before, 438 now
23:27:50 continuity: PASS claimed rewards of V1.6.12 stay claimed (no reward id gone) - 434 rewards before
23:27:50 continuity: PASS no mod of V1.6.12 is gone (client pack) - 255 mods before, 319 now
23:27:50 continuity: PASS no mod of V1.6.12 is gone (server pack) - 215 mods before, 274 now
23:27:50 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
23:33:32 lock taken
23:33:34 client: 314 jars (319 manifest files), 109 override files, own mods: ['QuestIcons-1.3.8+26.3.jar', 'raft-3.4.13+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
23:33:35 release files: PASS client and server pack have the same version of every shared mod - 266 shared mods
23:39:21 rc_crafting: 345 s
23:39:21 singleplayer crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
23:39:21 singleplayer crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
23:39:21 singleplayer crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
23:39:21 singleplayer crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
23:39:21 singleplayer crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
23:39:21 singleplayer crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
23:39:21 singleplayer crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
23:39:21 singleplayer crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
23:39:21 singleplayer crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
23:39:21 singleplayer crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
23:39:21 singleplayer crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
23:39:21 singleplayer crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
23:39:21 singleplayer crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
23:39:21 singleplayer crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
23:39:21 singleplayer crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
23:39:21 singleplayer crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
23:39:21 singleplayer crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
23:39:21 singleplayer crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
23:39:21 singleplayer crafting: PASS every log gives something in the 2x2 grid - 179 logs, without a result: [croptopia:cinnamon_log, croptopia:stripped_cinnamon_log, croptopia:cinnamon_wood, croptopia:stripped_cinnamon_wood, betternether:gl
23:39:21 singleplayer crafting: PASS every plank pair gives sticks in the 2x2 grid - 58 planks, other results: []
23:39:21 singleplayer crafting: PASS every crafting recipe is found by the recipe manager - 0 not found: []
23:41:15 rc_keys_new: 114 s
23:41:15 key bindings: PASS no unknown ERROR in the log of the new installation - 11 known
23:41:15 key bindings: PASS every key migration of the pack ran - pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key'
23:41:15 key bindings: PASS the keys the pack moves are in place, also in options.txt - 10 bindings
23:41:15 key bindings: FAIL no key has a second binding that it did not have in V1.6.12 - key.keyboard.left.alt: key.adventurez.dragonflydown + key.effortlessbuilding.open_radial_menu, key.keyboard.left.alt: key.adventurez.dragonflydown + key.shoulde
23:41:15 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137)
23:41:15 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
23:43:04 rc_keys_update: 108 s
23:43:04 key bindings: PASS no unknown ERROR in the log of the update - 11 known
23:43:04 key bindings: PASS every key migration of the pack ran on the update from V1.6.12 - journal of V1.6.12: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-
23:43:04 key bindings: PASS every other key binding of V1.6.12 is kept - 252 bindings kept
23:43:04 key bindings: PASS the keys the update moves are in place, also in options.txt - 0 bindings
23:43:04 key bindings: PASS the update gives no key a second binding - same keys with more than one binding as a new installation
23:43:04 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570)
23:43:04 server list: PASS the player's own servers stay, in their order - before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friend
23:43:04 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
```
