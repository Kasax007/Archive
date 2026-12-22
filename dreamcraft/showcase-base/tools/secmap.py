"""secmap.py NPZ x0 x1 z0 z1 y [y ...]: horizontal sections as text; letters are explained below each"""
import sys, string, numpy as np
d=np.load(sys.argv[1],allow_pickle=True); V=d['v']; S=[str(s) for s in d['s']]; x0,x1,z0,z1=[int(v) for v in sys.argv[2:6]]
for y in [int(v) for v in sys.argv[6:]]:
    n={}; L=string.ascii_letters+string.digits+'#$%&@+=?!'; print('y',y,'x',x0,'..',x1)
    for z in range(z0,z1+1):
        r=''
        for x in range(x0,x1+1):
            s=S[V[y-32,z+248,x+272]].split(':')[1]; b=s.split('[')[0]
            if b in('air','cave_air','void_air'): r+=' .'; continue
            b+=(' '+s.split('type=')[1][:3]) if 'slab' in b and 'type=' in s else ''
            n.setdefault(b,L[len(n)%len(L)]); r+=' '+n[b]
        print(f'{z:5d}{r}')
    print('   '+', '.join(f'{v}={k}' for k,v in n.items()))
