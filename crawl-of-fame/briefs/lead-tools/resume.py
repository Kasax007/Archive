import json, re, sys
src, dst, note = sys.argv[1], sys.argv[2], sys.argv[3]
lines = open(src, encoding='utf-8').read().split('\n')
n = 0
for i, l in enumerate(lines):
    m = re.match(r'^const BUILD = (".*")$', l)
    if m:
        lines[i] = 'const BUILD = ' + json.dumps(note + '\n\n' + json.loads(m.group(1)))
        n += 1
assert n == 1, n
open(dst, 'w', encoding='utf-8').write('\n'.join(lines))
print('ok', dst)
