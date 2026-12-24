# relay.py: turns a lane script into a relay. Engineers work in legs, a small agent waits for the queued runs in between, both reviewers read at the same time.
# make(src, dst, lane, start_runs, note, keep): keep=('Build','Review') leaves those steps as they were, so that they replay from the cache.
import json,re,os
D='/tmp/claude-0/s/559050386847/scratchpad/wf24/'
LEGS="""HOW THIS WORKS NOW (the lead, 24.12. evening; this outranks every note below): THE WORK GOES IN LEGS. Waiting with a full context is what eats the owner's quota (every wake-up after five minutes loads all of it again), so nobody waits like that any more.
1. If /home/user/ref/runs/__LANE__/__FILE__.md exists, read it first: it is the hand-over of the engineer before you, and the runs it names are finished now. Go on from there; do not redo or read again what it settles.
2. Start every run that takes the build lock (game tests, client scripts, balance, prod.sh, recordings) from your checkout with /home/user/ref/q __LANE__ <name> <command>; variables in front of it are passed on (CT_TIMEOUT=1200 /home/user/ref/q __LANE__ tour tools/crawltest/run.sh /tmp/__LANE__/tour.txt /tmp/__LANE__/tour). The run is detached and outlives you; its output goes to /home/user/ref/runs/__LANE__/<name>.log. Commit before you queue and keep the tree compiling while a run waits: it takes the tree as it is when its turn comes.
3. Meanwhile do everything that does not need the results. QWAIT=0 /home/user/ref/qwait __LANE__ says what is done and how long the queue is; without QWAIT=0 it waits up to ten minutes. Wait yourself only for a run that ends within about five minutes.
4. When only waiting is left, or after about 70 tool calls in this leg (your whole context is paid for again with every call; a fresh engineer with a good hand-over costs a third): commit, bring /home/user/ref/runs/__LANE__/__FILE__.md up to date (at most 80 lines: what stands and in which commits; decisions and why; for every queued run what it is to show, where its pictures and logs land and what to do with each outcome; what is still open, in order; where things are in the code) and return with waiting = true and the names of the runs in runs. A small agent waits for them at next to no cost, then a fresh engineer goes on with your hand-over. That is the normal way here, not a failure: write it as you would want to get it.
5. When the task is delivered as described below: waiting = false, runs = []. The report fields always cover the whole task, all legs together.
6. The build lock is one for all lanes: put everything you want to see into ONE client script, queue your game tests as one filter run, the balance numbers last and once. NO full game tests and no golden.sh in a lane (this replaces every sentence below that asks for them): the lead runs both centrally on the shared branch after each delivery and takes care of what they find. Before you push: jc.sh, check_names.py, the sound check, your own game tests, those of the code you touched, your client script.
7. Rebase first (commit what lies there): tools/dev/jc.sh (skips a part that did not change), tools/dev/check_names.py (3 s) and tools/content/audio/check.py (half a second) are fast on the shared branch now.
__NOTE__
"""
LOOK="""HOW THIS WORKS NOW (the lead, 24.12. evening; this outranks every note below): another reviewer reads in the same worktree at the same time, so do NOT rebase, change no file there and keep your scratch files under /tmp/__LANE__-__FILE__/. Nobody waits for the build lock with a full context any more:
1. If /home/user/ref/runs/__LANE__/__FILE__.md exists, read it first: it holds what you found so far, and the runs it names are finished now. Judge their results and finish the review.
2. Start a run that takes the lock with /home/user/ref/q __LANE__ <name> <command> (variables in front of it are passed on): it is detached; its output goes to /home/user/ref/runs/__LANE__/<name>.log. At most one filter run of game tests and one client script that holds everything you want to see; no full game tests, no golden.sh.
3. Read the code first and to the end. If a claim then still needs a run: queue it, write __FILE__.md (your findings with their evidence, what each run is to show and how to read it, what you have checked already) and return with waiting = true and the names of the runs in runs; a small agent waits, then a fresh reviewer finishes. If the code path alone proves everything: waiting = false, runs = [].
"""
WAIT="""You only wait, at the lowest cost possible. Run this command with Bash (timeout 600000), three calls in one message, and again until its last line is ALL DONE or until you have waited four hours: /home/user/ref/qwait __LANE__ __NAMES__
Nothing else: open no log and no file, start, stop and repair nothing, write no text between the calls. Then return the last output."""
FLOW="""
const LEGS = __LEGS__
const LOOK = __LOOK__
const WAIT = __WAIT__
const WAITED = { type: 'object', properties: { all_done: { type: 'boolean' }, output: { type: 'string', description: 'the last output of the command' } }, required: ['all_done', 'output'] }
const legged = s => ({ ...s, properties: { ...s.properties,
  waiting: { type: 'boolean', description: 'true if a fresh colleague has to go on after the runs named in runs; false if this step is finished' },
  runs: { type: 'array', items: { type: 'string' }, description: 'names of the queued runs the colleague needs; empty if none' } },
  required: [...s.required, 'waiting', 'runs'] })
async function legs(head, prompt, schema, label, ph, file, runs) {
  for (let leg = 1; leg <= 12; leg++) {
    await agent(WAIT.replace('__NAMES__', runs.join(' ') || 'gate'), { label: ('wait: ' + (runs.join(', ') || 'gate')).slice(0, 60), phase: ph, effort: 'low', schema: WAITED })
    const r = await agent(head.replaceAll('__FILE__', file) + '\\n' + prompt, { label: leg > 1 ? label + ', leg ' + leg : label, phase: ph, effort: 'high', schema: legged(schema) })
    if (!r) { log(label + ': leg ' + leg + ' gave no result'); return null }
    if (!r.waiting) return r
    runs = r.runs
    log(label + ': leg ' + leg + ' handed over, runs: ' + (runs.join(', ') || 'none'))
  }
  log(label + ': twelve legs and not finished')
  return null
}
"""
BUILDSTEP="""
phase('Build')
const built = await legs(LEGS, BUILD, REPORT, '__TASK__ build', 'Build', 'BUILD', __RUNS__)
if (!built) return { built }
log(`build: ${built.done ? 'done' : 'NOT done'}`)
"""
REVIEWSTEP="""
phase('Review')
const delivered = 'Summary of the engineer: ' + built.summary + ' Commits: ' + built.commits + '. Tests they ran: ' + built.tests + ' Open points they named: ' + built.open_points
const reviews = (await parallel(LENSES.map(lens => async () => {
  const r = await legs(LOOK, REVIEW.replace('__LENS__', lens.title + '. ' + lens.look).replace('__DELIVERED__', delivered), FINDINGS, 'review: ' + lens.key, 'Review', 'REVIEW-' + lens.key, [])
  log(`review ${lens.key}: ${r ? r.findings.length + ' findings' : 'no result'}`)
  return { lens: lens.key, result: r }
}))).filter(Boolean)
if (reviews.some(x => !x.result)) return { built, reviews }
"""
FIXSTEP="""
const findings = reviews.filter(x => x.result).flatMap(x => x.result.findings.map(f => ({ lens: x.lens, ...f })))
if (!findings.length && built.done) return { built, reviews, fixed: null }
phase('Fix')
const openNote = built.done ? '' : "THE BUILD'S OPEN POINTS (the engineer did not count the build done; settle each like a finding, with a line in the Review section: finish it, or say exactly why it cannot be done in this task): " + built.open_points + "\\n\\n"
const fixed = await legs(LEGS, FIX.replace('__FINDINGS__', JSON.stringify(findings, null, 1)).replace('__OPEN__', openNote), FIXED, '__TASK__ fixes', 'Fix', 'FIX', __RUNS__)
log(`fixes: ${fixed && fixed.done ? 'done' : 'NOT done'}`)
return { built, findings, fixed }
"""
def make(src,dst,lane,start=(),note='',keep=(),swap=None):
    s=open(src if '/' in src else D+src,encoding='utf-8').read(); assert not re.search(r"model: *['\"][a-z]",s)
    if swap: s=s.replace('/home/user/wt/'+swap,'/home/user/wt/'+lane).replace('lane-'+swap,'lane-'+lane).replace('Lane '+swap.upper(),'Lane '+lane.upper())
    m=re.search(r"\n(?:const pre[A-Z].*\n)*phase\('Build'\)\n",s); assert m,src
    consts,flow=s[:m.start()],s[m.start():]
    task=re.search(r'label: "(\S+) build"',flow).group(1)
    fill=lambda t: t.replace('__LANE__',lane)
    out=consts+'\n'+FLOW.replace('__LEGS__',json.dumps(fill(LEGS).replace('__NOTE__',note))).replace('__LOOK__',json.dumps(fill(LOOK))).replace('__WAIT__',json.dumps(fill(WAIT)))
    runs=json.dumps(list(start))
    if 'Build' in keep:
        b=flow[flow.index("phase('Build')"):flow.index("phase('Review')")]
        out+='\n'+re.sub(r", pre: typeof preFindings.*? }(?= })|, pre: typeof preFindings === 'undefined' \? null : \{[^}]*\}",'',b)
    else: out+=BUILDSTEP.replace('__TASK__',task).replace('__RUNS__',runs)
    if 'Review' in keep: out+="\n"+flow[flow.index("phase('Review')"):flow.index("const findings =")]
    else: out+=REVIEWSTEP
    out+=FIXSTEP.replace('__TASK__',task).replace('__RUNS__',runs if 'Review' in keep else '[]')
    p=dst if '/' in dst else D+dst
    open(p,'w',encoding='utf-8').write(out); print(os.path.basename(p),task,len(out),'legs from',[x for x in('Build','Review','Fix') if x not in keep][0])
