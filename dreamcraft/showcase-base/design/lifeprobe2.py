import numpy as np, kit, collections, math
from kit import *
d=np.load('../live.npz',allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]
import d_life
air,full,wat=d_life._cls()
la=np.array([s.startswith('minecraft:lava') for s in kit.S]); L=np.argwhere(la[kit.V]); print('lava cells',len(L)); c=collections.Counter((int(y)+Y0) for y,z,x in L); print(c.most_common(12))
top=[(int(x)-HX,int(y)+Y0,int(z)-HZ) for y,z,x in L if kit.V[y+1,z,x]==0]; print('top',len(top)); cc=collections.Counter((x//10*10,y,z//10*10) for x,y,z in top); print(cc.most_common(12))
print(collections.Counter(kit.S[kit.V[y,z,x]] for y,z,x in L).most_common(5))
# free rectangles in the snow
ok=np.zeros((SZ,SX),int)
for x in range(30,122):
    for z in range(-240,-134):
        col=kit.V[:,z+HZ,x+HX]
        for y in range(173,179):
            if full[col[y-Y0]] and 'snow_block' in kit.S[col[y-Y0]] and all(air[col[y-Y0+k]] or 'snow[' in kit.S[col[y-Y0+k]] for k in range(1,5)): ok[z+HZ,x+HX]=y; break
for W,D in((11,8),(10,7),(9,7),(8,7),(8,6),(7,6)):
    P=[]
    for x in range(30,122-W):
        for z in range(-240,-134-D):
            a=ok[z+HZ:z+HZ+D,x+HX:x+HX+W]
            if a.min()>0 and a.max()-a.min()<=0: P.append((x,z,int(a.min())))
    print(W,D,len(P),P[:6],P[-3:])
