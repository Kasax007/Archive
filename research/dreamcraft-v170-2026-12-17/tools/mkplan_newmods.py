"""mkplan_newmods.py OUT.json: the feature-test plan for dctest's newmods scene (major update 1.7)."""
import json, sys

Y = 200            # platform height; the player stands on y=Y+1
X0, Z0 = 6000, 6000
tests, setup = [], [
    'gamemode creative @p', 'time set day', 'weather clear', 'gamerule advance_time false', 'gamerule advance_weather false',
    'gamerule spawn_mobs false', 'gamerule keep_inventory false', 'difficulty normal',
    f'forceload add {X0 - 16} {Z0 - 32} {X0 + 600} {Z0 + 32}',
    f'tp @p {X0} {Y + 2} {Z0}',
]
cell = [0]


def T(mod, steps):
    tests.append({'mod': mod, 'steps': steps})


def at():
    """A fresh 9x9 test cell: stone floor at Y, air above; returns its centre x."""
    x = X0 + 12 * cell[0]
    cell[0] += 1
    return x


def floor(x, z=Z0, block='minecraft:stone'):
    return [{'c': f'fill {x - 4} {Y} {z - 4} {x + 4} {Y} {z + 4} {block}'},
            {'c': f'fill {x - 4} {Y + 1} {z - 4} {x + 4} {Y + 8} {z + 4} minecraft:air'}]


def stand(x, z=Z0, yaw=0.0, pitch=30.0, dy=1):
    return {'tp': [x + 0.5, Y + dy, z + 0.5, yaw, pitch], 't': 15}


def hand(item):
    return {'c': f'item replace entity @p weapon.mainhand with {item}'}


def placed(x, y, z, block, name=None):
    return {'c': f'execute if block {x} {y} {z} {block}', 'expect': 'passed', 'name': name or f'{block} placed'}


def setb(x, y, z, block):
    return {'c': f'setblock {x} {y} {z} {block}'}


# --- blocks and items you use ------------------------------------------------------------------------------------
x = at()
T('OpenBlocks Elevator', floor(x) + [
    setb(x, Y + 1, Z0, 'elevatorid:elevator_white'), setb(x, Y + 6, Z0, 'elevatorid:elevator_white'),
    {'c': 'gamemode survival @p'}, stand(x, yaw=0, pitch=0, dy=2), {'w': 20},
    {'holdjump': 6, 't': 25},
    {'c': f'execute if entity @p[x={x},y={Y + 7},z={Z0},dx=1,dy=2,dz=1]', 'expect': 'passed', 'name': 'jumping on the lower elevator moves the player up'},
    {'shot': 'up'}, {'c': 'gamemode creative @p'}])

x = at()
T('XP Tome', floor(x) + [stand(x), {'c': 'xp set @p 30 levels'}, hand('xpbook:xp_tome'),
    {'sneakuse': 1, 't': 20},
    {'c': 'xp query @p levels', 'expect': r'has (0|1|2|3|4|5) experience levels', 'name': 'sneak + use stores the levels in the tome'},
    {'use': 1, 't': 20},
    {'c': 'xp query @p levels', 'expect': r'has (2\d|3\d) experience levels', 'name': 'use gives the levels back'}])

x = at()
T('Crafting on a Stick', floor(x) + [stand(x, pitch=-30), hand('crafting_on_a_stick:crafting_table'), {'use': 1, 't': 20},
    {'screen': '(?i)craft', 'name': 'the stick opens a crafting screen'}, {'shot': 'gui'}, {'esc': 1}])

x = at()
T('Time in a Bottle', floor(x) + [
    setb(x + 1, Y + 1, Z0, 'minecraft:furnace[facing=west]'),
    {'c': f'data merge block {x + 1} {Y + 1} {Z0} {{Items:[{{Slot:0b,id:"minecraft:raw_iron",count:16}},{{Slot:1b,id:"minecraft:coal_block",count:1}}]}}'},
    stand(x - 1, yaw=-90, pitch=20), hand('tiab:time_in_a_bottle'),
    {'p': 'tiab time add', 't': 10}, {'p': 'tiab time add', 't': 10}, {'p': 'tiab time add', 't': 10},
    {'esc': 1}, {'sneakuse': 1, 't': 8}, {'sneakuse': 1, 't': 8}, {'sneakuse': 1, 't': 8}, {'esc': 1},
    {'c': 'execute if entity @e[type=tiab:accelerator]', 'expect': 'passed', 'name': 'shift + use with the bottle on a furnace starts an accelerator'},
    {'c': f'data merge block {x + 1} {Y + 1} {Z0} {{Items:[{{Slot:0b,id:"minecraft:raw_iron",count:16}},{{Slot:1b,id:"minecraft:coal_block",count:1}}]}}'},
    {'w': 100},
    {'c': f'data get block {x + 1} {Y + 1} {Z0} Items', 'expect': r'iron_ingot", count: ([3-9]|1\d)', 'name': 'the accelerated furnace smelts 3+ ingots in 5 s (normal: 0)'},
    {'shot': 'furnace'}])

