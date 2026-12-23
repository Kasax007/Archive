"""bsprops.py ns:name ... : block state properties and values as the mods' blockstate files name them (reads the jars only)"""
import sys, re, json, glob, zipfile, collections
J=glob.glob('/tmp/claude-0/s/227496826151/scratchpad/rft/dctest/build/run/client/mods/*.jar'); W=collections.defaultdict(list)
for a in sys.argv[1:]: ns,n=a.split(':'); W[ns].append(n)
for j in J:
    try: z=zipfile.ZipFile(j)
    except Exception: continue
    N=set(z.namelist())
    for ns in list(W):
        for n in W[ns]:
            p=f'assets/{ns}/blockstates/{n}.json'
            if p not in N: continue
            d=json.loads(z.read(p)); P=collections.defaultdict(set)
            for k in d.get('variants',{}):
                for q in k.split(','):
                    if '=' in q: a,b=q.split('=',1); P[a].add(b)
            def walk(w):
                if isinstance(w,dict):
                    for a,b in w.items():
                        if a in('OR','AND'): [walk(q) for q in b]
                        else:
                            for q in str(b).split('|'): P[a].add(q.lower() if q in('True','False') else q)
            for m in d.get('multipart',[]): walk(m.get('when',{}))
            print(f'{ns}:{n}', {a:sorted(b) for a,b in P.items()} or '-')
