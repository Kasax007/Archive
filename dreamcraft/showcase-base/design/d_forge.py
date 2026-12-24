"""Autoforge: a factory that makes the high-end goods of Tech Reborn from nothing but water, power and creature drops.
Every production step is one column of a machine wall: product drawer at the foot, machine at eye level, ingredient drawer above it (a second and third
ingredient beside the machine).  All drawers are ONE Storage Drawers group with balance upgrades: what one machine makes lies at once in every drawer that
needs it, a full product drawer stops its machine, so nothing runs while everything is in stock.  The list of steps is req2/forge/cells.py."""
import sys, collections, os
import kit
from kit import *; from tech import *; from rooms import *
from tech import su as tech_su
import fixkit
_a=sys.argv; sys.argv=['x']; sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/req2/forge'); import cells, rl; sys.argv=_a
C=cells.C; F=int(os.environ.get('FORGE_Y','150')); DZ=int(os.environ.get('FORGE_DZ','6')); VAR=os.environ.get('FORGE','full'); LOW=VAR=='low'; FEED=VAR=='feed'
# three variants: full = as delivered.  low = drawers empty and not balanced, every machine holds a few ingredients: each must show its own product in its own drawer.
# feed = no power, machines empty, drawers full: every machine must fill itself from the right side
WOOD='pale_oak'; TRIM=f'storagedrawers:{WOOD}_trim'; I_=lambda i:i if ':' in i else 'techreborn:'+i
UNST={'energy_crystal','lapotron_crystal','lapotronic_orb','red_cell_battery','lithium_ion_battery','wrench','diamond_sword','nanosaber','omni_tool','rock_cutter'}|{a+b for a in('basic_','advanced_','industrial_') for b in('drill','chainsaw','jackhammer')}|{a+b for a in('quantum_','nano_') for b in('helmet','chestplate','leggings','boots')}
def smax(i):
    n=i.split(':')[1]; return 1 if n in UNST else 16 if n in('overclocker_upgrade','ender_pearl','snowball','cell') or (i.startswith('techreborn:') and n.endswith('_cell')) else 64
PASS={'techreborn:'+i for i in('dark_ashes_dust','platinum_small_dust','tin_nugget','sodium_cell','sulfur_cell','compressed_air_cell')}
GROUP={}; UPG={}; MACH=[]; CTRL=None; DR=[]; ERR=[]
MULT={None:1,'one':1,'obsidian':2,'copper':4,'iron':8,'gold':16,'emerald':64}; SLOTS={1:32,2:16,4:8}
def put(x,y,z,s,nb=None):
    if (x,y,z) in GROUP: ERR.append(('twice',(x,y,z),GROUP[(x,y,z)],s))
    put1(x,y,z,s,nb)
def trim(x,y,z):
    if (x,y,z) in GROUP: return
    put1(x,y,z,TRIM); GROUP[(x,y,z)]='trim'
def dr(x,y,z,f,L,small=None):
    """drawer with the items L (names or (name,count)).  EVERY drawer holds one stack times 8 of each good, so that all drawers of a good
    fill up evenly.  Only finished goods, which lie in one single drawer, may have another size"""
    small=small or 'iron'; n=1 if len(L)==1 else 2 if len(L)==2 else 4; rec=[]
    if len(L)>4: ERR.append(('too many',(x,y,z),L)); L=L[:4]
    for i in L:
        i,c=(i,None) if isinstance(i,str) else i; i=I_(i); cap=(MULT[small] if small else SLOTS[n])*smax(i); c=0 if LOW or i in PASS else cap if c is None else c; rec.append((i,cap,c))
    U=([] if LOW else ['balance_fill_upgrade'])+(['one_stack_upgrade'] if small else [])+([small+'_storage_upgrade'] if small and small!='one' else [])
    put(x,y,z,f'storagedrawers:{WOOD}_full_drawers_{n}[facing={f}]'); GROUP[(x,y,z)]='drawer'; DR.append(((x,y,z),rec)); UPG[(x,y,z)]=(n,U)
def fill():
    """every drawer up to the level at which the makers of its goods stop (the smallest drawer a maker puts them into)"""
    rest={}; D=dict(DR)
    for q in MACH:
        for s,ds in q['OUT'].items():
            for i,cap,c in D.get(tuple(u+v for u,v in zip(q['p'],VEC[ds[0]])),[]):
                if i==q['c'].out or q['id']=='snow': rest[i]=min(cap,rest.get(i,1<<30))
    for i in IMPORT: rest[I_(i)]=min(512,rest.get(I_(i),512))
    for p,rec in DR:
        n,U=UPG[p]; q=['{Item:{id:"%s",count:1},Count:%d}'%(i,min(c,rest.get(i,c))) for i,cap,c in rec]
        kit.BE[p]='{Drawers:[%s],Upgrades:[%s],Lock:3b}'%(','.join(q+['{}']*(n-len(rec))),','.join('{Slot:%db,id:"storagedrawers:%s",count:1}'%k for k in enumerate(U)))
    return rest
def cfg(n,IN,OUT):
    """slot settings: IN {slot:side}, OUT {slot:(side,side after that)}"""
    q=[]
    for s in range(n):
        a={}; pr=66
        if s in IN: a[SIX[IN[s]]]=1
        if s in OUT:
            for d in OUT[s]: a[SIX[d]]=2
            if len(OUT[s])>1: pr=60+SIX[OUT[s][-1]]
        q.append('slot_%d:{slotID:%d,%s,input:%db,output:%db,filter:0b,priority:%d}'%(s,s,','.join('side_%d:{side:%d,config:{config:%d},slot:%d}'%(k,k,a.get(k,0),s) for k in range(6)),1 if s in IN else 0,1 if s in OUT else 0,pr))
    return 'slotConfig:{size:%d,%s}'%(n,','.join(q))
