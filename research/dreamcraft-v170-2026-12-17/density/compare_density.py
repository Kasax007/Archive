"""compare_density.py A.json B.json : compare two structure counts of count_structures.py (same area, same seed).

Groups every structure id into underground, water or land by its name, and prints per group the number of starts,
the starts per 1000 chunks, the median distance (blocks) from a land structure to the nearest other land structure,
and the namespaces / ids that changed most.
"""
import json, math, re, sys, statistics, collections

UNDER = re.compile(r'mineshaft|buried|ancient_city|trial_chamber|stronghold|underground|cave|crypt|catacomb|dungeon|'
                   r'mining_outpost|sculk|deep|fossil|tomb|bunker|vault|lab\b|cellar|mine\b|_mine|burrow|geode|'
                   r'monster_room|spider_nest|lair')
WATER = re.compile(r'ocean|shipwreck|underwater|sunken|reef|coral|sea_|_sea|lake|iceberg|oceanic|aquatic|beach_?wreck|'
                   r'raft$|/raft|:raft')


def kind(sid):
    if WATER.search(sid): return 'water'
    if UNDER.search(sid): return 'underground'
    return 'land'


def load(f):
    d = json.load(open(f))
    return d, {k: [tuple(p) for p in v] for k, v in d['starts'].items()}


def nn_median(points):
    if len(points) < 2: return None
    best = []
    for i, (x, z) in enumerate(points):
        m = min(math.hypot(x - a, z - b) for j, (a, b) in enumerate(points) if j != i)
        best.append(m * 16)
    return statistics.median(best)


def summary(tag, d, starts):
    per = collections.Counter()
    pts = collections.defaultdict(list)
    for sid, ps in starts.items():
        per[kind(sid)] += len(ps)
        pts[kind(sid)].extend(ps)
    n = d['chunks']
    out = {g: (per[g], round(per[g] * 1000 / n, 1)) for g in ('land', 'underground', 'water')}
    out['total'] = (sum(per.values()), round(sum(per.values()) * 1000 / n, 1))
    out['land_nn_median_blocks'] = nn_median(pts['land'])
    all_pts = [p for v in pts.values() for p in v]
    out['all_nn_median_blocks'] = nn_median(all_pts)
    print(f'{tag}: {n} chunks;', json.dumps(out))
    return per


def main():
    (da, a), (db, b) = load(sys.argv[1]), load(sys.argv[2])
    summary('A ' + sys.argv[1], da, a)
    summary('B ' + sys.argv[2], db, b)
    ns_a = collections.Counter(); ns_b = collections.Counter()
    for sid, ps in a.items(): ns_a[(sid.split(':')[0], kind(sid))] += len(ps)
    for sid, ps in b.items(): ns_b[(sid.split(':')[0], kind(sid))] += len(ps)
    print('\nnamespace (kind): A -> B')
    for k in sorted(set(ns_a) | set(ns_b), key=lambda k: -(ns_b[k] - ns_a[k])):
        if ns_a[k] != ns_b[k]:
            print(f'  {k[0]:28} {k[1]:11} {ns_a[k]:4} -> {ns_b[k]:4}')
    print('\nnew ids in B (land), by count:')
    for sid, ps in sorted(b.items(), key=lambda kv: -len(kv[1])):
        if sid not in a and kind(sid) == 'land':
            print(f'  {len(ps):4}  {sid}')


if __name__ == '__main__':
    main()
