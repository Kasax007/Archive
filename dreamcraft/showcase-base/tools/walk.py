"""walk.py NPZ "NAME: x,y,z > x,y,z [> x,y,z ...]" ...   can a player walk there?  y = feet.  Tells the smallest number of jumps on the way.
Shapes are estimated from the block names (slabs, stairs, carpets, fences, plants ...); doors count as open."""
import sys, re, heapq, numpy as np
NO=re.compile(r'air$|water$|lava$|torch|_sign|banner|button|lever|rail$|redstone_wire|tripwire|vine|ladder|_door$|flower|_petals|leaf_litter|short_grass|tall_grass|fern|bush$|sapling|mushroom$|_roots$|sprouts|kelp|seagrass|coral_fan|glow_lichen|sculk_vein|dandelion|poppy|orchid|allium|bluet|tulip|daisy|cornflower|lily_of|wither_rose|peony|lilac|rose_bush|sunflower|sugar_cane|_crop$|wheat$|carrots|potatoes|beetroots|nether_wart$|string$|cobweb|item_frame|painting|light_blue_lens|fire$|portal$|lantern$|chain$|paper_lantern|candle|hanging|lamp_candelabra|garland|string_light')
CAR=re.compile(r'carpet|tatami_mat|_mat$|cushion|pressure_plate|snow$|moss_carpet|lily_pad|_plate$')
def shape(s):
    n=s.split('[')[0].split(':')[1]; p=dict(q.split('=') for q in s[s.index('[')+1:-1].split(',')) if '[' in s and '=' in s else {}
    if n.endswith('_slab') or p.get('type') in('top','bottom','double') and 'slab' in n: return {'bottom':(0,.5),'top':(.5,1),'double':(0,1)}[p.get('type','bottom')]
    if n.endswith('_stairs'): return (0,1)
    if 'trapdoor' in n: return (0,0) if p.get('open')=='true' else (.81,1) if p.get('half')=='top' else (0,.19)
    if NO.search(n): return (0,0)
    if CAR.search(n): return (0,.06)
    if n.endswith('tatami_floor'): return (0,1.0625)      # planks with the mat on top
    if re.search(r'_fence$|_wall$|railing|_bars$|_pane$|fence_gate',n): return (0,0) if p.get('open')=='true' else (0,1.5)
    return (0,1)
def init(v,states):
    """v = block numbers [y-32,z+248,x+272], states = their names"""
    global V,S,SH,STAIR,LAD,WAT
    V=v; S=[str(q) for q in states]
    SH=[(0,0) if i==0 or q.split('[')[0].split(':')[-1] in('air','cave_air','void_air') else shape(q) for i,q in enumerate(S)]
    STAIR=[(q.split('facing=')[1].split(',')[0].rstrip(']') if q.split('[')[0].endswith('_stairs') and 'half=bottom' in q else None) for q in S]
    LAD=[bool(re.search(r':ladder|_ladder|:scaffolding|weeping_vines|twisting_vines',q)) for q in S]; WAT=[q.split('[')[0]=='minecraft:water' or 'waterlogged=true' in q for q in S]
    global LIFT; LIFT={i for i,q in enumerate(S) if q.startswith('elevatorid:elevator')}
def load(npz):
    d=np.load(npz,allow_pickle=True); init(d['v'],d['s'])
SWIM=False
FACE=dict(north=(0,-1),south=(0,1),west=(-1,0),east=(1,0))
def at(x,y,z): return V[y-32,z+248,x+272]
def free(x,f,z):
    for v in range(int(np.floor(f+1e-6))-1,int(np.floor(f+1.79))+1):
        a,b=SH[at(x,v,z)]
        if b and v+b>f+.01 and v+a<f+1.79: return False
    return True
