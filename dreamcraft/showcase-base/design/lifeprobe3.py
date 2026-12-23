import numpy as np, kit, sys
from kit import *
d=np.load('../live.npz',allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]
def col(x,z,y0,y1): return [(y,kit.S[get(x,y,z)].replace('minecraft:','')[:46]) for y in range(y0,y1+1) if get(x,y,z)]
print('tea',col(-221,2,166,174)); print('tea2',col(-219,1,166,174)); print('light',col(-118,-173,64,76)); print('light2',col(-116,-172,64,76)); print('bar',col(-182,-121,63,72)); print('lib',col(88,-31,163,172)); print('tower',col(-48,84,183,196)); print('villa',col(-142,-46,170,178)); print('forge',col(211,18,140,150)); print('tavern',col(34,152,144,154)); print('dome',col(188,150,148,156)); print('air',col(-22,-150,190,198)); print('air2',col(-24,-150,190,198)); print('sakura gardener',col(-200,-20,165,175))
