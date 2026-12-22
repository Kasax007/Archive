"""sprint.py [TICKS]: how long does the community server need for one tick while nobody is on?  (only when it is empty; changes nothing)"""
import re, sys, time
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1200; sys.argv = ['x']; sys.path.insert(0, '.')
import deploy
S = deploy.Live(); deploy.S = S; deploy.guard(); m = deploy.size(); S.cmd(f'tick sprint {n}'); t0 = time.time()
while time.time() - t0 < 90:
    time.sleep(3); t = deploy.tail(m) or ''; q = re.search(r'Sprint completed with [^\n]*', t)
    if 'joined the game' in t: S.cmd('tick sprint stop'); print('somebody joined'); break
    if q: print(q[0]); break
S.cmd('forceload query'); time.sleep(3); t = deploy.tail(m) or ''; q = re.search(r'(\d+) force loaded chunks? (?:was|were) found', t); print('forced chunks:', q[1] if q else re.findall(r'[Ff]orce[^\n]{0,60}', t)[-1:])
