"""colors.json: average colour and roughness of the side texture of every full cube block, and whether stairs/slab/wall exist"""
import json, numpy as np, models as m, sys
B=m.load_blocks(); out={}
fam={}
for i in B:
    ns,n=i.split(':')
    for suf in('_stairs','_slab','_wall'):
        if n.endswith(suf): fam.setdefault(ns+':'+n[:-len(suf)],set()).add(suf[1:])
for i,o in B.items():
    if not o.get('full'): continue
    try: E=m.resolve(i+('['+o['d']+']' if o['d'] else ''))
    except Exception as e: continue
    if not E or E[0]['f']!=(0,0,0) or E[0]['t']!=(16,16,16): continue
    f=E[0]['faces'].get('north') or E[0]['faces'].get('up') or next(iter(E[0]['faces'].values()),None)
    if not f: continue
    im=m.T.img[f[0]].astype(float); a=im[...,3]>128
    if a.mean()<.95: continue
    t=np.array(f[3]); c=im[...,:3][a]*t; mu=c.mean(0); 
    ns,n=i.split(':'); k={i,ns+':'+n.rstrip('s'),i.replace('_block',''),i.replace('_planks',''),i.replace('bricks','brick'),i.replace('tiles','tile')}
    fs=set().union(*[fam.get(q,set()) for q in k])
    out[i]=dict(c=[round(float(v)) for v in mu],s=round(float(c.std(0).mean()),1),f=''.join(sorted(x[1] if x!='wall' else 'w' for x in fs)))
json.dump(out,open('colors.json','w')); print(len(out))
