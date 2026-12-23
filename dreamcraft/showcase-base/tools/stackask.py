"""stackask.py: asks the running test server how high every item of design/stuff.py stacks -> out/stack.json (a barrel far away from everything, in a throw-away world)"""
import sys, time, re, json
sys.argv=['x','--local']; B='/tmp/claude-0/s/227496826151/scratchpad/base/'; sys.path.insert(0,B)
import deploy
P=json.load(open(B+'private.json')); ox,oz=P['ox'],P['oz']; L=deploy.Local(); f='/tmp/claude-0/s/227496826151/scratchpad/srv/logs/latest.log'; I=json.load(open(B+'out/stuff.items.json')); at=f'{ox+60} 250 {oz-10}'
n0=len(open(f,errors='replace').read()); L.cmd(f'setblock {at} minecraft:barrel'); time.sleep(.6)
for k,i in enumerate(I):
    L.cmd(f'say STACK {i}'); L.cmd(f'item replace block {at} container.0 with {i} 99')
    if k%25==24: time.sleep(.5)
L.cmd(f'setblock {at} minecraft:air'); L.cmd('say STACK END')
for _ in range(60):
    s=open(f,errors='replace').read()[n0:]
    if 'STACK END' in s: break
    time.sleep(.5)
S={}; cur=None
for l in s.splitlines():
    m=re.search(r'STACK ([a-z0-9_]+:[a-z0-9_/]+)',l)
    if m: cur=m[1]; continue
    m=re.search(r'(?:stack up to|maximum stack size of|up to) (\d+)',l)
    if m and cur and cur not in S: S[cur]=int(m[1])
json.dump(S,open(B+'out/stack.json','w'),indent=0); print(len(I),'items,',len(S),'answers; not 64:',{k:v for k,v in S.items() if v!=64}); print('no answer:',[i for i in I if i not in S][:20])
for l in s.splitlines():
    if 'STACK' not in l and 'Server thread' in l and 'stack' in l.lower(): print(re.sub(r'-?\d{4,}','N',l)[:200]); break
