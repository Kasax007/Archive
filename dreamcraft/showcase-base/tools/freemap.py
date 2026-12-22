"""freemap.py x0,z0,x1,z1 y0 y1 [step] : where is open ground?  '.' free above natural ground, letters = what stands there (local coordinates)"""
import sys,json,numpy as np
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; d=np.load(BASE+'full.npz',allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]
x0,z0,x1,z1=map(int,sys.argv[1].split(',')); y0,y1=int(sys.argv[2]),int(sys.argv[3]); st=int(sys.argv[4]) if len(sys.argv)>4 else 1
AIR=('air','cave_air','void_air','light'); PL=('grass','fern','flower','dandelion','poppy','daisy','bush','petals','azure','allium','tulip','cornflower','orchid','lily','leaf_litter','clover','wildflowers','sprouts','snow')
def nm(x,y,z): return S[V[y-32,z+248,x+272]].split('[')[0].split(':')[-1] or 'air'
print('      '+''.join(str(abs(x)//100%10) for x in range(x0,x1+1,st))); print('      '+''.join(str(abs(x)//10%10) for x in range(x0,x1+1,st))); print('      '+''.join(str(abs(x)%10) for x in range(x0,x1+1,st)))
for z in range(z0,z1+1,st):
    r=''
    for x in range(x0,x1+1,st):
        top=None
        for y in range(y1,y0-1,-1):
            n=nm(x,y,z)
            if n in AIR or any(n==p or n.endswith(p) for p in PL): continue
            top=(y,n); break
        r+=' ' if top is None else ('.' if any(k in top[1] for k in('grass_block','dirt','moss','podzol','path')) else 'L' if 'leaves' in top[1] else '#' if 'concrete' in top[1] or 'glass' in top[1] else 'o')
    print(f'{z:5d} '+r)
