"""t_tower.py wizard|light|library: builds that part alone on the terrain and walks up its stairs (test only)"""
import sys, time, numpy as np
sys.path.insert(0,'..')
import kit, terrain, walk, t_floors
from kit import *
t=time.time(); terrain.load(); kit.TER=kit.V.copy(); q=sys.argv[1]
if q=='wizard': import d_magic; d_magic.build(False) if 'load' in d_magic.build.__code__.co_varnames else d_magic.build()
if q=='light': import d_beach; [fill(-118+a,60,-172+b,-118+a,66,-172+b,'stone') for a in range(-10,11) for b in range(-10,11)]; d_beach.lighthouse(-118,-172,66); d_beach.windwatch(-118,-172,66)
if q=='library': import d_citadel, d_inside; d_citadel.build(); d_inside.build()
print('built in',round(time.time()-t,1),'unknown',list(kit.UNKNOWN)[:9]); walk.init(kit.V,kit.S)
if q=='wizard': b=t_floors.show('wizard',(-48,188,86),(-64,180,66,-32,240,104),(188,196,204,212,220,227),(-48,85),8)
if q=='light': b=t_floors.show('lighthouse',(-118,68,-165),(-128,60,-182,-108,110,-160),(68,101),(-118,-172),7)
if q=='library': b=t_floors.show('library',(80,166,-25),(70,160,-38,93,185,-22),(166,175),(82,-30),14)
if len(sys.argv)>2: np.savez_compressed(sys.argv[2],v=kit.V,s=np.array(kit.S))
