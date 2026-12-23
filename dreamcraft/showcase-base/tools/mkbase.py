"""mkbase.py OUTDIR [--per N] : writes the data pack that paints the base (functions only).  PRIVATE: contains coordinates, never commit OUTDIR."""
import sys, os, re, json, shutil, subprocess, time, collections
import numpy as np
from concurrent.futures import ThreadPoolExecutor
import exp
from exp import HX,HZ,Y0,BASE
TX=[9,9,8,8]; TZ=[8,8,8,7]
def edges(w):
    e=[0]
    for q in w: e.append(e[-1]+q*16)
    return e
def cover(T,rk,rock,tag):
    n=len(rk); a,b=f'/dev/shm/bx{tag}.in',f'/dev/shm/bx{tag}.out'
    with open(a,'wb') as f: np.array([T.shape[2],T.shape[0],T.shape[1],n],np.int32).tofile(f); T.astype(np.int32).tofile(f); rk.astype(np.int32).tofile(f); rock.astype(np.int32).tofile(f)
    subprocess.run(['nice','-n','8',BASE+'/boxes',a,b],check=True,stderr=subprocess.DEVNULL); q=np.fromfile(b,np.int32); os.remove(a); os.remove(b); return q[1:].reshape(q[0],7)
FUNC=__import__('re').compile(r'^(toms_storage|storagedrawers|easy_mob_farm|energizedpower|rftools\w*|chunkloaders):|^raft:\w*(solar|battery|turbine|cable|compressor|generator|water_wheel|dynamo|purifier|desalinator|net_|pump)|^techreborn:(?!.*(_storage_block|_ore|_planks|_log|_wood|_leaves|_casing|glass|_stairs|_slab|_wall|rubber|_door|_fence))')
LATE=re.compile(r'^(techreborn|energizedpower):\w+_cable(\[|$)|^toms_storage:inventory_cable(_framed)?(\[|$)')   # all networks appear in one tick, after everything else
def world(nb,ox,oz):
    """design coordinates inside block data -> world coordinates"""
    nb=re.sub(r'<<(-?\d+),(-?\d+),(-?\d+)>>',lambda m:f'{int(m[1])+ox},{m[2]},{int(m[3])+oz}',nb)
    nb=re.sub(r'<<x ([-\d ]+)>>',lambda m:','.join(str(int(q)+ox) for q in m[1].split()),nb); nb=re.sub(r'<<z ([-\d ]+)>>',lambda m:','.join(str(int(q)+oz) for q in m[1].split()),nb)
    assert '<<' not in nb,nb[:200]; return nb
MOVES=re.compile(r'(^|:|_)(air|cave_air|water|lava|bubble_column|grass_block|dirt|mycelium|podzol|farmland|dirt_path|fire|soul_fire|snow|ice|leaves|vines?|vines_plant|crop|crops|sapling|bush|grass|fern|kelp|kelp_plant|seagrass|\w*nylium|end_moss|\w*eyeblossom|sculk\w*|redstone_wire)$|leaves|sand$|gravel$|_crop')
def sample(v,b,s,cells,rnd,n):
    """n cells of the design to look at right after the build: what the design has set and what does not change by itself"""
    ok=np.array([bool(q) and not MOVES.search(q.split('[')[0]) for q in s]); m=ok[v]&(v!=b); q=np.argwhere(m if cells is None else m&cells); return q[rnd.choice(len(q),min(n,len(q)),replace=False)] if len(q) else q
def functional(v,s,BE=None):
    """chunks (of the claim, 34x31) that stay loaded: all farms and the storage network work all the time, the halls with visitors"""
    import force; return force.choose(v,[str(q) for q in s],BE)
def busy(v,s):
    """every chunk that holds machines, cables or storage (for measurements: the base as if somebody was everywhere)"""
    f=np.array([bool(FUNC.match(q)) for q in s]); m=f[v].any(0); return [(cx,cz) for cx in range(34) for cz in range(31) if m[cz*16:cz*16+16,cx*16:cx*16+16].any()]
def rects(C):
    C=set(C); R=[]
    while C:
        x,z=min(C); x1=x
        while (x1+1,z) in C: x1+=1
        z1=z
        while all((q,z1+1) in C for q in range(x,x1+1)): z1+=1
        R.append((x,z,x1,z1)); C-={(a,b) for a in range(x,x1+1) for b in range(z,z1+1)}
    return R