def ups(n,muffle=True): L=['overclocker_upgrade']*n+(['muffler_upgrade'] if muffle and n<4 else []); return 'Upgrades:{Items:[%s]}'%','.join('{Slot:%db,id:"techreborn:%s",count:1}'%k for k in enumerate(L))
def fl(side): k=SIX[side]; return 'fluidConfig:{%s,input:1b,output:0b}'%','.join('side_%d:{side:%d,config:%d}'%(i,i,1 if i==k else 0) for i in range(6))
FAST={'clay_dust','silicon_cell','silicon_plate','lazurite_dust','synthetic_redstone_crystal','electrolyzed_water_cell','hydrogen_cell','deuterium_cell','tritium_cell','iridium_alloy_plate','titanium_ingot','tungsten_ingot','hot_tungstensteel_ingot'}
def m(c,x,y,z,f,b,n,IN,OUT,items,extra='',energy=10000):
    """machine of step c.  IN {slot:(side,item)}, OUT {slot:(sides)}, items {slot:count}"""
    k=4 if c.id in FAST else 3; it=[(s,I_(i),q) for s,(i,q) in sorted(items.items()) if q>0]
    e='PowerAcceptor:{energy:%dL}'%(0 if FEED else energy); i='Items:{Items:[%s]}'%','.join('{Slot:%db,id:"%s",count:%d}'%q for q in it) if it else ''
    put(x,y,z,st('techreborn:'+b,facing=f),nbt(e,i,cfg(n,{s:v[0] for s,v in IN.items()},OUT),ups(k),extra)); GROUP[(x,y,z)]='machine'; MACH.append(dict(id=c.id,p=(x,y,z),b=b,IN=IN,OUT=OUT,c=c))
TRASH='trashcans:item_trash_can'
def can(x,y,z): put(x,y,z,TRASH); GROUP[(x,y,z)]='can'
BL={'G':('grinder',3,1,1),'F':('electric_furnace',3,1,1),'C':('compressor',3,1,1),'X':('extractor',3,1,1),'Y':('recycler',3,1,1),'A':('alloy_smelter',4,2,1),'M':('assembly_machine',4,2,1),'R':('chemical_reactor',4,2,1),'E':('industrial_electrolyzer',7,2,4),'Z':('industrial_centrifuge',7,2,4),'B':('industrial_blast_furnace',5,2,2),'W':('industrial_grinder',8,1,4),'V':('vacuum_freezer',3,1,1),'I':('implosion_compressor',5,2,2)}
# steps with more outputs than one: what goes where.  product drawer (down) / overflow into a trash can on the free side
OVER={'silicon_cell':'east','lithium_cell':'east','beryllium_cell':'east','helium_cell':'east','silicon_plate':'west','emptier':'east','lazurite_dust':'east'}
SMALL={'interdimensional_su':'one','tesseract:tesseract':'one','quantum_solar_panel':'one'}   # stock of the maker; everything else: one stack times 8
OWN={'lapotron_crystal','lapotronic_orb','adjustable_su'}    # every ingredient from its own side
def full(i): return min(smax(I_(i)),4) if LOW else 1 if FEED else smax(I_(i))
def prime(c,i):
    """what lies in the slot of a machine (not a table) at the start"""
    n=c.ins.get(i,c.ins.get(i.replace('techreborn:',''),1)); return min(smax(i),max(4,2*n)) if LOW else 0 if FEED else smax(i)
def layout(c):
    """which ingredient comes from which side: {side:[items]}"""
    ins=list(c.ins)
    if c.kind=='H': return {'up':list(dict.fromkeys(ins+[c.out]))}
    if not ins: return {}
    if c.id=='emptier': return {'up':['sodium_cell','sulfur_cell','compressed_air_cell']}
    if c.id=='scrap': return {'up':['dark_ashes_dust','platinum_small_dust','tin_nugget']}
    if c.kind=='T':
        N=[i for i in ins if smax(i)==1]; S=[i for i in ins if smax(i)>1]
        if c.id=='omni_tool': return dict(zip(('up','west','east','down'),[[i] for i in N]))
        # drawers of one good share it out from the lowest cell up: with the crystals above its table the orb line (64 of them for each step of an Interdimensional SU) comes last, tools and armour first
        if c.id=='lapotronic_orb': assert N==['techreborn:lapotron_crystal'] and len(S)==1,(N,S); return {'up':N,'west':S}
        if c.id in OWN: return dict(zip(('up','west','east'),[[i] for i in S+N]))
        if not N: return {'up':S}
        r={'up':S}; r.update(zip(('west','east'),[[i] for i in N])); return r
    if c.kind=='I': return {'west':[ins[0]],'east':[ins[1]]}
    if c.kind=='V': return {'west':[ins[0]]}
    if len(ins)==1: return {'up':ins}
    ins.sort(key=lambda i:-c.ins[i]); return {'up':[ins[0]],'west':[ins[1]]}
def width(c):
    L=layout(c); o=OVER.get(c.id)
    if c.kind=='B': return 3
    if c.kind in('V','I','W'): return 3
    if c.kind=='K': return 2
    return 1+(1 if 'west' in L or o=='west' else 0)+(1 if 'east' in L or o=='east' else 0)