def floors(x,z,lo,hi):
    r=[]
    for v in range(int(np.floor(lo))-2,int(np.floor(hi))+1):
        i=at(x,v,z); a,b=SH[i]
        if b and lo-1e-6<=v+b<=hi+1e-6 and free(x,v+b,z): r.append((v+b,STAIR[i],v))
        elif LAD[i] and lo-1e-6<=v<=hi+1e-6: r.append((v+.0,None,v))
        elif WAT[i] and not WAT[at(x,v+1,z)] and lo-1e-6<=v+.9<=hi+1e-6 and SWIM: r.append((v+.9,None,v))
    return r
def way(a,b,pad=9,drop=3.1,verbose=False):
    x0,x1=sorted((a[0],b[0])); z0,z1=sorted((a[2],b[2])); x0-=pad; x1+=pad; z0-=pad; z1+=pad
    s=[f for f,_,_ in floors(a[0],a[2],a[1]-1.1,a[1]+1.1)]
    if not s: return None,'nobody can stand at the start'
    q=[(0,0,a[0],a[2],f) for f in s]; best={(a[0],a[2],f):0 for f in s}; prev={}; far=(0,a)
    while q:
        j,n,x,z,f=heapq.heappop(q)
        if best.get((x,z,f),99)<j: continue
        if (x,z)==(b[0],b[2]) and abs(f-b[1])<=1.1:
            path=[(x,f,z)]; k=(x,z,f); js=[]
            while k in prev:
                p=prev[k]
                if best[k]>best[p]: js.append((k[0],round(k[2],2),k[1]))
                k=p; path.append((k[0],k[2],k[1]))
            return j,(len(path),js[::-1])
        for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
            X,Z=x+dx,z+dz
            if not(x0<=X<=x1 and z0<=Z<=z1): continue
            for t,st,v in floors(X,Z,f-drop,f+1.26):
                up=t-f; c=0
                if up>.61: c=0 if st and up<=1.01 and FACE[st]!=(-dx,-dz) else 1
                if up>0 and not free(x,max(f,t if c else f),z) and c: continue
                k=(X,Z,t)
                if j+c<best.get(k,99): best[k]=j+c; prev[k]=(x,z,f); heapq.heappush(q,(j+c,n+1,X,Z,t))
    lv=max(best,key=lambda k:-abs(k[2]-b[1])*3-abs(k[0]-b[0])-abs(k[1]-b[2]))
    return None,f'nearest place reached {(lv[0],round(lv[2],2),lv[1])} of {len(best)}'
def reach(a,box,drop=3.1,jumps=True):
    """every place that can be reached from a inside box=(x0,y0,z0,x1,y1,z1) -> {(x,z,feet): number of jumps}"""
    x0,y0,z0,x1,y1,z1=box; q=[(0,a[0],a[2],f) for f,_,_ in floors(a[0],a[2],a[1]-1.1,a[1]+1.1)]; best={(x,z,f):0 for _,x,z,f in q}
    while q:
        j,x,z,f=heapq.heappop(q)
        if best[(x,z,f)]<j: continue
        for dx,dz in((1,0),(-1,0),(0,1),(0,-1)):
            X,Z=x+dx,z+dz
            if not(x0<=X<=x1 and z0<=Z<=z1): continue
            for t,st,v in floors(X,Z,max(y0,f-drop),min(y1,f+(1.26 if jumps else .61 if not STAIR else 1.01))):
                up=t-f; c=0
                if up>.61: c=0 if st and up<=1.01 and FACE[st]!=(-dx,-dz) else 1
                if c and(not jumps or not free(x,max(f,t),z)): continue
                if j+c<best.get((X,Z,t),99): best[(X,Z,t)]=j+c; heapq.heappush(q,(j+c,X,Z,t))
    return best
if __name__=='__main__':
    load(sys.argv[1])
    for a in sys.argv[2:]:
        nm,r=a.split(':'); pts=[tuple(int(float(v)) for v in p.split(',')) for p in r.split('>')]
        for p,q in zip(pts,pts[1:]):
            j,i=way(p,q); print(f'{nm:16s} {p} -> {q}:','NO WAY, '+i if j is None else f'{j} jumps, {i[0]} steps '+(' at '+' '.join(map(str,i[1][:6])) if j else ''))
