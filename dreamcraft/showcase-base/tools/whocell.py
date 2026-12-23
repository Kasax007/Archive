"""whocell.py NPZ : do the creatures of d_life stand free in the design NPZ (their cell and the one above, ground below)?"""
import json,re,sys,math
import numpy as np
B='/tmp/claude-0/s/227496826151/scratchpad/base/'; sys.path.insert(0,B)
from bb import bb
z=np.load(sys.argv[1],allow_pickle=True); V=z['v']; S=[str(s) for s in z['s']]
g=lambda x,y,zz:S[V[y-32,zz+248,x+272]]
D=json.load(open(B+'out/d_life.diff.json'))['ents']; n=0
def solid(s):
    if s in('minecraft:air','minecraft:cave_air') or s.startswith(('minecraft:water','minecraft:light[')): return 0
    try: b=bb(s)
    except Exception: return -1
    return 0 if not b else (b[4] if len(b)>=6 else -1)
for t,x,y,zz,nb in D:
    if 'text_display' in t: continue
    X,Y,Z=math.floor(x),math.floor(y+.01),math.floor(zz); a,b,u=g(X,Y,Z),g(X,Y+1,Z),g(X,Y-1,Z); sa,sb=solid(a),solid(b)
    if sa not in(0,) and not(a.startswith(('minecraft:snow[','minecraft:lily')) or '_carpet' in a) or sb not in(0,) and t not in('minecraft:cat','raft:crab','minecraft:tropical_fish','naturalist:butterfly'):
        n+=1; print(t,(X,Y,Z),re.sub('.*CustomName:"([^"]*)".*',r'\1',nb) if 'CustomName' in nb else '','in',a[:60],sa,'above',b[:60],sb,'below',u[:40])
print('checked',len(D),'odd',n)
