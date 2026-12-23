"""flq.py: how many chunks of the overworld are kept loaded by /forceload on the community server (reads only; prints numbers, no coordinates)"""
import re, sys, time
sys.argv = ['x']; import deploy
S = deploy.Live(); deploy.S = S
m = deploy.size(); S.cmd('execute in minecraft:overworld run forceload query'); time.sleep(4); t = deploy.tail(m) or ''
q = [l for l in t.split('\n') if 'force loaded' in l or 'forceload' in l.lower()]
for l in q[-2:]: print(re.sub(r'\[-?\d+, ?-?\d+\]', '#', re.sub(r'^\[[^\]]*\] \[[^\]]*\]:? ?', '', l))[:300], '| listed', len(re.findall(r'\[-?\d+, ?-?\d+\]', l)))
