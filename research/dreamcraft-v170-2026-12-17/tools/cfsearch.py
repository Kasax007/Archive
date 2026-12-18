"""cfsearch.py TERM... : every CurseForge project the FTB search finds for TERM, with its newest 26.3 files and loaders."""
import json, sys, time, urllib.request, urllib.parse
UA = {'User-Agent': 'curl/8.5.0'}
def jget(u):
    for a in range(3):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40))
        except Exception:
            time.sleep(2 * (a + 1))
    return None
for term in sys.argv[1:]:
    r = jget('https://api.modpacks.ch/public/mod/search/12?term=' + urllib.parse.quote(term)) or {}
    ids = [m for m in r.get('mods', []) if isinstance(m, int)]
    print(f'== {term}: {len(ids)} hits')
    for pid in ids[:12]:
        d = jget(f'https://api.cfwidget.com/{pid}')
        if not d or 'files' not in d:
            print('  ', pid, 'no data'); continue
        fs = sorted([f for f in d['files'] if '26.3' in f['versions']], key=lambda f: f['uploaded_at'], reverse=True)
        fab = [f for f in fs if 'Fabric' in f['versions'] or not any(l in f['versions'] for l in ('Forge', 'NeoForge', 'Quilt'))]
        newest = sorted({v for f in d['files'] for v in f['versions'] if v[:1].isdigit()})[-1:]
        print(f"   {pid} {d['title'][:50]!r} [{d.get('type','')}] newest {newest} | 26.3 fabric: {(fab[0]['name'], fab[0]['uploaded_at'][:10], fab[0]['type']) if fab else '-'}{' | 26.3 other: ' + fs[0]['name'] if fs and not fab else ''}")
        time.sleep(0.3)
