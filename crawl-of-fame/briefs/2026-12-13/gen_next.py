import json, re, subprocess
WF = '/tmp/claude-0/s/559050386847/scratchpad/wf'
OUT = '/tmp/claude-0/s/559050386847/scratchpad/wf13'
NOTE = ("NEW MACHINE (the lead, 13.12.): the container was replaced by a new machine this morning. Your worktree and branch "
  "start where the lead left them; /home/user/ref holds classpaths.txt (tools/dev/jc.sh works), mcsrc, mcassets, raft and cc "
  "again; /home/user/shots holds only today's pictures. Maven Central sometimes answers this machine with HTTP 429 (too many "
  "requests): run the Gradle command again a minute later; it keeps what it already fetched. The voice pipeline was set up "
  "again: new or changed lines get their recordings later, as before. There are eight engineers on eight lanes today, so the "
  "build lock is busy: do your coding and jc.sh checks while you wait for it, and never hold it longer than one run.")
jobs = [
  ('crawl-rooms2a-a13', 'a', 'ROOMS2A', 'ROOMS2A.txt', 'things to do 2a: the game show plays games (the frame and the first five games)', 'lenses_ROOMS2.txt', []),
  ('crawl-ui2b-b15', 'b', 'UI2B', 'UI2B.txt', 'the interface, part 2b: every remaining screen on the kit', 'lenses_UI2A.txt', []),
  ('crawl-sugarworks-c7', 'c', 'W7', 'PLACE.txt', 'a new place: The Sugar Works', 'lenses_PLACE.txt', ['NAME=The Sugar Works']),
  ('crawl-creatures1e-d3', 'd', 'CREATURES1E', 'CREATURES1E.txt', 'creatures, part 1e: the people of the show and the summoned helpers at the new standard', 'lenses_CREATURES.txt', []),
  ('crawl-broadcast2-e3', 'e', 'BROADCAST2', 'BROADCAST2.txt', "the show goes on air, part 2: a full evening's programme", 'lenses_BROADCAST.txt', []),
  ('crawl-smugglers-f2', 'f', 'W8', 'PLACE.txt', "a new place: Smugglers' Grotto", 'lenses_PLACE.txt', ["NAME=Smugglers' Grotto"]),
  ('crawl-popup-g2', 'g', 'W9', 'PLACE.txt', 'a new place: The Pop-Up Kingdom', 'lenses_PLACE.txt', ['NAME=The Pop-Up Kingdom']),
  ('crawl-builds1b-h2', 'h', 'BUILDS1B', 'BUILDS1B.txt', 'builds, part 1b: hits that set up other hits, two weapon sets, ranged builds', 'lenses_BUILDS1B.txt', []),
]
for name, lane, tid, task, title, lens, extra in jobs:
    out = f'{OUT}/{name}.js'
    subprocess.run(['python3', f'{WF}/gen2.py', out, name, lane, tid, task, title, lens] + extra, check=True)
    s = open(out, encoding='utf-8').read()
    m = re.search(r'^const BUILD = (".*")$', s, re.M)
    b = json.loads(m.group(1))
    left = sorted(set(re.findall(r'__[A-Z0-9_]+__', b)))
    s = s[:m.start(1)] + json.dumps(NOTE + '\n\n' + b) + s[m.end(1):]
    open(out, 'w', encoding='utf-8').write(s)
    print(name, len(s), 'placeholders left in BUILD:', left, '| engineers:', re.findall(r'one of (\w+) engineers', b)[:1])
