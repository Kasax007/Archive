"""Plants need the right ground: checks every plant of the design against the table that the game itself wrote (soil_raw.json)"""
import json, collections, re
import numpy as np
import kit
from kit import *; from arch import D4,OPP
J=json.load(open(kit.BASE+'/soil_raw.json')); G=J['grounds']; ON=J['on']; GI={g:i for i,g in enumerate(G)}
def full_(n): return n if ':' in n else 'minecraft:'+n
def natural():
    """the untouched terrain in the numbering of this build"""
    t=np.load(kit.BASE+'/terrain/'+(__import__('os').environ.get('BASE_TERRAIN') or 'all')+'.npz',allow_pickle=True); m={q:i for i,q in enumerate(kit.S)}; return np.array([m.get(str(q),65535) for q in t['s']],np.uint16)[t['v']]
def bad(b=None):
    """[(x,y,z,plant,ground)] of the plants that would break"""
    b=natural() if b is None else b; ids=[]; need={}
    for i,s in enumerate(kit.S):
        n=full_(s.split('[')[0]) if s else ''
        if not i or n not in ON or ON[n]=='any' or 'half=upper' in s or 'hanging=true' in s: continue
        ids.append(i); need[i]=(n,set(ON[n]))
    if not ids: return []
    P=np.argwhere(np.isin(kit.V,np.array(ids,kit.V.dtype))&(kit.V!=b)); out=[]
    for y,z,x in P:
        i=int(kit.V[y,z,x]); g=full_(kit.S[kit.V[y-1,z,x]].split('[')[0]) if y else ''; n,al=need[i]
        if GI.get(g,-1) not in al: out.append((int(x)-272,int(y)+32,int(z)-248,n,g))
    return out
SOIL=('minecraft:grass_block','minecraft:moss_block','minecraft:podzol','minecraft:pale_moss_block','minecraft:mycelium','minecraft:coarse_dirt','minecraft:dirt','betterend:chorus_nylium','betterend:end_moss','betterend:pink_moss','betterend:shadow_grass')
WISH=[('raft:',lambda x,y,z:'coarse_dirt' if rnd(x,y,z,71)<.7 else 'rooted_dirt'),('betterend:shadow_plant',lambda *a:'betterend:shadow_grass'),('betterend:creeping_moss',lambda *a:'betterend:end_moss'),('betterend:chorus_grass',lambda *a:'betterend:chorus_nylium'),('minecraft:red_mushroom',lambda *a:'podzol'),('minecraft:brown_mushroom',lambda *a:'podzol')]
def fix():
    """gives every plant a ground it can live on; what stands on wood or planks goes away"""
    n=[0,0]
    for x,y,z,p,g in bad():
        q=next((f for k,f in WISH if p.startswith(k)),None)
        if q and g in SOIL and p in ON:
            s=q(x,y,z)
            if GI.get(full_(s),-1) in ON[p]: put1(x,y-1,z,s); n[0]+=1; continue
        if (p in('minecraft:bamboo','minecraft:short_grass','minecraft:fern','minecraft:pink_petals') or p.startswith('raft:') and g in SOIL) and g!=p:
            k=y
            while name(get(x,k,z) or 0).endswith(p.split(':')[1]): put1(x,k,z,'air'); k+=1; n[1]+=1
    # snow above colours the side of the ground, chorus branches show their connections
    SNOW={i for i,s in enumerate(kit.S) if s.split('[')[0].split(':')[-1] in('snow','snow_block','powder_snow')}; m=0
    ids=[i for i,s in enumerate(kit.S) if 'snowy=' in s]
    for y,z,x in np.argwhere(np.isin(kit.V,np.array(ids or [65535],kit.V.dtype))):
        s=kit.S[kit.V[y,z,x]]; w='true' if y+1<kit.V.shape[0] and int(kit.V[y+1,z,x]) in SNOW else 'false'
        if 'snowy='+w not in s: put1(int(x)-272,int(y)+32,int(z)-248,s.replace('snowy=true','snowy='+w).replace('snowy=false','snowy='+w)); m+=1
    ids=[i for i,s in enumerate(kit.S) if s.split('[')[0].split(':')[-1]=='chorus_plant']
    for y,z,x in np.argwhere(np.isin(kit.V,np.array(ids or [65535],kit.V.dtype))):
        X,Y,Z=int(x)-272,int(y)+32,int(z)-248; P={}
        for d,(a,b,c) in dict(north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0),up=(0,1,0),down=(0,-1,0)).items():
            i=get(X+a,Y+b,Z+c); q=name(i).split(':')[-1] if i else ''; P[d]='true' if q in('chorus_plant','chorus_flower') or d=='down' and q in('end_stone','chorus_nylium') else 'false'
        put1(X,Y,Z,st('chorus_plant',**P))
    # a path under a block turns to dirt; banners, lichen and ship lanterns without a hold go
    k=0; b=natural(); ids=[i for i,q in enumerate(kit.S) if re.search(r'dirt_path|_wall_banner|glow_lichen\[.*up=true|ship_lantern\[hanging=false|ship_lantern$',q)]
    for y,z,x in np.argwhere(np.isin(kit.V,np.array(ids or [65535],kit.V.dtype))&(kit.V!=b)):
        X,Y,Z=int(x)-272,int(y)+32,int(z)-248; q=kit.S[kit.V[y,z,x]]
        if 'dirt_path' in q:
            u=get(X,Y+1,Z)
            if u and kit.B.get(full_(name(u)),{}).get('solid'): put1(X,Y,Z,'coarse_dirt'); k+=1
        elif '_wall_banner' in q:
            f=q.split('facing=')[1].split(',')[0].rstrip(']'); dx,dz=D4[OPP[f]]
            if not get(X+dx,Y,Z+dz): put1(X,Y,Z,'air'); k+=1
        elif 'glow_lichen' in q:
            if not holds(get(X,Y+1,Z)) and 'up=true' in q: put1(X,Y,Z,'air'); k+=1
        elif not get(X,Y-1,Z): put1(X,Y,Z,'air'); k+=1
    return n+[m,k]
