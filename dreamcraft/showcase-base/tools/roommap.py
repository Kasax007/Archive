"""roommap.py NPZ 'x0..x1,z0..z1,y[;layers]' ... : floor plans of rooms, one plan per layer (default 3), with a legend (local coordinates)"""
import sys, re, numpy as np, walk
walk.load(sys.argv[1]); V=walk.V; S=walk.S; SH=walk.SH
for a in sys.argv[2:]:
    q,_,n=a.partition(';'); n=int(n or 3); m=re.match(r'(-?\d+)\.\.(-?\d+),(-?\d+)\.\.(-?\d+),(-?\d+)',q); x0,x1,z0,z1,y=map(int,m.groups()); L={}; sym=iter('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789@$%&*+=?!')
    print(f'=== x {x0}..{x1} z {z0}..{z1} y {y}'); rows=[[] for _ in range(z0,z1+1)]
    for k in range(-1,n):
        for j,z in enumerate(range(z0,z1+1)):
            r=''
            for x in range(x0,x1+1):
                i=V[y+k-32,z+248,x+272]; s=S[i] if i else ''; b=s.split('[')[0].split(':')[-1]
                if not s or b in('air','cave_air'): c='.'
                else:
                    if s not in L: L[s]=next(sym,'~')
                    c=L[s]
                r+=c
            rows[j].append(r)
    print('     '+'   '.join(f'y {y+k}'.ljust(x1-x0+1) for k in range(-1,n)))
    for j,r in enumerate(rows): print(f'{z0+j:5d} '+'   '.join(r))
    print('   ',' | '.join(f'{c} {s}' for s,c in L.items())[:2600])
