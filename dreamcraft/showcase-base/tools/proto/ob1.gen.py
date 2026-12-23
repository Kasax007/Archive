"""ob1.gen.py: the 15 display blocks (skis at the lodge, telescope and planets of the observatory) with the right key, seen from inside (out/ob1.plan.json and out/ob1.srv.txt, PRIVATE)"""
import json, re, math
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(b+'private.json')); OX,OZ=P['ox'],P['oz']
tp=lambda x,y,z,*r: {'tp':[round(x+OX,2),y,round(z+OZ,2),*r],'t':40}
C=[]; ch=set()
for l in open(b+'out/packH/data/home/function/ents.mcfunction'):
    m=re.match(r'summon minecraft:block_display (\S+) (\S+) (\S+) .*block_state:(\{Name:"[^"]*"(?:,Properties:\{[^}]*\})?\}).*?scale:\[([^\]]*)\]',l)
    if not m: continue
    x=float(m[1])+(0 if '.' in m[1] else .5); z=float(m[3])+(0 if '.' in m[3] else .5); ch.add((math.floor(x)//16*16,math.floor(z)//16*16))
    C.append('data modify entity @e[type=minecraft:block_display,tag=dchome,x=%s,y=%s,z=%s,distance=..0.2,limit=1,nbt={transformation:{scale:[%s]}}] block_state set value %s'%(x,m[2],z,m[5],m[4].replace('Name:','id:').replace('Properties:','properties:')))
assert len(C)==15
look=lambda x,y,z,tx,ty,tz: tp(x,y,z,round(math.degrees(math.atan2(-(tx-x),tz-z)),1),round(-math.degrees(math.atan2(ty-(y+1.62),math.hypot(tx-x,tz-z))),1))
T=[dict(mod='look',steps=[{'c':'clear @p','t':4},{'c':'gamemode creative @p','t':4},{'rd':6,'t':5},look(-52,227,80.5,-47.5,230.6,84.5),{'w':80},{'drawn':1},{'hud':False},{'w':6},{'shot':'planets'},look(-44.4,227,89.2,-50,230,83.5),{'w':20},{'shot':'planets2'},look(-50.6,227,85.6,-53.5,228.4,82.5),{'w':20},{'shot':'telescope'},look(-51.5,227,80.2,-53.5,228.4,82.5),{'w':20},{'shot':'telescope2'},
  look(94.5,177.1,-198.5,94.5,178.6,-205),{'w':80},{'drawn':1},{'shot':'skis'},look(98.2,177.1,-200.5,96.2,178,-204.1),{'w':20},{'shot':'skis2'},{'hud':True}])]
json.dump(dict(setup=['time set 6000','weather clear','gamerule advance_time false','gamerule advance_weather false','gamemode creative @p'],tests=T),open(b+'out/ob1.plan.json','w'))
f=[f'forceload add {x} {z}' for x,z in sorted(ch)]; g=[q.replace(' add ',' remove ') for q in f]
open(b+'out/ob1.srv.txt','w').write('\n'.join(['op Dreamer',*f,'@wait 5',*C,'@wait 2',*g,'@until 1500 Dreamer left the game','save-all flush','@wait 5',''])); print(len(C),'commands',len(ch),'chunks')