x = at()
T('Bartering Station', floor(x) + [setb(x + 1, Y + 1, Z0, 'barteringstation:bartering_station'), stand(x - 1, yaw=-90, pitch=20),
    hand('minecraft:air'), {'use': 1, 't': 20}, {'screen': '(?i)barter', 'name': 'the station opens its screen'}, {'shot': 'gui'}, {'esc': 1}])

x = at()
T('Easy Mob Farm', floor(x) + [setb(x + 1, Y + 1, Z0, 'easy_mob_farm:animal_plains_farm'), stand(x - 1, yaw=-90, pitch=20),
    hand('minecraft:air'), {'use': 1, 't': 20}, {'screen': '(?i)farm|mob', 'name': 'the farm opens its screen'}, {'shot': 'gui'}, {'esc': 1}])

x = at()
T('Immersive Melodies', floor(x) + [stand(x, pitch=-20), hand('immersive_melodies:lute'), {'use': 1, 't': 20},
    {'screen': '(?i)melod|instrument|selector', 'name': 'the lute opens the melody screen'}, {'shot': 'gui'}, {'esc': 1}])

x = at()
T('Chisel Reborn', floor(x) + [stand(x, pitch=-20), hand('chisel:chisel'), {'use': 1, 't': 20},
    {'screen': '(?i)chisel', 'name': 'the chisel opens its screen'}, {'shot': 'gui'}, {'esc': 1}])

x = at()
T('Energized Power', floor(x) + [setb(x + 1, Y + 1, Z0, 'energizedpower:crusher'), setb(x + 1, Y + 1, Z0 + 1, 'energizedpower:powered_furnace'),
    setb(x + 1, Y + 1, Z0 - 1, 'energizedpower:solar_panel_1'), placed(x + 1, Y + 1, Z0, 'energizedpower:crusher'),
    stand(x - 1, yaw=-90, pitch=20), hand('minecraft:air'), {'use': 1, 't': 20},
    {'screen': '(?i)crusher|energized', 'name': 'the crusher opens its screen'}, {'shot': 'gui'}, {'esc': 1}, {'shot': 'machines'}])

x = at()
T('Croptopia', floor(x, block='minecraft:farmland') + [
    setb(x + 1, Y + 1, Z0, 'croptopia:tomato_crop[age=7]'), setb(x + 1, Y + 1, Z0 + 1, 'croptopia:corn_crop[age=7]'),
    setb(x + 1, Y + 1, Z0 - 1, 'croptopia:lettuce_crop[age=7]'), placed(x + 1, Y + 1, Z0, 'croptopia:tomato_crop'),
    {'c': 'give @p croptopia:tomato 3'}, {'c': 'clear @p croptopia:tomato', 'expect': r'Removed 3', 'name': 'croptopia items exist'},
    stand(x - 1, yaw=-90, pitch=30), {'shot': 'crops'}])

