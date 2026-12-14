import json, re, sys
# usage: fixnote.py <src> <dst> <CONST name, e.g. FIX> "<note>"  (prepends the note to that one-line const string)
src, dst, name, note = sys.argv[1:5]
lines = open(src, encoding='utf-8').read().split('\n')
n = 0
for i, l in enumerate(lines):
    m = re.match(r'^const ' + re.escape(name) + r' = (".*")$', l)
    if m:
        lines[i] = 'const ' + name + ' = ' + json.dumps(note + '\n\n' + json.loads(m.group(1)))
        n += 1
assert n == 1, n
open(dst, 'w', encoding='utf-8').write('\n'.join(lines))
print('ok', dst)
