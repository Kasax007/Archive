import numpy as np, collections
d=np.load('live.npz',allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]
import re
crop=np.array([('age=' in q and any(k in q for k in('crop','wheat','carrots','potatoes','beetroots','rice','cabbage','tomato','onion','pineapple','corn','bush','stem','coffee','pepper'))) for q in s]); I=np.argwhere(crop[v]); print('crops',len(I))
c=collections.Counter(((int(x)-272)//24*24,(int(z)-248)//24*24) for y,z,x in I); print(sorted(c.items(),key=lambda q:-q[1])[:30])
near=[(int(x)-272,int(y)+32,int(z)-248,s[v[y,z,x]]) for y,z,x in I if (int(x)-272+196)**2+(int(z)-248+135)**2<90**2]; print('near the gulls',len(near),near[:6])
