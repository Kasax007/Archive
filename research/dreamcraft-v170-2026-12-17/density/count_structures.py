"""count_structures.py WORLD_DIR [DIM] [RADIUS_CHUNKS] : count the structure starts in the region files of one dimension.

Reads world/dimensions/<ns>/<path>/region/r.*.mca (MC 26.x layout), decompresses every chunk and parses only the NBT
compound "starts" (inside "structures"). A structure is counted in the chunk where it starts, and only when that chunk
lies in the square [-R, R-1] x [-R, R-1] of chunks around 0/0 (the area Chunky generated). Prints JSON:
{"chunks": n_full_chunks, "starts": {id: [[cx, cz], ...]}}.
"""
import json, os, struct, sys, zlib, gzip


def payload(t, b, i):
    if t == 1: return b[i], i + 1
    if t == 2: return struct.unpack_from('>h', b, i)[0], i + 2
    if t == 3: return struct.unpack_from('>i', b, i)[0], i + 4
    if t == 4: return struct.unpack_from('>q', b, i)[0], i + 8
    if t == 5: return None, i + 4
    if t == 6: return None, i + 8
    if t == 7: return None, i + 4 + struct.unpack_from('>i', b, i)[0]
    if t == 8:
        n = struct.unpack_from('>H', b, i)[0]
        return b[i + 2:i + 2 + n].decode('utf-8', 'replace'), i + 2 + n
    if t == 9:
        et = b[i]; n = struct.unpack_from('>i', b, i + 1)[0]; i += 5; out = []
        for _ in range(n):
            v, i = payload(et, b, i); out.append(v)
        return out, i
    if t == 10:
        d = {}
        while True:
            tt = b[i]; i += 1
            if tt == 0: return d, i
            n = struct.unpack_from('>H', b, i)[0]; name = b[i + 2:i + 2 + n].decode('utf-8', 'replace'); i += 2 + n
            v, i = payload(tt, b, i); d[name] = v
    if t == 11: return None, i + 4 + 4 * struct.unpack_from('>i', b, i)[0]
    if t == 12: return None, i + 4 + 8 * struct.unpack_from('>i', b, i)[0]
    raise ValueError(f'tag {t}')


STARTS = b'\x0a\x00\x06starts'
STATUS = b'\x08\x00\x06Status'


def chunk_info(data):
    """(status, {structure id: start}) of one chunk's NBT."""
    status = None
    j = data.find(STATUS)
    if j >= 0:
        status, _ = payload(8, data, j + len(STATUS))
    starts = {}
    j = data.find(STARTS)
    if j >= 0:
        d, _ = payload(10, data, j + len(STARTS))
        starts = {k: v for k, v in d.items() if isinstance(v, dict) and v.get('id', k) != 'INVALID'}
    return status, starts


def main():
    world = sys.argv[1]
    dim = sys.argv[2] if len(sys.argv) > 2 else 'minecraft:overworld'
    R = int(sys.argv[3]) if len(sys.argv) > 3 else 64
    ns, path = dim.split(':')
    rdir = os.path.join(world, 'dimensions', ns, path, 'region')
    full = 0
    starts = {}
    other_status = {}
    for fn in sorted(os.listdir(rdir)):
        if not fn.endswith('.mca'): continue
        rx, rz = map(int, fn.split('.')[1:3])
        with open(os.path.join(rdir, fn), 'rb') as f:
            buf = f.read()
        if len(buf) < 8192: continue
        for idx in range(1024):
            off = int.from_bytes(buf[idx * 4:idx * 4 + 3], 'big')
            if off == 0: continue
            cx = rx * 32 + idx % 32; cz = rz * 32 + idx // 32
            if not (-R <= cx < R and -R <= cz < R): continue
            p = off * 4096
            length = int.from_bytes(buf[p:p + 4], 'big'); ctype = buf[p + 4]
            raw = buf[p + 5:p + 4 + length]
            if ctype & 128:
                with open(os.path.join(rdir, f'c.{cx}.{cz}.mcc'), 'rb') as g:
                    raw = g.read()
                ctype &= 127
            if ctype == 2: data = zlib.decompress(raw)
            elif ctype == 1: data = gzip.decompress(raw)
            elif ctype == 3: data = raw
            else: raise SystemExit(f'compression {ctype} not supported')
            status, st = chunk_info(data)
            if status and status.endswith('full'):
                full += 1
            else:
                other_status[status] = other_status.get(status, 0) + 1
            for k in st:
                starts.setdefault(k, []).append([cx, cz])
    print(json.dumps({'dimension': dim, 'radius_chunks': R, 'chunks': full, 'other_status': other_status, 'starts': starts}))


if __name__ == '__main__':
    main()
