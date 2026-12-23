"""The supply lines between the islands: storage cables that run hidden through rock and inside the bridges to every district"""
import ctypes, re, time, math
import numpy as np
import kit, d_vault as VA
from kit import *; from tech import *
LIB=ctypes.CDLL(kit.BASE+'/libroute.so'); LIB.route.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_int,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_void_p]
SOFT=re.compile(r'grass_block|nylium|podzol|mycelium|farmland|dirt_path|(^|_|:)sand$|gravel|concrete_powder|moss|_soil|sculk|leaves|_ice$|:ice$|crystal|amethyst|bookshelf|elevator|portal|pumpkin|melon|hay_|magma|soul_s|wool|observer|piston|redstone|tnt|slime|honey|barrier|bedrock|ore$|_ore|shield|dimensional')
def table():
    """cost classes per block state: 0 closed, 1 air, 2 ordinary full block"""
    k=np.zeros(len(S),np.uint8); occ=np.zeros(len(S),bool)
    for i,s in enumerate(S):
        n=s.split('[')[0] if s else ''
        if i==0 or n.endswith(':air') or n=='air': k[i]=1; continue
        b=B.get(n)
        if not b: continue
        occ[i]=bool(b.get('occ') and b.get('full'))
        if b.get('full') and b.get('occ') and not b.get('be') and not (b.get('lmax') or 0) and not SOFT.search(n) and not any(q in b['p'] for q in('powered','lit','active','open','snowy')): k[i]=2
    return k,occ
def costs(y0,y1):
    k,occ=table(); v=kit.V[y0-32:y1-32]; c=k[v]; o=occ[v]; hid=np.zeros(v.shape,bool); hid[1:-1,1:-1,1:-1]=o[2:,1:-1,1:-1]&o[:-2,1:-1,1:-1]&o[1:-1,2:,1:-1]&o[1:-1,:-2,1:-1]&o[1:-1,1:-1,2:]&o[1:-1,1:-1,:-2]
    out=np.zeros(v.shape,np.uint8); full=c==2; out[full]=6; out[full&hid]=2
    # a plant or carpet on top needs its ground
    solid=o|(v==0); top=np.zeros(v.shape,bool); top[:-1]=~solid[1:]; out[full&top]=0
    air=c==1; up=np.zeros(v.shape,bool); up[:-1]=v[1:]!=0; out[air]=120; out[air&up]=16
    # the first little base of the owner stays untouched
    X=lambda x:x+272; Z=lambda z:z+248; out[:max(0,151-y0),Z(-60):Z(-24),X(-98):X(-60)]=0
    out[:,:3]=0; out[:,-3:]=0; out[:,:,:3]=0; out[:,:,-3:]=0
    for a,b,c_ in kit.BE: 
        if y0<=b<y1: out[b-y0,c_+248,a+272]=0
    return out,hid
def comps(cells):
    left=set(cells); out=[]
    while left:
        q=[left.pop()]; g=set(q)
        while q:
            x,y,z=q.pop()
            for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
                n=(x+d[0],y+d[1],z+d[2])
                if n in left: left.remove(n); g.add(n); q.append(n)
        out.append(g)
    return sorted(out,key=len,reverse=True)
def nodes():
    """all cells of the storage network: cables and everything of the mod that touches them"""
    T=[i for i,s in enumerate(S) if s.startswith('toms_storage:') and not any(q in s for q in('trim','open_crate','filing_cabinet'))]
    return {(int(x)-272,int(y)+32,int(z)-248) for y,z,x in np.argwhere(np.isin(kit.V,np.array(T,kit.V.dtype)))}
