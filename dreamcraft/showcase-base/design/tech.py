"""Working technology: machines with energy and side settings, belts, cables, storage network connections, captions"""
import json, re
import numpy as np
from kit import *; from arch import *; from rooms import *
import kit
SIX=dict(down=0,up=1,north=2,south=3,west=4,east=5); VEC=dict(down=(0,-1,0),up=(0,1,0),north=(0,0,-1),south=(0,0,1),west=(-1,0,0),east=(1,0,0)); INV={'down':'up','up':'down','north':'south','south':'north','west':'east','east':'west'}
# ------------------------------------------------------------------ Tech Reborn
def slotcfg(n,io):
    """side settings of a Tech Reborn machine; io = {slot: {'up':'in','down':'out'}}"""
    q=[]
    for s in range(n):
        a={SIX[k]:(1 if v=='in' else 2) for k,v in io.get(s,{}).items()}
        q.append('slot_%d:{slotID:%d,%s,input:%db,output:%db,filter:0b}'%(s,s,','.join('side_%d:{side:%d,config:{config:%d},slot:%d}'%(k,k,a.get(k,0),s) for k in range(6)),1 if 1 in a.values() else 0,1 if 2 in a.values() else 0))
    return 'slotConfig:{size:%d,%s}'%(n,','.join(q))
def nbt(*parts): return '{'+','.join(p for p in parts if p)+'}'
def tr(x,y,z,f,b,energy=None,slots=(),io=None,n=3,extra=''):
    """a Tech Reborn machine; slots = (slot,id,count)…"""
    s=st('techreborn:'+b,facing=f) if 'facing' in B['techreborn:'+b]['p'] else 'techreborn:'+b
    e='PowerAcceptor:{energy:%dL}'%energy if energy else ''; i='Items:{Items:[%s]}'%','.join('{Slot:%db,id:"%s",count:%d}'%q for q in slots) if slots else ''
    put1(x,y,z,s,nbt(e,i,slotcfg(n,io) if io else '',extra) if e or i or io or extra else None)
def ep(x,y,z,f,b,energy=None,slots=(),extra=''):
    """an Energized Power machine"""
    s='energizedpower:'+b; s=st(s,facing=f) if 'facing' in B[s]['p'] else s
    e='energy:%dL'%energy if energy else ''; i='inventory:{Items:[%s]}'%','.join('{Slot:%db,id:"%s",count:%d}'%q for q in slots) if slots else ''
    put1(x,y,z,s,nbt(e,i,extra) if e or i or extra else None)
