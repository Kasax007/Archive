"""pt1.gen.py: why do the portraits in the pet hall stay blank?  Looks at them from several places as a player and as a spectator and writes down what the client knows about them (out/pt1.plan.json, PRIVATE)"""
import json
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(b+'private.json')); OX,OZ=P['ox'],P['oz']
pos=[[-201+OX,197,z+OZ] for z in range(158,173,2)]; S=[{'hud':False},{'rd':6,'t':5}]; n=0
def see(x,y,z,yaw,pitch,wait):
    global n
    n+=1; S.extend([{'tp':[round(x+OX,2),y,round(z+OZ,2),yaw,pitch],'t':12},{'w':wait},{'drawn':1},{'w':8},{'clientbe':pos},{'shot':f'p{n}'}])
for mode in('creative','spectator'):
    S.append({'c':f'gamemode {mode} @p','t':8})
    see(-197.5,195.05,161.5,120,-6,30); see(-197.5,195.05,161.5,120,-6,200); see(-197.5,195.05,168.5,70,-6,60); see(-196.5,195.05,165.5,90,-8,60); see(-193.5,195.05,165.5,90,-4,60)
S+=[{'hud':True}]
json.dump(dict(setup=['time set 5000','weather clear','gamerule advance_time false','gamerule advance_weather false','gamemode creative @p'],tests=[dict(mod='pets',steps=S)]),open(b+'out/pt1.plan.json','w'))
open(b+'out/pt1.srv.txt','w').write('\n'.join(['op Dreamer','gamerule advance_time false','weather clear','@until 1500 Dreamer left the game','save-all flush','@wait 5'])+'\n'); print(n,'views')
