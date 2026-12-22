"""t_sky.py OUT.npz: only the hanging stairs, on the finished design without the old bridges there (test only)"""
import sys, pickle, math, numpy as np, kit
sys.path.insert(0,'..')
from kit import *
d=np.load('../full.npz',allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]; kit.TER=kit.V.copy(); import main; main.kit=kit
for x0,x1,y0,y1,z0,z1,w in((-40,-20,138,176,176,193,'deepslate|oak|cobble|soul'),(-134,-104,172,198,170,193,'spruce_slab|rope|stripped_dark'),(-13,33,176,202,-186,-147,'spruce_slab|rope|stripped_dark')):
    import re
    for x in range(x0,x1+1):
        for z in range(z0,z1+1):
            for y in range(y0,y1+1):
                i=get(x,y,z)
                if i and re.search(w,name(i)) and not(x<=-10 and z>=-153 and y>=198 and z<0): put1(x,y,z,'air')
s=open('main.py').read(); i=s.index('    skystair(-30'); j=s.index('    homestair()\ndef jungle'); import textwrap
exec(textwrap.dedent(s[i:j]),main.__dict__)
import walk, d_feet; walk.init(kit.V,kit.S)
for n,a,b in(('hallow -> farm',(-44,173,190),(-19,147,186)),('hallow -> wild',(-100,172,190),(-137,195,180)),('winter -> ship',(36,176,-186),(-14,200,-147))):
    f=lambda p:next(h for h,_,_ in walk.floors(p[0],p[2],p[1]-2.1,p[1]+2.1)); print(n,walk.way((a[0],a[2],f(a)),(b[0],b[2],f(b))) if 0 else d_feet.net((a[0],f(a),a[2]),(min(a[0],b[0])-25,max(a[0],b[0])+25,min(a[2],b[2])-25,max(a[2],b[2])+25))[0].get((b[0],b[2],f(b))))
np.savez_compressed(sys.argv[1],v=kit.V,s=np.array(kit.S))
