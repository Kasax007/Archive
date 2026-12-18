"""inspect.py: fabric.mod.json of every candidate jar vs. the V1.6.12 mods (ids, deps, breaks, environment)."""
import json, os, sys, zipfile, io, re
SP = '/tmp/claude-0/s/227496826151/scratchpad'
def fmj(z):
    try: return json.loads(z.read('fabric.mod.json').decode('utf-8', 'replace'), strict=False)
    except KeyError: return None
    except Exception as e: return {'_err': str(e)}
def walk(data, out, top=True):
    z = zipfile.ZipFile(io.BytesIO(data))
    m = fmj(z)
    if m and '_err' not in m:
        out.append((m.get('id'), m.get('version'), m, top))
        for prov in m.get('provides', []) or []:
            out.append((prov, m.get('version'), {'id': prov, '_provided_by': m.get('id')}, False))
        for j in m.get('jars', []) or []:
            p = j.get('file') if isinstance(j, dict) else j
            try: walk(z.read(p), out, False)
            except Exception: pass
    return z, m
have = {}
srv = zipfile.ZipFile(f'{SP}/weekly-2026-12-18-v1612/Dreamcraft 26.3 V1.6.12 Server Pack.zip')
sources = [(n, open(os.path.join(f'{SP}/p1/jars1612u', n), 'rb').read()) for n in os.listdir(f'{SP}/p1/jars1612u') if n.endswith('.jar')]
sources += [(n, srv.read(n)) for n in srv.namelist() if '/mods/' in n and n.endswith('.jar')]
for n, data in sources:
    out = []
    try: walk(data, out)
    except Exception: continue
    for mid, ver, m, top in out:
        if mid: have.setdefault(mid, (ver, os.path.basename(n)))
meta = json.load(open(f'{SP}/maj/jars/meta.json'))
cand = {}
rows = []
for pid, e in meta.items():
    data = open(f"{SP}/maj/jars/{e['jar']}", 'rb').read()
    out = []
    z, m = walk(data, out)
    cand[pid] = out
for pid, e in meta.items():
    out = cand[pid]
    if not out:
        z = zipfile.ZipFile(f"{SP}/maj/jars/{e['jar']}")
        names = z.namelist()
        kind = 'datapack-only' if any(n.startswith('data/') for n in names) else ('resourcepack/shader' if any(n.startswith('shaders/') or n.startswith('assets/') for n in names) else '?')
        print(f"\n### {e['name']} ({pid}) {e['file']} -> no fabric.mod.json ({kind}; quilt? {'quilt.mod.json' in names})")
        continue
    mid, ver, m, _ = out[0]
    candids = {o[0] for v in cand.values() for o in v}
    deps = {k: v for k, v in (m.get('depends') or {}).items() if k not in ('minecraft', 'fabricloader', 'java', 'fabric', 'fabric-api') and not k.startswith('fabric-')}
    miss = [f'{k} {v}' for k, v in deps.items() if k not in have and k not in candids]
    satisfied = [f"{k}({'pack' if k in have else 'new'})" for k in deps if k in have or k in candids]
    brk = {**(m.get('breaks') or {}), **(m.get('conflicts') or {})}
    brk_hit = [k for k in brk if k in have]
    already = mid in have
    nested = [o[0] for o in out[1:] if o[3] is False and '_provided_by' not in o[2]]
    nested_new = [n for n in nested if n not in have]
    mix = m.get('mixins') or []
    print(f"\n### {e['name']} ({pid}) {e['file']} [{e['type']}]\n  id={mid} ver={ver} env={m.get('environment','*')} {'ALREADY IN PACK as '+str(have[mid]) if already else ''}")
    print(f"  deps: {', '.join(satisfied) or '-'}{'  MISSING: '+', '.join(miss) if miss else ''}")
    if brk: print(f"  breaks/conflicts: {brk} {'HIT: '+str(brk_hit) if brk_hit else ''}")
    if nested: print(f"  nested: {nested} (new: {nested_new})")
    print(f"  mixins: {len(mix)}  recommends: {list((m.get('recommends') or {}).keys())[:6]}")
json.dump({k: v[0] for k, v in have.items()}, open(f'{SP}/maj/have_ids.json', 'w'), indent=0)
