"""Lets the pipeline's recogniser (stage_words via synth.heard) hear the published files listed in heard_items.json."""
import json, os, sys
sys.path.insert(0, '/home/user/dungeon-crawler-steve/tools/content/voice/lead')
import synth
items = {k: tuple(v) for k, v in json.load(open(sys.argv[1])).items()}
res = synth.heard(sys.argv[2], items, 'restore_words')
json.dump(res, open(sys.argv[3], 'w'), indent=0)
bad = [(k, r['ratio']) for k, r in res.items() if not synth.words_ok(items[k][1], r['ratio'])]
print('heard %d of %d; not heard as written: %d %s' % (len(res), len(items), len(bad), bad[:20]))
