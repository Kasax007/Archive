"""Tools for repairs in a base that is already in use: single cells, data merged into machines that keep everything else, cables placed with block updates."""
import kit
from kit import *
MERGE=[]      # (x,y,z,id,data): merged into the block that stands there, everything else in it stays
WAKE=set()    # cells placed with block updates (cables: they and their neighbours work out their connections)
KILL=[]       # (type,x,y,z,radius): things of my own design to take away (captions)
OLDBE={}      # block data as it stands live
VEC=dict(down=(0,-1,0),up=(0,1,0),north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0))
def merge(x,y,z,nb): MERGE.append((x,y,z,name(get(x,y,z)),nb))
def wake(x,y,z,s,data=None): put1(x,y,z,s,data); WAKE.add((x,y,z))
def isname(p,*w): n=name(get(*p)); return any(q in n for q in w)
def tomlike(p):
    n=name(get(*p)); return n.startswith('toms_storage:') and any(q in n for q in('cable','inventory_connector','interface','proxy','emitter'))
def tomstate(p):
    """the six sides of a storage cable at p as the game sets them"""
    r={}
    for d,(a,b,c) in VEC.items():
        q=(p[0]+a,p[1]+b,p[2]+c); s=kit.S[get(*q)]; ok=tomlike(q)
        if ok and 'cable_connector' in s and 'facing='+{'up':'down','down':'up','north':'south','south':'north','west':'east','east':'west'}[d] in s: ok=False      # a cable connector is not joined on the side it looks at
        r[d]='true' if ok else 'false'
    return r
def tom(cells,framed={}):
    """storage cables in the cells (framed: cell -> look as data); the old cables beside them get their new side"""
    cells=[tuple(c) for c in cells]; wet={c:isname(c,'minecraft:water') or 'waterlogged=true' in kit.S[get(*c)] for c in cells}
    for c in cells: put1(*c,'toms_storage:inventory_cable_framed' if c in framed else 'toms_storage:inventory_cable')
    for c in cells:
        if c in framed: wake(*c,st('toms_storage:inventory_cable_framed',**tomstate(c)),'{block:%s}'%framed[c])
        else: wake(*c,st('toms_storage:inventory_cable',waterlogged='true' if wet[c] else 'false',**tomstate(c)))
    for c in cells:
        for a,b,e in VEC.values(): resee((c[0]+a,c[1]+b,c[2]+e))
def pulse():
    """A storage net remembers its cables from the first look (InventoryCableNetwork): a part that was not loaded then stays missing until something in it looks again, and only connectors and interfaces do that by themselves.
    After a restart of the server only the forced chunks are there.  So every piece of a line that passes through a chunk which is not always loaded gets a cable connector that looks at plain rock: no use of its own, but it joins the parts again."""
    import json
    from collections import defaultdict
    base=kit.__file__.rsplit('/',2)[0]; P=json.load(open(base+'/private.json')); FC=json.load(open(base.rsplit('/',1)[0]+'/req2/live/fc.json'))['minecraft:overworld']
    LOAD={(a+i,b+j) for a,b in FC for i in range(-2,3) for j in range(-2,3)}; ch=lambda p:((p[0]+P['ox'])//16,(p[2]+P['oz'])//16)
    ID=[i for i,s in enumerate(kit.S) if re.match(r'^toms_storage:inventory_(cable|connector|interface)',s)]; C={(int(x)-HX,int(y)+Y0,int(z)-HZ) for y,z,x in np.argwhere(np.isin(kit.V,np.array(ID,kit.V.dtype)))}
    OPP_=dict(up='down',down='up',north='south',south='north',west='east',east='west'); fac=lambda s:(re.search(r'facing=(\w+)',s) or [0,''])[1] if 'cable_connector' in s else ''; SOF={c:kit.S[get(*c)] for c in C}
    def ne(p): return [(q,d) for d,(a,b,c) in VEC.items() for q in[(p[0]+a,p[1]+b,p[2]+c)] if q in C and fac(SOF[p])!=d and fac(SOF[q])!=OPP_[d]]
    seen=set(); n=[]
    for c in sorted(C):
        if c in seen or ch(c) in LOAD: continue
        q=[c]; seen.add(c); piece=[]; out=set()
        while q:
            x=q.pop(); piece.append(x)
            for r,_ in ne(x):
                if ch(r)!=ch(c): out.add(r)
                elif r not in seen: seen.add(r); q.append(r)
        if len(out)<2 or any('connector' in SOF[x] or 'interface' in SOF[x] for x in piece): continue
        best=None
        for x in piece:
            for d,(a,b,e) in VEC.items():
                r=(x[0]+a,x[1]+b,x[2]+e); o=kit.B.get(name(get(*r)),{})
                if r in C or not (o.get('full') and o.get('occ') and o.get('cls','').split('.')[-1] in('Block','RotatedPillarBlock','GrassBlock','DropExperienceBlock')): continue
                k=(SOF[x].startswith('toms_storage:inventory_cable_framed'),len(ne(x))!=2,x); best=min(best,(k,x,d)) if best else (k,x,d)
        assert best,('no cell for a pulse connector',piece[:3],len(piece)); _,x,d=best; fr='_framed' if best[0][0] else ''
        wake(*x,st('toms_storage:inventory_cable_connector'+fr,facing=d,**{k:v for k,v in tomstate(x).items() if k!=d}),kit.BE.get(x) if fr else None); n.append((x,d,'painted' if fr else 'hidden'))
    print('pulse connectors',len(n),n); return n
def resee(q):
    """an old storage cable beside a changed cell: only its sides change"""
    n=name(get(*q))
    if n in('toms_storage:inventory_cable','toms_storage:inventory_cable_framed','toms_storage:inventory_cable_connector'):
        s=kit.S[get(*q)]; b,_,p=s.partition('['); p=dict(kv.split('=') for kv in p[:-1].split(',')); f=p.get('facing'); p.update(tomstate(q))
        if f: p[f]='false'
        new=b+'['+','.join(f'{k}={v}' for k,v in p.items())+']'
        if sid(new)!=get(*q): kit.V[q[1]-Y0,q[2]+HZ,q[0]+HX]=sid(new); WAKE.add(q)
def look(p):
    """block state at p as data for a painted cable"""
    s=kit.S[get(*p)]; b,_,q=s.partition('['); q=[kv.split('=') for kv in q[:-1].split(',')] if q else []
    return '{id:"%s"%s}'%(b,',properties:{'+','.join(f'{k}:"{v}"' for k,v in q)+'}' if q else '')
def slots(*P): return '{Items:['+','.join('{Slot:%db,id:"%s",count:%d}'%q for q in P)+']}'
def over(n): return 'Upgrades:'+slots(*[(i,'techreborn:overclocker_upgrade',1) for i in range(n)])
def mods(speed=0,energy=0,cap=0,ej=0,pull=0,first=0): return 'upgrade_module_inventory:'+slots(*[(i,'energizedpower:%s_upgrade_module_%d'%(k,v),1) for i,(k,v) in enumerate((('speed',speed),('energy_efficiency',energy),('energy_capacity',cap),('item_ejector',ej),('item_pulling',pull))) if v])
