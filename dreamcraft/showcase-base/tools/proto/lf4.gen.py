"""lf4.gen.py: writes proto/lf4.txt (PRIVATE, world coordinates): does the tide dragon stay in the pet hall? Four with the old home (doorway, radius 9), four with the new one"""
import json
B='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(B+'private.json')); ox,oz=P['ox'],P['oz']
L=['gamerule advance_time true','time set day','weather clear','difficulty normal',f'forceload add {-222+ox} {136+oz} {-164+ox} {190+oz}','@wait 25']
L+=['kill @e[type=tamacraft:tide_dragon]','@wait 2']
def s(n,x,z,hx,hz,r): return f'summon tamacraft:tide_dragon {x+ox} 195 {z+oz} {{Tags:["pethall"],CustomName:"{n}",PersistenceRequired:1b,home_radius:{r},home_pos:[I;{hx+ox},195,{hz+oz}],Invulnerable:1b}}'
for i in range(4): L+=[s(f'old{i}',-189.5,162.5,-190,162,9),s(f'new{i}',-193.5,163.5,-196,165,5)]
for t in('desert_dragon','jungle_dragon','void_kitten','pebble_golem','sculk_wisp','mimic','ember_pup'): L.append(f'tag @e[type=tamacraft:{t},x={-194+ox},y=195,z={165+oz},distance=..40] add pethall')
L+=['@wait 2','execute as @e[tag=pethall] run data get entity @s Pos','@wait 1']
for d in range(3):                       # three days; at night, in the rain and by day
    L+=['weather '+('rain' if d==1 else 'clear'),'say DAY %d'%d,'tick sprint 24000']
    L+=['@wait 0.7','execute as @e[tag=pethall] run data get entity @s Pos']*110
    L+=['@until 600 Sprint completed','@wait 1']
L+=['execute as @e[tag=pethall] run data get entity @s Pos','say OVER','@wait 2']
open(B+'proto/lf4.txt','w').write('\n'.join(L)+'\n'); print(len(L),'lines')
