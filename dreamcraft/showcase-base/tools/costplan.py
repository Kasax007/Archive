"""costplan.py OUT.txt : script for srvrun.py that measures what each isle's force-loaded chunks cost (the groups are released one after the other).  PRIVATE output (world coordinates)."""
import json, pickle, re, sys
sys.path.insert(0, '.')
from mkbase import rects
P = json.load(open('private.json')); ox, oz = P['ox'], P['oz']; HX, HZ = 272, 248
C = pickle.load(open('/dev/shm/chunkcost.pkl', 'rb')); cab = re.compile(r'toms_storage:(inventory_cable|inventory_cable_framed|trim|painted_trim)$|.*:(.*_)?cable(_.*)?$')
ISLE = dict(citadel=(60, -30), works=(60, 30), tech=(186, 165), nether=(222, 10), farm=(56, 146), hallow=(-50, 185), wild=(-185, 180), village=(-97, -187), beach=(-150, -165), winter=(70, -170), end=(200, -150), sakura=(-215, -20), villa=(-144, -39), wizard=(-48, 88), waypoint=(-83, 2))
def group(k):
    if all(cab.match(q) for q in C[k]): return 'cables'
    x, z = k[0] * 16 - HX + 8, k[1] * 16 - HZ + 8; return min(ISLE, key=lambda n: (ISLE[n][0] - x) ** 2 + (ISLE[n][1] - z) ** 2)
G = {}
for k in C: G.setdefault(group(k), []).append(k)
if __name__ == '__main__':
    L = ['forceload query', 'tick query', '@wait 20', 'tick sprint 3000', '@until 200 Sprint completed', 'spark profiler start --timeout 50 --interval 2 --save-to-file', '@until 90 (profiler has|results|saved|Profiler)', '@wait 58',
         'say COST all', 'tick sprint 1500', '@until 200 Sprint completed']
    O = sorted(G, key=lambda g: (g == 'cables', len(G[g])))
    for g in O:
        L += [f'forceload remove {a*16-HX+ox} {b*16-HZ+oz} {c*16-HX+ox} {e*16-HZ+oz}' for a, b, c, e in rects(G[g])] + ['tick sprint 300', '@until 100 Sprint completed', f'say COST without {g} ({len(G[g])} chunks)', 'tick sprint 1000', '@until 100 Sprint completed']
    L += ['forceload query']
    open(sys.argv[1], 'w').write('\n'.join(L) + '\n'); print({g: len(G[g]) for g in O}, len(L))
    import numpy as np
    M = {n: n[0].upper() for n in ISLE}; M.update(cables='.', citadel='Z', works='W', wild='I', winter='X', wizard='Y', waypoint='P', villa='L', hallow='H')
    for z in range(31): print(''.join(M[group((x, z))] if (x, z) in C else ' ' for x in range(34)))
