"""test of the design with the reactor and the wards awake all the time: build it, restart the server, look at the storage without any player, let the farms work, measure the ticks and the energy.
p14.gen.py DESIGN WORLD.  PRIVATE output (world coordinates)."""
import json, sys, pickle, numpy as np
sys.path.insert(0,'.'); import mkbase, force
D,WORLD=(sys.argv[1:]+['full14','w8'])[:2] if len(sys.argv)>2 else ('full14','w8'); P=json.load(open('private.json')); ox,oz=P['ox'],P['oz']; HX,HZ=mkbase.HX,mkbase.HZ
z=np.load(D+'.npz',allow_pickle=True); v,s=z['v'],[str(q) for q in z['s']]; BE=pickle.load(open(D+'.pkl','rb'))['BE']; F=mkbase.functional(v,s,BE); W=mkbase.busy(v,s); more=[c for c in W if c not in set(F)]
WA=[(x+force.X0,y+force.Y0,z_+force.Z0) for y,z_,x in force.wards(BE)]
fl=lambda w,C:[f'forceload {w} {a*16-HX+ox} {b*16-HZ+oz} {c*16-HX+ox} {e*16-HZ+oz}' for a,b,c,e in mkbase.rects(C)]; at=lambda x,y,z_: f'{x+ox} {y} {z_+oz}'
box=f'{-272+ox} 32 {-248+oz} {271+ox} 319 {247+oz}'; T={'vault':(59,142,-33),'vault_craft':(60,142,-33),'tea':(-225,171,0),'beacon':(133,161,-46)}; chk=mkbase.BASE+'/chk/'
sprint=lambda n,t: [f'say COST {t}',f'tick sprint {n}','@until 400 Sprint completed']
def state(t):
    """the reactor's fuel and product, the energy of the wards, the shared store"""
    return [f'say STATE {t}',f'data get block {at(146,152,180)} Drawers[0].Count',f'data get block {at(144,152,180)} Drawers[0].Count',f'dcbase items {at(185,156,165)}']+[f'data get block {at(*q)} energy' for q in WA]+['save-all flush','@wait 8',f'@sh python3 {mkbase.BASE}/pool.py {WORLD} {t}']
A=['tick query','function base:go','@until 900 BASE DONE','@wait 3','data get storage base:v noent','data get storage base:v bad','forceload query',f'dcbase survive {box} {chk}survive.txt','@until 200 cannot stay',f'dcbase shape {box} {chk}shape.txt','@until 200 would change',f'dcbase burn {mkbase.BASE}/flam.json','@until 30 BURN']
A+=[f'dcbase terminal {at(*T["vault"])} {chk}t0.txt','@wait 1']+state('just built')+sprint(1200,'settling')+sprint(3000,'final set')+[f'dcbase terminal {at(*T["vault"])} {chk}t1.txt']+state('4200 ticks later')
open('proto/p14a.txt','w').write('\n'.join(A)+'\n')
R=['@wait 5','forceload query']+[f'dcbase terminal {at(*q)} {chk}r_{k}.txt' for k,q in T.items()]+['@wait 1']+sprint(1200,'settling after the restart')+[f'dcbase terminal {at(*T["vault"])} {chk}r1.txt']+state('after the restart')+sprint(4000,'final set, run 1')+sprint(4000,'final set, run 2')+['spark profiler start --timeout 60','@wait 63','@until 40 (spark.lucko|sparkprofile|Profiler)']
R+=sprint(12000,'farms')+[f'dcbase terminal {at(*T["vault"])} {chk}r2.txt']+state('nobody there for 20000 ticks')
R+=['say COST a visitor everywhere']+fl('add',more)+['@wait 12']+sprint(1200,'settling, everything loaded')+[f'dcbase terminal {at(*T["vault"])} {chk}r3.txt']+state('visitors everywhere, begin')+sprint(6000,'everything loaded')+[f'dcbase terminal {at(*T["vault"])} {chk}r4.txt']+state('visitors everywhere, 6000 ticks')+fl('remove',more)+['@wait 5']+sprint(1200,'settling, halls asleep again')+sprint(3000,'final set again')+[f'dcbase terminal {at(*T["vault"])} {chk}r5.txt']+state('halls asleep again')
open('proto/p14b.txt','w').write('\n'.join(R)+'\n'); print(len(A),len(R),'forced',len(F),'all',len(W),'more',len(more),'wards',len(WA))
