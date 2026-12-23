"""force.py DESIGN.npz : which chunks have to stay loaded when nobody is there?
The game's rules: a force-loaded chunk ticks completely (crops grow only here), its 8 neighbours tick their block entities (machines, hoppers, connectors), the ring
after that is loaded without ticking (enough for the storage cables).  Wanted: all farms, the whole storage network, the fusion reactor and the wards against monsters
work all the time, the halls and exhibits only with visitors.  choose(v,s) gives the list of chunks (of the claim, 34x31); bridges(v,s,lines) also picks the best place for the bridges between the storage networks."""
import collections, re, sys
import numpy as np
X0, Y0, Z0, NX, NZ = -272, 32, -248, 34, 31
# microseconds per tick and block, measured with spark on the test server
COST = [(r'(techreborn|raft):\w+_cable$', 2.6), (r'energizedpower:\w+_cable$', 1.2), (r'techreborn:(gas_turbine|semi_fluid_generator|diesel_generator|thermal_generator|plasma_generator)$', 104), (r'techreborn:\w*(_su)$', 4.4), (r'\w+:\w*solar_panel\w*$', 1.4),
        (r'techreborn:greenhouse_controller$', 8.6), (r'toms_storage:\w*connector\w*$', 11), (r'toms_storage:\w*terminal$', 1), (r'minecraft:hopper$|toms_storage:basic_inventory_hopper$', 9), (r'easy_mob_farm:', 1.1),
        (r'energizedpower:(fluid_tank\w*|item_silo\w*|creative\w*)$', .5), (r'energizedpower:(stone_liquefier|filtration_plant|fluid_\w+|stone_solidifier|drain|xp_drain)$', 50), (r'energizedpower:\w+_pipe$', 8), (r'energizedpower:\w*belt\w*$', .4), (r'energizedpower:', 4.4),
        (r'rftools\w*:(?!.*(dimensional_|_ore|shard))', 6.6), (r'techreborn:(?!.*(_storage_block|_ore|_planks|_log|_wood|_leaves|_casing|glass|_stairs|_slab|_wall|rubber|_door|_fence|fusion_coil|lsu_storage|_block$|computer_cube|reinforced|lamp|tank_unit|storage_unit))', 6.6),
        (r'raft:\w*(battery|turbine|compressor|purifier|generator)', 3), (r'ironfurnaces:', 3), (r'(farmersdelight:(stove|skillet|cooking_pot)|minecraft:(furnace|smoker|blast_furnace|brewing_stand|beehive|bee_nest|spawner))$', 1), (r'minecraft:\w*campfire$', .2), (r'storagedrawers:controller', 1)]