CENTRE=re.compile(r'(_fence|_wall|_pane|_chain|chain|iron_bars|_bars|_rod|bell|rope|_railing)$')
def holds(i):
    """can something hang below this block?"""
    if not i: return False
    s=kit.S[i]; n=full_(s.split('[')[0]); q=n.split(':')[1]
    if 'leaves' in q or 'lantern' in q and 'crystal' not in q or 'lamp' in q and 'crystal' not in q and 'half' in s: return False
    if q.endswith(('_slab','_stairs')) or '_slab' in q: return 'type=top' not in s and 'half=top' not in s
    if CENTRE.search(q): return 'axis=x' not in s and 'axis=z' not in s
    return bool(kit.B.get(n,{}).get('full'))
def hang():
    """lanterns, lamps and pots that hang: a chain bridges the gap to the ceiling; where there is none they stand or go"""
    n=collections.Counter(); gone=[]
    ids=[i for i,s in enumerate(kit.S) if 'hanging=true' in s and re.search('lantern|lamp|hanging_pot',s) or s.split('[')[0].endswith('hanging_pot') or 'amethyst_cluster[facing=down' in s]
    b=natural(); L=sorted(((int(y)+32,int(z)-248,int(x)-272) for y,z,x in np.argwhere(np.isin(kit.V,np.array(ids or [65535],kit.V.dtype))&(kit.V!=b))),reverse=True)
    for y,z,x in L:
        s=kit.S[get(x,y,z)]; a=get(x,y+1,z)
        if s.split('[')[0].endswith('hanging_pot'):
            if holds(a) and 'hanging=true' not in s: put1(x,y,z,s.replace('hanging=false','hanging=true')); n['pot']+=1
            continue
        if holds(a): continue
        up=kit.S[a] if a else ''
        if 'cluster' in s: put1(x,y,z,'air'); n['cluster gone']+=1; continue
        if '_slab' in up and 'type=top' in up: put1(x,y+1,z,up.replace('type=top','type=double')); n['slab']+=1; continue
        k=1
        while k<9 and (get(x,y+k,z)==0 or 'leaves' in name(get(x,y+k,z))): k+=1
        ch='iron_chain[axis=y]' if 'amethyst' not in s else 'additionallanterns:gold_chain[axis=y]'
        if k<9 and holds(get(x,y+k,z)):
            for j in range(1,k): put1(x,y+j,z,ch)
            n['chain']+=1; continue
        if 'leaves' in up: put1(x,y+1,z,ch); n['chain in leaves']+=1; continue
        g=get(x,y-1,z)
        if g and kit.B.get(full_(name(g)),{}).get('full') and 'hanging=true' in s: put1(x,y,z,s.replace('hanging=true','hanging=false')); n['stands']+=1; continue
        put1(x,y,z,'air'); n['gone']+=1; gone.append((x,y,z,s.split('[')[0]))
    return dict(n),gone[:12]
if __name__=='__main__':
    import time, d_trunk as T
    t=time.time(); T.load(); L=bad(); c=collections.Counter((q[3],q[4]) for q in L); f={}
    for q in L: f.setdefault((q[3],q[4]),q[:3])
    print(len(L),len(c),round(time.time()-t,1),'s')
    for k,n in c.most_common(100): print(n,k[0],'on',k[1],f[k])
    print('hanging things',hang())
