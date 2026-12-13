export const meta = {
  name: 'crawl-toychest-fix-c6',
  description: 'Lane C: The Toy Chest, the fixes of the 14 review findings (resumed after the pause)',
  phases: [
    { title: 'Fix', detail: 'every finding reproduced and fixed, or refuted with evidence', model: 'opus' },
  ],
}

const REPORT = {
  type: 'object',
  properties: {
    done: { type: 'boolean', description: 'true only if the acceptance checks passed and the work is pushed' },
    summary: { type: 'string', description: 'what exists now, at most 120 words' },
    commits: { type: 'string', description: 'short hashes pushed to origin' },
    tests: { type: 'string', description: 'which checks ran and their results' },
    open_points: { type: 'string', description: 'what is missing, unverified or known broken' },
    shared_changes: { type: 'string', description: 'changes outside your own packages, or none' },
  },
  required: ['done', 'summary', 'commits', 'tests', 'open_points', 'shared_changes'],
}
const FINDINGS = {
  type: 'object',
  properties: {
    findings: {
      type: 'array',
      description: 'defects you can show, the worst first; an empty list is a valid answer',
      items: {
        type: 'object',
        properties: {
          title: { type: 'string', description: 'the defect in one sentence' },
          where: { type: 'string', description: 'file and line, or the screen, command or picture' },
          what_happens: { type: 'string', description: 'what a player or an operator sees, concretely' },
          evidence: { type: 'string', description: 'how you know: the code path, a test you ran, a log line, a picture' },
          severity: { type: 'string', enum: ['breaks play', 'wrong', 'rough'] },
        },
        required: ['title', 'where', 'what_happens', 'evidence', 'severity'],
      },
    },
    checked: { type: 'string', description: 'what you looked at and ran, in two or three sentences' },
  },
  required: ['findings', 'checked'],
}
const FIXED = {
  type: 'object',
  properties: {
    done: { type: 'boolean', description: 'true only if every finding is fixed or refuted, the checks passed and the work is pushed' },
    fixed: { type: 'string', description: 'the findings fixed, each with its commit and its test' },
    refuted: { type: 'string', description: 'the findings that were not defects, each with the evidence' },
    tests: { type: 'string', description: 'which checks ran and their results' },
    open_points: { type: 'string', description: 'what is still open' },
  },
  required: ['done', 'fixed', 'refuted', 'tests', 'open_points'],
}
const FIX = "RESUMED (the lead, 13.12.): a first run of this fix step was stopped on 4.12. at 07:25 UTC (the owner's usage plan), and the container has since been replaced by a new machine. What survived: lane-c's commits, restored from a bundle with the same hashes in /home/user/wt/c (git log --oneline origin/claude/determined-edison-xwiksi..lane-c: 24 commits, part of them this step's fixes), and its two uncommitted files (docs/reports/W4.md with the Review section begun, ToyReviewGameTests.java), re-applied from a diff (git status). Find out which findings are already fixed (commits, tests, the Review section), keep what is right, then settle the rest. Nothing else of the old machine survived: no Gradle or Loom cache in this worktree yet (the first Gradle run here sets it up: allow about ten minutes, and keep it under the build lock like every game run), no Minecraft run, no background job, no scratch server, no pictures in /home/user/shots from before. Maven Central sometimes answers this machine with HTTP 429 (too many requests): run the Gradle command again a minute later; it keeps what it already fetched. /home/user/ref holds classpaths.txt again (tools/dev/jc.sh works); mcsrc and mcassets are being rebuilt and are there by about 09:45 UTC. The voice pipeline is being set up again as well: new or changed lines get their recordings later, as before. There are eight engineers on eight lanes today, so the build lock is busy: do your coding and jc.sh checks while you wait for it, and never hold it longer than one run.\n\nYou are an engineer on the Minecraft mod \"Crawl of Fame\" (Fabric, Minecraft 26.3, Java 25). The task W4 was delivered and then examined by independent reviewers; the owner of the mod wants everything a player sees and does to be excellent, so every finding is settled before the task counts as done. You settle them.\n\nWHERE: the worktree /home/user/wt/c (git branch lane-c). Start with: cd /home/user/wt/c && git fetch origin && git rebase origin/claude/determined-edison-xwiksi. Read docs/ARCHITECTURE.md (tools, the build lock, the git protocol and commit footer of section 9: no model names anywhere), the task's report docs/reports/W4.md and the task's text in /home/user/Archive/crawl-of-fame/briefs/. Rules as for every engineer here: compile with tools/dev/jc.sh after every change; every Minecraft run goes through the lock (tools/dev/gametest.sh, tools/crawltest/run.sh take it themselves), one at a time, few and short, in the foreground with a timeout; while you work run only the tests you touch (\"-PtestFilter=*:<class_snake>_<method_snake>\"), and the full set once at the end (CRAWL_GT_TIMEOUT=1700); never run two Gradle or Minecraft processes of your own at once; commit small steps to your local branch; the lead may run a slow speech job in the background (python processes from the scratchpad folder \"voice\"): never stop it. Texts for players only through lang keys; tools/dev/check_names.py must pass.\n\nTHE FINDINGS (JSON; \"lens\" names the reviewer):\n__FINDINGS__\n\n__OPEN__FOR EACH FINDING\n1. Reproduce it: where a game test can show it, write the failing test first; where only a picture can, take it. If it does not reproduce, it is refuted: keep the evidence (the test that passes, the code that shows why).\n2. Fix it at its cause, not at its symptom, and keep the test. If two findings share a cause, fix the cause once.\n3. If a fix would change what the owner asked for or needs a decision (a design question, a trade-off), do not guess: leave it open and say exactly what has to be decided.\n\nTHEN: tools/dev/jc.sh, the full game tests, tools/dev/check_names.py, python3 tools/content/audio/check.py --quiet; rebase on origin/claude/determined-edison-xwiksi and push with git push origin HEAD:claude/determined-edison-xwiksi (never force, never another branch). Append a section \"## Review\" to docs/reports/W4.md: one line per finding: fixed (commit, test) or refuted (why) or open (what must be decided); commit and push it.\n\nRESUMED (the lead, 4.12.): an earlier run of this step was cut off when the container restarted (4.12. around 00:15 UTC; for some lanes it had already stopped once at the weekly usage limit on 30.11.). No process of it survived: no Minecraft run, no build lock holder, no background job, no scratch server. Its commits are on your branch, ahead of the remote branch. Uncommitted changes in your worktree are its own unfinished work, not another engineer's: look at them first (git status, git diff), keep what is right, then go on with what is missing. Rebase onto the remote branch early: the other lanes have pushed a lot since."
const findings = [
 {
  "lens": "elsewhere",
  "title": "While the Closet Keeper can be hit, the crawler gets vanilla Darkness again every second, and at default brightness the whole arena goes black.",
  "where": "src/main/java/net/kasax/crawl/mob/ToyAbilities.java:1090 (closetTick: DARKNESS 50 ticks every 20 ticks for the whole CLOSET_DARK = 240 tick window); same mechanism at :1028 (gloomTick, Night Light Eater); picture /home/user/shots/W4/w4_play_480x270.png tile w4_play_boss_b",
  "what_happens": "The closet door opens and the Keeper comes out. For the next 12 s, the only time it can be lit and hurt, the screen is black: no floor, no walls, no Keeper. Only the HUD and the caption 'Shine the hand lamp on what comes out of it' show. The lamp has to be aimed within a narrow cone (dot 0.85, 12 blocks) at a boss the player cannot see. The Night Light Eater's patch does the same thing in the Under the Bed rooms.",
  "evidence": "The engineer's own w4_play_boss_b frame: the picture below the HUD has a median luminance of 0 and a mean of 18.7 (/tmp/rv4/boss_b.png). Default options in build/run/crawltest/options.txt are gamma:0.5 and darknessEffectScale:1.0. The code refreshes the effect every 20 ticks for as long as s.out is true. The balance sim wins this fight only because it does not need to see.",
  "severity": "wrong"
 },
 {
  "lens": "elsewhere",
  "title": "Play time and bed time look the same in the room: only the underside of each great lamp turns blue.",
  "where": "src/main/java/net/kasax/crawl/world/block/ToyBlocks.java:93 (GREAT_LAMP light 15 at play, 11 at bed); /tmp/rv4/out1/rv_play_look04..06.png against rv_bed_look04..06.png; crop /tmp/rv4/lamp.png",
  "what_happens": "The hour decides whether the toys are quick or asleep and whether the things under the bed come out. In the room, after '/crawl toy hour bed', nothing visibly changes apart from a small blue bottom face on each lamp. The room's light, fog and colour stay the same, so a player who is not reading the HUD strip cannot tell that the things are now out.",
  "evidence": "Mean luminance of the top, middle and bottom thirds, play against bed: look04 37.4/37.4/34.3 against 37.3/37.6/34.7; look05 41.6/31.7/44.2 against 40.8/31.8/44.2; look06 35.8/25.7/30.8 against 35.6/25.7/31.0. That is less than 1 % difference. The dimmer lamp is drowned out because 15 or more lamps light each room.",
  "severity": "wrong"
 },
 {
  "lens": "elsewhere",
  "title": "The studio's spike tape and its hanging stage load are placed in every Toy Chest combat room, under the bed included.",
  "where": "src/main/java/net/kasax/crawl/setpiece/PiecePlacement.java:45 (register(\"toy_chest\", new Set(2, -1, false, false)) enables the dropper: a 3x3 yellow-and-black taped mark with a cross (PieceBlocks.MARK), a load on an iron chain, a stage cleat); /tmp/rv4/out1/rv_play_look07.png, crop /tmp/rv4/tape.png; also /home/user/shots/W4/w4_tour_sheet_b.png tiles w4_look04, w4_look10, w4_look11",
  "what_happens": "On the dusty under-bed boards and the dollhouse carpet there are yellow-and-black taped stage squares with an X, with a brass chandelier on an iron chain above them and a cleat on the wall. This is the same studio dressing that the brief's lesson from Hollowmere Manor names ('spike-tape lanes'). It brings the show's set back into a world that must not look like the show.",
  "evidence": "The engineer's comment on that line says 'chandeliers on cleats (the dollhouse's, hung everywhere in the chest)'. dropper() in PiecePlacement:104-138 always lays MARK tape around the drop spot. The tape and the chained chandelier are visible in my Under the Bed picture and in three of the engineer's own tiles.",
  "severity": "wrong"
 },
 {
  "lens": "elsewhere",
  "title": "The same great lamp, a white tiered shade on a red cord, hangs in grids of 10 to 25 in every room of all three characters and in every arena.",
  "where": "src/main/java/net/kasax/crawl/world/paint/Toy.java:246-249 (restyle keeps GREAT_LAMP in every character), ToyStages.lamps (grid every 8-9 blocks); /tmp/rv4/s2.png (all 12 looks), /tmp/rv4/s1.png (arenas)",
  "what_happens": "The prop that dominates every view is identical in the Playroom, the Dollhouse and Under the Bed. Under the slats it hangs at head height on long red cords, about 20 of them in one view (rv_play_look04, rv_play_look05). The three characters share one lighting rig, so the rooms read as one generated hall in three wallpapers rather than three places, and a nursery ceiling lamp under a bed makes no sense.",
  "evidence": "In my eye-height pictures I count about 20 lamps in rv_play_look04, 12 or more in look05 and 15 or more in look08 to look11. rv_boss1 (closet), rv_boss2 and rv_boss3 (bed) and rv_zone all show the same lamp grid. Toy.restyle keeps GREAT_LAMP unchanged and swaps only star lamps for glow stars or doll lamps.",
  "severity": "rough"
 },
 {
  "lens": "elsewhere",
  "title": "Two boss stages are nearly empty fields: Old Buttons' bed has no bed, and the Keeper's closet door can hardly be seen.",
  "where": "src/main/java/net/kasax/crawl/world/paint/ToyStages.java bed() and closet(); /tmp/rv4/boss3full.png (rv_boss3), /tmp/rv4/out1/rv_boss2.png, /tmp/rv4/out1/rv_boss1.png with crop /tmp/rv4/closetback.png; engineer's w4_card_boss2 in w4_title_cards.png",
  "what_happens": "From the doorway, Old Buttons' arena is about 40 blocks of flat chequered quilt. There is nothing on it except a row of low grey pillow slabs along one wall and the lamp grid, and nothing says 'bed'. The Closet Keeper's arena is a dark hall of empty boards whose double door, the whole idea of the fight, is a 2x2 dark shape at the far back wall.",
  "evidence": "bed() lays only the quilt floor, single-block pillows every 6 blocks at v=3 and four sewing baskets in the corners. closet() places one 2-wide, 2-high door. The pictures show the arenas empty at eye height in my run and in the engineer's title-card run.",
  "severity": "rough"
 },
 {
  "lens": "elsewhere",
  "title": "The zone boss's text retells a famous film plot: the favourite toy whose child grew up and who never forgave it.",
  "where": "tools/content/mob/toychest.py MOBS['sir_gallopwood'] and BOSS_LINES['sir_gallopwood'], lang keys crawloffame.mob.desc.sir_gallopwood and crawloffame.mob.intro.sir_gallopwood; achievement off_his_rocker.desc ('The favourite toy is retired')",
  "what_happens": "The description reads 'The favourite toy of a child who grew up long ago, and he never forgave it.' The intro reads 'He was the favourite once. Then the child grew up.' In a place where toys come alive in a child's room, this is the bitter, outgrown, once-favourite toy of a well-known animated film series. The rule says nothing may name or echo a book, film, game or show.",
  "evidence": "WORLDS.md only gives 'Zone boss: The Favourite. A rocking-horse knight as big as the room'. The backstory of the grown-up child and the grudge was added in the delivery. tools/dev/check_names.py only catches names that were already caught before, which is why it passed.",
  "severity": "wrong"
 },
 {
  "lens": "elsewhere",
  "title": "Sir Gallopwood is not 'as big as the room': he is about the height of Old Buttons and looks small in his arena, and the report does not say the design was changed.",
  "where": "src/main/java/net/kasax/crawl/mob/ToyMobs.java (sir_gallopwood 3.2 x 3.8, old_buttons 1.9 x 3.3); tools/content/mob/toychest.py KINDS scale 1.6; /home/user/shots/W4/w4_cast_lineup_front_side.png bottom row against w4_lineup_buttons",
  "what_happens": "WORLDS.md (binding for the ideas) says the zone boss is 'a rocking-horse knight as big as the room'. In the line-up he takes up about the same part of the picture as Old Buttons. His lance does not read as a lance in the front, side or tell stills (/tmp/rv4/galside.png, /tmp/rv4/galtell.png). In the arena of about 40 blocks he would be a figure under 4 blocks tall.",
  "evidence": "Fit boxes: 3.8 blocks for Gallopwood against 3.3 for a district boss. The engineer's line-up: Gallopwood at 8 blocks and Buttons at 7 come out the same size. The brief says that where a detail of the design does not work, it may be changed only if the report says so; W4.md mentions only the fit check.",
  "severity": "wrong"
 },
 {
  "lens": "elsewhere",
  "title": "The tour sheets show Under the Bed from inside its own ceiling, so the lead sees open sky where the game has a low slatted lid.",
  "where": "tools/crawltest/scripts/tour_w4.txt lines 66-125 (spectator, 'tp @s ~ ~5 ~' or '~6' before the shots); src/main/java/net/kasax/crawl/world/paint/Toy.java:206-212 (lid at walk+5 to +7); /home/user/shots/W4/w4_tour_sheet_b.png tile w4_look04 and w4_tour_sheet_a.png tile w4_boss2",
  "what_happens": "An operator judging the place from /home/user/shots/W4 sees Under the Bed rooms with a violet void above the walls, and the closet arena as an open-air yard. A player actually stands under slats 5 to 7 blocks high (my eye-height rv_play_look04..07 and rv_boss1). The 'unmistakably another world' check cannot be made from these sheets.",
  "evidence": "The camera eye height is walk + 5 (or + 6) + 1.62, which is at or above lid() = walk + min(height, 5/6/7). In spectator mode the camera passes through the slats. My survival-height pictures of the same looks show the slatted lid.",
  "severity": "rough"
 },
 {
  "lens": "breaks",
  "title": "On large floors the Closet Keeper's closet door is built inside the arena's second gate, so either the arena or the stairwell it guards cannot be reached on foot",
  "where": "src/main/java/net/kasax/crawl/world/paint/ToyStages.java:170-187 (closet(): the door sits in row 0 of the back wall's middle; the back wall is the side opposite ctx.mainSide() = doorways.get(0)). Closet arenas are 3x3 at depths 3-9.",
  "what_happens": "Under the Bed arenas whose two gates are on opposite walls get the closet's double door (2 high, full-height collision) plus a bed-frame block in the cells just inside one gate. The door never opens for walking: its collision shape ignores OPEN. When that gate is the way in from the floor, nobody can enter the Keeper's arena. When it is the gate to the stairwell, the stairs stay out of reach even after the Keeper is dead. Either way the player loses the Keeper fight (and his district-boss credit) or one of the large floor's two exits. The engineer's boss and stair tests teleport the crawler inside, so they never walk in.",
  "evidence": "A scratch game test (/tmp/w4rev/.../W4ReviewGameTests.reach) flood-filled walkable cells from the entry over 80 floors (depths 1, 2, 5, 9 x 20 seeds). Depths 1 and 2 were clean. On 8 of the 40 large floors something was cut off, always in the Under the Bed character. In 3 floors the Keeper arena was unreached with only 2 cells, and so were its hand-lamp spot and the stairs behind it (d5 s2, d5 s14, d9 s15). In the 5 others only the STAIRS 1x1 room was unreached (d5 s12, s19, d9 s6, s12, s17). Dump of d5 s2 arena #1, SOUTH gate (reached side): k=0 set_gate, k=1 '64:toy_closet_door 65:toy_closet_door 66:toy_bed_frame', nothing reached beyond. Same picture at d5 s14 EAST gate. Log: /tmp/w4rev/gt2.log ('W4R reach', 'W4R dump').",
  "severity": "breaks play"
 },
 {
  "lens": "breaks",
  "title": "The frozen flag is not saved, so after a chunk reload or restart tucked and sleeping toys come back as moving, targeting monsters, and tucked ones stay immune to damage",
  "where": "src/main/java/net/kasax/crawl/mob/ToyAbilities.java:1420-1443 (load restores tucked/asleep/pieces/out and sets invisibility, never FROZEN); CrawlMonster.addAdditionalSaveData saves only Hidden/Disguised. hours() re-freezes only on a state change (tuck only if !tucked), so nothing restores it.",
  "what_happens": "A crawler leaves a room at play time and comes back after its chunk unloaded, or the server restarts. A 'tucked' thing from under the bed is now visible, unfrozen and chasing its target, but damage() still returns 0 because tucked is true. Until bed time (up to about a minute) it is a monster no blow can hurt. A toy asleep at bed time comes back unfrozen with a target while still snoring. A Patchwork in pieces and the Keeper inside its closet lose their freeze the same way.",
  "evidence": "Scratch test tuckedOverReload saved and loaded via saveWithoutId/load, as the engineer's Patchwork test does, and added the copy to the level. Log: 'tuck: before reload tucked true frozen true invisible true' -> 'after reload tucked true frozen false'; 5 s later 'tucked true invisible false frozen false target true moved 1.54'. Teddy: 'before reload asleep true frozen true' -> 'after reload asleep true frozen false target true'. The engineer's patchworkFallsApartAndResews test reloads the copy but never checks the flag.",
  "severity": "wrong"
 },
 {
  "lens": "breaks",
  "title": "The balance does not meet the bands of docs/BALANCE.md at depths 5 and 9, the report does not flag it, and Sir Gallopwood was never measured",
  "where": "docs/reports/W4.md balance table; rosters/toy_chest.json and mob data; docs/BALANCE.md section 2 (district boss 150-250 %; rooms near the entry 10-50 % in 8-30 s; far rooms 40-90 %)",
  "what_happens": "At depth 5, the bosses that guard the floor cost a dungeon-geared crawler well under half the intended health: the General 81-101 %, Old Buttons 118-140 %, the Closet Keeper 63-79 %, and the Keeper 45-77 % at depth 9. Far (tier 3) rooms at depths 5 and 9 cost 0 % again and again. Rooms near the entry take 62-90 s, some timing out, because tucked things cannot be hit at play time. The report's open point says the reverse: it calls 150-200 % at depth 1 too high, although that is inside the band. The zone boss has no line in the table at all.",
  "evidence": "My own tools/dev/balance.sh run (log /tmp/w4rev/bal.log): 5@toy_chest the_general 81 %, old_buttons 140 %, closet_keeper 63 %; 9@toy_chest closet_keeper 77 %. Rooms at depth 5 were 0 % in 6 of 9 fights; entry rooms took 66.3 / 71.7 / 73.1 s. The engineer's /tmp/w4/bal.log agrees: d5 General 101 %, Old Buttons 118 %; d9 tier-3 rooms 0 %, 0 %; d9 entry room 90.0 s TIMEOUT.",
  "severity": "wrong"
 },
 {
  "lens": "breaks",
  "title": "A train whose room unloads while it runs leaves a frozen engine and wagon standing on the track for good, and a second engine appears on the next throw",
  "where": "src/main/java/net/kasax/crawl/rules/floors/ToyRule.java:353-367 (tick: when getEntity returns null the train is dropped; removeDisplays can only discard loaded entities); throwPoints 296-301 (re-creates a missing engine)",
  "what_happens": "A crawler throws the points and then leaves within the 3-4 s run (relog, death, stairs, or a sole player walking off). The room's chunk unloads with the engine and wagon displays still in it, and they are saved. The engine block never lands at either end. Next visit, two block displays hang mid-track forever, and throwing the points places a fresh engine at the start, so two engines show.",
  "evidence": "Scratch test trainOverUnload threw the points, sent the crawler away and unforced the chunks. Log: 'chunk still loaded false after leaving; running 0; after reload: train displays 2 engine at -1' (-1 = no engine at either end).",
  "severity": "rough"
 },
 {
  "lens": "breaks",
  "title": "While 'hidden in its closet' the Closet Keeper actually stands invisible and unhittable two blocks out in the arena, in front of the door",
  "where": "src/main/java/net/kasax/crawl/mob/ToyAbilities.java:1099-1110 (hide: setPos(door.relative(face, 2))) with ToyStages.java:178-187 (the door's FACING is f.forward(), which points into the room)",
  "what_happens": "Through every light phase (7 s, shorter in later acts), the Keeper's frozen, invisible, damage-immune body occupies the cells in front of the closet, not behind the door as the comment and design say. A crawler walking there bumps into nothing visible, and blows or arrows aimed there land with no effect. When the dark comes, it 'comes out' from where it already stood.",
  "evidence": "Code path: Frame.forward() returns direction(from.opposite()), so it points away from the back wall into the room. hide() moves the Keeper two steps along that facing, while the door cells are the room's first row (the comment at ToyStages:181 says so).",
  "severity": "rough"
 },
 {
  "lens": "breaks",
  "title": "The rule's softening at depths 1 and 2 shrinks the crawler's own reward: the ambush blow on a sleeping toy is 2.1x instead of 2.5x",
  "where": "src/main/java/net/kasax/crawl/mob/ToyAbilities.java:1362 (damage *= 1.5 + bite); ToyRule class comment",
  "what_happens": "At the warm-up depths the floor card says the rule bites softer. But the main thing Bedtime offers the player, sneaking up and landing a heavy first blow, is weaker there than deeper down. Shallow-depth players get a harder version of the rule's reward instead of a gentler rule.",
  "evidence": "bite() = 0.6 / 0.8 at depths 1 / 2 (Places.bite). The multiplier is 1.5 + bite, so 2.1 / 2.3 there against 2.5 from depth 3. RuleCtx.bite is meant to scale what the rule does to the crawler (toy speed, visitors), not the crawler's bonus.",
  "severity": "wrong"
 }
]

phase('Fix')
const fixed = await agent(FIX.replace('__FINDINGS__', JSON.stringify(findings, null, 1)).replace('__OPEN__', ''), { label: "W4 fixes", phase: 'Fix', model: 'opus', effort: 'high', schema: FIXED })
return { findings, fixed }
