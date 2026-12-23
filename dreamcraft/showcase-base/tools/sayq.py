"""sayq.py COMMAND… : sends console commands to the running test server and prints the answers (world coordinates turned into design coordinates)"""
import sys, time, re, json
sys.argv,A=['x','--local'],sys.argv[1:]; sys.path.insert(0,'/tmp/claude-0/s/227496826151/scratchpad/base')
import deploy
P=json.load(open('/tmp/claude-0/s/227496826151/scratchpad/base/private.json')); ox,oz=P['ox'],P['oz']; L=deploy.Local(); f='/tmp/claude-0/s/227496826151/scratchpad/srv/logs/latest.log'
def loc(m):
    a,b,c=(float(v) for v in m.groups()); return f'[{a-ox:.1f}, {b:.1f}, {c-oz:.1f}]'
for c in A:
    n=len(open(f,errors='replace').read()); L.cmd(c); time.sleep(1.2); s=open(f,errors='replace').read()[n:]
    for l in s.splitlines():
        if 'Server thread' in l: print(re.sub(r'\[(-?[\d.]+)d, (-?[\d.]+)d, (-?[\d.]+)d\]',loc,l.split(']: ',1)[-1])[:400])
