export const meta = {
  name: "crawl-release-jar11",
  description: "Jar 11 of Crawl of Fame from a pinned commit (all checks, jar into the Archive), then the picture showcase for the owner",
  phases: [
    { title: 'Jar', detail: 'checks under the build lock, the jar, the Archive' },
    { title: 'Pictures', detail: 'tours on the same commit, contact sheets, manifest, page' },
  ],
}

const COMMIT = (args && args.commit) || ''
if (!/^[0-9a-f]{7,40}$/.test(COMMIT)) throw new Error('args.commit missing')

const COMMON = `You work for the lead of the Minecraft mod "Crawl of Fame" (Fabric, Minecraft 26.3, Java 25, mod id crawloffame; repo /home/user/dungeon-crawler-steve, branch claude/determined-edison-xwiksi, the only branch). The owner is German-speaking and will look at the result on a phone.

THE MACHINE (read before you start):
- Work in /home/user/wt/b (lane B's worktree; lane B is idle tonight and everything of it is pushed). First run git -C /home/user/wt/b status --porcelain: if it is not empty, do not touch that worktree; make /home/user/wt/rel instead (git -C /home/user/dungeon-crawler-steve worktree add --detach /home/user/wt/rel ${COMMIT}; its first Gradle run sets up Loom for about ten minutes, under the build lock). In wt/b: git fetch origin, then git checkout --detach ${COMMIT}. Everything you build and run is that commit, even when the branch moves on (other lanes keep pushing tonight).
- Never touch /home/user/dungeon-crawler-steve itself (the main checkout: the voice recorder reads it) or another worktree under /home/user/wt. Never delete a .gradle folder. Never kill a process you did not start, never pkill -f with a pattern, never stop the shared Gradle daemon.
- One Minecraft run at a time on this machine: every game run, test run and production run goes through the build lock (/home/user/ref/build.lock). tools/dev/gametest.sh, golden.sh, prod.sh and tools/crawltest/run.sh take it themselves (tools/dev/locked.sh); other lanes use it too, so a wait of 30 to 50 minutes is normal. Start a long run in the background and wait for its end with a loop in one Bash call (timeout up to 590 s, then look again); do not reread files while you wait.
- How things run: the header of each script in tools/dev, tools/crawltest/README.md, tools/dev/jc.sh (compile check), docs/ for the game itself (docs/PLACES.md lists the places).
- Cost matters tonight: look at pictures as contact sheets (many small ones on one image), not one by one; read logs with grep and tail, not whole. Every look while you wait costs as much as a page of work, so chain the long runs: write one shell script that runs them one after another (each through the lock) and appends a line per step to a summary file, start it in the background (setsid nohup), and look at the summary only every ten minutes (one Bash call that waits up to 590 s for the next line).
- Commits: you do not change the mod's code. If a check fails, run it once more; if it fails again, find out why, write it down and go on with the next check (the lead decides). In the Archive (/home/user/Archive, branch claude/determined-edison-xwiksi) commit with the footer
Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Fk46danY3K4UfAnhvNcHi6
and push to both branches: git fetch origin main && git merge --ff-only origin/main (or rebase your one commit), then git push origin HEAD:main && git push origin HEAD:claude/determined-edison-xwiksi. No model names in files or commits. No file over 95 MB.`

const JAR = `${COMMON}

YOUR TASK: build "Zwischenstand-Jar 11" from commit ${COMMIT} and put it in the Archive.
1. Static checks: tools/dev/jc.sh; python3 tools/dev/check_names.py; python3 tools/content/audio/check.py --quiet; python3 tools/content/voice/build.py.
2. All game tests: CRAWL_GT_TIMEOUT=2400 tools/dev/gametest.sh (about 35 minutes of lock time; a test that fails, run it alone with -PtestFilter to tell a flake from a fault).
3. tools/dev/prod.sh both (server and client in production: no error or warning that names the mod).
4. The crawltest scripts hud_layers.txt and journey.txt (see tools/crawltest/README.md; each prints its checks), then tools/dev/golden.sh (the golden run before every build that goes to the owner; it runs its scripts one after another and prints a VERDICT per part).
5. The jar: build the release jar of this commit the way build.gradle makes it (look for the remapped jar in build/libs; not the -dev or -sources one). Check its size (under 95 MB) and that it holds fabric.mod.json with the version.
6. Archive: copy it to /home/user/Archive/crawl-of-fame/builds/ named like the one there (crawloffame-<version>-mc26.3-zwischenstand-11.jar), git rm the Jar 10 file, write a short German note at the end of crawl-of-fame/builds/README.md if that file exists (Stand, Datum, Prüfergebnisse in einer Zeile; otherwise make none), commit "Crawl of Fame: Zwischenstand-Jar 11 (Stand ${COMMIT.slice(0, 8)})" and push both branches. The download link is https://github.com/Kasax007/Archive/raw/main/crawl-of-fame/builds/<file name>.
Return what each check gave (numbers, verdicts, failures with their cause), the jar's name, size and link.`

