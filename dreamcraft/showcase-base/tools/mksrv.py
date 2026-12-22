"""mksrv.py: sets up my own local test server in $SP/srv from the V1.8.0 server of the release check:
the same mods as the community server after its update (hard-linked), plus my helper mod and spark for measuring."""
import json, os, re, shutil, sys, zipfile
SP = '/tmp/claude-0/s/227496826151/scratchpad/'
SRC = SP + 'maj/rc180d/server/Dreamcraft 26.3 V1.8.0 Server/'
DST = SP + 'srv/'
EXTRA = [SP + 'base/helper/build/libs/dcbase-1.0.0.jar'] + [SP + 'maj/jars180/' + f for f in os.listdir(SP + 'maj/jars180') if f.startswith('spark-')]


def mod_id(p):
    try:
        return json.loads(zipfile.ZipFile(p).read('fabric.mod.json').decode('utf-8', 'replace'), strict=False).get('id')
    except Exception:
        return None


os.makedirs(DST + 'mods', exist_ok=True)
replaced = {mod_id(j) for j in EXTRA}
for f in os.listdir(DST + 'mods'):          # my own test server: all links are made anew
    if f.endswith('.jar'):
        os.remove(DST + 'mods/' + f)
n = 0
for f in sorted(os.listdir(SRC + 'mods')):
    if not f.endswith('.jar') or mod_id(SRC + 'mods/' + f) in replaced:
        continue
    if not os.path.exists(DST + 'mods/' + f):
        os.link(SRC + 'mods/' + f, DST + 'mods/' + f)
    n += 1
for j in EXTRA:
    shutil.copy(j, DST + 'mods/')
    n += 1
for d in ('config', 'defaultconfigs', 'data', 'wover-packs', 'libraries', 'versions'):
    if os.path.isdir(SRC + d):
        shutil.copytree(SRC + d, DST + d, dirs_exist_ok=True)
for d in ('config', 'wover-packs'):         # the pack as it will be released
    shutil.copytree(SP + 'p1/wt/pack/overrides/' + d, DST + d, dirs_exist_ok=True)
for f in ('fabric-server-launch.jar', 'eula.txt', 'ops.json', 'usercache.json', 'server.properties'):
    if os.path.isfile(SRC + f):
        shutil.copy(SRC + f, DST + f)
live = open(SP + 'maj/server-snapshot-1.7.3/server.properties').read()
seed = re.search(r'^level-seed=(.*)$', live, re.M).group(1)
s = open(DST + 'server.properties').read()
for k, v in {'level-seed': seed, 'level-name': 'w2', 'server-port': '25597', 'view-distance': '6', 'simulation-distance': '6',
             'online-mode': 'false', 'max-tick-time': '-1', 'pause-when-empty-seconds': '-1', 'spawn-protection': '0'}.items():
    if re.search(r'^' + re.escape(k) + '=', s, re.M):
        s = re.sub(r'^' + re.escape(k) + r'=.*$', lambda m: k + '=' + v, s, flags=re.M)
    else:
        s += f'\n{k}={v}'
open(DST + 'server.properties', 'w').write(s)
# Ledger writes every block of /setblock and /fill into its database (3.8 million rows, 650 MB in the first test build):
# commands are left out while the base is built
L = open(DST + 'config/ledger.toml').read()
open(DST + 'config/ledger.toml', 'w').write(re.sub(r'(?m)^sourceBlacklist = .*$', 'sourceBlacklist = ["command"]', L))
print('mods', n)
