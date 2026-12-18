"""prep_client.py: fill dctest's run dir with the V1.6.12 client jars + this release's updates + new client mods."""
import json, os, shutil, zipfile, sys
SP = '/tmp/claude-0/s/227496826151/scratchpad'
RUN = f'{SP}/p1/wt/tools/dctest/build/run/client'
def mid_env(p):
    try:
        m = json.loads(zipfile.ZipFile(p).read('fabric.mod.json').decode('utf-8', 'replace'), strict=False)
        return m.get('id'), m.get('environment', '*')
    except Exception: return None, '*'
skip_ids = set(sys.argv[1:])           # mod ids to leave out (for bisecting)
src = {}
for f in os.listdir(f'{SP}/p1/jars1612u'):
    if f.endswith('.jar'): src[f] = f'{SP}/p1/jars1612u/{f}'
ids = {f: mid_env(p) for f, p in src.items()}
ups = json.load(open(f'{SP}/maj/upd/updates.json'))
upids = {u['modid'] for u in ups}
sel = {f: p for f, p in src.items() if ids[f][0] not in upids}
for u in ups: sel[u['new_file']] = f"{SP}/maj/upd/dl/{u['new_file']}"
plan = json.load(open(f'{SP}/maj/plan.json'))
for e in plan['add']:
    if e['side'] in ('both', 'client'): sel[e['file']] = f"{SP}/maj/jars/{e['jar']}"
os.makedirs(f'{RUN}/mods', exist_ok=True)
for f in os.listdir(f'{RUN}/mods'): os.remove(f'{RUN}/mods/{f}')
n = 0; left = []
for f, p in sorted(sel.items()):
    mid, env = mid_env(p)
    if mid in ('fabric-api', 'neruina') or env == 'server' or mid in skip_ids:
        left.append(mid); continue
    shutil.copy(p, f'{RUN}/mods/{f}'); n += 1
print(n, 'jars in run dir; left out', left)
