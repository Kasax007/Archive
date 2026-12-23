"""merge.py REGION REGION2 REGION3 STORAGE: puts the real blocks of the live world (copies made by `function base:scan`) into the terrain the design stands on.
REGION, REGION2: region files with the copies (30.30 and 30.32), REGION3: the one with the copies of unexpected boxes (32.30), STORAGE: command storage file with the numbers of the boxes that should have been empty.
Writes terrain/live.npz (same form as all.npz) and terrain/keep.json (what players have built: never to be overwritten).  Local coordinates only."""
import collections, gzip, json, re, sys
import numpy as np
import nbtio
from exp import BASE
from scanread import read, val, RX, RZ
from mkscan import slot
AIRS=('air','cave_air','void_air')
# the ground itself: trees, moss, ore veins, crystal caves and the cracks in old bricks come out a little different in every world, so a difference between two of these is no building either
# (outside the owner's own island, where everything stays as it is; bricks only below the sea, where the old ruins lie; logs only on the wild isle)
GROUND=re.compile(r'^(minecraft:|techreborn:|mythicupgrades:|betterarcheology:)?(stone|deepslate|granite|diorite|andesite|tuff|calcite|smooth_basalt|moss_block|dirt|coarse_dirt|rooted_dirt|podzol|grass_block|mud|packed_mud|clay|sand|sandstone|gravel|magma_block|obsidian|water|lava|air|.*_ore|raw_.*_block|cave_vines.*|.*crystal.*|amethyst_.*|budding_.*|pointed_dripstone|dripstone_block|spore_blossom|hanging_roots|.*dripleaf.*|.*azalea.*|cocoa|melon|glow_lichen|short_grass|.*flowers?|dandelion|kelp|kelp_plant|seagrass|tall_seagrass)$')
RUIN=re.compile(r'^(minecraft:)?((mossy_|cracked_|infested_|chiseled_)*stone_bricks?(_stairs|_slab|_wall)?|infested_.*|cobblestone|mossy_cobblestone|fire|wall_torch|torch|cobweb|iron_bars|.*prismarine.*|sea_lantern|iron_chain|chain)$')
WOOD=re.compile(r'^(minecraft:)?((jungle|acacia|azalea|oak)_(log|wood|leaves)|vine|bee_nest|bamboo)$')
def ground(x,y,z,q):
    if -104<=x<=-58 and -60<=z<=-14 and 110<=y<=175: return False
    return bool(GROUND.match(q) or y<64 and RUIN.match(q) or x<=-116 and z>=30 and WOOD.match(q))
# what grows, falls or flows by itself: a difference here is no building
NAT=re.compile(r'(^|_)(leaves|grass|fern|wildflowers|flowers?|petals|vine|vines|lichen|roots|sapling|seagrass|kelp|kelp_plant|bush|bubble_column|snow|ice|mushroom|cane|bamboo|bamboo_sapling|cactus|coral|coral_fan|pickle|dripstone|amethyst_bud|cluster|moss_carpet|litter|propagule|cocoa|melon|pumpkin|azalea|dripleaf|dripleaf_stem|blossom|egg|starfish|seashell|shell|pebble|pebbles|twig|twigs|stick|sticks|berry_bush|tulip|orchid|allium|bluet|daisy|poppy|dandelion|sunflower|lilac|peony|cornflower|lily|lily_pad|rose|rosebush|plant|clover|firefly_bush|cobweb|spawner)$')
SOFT=('minecraft:water','minecraft:lava','minecraft:dirt','minecraft:grass_block','minecraft:sand','minecraft:gravel')
def ident(q): return q.split('[')[0]
def norm(q):
    n=ident(q); return 'air' if n.split(':')[-1] in AIRS else n
def hits(f):
    if not f: return []
    b=open(f,'rb').read(); b=gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b; r=nbtio.loads(b); r=val(r[1] if isinstance(r,tuple) else r)
    def walk(q):
        q=val(q)
        if isinstance(q,dict):
            for k,v in q.items():
                if k=='hits': return [int(val(a)) for a in val(v)]
                w=walk(v)
                if w is not None: return w
        return None
    return walk(r) or []
