"""Machines with their own stock: supply drawer in front, product drawer behind, joined to one drawer group per row.
A network hopper asks the whole storage network every tick, a drawer on the machine's input side costs next to nothing;
product drawers without a void upgrade stop the machine as soon as they are full."""
from kit import *; from arch import *; from rooms import *; from tech import *; from farms import *
import d_vault as VA
MULT=dict(none=1,obsidian=2,copper=4,iron=8,gold=16,emerald=64,diamond=256,netherite=2048)
def stack(i): i=mid(i); return 1 if 'coolant_cell' in i else 16 if i.startswith('techreborn:') and (i.endswith('_cell') or i=='techreborn:cell') else 64
def cap(n,up,item): return {1:32,2:16,4:8}[n]*MULT[up]*stack(item)
def shelf(x,y,z,f,L,up='gold',void=False,wood='pale_oak',n=None):
    """locked full drawers with the items of L = [(item,count)…]; a count above the capacity is a mistake in the design"""
    n=n or (1 if len(L)==1 else 2 if len(L)==2 else 4); U=([] if up=='none' else [up+'_storage_upgrade'])+(['void_upgrade'] if void else []); q=[]
    for i,c in L: assert c<=cap(n,up,i),(i,c,cap(n,up,i)); q.append('{Item:{id:"%s",count:1},Count:%d}'%(mid(i),c))
    put1(x,y,z,f'storagedrawers:{wood}_full_drawers_{n}[facing={f}]','{Drawers:[%s],Upgrades:[%s],Lock:1b}'%(','.join(q+['{}']*(n-len(L))),','.join('{Slot:%db,id:"storagedrawers:%s",count:1}'%(k,u) for k,u in enumerate(U))))
def trim(*P,wood='pale_oak'):
    """plain blocks that join drawers to one group"""
    for p in P: put1(*p,f'storagedrawers:{wood}_trim')
def io(x,y,z,f): b='storagedrawers:controller_io'; put1(x,y,z,st(b,facing=f) if 'facing' in B[b]['p'] else b)
def port(x,y,z,d): put1(x,y,z,f'toms_storage:inventory_cable_connector[facing={d}]')
def hop(x,y,z,d='down'): put1(x,y,z,f'hopper[enabled=true,facing={d}]')
def lever(x,y,z,f,on=False): dx,dz=D4[f]; put1(x+dx,y,z+dz,f'lever[face=wall,facing={f},powered={"true" if on else "false"}]')
