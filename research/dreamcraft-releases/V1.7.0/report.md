# Release check V1.7.0

- Client: `Dreamcraft 26.3 V1.7.0.zip`
- Server: `Dreamcraft 26.3 V1.7.0 Server Pack.zip`
- Compared with: V1.6.12
- Result: **PASS**

| Group | Check | Result | Details |
| --- | --- | --- | --- |
| release files | client and server pack have the same version | PASS | client 'V1.7.0', server folder 'Dreamcraft 26.3 V1.7.0 Server' |
| release files | client and server pack carry the same quest book | PASS | 18 chapters, 461 quests |
| release files | config files in both packs are the same | PASS | 69 shared files |
| release files | no player files in the client pack (an update would overwrite them) | PASS | none |
| release files | no world or player files in the server pack | PASS | none |
| continuity | quest progress of V1.6.12 is kept (no chapter, quest or task id gone) | PASS | 372 quests before, 461 now |
| continuity | claimed rewards of V1.6.12 stay claimed (no reward id gone) | PASS | 434 rewards before |
| continuity | no mod of V1.6.12 is gone (client pack) | PASS | 255 mods before, 319 now |
| continuity | no mod of V1.6.12 is gone (server pack) | PASS | 215 mods before, 261 now |
| release files | client and server pack have the same version of every shared mod | PASS | 253 shared mods |
| new world (singleplayer) | a new world is created | PASS | in 85 s |
| new world (singleplayer) | the new world is drawn | PASS | after 98 s |
| new world (singleplayer) | worldgen of minecraft:overworld has the terralith biomes | PASS | NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90} |
| new world (singleplayer) | worldgen of minecraft:the_end has the betterend biomes | PASS | WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1} |
| new world (singleplayer) | worldgen of minecraft:the_nether has the betternether biomes | PASS | WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1} |
| new world (singleplayer) | the Endless Sea dimension exists | PASS | dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim] |
| new world (singleplayer) | J opens the quest book | PASS | screen net.kasax.questsicons.client.gui.QuestBookScreen |
| new world (singleplayer) | the quest book has every chapter and quest of the release | PASS | 18 chapters, 461 quests (release files: 18, 461) |
| new world (singleplayer) | quest progress reaches the player | PASS | quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true |
| new world (singleplayer) | new chunks generate and draw in minecraft:overworld | PASS | at 2400 -1800: 49/49 chunks generated, drawn true, 11 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_nether | PASS | at 600 600: 49/49 chunks generated, drawn true, 19 s |
| new world (singleplayer) | new chunks generate and draw in minecraft:the_end | PASS | at 1400 900: 49/49 chunks generated, drawn true, 7 s |
| new world (singleplayer) | new chunks generate and draw in raft:raftdim | PASS | at 300 300: 49/49 chunks generated, drawn true, 9 s |
| new world (singleplayer) | no unknown ERROR in the singleplayer log | PASS | 27 known |
| quest book | every item, mob, place and advancement the quest book names exists in the game | PASS | 714 ids |
| registries | no item of V1.6.12 is gone | PASS | 17874 before, 22464 now |
| registries | no block of V1.6.12 is gone | PASS | 15586 before, 19712 now |
| registries | no entity of V1.6.12 is gone | PASS | 415 before, 472 now |
| registries | no block entity type of V1.6.12 is gone | PASS | 309 before, 476 now |
| registries | no enchantment of V1.6.12 is gone | PASS | 83 before, 84 now |
| registries | no mob effect of V1.6.12 is gone | PASS | 154 before, 157 now |
| registries | no potion of V1.6.12 is gone | PASS | 102 before, 102 now |
| registries | no villager profession of V1.6.12 is gone | PASS | 32 before, 35 now |
| registries | no biome of V1.6.12 is gone | PASS | 229 before, 242 now |
| registries | no structure of V1.6.12 is gone | PASS | 891 before, 1090 now |
| registries | no dimension of V1.6.12 is gone | PASS | 4 before, 5 now |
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
| loot crates | crates: empty inventory, one crate | PASS | 0 of 12 openings gave nothing |
| loot crates | crates: other cases | PASS | 0 of 8 openings gave nothing |
| key bindings | no unknown ERROR in the log of the new installation | PASS | 11 known |
| key bindings | every key migration of the pack ran | PASS | pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key'] |
| key bindings | the keys the pack moves are in place, also in options.txt | PASS | 10 bindings |
| key bindings | no key has a second binding that it did not have in V1.6.12 | PASS | 26 keys with more than one binding, none of them new |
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
| server | server pack starts and creates its world | PASS | 1 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (1_new_world) | PASS | 1 known |
| continuity | the server knows every block and item of the test client (but those in continuity_allow.json client_only) | PASS | 42171 ids probed, 15 unknown to the server, 15 of them allowed |
| server | server starts again on its world | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (2_restart) | PASS | 0 known |
| server | the pack's data pack is active | PASS | oxes)], [spell_engine:trinkets_compat (built-in: Spell Engine)], [easyshulkerboxes:ender_chest (built-in: Easy Shulker Boxes)], [t_and_t:resources/t_and_t_waystones_patch (via §d§nCristel Lib§r)], [decocraft_dynamic_assets (built-in)], [wov |
| server commands | essential_commands: the commands players need are there | PASS | /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp |
| server commands | essential_commands: the commands that are switched off are off | PASS | 22 commands |
| server commands | openpartiesandclaims: the commands players need are there | PASS | /opac, /oparties, /oclaims |
| server commands | invview: the commands players need are there | PASS | /view |
| server commands | vanish: the commands players need are there | PASS | /vanish |
| server commands | deathbackup: the commands players need are there | PASS | /deathbackup |
| server commands | death-log: the commands players need are there | PASS | /deathlog |
| server commands | tiab: the commands players need are there | PASS | /tiab |
| server commands | letmedespawn: the commands players need are there | PASS | /letmedespawn |
| server | the server loads the whole quest book | PASS | 18 chapters, 461 quests (release files: 18 chapters, 461 quests) |
| chunk generation (server) | Chunky generates new land in minecraft:overworld | PASS | 625 chunks in 40 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_nether | PASS | 441 chunks in 54 s, 1 known errors |
| chunk generation (server) | Chunky generates new land in minecraft:the_end | PASS | 441 chunks in 6 s, 0 known errors |
| chunk generation (server) | Chunky generates new land in raft:raftdim | PASS | 441 chunks in 8 s, 0 known errors |
| continuity | the canary of this release is built (for the next release check) | PASS | CANARY-BUILT 19708 blocks, 22448 items in 832 chests |
| server | the world of V1.6.12 loads in V1.7.0 | PASS | 0 ERROR lines in the boot log |
| server | no unknown ERROR in the boot log (3_last_release) | PASS | 0 known |
| continuity | every block of V1.6.12's canary is still there | PASS | 15576 blocks (6 more were already air in V1.6.12's own save: not checked) |
| continuity | every item in V1.6.12's canary chests is still there | PASS | 17858 items |
| server crafting | join the server | PASS | in the world |
| server crafting | the server sends the whole quest book | PASS | 18 chapters, 461 quests (release files: 18, 461) |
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

