"""ctxtech.py : for every empty container the direct neighbours that look like technology (6 sides) -> out/ctx.tech.json"""
import numpy as np, json, re, collections
b='/tmp/claude-0/s/227496826151/scratchpad/base/'
z=np.load(b+'d_home.npz',allow_pickle=True); s=[str(q) for q in z['s']]; v=z['v']
K=json.load(open(b+'out/ct1.kinds.json'))
T=re.compile(r'hopper|cable|connector|pipe|conveyor|proxy|interface|chute|dropper|dispenser|comparator|observer|repeater|redstone|matter_|quarry|crusher|pulver|generator|machine|farm|collector|terminal|trim|toms_storage|storagedrawers|techreborn|energizedpower|rftools|copperhopper|easy_mob|minecart|rail|piston|crafter|furnace|item_transport|charger|trash|lever|button')
OK=re.compile(r'button_module|farmersdelight|farmland|farmingfor|_rail(ing)?$|railing|trapdoor')
out={}; C=collections.Counter()
for k,L in K.items():
    for x,y,zz in L:
        n=[]
        for d,(a,c,e) in dict(up=(0,1,0),down=(0,-1,0),north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0)).items():
            q=s[v[y+c-32,zz+e+248,x+a+272]].split('[')[0]
            if T.search(q) and not OK.search(q): n.append(d+' '+q)
        if n: out[f'{x},{y},{zz}']=n; C[k]+=1
json.dump(out,open(b+'out/ctx.tech.json','w')); print(len(out)); print(C.most_common(60))
st=collections.Counter()
for x,y,zz in K.get('minecraft:chiseled_bookshelf',[]): st[s[v[y-32,zz+248,x+272]]]+=1
print(st.most_common(8))
for k in('minecraft:lectern','minecraft:brewing_stand'):
    st=collections.Counter(s[v[y-32,zz+248,x+272]] for x,y,zz in K.get(k,[])); print(st.most_common(8))
for k in ('minecraft:barrel','raft:wooden_crate','raft:treasure_chest','minecraft:chest','raft:wicker_basket'):
    for x,y,zz in K.get(k,[]):
        if f'{x},{y},{zz}' in out: print(k,(x,y,zz),out[f'{x},{y},{zz}'])
