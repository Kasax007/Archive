"""machlist.py DESIGN.npz : every machine of the design with its places (local coordinates)"""
import numpy as np, collections, re, sys
z=np.load(sys.argv[1],allow_pickle=True); v=z['v']; s=[str(q) for q in z['s']]
W=re.compile(r'techreborn:.*(generator|turbine|_su(\[|$)|solar|lightning|water_mill|wind_mill|greenhouse|grinder|furnace|extractor|compressor|electrolyzer|centrifuge|chamber|freezer|tower|sawmill|assembling|chemical|controller|alloy|recycler|rolling|scrap|player_detector|adjustable|matter|fishing|iron_)|energizedpower:.*|raft:.*(solar|battery|turbine|generator|compressor|pump|purifier|desal|net)|rftools.*:.*|minecraft:hopper|lootr:.*|ironfurnaces:.*|quarryplus:.*|farmersdelight:.*(stove|pot|skillet)|cookingforblockheads:.*')
N=re.compile(r'cable|belt|dimensional|_ore|casing|storage_block|_wall|_slab|_stairs|fence|glass|_block$|iron_ingot')
ok=np.array([bool(W.match(q)) and not N.search(q.split('[')[0]) for q in s]); C=collections.defaultdict(list)
for y,zz,x in np.argwhere(ok[v]): C[s[v[y,zz,x]].split('[')[0]].append((int(x)-272,int(y)+32,int(zz)-248))
for n,p in sorted(C.items(),key=lambda q:-len(q[1])): print(len(p),n,p[:6] if len(p)<9 else p[:2])
