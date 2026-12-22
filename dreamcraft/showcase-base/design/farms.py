"""Farms that feed the network: creature farms over a harvest wall, self-running fields, cable runs through ground and bridges"""
import math, json
import numpy as np
import kit
from kit import *; from arch import *; from rooms import *; from tech import *
import d_vault as VA
MOD={'c':'minecraft'}
def mid(i): return i if ':' in i else 'minecraft:'+i
def mobfarm(x,y,z,f,farm,mob,enh=('speed_enhancement',)*4,name_=None):
    """tier 3 creature farm with a captured creature and four enhancements"""
    m=mid(mob); nm=name_ or m.split(':')[1].replace('_',' ').title()
    q=['{Slot:0b,id:"easy_mob_farm:mob_capture_card",count:1,components:{"easy_mob_farm:mob_capture_data":{name:"%s",type:"%s",entityType:"%s"}}}'%(nm,m,m)]+['{Slot:%db,id:"easy_mob_farm:%s",count:1}'%(4+k,e) for k,e in enumerate(enh)]+['{Slot:20b,id:"easy_mob_farm:big_slot_upgrade",count:1}']
    put1(x,y,z,f'easy_mob_farm:{farm}[facing={f},farm_type={farm},tier_level=3]','{TierLevel:3,FarmType:"%s",Items:[%s]}'%(farm.upper(),','.join(q)))
def full4(x,y,z,f,L,count=512,wood='spruce',up=('emerald_storage_upgrade','void_upgrade')):
    q=[f'{{Item:{{id:"{mid(i)}",count:1}},Count:{count(i) if callable(count) else count}}}' for i in L]+['{}']*(4-len(L))
    put1(x,y,z,f'storagedrawers:{wood}_full_drawers_4[facing={f}]','{Drawers:[%s],Upgrades:[%s],Lock:1b}'%(','.join(q),','.join(f'{{Slot:{k}b,id:"storagedrawers:{u}",count:1}}' for k,u in enumerate(up))))
def ctrl(x,y,z,f): put1(x,y,z,st('storagedrawers:controller',facing=f) if 'facing' in B['storagedrawers:controller']['p'] else 'storagedrawers:controller')
def farmrow(x,y,z,f,along,L,wood='spruce',lamp='sea_lantern',top=None,post=None,count=512,col='#ffe9a8',cap=.55):
    """a row of creature farms above a wall of drawers. L: (farm,mob,[drops],enhancements). One controller joins all drawers;
    returns the cell of the network connection behind it"""
    ax,az=D4[along]; dx,dz=D4[f]; P=lambda k,v:(x+ax*k,y+v,z+az*k); IO='storagedrawers:controller_io'
    ctrl(*P(0,1),f); put1(*P(0,2),f'storagedrawers:{wood}_trim'); put1(*P(0,3),lamp)
    for i,(farm,mob,drops,enh) in enumerate(L):
        a,b=1+2*i,2+2*i; put1(*P(a,1),st(IO,facing=f) if 'facing' in B[IO]['p'] else IO); put1(*P(a,2),f'hopper[enabled=true,facing=down]'); mobfarm(*P(a,3),f,farm,mob,enh)
        full4(*P(b,1),f,drops[:4],count,wood); full4(*P(b,2),f,drops[4:8],count,wood); put1(*P(b,3),lamp)
        q=P(a,4); text(q[0]+.5+dx*.56,q[1]+.32,q[2]+.5+dz*.56,f,mid(mob).split(':')[1].replace('_',' ').upper(),col,cap)
    n=2*len(L)
    for k in range(n+1): put1(*P(k,4),top or 'polished_deepslate')
    for k in(-1,n+1):
        for v in range(1,5): put1(*P(k,v),post or top or 'polished_deepslate')
    c=(x-dx,y+1,z-dz); put1(*c,f'toms_storage:inventory_cable_connector[facing={f}]'); return c
def robot(x,y,z,f,crops,wood='oak',roof=None,panel='industrial_solar_panel',count=640,post='stripped_oak_log[axis=y]'):
    """field robot at crop height y on the field's frame: greenhouse controller with a solar panel, harvest shelf in front of it (towards f)"""
    dx,dz=D4[f]; r=RIGHT[f]; S_=[mid(c) for c in crops]; io={s:{f:'out'} for s in range(6)}; tr(x,y,z,f,'greenhouse_controller',1000,(),io,7); tr(x,y+1,z,f,panel,2000)
    c=(x+dx,y,z+dz); ctrl(*c,f); k=0
    for u,v in((-1,0),(1,0),(-1,1),(1,1),(0,1)): full4(c[0]+r[0]*u,y+v,c[2]+r[1]*u,f,S_[k:k+4],count,wood); k+=4
    for u in(-1,0,1):
        X,Z=c[0]+r[0]*u,c[2]+r[1]*u; put1(X,y+2,Z,roof[1] if roof else 'oak_slab[type=bottom]') if u else put1(X,y+2,Z,'lantern[hanging=false]')
    put1(c[0],y-1,c[2],'toms_storage:inventory_cable_connector[facing=up]'); return (c[0],y-1,c[2])
# ------------------------------------------------------------------ cables that follow the ground and the bridges
SOFT_=('leaves','_log','_wood','hedge','fence','wall','lantern','slab','stairs','carpet','snow[','flower','petals')
def ground(x,z,y,up=4,dn=9):
    """walkable full block near height y"""
    for q in range(y+up,y-dn-1,-1):
        i=get(x,q,z)
        if i and B.get(name(i),{}).get('full') and not any(w in name(i) for w in SOFT_): return q
    return None
def cells(P):
    """4-connected line through the x/z corner points, walked evenly"""
    out=[]
    for (a,b),(c,d) in zip(P,P[1:]):
        n=max(abs(c-a),abs(d-b),1); x,z=a,b; out.append((x,z)) if not out or out[-1]!=(x,z) else None
        for k in range(1,n+1):
            X,Z=round(a+(c-a)*k/n),round(b+(d-b)*k/n)
            if X!=x and Z!=z: out.append((X,z))
            x,z=X,Z; out.append((x,z))
    return out
def run(P,y,deep=1,cover='smooth_stone',up=4):
    """storage cable below the ground along the points; y = height to start looking for the ground. returns both ends"""
    last=None; first=None; C=cells(P); G_=[]
    for x,z in C:
        g=ground(x,z,y,up); 
        if g is not None: y=g
        G_.append(y-deep)
    for (x,z),h in zip(C,G_):
        if last is None: first=(x,h,z); VA.CABLES.add(first)
        else:
            lx,lh,lz=last; lo,hi=min(lh,h),max(lh,h)
            # climb inside the higher ground
            a=(lx,lz) if lh>=h else (x,z)
            for q in range(lo,hi+1): VA.CABLES.add((a[0],q,a[1]))
            VA.CABLES.add((x,h,z))
        last=(x,h,z)
    return first,last
def drop(a,b): VA.cable(a,b)
