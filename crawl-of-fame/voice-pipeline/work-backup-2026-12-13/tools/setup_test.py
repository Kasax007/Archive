"""Scratch setup for a test recording with synth.py itself: a work folder whose state is the rebuilt one minus the
test lines, the given references (with .desc and .keep, so nothing is redesigned) and an out folder with the
published files of the speakers involved (so their other lines stay done).
Usage: setup_test.py <state.json> <work> <out> <speaker>=<ref.wav> ... -- <key> ..."""
import json, os, shutil, sys
REPO = '/home/user/dungeon-crawler-steve'
sys.path.insert(0, os.path.join(REPO, 'tools/content/voice/lead'))
import synth
a = sys.argv[1:]
state, work, out = json.load(open(a[0])), a[1], a[2]
refs = dict(x.split('=', 1) for x in a[3:a.index('--')])
keys = a[a.index('--') + 1:]
cast = synth.load_cast(REPO)
os.makedirs(os.path.join(work, 'ref'), exist_ok=True)
for s, r in refs.items():
    shutil.copyfile(r, os.path.join(work, 'ref', s + '.wav'))
    open(os.path.join(work, 'ref', s + '.desc'), 'w').write(cast[s]['desc'])
    open(os.path.join(work, 'ref', s + '.keep'), 'w').write('test\n')
    src = os.path.join(REPO, 'src/main/modules/voice/assets/crawloffame/sounds/voice', s)
    shutil.copytree(src, os.path.join(out, s), dirs_exist_ok=True)
for k in keys:
    state.pop(k, None)
    s, i = k.split('/', 1)
    f = os.path.join(out, s, i.replace('.', '_') + '.ogg')
    if os.path.exists(f):
        os.remove(f)
json.dump(state, open(os.path.join(work, 'state.json'), 'w'), indent=0)
print('test setup: %d refs, %d lines to record' % (len(refs), len(keys)))