x = at()
T('Decorations', floor(x) + [
    setb(x + 2, Y + 1, Z0 - 2, 'decocraft:air_conditioner'), placed(x + 2, Y + 1, Z0 - 2, 'decocraft:air_conditioner', 'Decocraft block'),
    setb(x + 2, Y + 1, Z0 - 1, 'cobblefurnies:acacia_chair'), placed(x + 2, Y + 1, Z0 - 1, 'cobblefurnies:acacia_chair', 'CobbleFurnies block'),
    setb(x + 2, Y + 1, Z0, 'factory_blocks:caution'), placed(x + 2, Y + 1, Z0, 'factory_blocks:caution', 'Factory Blocks block'),
    setb(x + 2, Y + 1, Z0 + 1, 'additional_lights:al_lamp_cobblestone'), placed(x + 2, Y + 1, Z0 + 1, 'additional_lights:al_lamp_cobblestone', 'Additional Lights block'),
    setb(x + 2, Y + 1, Z0 + 2, 'mcwholidays:bat_doormat'), placed(x + 2, Y + 1, Z0 + 2, 'mcwholidays:bat_doormat', "Macaw's Holidays block"),
    setb(x + 3, Y + 4, Z0, 'minecraft:oak_planks'), setb(x + 3, Y + 3, Z0, 'chimes:bamboo_chimes'),
    placed(x + 3, Y + 3, Z0, 'chimes:bamboo_chimes', 'Chimes hang under a block'),
    setb(x + 3, Y + 1, Z0 - 3, 'cratedelight:apple_crate'), placed(x + 3, Y + 1, Z0 - 3, 'cratedelight:apple_crate', 'Crate Delight crate'),
    {'c': f'fill {x + 4} {Y + 1} {Z0 - 2} {x + 4} {Y + 4} {Z0 + 2} connectedglass:borderless_glass'},
    placed(x + 4, Y + 2, Z0, 'connectedglass:borderless_glass', 'Connected Glass block'),
    stand(x - 1, yaw=-90, pitch=10), {'shot': 'blocks'},
    setb(x + 1, Y + 1, Z0 - 1, 'minecraft:air'),
    {'tp': [x + 1.5, Y + 1, Z0 - 0.5, 90, 20], 't': 10}, hand('minecraft:air'),
    # pitch 40: the look ray reaches the chair's seat (at 60 it hits the floor just in front of the chair)
    {'c': f'tp @p {x + 1.0} {Y + 1} {Z0 - 0.5} -90 40', 't': 10}, {'use': 1, 't': 20},
    {'c': 'execute if entity @e[type=cobblefurnies:seat]', 'expect': 'passed', 'name': 'sitting on a CobbleFurnies chair (seat entity)'}])

x = at()
T('Paintings', floor(x) + [{'c': f'fill {x + 3} {Y + 1} {Z0 - 3} {x + 3} {Y + 5} {Z0 + 3} minecraft:white_concrete'},
    {'c': f'summon minecraft:painting {x + 2} {Y + 3} {Z0} {{facing:4b,variant:"darkpaintings:acorn"}}', 'expect': 'Summoned', 'name': 'a Dark Paintings painting'},
    stand(x - 1, yaw=-90, pitch=0), {'shot': 'wall'}])

x = at()
T('More Axolotl Variants', floor(x) + [{'c': f'fill {x + 1} {Y} {Z0 - 1} {x + 3} {Y} {Z0 + 1} minecraft:water'},
    stand(x - 1, yaw=-90, pitch=40),
    {'c': f'summon minecraft:axolotl {x + 2} {Y} {Z0} {{variant:"mavm:golden",NoAI:1b}}', 'expect': 'Summoned', 'name': 'an axolotl of a More Axolotl Variants variant (mavm:golden)'},
    {'c': f'data get entity @e[type=minecraft:axolotl,limit=1,sort=nearest,x={x + 2},y={Y},z={Z0}] variant', 'expect': 'mavm:golden', 'name': 'the axolotl keeps the mavm:golden variant'},
    {'shot': 'axolotl'}])

x = at()
T('Squat Grow', floor(x, block='minecraft:grass_block') + [setb(x + 1, Y + 1, Z0, 'minecraft:oak_sapling'), {'c': 'gamemode survival @p'},
    stand(x, yaw=-90, pitch=30)] + [{'sneak': 6} for _ in range(40)] + [
    {'c': f'execute unless block {x + 1} {Y + 1} {Z0} minecraft:oak_sapling[stage=0]', 'expect': 'passed', 'name': 'crouching next to a sapling makes it grow'},
    {'c': 'gamemode creative @p'}, {'shot': 'tree'}])

def endrem_ring(x, z):
    """The 12 frames of a portal, all facing inward; every frame has an eye except the north middle one."""
    out = []
    for dx in (-1, 0, 1):
        out.append(setb(x + dx, Y + 1, z - 2, f'endrem:ancient_portal_frame[facing=south,eye={"false" if dx == 0 else "true"}]'))
        out.append(setb(x + dx, Y + 1, z + 2, 'endrem:ancient_portal_frame[facing=north,eye=true]'))
    for dz in (-1, 0, 1):
        out.append(setb(x - 2, Y + 1, z + dz, 'endrem:ancient_portal_frame[facing=east,eye=true]'))
        out.append(setb(x + 2, Y + 1, z + dz, 'endrem:ancient_portal_frame[facing=west,eye=true]'))
    return out


