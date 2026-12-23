"""lf3.gen.py (output PRIVATE): second endurance test of the creatures in the world copy w13 (all three additions stand there): the creatures are put back to their places, then two whole days at full speed; copies of the world before and after"""
import json, sys
B='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(B+'private.json')); ox,oz=P['ox'],P['oz']; D=json.load(open(B+'out/d_life.diff.json'))
C=set()
for t,x,y,z,nb in D['ents']:
    cx,cz=int((x+ox)//16),int((z+oz)//16)
    for a in(-1,0,1):
        for b in(-1,0,1): C.add((cx+a,cz+b))
rows={}
for cx,cz in C: rows.setdefault(cz,[]).append(cx)
F=[]
for cz,L in sorted(rows.items()):
    L.sort(); s=L[0]; q=s
    for c in L[1:]+[None]:
        if c is None or c!=q+1:
            F.append(f'forceload add {s*16} {cz*16} {q*16} {cz*16}'); s=c
        q=c
W='/tmp/claude-0/s/227496826151/scratchpad/srv/w13/dimensions/minecraft/overworld'; T='/tmp/claude-0/s/227496826151/scratchpad/base/chk'
cp=lambda n:f'@sh rm -rf {T}/{n}; mkdir -p {T}/{n} && cp -r {W}/region {W}/entities {T}/{n}/ && du -sh {T}/{n} | cut -f1'
N='execute store result score #n base.v if entity @e[tag=dclife]'
O=['gamerule max_command_sequence_length 1000000','gamerule advance_time true','gamerule spawn_monsters true','time set day','weather clear','difficulty normal','@wait 5','tick query','@wait 1']+F+['@wait 60','say LOADED','forceload query','@wait 1','tick query','@wait 1',
 'function life:go','@until 300 DONE, \\d+ blocks','@wait 5','data get storage life:v say',N,'@wait 1','scoreboard players get #n base.v','save-all flush','@wait 12',cp('lga'),'tick query','@wait 1']
for k in range(4): O+=['tick sprint 12000','@until 900 Sprint completed','@wait 1','tick query','@wait 1',N,'@wait 1','scoreboard players get #n base.v']+(['weather rain'] if k==1 else ['weather clear'])
O+=['save-all flush','@wait 12',cp('lgb')]
open(B+'proto/lf3.txt','w').write('\n'.join(O)+'\n'); print(len(O),'lines',len(F),'forceload rows',len(C),'chunks')
