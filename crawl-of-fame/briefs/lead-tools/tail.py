import json, sys
path, n = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 12
rows = []
with open(path) as f:
    for line in f:
        try: e = json.loads(line)
        except Exception: continue
        ts = (e.get('timestamp') or '')[11:19]
        m = e.get('message') or {}
        c = m.get('content')
        if e.get('type') == 'assistant' and isinstance(c, list):
            for b in c:
                if b.get('type') == 'text' and b.get('text', '').strip():
                    rows.append(f"{ts} TEXT {b['text'].strip()[:220]}")
                elif b.get('type') == 'tool_use':
                    i = b.get('input', {})
                    s = i.get('command') or i.get('file_path') or i.get('pattern') or json.dumps(i)[:200]
                    rows.append(f"{ts} {b['name']}: {str(s)[:220]}")
for r in rows[-n:]:
    print(r.replace('\n', ' | '))
