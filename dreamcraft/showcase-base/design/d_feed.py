"""The feed: the new factory keeps the older halls, the generators and the second reactor supplied for good.  Run on the canvas d_auto (now2 + island).  Local coordinates.
SUPPLY (net of the factory) -> 12 network hoppers -> net of the Tech Isle (only while the factory has matter to spare);  SUPPLY -> 8 hoppers -> FEED, a small net of its own that ends at the generators and at the west wall of the voltage hall;
helium-3 goes the other way.  All of it lies in the rock under the park of the Tech Isle."""
import ctypes, json, re
import numpy as np
import kit, fixkit, d_trunk as TR
from kit import *; from tech import *
TI=['redstone_ore','oak_wood','packed_ice','diamond_dust','tnt','deuterium_cell','tritium_cell','energizedpower:tin_ingot','helium_cell','copper_ingot','gold_ingot','raw_iron']
FEED=['charcoal','coal','hydrogen_cell','lava_cell','heliumplasma_cell','amethyst_shard','sand','oak_wood']
TRI={'diamond_dust','deuterium_cell','tritium_cell','helium_cell','hydrogen_cell','lava_cell','heliumplasma_cell','helium3_cell','cell'}
full=lambda i: i if ':' in i else ('techreborn:' if i in TRI else 'minecraft:')+i
MODS=[]                     # (x,y,z,block,command with @P@ and @OLD@): fine changes that must keep the live content
def modify(x,y,z,cmd): MODS.append((x,y,z,name(get(x,y,z)),cmd))
CC='toms_storage:inventory_cable_connector'
near6=((0,0,0),(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))
MACHINE=re.compile(r'^(storagedrawers|techreborn|energizedpower|rftools\w*|toms_storage|easy_mob_farm|wirelesschargers|tesseract)')
def toms():
    T_=[i for i,s in enumerate(kit.S) if s.startswith('toms_storage:') and any(q in s for q in('cable','inventory_connector','terminal','interface','proxy','emitter','hopper'))]
    return {(int(x)-HX,int(y)+Y0,int(z)-HZ) for y,z,x in np.argwhere(np.isin(kit.V,np.array(T_,kit.V.dtype)))}
