import time
from kit import *
import terrain
t=time.time(); terrain.load(); 
import kit
shot('../pics/nat_a.png',cam=(-90,262,60),look=(-172,172,112),box=(-240,100,15,-60,260,215),size=(1300,900),fov=70)
import numpy as np
g=G(-240,140,20,-100,215,210); u,c=np.unique(g.v,return_counts=True); o=np.argsort(-c)[:60]; print([(S[u[i]].split('[')[0].replace('minecraft:',''),int(c[i])) for i in o])
# height map every 8 blocks
for z in range(28,200,8):
    print(z,' '.join(f"{(surf(x,z,140,260) or 0):3d}" for x in range(-220,-116,8)))
print(round(time.time()-t,1))
