"""Last pass over the whole design: everything has to stay the way it is once the world starts to tick.
Two-part blocks get their second half, unsupported sand becomes stone, ice near lamps becomes packed ice, copper is waxed, corals touch water,
and blocks whose look depends on their neighbours get the state the game itself would give them (settle.json, written by mksettle.py)."""
import json,re,collections
import numpy as np
import kit
from kit import *; from arch import D4,OPP
import d_soil
N=collections.Counter()
def own(): return kit.V!=d_soil.natural()
def cells(rx,m=None,full=False):
    """cells whose id (or whole state) matches; m = mask"""
    r=re.compile(rx); ids=[i for i,q in enumerate(kit.S) if q and r.search(q if full else q.split('[')[0])]
    W=np.isin(kit.V,np.array(ids or [65535],kit.V.dtype)); W=W&m if m is not None else W
    return [(int(x)-HX,int(y)+Y0,int(z)-HZ) for y,z,x in np.argwhere(W)]
def state(x,y,z): i=get(x,y,z); return kit.S[i] if i else ''
def prop(s,k): m=re.search(r'[\[,]%s=([^,\]]+)'%k,s); return m[1] if m else None
def swap(s,**p):
    for k,v in p.items(): s=re.sub(r'(?<=[\[,])%s=[^,\]]+'%k,f'{k}={v}',s)
    return s
FREE=re.compile(r'(^|:)(air|cave_air|void_air|water|lava|bubble_column|fire|soul_fire|seagrass|tall_seagrass|kelp|kelp_plant|short_grass|snow|vine)$')
def free(x,y,z): s=state(x,y,z); return not s or bool(FREE.search(s.split('[')[0]))
def halves(m):
    """upper and lower halves belong together"""
    REPL={'cobblefurnies:mini_topiary':'cobblefurnies:potted_pothos','cobblefurnies:bonsai_plant':'cobblefurnies:potted_pothos'}
    for x,y,z in cells(r'\[(.*,)?half=lower',m,True):
        s=state(x,y,z); u=state(x,y+1,z); i=s.split('[')[0]
        if u.split('[')[0]==i and 'half=upper' in u: continue
        if not u or u.endswith(':air') or u=='air': put1(x,y+1,z,s.replace('half=lower','half=upper')); N['upper half']+=1
        else: put1(x,y,z,REPL.get(i,'air')); N['half without room '+i]+=1
    for x,y,z in cells(r'\[(.*,)?half=upper',own(),True):
        s=state(x,y,z); u=state(x,y-1,z)
        if u.split('[')[0]!=s.split('[')[0]: put1(x,y,z,'air'); N['upper half alone '+s.split('[')[0]]+=1
    w=own(); w[:-1]=w[1:]&~w[:-1]; w[-1]=False      # wild plants whose upper half the design has replaced
    for x,y,z in cells(r'\[(.*,)?half=lower',w,True):
        s=state(x,y,z)
        if state(x,y+1,z).split('[')[0]!=s.split('[')[0]: put1(x,y,z,'air'); N['lower half alone '+s.split('[')[0]]+=1
    for x,y,z in cells(r'^graveyard:.*(coffin|sarcophagus)\[.*part=foot',m,True):
        s=state(x,y,z); f=prop(s,'facing')
        for g in [f]+[q for q in D4 if q!=f]:
            a,b=x+D4[g][0],z+D4[g][1]; h=state(a,y,b)
            if h.split('[')[0]==s.split('[')[0] and 'part=head' in h: break
            if get(a,y,b)==0 and get(a,y-1,b): put1(x,y,z,swap(s,facing=g)); put1(a,y,b,swap(s,facing=g,part='head')); N['coffin']+=1; break
        else: put1(x,y,z,'graveyard:skull_pile' if 'graveyard:skull_pile' in B else 'air'); N['coffin without room']+=1
SOLID=[(r'^minecraft:(suspicious_)?sand$','sandstone'),(r'^minecraft:red_sand$','red_sandstone'),(r'^minecraft:(suspicious_)?gravel$',lambda x,y,z:'cobbled_deepslate' if y<130 and x>30 else 'andesite'),(r'^raft:shell_sand$','raft:coral_stone'),
       (r'^betterend:endstone_dust$','end_stone'),(r'_concrete_powder$',None)]