CELL=1/900     # writing 900 cells of a box takes about as long as one more command
def cut(L,per):
    """parts of a tile that take about the same time: at most `per` commands, big boxes count for more"""
    A,P,c=[],[],0.
    for q in L:
        m=re.match(r'fill ~(-?\d+) ~(-?\d+) ~(-?\d+) ~(-?\d+) ~(-?\d+) ~(-?\d+) ',q); w=1.
        if m: a=[int(t) for t in m.groups()]; w+=(a[3]-a[0]+1)*(a[4]-a[1]+1)*(a[5]-a[2]+1)*CELL
        if P and c+w>per: A.append(P); P,c=[],0.
        P.append(q); c+=w
    return A+([P] if P else [])
def note(store,text,macro=False):
    """progress for the one who installs: kept in the pack's own storage and asked for at the console, so the players' chat stays clean (BASE_SAY=1: also a line in the chat, for test runs that wait for it)"""
    m='$' if macro else ''; return [f'{m}data modify storage base:{store} say set value "{text}"']+([f'{m}say {dict(v="BASE",scan="SCAN")[store]} {text}'] if os.environ.get('BASE_SAY') else [])
def force(w,name,rect,then,dim='',n=4,gap=2):
    """forces the chunks of the rectangles (x0,z0,x1,z1 in blocks) n at a time and goes on with `then`: the game loads a forced chunk at once, in the same tick"""
    R=[f'{dim}forceload add {max(cx*16,x0)} {max(cz*16,z0)} {min(cx*16+16*n-1,x1)} {min(cz*16+15,z1)}' for x0,z0,x1,z1 in rect for cz in range(z0>>4,(z1>>4)+1) for cx in range(x0>>4,(x1>>4)+1,n)]
    for i,q in enumerate(R): w(name+(f'_{i}' if i else ''),[q,f'schedule function base:{name}_{i+1} {gap}t' if i+1<len(R) else then])