def main(region,region2,region3,storage=None):
    V,S,BE=read(region); VOL={(0,0):V}; mx={q:i for i,q in enumerate(S)}
    for key,f in(((0,2),region2),((2,0),region3)):
        V2,S2,BE2=read(f); BE.update(BE2)
        for q in S2:
            if q not in mx: mx[q]=len(S); S.append(q)
        VOL[key]=np.array([mx[q] for q in S2],np.uint16)[V2]
    t=np.load(BASE+'/terrain/all.npz',allow_pickle=True); T=t['v'].astype(np.int32); names=[str(q) for q in t['s']]; ix={q:i for i,q in enumerate(names)}; AIR=next(q for q in names if norm(q)=='air'); J=json.load(open(BASE+'/scan.json')); L=T.copy()
    H=hits(storage); B=[(b,p) for b,p in J['C']]+[(J['E'][a],slot(k)) for k,a in enumerate(H)]
    m=[]
    for q in S:
        q=AIR if norm(q)=='air' else q
        if q not in ix: ix[q]=len(names); names.append(q)
        m.append(ix[q])
    m=np.array(m); nn=np.array([norm(q) if q else 'air' for q in names],object); u=np.unique(nn,return_inverse=True)[1].astype(np.int32); seen=np.zeros(T.shape,bool); empty=[]
    for b,p in B:
        x0,y0,z0,x1,y1,z1=b; i,k=(p[0]-RX)//512,(p[2]-RZ)//512; W_,q0,r0=VOL[(i,k)],RX+512*i,RZ+512*k; a=W_[p[1]:p[1]+y1-y0+1,p[2]-r0:p[2]-r0+z1-z0+1,p[0]-q0:p[0]-q0+x1-x0+1]; o=(slice(y0-32,y1-31),slice(z0+248,z1+249),slice(x0+272,x1+273))
        if not a.any() and T[o].any() and (nn[T[o]]!='air').any(): empty.append(b); continue
        w=u[m[a]]!=u[T[o]]; c=L[o]; c[w]=m[a][w]; L[o]=c; seen[o]=True
    if empty: raise SystemExit(f'copies without content: {len(empty)} {empty[:3]}')
    D=np.argwhere(u[L]!=u[T]); R=collections.Counter(); keep=[]; LO=[]
    bepos={}
    for b,p in B:
        for (x,y,z),i in BE.items():
            if p[0]-RX<=x<=p[0]-RX+b[3]-b[0] and p[1]<=y<=p[1]+b[4]-b[1] and p[2]-RZ<=z<=p[2]-RZ+b[5]-b[2]: bepos[(x-p[0]+RX+b[0],y-p[1]+b[1],z-p[2]+RZ+b[2])]=i
    for y,z,x in D:
        new,old=nn[L[y,z,x]],nn[T[y,z,x]]; R[(old,new)]+=1
        natural=(new=='air' or NAT.search(new.split(':')[-1])) and (old=='air' or NAT.search(old.split(':')[-1]) or old in SOFT) or new in SOFT and old in SOFT
        if new in('minecraft:water','minecraft:lava') and (old=='air' or NAT.search(old.split(':')[-1]) or old=='rocks:seashell'): natural=True      # flowing, or a water plant that has gone
        if not natural and ground(int(x)-272,int(y)+32,int(z)-248,new) and ground(int(x)-272,int(y)+32,int(z)-248,old): natural=True
        if old=='minecraft:chest' and new=='lootr:chest' or old=='minecraft:barrel' and new=='lootr:barrel': LO.append((int(x)-272,int(y)+32,int(z)-248))      # natural chests the pack has turned into loot chests: kept too
        if not natural: keep.append([int(x)-272,int(y)+32,int(z)-248,names[L[y,z,x]] or 'minecraft:air',names[T[y,z,x]] or 'minecraft:air'])
    print('boxes read',len(B),'of them unexpected',len(H),'| cells that differ',len(D),'| not natural',len(keep),'(natural loot chests',len(LO),')','| block entities',len(bepos)); [print('  ',c,k) for k,c in R.most_common(30)]
    be=json.loads(str(t['be'])); be={k:v for k,v in be.items() if u[L[int(k.split()[1])-32,int(k.split()[2])+248,int(k.split()[0])+272]]==u[T[int(k.split()[1])-32,int(k.split()[2])+248,int(k.split()[0])+272]]}
    np.savez_compressed(BASE+'/terrain/live.npz',v=L.astype(np.uint16),s=np.array(names),be=json.dumps(be)); json.dump(keep,open(BASE+'/terrain/keep.json','w'))
    # where they are: groups of cells that lie close together
    K=np.array([q[:3] for q in keep]) if keep else np.zeros((0,3),int); G=collections.defaultdict(list)
    for q in keep: G[(q[0]//24,q[1]//24,q[2]//24)].append(q)
    for g,l in sorted(G.items(),key=lambda q:-len(q[1]))[:30]:
        a=np.array([q[:3] for q in l]); print('  group',len(l),a.min(0).tolist(),a.max(0).tolist(),collections.Counter(ident(q[3]) for q in l).most_common(5))
if __name__=='__main__': main(*sys.argv[1:])