def falling(m):
    """sand and gravel over a hollow would fall; from the bottom up, so that whole columns are looked at"""
    for rx,to in SOLID:
        for x,y,z in sorted(cells(rx,m),key=lambda c:c[1]):
            if not free(x,y-1,z): continue
            s=state(x,y,z); t=s.replace('_powder','') if to is None else to(x,y,z) if callable(to) else to; put1(x,y,z,t); N['loose '+s.split(':')[-1]]+=1
def corals(m):
    """live coral blocks need water on one side"""
    for x,y,z in cells(r'^minecraft:(tube|brain|bubble|fire|horn)_coral_block$',m):
        if not any(re.search(r'water|kelp|seagrass',state(x+a,y+b,z+c)) and 'waterlogged=false' not in state(x+a,y+b,z+c) for a,b,c in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))): put1(x,y,z,'raft:coral_stone'); N['dry coral']+=1
def seep(m):
    """plants that hold water beside a dry room or tunnel under the sea would flood it"""
    for x,y,z in cells(r'^minecraft:(sea_pickle|seagrass|tall_seagrass|kelp|kelp_plant|bubble_column|(dead_)?(tube|brain|bubble|fire|horn)_coral(_fan|_wall_fan)?)$',m):
        if 'waterlogged=false' in state(x,y,z) or not any(get(x+a,y+b,z+c)==0 for a,b,c in((1,0,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1))): continue
        q=state(x,y-1,z); put1(x,y,z,q if q and B.get(q.split('[')[0],{}).get('full') else 'raft:tidestone_bricks'); N['sealed']+=1
def weather(m):
    """copper without wax turns green, ice beside lamps melts, leaves without a trunk fall, vines and bamboo grow on"""
    M={}
    for i,q in enumerate(kit.S):
        n=q.split('[')[0]
        if re.match(r'minecraft:(?!waxed_)((exposed|weathered|oxidized)_)?(cut_copper|copper|chiseled_copper|lightning_rod)',n) and n.replace('minecraft:','minecraft:waxed_') in B: M[i]=(q.replace('minecraft:','minecraft:waxed_'),'waxed')
        elif 'persistent=false' in q: M[i]=(q.replace('persistent=false','persistent=true'),'leaves')
        elif n=='minecraft:bamboo' and 'stage=0' in q: M[i]=(q.replace('stage=0','stage=1'),'bamboo')
        elif n=='betterend:emerald_ice': M[i]=('betterend:dense_emerald_ice','emerald ice')
    for i,(t,k) in M.items():
        w=(kit.V==i)&m; c=int(w.sum())
        if c: kit.V[w]=sid(t); N[k]+=c
    L=np.array([0 if not q else light(q) for q in kit.S],np.uint8)[kit.V]
    for x,y,z in cells(r'^minecraft:ice$',m):
        b=L[max(0,y-Y0-4):y-Y0+5,max(0,z+HZ-4):z+HZ+5,max(0,x+HX-4):x+HX+5]; g=np.indices(b.shape); c=(min(4,y-Y0),min(4,z+HZ),min(4,x+HX)); d=sum(abs(g[k]-c[k]) for k in range(3))
        if (b.astype(int)-d).max()>=11: put1(x,y,z,'packed_ice'); N['ice near a lamp']+=1
def light(q):
    o=B.get(q.split('[')[0]); 
    if not o: return 0
    l=int(o.get('lmax',o.get('light',0)) or 0); return 0 if 'lit=false' in q else l
def flowers(m):
    """hanging blossoms need leaves or a blossom above them; their shape follows from the neighbours"""
    T='betterend:tenanea_flowers'; C=sorted(cells('^'+T+'$',m),key=lambda c:-c[1])
    for x,y,z in C:
        u=state(x,y+1,z).split('[')[0]
        if u!=T and 'leaves' not in u: put1(x,y,z,'air'); N['blossom without hold']+=1
    for x,y,z in C:
        if state(x,y,z).split('[')[0]!=T: continue
        a=state(x,y+1,z).split('[')[0]==T; b=state(x,y-1,z).split('[')[0]==T; put1(x,y,z,f"{T}[shape={'bottom' if not b else 'middle' if a else 'top'}]")