- quest book: 89 new quests
- mods added: Totem Slot, Better Compatibility Checker, OpenBlocks Elevator, Chunk Sending, Let Me Despawn, Almanac Lib, Dungeon Config, ChoiceTheorem's Overhauled Village, Particular ✨ Reforged, BaguetteLib, Connected Glass, XP Tome, Formations Nether, Formations Overworld, Villages&Pillages, Crafting on a stick, Snow Under Trees, Macaw's Holidays, Biome Music, Immersive Melodies, End Remastered [NeoForge/Fabric], Chisel Reborn [Forge/Fabric/NeoForge], Cryonic Config, Time in a Bottle, Bartering Station, Dark Paintings, Croptopia, Incendium, Krypton, Chimes (+34 more)
- mods updated: Collective, Farmer's Delight Refabricated, Fusion (Connected Textures), SuperMartijn642's Core Lib, Trash Cans
- server pack mod versions changed: collective 9.1 -> 9.2, farmersdelight 26.3-3.6.31+refabricated -> 26.3-3.6.32+refabricated, fusion 1.3.17 -> 1.3.17.1, supermartijn642corelib 1.1.28 -> 1.1.28.1, trashcans 1.1.2+a -> 1.1.3
- client overrides: changed config/EssentialCommands.properties, config/fancymenu/customizablemenus.txt, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/end.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/kitchen.snbt, config/questsicons/quests/chapters/nether.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/qol.snbt; added config/EndRemastered-Fabric/Eyes/black_eye.json, config/EndRemastered-Fabric/Eyes/cold_eye.json, config/EndRemastered-Fabric/Eyes/corrupted_eye.json, config/EndRemastered-Fabric/Eyes/cryptic_eye.json, config/EndRemastered-Fabric/Eyes/cursed_eye.json, config/EndRemastered-Fabric/Eyes/evil_eye.json, config/EndRemastered-Fabric/Eyes/exotic_eye.json, config/EndRemastered-Fabric/Eyes/guardian_eye.json, config/EndRemastered-Fabric/Eyes/lost_eye.json, config/EndRemastered-Fabric/Eyes/magical_eye.json, config/EndRemastered-Fabric/Eyes/nether_eye.json, config/EndRemastered-Fabric/Eyes/old_eye.json, config/EndRemastered-Fabric/Eyes/rogue_eye.json, config/EndRemastered-Fabric/Eyes/undead_eye.json, config/EndRemastered-Fabric/Eyes/witch_eye.json, config/EndRemastered-Fabric/Eyes/wither_eye.json, config/EndRemastered-Fabric/endrem.json, config/bcc-common.json, config/defaultoptions/keybindings.txt, config/dungeonconfig/dungeonconfig.json5 (+15 more); removed -
- server pack files: changed README.txt, config/EssentialCommands.properties, config/questsicons/quests/chapters/atlas.snbt, config/questsicons/quests/chapters/builder.snbt, config/questsicons/quests/chapters/creatures.snbt, config/questsicons/quests/chapters/deep.snbt, config/questsicons/quests/chapters/end.snbt, config/questsicons/quests/chapters/industry.snbt, config/questsicons/quests/chapters/island.snbt, config/questsicons/quests/chapters/kitchen.snbt, config/questsicons/quests/chapters/nether.snbt, config/questsicons/quests/chapters/pets.snbt, config/questsicons/quests/chapters/qol.snbt; added config/EndRemastered-Fabric/Eyes/black_eye.json, config/EndRemastered-Fabric/Eyes/cold_eye.json, config/EndRemastered-Fabric/Eyes/corrupted_eye.json, config/EndRemastered-Fabric/Eyes/cryptic_eye.json, config/EndRemastered-Fabric/Eyes/cursed_eye.json, config/EndRemastered-Fabric/Eyes/evil_eye.json, config/EndRemastered-Fabric/Eyes/exotic_eye.json, config/EndRemastered-Fabric/Eyes/guardian_eye.json, config/EndRemastered-Fabric/Eyes/lost_eye.json, config/EndRemastered-Fabric/Eyes/magical_eye.json, config/EndRemastered-Fabric/Eyes/nether_eye.json, config/EndRemastered-Fabric/Eyes/old_eye.json, config/EndRemastered-Fabric/Eyes/rogue_eye.json, config/EndRemastered-Fabric/Eyes/undead_eye.json, config/EndRemastered-Fabric/Eyes/witch_eye.json, config/EndRemastered-Fabric/Eyes/wither_eye.json, config/EndRemastered-Fabric/endrem.json, config/bcc-common.json, config/defaultoptions/keybindings.txt, config/drippyloadingscreen/options.txt (+9 more); removed -
- item: 4590 new (additional_lights:al_lamp_acacia_planks, additional_lights:al_lamp_birch_planks, additional_lights:al_lamp_blackstone, additional_lights:al_lamp_cobblestone, additional_lights:al_lamp_crimson_planks, additional_lights:al_lamp_dark_oak_planks, additional_lights:al_lamp_diamond_block, additional_lights:al_lamp_end_stone (+4582 more))
- block: 4126 new (additional_lights:al_lamp_acacia_planks, additional_lights:al_lamp_birch_planks, additional_lights:al_lamp_blackstone, additional_lights:al_lamp_cobblestone, additional_lights:al_lamp_crimson_planks, additional_lights:al_lamp_dark_oak_planks, additional_lights:al_lamp_diamond_block, additional_lights:al_lamp_end_stone (+4118 more))
- entity: 57 new (adventurez:amethyst_golem, adventurez:amethyst_shard, adventurez:blackstone_golem, adventurez:blaze_guardian, adventurez:blaze_guardian_shield, adventurez:brown_fungus, adventurez:crystal_beetle, adventurez:deer (+49 more))
- block_entity_type: 167 new (adventurez:chiseled_polished_blackstone_holder_entity, adventurez:dragon_egg_entity, adventurez:piglin_flag_entity, adventurez:shadow_chest_entity, barteringstation:bartering_station, chimes:bamboo_wind_chime_block_entity, chimes:copper_wind_chime_block_entity, chimes:crystal_wind_chime_block_entity (+159 more))
- enchantment: 1 new (incendium:poison_protection)
- mob_effect: 3 new (adventurez:blackstoned_heart, adventurez:fame, adventurez:withering)
- villager_profession: 3 new (chefsdelight:chef, chefsdelight:cook, energizedpower:electrician)
- biome: 13 new (incendium:ash_barrens, incendium:infernal_dunes, incendium:inverted_forest, incendium:quartz_flats, incendium:toxic_heap, incendium:volcanic_deltas, incendium:weeping_valley, incendium:withered_forest (+5 more))
- structure: 199 new (ctov:large/village_beach, ctov:large/village_christmas, ctov:large/village_dark_forest, ctov:large/village_desert, ctov:large/village_desert_oasis, ctov:large/village_jungle, ctov:large/village_jungle_tree, ctov:large/village_mesa (+191 more))
- dimension: 1 new (minionade_mining_dimension:mining_world)
- key bindings, new installation: 258; keys with more than one binding (not F3): key.keyboard.a = key.jei.bookmark, key.left; key.keyboard.b = gui.xaero_new_waypoint, key.toms_storage.open_terminal, key.travelersbackpack.inventory; key.keyboard.c = key.saveToolbarActivator, key.trade_cycling.cycle_trades, zoomify.key.zoom; key.keyboard.down = key.jei.nextSearch, key.shouldersurfing.adjust_camera_out; key.keyboard.f = key.jei.focusSearch, key.swapOffhand; key.keyboard.g = key.quickActions, key.walkers; key.keyboard.j = key.questsicons.open_book, key.wover.story_journal; key.keyboard.k = iris.keybind.toggleShaders, key.craftingtweaks.compress_all, key.craftingtweaks.compress_one, key.craftingtweaks.compress_stack; key.keyboard.keypad.add = gui.xaero_instant_waypoint, key.effortlessbuilding.open_modifiers_screen; key.keyboard.left.alt = key.effortlessbuilding.open_radial_menu, key.shouldersurfing.free_look, keybindings.spell_engine.bypass_spell_hotbar; key.keyboard.left.control = key.constructionwand.opt_key, key.sprint; key.keyboard.left.shift = key.carry.desc, key.jade.show_details, key.jei.pauseRecipeCycling, key.sneak; key.keyboard.m = gui.xaero_open_map, key.mute_microphone; key.keyboard.n = key.disable_voice_chat, key.techreborn.suitNightVision; key.keyboard.o = key.friends, key.jei.toggleOverlay; key.keyboard.page.down = key.jei.nextCategory, key.jei.nextRecipePage, key.shouldersurfing.adjust_camera_down; key.keyboard.page.up = key.jei.previousCategory, key.jei.previousRecipePage, key.shouldersurfing.adjust_camera_up; key.keyboard.r = iris.keybind.reload, key.jei.showRecipe, key.techreborn.quantumSuitSprint, key.walkers_ability, keybinds.combat_roll.roll; key.keyboard.tab = key.craftingtweaks.refill_last, key.craftingtweaks.refill_last_stack, key.playerlist; key.keyboard.u = gui.xaero_waypoints_key, key.jei.showUses, key.shouldersurfing.swap_shoulder, key.walkers_unlock; key.keyboard.up = key.jei.previousSearch, key.shouldersurfing.adjust_camera_in; key.keyboard.v = key.constructionwand.menu_key, key.voice_chat, key.walkers_variants; key.keyboard.y = gui.xaero_minimap_settings, key.effortlessbuilding.redo.desc; key.mouse.left = key.attack, key.jei.cheatItemStack, key.jei.cheatItemStackToInventory, key.jei.cheatOneItem, key.jei.maxTransferRecipeBookmark, key.jei.quickMove, key.jei.showRecipe2, key.jei.toggleCheatModeConfigButton, key.jei.toggleHideIngredient, key.jei.transferRecipeBookmark; key.mouse.middle = key.jei.cheatItemStack2, key.pickItem, key.spectatorHotbar; key.mouse.right = key.jei.cheatOneItem2, key.jei.cheatOneItemToInventory, key.jei.clearSearchBar, key.jei.showUses2, key.jei.toggleHideIngredientsWhenNotSearching, key.jei.toggleWildcardHideIngredient, key.use

