"""is there an ocean monument (prismarine, sea lanterns, wet sponge) in the sea of the claim? local coordinates only"""
import numpy as np
z=np.load('live.npz'); v=z['v']; s=[str(q) for q in z['s']]
for w in ('prismarine','sea_lantern','sponge','coral_block','bubble','magma','ship','spawner','chest'):
    ids=[i for i,q in enumerate(s) if w in q.split('[')[0]]
    if not ids: print(w,'none'); continue
    m=np.isin(v[:30],ids)           # y 32..61
    n=int(m.sum())
    if n:
        a=np.argwhere(m); print(w,n,'y',a[:,0].min()+32,a[:,0].max()+32,'z',a[:,1].min()-248,a[:,1].max()-248,'x',a[:,2].min()-272,a[:,2].max()-272)
    else: print(w,0)