def main(out,per=600,gap=2):
    t0=time.time(); v,s,b,p,tb,_,ts=exp.load(); B=exp.blocks(); BE=p['BE']; ENT=p['ENT']; UPD=p.get('UPD',[]); FC=functional(v,s,BE);  T,rock=exp.targets(v,s,b,B,BE,tb); n=len(s)
    P=json.load(open(BASE+'/private.json')); ox,oz=P['ox'],P['oz']; X=edges(TX); Z=edges(TZ); late=np.array([bool(LATE.match(q)) for q in s])[v]; T[late]=-3; LC=[tuple(int(c) for c in q) for q in np.argwhere(late)]
    lost=[k for k in BE if not (B.get(s[v[k[1]-Y0,k[2]+HZ,k[0]+HX]].split('[')[0]) or {}).get('be')]
    if lost: print('data without its block',len(lost),[(k,s[v[k[1]-Y0,k[2]+HZ,k[0]+HX]]) for k in lost[:4]])
    BE={k:world(q,ox,oz) for k,q in BE.items() if k not in set(lost)}; new={k:q for k,q in BE.items() if tb.get(k)!=q and not late[k[1]-Y0,k[2]+HZ,k[0]+HX]}
    # block entities whose state did not change still need their data; they are written after the boxes
    import importlib; sys.path.insert(0,BASE+'/design'); CL=importlib.import_module('d_clime'); C=p.get('CLIME'); C=np.zeros((72,124,136),np.uint8) if C is None else C
    short=[exp.short(q,B) for q in s]+['stone']; F={}; sim=np.where(v==b,v,b).astype(np.int32); base_unknown=(b==65535)
    jobs=[]
    for i in range(4):
        for j in range(4): jobs.append((i,j,X[i],X[i+1],Z[j],Z[j+1]))
    def one(q):
        i,j,x0,x1,z0,z1=q; t=T[:,z0:z1,x0:x1]
        if not ((t>=0)|(t==-2)).any(): return q,None
        c=np.bincount(t[t>=0],minlength=n); rk=np.empty(n,np.int32); rk[np.argsort(-c,kind='stable')]=np.arange(n); return q,cover(np.ascontiguousarray(t),rk,rock,f'{i}{j}')
    with ThreadPoolExecutor(3) as ex: R=list(ex.map(one,jobs))
    d=out+'/data/base/function'; shutil.rmtree(out,ignore_errors=True); os.makedirs(d+'/t'); open(out+'/pack.mcmeta','w').write('{"pack":{"description":"base","min_format":[107,1],"max_format":999}}'); total=0; parts=0; K=[]
    for k,(q,A) in enumerate(R):
        i,j,x0,x1,z0,z1=q; L=[]
        if A is not None:
            for r in A:
                a=(r[1]+x0-HX,r[2]+Y0,r[3]+z0-HZ,r[4]+x0-HX,r[5]+Y0,r[6]+z0-HZ); sim[r[2]:r[5]+1,r[3]+z0:r[6]+z0+1,r[1]+x0:r[4]+x0+1]=r[0]
                L.append((f'setblock ~{a[0]} ~{a[1]} ~{a[2]} ' if a[:3]==a[3:] else f'fill ~{a[0]} ~{a[1]} ~{a[2]} ~{a[3]} ~{a[4]} ~{a[5]} ')+short[r[0]]+' strict')
        inside=lambda x,z:x0<=x+HX<x1 and z0<=z+HZ<z1
        for (x,y,z),nb in new.items():
            if inside(x,z):     # a machine that has ticked without its contents may keep what it saw then (RFTools' environmental controller stays off for good): remove it and put it back together with its data
                q_=short[v[y-Y0,z+HZ,x+HX]]; L+=([f'setblock ~{x} ~{y} ~{z} air strict'] if ':' in q_.split('[')[0] else [])+[f'setblock ~{x} ~{y} ~{z} {q_}{nb} strict']
        for x,y,z in UPD:
            if inside(x,z): L+= [f'setblock ~{x} ~{y} ~{z} air strict',f'setblock ~{x} ~{y} ~{z} {short[v[y-Y0,z+HZ,x+HX]]}']
        E=[e for e in ENT if inside(e[1],e[3])]; L.append(f'kill @e[tag=dcb{k}]')   # its own tag: a box would also catch entities of the next tile that stand close to the border
        for ty,x,y,z,nb in E: assert 'Tags:["dcbase"]' in nb,(ty,nb[:80]); L.append(f'summon {ty} ~{x:g} ~{y:g} ~{z:g} '+nb.replace('Tags:["dcbase"]',f'Tags:["dcbase","dcb{k}"]',1))
        Q=C[:,z0//4:z1//4,x0//4:x1//4]                       # the climate of the isles: biomes in boxes of at most 32 blocks
        for n_,a0,b0,c0,a1,b1,c1 in CL.boxes(Q): L.append(f'fillbiome ~{a0+x0} ~{b0} ~{c0+z0} ~{a1+x0} ~{b1} ~{c1+z0} {CL.ZONE[n_][0]}')
        if len(L)==1 and not E: continue
        K.append((k,x0-HX+ox,z0-HZ+oz,x1-HX+ox-1,z1-HZ+oz-1,L)); total+=len(L)
    def w(name,lines): open(f'{d}/{name}.mcfunction','w').write('\n'.join(lines)+'\n')
    size=0; rnd=np.random.default_rng(7); LOOK=[]
    def look(q):
        """commands that note every cell of q (y,z,x) with another block than the design's (its number goes into the storage base:v)"""
        R=[]
        for y,z_,x in q.tolist(): LOOK.append((x-HX,y+Y0,z_-HZ,s[v[y,z_,x]])); R.append(f'execute unless block {x-HX+ox} {y+Y0} {z_-HZ+oz} {s[v[y,z_,x]].split("[")[0]} run data modify storage base:v bad append value {len(LOOK)-1}')
        return R
    IN_=np.zeros(C.shape,bool); IN_[1:-1,1:-1,1:-1]=np.logical_and.reduce([C[1:-1,1:-1,1:-1]==C[1+a:C.shape[0]-1+a,1+b:C.shape[1]-1+b,1+c:C.shape[2]-1+c] for a in(-1,0,1) for b in(-1,0,1) for c in(-1,0,1)])
    for a,(k,wx0,wz0,wx1,wz1,L) in enumerate(K):
        t_=C[:,(wz0-oz+HZ)//4:(wz1-oz+HZ+1)//4,(wx0-ox+HX)//4:(wx1-ox+HX+1)//4]; CK=[]      # a few places of every climate zone of the tile: is the biome there?
        for n_ in np.unique(t_[t_>0]):
            q=np.argwhere(t_==n_); e_=IN_[:,(wz0-oz+HZ)//4:(wz1-oz+HZ+1)//4,(wx0-ox+HX)//4:(wx1-ox+HX+1)//4]; q_=np.argwhere((t_==n_)&e_); q=q_ if len(q_) else q      # the game blurs the borders: only places with the same climate all around
            for y,z,x in q[rnd.choice(len(q),min(6,len(q)),replace=False)]: CK.append(f'execute unless biome {x*4+wx0+1} {y*4+Y0+1} {z*4+wz0+1} {CL.ZONE[int(n_)][0]} run data modify storage base:v noent append value {1000+int(n_)}')
        box=np.zeros(v.shape,bool); box[:,wz0-oz+HZ:wz1-oz+HZ+1,wx0-ox+HX:wx1-ox+HX+1]=True; w(f't/{k}v',CK+look(sample(v,b,s,box&~late&(sim==v),rnd,500))+[f'execute unless entity @e[tag=dcb{k}] run data modify storage base:v noent append value {k}' for _ in (0,) if any(q.startswith('summon') for q in L)])     # sim==v: not the cells that stay as they are because they are hidden in the rock
        ch=[(cx*16+8,cz*16+8) for cx in range(wx0>>4,(wx1>>4)+1) for cz in range(wz0>>4,(wz1>>4)+1)]; nxt=f'base:t/{K[a+1][0]}' if a+1<len(K) else 'base:end'; M=cut(L,per); N=len(M)
        force(w,f't/{k}',[(wx0,wz0,wx1,wz1)],f'schedule function base:t/{k}w 10t')
        w(f't/{k}w',[f'execute unless loaded {x} 64 {z} run return run schedule function base:t/{k}w 1s' for x,z in ch]+note('v',f'tile {a+1}/{len(K)}')+[f'data merge storage base:v {{t:{k},m:0,c:{N}}}','schedule function base:next 1t'])
        for m,q in enumerate(M): w(f't/{k}p{m}',q); size+=sum(len(r)+1 for r in q); parts+=1
        w(f't/{k}e',[f'function base:t/{k}v',f'forceload remove {wx0} {wz0} {wx1} {wz1}',f'function {nxt}'])
    # one part after the other with a pause between them, so that the server goes on ticking; the last one is followed by the look at the tile
    w('next',['function base:step with storage base:v']); w('step',[f'$execute positioned {ox}.0 0 {oz}.0 run function base:t/$(t)p$(m)','execute store result score #m base.v run data get storage base:v m','execute store result score #c base.v run data get storage base:v c',
        'scoreboard players add #m base.v 1','execute store result storage base:v m int 1 run scoreboard players get #m base.v',f'execute if score #m base.v < #c base.v run return run schedule function base:next {gap}t','$schedule function base:t/$(t)e 20t'])
    w('go',['scoreboard objectives add base.v dummy','data modify storage base:v bad set value []','data modify storage base:v noent set value []','data modify storage base:v done set value 0b',f'function base:t/{K[0][0]}']); force_=lambda c,C_: [f'forceload {c} {a*16-HX+ox} {b*16-HZ+oz} {c_*16-HX+ox} {e*16-HZ+oz}' for a,b,c_,e in rects(C_)]
    CC=sorted({(x//16,z//16) for y,z,x in LC}|set(map(tuple,FC))); more=[c for c in CC if c not in set(map(tuple,FC))]; print('chunks that stay loaded',len(FC),'in',len(force_('add',FC)),'rectangles, chunks with cables',len(CC),'late cells',len(LC))     # all cables are laid in one tick, so all their chunks are loaded for that moment
    force(w,'end',[(a*16-HX+ox,b*16-HZ+oz,c_*16-HX+ox+15,e*16-HZ+oz+15) for a,b,c_,e in rects(CC)],'schedule function base:endw 1s'); w('endw',[f'execute unless loaded {a*16-HX+ox+8} 64 {b*16-HZ+oz+8} run return run schedule function base:endw 1s' for a,b in CC]+note('v','networks')+['schedule function base:late 5t'])
    LL=[f'setblock ~{x-HX} ~{y+Y0} ~{z-HZ} {short[v[y,z,x]]}{BE.get((x-HX,y+Y0,z-HZ),"")} strict' for y,z,x in LC]; per=4000; N=(len(LL)+per-1)//per
    for m in range(N): w(f'late{m}',LL[m*per:(m+1)*per])
    w('late',[f'execute positioned {ox}.0 0 {oz}.0 run function base:late{m}' for m in range(N)]+['schedule function base:check 40t']); sim[late]=v[late]
    w('check',look(np.array(LC)[rnd.choice(len(LC),min(400,len(LC)),replace=False)])+['execute store result storage base:v n int 1 run data get storage base:v bad','execute store result storage base:v e int 1 run data get storage base:v noent','data modify storage base:v done set value 1b']+force_('remove',more)+['function base:rep with storage base:v'])
    w('rep',['scoreboard objectives remove base.v',*note('v',f'DONE, {len(LOOK)} blocks looked at, wrong $(n), areas without figures $(e)',True)]); json.dump(LOOK,open(out+'/../'+os.path.basename(out)+'.look.json','w'))
    hid=(T==-2)|(T==-3); wrong=(sim!=v)&~hid&~((v==b))|((sim!=v)&(v==b)&~hid&~base_unknown)
    rk_=np.concatenate([rock,[True]]); hb=hid&(sim!=v)&~(rk_[np.minimum(sim,n)]); print('commands',total,'parts',parts,'MB',round(size/1e6,2),'tiles',len(K),'| simulated: wrong',int(wrong.sum()),'hidden not rock',int(hb.sum()),'|',round(time.time()-t0,1),'s')
    return sim
if __name__=='__main__': main(sys.argv[1],int(sys.argv[sys.argv.index('--per')+1]) if '--per' in sys.argv else 600)
