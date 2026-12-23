"""mklang.py: the English names of all items and blocks of the pack -> lang.json (key -> name); reads the mod jars of the test server and the game jar"""
import glob, json, re, zipfile
SP='/tmp/claude-0/s/227496826151/scratchpad/'; L={}
def take(z,depth=0):
    for n in z.namelist():
        if re.match(r'(assets|data)/[^/]+/lang/en_us\.json$',n):
            try: d=json.loads(z.read(n).decode('utf-8-sig'),strict=False)
            except Exception as e: print('unreadable',n,str(e)[:60]); continue
            for k,v in d.items():
                if isinstance(v,str) and re.match(r'(item|block)\.[a-z0-9_-]+\.[a-z0-9_/.-]+$',k): L.setdefault(k,v)
        elif n.startswith('META-INF/jars/') and n.endswith('.jar') and depth<2:
            import io
            try: take(zipfile.ZipFile(io.BytesIO(z.read(n))),depth+1)
            except Exception: pass
for p in ['/root/.gradle/caches/fabric-loom/26.3/minecraft-merged.jar']+sorted(glob.glob(SP+'srv/mods/*.jar')): take(zipfile.ZipFile(p))
json.dump(L,open(SP+'base/lang.json','w')); print(len(L),'names')
