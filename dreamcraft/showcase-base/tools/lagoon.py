"""lagoon.py : a coarse text map of the Coral Cove (local coordinates): what stands at and above the sea, to find room for something new"""
import numpy as np
d=np.load('live.npz',allow_pickle=True); v=d['v']; s=np.array([str(q) for q in d['s']]); print(v.shape,v.dtype,len(s))
X0,Y0,Z0=-272,32,-248
nm=np.array([q.split('[')[0] for q in s]); air=np.isin(nm,['','minecraft:air','air','minecraft:cave_air']); water=np.char.startswith(nm,'minecraft:water')
# sea level
sub=v[:, :, :][62-Y0:, -248-Z0:-88-Z0, -250-X0:-88-X0] if v.shape[0]<v.shape[1] else None
lev=[int(water[v[y-Y0,-240-Z0:-100-Z0,-240-X0:-100-X0]].sum()) for y in range(58,68)]; print('water cells per level 58..67',lev)
SEA=max(y for y in range(58,68) if water[v[y-Y0,-240-Z0:-100-Z0,-240-X0:-100-X0]].sum()>4000); print('sea',SEA)
top=np.zeros((160,162),int); col=v[SEA+1-Y0:SEA+30-Y0,-248-Z0:-88-Z0,-250-X0:-88-X0]; solid=~air[col]&~water[col]
sea=water[v[SEA-Y0,-248-Z0:-88-Z0,-250-X0:-88-X0]]
print('columns: x from -250, one letter = 3 blocks; . = open water, ~ = water with something above, # = land or building')
for a in range(0,160,3):
    r=''
    for b in range(0,162,3):
        w=sea[a:a+3,b:b+3].all(); o=solid[:,a:a+3,b:b+3].any(); r+='.' if w and not o else '~' if w else '#' if o or not sea[a:a+3,b:b+3].any() else ':'
    print('%5d '%(a-248)+r)