NODE = re.compile(r'^toms_storage:(inventory_cable(_framed|_connector\w*)?|inventory_connector|inventory_interface|storage_terminal|crafting_terminal)$')
CROP = re.compile(r'(^|:|_)(wheat|carrots|potatoes|beetroots|farmland|crop|crops|sugar_cane|nether_wart|cactus|bamboo|melon_stem|pumpkin_stem|kelp|cocoa|sweet_berry_bush|soul_farmland|rice|rich_soil_farmland|torchflower_crop|pitcher_crop|cabbages|onions|tomatoes|stem)$|_crop$|^croptopia:|_vine$|vines_plant$')
POW = re.compile(r'^(techreborn|energizedpower|raft):(\w+_cable|\w+_su|\w*solar_panel\w*)$')
D6 = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]              # as (y, z, x)
FC = dict(up=(1, 0, 0), down=(-1, 0, 0), north=(0, -1, 0), south=(0, 1, 0), west=(0, 0, -1), east=(0, 0, 1))
CABLE_US = .025                                                                         # a cable connector copies all cables of its network every second: this much per cable
HEAD = (139 - Y0, -30 - Z0, 60 - X0)                                                    # the first cable below the storage core
add = lambda p, d: (p[0] + d[0], p[1] + d[1], p[2] + d[2]); ch = lambda p: (p[2] // 16, p[1] // 16)
def wards(BE):
    """the controllers with nothing but the peaceful module: they keep the whole claim free of monsters, wherever the visitors are"""
    return [(y - Y0, z - Z0, x - X0) for (x, y, z), nb in (BE or {}).items() if set(re.findall(r'rftoolsutility:(\w+)_module', nb)) == {'peaceful'}]
class World:
    def __init__(w, v, s, BE=None):
        w.v, w.s, w.n = v, s, [q.split('[')[0] if q else '' for q in s]; c = np.zeros(len(s)); w.wards = wards(BE)
        for i, q in enumerate(w.n):
            if re.search(r'_storage_block|_ore$|_casing|_stairs|_slab|_wall$|_fence', q): continue
            for r, k in COST:
                if re.match(r, q): c[i] = k; break
        w.cost = c; P = np.argwhere(c[v] > 0); w.B = np.zeros((NX, NZ)); np.add.at(w.B, (P[:, 2] // 16, P[:, 1] // 16), c[v[P[:, 0], P[:, 1], P[:, 2]]])
    def ids(w, rx): r = re.compile(rx) if isinstance(rx, str) else rx; return np.array([bool(r.match(q)) for q in w.n])
    def cells(w, rx): return [tuple(int(a) for a in q) for q in np.argwhere(w.ids(rx)[w.v])]
    def at(w, p): return w.n[w.v[p]] if 0 <= p[0] < w.v.shape[0] and 0 <= p[1] < w.v.shape[1] and 0 <= p[2] < w.v.shape[2] else ''
    def face(w, p): m = re.search(r'facing=(\w+)', w.s[w.v[p]]); return FC[m[1]] if m else None
    def networks(w):
        """the storage networks; a connector looks at its block and does not go on there"""
        P = {p: w.at(p) for p in w.cells(NODE)}; seen = {}; N = []
        for p in P:
            if p in seen: continue
            st = [p]; seen[p] = len(N); C = []
            while st:
                q = st.pop(); C.append(q)
                for d in D6:
                    r = add(q, d)
                    if r not in P or r in seen: continue
                    if 'cable_connector' in P[q] and w.face(q) == d or 'cable_connector' in P[r] and w.face(r) == tuple(-a for a in d): continue
                    if 'terminal' in P[q] or P[q].endswith('inventory_connector') and P[r].endswith('inventory_connector'): continue
                    seen[r] = len(N); st.append(r)
            N.append(C)
        return N, seen, P
    def tree(w):
        """everything that hangs on the storage core: cells of its networks, drawer controllers, connectors that have to work"""
        N, of, P = w.networks(); go = [of[HEAD]]; done = set(go); C = []; W = set(); K = set()
        while go:
            for p in N[go.pop()]:
                C.append(p)
                if P[p].endswith(':inventory_connector'): W.add(p)
                if 'cable_connector' in P[p]:
                    q = add(p, w.face(p)); a = w.at(q)
                    if a.endswith(':inventory_connector'):
                        W |= {p, q}
                        if of[q] not in done: done.add(of[q]); go.append(of[q])
                    elif a == 'storagedrawers:controller': K.add(q)
        D = set(K); st = list(K)                            # the drawers behind the controllers
        while st:
            q = st.pop()
            for d in D6:
                r = add(q, d)
                if r not in D and w.at(r).startswith('storagedrawers:'): D.add(r); st.append(r)
        return C, W, K, D, len(done)
def reactor(w):
    """the fusion reactor fills the shared energy store that all fields, portals and wards live on: it runs day and night, and with it its fuel line"""
    T = set(); L = set(); N, of, P = w.networks()
    for p in w.cells(r'^techreborn:fusion_control_computer$'):
        T.add(ch(p)); n = 0
        for d in D6:
            q = add(p, d)
            if not re.match(r'toms_storage:\w*hopper', w.at(q)): continue
            T.add(ch(q)); r = add(q, tuple(-a for a in w.face(q))); n += 1
            if r not in of: print('reactor: no line behind the hopper', (q[2] + X0, q[0] + Y0, q[1] + Z0)); continue
            for c in N[of[r]]:
                L.add(ch(c))
                if P[c].endswith(':inventory_connector'): T.add(ch(c))
                if 'cable_connector' in P[c]: L.add(ch(add(c, w.face(c))))
        if n < 2: print('reactor: only', n, 'fuel hoppers')
    return T, L
R = lambda c, r: [(a, b) for a in range(c[0] - r, c[0] + r + 1) for b in range(c[1] - r, c[1] + r + 1)]
IN = lambda c: 0 <= c[0] < NX and 0 <= c[1] < NZ
def needs(w):
    C, W, K, D, n = w.tree(); T = {ch(p) for p in W | K}; L = {ch(p) for p in C} | {ch(p) for p in D} | {ch(p) for p in w.cells(r'^toms_storage:(trim|filing_cabinet)$')}
    t, l = reactor(w); T |= t | {ch(p) for p in w.wards}; L |= l
    M = w.cells(r'^easy_mob_farm:'); T |= {ch(p) for p in M}; hop = w.cells(r'^minecraft:hopper$'); T |= {ch(p) for p in hop if w.at(add(p, (1, 0, 0))).startswith('easy_mob_farm:')}
    T |= {ch(p) for p in w.cells(r'^minecraft:beacon$') if any(w.at((p[0] + a, p[1] + b, p[2] + c)).endswith('_terminal') for a in range(-8, 1) for b in range(-8, 9) for c in range(-8, 9))}
    T |= {ch(p) for p in w.cells(r'^toms_storage:(storage|crafting)_terminal$') if any(w.at((p[0] + a, p[1] + b, p[2] + c)) == 'minecraft:beacon' for a in range(0, 9) for b in range(-8, 9) for c in range(-8, 9))}
    pw = w.ids(POW); E = set(); crop = np.array([bool(CROP.search(q)) for q in w.n]); seen = set(); st = []
    for p in w.cells(r'^techreborn:(greenhouse_controller|fishing_station)$'):
        T.add(ch(p)); y, z, x = p
        for d in D6:
            q = add(p, d)
            if pw[w.v[q]] and q not in seen: seen.add(q); st.append(q)
        if 'greenhouse' in w.at(p):
            a = w.v[max(0, y - 3):y + 6, max(0, z - 10):z + 11, max(0, x - 10):x + 11]; E |= {((x - 10 + int(q[2])) // 16, (z - 10 + int(q[1])) // 16) for q in np.argwhere(crop[a])}
    while st:                                               # the power lines of the greenhouses and fishing stations
        p = st.pop(); T.add(ch(p))
        if 'cable' in w.at(p):
            for d in D6:
                q = add(p, d)
                if q not in seen and pw[w.v[q]]: seen.add(q); st.append(q)
    return L | T, T, E, n
def solve(w, lines=()):
    """lines: for every bridge its possible places as (extra cables of the upper network, chunks that have to tick)"""
    B = w.B; L, T, E, n = needs(w); F = set(E); A = [(x, z) for x in range(NX) for z in range(NZ)]
    on1 = lambda F: {q for f in F for q in R(f, 1)}; on2 = lambda F: {q for f in F for q in R(f, 2)}
    def best(on): return [min((k for k, c in l if c <= on), default=None) for l in lines]
    def price(F):
        on = on1(F); b = best(on)
        if None in b or not T <= on or not L <= on2(F): return 1e9
        return sum(B[c] for c in on if IN(c)) + 1.8 * len(on) + 14. * len(F) + sum(b) * 21 * CABLE_US
    while True:                                             # greedy: the chunk that covers the most for the least extra cost
        on = on1(F); t = T - on; l = L - on2(F); m = [q for q, b in zip(lines, best(on)) if b is None]
        if not t and not l and not m: break
        top = None
        for c in A:
            if c in F: continue
            r = set(R(c, 1)); n1 = len(t & r); n2 = len(l & set(R(c, 2))); n3 = sum(any(q <= on | r for _, q in a) for a in m)
            if n1 + n2 + n3 == 0: continue
            k = (2.5 * n1 + n2 + 3 * n3) / (16 + sum(B[q] for q in r if IN(q) and q not in on))
            if top is None or k > top[0]: top = (k, c)
        F.add(top[1])
    def polish(F):                                          # drop, move, or replace two by one, as long as it gets cheaper
        p = price(F); better = True
        while better:
            better = False; H_ = sorted(F - E)
            for f in H_:
                G = F - {f}
                for H in [G] + [G | {c} for c in R(f, 2) if IN(c) and c not in F]:
                    q = price(H)
                    if q < p - .01: F, p, better = H, q, True; break
                if better: break
            if better: continue
            for i, f in enumerate(H_):
                for g in H_[i + 1:]:
                    if max(abs(f[0] - g[0]), abs(f[1] - g[1])) > 4: continue
                    G = F - {f, g}
                    for c in {q for q in R(f, 2) if IN(q)} & {q for q in R(g, 2) if IN(q)}:
                        q = price(G | {c})
                        if q < p - .01: F, p, better = G | {c}, q, True; break
                    if better: break
                if better: break
        return F, p
    def fill(F, rnd):                                       # greedy with a little chance
        F = set(F)
        while True:
            on = on1(F); t = T - on; l = L - on2(F); m = [q for q, b in zip(lines, best(on)) if b is None]
            if not t and not l and not m: return F
            C = {c for q in t for c in R(q, 1)} | {c for q in l for c in R(q, 2)} | {c for a in m for _, q in a for r in q for c in R(r, 1)}; top = None
            for c in C:
                if c in F or not IN(c): continue
                r = set(R(c, 1)); n1 = len(t & r); n2 = len(l & set(R(c, 2))); n3 = sum(any(q <= on | r for _, q in a) for a in m)
                if n1 + n2 + n3 == 0: continue
                k = (2.5 * n1 + n2 + 3 * n3) / (30 + sum(B[q] for q in r if IN(q) and q not in on)) * (.6 + .8 * rnd.random())
                if top is None or k > top[0]: top = (k, c)
            F.add(top[1])
    import random, time; rnd = random.Random(7); F, p = polish(F); t0 = time.time(); tries = 0; miss = 0
    while tries < 60 and time.time() - t0 < 45 and miss < 25:   # shake one corner of the map and solve it again
        tries += 1; miss += 1; f = rnd.choice(sorted(F - E)); r = rnd.choice((3, 4, 5)); G = {q for q in F if q in E or max(abs(q[0] - f[0]), abs(q[1] - f[1])) > r}; H, q = polish(fill(G, rnd))
        if q < p - .01: F, p = H, q; miss = 0
    return F, L, T, E, n, best(on1(F)), p
def choose(v, s, BE=None): return sorted(solve(World(v, s, BE))[0])
def show(w, F, L, T, E):
    on = {q for f in F for q in R(f, 1) if IN(q)}; B = w.B
    print(len(F), 'forced,', len(on), 'ticking, block entities', round(sum(B[c] for c in on) / 1000, 2), 'ms of', round(B.sum() / 1000, 2)); print('must grow', len(E), 'must tick', len(T), 'must be loaded', len(L))
    m = np.zeros((NX, NZ), bool); m[tuple(zip(*on))] = True; P = np.argwhere(w.cost[w.v] > 0); P = P[m[P[:, 2] // 16, P[:, 1] // 16]]; c = collections.Counter(); k = collections.Counter()
    for i in w.v[P[:, 0], P[:, 1], P[:, 2]]: c[w.n[i]] += w.cost[i]; k[w.n[i]] += 1
    print('what ticks all the time (us):', ', '.join(f'{q.split(":")[1]} {k[q]}x {a:.0f}' for q, a in c.most_common(22)))
    for b in range(NZ): print('%2d ' % b + ''.join('F' if (a, b) in F else 't' if (a, b) in T else '+' if (a, b) in on else 'l' if (a, b) in L else '.' for a in range(NX)), '|', ' '.join(f'{B[a, b]:3.0f}{"*" if (a, b) in on else " "}' if B[a, b] >= 20 else '  . ' for a in range(3, NX)))
if __name__ == '__main__':
    import pickle; z = np.load(sys.argv[1], allow_pickle=True); w = World(z['v'], [str(q) for q in z['s']], pickle.load(open(sys.argv[1].replace('.npz', '.pkl'), 'rb'))['BE']); print('wards', len(w.wards)); F, L, T, E, n, b, p = solve(w); print('networks on the core', n, 'price', round(p)); show(w, F, L, T, E)