def column(c,x0,z,f):
    """builds step c with its west edge at x0 in the wall at z (front to f); returns the cells that need power and the free cells of the row"""
    L=layout(c); o=OVER.get(c.id); w=width(c); y=F+2; west='west' in L or o=='west' or c.kind=='B'; x=x0+(1 if west or c.kind in('K','W') else 0); sm=SMALL.get(c.id,'iron'); by=[q for q,_ in c.by]; dz=1 if f=='south' else -1
    side={}
    for d,its in L.items():
        for i in its: side[I_(i)]=d
    # what the machine puts out, and into which drawer
    prod=[c.out]+([q for q in by] if c.id not in('lazurite_dust','emptier','scrap') else []); prod=list(dict.fromkeys(prod))
    def sidecell(dx,its):
        trim(x+dx,F+1,z); trim(x+dx,F+3,z); dr(x+dx,F+2,z,f,its) if its else None
    if c.kind=='T':
        g=[I_(i) if i else None for i in (c.grid or [])]
        if not any(g): g=[i for i,n in c.ins.items() for _ in range(n)]
        g=(g+[None]*9)[:9]; IN={s:(side[i],i) for s,i in enumerate(g) if i}; items={s:(i,full(i)) for s,i in enumerate(g) if i}; lock=all(smax(i)>1 for i in g if i); omni=c.id=='omni_tool'
        if VAR=='full': items[9]=(c.out,smax(c.out))
        m(c,x,y,z,f,'auto_crafting_table',11,IN,{9:(f if omni else 'down',)},items,'locked:1b' if lock else '')
        dr(x,F+1,z,f,L['down'] if omni else [c.out],None if omni else sm)
        if omni: trim(x,F+1,z+dz); dr(x,F+2,z+dz,f,[c.out],sm)
        dr(x,F+3,z,f,L['up'])
        for d,dx in(('west',-1),('east',1)):
            if d in L: sidecell(dx,L[d])
        return [(x,y)]
    if c.kind=='K':      # a tank unit fills cells from the kitchen sink beside it, which never runs dry
        put(x,y,z,f'techreborn:quantum_tank_unit[facing={f}]','{unitType:"QUANTUM",TankStorage:{fluid:{fluid:"minecraft:water"},amount:{value:%dL}},%s,%s}'%(64*81000,cfg(2,{0:'up'},{1:('down',)}),fl('west')+('' if FEED else ',Items:{Items:[{Slot:0b,id:"techreborn:cell",count:16}%s]}'%('' if LOW else ',{Slot:1b,id:"techreborn:water_cell",count:16}')))); GROUP[(x,y,z)]='machine'; MACH.append(dict(id=c.id,p=(x,y,z),b='quantum_tank_unit',IN={0:('up','techreborn:cell')},OUT={1:('down',)},c=c))
        sink(x-1,y,z,f); trim(x-1,F+1,z); trim(x-1,F+3,z); dr(x,F+1,z,f,[c.out],sm); dr(x,F+3,z,f,L['up']); return []
    if c.kind=='U':
        IN={s:('up','techreborn:scrap') for s in range(6)}; m(c,x,y,z,f,'matter_fabricator',12,IN,{s:('down',) for s in range(6,11)},{**{s:('techreborn:scrap',0 if FEED else 64) for s in range(6)},**({s:(c.out,64) for s in range(6,11)} if VAR=='full' else {})},energy=1000000); dr(x,F+1,z,f,[c.out]); dr(x,F+3,z,f,['techreborn:scrap']); return [(x,y)]
    if c.kind=='Q':      # Energized Power crusher: takes from the drawer above, gives to the drawer below
        ep(x,y,z,f,'crusher',2000,(),'"configuration.item_io":[I;1,0,-1,-1,-1,-1],'+('' if FEED else 'inventory:{Items:[{Slot:0b,id:"%s",count:16}%s]},'%(I_(L['up'][0]),'' if LOW else ',{Slot:1b,id:"%s",count:64}'%c.out))+'upgrade_module_inventory:{Items:[{Slot:0b,id:"energizedpower:speed_upgrade_module_5",count:1},{Slot:3b,id:"energizedpower:item_ejector_upgrade_module_4",count:1},{Slot:4b,id:"energizedpower:item_pulling_upgrade_module_4",count:1}]}'); GROUP[(x,y,z)]='machine'; MACH.append(dict(id=c.id,p=(x,y,z),b='crusher',IN={0:('up',I_(L['up'][0]))},OUT={1:('down',)},c=c)); dr(x,F+1,z,f,[c.out],'iron'); dr(x,F+3,z,f,L['up']); return [(x,y)]
    if c.kind=='H':      # growth chamber: water or lava from the pipe below it, the drawer above gives the seed and takes the harvest
        seed=I_(L['up'][0]); ep(x,y,z,f,'plant_growth_chamber',4096,((0,seed,min(16,smax(seed))),(6,'minecraft:'+SOIL.get(c.id,'podzol'),1)),'"configuration.item_io":[I;-1,4,-1,-1,-1,-1],fluid:{Fluid:{amount:4000L,id:"minecraft:%s"}},'%('lava' if c.id=='nether_wart' else 'water')+fixkit.mods(speed=5,cap=3,ej=4,pull=3))
        GROUP[(x,y,z)]='machine'; MACH.append(dict(id=c.id,p=(x,y,z),b='plant_growth_chamber',IN={0:('up',seed)},OUT={2:('up',)},c=c)); dr(x,F+3,z,f,L['up']); return [(x,y)]
    if c.kind=='N':      # Energized Power freezer: water from the kitchen sink above it, ice into the drawer below it (and only there)
        ep(x,y,z,f,'fluid_freezer',4000,(),'"recipe.id":"energizedpower:fluid_freezer/%s","configuration.item_io":[I;0,-1,-1,-1,-1,-1],upgrade_module_inventory:{Items:[{Slot:0b,id:"energizedpower:speed_upgrade_module_3",count:1},{Slot:3b,id:"energizedpower:item_ejector_upgrade_module_4",count:1}]}'%c.id); GROUP[(x,y,z)]='machine'; MACH.append(dict(id=c.id,p=(x,y,z),b='fluid_freezer',IN={},OUT={0:('down',)},c=c))
        dr(x,F+1,z,f,[c.out],sm); put1(x,F+3,z,'energizedpower:steel_fluid_pipe[up=extract,down=connected]'); GROUP[(x,F+3,z)]='pipe'; sink(x,F+4,z,f); return [(x,y)]
    b,n,ni,no=BL[c.kind]; first=(n-1)-no if c.kind!='W' else 2; IN={}; items={}; ins=list(side)
    if c.id in('emptier','scrap'):
        IN[0]=('up','*')
        if LOW: items[0]=(I_(L['up'][0]),16)
    else:
        for s,(i,d) in enumerate(side.items()): IN[s]=(d,i); items[s]=(i,prime(c,i))
    OUT={}; outs=[i for i,_ in rl.ALL[c.key].outs] if c.key in rl.ALL else [c.out]
    for k in range(no):
        s=first+k; d=('up',) if c.kind=='I' else ('east',) if c.kind=='V' else ('down',)
        main=k<len(outs) and outs[k]==c.out
        if c.id=='lazurite_dust' and not main: d=('east',)
        elif o and (not main or c.id=='emptier'): d=d+(o,)
        if main and VAR=='full' and len(d)==1: items[s]=(c.out,smax(c.out))
        if main and c.kind!='X': MAIN[c.id]=k
        OUT[s]=d
    if c.kind in('V','I'): return tower(c,x0+1,z,f,b,n,IN,OUT,items,L,prod,sm)
    m(c,x,y,z,f,b,n,IN,OUT,items,fl(WSIDE[c.id]) if c.kind=='W' else '')
    dr(x,F+1,z,f,prod,sm if len(prod)==1 else None); dr(x,F+3,z,f,L['up'])
    if c.kind=='W':      # its water: a kitchen sink on the right, its 3x3x3 body behind the wall; the power comes up in the cell on its left
        box3(x,z-2 if f=='south' else z+2,[(F+1,BAS,None),(F+2,ADV,'water[level=0]'),(F+3,BAS,None)]); sink(x+1,F+2,z,f); trim(x+1,F+1,z); trim(x+1,F+3,z)
        return 'W'
    if 'west' in L: sidecell(-1,L['west'])
    elif o=='west': trim(x-1,F+1,z); trim(x-1,F+3,z); can(x-1,y,z)
    elif c.kind=='B':
        for v in(1,2,3): trim(x-1,F+v,z)
    if o=='east': trim(x+1,F+1,z); trim(x+1,F+3,z); can(x+1,y,z)
    if c.kind=='B': return 'B'
    return [(x,y)]