# ------------------------------------------------------------------ belts
def belt(P,tier='fast_',items=(),every=4,close=False):
    """conveyor belts along the corner points (same height); items = ids riding on it"""
    L=[]; pts=list(P)+([P[0]] if close else [])
    for (a,b,c),(d,_,e) in zip(pts,pts[1:]):
        dx,dz=int(np.sign(d-a)),int(np.sign(e-c)); x,z=a,c
        while (x,z)!=(d,e): L.append((x,b,z,dx,dz)); x+=dx; z+=dz
    if not close: L.append((pts[-1][0],pts[-1][1],pts[-1][2],dx,dz))
    N={(1,0):'west_east',(-1,0):'east_west',(0,1):'north_south',(0,-1):'south_north'}
    for k,(x,y,z,dx,dz) in enumerate(L):
        be='{inventory:{Items:[{Slot:1b,id:"%s",count:1}]}}'%items[(k//every)%len(items)] if items and k%every==0 else None
        put1(x,y,z,f'energizedpower:{tier}item_conveyor_belt[facing={N[(dx,dz)]}]',be)
    return L
def loader(x,y,z,f,tier='fast_'): put1(x,y,z,f'energizedpower:{tier}item_conveyor_belt_loader[enabled=true,facing={f}]')
# ------------------------------------------------------------------ energy cables: collected, then connected
WIRES={}
def wire(kind,*P,cover=None):
    """energy cable (techreborn:<kind>_cable) between the points, axis by axis; cover = block it hides behind"""
    def one(q): 
        if q not in WIRES or cover: WIRES[q]=(kind,cover)
    for (a,b,c),(d,e,f) in zip(P,P[1:]):
        x,y,z=a,b,c; one((x,y,z))
        for tx,ty,tz in((d,b,c),(d,e,c),(d,e,f)):
            while(x,y,z)!=(tx,ty,tz): x+=int(np.sign(tx-x)); y+=int(np.sign(ty-y)); z+=int(np.sign(tz-z)); one((x,y,z))
    if len(P)==1: one(tuple(P[0]))
def power(i):
    """does the block take or give energy?"""
    n=name(i); m=n.split(':')
    return (m[0]=='techreborn' and (B[n].get('be') is not None) and not any(q in n for q in('casing','drain','resin','storage_buffer','tank_unit','storage_unit','alarm'))) or (m[0]=='energizedpower' and B[n].get('be') is not None and not any(q in n for q in('belt','pipe','tank','silo','xp_','drain','press_mold_maker'))) or (m[0].startswith('rftools') and B[n].get('be') is not None and not any(q in n for q in('information','shielding',':screen','composer','modular_storage','tank','template','logic','timer','counter','sequencer','sensor','invchecker',':wire','analog','digit','redstone_','absorber','mover','agitator','infuser','workbench','node')))
EPW={}
def epwire(kind,*P):
    """energy cable of Energized Power (energizedpower:<kind>_cable) between the points, axis by axis"""
    for (a,b,c),(d,e,f) in zip(P,P[1:]):
        x,y,z=a,b,c; EPW[(x,y,z)]=kind
        for tx,ty,tz in((d,b,c),(d,e,c),(d,e,f)):
            while(x,y,z)!=(tx,ty,tz): x+=int(np.sign(tx-x)); y+=int(np.sign(ty-y)); z+=int(np.sign(tz-z)); EPW[(x,y,z)]=kind
    if len(P)==1: EPW[tuple(P[0])]=kind
def lay_ep():
    for (x,y,z),kind in EPW.items():
        p={}
        for d,(dx,dy,dz) in VEC.items():
            q=(x+dx,y+dy,z+dz); i=get(*q); sun=bool(i) and name(i).startswith('energizedpower:solar_panel')
            p[d]='true' if EPW.get(q)==kind or q in WIRES or (i and q not in EPW and (d=='up' if sun else power(i))) else 'false'
        put1(x,y,z,st(f'energizedpower:{kind}_cable',waterlogged='false',**p))
OWNER_=None
def owner():
    global OWNER_
    if OWNER_ is None: OWNER_=json.load(open(kit.BASE+'/private.json')).get('owner','00000000-0000-0000-0000-000000000000')
    return OWNER_
def su(x,y,z,f,switched=False):
    """interdimensional storage unit: gives the shared energy to its front side; switched = only with a redstone signal beside it"""
    put1(x,y,z,f'techreborn:interdimensional_su[facing={f}]','{ownerUdid:"%s"%s}'%(owner(),',redstoneConfig:{elements:{power_io:"ENABLED_ON"}}' if switched else ''))
def detector(x,y,z,radius,feed='down'):
    """player detector of Tech Reborn with a storage unit of its own (on the side `feed`): gives a signal while anybody is within the radius"""
    put1(x,y,z,'techreborn:player_detector[type=all]','{radius:%d,ownerID:"%s",PowerAcceptor:{energy:10000L}}'%(radius,owner())); a,b,c=VEC[feed]; su(x+a,y+b,z+c,INV[feed])
def prune():
    """dead ends of the energy lines (cells that neither join two others nor touch a machine) are not laid; a hidden one becomes the block it looks like"""
    n0=len(WIRES)
    while True:
        drop=[]
        for q in WIRES:
            N=[(q[0]+a,q[1]+b,q[2]+c) for a,b,c in VEC.values()]
            if sum(k in WIRES for k in N)<=1 and not any(k not in WIRES and get(*k) and power(get(*k)) for k in N): drop.append(q)
        if not drop: break
        for q in drop:
            c=WIRES.pop(q)[1]; m=re.match(r'\{id:"([^"]+)"(?:,properties:\{(.*)\})?\}$',c) if c else None
            if m: put1(*q,m[1]+('['+re.sub(r'\s|"','',m[2]).replace(':','=')+']' if m[2] else ''))
    print('energy lines',n0,'->',len(WIRES))
def lay_wires():
    prune(); lay_ep()
    for (x,y,z),(kind,cover) in WIRES.items():
        b=f'techreborn:{kind}_cable'; p={}
        for d,(dx,dy,dz) in VEC.items(): q=(x+dx,y+dy,z+dz); i=get(*q); p[d]='true' if q in WIRES or (i and power(i)) else 'false'
        put1(x,y,z,st(b,covered='true' if cover else 'false',**p),'{cover:%s}'%cover if cover and cover.startswith('{') else None)
# ------------------------------------------------------------------ Tom's storage network
def netdrawer(x,y,z,f,item,count,wood='spruce',n=1,cap=('diamond_storage_upgrade','void_upgrade')):
    """a locked product drawer (front to f) with its network connection behind it; returns the cell of the connection"""
    dx,_,dz=VEC[f]; items_=[item] if isinstance(item,str) else list(item)
    q=[f'{{Item:{{id:"{i}",count:1}},Count:{count}}}' for i in items_]+['{}']*(n-len(items_)); U=','.join(f'{{Slot:{k}b,id:"storagedrawers:{u}",count:1}}' for k,u in enumerate(cap))
    put1(x,y,z,f'storagedrawers:{wood}_full_drawers_{n}[facing={f}]','{Drawers:[%s],Upgrades:[%s],Lock:1b}'%(','.join(q),U)); c=(x-dx,y,z-dz); put1(*c,f'toms_storage:inventory_cable_connector[facing={f}]'); return c
def intake(x,y,z,item,f='down'):
    """a network hopper at x/y/z that takes one item out of the network behind it"""
    put1(x,y,z,f'toms_storage:basic_inventory_hopper[enabled=true,facing={f}]','{Filter:{id:"%s",count:1}}'%item)
def emitter(x,y,z,f,item,count,less=False): put1(x,y,z,f'toms_storage:level_emitter[facing={f},powered=false]','{Filter:{id:"%s",count:1},Count:%d,lessThan:%db}'%(item,count,1 if less else 0))
