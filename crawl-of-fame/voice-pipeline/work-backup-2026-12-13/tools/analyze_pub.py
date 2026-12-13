"""For every published recording: the commit that last wrote it, the line's fields (text, how, desc, preset, tempo)
in that commit's parent tree (what publish.sh saw), and whether they equal the current fields. Cross-check with the
backup state of 23.11."""
import json, os, subprocess, sys, tarfile, io, collections
REPO = '/home/user/dungeon-crawler-steve'
LEAD = os.path.join(REPO, 'tools/content/voice/lead')
sys.path.insert(0, LEAD)
import synth
OUT = '/tmp/claude-0/s/559050386847/scratchpad/vr'
VDIR = 'src/main/modules/voice/assets/crawloffame/sounds/voice'

def git(*a):
    return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, text=True, check=True).stdout

trees = {}
def tree(c):
    if c not in trees:
        d = os.path.join(OUT, 'trees', c)
        if not os.path.isdir(d):
            os.makedirs(d)
            data = subprocess.run(['git', '-C', REPO, 'archive', c, 'tools/content/voice/cast.json', 'tools/content/voice/script'],
                                  capture_output=True, check=True).stdout
            tarfile.open(fileobj=io.BytesIO(data)).extractall(d)
        cast, lines = synth.load_cast(d), synth.load_script(d)
        trees[c] = (cast, {(l['speaker'], l['id'].replace('.', '_')): l for l in lines})
    return trees[c]

def fields(l, cast):
    c = cast.get(l['speaker'], {})
    return (l['text'], l['how'], c.get('desc', ''), c.get('preset', ''), '%.3f' % c.get('tempo', 1.0))

cur_cast, cur = tree(git('rev-parse', 'HEAD').strip())
backup = json.load(open('/home/user/Archive/crawl-of-fame/voice-pipeline/work-backup-2026-11-23/state.json'))
res = {}
by_commit = collections.Counter()
for sp in sorted(os.listdir(os.path.join(REPO, VDIR))):
    for f in sorted(os.listdir(os.path.join(REPO, VDIR, sp))):
        if not f.endswith('.ogg'):
            continue
        stem = (sp, f[:-4])
        path = os.path.join(VDIR, sp, f)
        c = git('log', '-1', '--format=%H', '--', path).strip()
        parent = git('log', '-1', '--format=%P', c).split()[0]
        subj = git('log', '-1', '--format=%s', c).strip()
        by_commit[c[:8] + ' ' + subj[:70]] += 1
        pc, plines = tree(parent)
        l_now = cur.get(stem)
        l_then = plines.get(stem)
        r = {'commit': c, 'parent': parent, 'subject': subj}
        if l_now is None:
            r['verdict'] = 'no current line'
        elif l_then is None:
            r['verdict'] = 'line not in parent tree'
        else:
            fn, ft = fields(l_now, cur_cast), fields(l_then, pc)
            r['verdict'] = 'same' if fn == ft else 'changed:' + ','.join(n for n, a, b in zip(['text', 'how', 'desc', 'preset', 'tempo'], fn, ft) if a != b)
            r['digest_now'] = synth.digest(l_now, cur_cast)
            r['digest_then'] = synth.digest(l_then, pc)
        if l_now is not None:
            b = backup.get(synth.key(l_now))
            if b:
                bd = b.get('digest') if b.get('status') == 'done' else (b.get('kept') or {}).get('digest')
                r['backup'] = b.get('status') + (':match' if bd == synth.digest(l_now, cur_cast) else ':differs')
        res['%s/%s' % stem] = r
json.dump(res, open(os.path.join(OUT, 'pub_analysis.json'), 'w'), indent=1)
print(collections.Counter(r['verdict'] for r in res.values()))
print(collections.Counter(r.get('backup', 'none') for r in res.values()))
for k, n in by_commit.most_common():
    print('%4d  %s' % (n, k))
for k, r in res.items():
    if r['verdict'] != 'same':
        print('NOT SAME', k, r['verdict'], r['subject'][:60])
