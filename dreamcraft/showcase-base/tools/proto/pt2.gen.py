"""pt2.gen.py: the pet hall once more, this time reached the same way as in st1 (from the far side of the map, as a spectator): what does the client know about the portraits right after arriving, and how long does it take until they are drawn (out/pt2.plan.json, PRIVATE)"""
import json
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; P=json.load(open(b+'private.json')); OX,OZ=P['ox'],P['oz']
pos=[[-201+OX,197,z+OZ] for z in range(158,173,2)]; A=json.load(open(b+'out/st1.plan.json')); V={}; last=None
for t in A['tests']:
    for s in t['steps']:
        if 'tp' in s: last=s
        if str(s.get('shot','')).startswith('view_'): V[s['shot'][5:]]=last
S=[{'hud':False},{'c':'gamemode spectator @p','t':5},{'rd':6,'t':5}]
def go(nm): S.extend([V[nm],{'w':25}])
def see(k): S.extend([{'clientbe':pos},{'drawn':1},{'w':8},{'shot':k}])
for r in('a','b'):
    for nm in('bar','hut','surf'): go(nm); S.append({'drawn':1})
    go('pets_1'); see(r+'1_first'); S.append({'w':60}); see(r+'1_60'); S.append({'w':300}); see(r+'1_360')
    go('pets_2'); see(r+'2_first'); S.append({'w':60}); see(r+'2_60')
S+=[{'hud':True}]
json.dump(dict(setup=A['setup'],tests=[dict(mod='pets',steps=S)]),open(b+'out/pt2.plan.json','w'))
open(b+'out/pt2.srv.txt','w').write('\n'.join(['op Dreamer','gamerule advance_time false','weather clear','@until 1500 Dreamer left the game','save-all flush','@wait 5'])+'\n'); print(len(S),'steps',list(V)[:4])