x = at()
# End Remastered only takes an eye when the frame is part of a complete ring of 12 (AncientPortalFrame.isFrameAbsent).
T('End Remastered', floor(x) + endrem_ring(x, Z0) + [placed(x, Y + 1, Z0 - 2, 'endrem:ancient_portal_frame'),
    stand(x, z=Z0 - 4, yaw=0, pitch=40), hand('endrem:old_eye'), {'use': 1, 't': 20},
    {'c': f'execute if block {x} {Y + 1} {Z0 - 2} endrem:ancient_portal_frame[eye=true]', 'expect': 'passed', 'name': 'an eye goes into the frame'},
    {'c': f'execute if block {x} {Y + 1} {Z0} minecraft:end_portal', 'expect': 'passed', 'name': 'the twelfth eye opens the End portal'},
    {'c': 'give @p endrem:cold_eye'}, {'c': 'clear @p endrem:cold_eye', 'expect': 'Removed 1', 'name': 'the eyes exist'},
    {'c': 'locate structure minecraft:stronghold', 't': 60, 'expect': 'nearest', 'name': 'strongholds still generate'}, {'shot': 'frame'}])

x = at()
T("Chef's Delight", floor(x) + [
    {'c': f'summon minecraft:villager {x + 2} {Y + 1} {Z0} {{NoAI:1b,VillagerData:{{profession:"chefsdelight:chef",level:2,type:"minecraft:plains"}}}}', 'expect': 'Summoned', 'name': 'a chef villager'},
    {'c': f'summon minecraft:villager {x + 2} {Y + 1} {Z0 + 2} {{NoAI:1b,VillagerData:{{profession:"chefsdelight:cook",level:2,type:"minecraft:plains"}}}}', 'expect': 'Summoned', 'name': 'a cook villager'},
    stand(x - 1, yaw=-90, pitch=10), {'shot': 'chefs'}])

x = at()
T('Fancy World Animations', floor(x) + [setb(x + 1, Y + 1, Z0, 'minecraft:oak_door[facing=west,half=lower]'), setb(x + 1, Y + 2, Z0, 'minecraft:oak_door[facing=west,half=upper]'),
    stand(x - 1, yaw=-90, pitch=0), hand('minecraft:air'), {'use': 1, 't': 2}, {'shot': 'door_moving'}, {'w': 20}, {'shot': 'door_open'}])

x = at()
T('BetterF3', floor(x) + [stand(x), {'f3': 1, 't': 20}, {'shot': 'f3'}, {'f3': 1, 't': 10}])

T('Totem Slot', [{'c': 'gamemode survival @p'}, hand('minecraft:totem_of_undying'), {'inv': 1, 't': 20}, {'screen': '(?i)inventory', 'name': 'the inventory with the totem slot opens'}, {'shot': 'inventory'}, {'esc': 1}, {'c': 'gamemode creative @p'}])

# --- commands ----------------------------------------------------------------------------------------------------
T('Hullspark Death Log + Death Backup', [{'c': 'gamemode survival @p'}, {'c': 'give @p minecraft:diamond 5'}, {'c': 'kill @p', 't': 40},
    {'respawn': 1, 't': 30},
    {'p': 'deathlog', 't': 20, 'expect': r'#1', 'name': '/deathlog lists the death'},
    {'p': 'deathbackup list', 't': 20, 'expect': r'(?i)backup|0', 'name': '/deathbackup list shows a backup'},
    {'c': 'gamemode creative @p'}])

# /rtp: Essential Commands is in the server pack only, so mkplan_admin.py checks it on the test server (as a normal player).

# --- worlds: structures, biomes, dimensions ----------------------------------------------------------------------
def visit(mod, sid, dim='minecraft:overworld', pitch=40, up=30):
    return T(mod, [{'c': f'execute in {dim} run locate structure {sid}', 't': 80, 'expect': 'nearest', 'name': f'{sid} is found'},
                   {'c': f'execute in {dim} positioned over motion_blocking run tp @p ~ ~{up} ~', 't': 5},
                   {'log': f'visit {sid}'}])


for mod, sid in [('CTOV', 'ctov:small/village_plains'), ('Explorify', 'explorify:campsite'), ('Formations Overworld', 'formationsoverworld:campsite'),
                 ('Villages&Pillages', 'villagesandpillages:village_witch'), ('Underwater Village', 'underwater_village:cold_fountain'),
                 ('Epic Structures Jungle Temples', 'epic:epic_temple'), ('Epic Structures Igloo', 'epic:small_igloo'),
                 ('Epic Structures Witch Huts', 'epic:witch_hut'), ('Energized Power factory', 'energizedpower:small_solar_farm'),
                 ('Promenade witch hut', 'promenade:dark_forest_witch_hut')]:
    T(mod, [{'c': f'locate structure {sid}', 't': 100, 'expect': 'nearest', 'name': f'{sid} is found'}])

