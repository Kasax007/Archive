"""What the supervisor's next passes would do, without recording: the same selection as synth.main (a changed line or a
lost staged file is dropped from the state; lines of the tier not done or failed; speakers whose reference would be
designed first). Usage: dry_todo.py <repo> <work> <out>"""
import json, os, sys
sys.path.insert(0, '/home/user/dungeon-crawler-steve/tools/content/voice/lead')
import synth
repo, work, out = sys.argv[1:4]
synth.OUT['dir'] = os.path.abspath(out)
cast, lines = synth.load_cast(repo), synth.load_script(repo)
state = json.load(open(os.path.join(work, 'state.json')))
dropped = []
for l in lines:
    st = state.get(synth.key(l))
    if st and (st.get('digest') != synth.digest(l, cast) or (st.get('status') == 'done' and not os.path.exists(synth.out_path(repo, l)))):
        state.pop(synth.key(l)); dropped.append(synth.key(l))
speakers = list(dict.fromkeys(l['speaker'] for l in lines))
for tier in (1, 2, 3):
    todo = [synth.key(l) for l in lines if l['tier'] <= tier and state.get(synth.key(l), {}).get('status') not in ('done', 'failed')]
    refs = [s for s in speakers if any(l['speaker'] == s and l['tier'] <= tier and state.get(synth.key(l), {}).get('status') not in ('done', 'failed') for l in lines) and synth.ref_stale(work, s, cast)]
    print('tier <= %d: %d lines to record %s; references to design: %s' % (tier, len(todo), todo, refs or 'none'))
print('dropped from the state (changed line or lost file): %s' % (dropped or 'none'))
print('failed: %s' % ([k for k, v in state.items() if v.get('status') == 'failed'] or 'none'))