def chorus(m):
    for x,y,z in cells(r'^minecraft:chorus_plant$',m):
        s=state(x,y-1,z).split('[')[0]; ok=s in('minecraft:chorus_plant','minecraft:end_stone','betterend:chorus_nylium')
        side=[(x+a,z+c) for a,c in D4.values() if state(x+a,y,z+c).split('[')[0]=='minecraft:chorus_plant']
        if not ok: ok=any(state(a,y-1,c).split('[')[0] in('minecraft:chorus_plant','minecraft:end_stone') for a,c in side)
        if not ok: N['chorus without hold']+=1
WOODY={'minecraft:oak_leaves':'oak_wood','minecraft:jungle_leaves':'jungle_wood','minecraft:azalea_leaves':'oak_wood','minecraft:flowering_azalea_leaves':'oak_wood','minecraft:mangrove_leaves':'mangrove_wood','minecraft:acacia_leaves':'acacia_wood'}
def vines(m):
    """hanging vines: a firm block above the first one (a branch inside the leaves), the growing tip only at the lower end"""
    for v in('cave_vines','weeping_vines'):
        r=re.compile('^minecraft:'+v+'(_plant)?$'); own_=lambda x,y,z:bool(r.match(state(x,y,z).split('[')[0]))
        for x,y,z in sorted(cells(r.pattern,m),key=lambda c:-c[1]):
            u=state(x,y+1,z).split('[')[0]
            if not own_(x,y+1,z):
                if u in WOODY: put1(x,y+1,z,WOODY[u]); N['branch over vines']+=1
                elif free(x,y+1,z): put1(x,y,z,'air'); N['vine without hold']+=1; continue
            b=prop(state(x,y,z),'berries'); tip=not own_(x,y-1,z)
            t=(v+'[age=25%s]'%(',berries='+b if b else '') if tip else v+'_plant'+(f'[berries={b}]' if b else ''))
            if state(x,y,z)!=kit.S[sid(t)]: put1(x,y,z,t); N['vine tip']+=1
SIDE=dict(down=(0,-1,0),up=(0,1,0),north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0))
def joins(s,d):
    """does the storage block with state s take a cable that comes from its side opposite to d?"""
    n=s.split('[')[0]; f=prop(s,'facing')
    if n in('toms_storage:inventory_cable','toms_storage:inventory_cable_framed','toms_storage:inventory_connector','toms_storage:inventory_interface'): return True
    if n=='toms_storage:inventory_cable_connector': return SIDE[f]!=tuple(-q for q in SIDE[d])
    if n in('toms_storage:basic_inventory_hopper','toms_storage:level_emitter'): return SIDE[f] in(SIDE[d],tuple(-q for q in SIDE[d]))
    return False
def connectors(m):
    """storage connectors reach to the block they look at and to every storage cable beside them"""
    for x,y,z in cells('^toms_storage:inventory_cable_connector$',m):
        s=state(x,y,z); f=prop(s,'facing'); t=swap(s,**{d:'true' if d==f or joins(state(x+a,y+b,z+c),d) else 'false' for d,(a,b,c) in SIDE.items()})
        if t!=s: put1(x,y,z,t,kit.BE.get((x,y,z))); N['connector']+=1
def orphans():
    """wild plants whose ground the design has changed into something they cannot live on"""
    b=d_soil.natural(); wild=kit.V==b; moved=np.zeros_like(wild); moved[1:]=~wild[:-1]; W=wild&moved; ids=[]; need={}
    for i,s in enumerate(kit.S):
        n=d_soil.full_(s.split('[')[0]) if s else ''
        if i and ('half=upper' in s or n in d_soil.ON and d_soil.ON[n]!='any' and 'hanging=true' not in s): ids.append(i); need[i]=(n,'half=upper' in s,None if 'half=upper' in s else set(d_soil.ON[n]))
    for y,z,x in np.argwhere(np.isin(kit.V,np.array(ids or [65535],kit.V.dtype))&W):
        X,Y,Z=int(x)-HX,int(y)+Y0,int(z)-HZ; s=state(X,Y,Z)
        if int(kit.V[y,z,x]) not in need: continue      # its lower half has gone a moment ago
        n,up,al=need[int(kit.V[y,z,x])]; g=d_soil.full_(state(X,Y-1,Z).split('[')[0])
        if (g==n) if up else d_soil.GI.get(g,-1) in al: continue
        wet='seagrass' in n or 'kelp' in n or 'waterlogged=true' in s; k=Y
        while d_soil.full_(state(X,k,Z).split('[')[0])==n: put1(X,k,Z,'water[level=0]' if wet else 'air'); k+=1; N['wild plant without ground']+=1
