"""plans.py: the in-game tests of the present (not for any repository before Christmas).  Writes px_sp.json (singleplayer), and the
server plans px_s1 / px_s2 in base/out (first day begins while the player is on; second join gives nothing)."""
import json
SP = '/tmp/claude-0/s/227496826151/scratchpad/'
HAS = 'execute if items entity @p container.* minecraft:chest[minecraft:container~[]]'
HAS = 'execute if items entity @p container.* minecraft:chest'
def c(cmd, exp=None, name=None, t=6, **k):
    d = {'c': cmd, 't': t}
    if exp: d['expect'] = exp
    if name: d['name'] = name
    d.update(k); return d
box = ['fill ~-4 ~-1 ~-4 ~4 ~-1 ~4 minecraft:snow_block', 'fill ~-4 ~ ~-4 ~4 ~5 ~4 minecraft:air']
first = [{'w': 200}, c(HAS, 'passed|count: 1', 'the present lies in the inventory after joining'),
         c('data get entity @p Inventory', None, None, 6),
         c('clear @p minecraft:chest 0', 'found 1 matching|1 matching item', 'exactly one chest')]
unpack = [c('tp @p 0 200 0 180 60', t=20)] + [c('execute at @p run ' + b, t=10) for b in box] + [c('clear @p', t=10), c('quests present christmas @p', None, None, 1),
          {'w': 24}, {'shot': 'title'}, {'w': 30}, {'shot': 'snow'}, {'w': 160}, c('data get entity @p SelectedItem', 'Christmas Present', 'the chest is in the hand and has its name'),
          c('tp @p 0 200 0 180 55', t=20), {'use': 1, 't': 20}, {'shot': 'placed'}, {'w': 10}, {'use': 1, 't': 30}, {'shot': 'opened'}, {'esc': 1, 't': 10},
          c('execute as @p at @s positioned ~ ~ ~-2 run data get block ~ ~ ~ Items', None, None, 6)]
NEAR = 'execute at @p run data get entity @e[type=item,limit=1,sort=nearest,distance=..8,nbt={Item:{id:"minecraft:chest"}}] '
def bag(mode):
    return [c('gamemode %s @p' % mode, t=10), c('tp @p 20 200 0 180 60', t=20), c('execute at @p run ' + box[0], t=10), c('clear @p', t=10), c('give @p minecraft:cobblestone 2304', t=10), c('item replace entity @p weapon.offhand with minecraft:cobblestone 64', t=6),
        c('quests present christmas @p', t=30), c(HAS, 'failed|did not pass', mode + ', full inventory: it does not vanish into a full bag'),
        c(NEAR + 'Owner', '\\[I;', mode + ': it lies at the feet and belongs to the player'), c(NEAR + 'Age', '-32768', mode + ': and does not vanish after five minutes'),
        c('clear @p', t=40), {'w': 30}, c(HAS, 'passed|count: 1', mode + ': with room in the bag it is picked up'), c('clear @p', t=6)]
FILL = [c('give @p minecraft:cobblestone 2304', t=10), c('item replace entity @p weapon.offhand with minecraft:cobblestone 64', t=6)]
full = bag('survival') + [c('gamemode creative @p', t=10), c('clear @p', t=10)] + FILL + [
        c('quests present christmas @p', 'no free slot', 'creative, full inventory: the command says why it does not work', 20), c(HAS, 'failed|did not pass', 'creative, full inventory: nothing given'),
        c('clear @p minecraft:cobblestone 64', t=10), c('quests present christmas @p', t=30), c(HAS, 'passed|count: 1', 'creative with one free slot: it arrives'), c('clear @p', t=6)]
BARREL = 'execute if items entity @p container.* minecraft:barrel'
book = [{'book': 'island,sea', 'scales': '2,3', 'open': 'slime_boots=DD7EFDBF2F4ADFAC,slime_slingshot=8263A818F00EF94C,infinite_steak=E63B44A154B1891B'}]
last = [c('gamemode creative @p', t=10), c('clear @p', t=10)] + FILL      # leaves the world with a full inventory in creative mode
again = [{'w': 320}, c(HAS, 'failed|did not pass', 'joining again gives no second present'), c(BARREL, 'failed|did not pass', 'creative, full inventory: a new present waits'),
         {'shot': 'hint1'}, {'w': 60}, {'shot': 'hint2'}, {'w': 60}, {'shot': 'hint3'}, {'w': 60}, {'shot': 'hint4'},
         c('clear @p minecraft:cobblestone 64', t=100), c(BARREL, 'passed|count: 1', 'and comes as soon as a slot is free'), {'shot': 'second'}]
json.dump({'setup': ['time set 5000', 'weather clear', 'gamerule advance_time false'], 'tests': [{'mod': 'present join', 'steps': first}, {'mod': 'present unpack', 'steps': unpack}, {'mod': 'present full', 'steps': full}, {'mod': 'new quests', 'steps': book}, {'mod': 'present last', 'steps': last}],
           'reopen': [{'setup': [], 'tests': [{'mod': 'present again', 'steps': again}]}]}, open(SP + 'rft/plans/px_sp.json', 'w'))
before = [{'w': 200}, c(HAS, 'failed|did not pass', 'before the day begins there is nothing')]
after = [{'poll': HAS, 'expect': 'passed|count: 1', 'max': 600, 'name': 'the day begins: the present comes to a player who is already on'}, {'w': 20}, {'shot': 'server'}]
json.dump({'setup': [], 'tests': [{'mod': 'server before', 'steps': before}, {'mod': 'server day', 'steps': after}]}, open(SP + 'base/out/px_s1.plan.json', 'w'))
json.dump({'setup': [], 'tests': [{'mod': 'block sides', 'steps': [{'w': 100}, {'call': 'net.kasax.dctest.CullCheck#scan', 't': 100}]}, {'mod': 'server again', 'steps': [c('clear @p', t=6), {'w': 320}, c(HAS, 'failed|did not pass', 'the next join (after a restart) gives no second present'),
           c('quests present christmas @p', t=60), c(HAS, 'passed|count: 1', 'an operator can hand it out again')]}]}, open(SP + 'base/out/px_s2.plan.json', 'w'))
for n in ('px_s1', 'px_s2'):
    open(SP + f'base/out/{n}.srv.txt', 'w').write('op Dreamer\n@until 1200 Dreamer joined the game\n@until 1200 Dreamer left the game\n')
