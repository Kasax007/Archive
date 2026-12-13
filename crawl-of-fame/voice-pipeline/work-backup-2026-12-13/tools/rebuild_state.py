"""Rebuilds <work>/state.json after the loss of the work folder: every published recording counts as finished for its
current line, and only for it.

A published file stands for the line as publish.sh saw it: the line's text, direction and the speaker's description,
preset and tempo in the tree the publishing commit was made on (its parent; the publish commits were not rebased:
author date = commit date). Only if all five equal the current ones is the line marked done with the current digest;
otherwise it is left out, so the pipeline records it (analysis: analyze_pub.py).
The entry is the backup state's of 23.11. where that has a finished take of the same digest and the file was last
written before that backup; otherwise a new entry (tries 1, dur from the file), with the recogniser's hearing of the
published file if given (--heard words.results.json, marked checked: "published file").
Usage: rebuild_state.py <analysis.json> <out state.json> [--heard words.results.json]"""
import json, os, sys
REPO = '/home/user/dungeon-crawler-steve'
sys.path.insert(0, os.path.join(REPO, 'tools/content/voice/lead'))
sys.path.insert(0, os.path.join(REPO, 'tools/content/voice'))
import synth, vlib
# commits that wrote recordings after the backup of 23.11. 23:17 (the backup's entries do not describe those takes)
AFTER_BACKUP = ('ea5ce90f', 'b512fe74', 'e0e1659f', '3dbba998', 'c4336cd1')
ana = json.load(open(sys.argv[1]))
out = sys.argv[2]
heard = json.load(open(sys.argv[sys.argv.index('--heard') + 1])) if '--heard' in sys.argv else {}
backup = json.load(open('/home/user/Archive/crawl-of-fame/voice-pipeline/work-backup-2026-11-23/state.json'))
cast, lines = synth.load_cast(REPO), synth.load_script(REPO)
state, n_backup, n_new, todo = {}, 0, 0, []
for l in lines:
    k, stem = synth.key(l), l['speaker'] + '/' + l['id'].replace('.', '_')
    f = vlib.final_file(l['speaker'], l['id'])
    a = ana.get(stem)
    if not os.path.exists(f) or not a or a['verdict'] != 'same':
        todo.append(k)
        continue
    d = synth.digest(l, cast)
    assert a['digest_now'] == d, k
    b = backup.get(k) or {}
    if b.get('status') == 'done' and b.get('digest') == d and not a['commit'].startswith(AFTER_BACKUP):
        e = dict(b)
        e['restored'] = 'backup 23.11.'
        n_backup += 1
    else:
        e = {'tries': 1, 'digest': d, 'status': 'done', 'dur': round(vlib.ogg_ms(f) / 1000, 2), 'why': '',
             'restored': 'published file (%s)' % a['commit'][:8]}
        if b.get('status') == 'retake' and (b.get('kept') or {}).get('digest') == d:
            e['tries'] = int(b.get('tries', 1)) + 1   # the retake's new take: at least one try after the old one
        w = heard.get(k)
        # only a full hearing is kept: through the loudspeaker preset the recogniser sometimes hears a part of a line
        # that is whole (it was heard whole after the cut when it was recorded); such a line gets no 'heard'
        if w and synth.words_ok(synth.spoken(l['text'], l['how'])[0], w['ratio']):
            e.update(heard=w['heard'], ratio=w['ratio'], dur=w['dur'], wps=w['wps'], checked='published file')
        elif w:
            e['note'] = 'through its preset the recogniser heard %.2f of it (13.12.): for an ear to judge' % w['ratio']
        n_new += 1
    state[k] = e
json.dump(state, open(out, 'w'), indent=0)
print('state: %d done (%d from the backup, %d from published files); %d lines to record: %s'
      % (len(state), n_backup, n_new, len(todo), ', '.join(todo)))