## Log

```
09:47:33 V1.7.0: last release V1.6.12 (/tmp/claude-0/s/227496826151/scratchpad/arc/research/dreamcraft-releases/V1.6.12)
09:47:33 release files: PASS client and server pack have the same version - client 'V1.7.0', server folder 'Dreamcraft 26.3 V1.7.0 Server'
09:47:33 release files: PASS client and server pack carry the same quest book - 18 chapters, 461 quests
09:47:33 release files: PASS config files in both packs are the same - 69 shared files
09:47:33 release files: PASS no player files in the client pack (an update would overwrite them) - none
09:47:33 release files: PASS no world or player files in the server pack - none
09:47:33 continuity: PASS quest progress of V1.6.12 is kept (no chapter, quest or task id gone) - 372 quests before, 461 now
09:47:33 continuity: PASS claimed rewards of V1.6.12 stay claimed (no reward id gone) - 434 rewards before
09:47:33 continuity: PASS no mod of V1.6.12 is gone (client pack) - 255 mods before, 319 now
09:47:33 continuity: PASS no mod of V1.6.12 is gone (server pack) - 215 mods before, 261 now
09:47:33 waiting for the lock /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock
09:47:33 lock taken
09:48:21 client: 314 jars (319 manifest files), 111 override files, own mods: ['QuestIcons-1.3.8+26.3.jar', 'raft-3.4.13+26.3.jar', 'tamacraft-1.3.6.jar'], missing jars: []
09:48:22 release files: PASS client and server pack have the same version of every shared mod - 253 shared mods
09:54:20 rc_world: 358 s
09:54:20 new world (singleplayer): PASS a new world is created - in 85 s
09:54:20 new world (singleplayer): PASS the new world is drawn - after 98 s
09:54:20 new world (singleplayer): PASS worldgen of minecraft:overworld has the terralith biomes - NoiseBasedChunkGenerator, biomes by mod: {minecraft=56, mythicupgrades=2, promenade=4, terralith=90}
09:54:20 new world (singleplayer): PASS worldgen of minecraft:the_end has the betterend biomes - WoverChunkGenerator, biomes by mod: {betterend=27, minecraft=5, mythicupgrades=1}
09:54:20 new world (singleplayer): PASS worldgen of minecraft:the_nether has the betternether biomes - WoverChunkGenerator, biomes by mod: {betternether=23, incendium=8, minecraft=5, mythicupgrades=1, promenade=1}
09:54:20 new world (singleplayer): PASS the Endless Sea dimension exists - dimensions: [minecraft:overworld, minecraft:the_end, minecraft:the_nether, minionade_mining_dimension:mining_world, raft:raftdim]
09:54:20 new world (singleplayer): PASS J opens the quest book - screen net.kasax.questsicons.client.gui.QuestBookScreen
09:54:20 new world (singleplayer): PASS the quest book has every chapter and quest of the release - 18 chapters, 461 quests (release files: 18, 461)
09:54:20 new world (singleplayer): PASS quest progress reaches the player - quest 69EBF5E4D7E44EE2 completed on the server, client sees it: true
09:54:20 new world (singleplayer): PASS new chunks generate and draw in minecraft:overworld - at 2400 -1800: 49/49 chunks generated, drawn true, 11 s
09:54:20 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_nether - at 600 600: 49/49 chunks generated, drawn true, 19 s
09:54:20 new world (singleplayer): PASS new chunks generate and draw in minecraft:the_end - at 1400 900: 49/49 chunks generated, drawn true, 7 s
09:54:20 new world (singleplayer): PASS new chunks generate and draw in raft:raftdim - at 300 300: 49/49 chunks generated, drawn true, 9 s
09:54:20 new world (singleplayer): PASS no unknown ERROR in the singleplayer log - 27 known
09:54:21 quest book: PASS every item, mob, place and advancement the quest book names exists in the game - 714 ids
09:54:21 registries: PASS no item of V1.6.12 is gone - 17874 before, 22464 now
09:54:21 registries: PASS no block of V1.6.12 is gone - 15586 before, 19712 now
09:54:21 registries: PASS no entity of V1.6.12 is gone - 415 before, 472 now
09:54:21 registries: PASS no block entity type of V1.6.12 is gone - 309 before, 476 now
09:54:21 registries: PASS no enchantment of V1.6.12 is gone - 83 before, 84 now
09:54:21 registries: PASS no mob effect of V1.6.12 is gone - 154 before, 157 now
09:54:21 registries: PASS no potion of V1.6.12 is gone - 102 before, 102 now
09:54:21 registries: PASS no villager profession of V1.6.12 is gone - 32 before, 35 now
09:54:21 registries: PASS no biome of V1.6.12 is gone - 229 before, 242 now
09:54:21 registries: PASS no structure of V1.6.12 is gone - 891 before, 1090 now
09:54:21 registries: PASS no dimension of V1.6.12 is gone - 4 before, 5 now
10:00:59 rc_crafting: 398 s
10:00:59 singleplayer crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
10:00:59 singleplayer crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
10:00:59 singleplayer crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
10:00:59 singleplayer crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
10:00:59 singleplayer crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
10:00:59 singleplayer crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
10:00:59 singleplayer crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
10:00:59 singleplayer crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
10:00:59 singleplayer crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
10:00:59 singleplayer crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
10:00:59 singleplayer crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
10:00:59 singleplayer crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
10:00:59 singleplayer crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
10:00:59 singleplayer crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
10:00:59 singleplayer crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
10:00:59 singleplayer crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
10:00:59 singleplayer crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
10:00:59 singleplayer crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
10:00:59 singleplayer crafting: PASS every log gives something in the 2x2 grid - 179 logs, without a result: [croptopia:cinnamon_log, croptopia:stripped_cinnamon_log, croptopia:cinnamon_wood, croptopia:stripped_cinnamon_wood, betternether:gl
10:00:59 singleplayer crafting: PASS every plank pair gives sticks in the 2x2 grid - 58 planks, other results: []
10:00:59 singleplayer crafting: PASS every crafting recipe is found by the recipe manager - 0 not found: []
10:05:50 rc_cooking: 291 s
10:05:50 cooking table: PASS Cooking for Blockheads cooking table - recipes shown yes, 2 bread cooked from 3 wheat in the inventory and 3 in the fridge: true
10:10:33 rc_crates: 282 s
10:10:33 loot crates: PASS crates: empty inventory, one crate - 0 of 12 openings gave nothing
10:10:33 loot crates: PASS crates: other cases - 0 of 8 openings gave nothing
10:12:40 rc_keys_new: 126 s
10:12:40 key bindings: PASS no unknown ERROR in the log of the new installation - 11 known
10:12:40 key bindings: PASS every key migration of the pack ran - pack: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; journal: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key'
10:12:40 key bindings: PASS the keys the pack moves are in place, also in options.txt - 10 bindings
10:12:40 key bindings: PASS no key has a second binding that it did not have in V1.6.12 - 26 keys with more than one binding, none of them new
10:12:40 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137)
10:12:40 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
10:14:54 rc_keys_update: 134 s
10:14:54 key bindings: PASS no unknown ERROR in the log of the update - 11 known
10:14:54 key bindings: PASS every key migration of the pack ran on the update from V1.6.12 - journal of V1.6.12: ['dreamcraft-spell-keys', 'dreamcraft-opac-party-key', 'dreamcraft-rechiseled-chisel-key']; now: ['dreamcraft-spell-keys', 'dreamcraft-opac-
10:14:54 key bindings: PASS every other key binding of V1.6.12 is kept - 252 bindings kept
10:14:54 key bindings: PASS the keys the update moves are in place, also in options.txt - 0 bindings
10:14:54 key bindings: PASS the update gives no key a second binding - same keys with more than one binding as a new installation
10:14:54 server list: PASS the pack's servers are in the multiplayer list once, where the pack wants them - list: Dreamcraft Community Server (209.102.254.137), My Server (my-server.example.invalid), Friends (friends.example.invalid:25570)
10:14:54 server list: PASS the player's own servers stay, in their order - before: [('My Server', 'my-server.example.invalid'), ('Friends', 'friends.example.invalid:25570')]; after: [('My Server', 'my-server.example.invalid'), ('Friend
10:14:54 server list: PASS the journal names every default server (a deleted one is not added again) - journal: ['dreamcraft-community-server']
10:14:56 server: unpacked to /tmp/claude-0/s/227496826151/scratchpad/maj/rc17f/server/Dreamcraft 26.3 V1.7.0 Server
10:16:37 server: PASS server pack starts and creates its world - 1 ERROR lines in the boot log
10:16:37 server: PASS no unknown ERROR in the boot log (1_new_world) - 1 known
10:16:48 continuity: PASS the server knows every block and item of the test client (but those in continuity_allow.json client_only) - 42171 ids probed, 15 unknown to the server, 15 of them allowed
10:16:48 canary: 19708 blocks, 22448 items in 832 chests (15 ids left out: unknown to the server)
10:18:16 server: PASS server starts again on its world - 0 ERROR lines in the boot log
10:18:16 server: PASS no unknown ERROR in the boot log (2_restart) - 0 known
10:18:18 server: PASS the pack's data pack is active - oxes)], [spell_engine:trinkets_compat (built-in: Spell Engine)], [easyshulkerboxes:ender_chest (built-in: Easy Shulker Boxes)], [t_and_t:resources/t_and_t_wayst
10:18:20 server commands: PASS essential_commands: the commands players need are there - /home, /tpa, /tpaccept, /tpdeny, /back, /spawn, /warp, /afk, /gametime, /rtp
10:18:20 server commands: PASS essential_commands: the commands that are switched off are off - 22 commands
10:18:20 server commands: PASS openpartiesandclaims: the commands players need are there - /opac, /oparties, /oclaims
10:18:20 server commands: PASS invview: the commands players need are there - /view
10:18:20 server commands: PASS vanish: the commands players need are there - /vanish
10:18:20 server commands: PASS deathbackup: the commands players need are there - /deathbackup
10:18:20 server commands: PASS death-log: the commands players need are there - /deathlog
10:18:20 server commands: PASS tiab: the commands players need are there - /tiab
10:18:20 server commands: PASS letmedespawn: the commands players need are there - /letmedespawn
10:18:20 server: PASS the server loads the whole quest book - 18 chapters, 461 quests (release files: 18 chapters, 461 quests)
10:19:00 chunk generation (server): PASS Chunky generates new land in minecraft:overworld - 625 chunks in 40 s, 0 known errors
10:19:54 chunk generation (server): PASS Chunky generates new land in minecraft:the_nether - 441 chunks in 54 s, 1 known errors
10:20:00 chunk generation (server): PASS Chunky generates new land in minecraft:the_end - 441 chunks in 6 s, 0 known errors
10:20:09 chunk generation (server): PASS Chunky generates new land in raft:raftdim - 441 chunks in 8 s, 0 known errors
10:20:45 continuity: PASS the canary of this release is built (for the next release check) - CANARY-BUILT 19708 blocks, 22448 items in 832 chests
10:20:53 canary world of V1.7.0: 5700 KB, 18 quests marked done
10:22:17 server: PASS the world of V1.6.12 loads in V1.7.0 - 0 ERROR lines in the boot log
10:22:17 server: PASS no unknown ERROR in the boot log (3_last_release) - 0 known
10:22:25 continuity: PASS every block of V1.6.12's canary is still there - 15576 blocks (6 more were already air in V1.6.12's own save: not checked)
10:22:25 continuity: PASS every item in V1.6.12's canary chests is still there - 17858 items
10:29:01 rc_crafting_server: 395 s
10:29:01 server crafting: PASS join the server - in the world
10:29:01 server crafting: PASS the server sends the whole quest book - 18 chapters, 461 quests (release files: 18, 461)
10:29:01 server crafting: PASS J opens the quest book on the server - screen net.kasax.questsicons.client.gui.QuestBookScreen
10:29:01 server crafting: PASS quests done in the last release's world are still done - 16 quests, not done any more: []
10:29:01 server crafting: PASS 2x2 log shows planks - result 4 minecraft:oak_planks, grid [1 minecraft:oak_log empty empty empty]
10:29:01 server crafting: PASS 2x2 planks taken out - minecraft:oak_planks 4 (want 4), minecraft:oak_log 0 (want 0), carried empty
10:29:01 server crafting: PASS 2x2 two planks show sticks - result 4 minecraft:stick, grid [1 minecraft:oak_planks empty 1 minecraft:oak_planks empty]
10:29:01 server crafting: PASS 2x2 sticks taken out - minecraft:stick 4 (want 4), minecraft:oak_planks 2 (want 2), carried empty
10:29:01 server crafting: PASS 2x2 four planks show a crafting table - result 1 minecraft:crafting_table, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks]
10:29:01 server crafting: PASS 2x2 crafting table taken out - minecraft:crafting_table 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
10:29:01 server crafting: PASS 2x2 birch logs show planks - result 4 minecraft:birch_planks, grid [empty 3 minecraft:birch_log empty empty]
10:29:01 server crafting: PASS 2x2 shift-click crafts all logs - minecraft:birch_planks 12 (want 12), minecraft:birch_log 0 (want 0), carried empty
10:29:01 server crafting: PASS crafting table opens - net.minecraft.client.gui.screens.inventory.CraftingScreen
10:29:01 server crafting: PASS 3x3 log shows planks - result 4 minecraft:spruce_planks, grid [empty empty empty empty 1 minecraft:spruce_log empty empty empty empty]
10:29:01 server crafting: PASS 3x3 planks taken out - minecraft:spruce_planks 4 (want 4), minecraft:spruce_log 0 (want 0), carried empty
10:29:01 server crafting: PASS 3x3 planks and sticks show a wooden pickaxe - result 1 minecraft:wooden_pickaxe, grid [1 minecraft:oak_planks 1 minecraft:oak_planks 1 minecraft:oak_planks empty 1 minecraft:stick empty empty 1 minecraft:st
10:29:01 server crafting: PASS 3x3 pickaxe taken out - minecraft:wooden_pickaxe 1 (want 1), minecraft:oak_planks 0 (want 0), carried empty
10:29:01 server crafting: PASS 3x3 Graveyard white bone staff after owning a staff - result 1 graveyard:white_bone_staff, grid [empty 1 graveyard:upper_bone_staff empty 1 minecraft:white_dye 1 graveyard:middle_bone_staff empty empty 1 graveyard:
10:29:01 server crafting: PASS 2x2 Graveyard charred log shows planks - result 4 graveyard:charred_planks, grid [1 graveyard:charred_log empty empty empty]
10:29:01 server crafting: PASS 2x2 charred planks taken out - graveyard:charred_planks 4 (want 4), graveyard:charred_log 0 (want 0), carried empty
10:29:01 server crafting: PASS 2x2 two charred planks show sticks - result 4 minecraft:stick, grid [1 graveyard:charred_planks empty 1 graveyard:charred_planks empty]
10:29:01 server crafting: PASS 2x2 Graveyard stripped scorched wood shows planks - result 4 graveyard:scorched_planks, grid [empty empty empty 1 graveyard:stripped_scorched_wood]
```