def trunk(y0=46,y1=246,say=print):
    cost,hid=costs(y0,y1); ny,nz,nx=cost.shape; idx=lambda c:((c[1]-y0)*nz+(c[2]+248))*nx+(c[0]+272); G_=comps(nodes()|VA.CABLES); main=next(g for g in G_ if (60,139,-30) in g); rest=[g for g in G_ if g is not main and len(g)>3 and not g&VA.LOCAL]; log=[]
    small=[g for g in G_ if g is not main and len(g)<=3]
    for g in G_:   # a line must not touch a small network of its own
        if g&VA.LOCAL:
            for x,y,z in g:
                for d in((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)):
                    if y0<=y+d[1]<y1: cost[y+d[1]-y0,z+d[2]+248,x+d[0]+272]=0
    def cable_cells(g): return [c for c in g if (c in VA.CABLES) and y0<=c[1]<y1]
    # terminals away from the vault sit directly on the main network; every other district keeps a small network of its own
    TERM=('toms_storage:storage_terminal','toms_storage:crafting_terminal'); first=[g for g in rest if any(name(get(*c)) in TERM for c in g if get(*c))]; BRIDGES.clear(); LINES.clear()
    while rest:
        tgt=np.zeros(ny*nz*nx,np.uint8); now=[g for g in rest if g in first] or rest
        for i,g in enumerate(now):
            for c in cable_cells(g): tgt[idx(c)]=1
        src=np.array([idx(c) for c in cable_cells(main)],np.uint32); out=np.zeros(20000,np.uint32); tot=ctypes.c_int64()
        n=LIB.route(cost.ctypes.data,ny,nz,nx,src.ctypes.data,len(src),tgt.ctypes.data,out.ctypes.data,len(out),ctypes.byref(tot))
        if n<=0: say('NO WAY to',[sorted(g)[0] for g in rest]); break
        P=[(int(q%nx)-272,int(q//(nx*nz))+y0,int(q//nx%nz)-248) for q in out[:n]]; g=next(g for g in rest if P[0] in g); rest.remove(g); new=[c for c in P if c not in VA.CABLES]; vis=0; air=0
        look=None
        for c in new:
            i=get(*c); 
            if i==0: air+=1
            elif not hid[c[1]-y0,c[2]+248,c[0]+272]: vis+=1
        for k,c in enumerate(new):
            i=get(*c); h=hid[c[1]-y0,c[2]+248,c[0]+272]
            if i and not h: look=S[i]; VA.FRAMED[c]=data(look)
            elif not i:
                q=near(c)   # under a bridge it takes the look of the bridge, under a rope bridge it hangs as a hose
                if q: VA.FRAMED[c]=data(q)
            VA.CABLES.add(c); cost.reshape(-1)[idx(c)]=1
        if g not in first: LINES.append(new)
        main|=set(P)|g; log.append((len(new),vis,air,tot.value,P[-1],P[0])); say('line',log[-1],flush=True)
    BRIDGES.extend(split(LINES,hid,y0,say)); return log,small
BRIDGES=[]; LINES=[]
def split(lines,hid,y0,say=print):
    """cuts every new line once: a cable connector on the main side looks at a connector block on the district's side. The connector block hands over
    everything that hangs on its own small network, so no network has to walk through the cables of all the others. Both have to work all the time, so
    force.py picks the places at which the fewest machines have to stay awake for them"""
    import sys, tech; sys.path.insert(0,kit.BASE) if kit.BASE not in sys.path else None; import force
    V6=((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)); BEP={(b[0],b[1],b[2]) for b in kit.BE}
    def nb(c): return {(c[0]+d[0],c[1]+d[1],c[2]+d[2]) for d in V6}
    def toms(c): i=get(*c); return c in VA.CABLES or bool(i and name(i).startswith('toms_storage:'))
    def rock(c): return bool(get(*c)) and hid[c[1]-y0,c[2]+248,c[0]+272] and c not in BEP and not nb(c)&BEP
    v=kit.V.copy(); S_=list(S)        # the world with all storage and power lines in it
    for n,C in(('toms_storage:inventory_cable',VA.CABLES),('techreborn:superconductor_cable',set(tech.WIRES)|set(tech.EPW))):
        S_.append(n)
        for x,y,z in C: v[y-32,z+248,x+272]=len(S_)-1
    ch=lambda c:((c[0]+272)//16,(c[2]+248)//16); A=[]
    for new in lines:                 # new[0] lies at the district, new[-1] at the main network
        T={}
        for k in range(1,len(new)-2):
            far,ic,cc,close=new[k-1:k+3]
            if rock(ic) and rock(cc) and {c for c in nb(ic) if toms(c)}=={far,cc} and {c for c in nb(cc) if toms(c)}=={ic,close}: T[frozenset((ch(ic),ch(cc)))]=k   # the last one of a chunk lies nearest to the main network
        assert T,('no place for a bridge',new[0],new[-1]); A.append({(len(new)-k,q):k for q,k in T.items()})
    w=force.World(v,S_,kit.BE); F,_,_,_,_,best,p=force.solve(w,[list(a) for a in A]); out=[]
    for new,a,b in zip(lines,A,best):
        k=min((n,k) for (n,q),k in a.items() if n==b)[1]; ic,cc=new[k:k+2]
        f=next(n for n,(x,y,z) in zip(('east','west','up','down','south','north'),V6) if (cc[0]+x,cc[1]+y,cc[2]+z)==ic)
        for c in(ic,cc): VA.CABLES.discard(c); VA.FRAMED.pop(c,None)
        put1(*ic,'toms_storage:inventory_connector'); put1(*cc,f'toms_storage:inventory_cable_connector[facing={f}]'); out.append((cc,ic,len(new)-k))
    say('bridges',out,'| chunks to keep loaded',len(F),'price',round(p),flush=True); return out
def near(c):
    """the look of an ordinary block next to a free cell"""
    k,_=T_; x,y,z=c
    for d in((0,1,0),(1,0,0),(-1,0,0),(0,0,1),(0,0,-1),(0,-1,0)):
        i=get(x+d[0],y+d[1],z+d[2])
        if i and i<len(k) and k[i]==2: return S[i]
T_=None
def data(s):
    n,_,p=s.partition('['); n=n if ':' in n else 'minecraft:'+n; p=p.rstrip(']')
    return '{id:"%s"%s}'%(n,',properties:{%s}'%','.join('%s:"%s"'%tuple(q.split('=')) for q in p.split(',')) if p else '')
def build():
    global T_
    T_=table(); return trunk()
def load():
    """state of the last complete build"""
    import pickle, tech
    d=np.load(kit.BASE+'/full.npz',allow_pickle=True); m=np.array([sid(str(s)) if i else 0 for i,s in enumerate(d['s'])],np.uint16); kit.V[:]=m[d['v']]; p=pickle.load(open(kit.BASE+'/full.pkl','rb')); kit.BE.update(p['BE']); kit.ENT.extend(p['ENT']); VA.CABLES|=p['CABLES']; VA.FRAMED.update(p['FRAMED']); tech.WIRES.update(p['WIRES']); tech.EPW.update(p.get('EPW',{}))
if __name__=='__main__':
    t=time.time(); load(); print('loaded',round(time.time()-t,1),len(VA.CABLES),'cables',flush=True); log,small=build(); print('small groups',[sorted(g)[0]+(len(g),) for g in small]); VA.lay_cables(); print(len(VA.CABLES),'cables',len(VA.FRAMED),'framed',kit.UNKNOWN,round(time.time()-t,1)); 
    ch={(c[0]>>4,c[2]>>4) for c in VA.CABLES}; print('chunks with cables',len(ch)); np.savez_compressed('/dev/shm/trunk.npz',v=kit.V,s=np.array(kit.S))