def lavacell(c,x,z,f):
    """three cells wide: a liquefier melts obsidian, the pipe at its foot leads the lava into a tank unit, that fills cells"""
    ep(x,F+2,z,f,'stone_liquefier',4000,((0,'minecraft:obsidian',16),),'upgrade_module_inventory:'+fixkit.slots((0,'energizedpower:speed_upgrade_module_1',1),(3,'energizedpower:item_pulling_upgrade_module_2',1))); GROUP[(x,F+2,z)]='machine'; dr(x,F+3,z,f,['minecraft:obsidian']); pipes(z,f,[(x,'extract'),(x+1,'connected')],None,'golden')
    put(x+1,F+2,z,f'techreborn:quantum_tank_unit[facing={f}]','{unitType:"QUANTUM",TankStorage:{fluid:{fluid:"minecraft:lava"},amount:{value:%dL}},%s,%s}'%((64 if VAR!='full' else 2000)*81000,cfg(2,{0:'up'},{1:('east',)}),fl('down')+('' if FEED else ',Items:{Items:[{Slot:0b,id:"techreborn:cell",count:16}%s]}'%('' if LOW else ',{Slot:1b,id:"techreborn:lava_cell",count:16}')))); GROUP[(x+1,F+2,z)]='machine'
    MACH.append(dict(id=c.id,p=(x+1,F+2,z),b='quantum_tank_unit',IN={0:('up','techreborn:cell')},OUT={1:('east',)},c=c)); dr(x+1,F+3,z,f,['techreborn:cell']); trim(x+2,F+1,z); trim(x+2,F+3,z); dr(x+2,F+2,z,f,[c.out],'iron'); return x+3
def sink(x,y,z,f): put(x,y,z,f'cookingforblockheads:sink[facing={f}]' if 'facing' in B['cookingforblockheads:sink']['p'] else 'cookingforblockheads:sink'); GROUP[(x,y,z)]='sink'
BAS='techreborn:basic_machine_casing'; ADV='techreborn:advanced_machine_casing'; IND='techreborn:industrial_machine_casing'
def box3(x,z,ys):
    for y,cas,core in ys:
        for a in(-1,0,1):
            for b in(-1,0,1):
                p=(x+a,y,z+b); s=cas if (a or b or core is None) else core
                if p in GROUP: ERR.append(('body',p,GROUP[p]))
                put1(*p,s); GROUP[p]='body'
def tower(c,x,z,f,b,n,IN,OUT,items,L,prod,sm):
    """machines whose 3x3x3 body hangs below the controller: the body is flush with the wall, the drawers stand on it"""
    zc=z-1; core='air' if 1 else 0; box3(x,zc,[(F+1,ADV,None),(F+2,IND if c.kind=='V' else ADV,'air'),(F+3,ADV,None)])
    y=F+4; m(c,x,y,zc,f,b,n,IN,OUT,items); dr(x-1,y,zc,f,L['west'])
    if c.kind=='V': dr(x+1,y,zc,f,prod,sm); trim(x,y+1,zc)
    else: dr(x+1,y,zc,f,L['east']); dr(x,y+1,zc,f,prod)
    for q in((x-1,y+1),(x+1,y+1)): trim(q[0],q[1],zc)
    LATER.append((x-2,y,zc)); LATER.append((x+2,y,zc)); LATER.append((x-2,y,z)); LATER.append((x+2,y,z)); LATER.append((x-2,F+3,z)); LATER.append((x+2,F+3,z))
    wire(SC,(x,y,zc-1),(x,y,zc-2),(x,F,zc-2),(x,F,zc)); return 'tower'
