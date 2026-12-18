"""mk17.py VERSION OUT_DIR [--dry]: build Dreamcraft VERSION (the 1.7 major update) with tools/repack.py from the V1.6.12 zips.

Client manifest = pack/mods.json without env 'server' (new projects and new file ids become --file, projects that left
become --drop). Server pack: the jars of the new mods with side both/server (plan.json) and of the updated mods whose
old jar is in the V1.6.12 server pack (--jar; repack swaps them by mod id). Overlay = pack/overrides. Mod list =
modlist.html from the manifest (title + slug from pack/mods.json)."""
import html, json, os, subprocess, sys, zipfile
SP = '/tmp/claude-0/s/227496826151/scratchpad'
W = f'{SP}/p1/wt'
OLD = f'{SP}/weekly-2026-12-18-v1612'
version, out = sys.argv[1], sys.argv[2]
dry = '--dry' in sys.argv
mods = json.load(open(f'{W}/pack/mods.json'))
plan = json.load(open(f'{SP}/maj/plan.json'))
ups = json.load(open(f'{SP}/maj/upd/updates.json'))
extra = json.load(open(f'{SP}/maj/upd2/apply.json')) if os.path.exists(f'{SP}/maj/upd2/apply.json') else []
cz = zipfile.ZipFile(f'{OLD}/Dreamcraft 26.3 V1.6.12.zip')
sz = zipfile.ZipFile(f'{OLD}/Dreamcraft 26.3 V1.6.12 Server Pack.zip')
old = {f['projectID']: f['fileID'] for f in json.loads(cz.read('manifest.json'))['files']}
srv_jars = {os.path.basename(n) for n in sz.namelist() if n.endswith('.jar') and '/mods/' in n}

# Nothing leaves the client manifest unless it is named here (Ledger stays: V1.6.12 shipped it to clients too;
# Quest Icons and Beach Craft are not in mods.json and keep their V1.6.12 files).
DROP = set()
OWN = {690531: ('Quest Icons', 'quest-icons'), 1010922: ('Beach Craft (Raft)', 'beach-craft')}
byp = {m['projectID']: m for m in mods}
args, client = [], {pid: (byp[pid]['title'], byp[pid]['slug']) if pid in byp else OWN[pid] for pid in old if pid not in DROP}
for m in mods:
    if m['env'] == 'server' and m['projectID'] not in old:
        continue
    client[m['projectID']] = (m['title'], m['slug'])
    if old.get(m['projectID']) != m['fileID']:
        args += ['--file', str(m['projectID']), str(m['fileID'])]
for pid in DROP:
    args += ['--drop', str(pid)]
jars = []
for e in plan['add']:
    if e['side'] in ('both', 'server'):
        jars.append(f"{SP}/maj/srvjars17/{e['file']}")   # the CurseForge file name (hard links to $SP/maj/jars)
for u in ups + extra:
    if u['old_file'] in srv_jars:
        jars.append(f"{SP}/maj/upd/dl/{u['new_file']}" if os.path.exists(f"{SP}/maj/upd/dl/{u['new_file']}") else f"{SP}/maj/upd2/dl/{u['new_file']}")
for j in jars:
    if not os.path.exists(j):
        sys.exit(f'missing jar {j}')
    args += ['--jar', j]
rows = sorted(client.values(), key=lambda r: r[0].lower())
os.makedirs(out, exist_ok=True)
ml = f'{out}/modlist.html'
open(ml, 'w').write('<ul>\n' + ''.join(f'<li><a href="https://www.curseforge.com/minecraft/mc-mods/{s}">{html.escape(t)}</a></li>\n'
                                       for t, s in rows) + '</ul>\n')
cmd = [sys.executable, f'{W}/tools/repack.py', f'{OLD}/Dreamcraft 26.3 V1.6.12.zip', f'{OLD}/Dreamcraft 26.3 V1.6.12 Server Pack.zip',
       version, out] + args + ['--overlay', f'{W}/pack/overrides', '--modlist', ml,
                                       '--readme-add', f'{W}/pack/server_readme_commands.txt']
n_file = args.count('--file'); n_drop = args.count('--drop'); n_jar = args.count('--jar')
print(f'client manifest: {len(client)} projects ({n_file} new or changed, {n_drop} dropped); server jars in: {n_jar}')
if dry:
    print(' '.join(c if ' ' not in c else repr(c) for c in cmd[:6]), '...')
    sys.exit(0)
rc = subprocess.call(cmd)
if rc:
    sys.exit(rc)
# below CurseForge's 500 MiB upload limit: no client-only mods in the server pack (tools/slim_server.py)
sys.exit(subprocess.call([sys.executable, f'{W}/tools/slim_server.py', f'{out}/Dreamcraft 26.3 {version} Server Pack.zip']))
