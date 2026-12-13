import json, re
WF = '/tmp/claude-0/s/559050386847/scratchpad/wf'
OUT = '/tmp/claude-0/s/559050386847/scratchpad/wf13'
J = '/home/user/Archive/crawl-of-fame/pause-2026-12-04/journals'
MACHINE = ("Nothing else of the old machine survived: no Gradle or Loom cache in this worktree yet (the first Gradle run here "
  "sets it up: allow about ten minutes, and keep it under the build lock like every game run), no Minecraft run, no background "
  "job, no scratch server, no pictures in /home/user/shots from before. Maven Central sometimes answers this machine with HTTP 429 "
  "(too many requests): run the Gradle command again a minute later; it keeps what it already fetched. /home/user/ref holds "
  "classpaths.txt again (tools/dev/jc.sh works); mcsrc and mcassets are being rebuilt and are there by about 09:45 UTC. The voice "
  "pipeline is being set up again as well: new or changed lines get their recordings later, as before. There are eight engineers "
  "on eight lanes today, so the build lock is busy: do your coding and jc.sh checks while you wait for it, and never hold it longer "
  "than one run.")
def resumed(wt, br, extra):
    return ("RESUMED (the lead, 13.12.): an earlier run of this step was stopped on 4.12. at 07:25 UTC (the owner's usage plan), "
      "and the container has since been replaced by a new machine. " + extra + " " + MACHINE +
      " Look at what is there first, keep what is right, then go on with what is missing.")
RESTORED = ("What survived: your lane's commits, restored from a bundle with the same hashes onto %s in %s "
  "(git log --oneline origin/claude/determined-edison-xwiksi..%s), and its uncommitted changes or untracked report, re-applied "
  "from a diff (git status).")
def patch(src, dst, const, note):
    s = open(f'{WF}/{src}', encoding='utf-8').read()
    m = re.search(r'^const %s = (".*")$' % const, s, re.M)
    text = json.loads(m.group(1))
    s = s[:m.start(1)] + json.dumps(note + '\n\n' + text) + s[m.end(1):]
    open(f'{OUT}/{dst}', 'w', encoding='utf-8').write(s)
    print(dst, len(s))
lanes = {'b': 'crawl-ui2a-b13.js', 'd': 'crawl-creatures1d-d2.js', 'f': 'crawl-farlantern-f1.js',
         'g': 'crawl-idolsteps-g1.js', 'h': 'crawl-rooms1b-h1.js'}
for x, src in lanes.items():
    wt, br = '/home/user/wt/' + x, 'lane-' + x
    patch(src, src.replace('.js', '-r13.js'), 'BUILD', resumed(wt, br, RESTORED % (br, wt, br)))
patch('crawl-origin1-a11.js', 'crawl-origin1-a11-r13.js', 'BUILD', resumed('/home/user/wt/a', 'lane-a',
  "It was running the proof (a golden run was going); everything it had committed was pushed: the remote head eeafcb9 holds it, "
  "with the report docs/reports/ORIGIN1.md. lane-a in /home/user/wt/a starts at that head."))
patch('crawl-broadcast1-e2.js', 'crawl-broadcast1-e2-r13.js', 'BUILD', "NEW MACHINE (the lead, 13.12.): the container was "
  "replaced by a new machine before this task starts; lane-e in /home/user/wt/e starts at the remote head eeafcb9. " + MACHINE)
# lane C: the fixes only, with the findings of the two reviews from the journal of 30.11./4.12.
src = open(f'{WF}/crawl-toychest-c3.js', encoding='utf-8').read()
labels, results = {}, []
for l in open(f'{J}/wf_c303beb1-2a0.journal.jsonl', encoding='utf-8'):
    d = json.loads(l)
    if d.get('type') == 'started': labels[d['key']] = d.get('label')
    if d.get('type') == 'result': results.append((labels.get(d['key']), d['result']))
findings = []
for label, r in results:
    if label and label.startswith('review: '):
        findings += [dict(lens=label[8:], **f) for f in r['findings']]
print('C findings', len(findings), sorted(set(f['lens'] for f in findings)))
consts = ''.join(re.findall(r'^const (?:REPORT|FINDINGS|FIXED) = \{.*?^\}\n', src, re.M | re.S))
fixc = re.search(r'^const FIX = (".*")$', src, re.M)
fixtext = json.loads(fixc.group(1))
callm = re.search(r"^const fixed = await agent\(FIX\.replace\('__FINDINGS__'.*?\{(.*?)\}\)\s*$", src, re.M)
opts = callm.group(1)
note = ("RESUMED (the lead, 13.12.): a first run of this fix step was stopped on 4.12. at 07:25 UTC (the owner's usage plan), "
  "and the container has since been replaced by a new machine. What survived: lane-c's commits, restored from a bundle with the "
  "same hashes in /home/user/wt/c (git log --oneline origin/claude/determined-edison-xwiksi..lane-c: 24 commits, part of them "
  "this step's fixes), and its two uncommitted files (docs/reports/W4.md with the Review section begun, ToyReviewGameTests.java), "
  "re-applied from a diff (git status). Find out which findings are already fixed (commits, tests, the Review section), keep what "
  "is right, then settle the rest. " + MACHINE)
script = ("export const meta = {\n  name: 'crawl-toychest-fix-c6',\n  description: 'Lane C: The Toy Chest, the fixes of the 14 "
  "review findings (resumed after the pause)',\n  phases: [\n    { title: 'Fix', detail: 'every finding reproduced and fixed, or "
  "refuted with evidence', model: 'opus' },\n  ],\n}\n\n" + consts + "const FIX = " + json.dumps(note + '\n\n' + fixtext) +
  "\nconst findings = " + json.dumps(findings, indent=1) + "\n\nphase('Fix')\nconst fixed = await agent(FIX.replace('__FINDINGS__', "
  "JSON.stringify(findings, null, 1)).replace('__OPEN__', ''), {" + opts + "})\nreturn { findings, fixed }\n")
open(f'{OUT}/crawl-toychest-fix-c6.js', 'w', encoding='utf-8').write(script)
print('crawl-toychest-fix-c6.js', len(script), '| opts:', opts[:160])