SOIL=dict(melon_slice='farmland',pumpkin='farmland',red_mushroom='mycelium',brown_mushroom='mycelium',sugar_cane='mud',cactus='sand',kelp='sand',sea_pickle='sand',chorus_fruit='end_stone',nether_wart='soul_sand')
SC='superconductor'; COVER='{id:"minecraft:smooth_quartz"}'; WSIDE={'raw_iridium':'east'}
def snow(x,z,f,h=None):
    """water from a kitchen sink, frozen to snowballs, recycled to scrap: matter from nothing.  h = height of its scrap drawer if that one stands already"""
    own=h is None; h=F+1 if own else h
    EPM=lambda s,k:'{Slot:%db,id:"energizedpower:%s_upgrade_module_%d",count:1}'%(k,s,8)
    ep(x,h+2,z,f,'fluid_freezer',4000,(),'"recipe.id":"energizedpower:fluid_freezer/snowball",upgrade_module_inventory:{Items:[%s,%s,%s]}'%(EPM('speed',0),EPM('energy_efficiency',1),EPM('energy_capacity',2))); GROUP[(x,h+2,z)]='machine'
    c=C['scrap']; m(c._replace(id='snow'),x,h+1,z,f,'recycler',3,{0:('up','minecraft:snowball')},{1:('down',)},{1:('techreborn:scrap',64)} if VAR=='full' else {},energy=1000); MACH[-1]['four']=1; kit.BE[(x,h+1,z)]=kit.BE[(x,h+1,z)].replace(ups(3),ups(4)); dr(x,h,z,f,['techreborn:scrap'],'iron') if own else None
    put1(x,h+3,z,'energizedpower:steel_fluid_pipe[up=extract,down=connected]' if B['energizedpower:steel_fluid_pipe']['p'] else 'energizedpower:steel_fluid_pipe'); GROUP[(x,h+3,z)]='pipe'; sink(x,h+4,z,f); return [(x,h+1),(x,h+2)]
IMPORT=['minecraft:redstone','minecraft:glowstone_dust','minecraft:gold_ingot','minecraft:diamond','minecraft:emerald','minecraft:iron_ingot','minecraft:slime_ball','minecraft:blaze_rod','minecraft:bone']      # what the creature farms below the hall bring
def importer(x,z,f,item):
    """a network hopper fetches one good from the big storage whenever its drawer has room"""
    dr(x,F+1,z,f,[item],'iron')
    if VAR!='full': [trim(x,F+v,z) for v in(2,3)]; return
    intake(x,F+2,z,item); GROUP[(x,F+2,z)]='hopper'; NET.append((x,F+3,z)); GROUP[(x,F+3,z)]='net'