def table():
    """states the game gave these blocks in a test build; only where the design is still the same"""
    for x,y,z,o,n in json.load(open('settle.json')):
        if state(x,y,z)==o: be=kit.BE.get((x,y,z)); put1(x,y,z,n,be); N['settled state']+=1
def single():
    """places that need another block"""
    for y in range(69,77): put1(-122,y,-118,'waxed_weathered_copper')     # firm wall behind the ladder of the wind turbine
    for x,y,z,s in((48,146,121,'coarse_dirt'),(49,146,121,'coarse_dirt'),(48,145,204,'coarse_dirt'),(30,146,194,'coarse_dirt'),(13,147,167,'coarse_dirt'),(20,147,167,'coarse_dirt'),(22,147,167,'coarse_dirt'),(60,146,171,'coarse_dirt'),(45,146,180,'coarse_dirt'),
                   (-115,174,-201,'ubesdelight:halo_halo_feast[facing=west]'),(-115,174,-200,'ubesdelight:milk_tea_ube_feast[facing=west]'),(-81,174,-182,'ubesdelight:leche_flan_feast'),(-115,174,-195,'potted_flowering_azalea_bush'),(-81,174,-175,'candle[candles=3,lit=true]'),
                   (-87,174,-209,'amethyst_block'),(-86,174,-209,'potted_allium'),(-142,64,-155,'raft:sweet_potatoes[age=3]')):
        if get(x,y,z): put1(x,y,z,s); N['single place']+=1
    for z in range(149,161):   # frame of the field beside the glasshouse
        if not B.get(state(26,147,z).split('[')[0],{}).get('full') and 'water' in state(25,147,z): put1(26,147,z,'stripped_oak_log[axis=z]'); N['field frame']+=1
    # the portal to the raft world: whole frame, whole surface
    RA='raft:'; x0=[c for c in cells(r'^raft:raft_portal$')]
    if x0:
        cx=round(sum(c[0] for c in x0)/len(x0)); y0=min(c[1] for c in x0); z=x0[0][2]
        for u in range(-2,3):
            for v in range(-1,4): put1(cx+u,y0+v,z,RA+'driftwood_portal_frame' if abs(u)==2 or v in(-1,3) else RA+'raft_portal[axis=x]')
        N['raft portal']+=1
def levees(m):
    """lava only runs on along its own channel: every open side of a lava spring gets a bank of cooled rock"""
    C=[c for c in cells(r'^minecraft:lava$',m) if c[1]>63 and 'level=0' in state(*c)]; S_=set(C)
    for x,y,z in sorted(C,key=lambda c:-c[1]):
        o=[(a,c) for a,c in D4.values() if free(x+a,y,z+c) and 'lava' not in state(x+a,y,z+c)]
        if len(o)==4 and (x,y-1,z) in S_: put1(x,y,z,'air'); N['lava drop']+=1; continue
        for a,c in o:
            if any((x+a,y-k,z+c) in S_ and all(free(x+a,y-j,z+c) for j in range(1,k)) for k in(1,2,3,4,5)): continue
            for k in range(4):
                if not free(x+a,y-k,z+c): break
                r=rnd(x+a,y-k,z+c,77); put1(x+a,y-k,z+c,'magma_block' if r<.3 else 'blackstone' if r<.7 else 'basalt[axis=y]'); N['bank']+=1
def build():
    N.clear(); m=own(); single(); halves(m); levees(own()); m=own(); falling(m); corals(m); seep(m); flowers(m); weather(own()); chorus(own()); vines(own()); orphans(); table(); connectors(own()); print('settled',dict(N),flush=True)
