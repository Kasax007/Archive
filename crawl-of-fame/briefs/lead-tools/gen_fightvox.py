import re, json
SRC = '/tmp/claude-0/s/559050386847/scratchpad/wf13/crawl-origin1-a11-r13.js'
DST = '/tmp/claude-0/s/559050386847/scratchpad/wf13/crawl-fightvox-a14.js'
s = open(SRC, encoding='utf-8').read()
def const(name):
    m = re.search(r'^const ' + name + r' = (".*")$', s, re.M)
    return json.loads(m.group(1))
def block(name):  # schema objects, verbatim
    m = re.search(r'^const ' + name + r' = \{.*?^\}$', s, re.M | re.S)
    return m.group(0)
B = const('BUILD').split('\n\n')
sub = lambda t: t.replace('ORIGIN1', 'FIGHTVOX')
P1, P2, P3, P4 = B[1], B[2], sub(B[3]), sub(B[4])
P3 = P3.replace('At the end write docs/reports/FIGHTVOX.md (at most 60 lines', 'At the end write docs/reports/FIGHTVOX.md (at most 40 lines')
TONIGHT = ("TONIGHT (the lead, 14.12.): the lead builds and checks the release Jar 11 at the same time in a worktree of its own; "
"its checks and about twenty client runs hold the build lock now and then until the early morning, so your runs may wait for the lock: that is expected, "
"keep working on code meanwhile. Only you and the release run tonight; the other engineers are paused.")
TASK = ("TASK FIGHTVOX: voices win in a fight. It is the owner's first wish for the mod (\"voices and music in fights\"): in a fight a player must understand "
"every line of the Emcee, the Gaffer and the sidekick. Today, while a voice speaks, the music steps back about 11 dB and the room tone about 4 dB "
"(client/voice/VoiceDirector: MUSIC_DUCK, AMBIENCE_DUCK, a 250 ms ramp through client/audio/Duck; only the mod's own FadingSound and CueSound follow Duck), "
"but the monsters' sounds do not step back at all: lane A measured the fight as a whole only 4.7 dB under a voice line (docs/reports/ORIGIN1.md, Review "
"section, and its open points; tools/crawltest/listen.py; docs/VOICE.md \"Hearing the game\").")
T1 = ("1. Monster sounds step back under a voice. Sounds of the HOSTILE source (monsters' growls, steps, attacks, hurts and deaths, a boss's noises) step back "
"about 5 dB (a gain near 0.56) while a voice speaks, with the same ramp as the music, starting one ramp before the voice comes in (as the cues do: "
"VoiceQueue.speakingWithin) and coming back after it. Sounds that warn of an attack (a wind-up, a telegraph, a boss's tell: find them in the mob module) "
"keep the player alive: they step back much less (about 2 dB) or not at all; say in the report which you chose and why. The player's own sounds (hits, "
"hurt, steps), blocks, the interface, the cues (they have their own step-back) and the voices keep their level. Sounds that are already playing follow "
"the ramp too, not only new ones: the game sets a plain sound's volume once when it starts, so find in /home/user/ref/mcsrc how 26.3 applies a changed "
"volume to playing channels (SoundEngine; for example how a changed category volume reaches the sounds that play) and use that. A small client mixin into "
"the sound engine is fine: keep it in the audio module's mixin set, keep no static state that outlives a disconnect, and list it under shared_changes.")
T2 = ("2. Hear it and measure it. Write a client script of your own for tools/crawltest (CT_AUDIO=1, \"pace\" instead of \"wait\", \"chat on\", \"amark\" "
"for the parts to measure) with a real fight in survival: several monsters of two kinds attacking the crawler, a voice line during the fight (an Emcee "
"line or a Gaffer panel) and a stretch of the same fight without a voice. Measure with listen.py and extend it where needed, as lane A did for the music "
"(mute the other sources to measure one alone): the monsters alone step back 4 to 6 dB under the voice and come back after it; the fight as a whole sits "
"at least 8 dB under a voice line; the music still steps back about 11 dB; the recogniser finds every word of the line. Put the numbers in the report and "
"the rule in docs/VOICE.md (\"Hearing the game\" and the mix section).")
T3 = ("3. Two leftovers of ORIGIN1. (a) The debug command /crawl where still calls the finale arena \"Special Guest Arena\": let it name the arena as the "
"map does (MapServer.shownType: \"Headliner Arena\"), with a game test. (b) The generators of the show's achievements and of the profile's lang texts "
"fell behind the files in the tree (ORIGIN1 edited both by hand): bring the generators up to date so that running them reproduces the tree exactly "
"(git diff empty right after running them), and name the commands in the report.")
TESTS = ("TESTS: where the step-back logic can be tested without a client (the gain targets while a voice is queued, tells excepted, and back after it), "
"write a game test; otherwise the client script and listen.py are its test. Write the failing test first where you can.")
ACC = ("ACCEPTANCE: tools/dev/jc.sh passes; the full game tests pass once at the end (CRAWL_GT_TIMEOUT=2400 tools/dev/gametest.sh); your client script "
"and listen.py pass with the numbers above; tools/dev/golden.sh passes once at the end (it plays voices in fights); tools/dev/check_names.py and "
"python3 tools/content/audio/check.py --quiet pass; docs/VOICE.md says the new rule; report docs/reports/FIGHTVOX.md.")
COST = ("COST (the owner's usage plan): be economical. Read logs with grep and tail, not whole. Every look while you wait costs as much as a page of work, "
"so chain the long runs at the end: write one shell script that runs them one after another (the full game tests, then golden.sh; each takes the lock "
"itself) and appends a line per step to a summary file, start it in the background (setsid nohup), and look at the summary only every ten minutes "
"(one Bash call that waits up to 590 s for the next line).")
BUILD = '\n\n'.join([P1, P2, P3, P4, TONIGHT, TASK, T1, T2, T3, TESTS, ACC, COST])
REVIEW = sub(const('REVIEW')).replace(
    "Look at the pictures the engineer left in /home/user/shots/FIGHTVOX/ at full size.",
    "Use the engineer's recordings and numbers (named in the report) only as a starting point: record at most two client runs of your own with "
    "CT_AUDIO=1 and measure them with tools/crawltest/listen.py (docs/VOICE.md, \"Hearing the game\": the Python with numpy and faster-whisper is "
    "/tmp/claude-0/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/scratchpad/voice/q312/bin/python with "
    "HF_HOME=/tmp/claude-0/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/scratchpad/voice/hf).")
