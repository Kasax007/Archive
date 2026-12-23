"""server test of the last machines nobody has looked at: battery carts, the experience bank, the rubber grove. PRIVATE output (world coordinates)."""
import json
P=json.load(open('private.json')); ox,oz=P['ox'],P['oz']; at=lambda x,y,z: f'{x+ox} {y} {z+oz}'
D=dict(north=(0,-1),south=(0,1),west=(-1,0),east=(1,0)); EP='energizedpower:'; L=[]
box=lambda x,y,z: f'x={x+ox},y={y},z={z+oz},dx=0.9,dy=1,dz=0'
def carts(t):
    for z,k in((178,''),(180,'advanced_'),(182,'elite_')):
        for x,n in((241,'loading'),(243,'giving back')): L.append(f'say CART {t} {k or "basic_"} {n}'); L.append(f'execute as @e[type={EP}{k}battery_box_minecart,{box(x,151,z)}] run data get entity @s energy')
        for x,n in((240,'charger'),(244,'uncharger')): L.append(f'say BOX {t} {k or "basic_"} {n}'); L.append(f'data get block {at(x,151,z)}')
def xp(t):
    for x,y,n in((242,151,'tiny'),(243,151,'small'),(244,151,'medium'),(245,151,'large'),(246,152,'giant')): L.append(f'say XP {t} {n}'); L.append(f'data get block {at(x,y,171)}')
T=((165,197,6,'east'),(175,198,7,'west'),(163,203,7,'east'),(176,205,6,'west'),(165,211,7,'east'),(174,210,8,'west'),(166,217,6,'north'),(177,215,7,'west'))
def grove(t):
    for x,z,h,f in T:
        dx,dz=D[f]; L.append(f'say GROVE {t} {x},{z}')
        for q in('full=true','full=false','pouring=true'): L.append(f'execute if block {at(x+dx,152,z+dz)} techreborn:resin_basin[{q}] run say basin {q}')
        for y in range(151,151+h): L.append(f'execute if block {at(x,y,z)} techreborn:rubber_log[hassap=true] run say sap at height {y-150}')
        L.append(f'data get block {at(x+dx,151,z+dz)}')
L+=['@wait 4',f'forceload add {238+ox} {170+oz} {247+ox} {184+oz}',f'forceload add {160+ox} {195+oz} {180+ox} {220+oz}','@wait 6']
carts('start'); xp('start'); grove('start')
L+=[f'summon minecraft:experience_orb {246.5+ox} 154.2 {171.5+oz} {{Value:500s}}','@wait 4']; xp('after an orb of 500')
L+=['tick sprint 2400','@until 200 Sprint completed']; carts('2400 ticks later'); grove('2400 ticks later')
L+=['tick sprint 24000','@until 400 Sprint completed']; carts('a day later'); grove('a day later'); xp('a day later')
open('proto/mf1.txt','w').write('\n'.join(L)+'\n'); print(len(L))
