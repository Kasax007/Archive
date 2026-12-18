"""axo_all.py: every axolotl in the entity region files of the backup (10:37 UTC, before V1.7.0) -> $SP/maj/axo/all.json"""
import json, sys, time
sys.path.insert(0, '/tmp/claude-0/s/227496826151/scratchpad/maj/tools')
import axo_scan as A, nbt
SP = '/tmp/claude-0/s/227496826151/scratchpad'
plan = json.load(open(f'{SP}/maj/axo/plan.json'))
out, errs = [], []
for d, files in plan:
    for n, sz in files:
        path = f'/sicherung-vor-1.7.0/world/dimensions/{d}/entities/{n}'
        for attempt in range(3):
            try:
                data = A.fetch(path)
                break
            except Exception as e:
                data = None; time.sleep(3)
        if data is None or len(data) != sz:
            errs.append((d, n, sz, len(data) if data else None)); continue
        for c in A.chunks(data):
            for e in c.get('Entities', []):
                if e.get('id') != 'minecraft:axolotl':
                    continue
                v = e.get('Variant')
                out.append({'dim': d, 'uuid': A.uuid(nbt.plain(e['UUID'])), 'pos': [round(x, 1) for x in nbt.plain(e['Pos'])],
                            'variant': nbt.plain(v) if isinstance(v, nbt.Tag) else v,
                            'bucket': nbt.plain(e.get('FromBucket', nbt.Tag(1, 0))),
                            'named': bool(e.get('CustomName')), 'persistent': nbt.plain(e.get('PersistenceRequired', nbt.Tag(1, 0)))})
json.dump({'axolotls': out, 'errors': errs}, open(f'{SP}/maj/axo/all.json', 'w'), indent=0)
keep = [a for a in out if a['bucket'] or a['named'] or a['persistent']]
print(f'{len(out)} axolotls, {len(keep)} kept by players (bucket, name or persistent), read errors: {errs}')
for a in keep:
    print(' ', a)
