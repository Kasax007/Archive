"""No limits any more: every drawer of the great storage and every drawer a farm fills gets the storage upgrade without a limit in place of its diamond or emerald one.  Contents stay.
Drawers that feed a machine keep their limit, otherwise one supply line would drain the storage into them."""
import sys, collections
import kit, fixkit
from kit import *
MODS=[]
STORE='storagedrawers:creative_storage_upgrade'
def modify(x,y,z,cmd): MODS.append((x,y,z,name(get(x,y,z)),cmd))
def zone(p):
    x,y,z=p
    if 150<=x<=226 and 60<=z<=98 and 139<=y<=160: return 'mob farms' if x>=187 and y<=145 else 'factory'
    if (x-60)**2+(z+30)**2<=900 and 135<=y<=160: return 'vault'
    return 'other'
def build():
    n=collections.Counter()
    for p,e in sorted(fixkit.OLDBE.items()):
        if not str(e.get('id','')).startswith('storagedrawers:') or 'Drawers' not in e: continue
        U=[(int(u['Slot']),str(u['id']).split(':')[1]) for u in e.get('Upgrades') or []]; z=zone(p); k=[(s,i) for s,i in U if i in('diamond_storage_upgrade','emerald_storage_upgrade')]
        if z=='factory' or (z=='other' and not any(i=='void_upgrade' for s,i in U)): n[z+' keeps its limit']+=1; continue
        if not k: n[z+' without a big upgrade']+=1; continue
        modify(*p,'data modify block @P@ Upgrades[{Slot:%db}].id set value "%s"'%(k[0][0],STORE)); n[z+' unlimited']+=1
    print('drawers',dict(n))
