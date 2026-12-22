"""No dark rooms: where people can walk under a roof that the design has built and hardly any light arrives, a lamp that suits the district
hangs below the ceiling (on a chain in high rooms), shines out of a low ceiling or stands in a corner."""
import collections, re
import numpy as np
import kit
from kit import *
AL='additionallanterns:'; MW='mcwlights:'
def al(n,c=None): return AL+n+'_lantern[hanging=true,on=true]',AL+n+'_lantern[hanging=false,on=true]',(c or AL+n+'_chain')+'[axis=y]','sea_lantern'
def va(n,c='iron_chain',full='sea_lantern'): return n+'[hanging=true]',n+'[hanging=false]',c+'[axis=y]',full
def be(n,full='sea_lantern'): return n+'[is_floor=false]',n+'[is_floor=true]','iron_chain[axis=y]',full
# first match counts: x0, z0, x1, z1, y0, y1, lamp
ZONES=[(-70,-165,10,-130,188,260,va('waxed_copper_lantern','waxed_copper_chain','ochre_froglight')),
 (150,-248,272,-88,32,320,al('purpur')), (150,-88,272,78,32,320,al('normal_nether_bricks')), (112,78,272,248,32,320,be('betterend:iron_bulb_lantern_light_blue')),
 (5,-248,150,-108,150,320,va('soul_lantern')), (-36,108,112,248,100,320,va(MW+'tavern_lantern',full='ochre_froglight')), (-10,-108,150,108,32,157,al('iron','iron_chain')), (-10,-108,150,108,157,320,al('quartz')),
 (-104,138,-15,248,100,320,va('soul_lantern',full='shroomlight')), (-100,40,-10,138,100,320,al('amethyst')), (-272,-92,-170,30,100,320,('dawnoftimebuilder:red_paper_lantern',)*2+('iron_chain[axis=y]','ochre_froglight')),
 (-172,-80,-104,-12,140,320,al('quartz')), (-160,-248,-58,-140,150,320,va(MW+'covered_lantern',full='ochre_froglight')), (-272,-248,-90,-92,32,130,va('raft:ship_lantern',full='ochre_froglight')), (-272,30,-118,248,100,320,al('mossy_cobblestone'))]
# only plain building blocks may be swapped for a light or carry a standing lamp: no machine casings, drawers' trims, lifts or pads
PLAIN=re.compile(r'planks|brick|stone$|stone_|concrete|terracotta|quartz|purpur|deepslate|andesite|diorite|granite|calcite|_wood|_log|cut_copper|prismarine|tile|marble|sturdy|plating|snow_block|dirt|nylium|moss_block|boards|mud|sand$|cobble')
KEEP=re.compile(r'door|bed$|_bed|drawer|chest|barrel|furnace|table|lectern|anvil|terminal|controller|elevator')
def indoor(x,y,z):
    """soul lanterns give little light; the rooms on the winter isle get warm ones"""
    return va('lantern',full='ochre_froglight') if 5<=x<=150 and -248<=z<=-108 and y>=150 else style(x,y,z)
def style(x,y,z):
    for a,b,c,d,e,f,s in ZONES:
        if a<=x<=c and b<=z<=d and e<=y<=f: return s
    return va('lantern')
def tables():
    n=len(kit.S); em=np.zeros(n,np.uint8); op=np.zeros(n,np.uint8); air=np.zeros(n,bool); free=np.zeros(n,bool); roof=np.zeros(n,bool); wool=np.zeros(n,bool)
    for i,s in enumerate(kit.S):
        b=s.split('[')[0]; p=dict(q.split('=') for q in s.split('[')[1][:-1].split(',')) if '[' in s else {}; q=B.get(b) or {}; leaf='leaves' in b
        air[i]=not s or b.split(':')[-1] in('air','cave_air','void_air'); l=int(q.get('lmax') or 0)
        if p.get('lit')=='false' or p.get('active')=='false' or p.get('on')=='false' or p.get('powered')=='false' and 'lit' not in p and 'lamp' in b: l=0
        if b=='minecraft:light': l=int(p.get('level',15))
        elif b=='minecraft:sea_pickle': l=3+3*int(p.get('pickles',1)) if p.get('waterlogged')=='true' else 0
        elif 'candle' in b and 'candles' in p: l=3*int(p['candles']) if p.get('lit')=='true' else 0
        em[i]=l; full=bool(q.get('full')) and bool(q.get('occ')) and not leaf; op[i]=15 if full else 1; roof[i]=full; wool[i]='_wool' in b
        free[i]=air[i] or not (q.get('solid') or q.get('full') or q.get('occ') or 'water' in b or 'lava' in b)
    return em,op,air,free,roof,wool
