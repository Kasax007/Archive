"""ctxlist.py : empty containers of the base with their surroundings (design coordinates) -> out/ctx.json"""
import numpy as np, json, re, collections, math, sys
b='/tmp/claude-0/s/227496826151/scratchpad/base/'
z=np.load(b+'d_home.npz',allow_pickle=True); s=[str(q) for q in z['s']]; v=z['v']; nm=[q.split('[')[0] for q in s]
K=json.load(open(b+'out/ct1.kinds.json')); R=json.load(open(b+'out/ct1.res.json')) if len(sys.argv)>1 else {}
CZ=dict(citadel=(60,-10),end=(212,-150),harvest=(30,185),tower=(-48,88),ember=(222,10),sakura=(-222,-20),tech=(186,165),villa=(-140,-50),market=(-98,-196),winter=(75,-185),hollow=(-78,192),wild=(-165,100),ship=(-30,-149),beacon=(133,-46),court=(60,40))
def zone(x,y,zz):
    if x<-90 and zz<-95 and y<110: return 'cove'
    if y<110: return 'below'
    return min(CZ,key=lambda k:math.hypot(x-CZ[k][0],zz-CZ[k][1]))
AIRISH=re.compile(r'(^|:)(air|cave_air|void_air|water)$'); BORING=re.compile(r'planks|bricks|stone$|slab|stairs|glass|log|carpet|concrete|terracotta|leaves|wool|lantern|light$|lamp|trapdoor|fence|wall$|pillar|dirt|grass|sand$|door|window|deepslate|quartz|chisel:|stoneworks:|rechiseled:|mcwpaths|curtain|beam|light_block|barrier|tile|andesite|diorite|granite|calcite|snow|ice$')
out=[]
for k,L in K.items():
    if R and not R.get(k,{}).get('n') and not R.get(k,{}).get('data'): continue
    for x,y,zz in L:
        c=collections.Counter()
        x0,x1,z0,z1=x-5,x+5,zz-5,zz+5
        sub=v[max(0,y-32-1):y-32+4, max(0,z0+248):z1+249, max(0,x0+272):x1+273]
        for i in np.unique(sub):
            n=nm[i]
            if AIRISH.search(n) or BORING.search(n): continue
            c[n]=int((sub==i).sum())
        out.append(dict(p=[x,y,zz],k=k,z=zone(x,y,zz),c=dict(c.most_common(40))))
json.dump(out,open(b+'out/ctx.json','w')); print(len(out)); print(collections.Counter((o['z']) for o in out).most_common())
