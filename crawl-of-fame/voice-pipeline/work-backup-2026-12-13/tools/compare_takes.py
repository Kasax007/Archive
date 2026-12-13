"""New takes of published lines against the published takes (speaker encoder of stage_vc.py).
For each line: new vs the published take of the same line; new and published take vs the centroid of the speaker's
other published lines; and which speaker's published lines the new take is closest to.
Usage: compare_takes.py <embed results of the new takes> <out folder of the new takes>"""
import json, os, sys
import numpy as np
W = '/tmp/claude-0/s/559050386847/scratchpad/vr'
PUB = '/home/user/dungeon-crawler-steve/src/main/modules/voice/assets/crawloffame/sounds/voice'
emb = json.load(open(os.path.join(W, 'embed1.results.json')))['embed']
new = json.load(open(sys.argv[1]))['embed']
out = os.path.abspath(sys.argv[2])
lines = {}
for p, v in emb.items():
    if '/sounds/voice/' in p:
        lines.setdefault(p.split('/')[-2], {})[os.path.basename(p)[:-4]] = np.array(v)
def cent(s, skip=None):
    m = np.mean([v for k, v in lines[s].items() if k != skip], axis=0)
    return m / np.linalg.norm(m)
print('%-46s %7s %9s %9s  %s' % ('line', 'new~pub', 'new~cent', 'pub~cent', 'closest speakers (new take)'))
for p, v in sorted(new.items()):
    s, stem = p.split('/')[-2], os.path.basename(p)[:-4]
    v = np.array(v)
    old = lines.get(s, {}).get(stem)
    c = cent(s, stem)
    near = sorted(((float(v @ cent(t)), t) for t in lines), reverse=True)[:3]
    print('%-46s %7s %9.3f %9s  %s' % (s + '/' + stem, '%.3f' % (v @ old) if old is not None else '  -  ', v @ c,
                                         '%.3f' % (old @ c) if old is not None else '  -  ', ' '.join('%s %.3f' % (t, x) for x, t in near)))
