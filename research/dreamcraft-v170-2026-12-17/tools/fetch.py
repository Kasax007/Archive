"""fetch.py CANDS OUTDIR: newest 26.3 Fabric file of each project (release > beta > alpha), downloaded from the CDN, plus meta.json."""
import json, os, sys, time, urllib.request, urllib.parse, zipfile, io
UA = {'User-Agent': 'curl/8.5.0'}
out = sys.argv[2]; os.makedirs(out, exist_ok=True)
meta = json.load(open(os.path.join(out, 'meta.json'))) if os.path.exists(os.path.join(out, 'meta.json')) else {}
def jget(u):
    for a in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))
        except Exception: time.sleep(3 * (a + 1))
rank = {'release': 0, 'beta': 1, 'alpha': 2}
for line in open(sys.argv[1]):
    if not line.strip(): continue
    pid, name = line.split(' ', 1); pid = int(pid); name = name.strip()
    if str(pid) in meta and os.path.exists(os.path.join(out, meta[str(pid)]['jar'])): continue
    d = jget(f'https://api.cfwidget.com/{pid}')
    fs = [f for f in d['files'] if '26.3' in f['versions'] and ('Fabric' in f['versions'] or not any(l in f['versions'] for l in ('Forge', 'NeoForge', 'Quilt')))]
    if not fs: print(pid, name, 'NO FILE'); continue
    fs.sort(key=lambda f: (rank.get(f['type'], 3), -int(time.mktime(time.strptime(f['uploaded_at'][:19], '%Y-%m-%dT%H:%M:%S')))))
    f = fs[0]; fid = f['id']
    url = f"https://edge.forgecdn.net/files/{fid // 1000}/{fid % 1000}/{urllib.parse.quote(f['name'])}"
    data = None
    for a in range(4):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read(); break
        except Exception as e:
            time.sleep(4 * (a + 1)); err = e
    if data is None: print(pid, name, 'DOWNLOAD FAILED', err); continue
    jar = f'{pid}-{fid}.jar'
    open(os.path.join(out, jar), 'wb').write(data)
    meta[str(pid)] = {'name': name, 'title': d['title'], 'fid': fid, 'file': f['name'], 'type': f['type'], 'uploaded': f['uploaded_at'][:10], 'versions': f['versions'], 'jar': jar, 'size': len(data)}
    print(pid, name, '->', f['name'], f['type'], f['uploaded_at'][:10], len(data) // 1024, 'KB', flush=True)
    json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'), indent=1)
json.dump(meta, open(os.path.join(out, 'meta.json'), 'w'), indent=1)
