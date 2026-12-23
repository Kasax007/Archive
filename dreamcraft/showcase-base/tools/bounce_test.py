"""bounce_test.py NAME: plan for trying out the Bounce Bay with the real client on the local server (PRIVATE: world coordinates, only in out/).
Run: duo.sh NAME (the data pack out/packB_test must lie in the world's datapacks as `bounce`)."""
import json, math, sys
BASE='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(BASE+'private.json')); OX,OZ=P['ox'],P['oz']; name=sys.argv[1]; T=[]
def tpf(x,y,z,yaw=0,pitch=0,t=12): return {'tp':[round(x+OX,2),round(y,2),round(z+OZ,2),yaw,pitch],'t':t}
def add(mod,*steps): T.append(dict(mod=mod,steps=list(steps)))
def at(x,z,r,y0,y1,nm): return {'dist':[round(x+OX,2),round(z+OZ,2),0,r],'y':[y0,y1],'name':nm}
boots=lambda on: {'c':'item replace entity @p armor.feet with '+('raft:slime_boots' if on else 'minecraft:air'),'t':3}
heal={'c':'effect give @p minecraft:instant_health 1 10 true','t':8}
SX,SZ=-169.5,-91.5
start=lambda pitch=39: [tpf(SX,64.02,SZ,180,pitch,6),{'w':10}]
add('build',{'poll':'data get storage bounce:v say','expect':r'DONE, \d+ blocks, wrong 0, entities 66 of 66','max':60,'name':'every block and every text stands'},
    {'c':'execute if entity @e[type=minecraft:slime,tag=dcbounce]','expect':'Count: 3','name':'three little slimes','t':4},
    {'c':f'execute if items block {-180+OX} 64 {-96+OZ} container.* raft:slime_boots','expect':'passed','name':'the chest holds boots','t':4},
    *[{'c':f'data get block {x+OX} {y} {z+OZ} Book.components."minecraft:written_book_content".pages[14]','expect':'Bounce Bay','name':'the guide book knows the bay: '+n,'t':4} for x,y,z,n in((60,160,24,'fountain'),(-83,171,4,'waypoint isle'))],
    tpf(-178.2,64.02,-95.5,90,38),{'w':8},{'use':1,'t':20},{'screen':'Container|Chest','name':'the chest opens'},{'shot':'chest'},{'esc':1,'t':5})
S=[{'c':'gamerule natural_health_regeneration false','expect':'false','name':'no healing by itself: every lost heart stays visible','t':3},{'c':'gamemode survival @p','t':5},heal,{'c':'item replace entity @p weapon.mainhand with raft:slime_slingshot','t':3},boots(False)]
S+=[*start(),{'path':130,'fling':30,'touch':[[1,0,38,6.5]],'health':20,'name':'slingshot without boots: lands on the first target, unhurt'}]
for a in(30,50): S+=[*start(a),{'path':130,'fling':30,'touch':[[1,0,38,6.5]],'health':20,'name':f'the same with the view at {a} degrees'}]
S+=[boots(True),*start(),{'path':190,'fling':30,'touch':[[1,0,38,6.5],[2,0,55,9]],'health':20,'name':'with boots: first target, then the second one, view at 39 degrees'}]
for a in(30,34,45,50): S+=[*start(a),{'path':190,'fling':30,'touch':[[1,0,38,6.5],[2,0,55,9]],'health':20,'name':f'with boots: both targets, view at {a} degrees'}]
add('range',*S)
S=[boots(False)]
for y,l,h in((68,2,5),(73,3,10),(83,4,20),(93,5,30)): S+=[heal,tpf(-193.5,y+1.02,-94.5,0,0),{'w':10},{'path':200,'fwd':80,'touch':[[1,0,8,5]],'bounce':[h*.35,h*1.05],'health':20,'name':f'board {h}: onto the slime and up again, unhurt'}]
S+=[boots(True),tpf(-193.5,94.02,-94.5,0,0),{'w':10},{'path':260,'fwd':80,'touch':[[1,0,8,5]],'bounce':[12,31],'health':20,'name':'board 30 with boots'}]
S+=[boots(False),tpf(-193.5,64.02,-95.5,0,0),{'w':10}]
for y in(69,74,84,94): S+=[{'holdjump':3,'t':14},at(-193.5,-95.5,1.5,y-.2,y+.7,f'elevator up to {y-1}')]
for y in(84,74,69,64): S+=[{'sneak':3},{'w':12},at(-193.5,-95.5,1.5,y-.2,y+.7,f'elevator down to {y-1}')]
S+=[tpf(-194.5,64.02,-97.5,90,0),{'w':5},{'holdjump':90},{'c':'data get entity @p Pos[1]','t':2},at(-194.5,-97.5,1.2,69,95,'the rope ladder leads up')]
add('tower',*S)
S=[tpf(-169.5,66.02,-117.5,0,0),{'w':10},{'forward':95},{'w':5},at(-169.5,-99.5,2.5,63.9,64.6,'on foot from the terrace to the jetty'),
   tpf(-182.5,64.02,-95.5,90,0),{'w':5},{'forward':50},{'w':5},at(-193,-95.5,2.5,63.9,64.6,'over the bridge to the tower'),
   tpf(-160.5,64.02,-92.5,0,0),{'w':5},{'forward':250},{'w':5},at(-160.5,-35,9,62.9,64.6,'along the pontoon to the far end'),
   tpf(-164.6,61.6,-70.5,-90,0),{'w':10},{'fwdjump':45},{'w':5},at(-160.5,-70.5,3.2,62.9,64.6,'out of the water onto the pontoon'),
   tpf(-169.5,61.4,-46.6,0,0),{'w':10},{'fwdjump':45},{'w':5},at(-169.5,-40,5.5,62.8,64.6,'out of the water onto the second target')]