def way(src,tgt,own,y0=120,y1=160,say=''):
    """the cheapest hidden way from the cables src to one of the cells tgt; own = the cells of this net, every other net and everything of a machine keeps one cell of distance"""
    TR.T_=TR.table(); cost,hid=TR.costs(y0,y1); ny,nz,nx=cost.shape; idx=lambda c:((c[1]-y0)*nz+(c[2]+248))*nx+(c[0]+272)
    M=np.array([i for i,s in enumerate(kit.S) if s and MACHINE.match(s)],kit.V.dtype); cost[np.isin(kit.V[y0-32:y1-32],M)]=0
    for x,y,z in toms()-own:
        for a,b,e in near6:
            if y0<=y+b<y1: cost[y+b-y0,z+e+248,x+a+272]=0
    t=np.zeros(ny*nz*nx,np.uint8)
    for c in tgt:
        cost[c[1]-y0,c[2]+248,c[0]+272]=2; t[idx(c)]=1
    s=np.array([idx(c) for c in src if y0<=c[1]<y1],np.uint32); out=np.zeros(20000,np.uint32); tot=ctypes.c_int64()
    n=TR.LIB.route(cost.ctypes.data,ny,nz,nx,s.ctypes.data,len(s),t.ctypes.data,out.ctypes.data,len(out),ctypes.byref(tot)); assert n>0,('no way',say,tgt)
    W=[(int(q%nx)-272,int(q//(nx*nz))+y0,int(q//nx%nz)-248) for q in out[:n]]; new=[c for c in W if c not in own]; fr={}; vis=air=0
    for c in new:
        if get(*c):
            h=bool(hid[c[1]-y0,c[2]+248,c[0]+272]); vis+=not h
            if not h: fr[c]=fixkit.look(c)
        else: air+=1; l=TR.near(c); fr[c]=TR.data(l) if l else fixkit.look((190,150,95))
    print(say,len(new),'cells, painted',vis,'in the air',air,'price',tot.value,'from',W[-1],'to',W[0]); return new,fr
def nets():
    T_=[i for i,s in enumerate(kit.S) if s.startswith('toms_storage:inventory_cable') and 'connector' not in s]; C={(int(x)-HX,int(y)+Y0,int(z)-HZ) for y,z,x in np.argwhere(np.isin(kit.V,np.array(T_,kit.V.dtype)))}; return TR.comps(C)
def conn(c,f,seen=True,prio=None):
    """a cable connector that looks to f; seen: painted like the block it replaces"""
    l=fixkit.look(c) if seen and get(*c) else None; c=tuple(c); fixkit.wake(*c,(CC+'_framed' if l else CC)+f'[facing={f}]','{block:%s}'%l if l else None); LATE.append((c,f,l)); return c
LATE=[]
def settle():
    for c,f,l in LATE: fixkit.wake(*c,st(CC+'_framed' if l else CC,facing=f,**{k:v for k,v in fixkit.tomstate(c).items() if k!=f}),'{block:%s}'%l if l else None)
OPP=dict(up='down',down='up',north='south',south='north',west='east',east='west')
def drawer(x,y,z,goods,ups,lock=3):
    """what a supply drawer holds from now on: goods = [(item,count or None = as many as there are)], ups = its storage upgrades"""
    U='[%s]'%','.join(f'{{Slot:{k}b,id:"storagedrawers:{u}_upgrade",count:1}}' for k,u in enumerate(ups)); return '{Drawers:[%s],Upgrades:%s,Lock:%db}'%(','.join('{Item:{id:"%s",count:1},Count:%d}'%(full(i),n) for i,n in goods),U,lock)
MULT=dict(obsidian_storage=2,copper_storage=4,iron_storage=8,gold_storage=16,emerald_storage=64,diamond_storage=256)
def cap(item,ups,n=1): return (32//n)*(16 if item.endswith('_cell') or item=='cell' else 64)*(sum(MULT[u] for u in ups if u in MULT) or 1)
def refill(x,y,z,item,ups,has):
    """one good, filled to the brim: from here on the factory only has to replace what is used"""
    n=cap(item,ups); assert n>=has,(x,y,z,item,n,has); q=fixkit.OLDBE.get((x,y,z)); assert q and q['Drawers'][0]['Item']['id'].split(':')[-1]==item.split(':')[-1],(x,y,z,item,q and q['Drawers'][0]); fixkit.merge(x,y,z,drawer(x,y,z,[(q['Drawers'][0]['Item']['id'],n)],ups)); FULL.append((x,y,z,item,has,n))
FULL=[]
# ------------------------------------------------------------------ the chamber
YC,ZC=143,178
GATE=256                    # of 512: with less matter than this in every matter drawer of the factory the feed waits, the factory's own products go first
def chamber():
    """x 153..168: the net of the isle in the middle (x 155..161), the feed net beside it (x 163..), supply cables north, south and on top; three rows of network hoppers per target.
    Two lines of redstone lie on the stones above the hoppers: a level emitter that looks at the matter in the factory stops them all"""
    y,z=YC,ZC; TIx=(158,159,160,161); Fx=(163,164,165); box=[(a,b,c) for a in range(152,170) for b in range(y-3,y+6) for c in range(z-3,z+4) if b<y+4 or c==z]
    bad=[(c,name(get(*c))) for c in box if name(get(*c)).split(':')[-1] not in('stone','gray_concrete','rooted_dirt','coarse_dirt','dirt','grass_block')]; assert not bad,bad[:8]; assert name(get(160,149,z))=='toms_storage:inventory_cable'
    ti=[(a,y,z) for a in range(155,162)]+[(155,b,z) for b in range(y+1,y+4)]+[(a,y+4,z) for a in range(155,169)]+[(160,b,z) for b in range(y+5,149)]+[(168,y+3,z),(168,y+2,z)]
    fe=[(a,y,z) for a in Fx]+[(167,y,z),(168,y,z)]
    sup=[(a,y,c) for a in range(157,167) for c in(z-2,z+2)]+[(a,y+2,z) for a in range(158,167)]+[(166,y+2,z-1),(166,y+2,z-2),(166,y+1,z-2)]+[(157,b,c) for b in(y+1,y+2) for c in(z-2,)]+[(157,y-1,c) for c in(z-2,z+2)]+[(157,y-2,c) for c in(z-2,z-1,z,z+1,z+2)]+[(a,y-2,z) for a in range(153,157)]
    for goods,X in((TI,TIx),(FEED,Fx)):
        P=[(a,)+q for a in X for q in((y,z-1,'south'),(y,z+1,'north'),(y+1,z,'down'))]
        for i,(a,b,c,f) in zip(goods,P): intake(a,b,c,full(i),f); GATED.append((a,b,c))
    emitter(157,y+2,z-1,'south','techreborn:uu_matter',GATE,less=True)       # back to the supply cable in the north; before it a stone that carries the signal to the southern line
    W='minecraft:redstone_wire[east=%s,north=%s,power=0,south=%s,west=%s]'
    for a in range(158,166): put1(a,y+2,z-1,W%('side','none','none','side'))
    for a in range(157,166): put1(a,y+2,z+1,W%('side','none','none','side'))
    intake(168,y+1,z,'energizedpower:iron_dust','down')                  # raw iron -> dust in the net of the isle -> ingots in the furnace that the feed serves
    intake(154,y,z,full('helium3_cell'),'west'); put1(153,y,z,'storagedrawers:pale_oak_full_drawers_1[facing=west]',drawer(0,0,0,[('helium3_cell',0)],['iron_storage'])); conn((153,y-1,z),'up',False)
    fixkit.wake(166,y,z,'toms_storage:inventory_connector'); fixkit.tom(ti); fixkit.tom(fe); fixkit.tom(sup); return set(sup),set(fe),(169,y,z)
GATED=[]
def lines(sup,fe,tip):
    G=nets(); S_=next(g for g in G if (216,144,88) in g); print('supply net',len(S_),'cables'); own=S_|sup|{c for c in toms() if name(get(*c))==CC and any(tuple(a+b for a,b in zip(c,d)) in S_|sup for d in near6)}|{(217,144,88)}
    new,fr=way(S_,sorted(sup),own,say='supply line'); fixkit.tom(new,fr); own|=set(new)
    # empty cells for the tritium chain: straight into its drawer, the net of the isle would lay them into the bins first
    x,y,z=154,152,180; intake(x,y,z+1,full('cell'),'north'); a=(x,y,z+2); l={a:fixkit.look(a)}; r=[(x,b,z+2) for b in(149,150,151)]; l.update({c:fixkit.look(c) for c in r}); fixkit.tom([a]+r,l); own|={a,*r}
    new,fr=way([c for c in own if name(get(*c)) in('toms_storage:inventory_cable','toms_storage:inventory_cable_framed') and c not in {a,*r}],[(x,148,z+2)],own,say='cells for the tritium works'); fixkit.tom(new,fr); own|=set(new)
    # generators: every fuel drawer hangs on one controller
    F_={tip}|fe|{(166,YC,ZC)}; fixkit.tom([tip]); up=[(198,149,207),(198,150,207),(198,151,207)]; fixkit.tom(up,{c:fixkit.look(c) for c in up[1:]}); conn((198,151,208),'west'); F_|=set(up)|{(198,151,208)}
    new,fr=way([tip],[(198,148,207)],F_,say='feed line to the generators'); fixkit.tom(new,fr); F_|=set(new)
    # west wall of the voltage hall
    W=[(181,b,210) for b in range(149,156)]+[(181,155,c) for c in range(199,220) if c!=210]+[(182,155,201),(182,155,219)]; looks={c:fixkit.look(c) for c in W if name(get(*c))!='toms_storage:inventory_connector'}; cas=fixkit.look((182,155,200)); looks.update({c:cas for c in W if c not in looks}); fixkit.tom(W,looks); F_|=set(W)
    for c in((182,155,199),(182,155,213)): conn(c,'east')
    F_|={(182,155,199),(182,155,213),(183,155,201),(183,155,219)}; put1(183,156,218,'minecraft:orange_concrete')
    new,fr=way([c for c in F_ if name(get(*c)).startswith('toms_storage:inventory_cable') and 'connector' not in name(get(*c)) and c not in W],[(181,148,210)],F_,say='feed line to the voltage hall'); fixkit.tom(new,fr); return own,F_
# ------------------------------------------------------------------ what lies in the supply drawers
def stocks():
    B_=lambda *p:[w.get('Count') for w in fixkit.OLDBE[p]['Drawers']]
    i,c,g,e='iron_storage','copper_storage','gold_storage','emerald_storage'
    for p,item,ups in(((152,153,168),'redstone_ore',[i,c]),((136,154,166),'packed_ice',[i]),((132,154,166),'diamond_dust',[c]),((134,154,166),'tnt',[i]),((135,152,180),'helium_cell',[i]),((154,152,180),'cell',[e]),
        ((183,156,201),'sand',[c]),((183,155,203),'copper_ingot',[c]),((183,155,205),'gold_ingot',[]),((183,155,207),'copper_ingot',[]),((183,155,211),'gold_ingot',[]),((183,155,213),'amethyst_shard',[c]),((183,155,215),'raw_iron',[i]),((183,156,219),'iron_dust',[i]),
        ((197,154,199),'charcoal',[c]),((197,153,201),'coal',[i]),((197,154,203),'coal',[i]),((197,153,211),'hydrogen_cell',[e,e,e,i]),((197,153,213),'lava_cell',[e,e,e,i]),((197,153,215),'heliumplasma_cell',[e,e,e,i])): refill(*p,item,ups,B_(*p)[0])
    # two goods in one drawer: the old one stays with the number that lies there now, the new one comes from the factory
    for p,a,b,ups in(((147,153,168),'oak_log','oak_wood',[g,i]),((183,155,199),'oak_log','oak_wood',[g,i]),((183,155,217),'raw_gold','gold_ingot',[i]),((134,153,180),'techreborn:tin_ingot','energizedpower:tin_ingot',[i])):
        q=kit.S[get(*p)]; assert '_full_drawers_1[' in q; n=cap(b,ups,2); has=B_(*p)[0]; assert n>=has,(p,n,has); old=fixkit.OLDBE[p]['Drawers'][0]['Item']['id']; assert old==full(a),(old,a)
        put1(*p,q.replace('_drawers_1[','_drawers_2['),drawer(*p,[(a,0),(b,n)],ups)); modify(*p,'execute store result block @P@ Drawers[0].Count int 1 run data get @OLD@.Drawers[0].Count'); FULL.append((*p,b,0,n))
    # compartments without a good take nothing in any more; the plasma that lay beside the helium-3 is in the generator's drawer now
    assert fixkit.OLDBE[(185,156,165)]['Drawers'][1]['Item']['id']=='techreborn:heliumplasma_cell'
    modify(185,156,165,'data modify block @P@ Drawers[1] set value {}'); modify(185,156,165,'data modify block @P@ Lock set value 3b'); modify(136,151,180,'data modify block @P@ Lock set value 3b')
# ------------------------------------------------------------------ the farms that stand already: more loot instead of more speed
SWORD={(200,145,7),(202,145,7)}
def oldfarms():
    n=0
    for p,q in sorted(fixkit.OLDBE.items()):
        if q.get('id')!='easy_mob_farm:mob_farm_entity': continue
        E={w['Slot']:w['id'].split(':')[-1] for w in q['Items'] if 4<=w['Slot']<=7}; assert [E.get(k) for k in(4,5,6)]==['speed_enhancement']*3,(p,E); assert 'easy_mob_farm' in name(get(*p)),p
        for k in(4,5,6): modify(*p,'data modify block @P@ Items[{Slot:%db}].id set value "easy_mob_farm:%s"'%(k,'sword_enhancement' if k==4 and p in SWORD else 'loot_enhancement'))
        n+=1
    for p,k,item in(((-148,53,-190),2,'croptopia:sea_lettuce'),((-82,161,186),3,'minecraft:potato'),((-78,160,186),1,'additionaladditions:chicken_nugget')):
        assert not fixkit.OLDBE[p]['Drawers'][k].get('Item'),(p,k); modify(*p,'data modify block @P@ Drawers[%d] set value {Item:{id:"%s",count:1},Count:64}'%(k,item))
    print('farms changed',n)
def spire():
    """the End farms: what has no drawer (every kind of dimlet) used to block the hopper for good.  The hoppers now empty into the storage net itself: drawers first, everything else into a chest on the row;
    the endermite, which drops nothing at all, makes room for an enderwarthog (its shell pieces become netherite scrap)"""
    y,z=198,-158; W=(214,216,218)
    for a in W:
        q=kit.S[get(a,y,z)]; assert q=='minecraft:hopper[enabled=true,facing=down]',q; put1(a,y,z,'minecraft:hopper[enabled=true,facing=north]'); assert 'end_stone_brick' in name(get(a,y,z-1)),name(get(a,y,z-1)); fixkit.wake(a,y,z-1,'toms_storage:inventory_interface')
    fixkit.tom([(213,y,z-1),(215,y,z-1),(217,y,z-1),(219,y,z-1)]); assert name(get(213,197,z-1))==CC
    fixkit.wake(219,y+1,z-1,CC+'[facing=south]'); LATE.append(((219,y+1,z-1),'south',None)); assert 'crystal' in name(get(219,y+1,z)); put1(219,y+1,z,'upgraded-iron-chests:diamond_chest[facing=south,type=single,waterlogged=false]')
    assert name(get(219,y+2,z))=='betterend:violecite_tiles',name(get(219,y+2,z)); put1(219,y+2,z,'betterend:violecite_slab[type=top,waterlogged=false]')      # a full block above it would keep the lid shut
    q=fixkit.OLDBE[(213,197,z-1)]; assert not q.get('fabric:attachments'),q; fixkit.merge(213,197,z-1,'{"fabric:attachments":{"toms_storage:block_filter":{pos:@POS@,connected:[@POS@],skip:0b,side:"down",filter:{},priority:"high",keep_last:0b}}}')
    c=(218,199,z); modify(*c,'data modify block @P@ Items[{Slot:0b}].components."easy_mob_farm:mob_capture_data" set value {name:"Enderwarthog",type:"adventurez:enderwarthog",entityType:"adventurez:enderwarthog"}')
    for k,i in((2,'warthog_shell_piece'),(3,'warthog_meat')):   # 0 and 1 hold two finds of the enderman farms since stage 1
        assert not fixkit.OLDBE[(219,197+1,z)]['Drawers'][k].get('Item'); modify(219,198,z,'data modify block @P@ Drawers[%d] set value {Item:{id:"adventurez:%s",count:1},Count:64}'%(k,i))
    fixkit.KILL.append(('text_display',218.5,200.32,z+.5+.56,.3)); text(218.5,200.32,z+.5+.56,'south','ENDERWARTHOG',CAP[0],CAP[1])
CAP=('#ffe9a8',.55)
def build(what='all'):
    sup,fe,tip=chamber(); lines(sup,fe,tip); stocks(); oldfarms(); spire(); settle(); fixkit.pulse()
    json.dump(dict(full=FULL,ti=[full(i) for i in TI],feed=[full(i) for i in FEED],mods=[m[:4] for m in MODS],gate=[(157,YC+2,ZC-1),GATED],helium3=(153,YC,ZC)),open(kit.__file__.rsplit('/',2)[0]+'/out/feed_plan.json','w'))
    print('filled up:',[(p[3].split(':')[-1],p[4],'->',p[5]) for p in FULL]); print('fine changes',len(MODS))
