"""Closeness of each reference to its speaker's published lines (speaker encoder of stage_vc.py, cosine)."""
import json, os, sys, collections
import numpy as np
W = '/tmp/claude-0/s/559050386847/scratchpad/vr'
VH = '/tmp/claude-0/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/scratchpad/voice'
emb = {}
for f in sys.argv[1:] or ['embed1.results.json']:
    emb.update(json.load(open(os.path.join(W, f)))['embed'])
pub = json.load(open(os.path.join(W, 'pub_analysis.json')))
late = {'c4336cd1', '3dbba998', 'e0e1659f', 'b512fe74', 'ea5ce90f'}
lines = collections.defaultdict(list)   # speaker -> [(key, vec, late?)]
for p, v in emb.items():
    if '/sounds/voice/' in p:
        sp, stem = p.split('/')[-2], os.path.basename(p)[:-4]
        k = sp + '/' + stem
        lines[sp].append((k, np.array(v), pub[k]['commit'][:8] in late))
def ref(s, proc):
    p = os.path.join(W, 'refp', s + '.ogg') if proc else os.path.join(VH, 'work', 'ref', s + '.wav')
    return np.array(emb[p]) if p in emb else None
cent = {s: (lambda m: m / np.linalg.norm(m))(np.mean([v for _, v, _ in L], axis=0)) for s, L in lines.items()}
print('%-14s %4s  %-17s %-17s %-6s %-6s %-12s %-24s %s' % ('speaker', 'n', 'raw ref: mean/min', 'proc: mean/min', 'cent', 'spread', 'early/late', 'best other (proc)', 'rank'))
for s in sorted(lines):
    L = lines[s]
    M = np.array([v for _, v, _ in L])
    # spread: each line against the centroid of the others
    loo = [float(M[i] @ ((M.sum(0) - M[i]) / np.linalg.norm(M.sum(0) - M[i]))) for i in range(len(M))] if len(M) > 1 else [1.0]
    r, rp = ref(s, False), ref(s, True)
    if r is None:
        print('%-14s %4d  (no reference)                        spread %.3f' % (s, len(L), np.mean(loo)))
        continue
    sr, sp_ = M @ r, M @ rp
    early = [float(v @ rp) for _, v, l in L if not l]
    lat = [float(v @ rp) for _, v, l in L if l]
    others = sorted(((float(np.mean([v @ rp for _, v, _ in lines[t]])), t) for t in lines if t != s), reverse=True)
    own = float(np.mean(sp_))
    rank = 1 + sum(1 for m, t in others if m > own)
    print('%-14s %4d  %.3f / %.3f     %.3f / %.3f     %.3f  %.3f  %s  %-24s %d' % (
        s, len(L), sr.mean(), sr.min(), sp_.mean(), sp_.min(), float(cent[s] @ rp), np.mean(loo),
        ('%.3f/%s' % (np.mean(early), ('%.3f' % np.mean(lat)) if lat else '  -  ')) if early else ('  -  /%.3f' % np.mean(lat)),
        '%s %.3f' % (others[0][1], others[0][0]), rank))
