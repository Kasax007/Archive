"""mobsum.py LOG: hostile mobs per site of the night walk, those above the sea one by one (local coordinates)"""
import re, sys, collections
S=['court','works','deep','forge','tech','grid','farm','village','villa','sakura','beach','end','x1','x2','x3','x4']; n=0
for l in open(sys.argv[1],errors='replace'):
    if '/dcbase mobs' not in l or 'MONSTERS' not in l: continue
    q=re.findall(r'(\w+)@(-?\d+)/(-?\d+)/(-?\d+):b(\d+)s(\d+)',l); hi=[m for m in q if int(m[2])>=63 and -272<=int(m[1])<=271 and -248<=int(m[3])<=247]
    print(n,'counted',len(q),'| above the sea inside the claim:',' '.join(f'{a}@{x}/{y}/{z}:b{b}s{s}' for a,x,y,z,b,s in hi) or '-'); n+=1