S+=[{'c':'gamerule natural_health_regeneration true','t':3}]
add('ways',*S)
S=[{'c':'gamemode creative @p','t':4},{'c':'time set 18000','t':4},{'c':'difficulty hard','t':2}]
for c in((-169.5,64.02,-95),(-193.5,64.02,-95.5),(-160.5,63.02,-45)): S+=[tpf(*c),{'w':420},{'c':f'dcbase mobs {OX} {OZ}','t':6}]
add('night',*S,{'c':'time set 5000','t':4},{'c':'difficulty normal','t':2})
L=[('bay_overview',(-138,90,-52),(-180,66,-86),12,5000),('bay_board',(-169.5,66.6,-90.8),(-169.5,66.5,-98),8,5000),('bay_welcome',(-169.5,67,-106.5),(-169.5,66.5,-98),8,5000),('bay_items',(-174.6,66.1,-95.5),(-181,65.6,-95.5),8,5000),
   ('bay_steak',(-168,67.2,-94),(-161.5,65.6,-99.5),8,5000),('bay_slimes',(-163,66.6,-95.6),(-163,65.8,-100),8,5000),('bay_targets',(-169.5,71,-80),(-169.5,60,-48),12,5000),('bay_target',(-156,69,-63),(-169,62.5,-51),10,5000),('bay_tower',(-176,72,-78),(-194,79,-94),10,5000),
   ('bay_tower_foot',(-184.5,66.6,-95.5),(-193,66.6,-95.5),8,5000),('bay_top',(-193.5,98,-88),(-170,62,-64),12,5000),('bay_end',(-160.5,66,-37),(-160.5,65,-27),10,5000),('bay_path',(-172.5,68,-121.5),(-169.5,65,-106),8,5000),('bay_night',(-138,90,-52),(-180,66,-86),12,18000),('bay_night_range',(-169.5,66,-96),(-169.5,62,-55),12,18000)]
only=sys.argv[2].split(',') if len(sys.argv)>2 else None      # e.g. build,range,tower : repeat a part
if only: T=[t for t in T if t['mod'] in only]; L=[q for q in L if q[0] in only]
json.dump([list(q) for q in L],open(BASE+f'out/{name}.pics.json','w'))
json.dump({'setup':['time set 5000','weather clear','gamerule advance_time false','gamerule advance_weather false','gamemode creative @p'],'tests':T},open(BASE+f'out/{name}.plan.json','w'))
open(BASE+f'out/{name}.srv.txt','w').write('\n'.join(['op Dreamer','forceload query','function bounce:go','@until 90 DONE bounce','forceload query','@until 1800 Dreamer joined the game','@until 2400 Dreamer left the game','tick query','function bounce:undo','@until 60 UNDONE bounce','@wait 2','save-all flush','@wait 6'])+'\n')
print('tests',[(t['mod'],len(t['steps'])) for t in T],'pictures',len(L))
