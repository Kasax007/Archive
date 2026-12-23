"""burn.py NPZ: could lava or fire set something of the base on fire?  Follows the game's own rule for lava (up to two blocks above it, one to the side) and for fire (one to the side, one below, four above).
Which blocks burn: flam.json from the game if it is there (state.ignitedByLava / fire odds), otherwise a guess from the names.  Local coordinates."""
import sys, os, re, json, collections, numpy as np
B0=os.path.dirname(os.path.abspath(__file__))+'/'; d=np.load(sys.argv[1],allow_pickle=True); V=d['v']; S=[str(q) for q in d['s']]; del d; N=[s.split('[')[0] for s in S]
if os.path.exists(B0+'flam.json'):
    J=json.load(open(B0+'flam.json')); BL=np.array([n in J['lava'] for n in N]); BF=np.array([n in J['fire'] for n in N]); print('flammable blocks from the game:',len(J['lava']),len(J['fire']))
else:
    R=re.compile(r'planks|_log|_wood|leaves|wool|carpet|bookshel|hay|bamboo|vine|_fence|_stairs|_slab|_door|trapdoor|barrel|chest|crafting|composter|lectern|loom|_table|sign|banner|bush|grass$|fern|flower|sapling|bee|scaffold|thatch|_roof|hedge|curtain|sofa|chair|bed$|drawer|cabinet|crate|straw|reed|palm|beam|timber|petal|sail|dried|target|jukebox|note_block|azalea|roots|hyphae|stem')
    NO=re.compile(r'stone|brick|quartz|concrete|terracotta|iron|gold|copper|metal|steel|glass|andesite|diorite|granite|basalt|blackstone|purpur|prismarine|calcite|tuff|marble|crimson|warped|nether|obsidian|diamond|emerald|lapis|mud|clay|sand|end_|chorus|amethyst|snow|ice|moss|deepslate|dripstone|slate|porcelain|plaster|roman|persian|egypt|mosaic')
    BL=BF=np.array([bool(R.search(n) and not NO.search(n)) for n in N]); print('flammable: guessed from names',int(BL.sum()))
AIR=np.array([i==0 or n.split(':')[-1] in('air','cave_air','void_air') for i,n in enumerate(N)]); LAVA=np.array(['minecraft:lava'==n for n in N]); FIRE=np.array([n in('minecraft:fire',) for n in N])
SOL=np.array([not a and not re.search(r'water|lava|fire$|torch|carpet|flower|grass$|fern|vine|button|lever|rail$|sign|banner|pressure',n) for a,n in zip(AIR,N)])
at=lambda y,z,x: V[y,z,x] if 0<=y<288 and 0<=z<496 and 0<=x<544 else 0
SIX=((0,0,1),(0,0,-1),(0,1,0),(0,-1,0),(1,0,0),(-1,0,0)); out={}
L=np.argwhere(LAVA[V]); F=np.argwhere(FIRE[V]); print('lava cells',len(L),'fire cells',len(F))
def near(c,T): return next((N[at(c[0]+a,c[1]+b,c[2]+e)] for a,b,e in SIX if T[at(c[0]+a,c[1]+b,c[2]+e)]),None)
for y,z,x in L.tolist():
    for b in(-1,0,1):
        for e in(-1,0,1):
            i=at(y,z+b,x+e)
            if BL[i] and AIR[at(y+1,z+b,x+e)]: out.setdefault((x-272,y+32,z-248),('beside the lava',N[i],(x+e-272,y+32,z+b-248)))
            c=(y+1,z+b,x+e); i=at(*c)
            if AIR[i]:
                q=near(c,BL)
                if q: out.setdefault((x-272,y+32,z-248),('above the lava',q,(c[2]-272,c[0]+32,c[1]-248)))
            if not SOL[i]:
                for b2 in(-1,0,1):
                    for e2 in(-1,0,1):
                        c2=(y+2,z+b+b2,x+e+e2)
                        if AIR[at(*c2)]:
                            q=near(c2,BL)
                            if q: out.setdefault((x-272,y+32,z-248),('two above the lava',q,(c2[2]-272,c2[0]+32,c2[1]-248)))
for y,z,x in F.tolist():
    for a in range(-1,5):
        for b in(-1,0,1):
            for e in(-1,0,1):
                c=(y+a,z+b,x+e)
                if AIR[at(*c)] or (a,b,e)==(0,0,0):
                    q=near(c,BF)
                    if q: out.setdefault((x-272,y+32,z-248),('near a fire',q,(c[2]-272,c[0]+32,c[1]-248)))
print('cells that could start a fire',len(out)); G=collections.defaultdict(list)
for k,v in out.items(): G[k[0]//12,k[1]//12,k[2]//12].append((k,v))
for g,L in sorted(G.items(),key=lambda t:-len(t[1]))[:60]:
    print(len(L),'at',L[0][0],'e.g.',L[0][1],'|',', '.join(f'{a} {b}' for a,b in collections.Counter(v[1].split(':')[-1] for _,v in L).most_common(4)))
