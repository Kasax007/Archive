"""lagoon2.py x0 x1 z0 z1 h : text map of a part of the sea (local coordinates): lowest thing above the sea within h blocks, and the depth of the water"""
import numpy as np, sys
x0,x1,z0,z1,h=map(int,sys.argv[1:6]); d=np.load('live.npz',allow_pickle=True); v=d['v']; s=np.array([str(q) for q in d['s']]); X0,Y0,Z0=-272,32,-248; SEA=62
nm=np.array([q.split('[')[0] for q in s]); air=np.isin(nm,['','minecraft:air','air','minecraft:cave_air']); water=np.char.startswith(nm,'minecraft:water')|(np.char.find(nm,'kelp')>=0)
sub=v[:,z0-Z0:z1-Z0,x0-X0:x1-X0]; w=water[sub[SEA-Y0]]; up=~air[sub[SEA+1-Y0:SEA+1+h-Y0]]; low=np.where(up.any(0),up.argmax(0)+1,0)
print('free columns: . | a digit = first thing above the sea at 10*digit..; # = no water at sea level'); print('      '+''.join('%-10d'%q for q in range(x0,x1,20)))
for a in range(0,z1-z0,2):
    r=''
    for b in range(0,x1-x0,2):
        W=w[a:a+2,b:b+2].all(); L=low[a:a+2,b:b+2]; L=L[L>0]; r+='#' if not W else '.' if not len(L) else str(min(9,int(L.min())//10))
    print('%5d '%(a+z0)+r)
dep=[]; 
for y in range(SEA-Y0,0,-1): dep.append(water[sub[y]])
dep=np.cumprod(np.array(dep),0).sum(0); print('water depth: min %d median %d max %d'%(dep[w].min(),np.median(dep[w]),dep[w].max()))
