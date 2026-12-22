"""spots.py R x,z,rad [...]: flat free round places of radius R near points of the saved base"""
import sys, numpy as np, kit
from kit import *
d=np.load('../full.npz',allow_pickle=True); v=d['v']; s=[str(q) for q in d['s']]
SOFT=('air','short_grass','tall_grass','fern','large_fern','snow','dandelion','poppy','moss_carpet','pink_petals','azure_bluet','cornflower','allium','oxeye_daisy','lily_of_the_valley','dead_bush','bush','firefly_bush','leaf_litter','wildflowers','crimson_roots','warped_roots','nether_sprouts','blue_orchid','red_mushroom','brown_mushroom')
def soft(q):
    n=q.split('[')[0].split(':')[-1]; b=B.get(q.split('[')[0]) or {}
    return n in SOFT or 'tulip' in n or (not b.get('solid',True) and not b.get('full') and n not in('water','lava') and 'lantern' not in n and 'fence' not in n)
free=np.array([soft(q) for q in s]); leaf=np.array(['leaves' in q for q in s]); full=np.array([bool((B.get(q.split('[')[0]) or {}).get('full')) and 'leaves' not in q and 'log' not in q for q in s])
R=float(sys.argv[1]); r=int(R+.99); D=[(a,b) for a in range(-r,r+1) for b in range(-r,r+1) if a*a+b*b<=(R+.3)**2]
for q in sys.argv[2:]:
    cx,cz,rad,y0,y1=[int(k) for k in q.split(',')]; g=v[y0-Y0:y1-Y0+1,cz-rad-r+HZ:cz+rad+r+1+HZ,cx-rad-r+HX:cx+rad+r+1+HX]; F=full[g]; n=F.shape[0]
    top=n-1-np.argmax(F[::-1],0); top=np.where(F.any(0),top,-99)
    # free space above the ground (7 high), leaves count half
    H=np.zeros(top.shape,int); L=np.zeros(top.shape,int)
    for z in range(top.shape[0]):
        for x in range(top.shape[1]):
            t=top[z,x]
            if t<0: H[z,x]=99; continue
            c=g[t+1:t+9,z,x]; H[z,x]=(~(free[c]|leaf[c])).sum(); L[z,x]=leaf[c].sum()
    out=[]
    for z in range(r,top.shape[0]-r):
        for x in range(r,top.shape[1]-r):
            T=[top[z+b,x+a] for a,b in D]
            if min(T)<0: continue
            sp=max(T)-min(T); h=sum(H[z+b,x+a] for a,b in D); l=sum(L[z+b,x+a] for a,b in D); X,Z=x-r+cx-rad,z-r+cz-rad
            out.append((sp*3+h*4+l*.25+np.hypot(X-cx,Z-cz)*.12,X,int(np.median(T))+y0,Z,sp,h,l))
    out.sort(); pick=[]
    for o in out:
        if all(abs(o[1]-p[1])+abs(o[3]-p[3])>R*1.5 for p in pick): pick.append(o)
        if len(pick)>=4: break
    print(q,[f'({o[1]},{o[2]},{o[3]}) spread{o[4]} blocked{o[5]} leaves{o[6]}' for o in pick])