def flood(E,O):
    """block light of everything at once"""
    L=E.copy()
    for k in range(15):
        M=L.copy()
        for ax in range(3):
            a=[slice(None)]*3; b=[slice(None)]*3; a[ax]=slice(1,None); b[ax]=slice(None,-1); a,b=tuple(a),tuple(b)
            M[a]=np.maximum(M[a],np.where(L[b]>O[a],L[b]-O[a],0)); M[b]=np.maximum(M[b],np.where(L[a]>O[b],L[a]-O[b],0))
        if (M==L).all(): break
        L=M
    return L
def shine(L,O,c,l):
    """one new light: the same rule, step by step from its cell"""
    st=collections.deque([(c,l)]); L[c]=max(L[c],l)
    while st:
        (y,z,x),v=st.popleft()
        if v<L[y,z,x]: continue
        for q in((y+1,z,x),(y-1,z,x),(y,z+1,x),(y,z-1,x),(y,z,x+1),(y,z,x-1)):
            if 0<=q[0]<L.shape[0] and 0<=q[1]<L.shape[1] and 0<=q[2]<L.shape[2]:
                w=v-int(O[q])
                if w>L[q]: L[q]=w; st.append((q,w))
def groups(bad):
    P={tuple(q) for q in np.argwhere(bad).tolist()}; out=[]
    while P:
        s=P.pop(); st=[s]; g=[s]
        while st:
            y,z,x=st.pop()
            for dy in(-1,0,1):
                for dz,dx in((0,1),(1,0),(0,-1),(-1,0)):
                    q=(y+dy,z+dz,x+dx)
                    if q in P: P.discard(q); st.append(q); g.append(q)
        out.append(g)
    return out
BOLLARD=(None,'polished_deepslate','waxed_copper_bulb[lit=true,powered=false]','waxed_cut_copper_slab[type=bottom,waterlogged=false]')
ENDPOST=('purpur_block','purpur_pillar[axis=y]','purpur_pillar[axis=y]','betterend:violecite_lantern[is_floor=true]')
PLACES=[(52,60,137,133,BOLLARD),(64,60,137,133,BOLLARD),(52,69,137,133,BOLLARD),(64,69,137,133,BOLLARD),(163,-127,173,168,ENDPOST),      # terrace of the works, islet at the End tower
 (221,127,152,148,(None,'light_gray_concrete','betterend:iron_bulb_lantern_light_blue[is_floor=true]')),(221,132,152,148,(None,'light_gray_concrete','betterend:iron_bulb_lantern_light_blue[is_floor=true]')),   # under the look-out on the mast
 (-259,27,153,149,(None,'andesite_wall','dawnoftimebuilder:stone_lantern[facing=down]')),      # the islet west of the sakura garden
 (-42,-22,138,133,(None,'quartz_pillar[axis=y]',AL+'quartz_lantern[hanging=false,on=true]')),(-45,173,132,127,(None,'mossy_cobblestone','soul_lantern[hanging=false]'))]                                      # small garden islets below the villa and the graveyard
def posts():
    """lamp posts where the roof is too far up for a lamp on a chain: eight round the End tower, some more at PLACES"""
    n=0; Q=list(PLACES)
    for k in range(8): w=np.pi*(k/4+.125); Q.append((round(220+13*float(np.cos(w))),round(-154+13*float(np.sin(w))),201,192,ENDPOST))
    for x,z,y1,y0,P in Q:
        for y in range(y1,y0,-1):
            if get(x,y,z) and B.get(name(get(x,y,z)),{}).get('full') and all(get(x,y+v,z)==0 or not B.get(name(get(x,y+v,z)),{}).get('solid') for v in(1,2,3)) and not any((x,y+v,z) in kit.BE for v in(0,1,2,3)):
                [put1(x,y+v,z,q) for v,q in enumerate(P) if q]; n+=1; break
    return n
