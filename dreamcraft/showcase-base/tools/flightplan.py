"""flightplan.py NAME [fixed]: does a survival player's flight over the base go on?  Without the pack fix it is expected to end by itself (first test), with /fly not.  PRIVATE output (world coordinates)."""
import json, sys
P = '/tmp/claude-0/s/227496826151/scratchpad/base/'; p = json.load(open(P + 'private.json')); ox, oz = p['ox'], p['oz']
N = sys.argv[1]; fixed = 'fixed' in sys.argv
tp = lambda x, y, z: {'tp': [x + ox, y, z + oz, 0, 0], 't': 40}
steps = [{'c': 'gamemode survival @p', 't': 5}, tp(60.5, 160, 34.5), {'w': 260}, {'c': 'data get entity @p abilities.mayfly', 'expect': '1b', 'name': 'the field allows flying', 't': 5},
         dict({'flying': 900, 'name': 'flight for 45 s ' + ('goes on' if fixed else 'ends by itself (the fault)')}, **({} if fixed else {'drops': True}))]
fly = [{'c': 'gamemode survival @p', 't': 5}, tp(60.5, 160, 34.5), {'w': 260}, {'c': 'fly', 't': 20}, {'flying': 700, 'name': 'with /fly the flight goes on for 35 s'}, {'c': 'fly', 't': 20}]
off = [{'c': 'gamemode survival @p', 't': 5}, tp(60.5, 160, 34.5), {'w': 260}, {'flying': 300, 'name': 'and after /fly off ' + ('it goes on' if fixed else 'it ends by itself again')} | ({} if fixed else {'drops': True}), {'c': 'gamemode creative @p', 't': 5}]
json.dump({'setup': ['time set 5000', 'weather clear', 'gamemode creative @p'], 'tests': [{'mod': 'flight field', 'steps': steps}, {'mod': 'fly command', 'steps': fly}, {'mod': 'field again', 'steps': off}]}, open(f'{P}out/{N}.plan.json', 'w'))
open(f'{P}out/{N}.srv.txt', 'w').write('op Dreamer\n@until 1200 Dreamer joined the game\n@until 1200 Dreamer left the game\n')
