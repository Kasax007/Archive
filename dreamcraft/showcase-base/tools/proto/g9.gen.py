"""g9.gen.py: the cat in the tea house at her new place, the keeper of the lighthouse under his full name, the belt switch (out/g9.plan.json and out/g9.srv.txt, PRIVATE)"""
import json, re
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(b+'private.json')); OX,OZ=P['ox'],P['oz']
tp=lambda x,y,z,*r: {'tp':[round(x+OX,2),y,round(z+OZ,2),*r],'t':40}
c=lambda cmd,exp,nm: dict(c=cmd,expect=exp,name=nm,t=4)
L=next(l for l in open(b+'out/packL/data/life/function/ents.mcfunction') if '"Mochi"' in l).strip(); m=re.match(r'summon (\S+) (\S+) (\S+) (\S+) ',L); x,z=float(m[2])-OX,float(m[4])-OZ
sel='@e[name="Mochi",limit=1]'; T=[]
T.append(dict(mod='mochi',steps=[{'c':'clear @p','t':4},{'c':'gamemode creative @p','t':4},{'rd':6,'t':5},tp(-219.5,170.1,2.4,180,25),{'w':60},{'drawn':1},{'hud':False},{'w':6},{'shot':'fire'},tp(-222.6,170.1,1.2,-125,22),{'w':20},{'shot':'side'},{'hud':True},
  c(f'data modify entity {sel} Owner set from entity @p UUID','Modified','the test player becomes the owner'),c('execute if entity @e[name="Mochi"]','Count: 1','one Mochi'),{'meet':'Mochi','name':'walk up to Mochi'},{'use':1,'t':10},c(f'data get entity {sel} Sitting','0b','Mochi gets up after a click'),{'w':40},{'shot':'up'},{'meet':'Mochi','name':'walk up to Mochi again'},{'use':1,'t':10},c(f'data get entity {sel} Sitting','1b','Mochi sits down again'),c(f'data get entity {sel} Pos',r'1[67]\d','her place')]))
T.append(dict(mod='fenn',steps=[tp(-125.5,67.1,-170.5),{'w':20},{'meet':'Keeper Tobias Fenn','name':'walk up to Keeper Tobias Fenn'},{'use':1,'t':25},{'screen':'NpcDialog','name':'he talks'},{'shot':'fenn'},{'esc':1,'t':8}]))
l=(234,152,178); st=lambda v: f'execute if block {l[0]+OX} {l[1]} {l[2]+OZ} lever[powered={v}]'
T.append(dict(mod='switch',steps=[{'aimat':[l[0]+OX,l[1],l[2]+OZ],'stands':[[l[0]+.5+OX+dx,151.02,l[2]+.5+OZ+dz] for dx,dz in((0,-2),(1.5,-1.5),(-1.5,-1.5),(2,0),(0,2))],'name':'stand before the switch'},{'use':1,'t':10},c(st('true'),'passed','the switch is on'),{'w':30},{'shot':'on'},{'use':1,'t':10},c(st('false'),'passed','and off again')]))
json.dump(dict(setup=['time set 5000','weather clear','gamerule advance_time false','gamerule advance_weather false','gamemode creative @p'],tests=T),open(b+'out/g9.plan.json','w'))
X,Z=int(float(m[2])//1),int(float(m[4])//1)
open(b+'out/g9.srv.txt','w').write(f'op Dreamer\nforceload add {X} {Z}\n@wait 4\nkill @e[name="Mochi"]\n@wait 2\n{L}\nforceload remove {X} {Z}\n@until 3000 Dreamer left the game\nsave-all flush\n@wait 5\n'); print('Mochi at',round(x,2),m[3],round(z,2),{t['mod']:len(t['steps']) for t in T})