T("Minion's Mining Dimension", [
    {'c': 'execute in minionade_mining_dimension:mining_world run tp @p 8.5 120 8.5', 't': 60},
    {'c': 'execute as @p at @s if dimension minionade_mining_dimension:mining_world', 'expect': 'passed', 'name': 'the player is in the mining dimension'},
    {'w': 100}, {'c': 'execute in minionade_mining_dimension:mining_world run tp @p 8.5 120 8.5 0 50', 't': 40}, {'shot': 'mining_world'},
    {'c': 'execute in minecraft:overworld run tp @p ' + f'{X0} {Y + 2} {Z0}', 't': 60}])

T('Incendium', [{'c': 'execute in minecraft:the_nether run locate structure incendium:nether_reactor', 't': 100, 'expect': 'nearest', 'name': 'a Nether Reactor is found'},
                {'c': 'execute in minecraft:the_nether run locate biome incendium:inverted_forest', 't': 100, 'expect': 'nearest', 'name': 'an Incendium biome is found'}])

T('AdventureZ', floor(at()) + [{'c': f'summon adventurez:mammoth {X0 + 12 * (cell[0] - 1) + 3} {Y + 1} {Z0} {{NoAI:1b}}', 'expect': 'Summoned', 'name': 'a mammoth'},
    {'c': f'summon adventurez:deer {X0 + 12 * (cell[0] - 1) + 3} {Y + 1} {Z0 + 3} {{NoAI:1b}}', 'expect': 'Summoned', 'name': 'a deer'},
    stand(X0 + 12 * (cell[0] - 1) - 2, yaw=-90, pitch=5), {'shot': 'mobs'}])

T('Promenade', floor(at()) + [{'c': f'summon promenade:capybara {X0 + 12 * (cell[0] - 1) + 3} {Y + 1} {Z0} {{NoAI:1b}}', 'expect': 'Summoned', 'name': 'a capybara'},
    {'c': f'summon promenade:duck {X0 + 12 * (cell[0] - 1) + 3} {Y + 1} {Z0 + 2} {{NoAI:1b}}', 'expect': 'Summoned', 'name': 'a duck'},
    stand(X0 + 12 * (cell[0] - 1) - 2, yaw=-90, pitch=5), {'shot': 'animals'},
    {'c': 'locate biome promenade:cotton_sakura_grove', 't': 100, 'expect': 'nearest', 'name': 'a sakura grove is found'}])

json.dump({'setup': setup, 'tests': tests}, open(sys.argv[1], 'w'), indent=1)
print(len(tests), 'tests,', sum(len(t['steps']) for t in tests), 'steps')

# --- JEI next to the inventory at the GUI scales players use (author: items on the right look small at GUI scale 2) --
plan = json.load(open(sys.argv[1]))
jei = [{'c': 'gamemode survival @p'}, {'c': 'clear @p'}, {'c': 'give @p minecraft:oak_log 16'}]
for w, h in ((1920, 1080), (2560, 1440)):
    jei.append({'window': [w, h], 't': 20})
    for g in (2, 3, 4):
        jei += [{'gui': g, 't': 10}, {'inv': 1, 't': 25}, {'shot': f'{h}p_gui{g}'}, {'esc': 1, 't': 5}]
jei += [{'window': [1600, 900], 't': 20}, {'gui': 0, 't': 10}, {'c': 'gamemode creative @p'}]
plan['tests'].append({'mod': 'JEI view', 'steps': jei})
# MezzConfig GUI: JEI's settings screen (Mod Menu and the wrench next to JEI's search field)
plan['tests'].append({'mod': 'MezzConfig GUI', 'steps': [{'modcfg': 'jei', 't': 30, 'name': "JEI's settings screen opens"},
                                                          {'shot': 'jei_settings'}, {'esc': 1, 't': 5}]})
# --only NAME,NAME: just these tests (by mod name), for a repeat run
if len(sys.argv) > 3 and sys.argv[2] == '--only':
    keep = set(sys.argv[3].split(','))
    plan['tests'] = [t for t in plan['tests'] if t['mod'] in keep]
json.dump(plan, open(sys.argv[1], 'w'), indent=1)
print('with JEI view and settings:', len(plan['tests']), 'tests:', [t['mod'] for t in plan['tests']][-4:])
