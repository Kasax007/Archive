"""Per line: the similarity stored at recording time (voiced take vs the reference then) against the similarity of the
published file to the restored reference now. Same reference -> values close and correlated."""
import json, os, collections, sys
import numpy as np
W = '/tmp/claude-0/s/559050386847/scratchpad/vr'
VH = '/tmp/claude-0/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/scratchpad/voice'
emb = json.load(open(os.path.join(W, 'embed1.results.json')))['embed']
pub = json.load(open(os.path.join(W, 'pub_analysis.json')))
backup = json.load(open('/home/user/Archive/crawl-of-fame/voice-pipeline/work-backup-2026-11-23/state.json'))
sys.path.insert(0, '/home/user/dungeon-crawler-steve/tools/content/voice/lead')
import synth
lines = synth.load_script('/home/user/dungeon-crawler-steve')
cast = synth.load_cast('/home/user/dungeon-crawler-steve')
stem2key = {(l['speaker'], l['id'].replace('.', '_')): synth.key(l) for l in lines}
dig = {synth.key(l): synth.digest(l, cast) for l in lines}
per = collections.defaultdict(list)
for p, v in emb.items():
    if '/sounds/voice/' not in p:
        continue
    sp, stem = p.split('/')[-2], os.path.basename(p)[:-4]
    k = stem2key[(sp, stem)]
    b = backup.get(k)
    if not b or b.get('status') != 'done' or b.get('digest') != dig[k] or 'sim' not in b:
        continue
    rp = os.path.join(VH, 'work', 'ref', sp + '.wav')
    now = float(np.array(v) @ np.array(emb[rp]))
    per[sp].append((b['sim'], now))
print('%-14s %4s %8s %8s %8s %6s' % ('speaker', 'n', 'stored', 'now', 'diff', 'corr'))
for s in sorted(per):
    a = np.array(per[s])
    c = np.corrcoef(a[:, 0], a[:, 1])[0, 1] if len(a) > 2 else float('nan')
    print('%-14s %4d %8.3f %8.3f %+8.3f %6.2f' % (s, len(a), a[:, 0].mean(), a[:, 1].mean(), (a[:, 1] - a[:, 0]).mean(), c))