NET=[]; LATER=[]
UUT=['stone','clay','tin_ore','silver_ore','lead_ore','copper_ore','coal_ore','lapis_ore','iridium_ore','iron_ore','redstone_ore','raw_tungsten','aluminum_dust','titanium_dust','platinum_dust','chrome_dust','tnt','obsidian','ender_pearl','oak_wood','oak_planks','saw_small_dust','saw_dust']
key={i.split(':')[-1]:i for i in C}
K=lambda s:[C[key.get(q,q)] for q in s.split()]
W2=K('raw_tin raw_silver raw_lead raw_copper lapis_lazuli coal coal_dust clay_dust diamond_dust emerald_dust blaze_powder clay_ball rubber tin_ingot silver_ingot lead_ingot copper_ingot platinum_ingot iron_ingot refined_iron_ingot advanced_alloy_ingot electrum_ingot bronze_ingot invar_ingot copper_plate tin_plate lead_plate electrum_plate platinum_plate iridium_plate aluminum_plate advanced_alloy_plate tungstensteel_plate lazurite_plate emerald_plate diamond_plate carbon_plate cell electrolyzed_water_cell hydrogen_cell deuterium_cell tritium_cell emptier silicon_cell lithium_cell beryllium_cell helium_cell lazurite_dust')
W3a=K('electronic_circuit advanced_circuit industrial_circuit data_storage_core data_storage_chip energy_flow_chip energy_crystal lithium_ion_battery synthetic_redstone_crystal ender_eye lapotron_crystal lapotronic_orb adjustable_su')
W3b=K('superconductor iridium_alloy_ingot helium_coolant_cell_60k helium_coolant_cell_180k overclocker_upgrade neutron_reflector thick_neutron_reflector iridium_neutron_reflector mixed_metal_ingot carbon_fiber carbon_mesh basic_machine_frame advanced_machine_frame reinforced_glass ultimate_solar_panel insulated_copper_cable red_cell_battery ender_chest diamond_block glowstone_small_dust stick raw_iron nickel_nugget nickel_ingot wrench diamond_sword basic_drill basic_chainsaw basic_jackhammer')
W4a=K('advanced_drill advanced_chainsaw advanced_jackhammer omni_tool industrial_drill industrial_chainsaw industrial_jackhammer rock_cutter nanosaber nano_helmet nano_chestplate nano_leggings nano_boots')
W4b=K('quantum_helmet quantum_chestplate quantum_leggings quantum_boots quantum_solar_panel interdimensional_su tesseract')
W4c=K('packed_ice charcoal bone_meal white_dye white_concrete_powder')                                      # what the older halls of the base need besides
BF=K('silicon_plate iridium_ingot tungsten_ingot titanium_ingot aluminum_ingot hot_tungstensteel_ingot chrome_ingot steel_ingot')
# the matter gallery below the hall
GNH=K('melon_slice pumpkin sweet_berries glow_berries sugar_cane cactus kelp sea_pickle'); GSH=K('rose_bush lilac sunflower oxeye_daisy red_mushroom brown_mushroom chorus_fruit nether_wart')
GN=K('melon_seeds spruce_wood birch_wood jungle_wood acacia_wood dark_oak_wood mangrove_wood crimson_hyphae warped_hyphae glass sea_lantern raw_uranium sapphire_ore ruby_ore')
GS=K('pumpkin_seeds iridium_nugget gold_nugget cobblestone gravel sand flint sapphire_dust ruby_dust arcane_stone fire_stone frost_stone healing_stone')
def machines():
    global CTRL
    # ---- wall 1: matter and heavy machines (front south, bodies behind it)
    z=66+DZ; f='south'; x=157; P=[]; U=K(' '.join(UUT)); u=iter(U)
    P+=column(C['ice'],x,z,f); x+=1
    for k in range(6): P+=snow(x,z,f); x+=1
    # the fabricator empties its scrap drawer faster than the controller looks after it (100 ticks): a snow line of its own on top keeps that drawer moving.
    # without it everything stands still for good once this one is empty and the others are full, because only a transfer balances the drawers
    P+=snow(x,z,f,F+3)
    # a recycler needs two ticks for a snowball, so one row turns only half of what its freezers could deliver into scrap: a second row stands behind the wall,
    # back to back with the first one and on the same cable; four trims over the cable tie its drawers to the group
    for q in range(158,165): snow(q,z-2,'north')
    for q in((165,F+3,z-1),(165,F+3,z-2),(165,F+2,z-2),(165,F+1,z-2)): trim(*q)
    for c in[C['uu_matter'],C['scrap']]+list(u): P+=column(c,x,z,f); x+=1
    P+=column(C['water_cell'],x,z,f) or []; x+=2; MARK['matter']=(157,x-1)
    x1=x+1; column(C['raw_iridium'],x,z,f); R=[x]; seam(x+3,z,F+1); x+=4; xb=x      # the industrial grinder
    for c in BF: column(c,x,z,f); blast(x+1,z); R.append(x+2); seam(x+3,z,F+2); x+=4
    for q in R:                                                                      # power risers through the wall, hidden behind quartz
        trim(q,F+3,z); wire(SC,(q,F+2,z),(q,F,z),(q,F,z-1),cover=COVER); [GROUP.__setitem__((q,F+v,z),'cable') for v in(0,1,2)]
    LATER.extend([(x-1,F+4,z),(x-1,F+5,z),(x,F+5,z)])                             # the drawers on top of the two towers join the row over the last furnace
    for i in('tungstensteel_ingot','iridium_alloy_plate'): column(C[i],x,z,f); x+=3
    MARK['heavy']=(x1-1,x-1)
    X1=x-1
    wire(SC,(157,F,z-1),(X1,F,z-1)); up={}
    for a,b in P: wire(SC,(a,b,z-1)); up.setdefault(a,b); wire(SC,(a,F,z-1),(a,b,z-1))
    for q in range(157,X1+1):
        if (q,F,z) not in GROUP: trim(q,F,z)
        trim(q,F,z+1)
    for q in LATER: trim(*q)
    for k in range(10): bank(xb+2*k,F+1,z-1,'down')
    # ---- walls 2 and 3 back to back
    for z,f,L in((72+DZ,'north',W2),(74+DZ,'south',W3a+[None]+W3b)):
        x=160
        for c in L:
            if c is None: CTRL=(x,F+2,z); put(x,F+2,z,f'storagedrawers:controller[facing={f}]'); GROUP[CTRL]='ctrl'; trim(x,F+1,z); trim(x,F+3,z); x+=1; continue
            column(c,x,z,f); x+=width(c)
        MARK[z]=(160,x-1); [trim(q,F+v,z) for q in range(x,221) for v in(1,2,3)]
        if x-1>220: ERR.append(('wall too short',z,x-1))
    wire(SC,(160,F+2,73+DZ),(220,F+2,73+DZ)); trim(190,F+1,73+DZ); trim(190,F+3,73+DZ)
    for k in range(6): bank(164+10*k,F+1,73+DZ,'up')
    # ---- wall 4: goods from the storage and finished goods, with the entrance in its middle
    z=80+DZ; f='north'; x=157
    for c in W4a: column(c,x,z,f); x+=width(c)
    MARK['tools']=(157,x-1); [trim(q,F+v,z) for q in range(x,188) for v in(1,2,3)]
    if x-1>187: ERR.append(('wall too short',z,x-1))
    x=193
    for c in W4b: column(c,x,z,f); x+=width(c)
    MARK['armour']=(193,x-1)
    for i in['minecraft:redstone']*2+IMPORT: importer(x,z,f,I_(i)); x+=1
    MARK['import']=(x-len(IMPORT)-2,x-1); [trim(x,F+v,z) for v in(1,2,3)]; x+=1; x0=x      # a post of trim joins the upper row of the next group to the lower one
    for c in W4c: column(c,x,z,f); x+=width(c)
    x=lavacell(C['lava_cell'],x,z,f); MARK['halls']=(x0,x-1); [trim(q,F+v,z) for q in range(x,224) for v in(1,2,3)]
    if x-1>223: ERR.append(('wall too short',z,x-1))
    for a,b in((157,187),(193,223)): wire(SC,(a,F+2,81+DZ),(b,F+2,81+DZ)); [bank(q,F+1,81+DZ,'up') for q in(a+6,b-6)]
    # ---- light oak lines in the floor join the walls to one drawer group
    for q in(187,193): [trim(q,F,zz) for zz in range(74+DZ,81+DZ)]
    [trim(190,F,zz) for zz in range(66+DZ,73+DZ)]
