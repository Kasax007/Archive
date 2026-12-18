"""deco_scan.py WORLD_DIR [REGIONS] : Decocraft blocks (and what is below each sink) in overworld region files."""
import io, os, re, struct, sys, zlib, gzip
sys.path.insert(0, '/tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest')
import nbt
world = sys.argv[1]
regs = sys.argv[2].split(',') if len(sys.argv) > 2 else ['r.0.0', 'r.-1.0', 'r.0.-1', 'r.-1.-1']
rdir = os.path.join(world, 'dimensions', 'minecraft', 'overworld', 'region')


def chunks(data):
    for idx in range(1024):
        off = int.from_bytes(data[idx * 4:idx * 4 + 3], 'big'); cnt = data[idx * 4 + 3]
        if not off or not cnt:
            continue
        p = off * 4096
        n = struct.unpack('>I', data[p:p + 4])[0]; ctype = data[p + 4]; raw = data[p + 5:p + 4 + n]
        body = zlib.decompress(raw) if ctype == 2 else gzip.decompress(raw) if ctype == 1 else raw
        f = io.BytesIO(body); f.read(1); nbt._read(f, nbt.STRING)
        yield nbt._read(f, nbt.COMPOUND)


def norm(p):
    """A palette entry: a compound {Name, Properties} or (26.x) a string 'name[k=v,...]'."""
    if isinstance(p, dict):
        name = p.get('Name') or p.get('id') or p.get('')
        props = p.get('Properties') or p.get('properties') or {}
        return {'Name': name, 'Properties': props}
    m = re.match(r'([^\[]+)(?:\[(.*)\])?$', p)
    props = dict(kv.split('=', 1) for kv in m.group(2).split(',')) if m.group(2) else {}
    return {'Name': m.group(1), 'Properties': props}


def blocks(c):
    cx, cz = nbt.plain(c['xPos']), nbt.plain(c['zPos'])
    for s in c.get('sections', []):
        bs = s.get('block_states')
        if not bs:
            continue
        pal = [norm(p) for p in bs['palette']]
        if not any(p['Name'].startswith('decocraft:') for p in pal):
            continue
        sy = nbt.plain(s['Y'])
        data = nbt.plain(bs.get('data', [])) if 'data' in bs else []
        bits = max(4, (len(pal) - 1).bit_length())
        per = 64 // bits
        for i in range(4096):
            if data:
                word = data[i // per] & 0xFFFFFFFFFFFFFFFF
                k = (word >> ((i % per) * bits)) & ((1 << bits) - 1)
            else:
                k = 0
            b = pal[k]
            x, y, z = i & 15, i >> 8, (i >> 4) & 15
            yield (cx * 16 + x, sy * 16 + y, cz * 16 + z), b['Name'], {kk: v for kk, v in b.get('Properties', {}).items()}


found = {}
for r in regs:
    p = os.path.join(rdir, r + '.mca')
    if not os.path.exists(p):
        continue
    for c in chunks(open(p, 'rb').read()):
        for pos, name, props in blocks(c):
            if name.startswith('decocraft:'):
                found[pos] = (name, props)
print(len(found), 'decocraft blocks')
for pos, (name, props) in sorted(found.items())[:60]:
    print(pos, name, props)
for pos, (name, props) in sorted(found.items()):
    if 'sink' in name:
        below = (pos[0], pos[1] - 1, pos[2])
        print('SINK', pos, name, 'below:', found.get(below))
