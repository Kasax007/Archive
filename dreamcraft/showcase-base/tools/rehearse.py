"""rehearse.py : writes proto/r1.txt (PRIVATE) - simulated player builds in a fresh world copy, then the scan; `rehearse.py check WORLD` looks whether they are still there after the build"""
import json, sys
from blk import state
B='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(B+'private.json')); ox,oz=P['ox'],P['oz']
G=[  # local place, block, data, what for
 *[((-201+a,295,99+b),'minecraft:cobblestone','','platform in the empty sky') for a in range(3) for b in range(3)],((-200,296,100),'minecraft:chest[facing=north]','{Items:[{Slot:0b,id:"minecraft:diamond",count:7}]}','chest in the empty sky'),
 ((-85,139,-35),'minecraft:crafting_table','','table on the home island'),((-84,139,-35),'minecraft:chest[facing=north]','{Items:[{Slot:3b,id:"minecraft:emerald",count:5}]}','chest on the home island'),((-83,139,-35),'minecraft:torch','','torch on the home island'),
 *[((-166+a,195,95),'minecraft:oak_planks','','planks on the wild island') for a in range(3)],((-165,196,95),'minecraft:barrel[facing=up]','{Items:[{Slot:1b,id:"minecraft:gold_ingot",count:9}]}','barrel on the wild island'),
 *[((55+a,147,140),'minecraft:cobblestone','','row of stones in the air where the farm will stand') for a in range(4)],((60,45,200),'minecraft:glowstone','','lamp under the sea'),
]
if len(sys.argv)>1 and sys.argv[1]=='check':
    bad=0
    for p,b,n,t in G:
        s,be=state(sys.argv[2],*p); ok=s.split('[')[0]==b.split('[')[0] and (not n or n.split('id:"')[1].split('"')[0] in (be or '')); bad+=not ok; print('ok  ' if ok else 'LOST',p,b,'->',s,(be or '')[:90],'|',t)
    print('lost',bad,'of',len(G)); sys.exit(bool(bad))
L=[f'execute in minecraft:overworld run forceload add {p[0]+ox} {p[2]+oz}' for p,_,_,_ in G]+['@wait 12']+[f'setblock {p[0]+ox} {p[1]} {p[2]+oz} {b}{n}' for p,b,n,_ in G]+['@wait 2']+[f'forceload remove {p[0]+ox} {p[2]+oz}' for p,_,_,_ in G]
L+=['tick query','function base:scan','@until 400 SCAN DONE','@wait 2','tick query','save-all flush','@wait 15']
open(B+'proto/r1.txt','w').write('\n'.join(L)+'\n'); print(len(L),'lines,',len(G),'blocks')
