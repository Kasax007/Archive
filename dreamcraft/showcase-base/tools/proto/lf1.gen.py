"""lf1.gen.py (output PRIVATE): endurance test of the creatures in the world copy w12: build both new parts, one whole day at full speed, copies of the world after the build and after the day"""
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
W='/tmp/claude-0/s/227496826151/scratchpad/srv/w12/dimensions/minecraft/overworld'; T='/tmp/claude-0/s/227496826151/scratchpad/base/chk'
cp=lambda n:f'@sh rm -rf {T}/{n}; mkdir -p {T}/{n} && cp -r {W}/region {W}/entities {T}/{n}/ && du -sh {T}/{n} | cut -f1'
O=['gamerule max_command_sequence_length 1000000','time set day','weather clear','difficulty normal','@wait 5','tick query','@wait 1']+F+['@wait 60','say LOADED','forceload query','@wait 1','tick query','@wait 1',
 'function bounce:go','@until 300 DONE, \\d+ blocks','@wait 1','function life:go','@until 300 DONE, \\d+ blocks','@wait 5','data get storage bounce:v say','data get storage life:v say','@wait 1','save-all flush','@wait 12',cp('lfa'),
 'tick query','@wait 1','tick sprint 12000','@until 900 Sprint completed','@wait 1','tick query','@wait 1','save-all flush','@wait 12',cp('lfb'),'tick sprint 12000','@until 900 Sprint completed','@wait 1','tick query','@wait 1','execute store result score #n base.v if entity @e[tag=dclife]','@wait 1','save-all flush','@wait 12',cp('lfc')]
open(B+'proto/lf1.txt','w').write('\n'.join(O)+'\n'); print(len(O),'lines',len(F),'forceload rows',len(C),'chunks')
