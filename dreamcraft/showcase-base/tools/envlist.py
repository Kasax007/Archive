"""envlist.py: the environmental controllers of the base (local coordinates, modules) from the live scan, then asks the community server for each (reads only)"""
import pickle, re, sys, json, time
b='/tmp/claude-0/s/227496826151/scratchpad/base/'; BE=pickle.load(open(b+'live.pkl','rb'))['BE']; L=[]
for p,nb in BE.items():
    if 'environmental_data' in str(nb): L.append((tuple(int(v) for v in p),sorted(set(re.findall(r'rftoolsutility:(\w+)_module',str(nb))))))
print(len(L),'controllers'); sys.path.insert(0,b); sys.argv=['x']; import deploy
S=deploy.S=deploy.Live(); P=json.load(open(b+'private.json')); ox,oz=P['ox'],P['oz']; bad=[]
m=deploy.size()
for (x,y,z),mods in L: S.cmd(f'data get block {x+ox} {y} {z+oz}')
time.sleep(4); t=[l for l in (deploy.tail(m) or '').split('\n') if 'block data' in l or 'not loaded' in l or 'not a block entity' in l]; print(len(t),'answers')
for ((x,y,z),mods),q in zip(L,t):
    g=lambda k:(re.search(r'\b'+k+r': (-?[\d.]+)',q) or [0,'-'])[1]
    print((x,y,z),'+'.join(mods).ljust(24)[:40],'active',g('active'),'energy',g('energy')[:3]+'…'+str(len(g('energy')))+' digits','radius',g('radius'),'' if 'block data' in q else 'ASLEEP (not loaded)')
