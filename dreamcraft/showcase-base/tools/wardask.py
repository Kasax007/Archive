"""wardask.py [x,y,z ...]: asks the running TEST server for the state of the wards (local coordinates; the output is masked)"""
import json, re, sys, time
sys.argv, A = ['x', '--local'], sys.argv[1:]
import deploy
S = deploy.S = deploy.Local(); P = json.load(open('/tmp/claude-0/s/227496826151/scratchpad/base/private.json')); ox, oz = P['ox'], P['oz']
W = [tuple(map(int, a.split(','))) for a in A] or [(-148,47,-148),(-148,47,-188),(-157,188,115),(68,140,156),(196,195,-164),(28,157,42),(172,142,148),(180,139,12),(-204,163,-52),(-92,173,188),(84,170,-140),(-18,156,-15)]
for x, y, z in W:
    m = deploy.size(); S.cmd(f'data get block {x+ox} {y} {z+oz}'); time.sleep(1.2); t = deploy.tail(m) or ''
    l = [q for q in t.split('\n') if 'block data' in q or 'not loaded' in q or 'not a block entity' in q]
    q = l[-1] if l else ''
    g = lambda k: (re.search(r'\b' + k + r': (-?[\d.]+\w?)', q) or [0, '-'])[1]
    print((x, y, z), 'energy', g('energy'), 'per tick', g('rfPerTick'), 'active', g('active'), 'radius', g('radius'), '' if 'block data' in q else re.sub(r'-?\d{3,}', 'N', q.split(']: ', 1)[-1])[:200])
