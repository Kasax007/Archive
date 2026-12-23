"""second measurement: only the chunks with cables are loaded; profile + entity counts.  PRIVATE output."""
import sys; sys.path.insert(0,'.'); sys.argv=['x']
from costplan import G, rects, ox, oz, HX, HZ
rem=[k for g in G if g!='cables' for k in G[g]]
fl=lambda w,R: [f'forceload {w} {a*16-HX+ox} {b*16-HZ+oz} {c*16-HX+ox} {e*16-HZ+oz}' for a,b,c,e in rects(R)]
L=fl('add',G['cables'])+['@wait 8','forceload query','tick sprint 2500','@until 200 Sprint completed','say COST cables only','tick sprint 2000','@until 200 Sprint completed','spark profiler start --timeout 50 --interval 2 --save-to-file','@wait 58','execute if entity @e','execute if entity @e[type=!minecraft:item_display,type=!minecraft:text_display,type=!minecraft:block_display]']
for t in ('villager','armor_stand','item_display','text_display','block_display','chicken','cow','cod','salmon','tropical_fish','squid','glow_squid','drowned','dolphin','bat','item','item_frame','glow_item_frame','painting'): L.append(f'execute if entity @e[type=minecraft:{t}]')
# gamerules one after the other: what costs the ticking of the chunks itself?
L+=['say COST cables, no random ticks','gamerule random_tick_speed 0','tick sprint 2000','@until 200 Sprint completed','gamerule random_tick_speed 3','say COST cables, no spawning','gamerule spawn_mobs false','tick sprint 2000','@until 200 Sprint completed','gamerule spawn_mobs true']
L+=['say COST cables, no weather','weather clear','tick sprint 2000','@until 200 Sprint completed']
L+=fl('add',[k for g in G for k in G[g]])+['@wait 10','tick sprint 600','@until 200 Sprint completed','save-all flush','@wait 8']
open('proto/cost2.txt','w').write('\n'.join(L)+'\n'); print(len(L))
