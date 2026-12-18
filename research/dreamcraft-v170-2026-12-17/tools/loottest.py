"""loottest.py SRV OUT.json ROLLS [MORE_TABLES.json...]: roll each chest loot table of armor_tables.json ROLLS times into a chest on the running
test server and count RPG Series armour (rpg_armor_entries.json) and other RPG Series items."""
import json, re, sys, time
sys.path.insert(0, '/tmp/claude-0/s/227496826151/scratchpad/maj/tools')
from con import Con

SP = '/tmp/claude-0/s/227496826151/scratchpad/maj'
srv, out, rolls = sys.argv[1], sys.argv[2], int(sys.argv[3])
tables = [t for t in json.load(open(f'{SP}/armor_tables.json')) if '/entities/' not in t]
for extra in sys.argv[4:]:   # more table lists (JSON arrays), e.g. the tables the fallback injector fed with armour
    tables += [t for t in json.load(open(extra)) if t not in tables]
armor = set(json.load(open(f'{SP}/rpg_armor_entries.json')))
RPG_NS = ('archers', 'armory_rpgs', 'arsenal', 'paladins', 'rogues', 'wizards', 'jewelry', 'relics')


def is_armor(x):
    # the known ids, and any armour piece of an RPG Series mod (…_head/_chest/_legs/_feet), should a new one appear
    return x in armor or (x.split(':')[0] in RPG_NS and re.search(r'_(head|chest|legs|feet)$', x) is not None)


c = Con(srv)
X, Y, Z = 3000, 250, 3000
c.send(f'forceload add {X} {Z}', wait=3)
res, tot_armor, tot_rpg, tot_items = {}, 0, 0, 0
for t in tables:
    a = r = n = 0
    for i in range(rolls):
        # the console runs the commands in order: only the answer of data get is waited for
        c.send(f'setblock {X} {Y} {Z} minecraft:air', wait=0)
        c.send(f'setblock {X} {Y} {Z} minecraft:chest', wait=0)
        c.send(f'loot insert {X} {Y} {Z} loot {t}', wait=0)
        lines = c.send(f'data get block {X} {Y} {Z} Items', until=r'has the following block data|Found no elements', timeout=20)
        ids = re.findall(r'id: "([^"]+)"', ' '.join(lines))
        n += len(ids)
        a += sum(1 for x in ids if is_armor(x))
        r += sum(1 for x in ids if x.split(':')[0] in RPG_NS and not is_armor(x))
    res[t] = {'items': n, 'armor': a, 'other_rpg': r}
    tot_armor += a; tot_rpg += r; tot_items += n
    print(f'{t:70} items {n:4}  armor {a:3}  other RPG {r:3}', flush=True)
c.send(f'forceload remove {X} {Z}', wait=1)
json.dump({'rolls': rolls, 'tables': res, 'items': tot_items, 'armor': tot_armor, 'other_rpg': tot_rpg}, open(out, 'w'), indent=1)
print('TOTAL', len(tables), 'tables x', rolls, 'rolls: items', tot_items, '| RPG armour', tot_armor, '| other RPG items', tot_rpg)
