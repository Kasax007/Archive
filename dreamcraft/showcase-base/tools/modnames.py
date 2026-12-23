"""modnames.py: names of the mods of the test client (fabric.mod.json of every jar), id -> name"""
import json, os, re, zipfile
d='/tmp/claude-0/s/227496826151/scratchpad/rft/dctest/build/run/client/mods/'; N={}
for f in sorted(os.listdir(d)):
    if not f.endswith('.jar'): continue
    try:
        z=zipfile.ZipFile(d+f); t=z.read('fabric.mod.json').decode('utf-8','replace'); j=json.loads(t,strict=False); N[j['id']]=(j.get('name') or j['id'],j.get('version'))
    except Exception as e: print('?',f,str(e)[:60])
json.dump(N,open('out/modnames.json','w'),ensure_ascii=False); print(len(N)); print(' | '.join(f'{k}={v[0]}' for k,v in N.items()))