MARK={}; MAIN={}
def pipes(z,f,cells,spring,kind='copper'):
    """a row of fluid pipes at the foot of the chambers.  spring = x of the kitchen sink behind it (or None)"""
    zb='north' if f=='south' else 'south'; b=f'energizedpower:{kind}_fluid_pipe'
    for x,up in cells:
        s=dict(up=up,down='not_connected',east='connected' if (x+1) in dict(cells) else 'not_connected',west='connected' if (x-1) in dict(cells) else 'not_connected',north='not_connected',south='not_connected')
        if x==spring: s[zb]='extract'
        put(x,F+1,z,st(b,**s)); GROUP[(x,F+1,z)]='pipe'
    if spring is not None: q=z-1 if f=='south' else z+1; put(spring,F+1,q,f'cookingforblockheads:sink[facing={f}]'); GROUP[(spring,F+1,q)]='sink'
def gallery(x0=163,down=10):
    """the matter gallery in the storey below: every kind of wood, minerals, sand and stone, runes, plants.  Joined to the big drawer group by a line of trim through the ceiling"""
    global F
    F0=F; F=F0-down; x1=x0+len(GNH)+len(GN)-1
    for z,f,H,L in((70+DZ,'south',GNH,GN),(76+DZ,'north',GSH,GS)):
        x=x0; P=[]; zb=z-1 if f=='south' else z+1; wet=[]
        for c in H:
            P+=column(c,x,z,f)
            if c.id!='nether_wart': wet.append((x,'connected'))
            x+=1
        pipes(z,f,wet,x0+2)
        if H is GSH:      # endless lava for the nether wart: cobblestone melts in a liquefier beside it
            ep(x,F+2,z,f,'stone_liquefier',4000,((0,'minecraft:cobblestone',16),),'upgrade_module_inventory:'+fixkit.slots((0,'energizedpower:speed_upgrade_module_1',1),(3,'energizedpower:item_pulling_upgrade_module_2',1))); GROUP[(x,F+2,z)]='machine'; dr(x,F+3,z,f,['minecraft:cobblestone']); pipes(z,f,[(x-1,'connected'),(x,'extract')],None,'golden'); x+=1
        for c in L: P+=column(c,x,z,f) or []; x+=1
        if x-1!=x1: ERR.append(('gallery',f,x-1,x1))
        wire(SC,(x0,F+2,zb),(x1,F+2,zb)); bank(x0+1,F+1,zb,'up'); bank(x1-1,F+1,zb,'up')
        for y in range(F+1,F0-1): trim(x1+1,y,z)      # a post joins its rows and goes up to two blocks below the floor of the hall
        MARK['gallery '+f]=(x0,x-1)
    for zz in range(70+DZ,77+DZ): trim(x1+1,F0-2,zz)
    for q in range(x1+1,188): trim(q,F0-1,76+DZ)
    trim(x1+1,F0-2,76+DZ); F=F0
def seam(x,z,y0):
    """the narrow gap between two bodies: casings that touch would melt into one body.  Glowing stone behind orange glass"""
    for v in(1,2,3): trim(x,F+v,z)
    for y in range(y0,F+6):
        for b in(-3,-2,-1):
            p=(x,y,z+b); 
            if p not in GROUP: put1(*p,'orange_stained_glass' if b==-1 and y>F+3 else 'shroomlight' if b==-2 and y>F+3 else 'gray_concrete'); GROUP[p]='seam'
def blast(x,z):
    for y in range(F+2,F+6):
        for a in(-1,0,1):
            for b in(-3,-2,-1):
                p=(x+a,y,z+b)
                if p in GROUP: ERR.append(('furnace',p,GROUP[p]))
                put1(*p,'lava[level=0]' if a==0 and b==-2 and y in(F+3,F+4) else IND); GROUP[p]='body'
ORDER=[('west',(-1,0,0)),('east',(1,0,0)),('south',(0,0,1)),('north',(0,0,-1)),('up',(0,1,0)),('down',(0,-1,0))]
def check():
    """one drawer group within reach?  every side of every machine beside the right drawer?"""
    seen=[CTRL]; S={CTRL}
    for p in seen:
        for _,(a,b,c) in ORDER:
            q=(p[0]+a,p[1]+b,p[2]+c)
            if q not in S and GROUP.get(q) in('drawer','trim'): S.add(q); seen.append(q)
    lost=[p for p,_ in DR if p not in S]; far=[p for p in S if max(abs(p[i]-CTRL[i]) for i in range(3))>50]; pos={p:k for k,p in enumerate(seen)}; D=dict(DR); bad=[]
    for q in MACH:
        for s,(d,i) in q['IN'].items():
            a=tuple(u+v for u,v in zip(q['p'],VEC[d])); have=[t for t,_,_ in D.get(a,[])]
            if i=='*':
                if not have: bad.append((q['id'],'in',s,d,i,have))
            elif i=='minecraft:snowball':
                if GROUP.get(a)!='machine': bad.append((q['id'],'freezer'))
            elif i not in have or (len(have)>1 and q['b'] not in('auto_crafting_table','plant_growth_chamber')): bad.append((q['id'],'in',s,d,i,have))
        got=set()
        for s,ds in q['OUT'].items():
            for d in ds:
                a=tuple(u+v for u,v in zip(q['p'],VEC[d])); got|={t for t,_,_ in D.get(a,[])}
                if a not in D and GROUP.get(a)!='can': bad.append((q['id'],'out',s,d,GROUP.get(a)))
        want={q['c'].out}|({t for t,_ in q['c'].by} if q['id']!='lazurite_dust' else set())
        if q['id']=='snow': want={'techreborn:scrap'}
        if not want<=got: bad.append((q['id'],'products',want-got))
    first={}
    for p,rec in sorted(DR,key=lambda t:pos.get(t[0],1e9)):
        for i,cap,c in rec: first.setdefault(i,[]).append((pos.get(p),p,cap,c))
    sizes=collections.defaultdict(set)
    for p,rec in DR:
        for i,cap,c in rec: sizes[i].add(cap)
    uneven={i:v for i,v in sizes.items() if len(v)>1}
    if uneven: raise SystemExit(f'drawers of different size for one good {uneven}')
    makes={q['c'].out for q in MACH}|{t for q in MACH for t,_ in q['c'].by}|{I_(i) for i in IMPORT}; need={i for q in MACH for _,i in q['IN'].values() if i not in('*','minecraft:snowball')}; done={q['id'] for q in MACH}
    print('machines',len(MACH),'drawers',len(DR),'compartments',sum(len(r) for _,r in DR),'group',len(S),'| lost',len(lost),lost[:5],'far',far[:3],'| wrong sides',bad[:8],'| no source',need-makes,'| missing steps',[i for i in C if i not in done],'| errors',ERR[:8]); print('marks',MARK,'controller',CTRL); return first
