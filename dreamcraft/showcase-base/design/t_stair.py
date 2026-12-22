import sys, numpy as np
import kit, terrain, main
from kit import *
terrain.load(); kit.TER=kit.V.copy(); before=kit.V[:,197:235,180:205].copy()
main.homestair()
# picture of the stair from above, level by level; and walk check: from the island to the islet
X0,X1,Z0,Z1=-86,-73,-34,-13
AIRN={'air','cave_air','void_air'}
def solid(x,y,z): i=get(x,y,z); return i!=0 and name(i) not in AIRN and not any(q in name(i) for q in('lantern','grass','fern','dandelion','poppy','carpet','vine'))
def h(x,y,z):   # height of the walk surface in cell y or None
    i=get(x,y,z)
    if not solid(x,y,z): return None
    s=kit.S[i]; return y+.5 if 'slab' in s and 'type=bottom' in s else y+1.5 if 'fence' in s else y+1
from collections import deque
free=lambda x,f,z: not any(solid(x,v,z) and (h(x,v,z) or 0)>f+.01 for v in range(int(np.floor(f)),int(np.floor(f+1.79))+1))
def stand(x,z,lo,hi):
    r=[]
    for y in range(int(lo)-1,int(hi)+2):
        t=h(x,y,z)
        if t is not None and lo<=t<=hi and free(x,t,z): r.append(t)
    return r
a,g,c=[int(v) for v in sys.argv[1:4]] if len(sys.argv)>3 else (-80,135,-30)
start=(a,c); S0=stand(a,c,g-1,g+2); print('start',S0); Q=deque([(a,c,S0[0])]); seen={(a,c,S0[0])}; best=S0[0]; goal=False; jumps=0
while Q:
    x,z,f=Q.popleft(); best=max(best,f)
    if f>=170.9 and z>=-16: goal=True
    for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
        X,Z=x+dx,z+dz
        if not(X0-4<=X<=X1+4 and Z0<=Z<=Z1+3): continue
        for t in stand(X,Z,f-1.05,f+.61):     # steps of up to 0.6 without a jump
            if (X,Z,t) not in seen: seen.add((X,Z,t)); Q.append((X,Z,t))
print('walk without a jump: reaches the islet',goal,'highest',best,'places',len(seen))
for y in(136,137,138,139,169,170):
    print('y',y)
    for z in range(-32,-13): print(f'{z:4d} '+''.join('.' if get(x,y,z)==0 else {'spruce_planks':'P','spruce_slab':'s','spruce_stairs':'S','stripped_dark_oak_log':'C','spruce_fence':'f','lantern':'*'}.get(name(get(x,y,z)),'#') for x in range(-87,-72)))