const JAR_SCHEMA = {
  type: 'object',
  properties: {
    commit: { type: 'string' },
    checks: { type: 'string', description: 'each check with its result in one line' },
    failures: { type: 'string', description: 'what failed twice, with the cause found; empty if none' },
    jar: { type: 'string', description: 'file name, size in MB, Archive commit, download link' },
    workdir: { type: 'string' },
  },
  required: ['commit', 'checks', 'failures', 'jar', 'workdir'],
}

const PICTURES = (workdir) => `${COMMON}

The jar of commit ${COMMIT} is built and checked (worktree ${workdir}, detached at that commit; use it as it is).

YOUR TASK: the picture showcase for the owner. The owner asked to see how everything looks now: the mod, the places, the creatures, the interface, textures and models. You make the pictures from the game itself, choose the best, write German captions, and build the page; the lead publishes it.
1. Pictures: run crawltest scripts on this commit (tools/crawltest/README.md; each run takes the build lock and writes its pictures to a folder of its own). Use the scripts that show the finished game best, about twenty of them, for example: stagedoor, show, stages, sidekick, canteen_look, orientation (the tutorial), journey, the place tours tour_w1, tour_w2, tour_w3, tour_w4, tour_w6, tour_f4 ... tour_f10, the line-ups (lineup_w1 ... lineup_w6, lineup_f4 ... lineup_f10, mob_boss), ui_tour and ui2a_tour (one size about 1920x1080), hud_layers, items_tour and models_tour (a part is enough), roles, magic, map, season, dressing_looks, hall_looks. Read a script's first lines before you run it; leave out one that needs a second client or takes longer than ten minutes. Put every run's output under /home/user/shots/JAR11/<script>.
2. Choose: make contact sheets per script (small thumbnails with their file names; PIL), look at the sheets, and choose 70 to 110 pictures in all: every place with three to five pictures (entrance, a typical room, its look or rule, its boss), the creatures as line-ups, the bosses, the show (Emcee, banners, Green Room, cards), the interface at a normal screen size (HUD, line-up card, death card and recap, menus, map), items and 3D models with their tooltips, roles and magic. Leave out pictures that are dark, half-loaded, show a debug text, or show the same thing as a better one.
3. Manifest (JSON) at /home/user/Archive/crawl-of-fame/showcase/jar11.json in this form:
{"title": "Crawl of Fame – so sieht es jetzt aus", "lede": "<two German sentences: what the page shows, from which state>", "meta": {"Stand": "${COMMIT.slice(0, 8)}", "Datum": "14.12.2026", "Bilder": "<n>"}, "foot": "<one German sentence: real pictures from the game, made by the test runner on this commit>", "sections": [{"id": "<short ascii id>", "title": "<German title>", "intro": "<one German sentence>", "items": [{"src": "/home/user/shots/JAR11/<script>/<file>.png", "caption": "<one plain German sentence for a player: what you see and why it is fun or useful>", "source": "<script> · <shot>"}]}]}
Sections in this order: Die Show (Einstieg, Emcee, Green Room, Begleiter, Tutorial), one section per place (its name as title), Kreaturen, Bosse, Oberfläche, Gegenstände und Modelle, Rollen und Magie. Captions in plain German without developer words (no "crawltest", "GUI scale", class names); names of places, creatures and items stay English as in the game.
4. Build the page: python3 /home/user/Archive/crawl-of-fame/showcase/build_page.py /home/user/Archive/crawl-of-fame/showcase/jar11.json /tmp/claude-0/s/559050386847/scratchpad/showcase/jar11 . It lists missing pictures on stderr: there must be none. Its last stdout line is the files map.
5. Commit only the manifest (jar11.json) in the Archive and push both branches.
Return the page folder, the number of pictures per section, the files map line, and anything that looked wrong in the game (a texture missing, a model floating, text cut), with the picture that shows it.`

const PIC_SCHEMA = {
  type: 'object',
  properties: {
    outdir: { type: 'string' },
    sections: { type: 'string', description: 'section titles with their picture counts' },
    files_map: { type: 'string', description: 'the last stdout line of build_page.py, verbatim' },
    seen_wrong: { type: 'string', description: 'things that looked wrong in the game, each with its picture; empty if none' },
  },
  required: ['outdir', 'sections', 'files_map', 'seen_wrong'],
}

phase('Jar')
const jar = await agent(JAR, { label: 'Jar 11', phase: 'Jar', effort: 'high', schema: JAR_SCHEMA })
phase('Pictures')
const pics = await agent(PICTURES(jar && jar.workdir ? jar.workdir : '/home/user/wt/b'), { label: 'showcase pictures', phase: 'Pictures', effort: 'high', schema: PIC_SCHEMA })
return { jar, pics }
