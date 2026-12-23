"""lifeprobe.py: which floors and waters the isles have (local coordinates)"""
import json, collections, time, sys
import numpy as np, kit
from kit import *
t=time.time(); d=np.load('../live.npz',allow_pickle=True); S=[str(q) for q in d['s']]; v=d['v']; print(v.shape,len(S),round(time.time()-t,1))
nm=[s.split('[')[0] for s in S]; air=np.array([n in('minecraft:air','minecraft:cave_air','minecraft:void_air') for n in nm]); soft_=np.array([air[i] or n.split(':')[1] in('short_grass','fern','tall_grass','snow','light','moss_carpet','pink_petals','leaf_litter','wildflowers','dandelion','poppy','azure_bluet','oxeye_daisy','cornflower','allium','white_tulip','red_tulip','pink_tulip','orange_tulip','lily_of_the_valley','blue_orchid') for i,n in enumerate(nm)])
wat=np.array([n=='minecraft:water' or 'waterlogged=true' in s for n,s in zip(nm,S)])
G=np.array([n.split(':')[1] in('grass_block','moss_block','podzol','mycelium','coarse_dirt','sand','red_sand','snow_block','dirt_path','gravel','end_stone','rooted_dirt','mud','packed_mud','pale_moss_block','stone_bricks') or 'nylium' in n or 'end_m' in n or 'moss' in n.split(':')[1] and 'carpet' not in n for n in nm])
P={'Citadel':(60,-10,75),'End':(212,-150,60),'Harvest':(40,178,75),'Tower':(-48,88,45),'Ember':(222,10,60),'Sakura':(-222,-20,55),'Tech':(186,165,70),'Villa':(-140,-50,45),'Village':(-98,-196,60),'Winter':(75,-185,60),'Hollow':(-74,192,60),'Cove':(-165,-165,60),'Wild':(-165,60,60),'WildS':(-172,168,50),'Beacon':(133,-46,45),'Airship':(-30,-149,35)}
for k,(cx,cz,r) in P.items():
    x0,x1,z0,z1=max(cx-r+HX,0),min(cx+r+HX,v.shape[2]-1),max(cz-r+HZ,0),min(cz+r+HZ,v.shape[1]-1)
    w=v[:,z0:z1+1,x0:x1+1]; g=G[w]; s=soft_[w]; ok=np.zeros_like(g); ok[:-2]=g[:-2]&s[1:-1]&s[2:]
    c=collections.Counter(); ys=collections.Counter()
    for y in range(ok.shape[0]):
        n=int(ok[y].sum())
        if n>25: ys[y+Y0]=n; c.update(nm[i].split(':')[1] for i in w[y][ok[y]])
    W=wat[w]; wy={y+Y0:int(W[y].sum()) for y in range(W.shape[0]) if W[y].sum()>12}
    print(k,'floors',[(y,n) for y,n in ys.most_common(7)],[a for a in c.most_common(6)],'| water',list(wy.items())[-10:])
print(round(time.time()-t,1))
