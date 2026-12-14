import json, sys, glob, os, time
since = sys.argv[1]  # e.g. 2026-12-13T16:15
roots = sys.argv[2:]
def burn(path):
    tot = dict(inp=0, cc=0, cr=0, out=0, n=0)
    seen = set()
    for line in open(path, encoding='utf-8', errors='replace'):
        try: d = json.loads(line)
        except Exception: continue
        if d.get('type') != 'assistant': continue
        ts = d.get('timestamp', '')
        if ts < since: continue
        m = d.get('message', {})
        mid = m.get('id')
        if mid in seen: continue
        seen.add(mid)
        u = m.get('usage') or {}
        tot['inp'] += u.get('input_tokens', 0) or 0
        tot['cc'] += u.get('cache_creation_input_tokens', 0) or 0
        tot['cr'] += u.get('cache_read_input_tokens', 0) or 0
        tot['out'] += u.get('output_tokens', 0) or 0
        tot['n'] += 1
    tot['w'] = tot['inp'] + 1.25*tot['cc'] + 0.1*tot['cr'] + 5*tot['out']
    return tot
rows = []
for r in roots:
    files = [r] if r.endswith('.jsonl') else glob.glob(os.path.join(r, 'agent-*.jsonl'))
    for f in files:
        if os.path.getmtime(f) < time.time() - 3*3600: continue
        t = burn(f)
        if t['n']: rows.append((t['w'], os.path.basename(os.path.dirname(f)) + '/' + os.path.basename(f)[:20], t))
tw = sum(r[0] for r in rows) or 1
for w, name, t in sorted(rows, reverse=True):
    print(f"{w/1e6:6.2f}M {100*w/tw:5.1f}%  turns={t['n']:4d} cr={t['cr']/1e6:6.1f}M cc={t['cc']/1e3:7.0f}k out={t['out']/1e3:5.0f}k  {name}")