def build(terrain=None,least=5,say=print):
    import tech, d_vault as VA
    n_=posts()
    em,op,air,free,roof,wool=tables(); V=kit.V; nm=[q.split('[')[0] for q in kit.S]; plain=np.array([bool(PLAIN.search(q)) and not q.startswith(('techreborn:','energizedpower:','storagedrawers:','toms_storage:')) for q in nm]); keep=np.array([bool(KEEP.search(q)) for q in nm]); O=op[V]; L=flood(em[V],O); F=free[V]; R=roof[V]; A=air[V]
    st_=np.array([q.endswith(('_stairs','_slab')) for q in nm]); hold=np.array([q.endswith('_stairs') and 'half=top' not in s_ or q.endswith('_slab') and 'type=top' not in s_ for q,s_ in zip(nm,kit.S)])   # steps are floors too; what a lamp may hang from besides full blocks
    J=st_[V]; HO=hold[V]|R; step=hold.copy()                                              # nothing stands on a step or a lower slab
    walk=np.zeros(V.shape,bool); walk[1:-1]=F[1:-1]&F[2:]&(R|J)[:-2]&~wool[V[:-2]]; flat=np.zeros(V.shape,bool); flat[1:]=R[:-1]
    if terrain is not None: walk[1:]&=(V[:-1]!=terrain[:-1])      # only floors the design has laid
    def ceiling(T):
        u=np.zeros(V.shape,np.uint8); acc=np.full(V.shape[1:],99,np.uint8)     # free cells from here up to the ceiling
        for y in range(V.shape[0]-1,-1,-1): acc=np.where(T[y],0,np.where(F[y],np.minimum(acc+1,99),99)).astype(np.uint8); u[y]=acc
        return u
    up=ceiling(R); leaf=np.array(['leaves' in q for q in nm])[V]; sky=np.logical_and.accumulate((F|leaf)[::-1],0)[::-1]      # open to the sky (trees do not count) ...
    for _ in range(4):       # ... or at most four steps away from it: porches, verandas, the ground under the eaves
        n_s=sky.copy(); n_s[:,1:]|=sky[:,:-1]; n_s[:,:-1]|=sky[:,1:]; n_s[:,:,1:]|=sky[:,:,:-1]; n_s[:,:,:-1]|=sky[:,:,1:]; sky|=n_s&F
    ent={(int(np.floor(e[1])),int(np.floor(e[2])),int(np.floor(e[3]))) for e in kit.ENT}; busy=set(kit.BE)|set(tech.WIRES)|set(tech.EPW)|set(VA.CABLES)|ent
    N=collections.Counter(); LAMPS=[]; left=[]; at=lambda c:(c[2]-272,c[0]+32,c[1]-248); n0=0
    def lit(bad,low,inside):
        nonlocal n0; n0+=int(bad.sum()); G_=sorted((g for g in groups(bad) if len(g)>=least),key=len,reverse=True)
        for g in G_:
            g=np.array(g); tries=0
            while True:
                D=g[L[g[:,0],g[:,1],g[:,2]]<=low]
                if len(D)<least or tries>60: break
                tries+=1; best=None
                for y,z,x in (D if len(D)<=160 else D[np.linspace(0,len(D)-1,160).astype(int)]):
                    n=int(up[y,z,x]); y,z,x=int(y),int(z),int(x)
                    if 3<=n<=14 and HO[y+n,z,x]: how='hang'; q=(y+n-1 if n<=6 else y+4,z,x)
                    elif n==2 and y+3<V.shape[0] and not A[y+3,z,x] and at((y+2,z,x)) not in busy and plain[V[y+2,z,x]]: how='ceil'; q=(y+2,z,x)
                    else: how='stand'; q=(y,z,x)
                    if how!='ceil' and (not A[q] or at(q) in busy): continue
                    if how=='hang' and n>6 and (not A[y+4:y+n,z,x].all() or any(at((v,z,x)) in busy for v in range(y+4,y+n))): continue
                    if how=='stand' and (not A[y+1,z,x] or not plain[V[y-1,z,x]] or step[V[y-1,z,x]] or sum(R[y,z+b,x+a] for a,b in((0,1),(1,0),(0,-1),(-1,0)))<1 or any(keep[V[y,z+b,x+a]] or at((y,z+b,x+a)) in busy for a,b in((0,1),(1,0),(0,-1),(-1,0)))): continue     # beside a wall, not in front of a door or a machine
                    s=int((np.abs(D-np.array((y,z,x))).sum(1)<=9).sum())*(1. if how!='stand' else .6)
                    if best is None or s>best[0]: best=(s,how,q,n,(y,z,x))
                if best is None and inside:         # stair shafts and corners: a block of the wall itself shines, above the head
                    for y,z,x in (D if len(D)<=160 else D[np.linspace(0,len(D)-1,160).astype(int)]):
                        y,z,x=int(y),int(z),int(x)
                        for a,b in((0,1),(1,0),(0,-1),(-1,0)):
                            for v in(2,1):
                                q=(y+v,z+b,x+a)
                                if not(0<=q[0]<V.shape[0] and 0<=q[1]<V.shape[1] and 0<=q[2]<V.shape[2]) or not F[y+v,z,x] or not R[q] or not plain[V[q]] or at(q) in busy or terrain is not None and V[q]==terrain[q]: continue
                                s=int((np.abs(D-np.array((y,z,x))).sum(1)<=9).sum())+(v==2)*.5
                                if best is None or s>best[0]: best=(s,'wall',q,0,(y+v,z,x))
                if best is None: break
                _,how,q,n,(y,z,x)=best; X,Y,Z=at(q); h,fl,ch,fu=(indoor if inside else style)(X,Y,Z)
                if how=='hang':
                    put1(X,Y,Z,h)
                    for v in range(q[0]+1,y+n): put1(X,v+32,Z,ch); A[v,z,x]=False
                elif how=='stand': put1(X,Y,Z,fl)
                else: put1(X,Y,Z,fu); O[q]=15
                l=int(B[name(get(X,Y,Z))].get('lmax') or 0); A[q]=False; busy.add((X,Y,Z)); LAMPS.append((X,Y,Z,how)); N[how]+=1; before=len(D)
                if how in('ceil','wall'): L[q]=l; R[q]=False; [shine(L,O,(q[0]+dy,q[1]+dz,q[2]+dx),l-int(O[q[0]+dy,q[1]+dz,q[2]+dx])) for dy,dz,dx in((-1,0,0),(1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)) if O[q[0]+dy,q[1]+dz,q[2]+dx]<15]
                else: shine(L,O,q,l)
            D=g[L[g[:,0],g[:,1],g[:,2]]<=low]
            if len(D)>=least: a=D.min(0); b=D.max(0); left.append((len(D),(int(a[2])-272,int(a[0])+32,int(a[1])-248),(int(b[2])-272,int(b[0])+32,int(b[1])-248)))
    lit(walk&flat&(up<=40)&(L<=3),3,False); up=ceiling(R|J); room=walk&(up<=40)&~sky; hollow=np.zeros(V.shape,bool); hollow[:,138+248:,-104+272:-15+272]=True      # everywhere: no darkness; in the rooms: good light, dimmer on the haunted hill
    lit(room&hollow&(L<=4),4,True); lit(room&~hollow&(L<=6),6,True)
    import d_night; busy|=set(kit.BE); d_night.outdoor(L,O,F,R,A,busy,terrain,say); d_night.fireflies(L,F,R,A,busy,terrain,say=say)
    say('lamp posts',n_,'| lamps',dict(N),'| dark cells before',n0,'| places still dark',len(left),left[:25]); return LAMPS
if __name__=='__main__':
    import sys, pickle, time, tech; t=time.time(); f=sys.argv[1]
    d=np.load(f,allow_pickle=True); m=np.array([sid(str(q)) for q in d['s']],np.uint16); kit.V[:]=m[d['v']]; P=pickle.load(open(f.replace('.npz','.pkl'),'rb')); kit.BE.update(P['BE']); kit.ENT.extend(P['ENT']); tech.WIRES.update(P['WIRES']); tech.EPW.update(P['EPW'])
    import d_vault; d_vault.CABLES.update(P['CABLES']); del d,P; T=np.load('../terrain/all.npz',allow_pickle=True); q_=np.array([sid(str(q)) for q in T['s']],np.uint16); tm=T['v']; tm=q_[tm]; del T; print('loaded',round(time.time()-t,1),flush=True)
    H=build(tm); print(round(time.time()-t,1),'s',kit.UNKNOWN); pickle.dump(H,open('../lamps.pkl','wb')); np.savez('../lamp.npz',v=kit.V,s=np.array(kit.S,object)); print(collections.Counter(name(get(*h[:3])) for h in H).most_common(20))
