"""second.py IN.json OUT.json: the options with another present, for the test 'a new present when the world is opened again'."""
import json, sys, copy
o = json.load(open(sys.argv[1])); p = copy.deepcopy(o['presents'][0])
p.update(id='second', wrapping={'id': 'minecraft:barrel'}, contents=[{'id': 'minecraft:cookie', 'count': 3}], tune='', snow=False)
o['presents'].append(p); json.dump(o, open(sys.argv[2], 'w'))