assert 'listen.py' in REVIEW
FIX = sub(const('FIX')).replace('CRAWL_GT_TIMEOUT=1700', 'CRAWL_GT_TIMEOUT=2400')
assert 'CRAWL_GT_TIMEOUT=2400' in FIX
FIX = FIX.replace("THEN: tools/dev/jc.sh, the full game tests,", "THEN: tools/dev/jc.sh, the full game tests and golden.sh (chained in one background script, looked at every ten minutes),")
assert 'chained in one background script' in FIX
LENSES = [
 {"key": "listen", "title": "in a real fight, does every voice line come through, and does every warning still read",
  "look": "Play fights as a player would, in survival, with sound (CT_AUDIO=1 and tools/crawltest/listen.py): a crowd of small monsters on depth 1 or 2, "
  "and a district boss with its attacks, while the Emcee, the Gaffer and the sidekick speak (a boss's entrance, a kill line, a Gaffer panel). Does the "
  "recogniser find every word of the lines? Do the monsters step back as the report says and come back after the line? Do the warnings of an attack "
  "(wind-ups, tells, a boss's telegraph) still come through in time to react? Does anything pump, click or jump (a gain step, a sound cut off, a sound "
  "that stays quiet after the line)? Check the engineer's numbers on a recording of your own."},
 {"key": "breaks", "title": "what else the change touches",
  "look": "Read the change and try to break it. Other sources keep their level (the player's own hits and hurts, blocks, the interface, the cues, the "
  "voices, the music); the game's sound settings (master or hostile volume at 0 % and at 100 %) still work during and after a line; a voice line that "
  "starts and ends within one ramp; many monsters and sounds at once; a death, a relog or leaving the run in the middle of a line; two crawlers (whose "
  "lines duck whose monsters, on which client); static state in the mixin after a disconnect. And the two leftovers: /crawl where in the finale arena; "
  "run the generators and check that git diff stays empty."},
]
meta = '''export const meta = {
  name: "crawl-fightvox-a14",
  description: "Lane A: voices win in a fight: monster sounds step back under voice lines, heard and measured; /crawl where; generators (build, 2 independent reviews, fixes)",
  phases: [
    { title: 'Build', detail: "monster sounds step back under voice lines, tells kept; measured with listen.py; /crawl where; generators" },
    { title: 'Review', detail: "independent reviews: a real fight with voices, and what else the change touches" },
    { title: 'Fix', detail: 'every finding reproduced and fixed, or refuted with evidence' },
  ],
}
'''
flow = '''
phase('Build')
const built = await agent(BUILD, { label: "FIGHTVOX build", phase: 'Build', effort: 'high', schema: REPORT })
log(`build: ${built && built.done ? 'done' : 'NOT done'}`)
if (!built) return { built }

phase('Review')
const reviews = []
for (const lens of LENSES) {
  const prompt = REVIEW.replace('__LENS__', lens.title + '. ' + lens.look)
    .replace('__DELIVERED__', 'Summary of the engineer: ' + built.summary + ' Commits: ' + built.commits + '. Tests they ran: ' + built.tests + ' Open points they named: ' + built.open_points)
  const r = await agent(prompt, { label: 'review: ' + lens.key, phase: 'Review', effort: 'high', schema: FINDINGS })
  reviews.push({ lens: lens.key, result: r })
  log(`review ${lens.key}: ${r ? r.findings.length + ' findings' : 'no result'}`)
}
const findings = reviews.filter(x => x.result).flatMap(x => x.result.findings.map(f => ({ lens: x.lens, ...f })))
if (!findings.length && built.done) return { built, reviews, fixed: null }

phase('Fix')
const openNote = built.done ? '' : "THE BUILD'S OPEN POINTS (the engineer did not count the build done; settle each like a finding, with a line in the Review section: finish it, or say exactly why it cannot be done in this task): " + built.open_points + "\\n\\n"
const fixed = await agent(FIX.replace('__FINDINGS__', JSON.stringify(findings, null, 1)).replace('__OPEN__', openNote), { label: "FIGHTVOX fixes", phase: 'Fix', effort: 'high', schema: FIXED })
log(`fixes: ${fixed && fixed.done ? 'done' : 'NOT done'}`)
return { built, findings, fixed }
'''
out = meta + '\n' + block('REPORT') + '\n' + block('FINDINGS') + '\n' + block('FIXED') + '\n\n'
out += 'const BUILD = ' + json.dumps(BUILD) + '\n'
out += 'const REVIEW = ' + json.dumps(REVIEW) + '\n'
out += 'const FIX = ' + json.dumps(FIX) + '\n'
out += 'const LENSES = ' + json.dumps(LENSES) + '\n'
out += flow
assert 'model:' not in out and 'ORIGIN1 build' not in out
open(DST, 'w', encoding='utf-8').write(out)
print('ok', DST, len(out), 'BUILD', len(BUILD))
