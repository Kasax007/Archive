"""cover.py: which mods and which blocks of the quest book the base shows"""
import json, re, os, collections, sys, numpy as np, pickle, glob
BASE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d=np.load(BASE+'/full.npz',allow_pickle=True); v=d['v']; S=[str(q) for q in d['s']]; c=np.bincount(v.ravel(),minlength=len(S))
t=np.load(BASE+'/terrain/all.npz',allow_pickle=True); ts=[str(x) for x in t['s']]
used=collections.Counter()
for q,n in zip(S,c):
    if q and n: b=q.split('[')[0]; used[b if ':' in b else 'minecraft:'+b]+=int(n)
B={}
for l in open(BASE+'/blocks.jsonl'): o=json.loads(l); B[o['id']]=o
ns=collections.Counter(b.split(':')[0] for b in B); un=collections.Counter(b.split(':')[0] for b in used)
p=pickle.load(open(BASE+'/full.pkl','rb')); T=' '.join(p['BE'].values())+' '.join(str(e) for e in p['ENT']); ids=set(re.findall(r'[a-z0-9_]+:[a-z0-9_/]+',T))
print('mods with blocks',len(ns),'shown',sum(1 for n in ns if un[n]),'different blocks',len(used))
print('NOT shown:',[(n,k) for n,k in ns.most_common() if not un[n]])
Q=''.join(open(f).read() for f in glob.glob('/tmp/claude-0/s/227496826151/scratchpad/p1/wt/pack/overrides/config/questsicons/quests/chapters/*.snbt'))
q=set(re.findall(r'[a-z0-9_]+:[a-z0-9_/]+',Q)); qb={i for i in q if i in B}; mis=sorted(i for i in qb if i not in used)
print('blocks named in the quest book',len(qb),'in the base',len(qb)-len(mis)); print('missing',len(mis)); g=collections.defaultdict(list)
for i in mis: g[i.split(':')[0]].append(i.split(':')[1]+('*' if i in ids else ''))
for k,l in sorted(g.items(),key=lambda a:-len(a[1])): print(' ',k,len(l),' '.join(l))
json.dump(mis,open('/dev/shm/miss.json','w'))
