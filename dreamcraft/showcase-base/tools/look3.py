"""look3.py NPZ x0,x1,y,z0,z1 …: floor plans of the design as letters (local coordinates), with a legend"""
import sys,numpy as np,re
d=np.load(sys.argv[1],allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]
L='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+*#%&$§!?/=<>~^'
for a in sys.argv[2:]:
    x0,x1,y,z0,z1=(int(t) for t in a.split(',')); m={0:'.'}; print('y',y,'x',x0,'..',x1)
    for z in range(z0,z1+1):
        r=''
        for x in range(x0,x1+1):
            i=int(v[y-32,z+248,x+272])
            if i not in m: m[i]=L[(len(m)-1)%len(L)]
            r+=m[i]
        print('%5d %s'%(z,r))
    print('   ',' '.join(f'{c}={s[i].replace("minecraft:","")[:60]}' for i,c in m.items() if i))