def su(x,y,z,f,switched=False):
    if not FEED: tech_su(x,y,z,f,switched)
def bank(x,y,z,f):
    if (x,y,z) in GROUP: ERR.append(('storage unit',(x,y,z),GROUP[(x,y,z)]))
    su(x,y,z,f); GROUP[(x,y,z)]='su'
LAST='{"fabric:attachments":{"toms_storage:block_filter":{pos:@POS@,connected:[@POS@],skip:0b,side:"west",filter:{},priority:"lowest",keep_last:0b}}}'
DEPOT='uu_matter redstone_ore oak_wood oak_planks tnt coal diamond_dust tin_ingot copper_ingot cell hydrogen_cell deuterium_cell tritium_cell helium_cell raw_iron packed_ice charcoal bone_meal white_concrete_powder lava_cell sand'.split()
def depots():
    """what the older halls burn and work up lies in product drawers here.  A connector right below each of these drawers shows it to the small supply net, which stays cheap that way:
    every network hopper looks through all the compartments its net can see.  Returns the connectors and the cable cells under the floor"""
    D=dict(DR); K_=[]; N=set(); W={}
    for i in DEPOT:
        c=C[key.get(i,i)]; q=next(q for q in MACH if q['c'] is c or q['c'].out==c.out); p=next(p for p in(tuple(u+v for u,v in zip(q['p'],VEC[d])) for ds in q['OUT'].values() for d in ds) if c.out in {t for t,_,_ in D.get(p,[])})
        k=(p[0],p[1]-1,p[2]); assert GROUP.get(k) in(None,'trim'),(i,k,GROUP.get(k)); DEP[c.out]=p; K_.append(k); W[k]=GROUP.pop(k,None); N.add((k[0],k[1]-1,k[2]))
    y=F-1; za,zb,zc=66+DZ,72+DZ,80+DZ; X={z:[k[0] for k in K_ if k[2]==z and k[1]>=F] for z in(za,zb,zc)}
    N|={(216,y,zc+1)}|{(x,y,zc) for x in range(210,max(X[zc])+1)}|{(210,y,z) for z in range(zb,zc)}|{(x,y,zb) for x in range(min(X[zb]),max(max(X[zb]),210)+1)}|{(186,y,z) for z in range(za,zb)}|{(x,y,za) for x in range(min(X[za]),187)}
    for k in K_:
        if k[1]<F-2: N|={(x,k[1]-1,k[2]) for x in range(k[0],188)}      # the one in the gallery
        for v in range(y,k[1]-1): N.add((k[0],v,k[2])) if k[1]>=F else None
    assert all(GROUP.get(c) is None for c in N),[(c,GROUP[c]) for c in N if GROUP.get(c)]
    return K_,N,W
DEP={}
def network(out=()):
    """storage cables: along the row of network hoppers, up over the wall, to `out`, and below the floor to the depots.  The big storage sees the whole drawer group through a port of its own"""
    a=max(q[0] for q in NET); y=F+3; z=80+DZ; K_,N,W=depots(); C_=set(NET)|{(a,y+1,z),(a+1,y+1,z),(a+2,y+1,z),(a+3,y+1,z),(a+3,y+1,z+1)}|set(out)|N; FR='toms_storage:inventory_cable_connector'; l={}
    import d_trunk as TR
    for k in K_:
        if k[1]>F: l[k]='{block:%s}'%TR.data(TRIM)                       # seen from the corridor: looks like the trim it replaces
        fixkit.wake(*k,(FR+'_framed' if k in l else FR)+'[facing=up]',l.get(k)); GROUP[k]='net'
    fixkit.tom(sorted(C_)); [GROUP.__setitem__(c,'net') for c in N]
    for k in K_: fixkit.wake(*k,st(FR+'_framed' if k in l else FR,facing='up',**{q:v for q,v in fixkit.tomstate(k).items() if q!='up'}),l.get(k))
    io,cc=PORT; put(*io,'storagedrawers:controller_io'); GROUP[io]='io'; fixkit.wake(*cc,FR+'[facing=up]'); GROUP[cc]='net'; fixkit.merge(*cc,LAST); return cc
PORT=((219,F,72+DZ),(219,F-1,72+DZ))
def build(out=()):
    machines(); gallery(); fill()
    if NET and VAR=='full': network(out)
    for q in WIRES:
        if GROUP.get(tuple(q)) not in(None,'cable'): ERR.append(('cable',tuple(q),GROUP[tuple(q)]))
    r=check(); lay_wires()
    for q in list(WIRES)+[p for p,k in GROUP.items() if k=='su']: fixkit.WAKE.add(tuple(q))
    return r
def expo(f):
    """machines and drawers for the test script (local coordinates)"""
    import json
    json.dump(dict(m=[dict(id=q['id'],p=q['p'],b=q['b'],IN={str(k):v for k,v in q['IN'].items()},OUT={str(k):v for k,v in q['OUT'].items()},out=q['c'].out,n=q['c'].n,by=q['c'].by,kind=q['c'].kind,time=q['c'].time) for q in MACH],d=[(p,r) for p,r in DR],smax={i:smax(i) for q in MACH for _,i in q['IN'].values() if ':' in i}),open(f,'w'))
