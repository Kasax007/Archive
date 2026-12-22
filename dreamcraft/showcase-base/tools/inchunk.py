"""inchunk.py x0 z0 : the working blocks of the design inside one chunk (local corner)"""
import sys,pickle,collections
import numpy as np
sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/base')
import exp
x0,z0=int(sys.argv[1]),int(sys.argv[2])
import json
B={}
for l in open('/tmp/claude-0/s/227496826151/scratchpad/base/blocks.jsonl'):
    d=json.loads(l); B[d['id']]=d
z=np.load('/tmp/claude-0/s/227496826151/scratchpad/base/full.npz',allow_pickle=True); print(z.files)
V=z[z.files[0]] if 'V' not in z.files else z['V']; P=z['P'] if 'P' in z.files else z[z.files[1]]
c=collections.Counter()
for x in range(x0,x0+16):
    for zz in range(z0,z0+16):
        if not(-272<=x<=271 and -248<=zz<=247): continue
        col=V[:,zz+248,x+272]
        for y in np.nonzero(col)[0]:
            s=str(P[col[y]]); n=s.split('[')[0]; n=n if ':' in n else 'minecraft:'+n
            if B.get(n,{}).get('be'): c[n]+=1
for k,v in c.most_common(): print(v,k,B[k]['be'])
