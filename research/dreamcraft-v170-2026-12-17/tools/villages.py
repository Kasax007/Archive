"""villages.py SRV OUT.json: /locate structure #minecraft:village from a grid of points on the running test server.
Same seed on two servers (V1.6.12 and 1.7) shows whether villages still come at the same places."""
import json, re, sys
sys.path.insert(0, '/tmp/claude-0/s/227496826151/scratchpad/maj/tools')
from con import Con
srv, out = sys.argv[1], sys.argv[2]
c = Con(srv)
res = {}
for x in (-6000, -3000, 0, 3000, 6000):
    for z in (-6000, -3000, 0, 3000, 6000):
        lines = c.send(f'execute in minecraft:overworld positioned {x} 64 {z} run locate structure #minecraft:village',
                       until=r'nearest|Could not find|There is no', timeout=120)
        hit = [l for l in lines if re.search(r'nearest|Could not find|There is no', l)]
        m = re.search(r'is at \[(-?\d+), [^,]+, (-?\d+)\]', ' '.join(hit))
        res[f'{x},{z}'] = [int(m.group(1)), int(m.group(2))] if m else (hit[0] if hit else 'no answer')
        print(f'{x:6} {z:6} -> {res[f"{x},{z}"]}', flush=True)
json.dump(res, open(out, 'w'), indent=1)
