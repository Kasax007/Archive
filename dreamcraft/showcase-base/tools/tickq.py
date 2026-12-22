"""tickq.py: asks the community server for its tick time (command 'tick query', reads only)"""
import re, sys, time
sys.argv = ['x']; sys.path.insert(0, '.')
import deploy
S = deploy.Live(); deploy.S = S
for _ in range(3):
    m = deploy.size(); S.cmd('tick query'); time.sleep(3); t = deploy.tail(m) or ''
    print(re.findall(r'Average time per tick: [\d.]+ms|P50: [^\n]*', t))
    time.sleep(6)
