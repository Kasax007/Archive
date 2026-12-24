# Hand-over, lane C, W7 The Sugar Works (24.12., after leg 2)

## What stands (all committed on lane-c, rebased on d76a5f07; NOT pushed yet, nothing of it is on origin)
Everything of the brief is written: place, blocks, art, 12 looks, 4 stages, 13 painted kinds with clips and voices, rule Rush and
Crash (HUD, haze, meters), uniques, two people with quests, rescue, bounty board, 8 achievements, advancement, voice scripts,
41 game tests, sim counters for the bosses, crawltest scripts, draft docs/reports/W7.md (33 lines).
Leg 2 only read all Java of the place against the lessons (no defect found in SugarRule, SugarAbilities, SugarStages, SugarLooks) and
- made Gumdrops real springboards (Philippa promises it): SugarAbilities.springTick, test gumdropIsASpringboard;
- drew own icons for shift_whistle and gold_molar (tools/content/item/own_icons.py, hook in items.unique_variant) and
  clearer 9x9 meter icons (a wrapped sweet, a blue arrow down);
- searched the coined names on the web (Grand Nougat, Doctor Molar, Sugar Fiend, Taffy Puller, the three people): no hits.
jc.sh ok, check_names 0 hits, audio/check.py OK after the rebase (run them again before the push).

NOTHING HAS BEEN SEEN OR TESTED IN THE GAME BEFORE THE RUNS BELOW. Expect failures and ugly spots; that is this leg's work.

## Runs queued (logs /home/user/ref/runs/c/<name>.log)
- gt1: all sugar_game_tests. Every failure is ours: fix it, queue the failing ones again as one filter.
- pics1: scripts/w7_all.txt (tour, play, set, cast in one), pictures in /tmp/w7/out. Lay out with
  `python3 tools/crawltest/gen_w7.py sheet tour|play|cast /tmp/w7/out /home/user/shots/W7` (tour: w7_tour_places, w7_tour_looks;
  play: w7_bosses, w7_rule_in_play; cast: w7_set, w7_lineup, w7_cast_front) and look at every sheet, the odd ones full size.
  Compare with /home/user/shots/W4 and W6. If the script stopped early (timeout 3600 s), read the end of the log and
  queue only the missing part (scripts/w7_play.txt, w7_set.txt, w7_cast.txt).
  Clips: strips <kind>_attack_NN and <kind>_ability_<a>_NN (anim_sheets.py lays them out).
- load1: load.sh 4 5@sugar_works. Mean above 10 ms needs CRAWL_JFR=1 and tools/dev/jfr_top.py.
- bal1: 12 fights sets: each boss (nougat, forewoman, molar, big batch) with three rooms at depths 1, 5, 9. First numbers ever: tune
  mob/data/crawl/mobs/*.json (bands: rooms near 10-50 %, far 40-90 %; district boss 150-250 % in 45-90 s; zone boss one
  and a half times that), then ONE last balance run for the report's table.

## What to check on the pictures (the lessons of the brief)
- no studio pieces (tape, trusses, chandeliers) in rooms; each character its own lamps in sensible numbers; ceilings closed.
- does each stage show at eye height from the doorway what it names (vats and stations; belts, desk, hoppers; a mouth; the vat)?
- measure `tools/crawltest/thirds.py`: w7p_bowl (neutral) against w7p_rush1, w7p_rush4, w7p_crash (same frame), w7p_belts_a/b;
  put the numbers in the report. The haze is SugarHaze (client/rules): if a state changes the frame by under 5 %, make it stronger.
- the HUD at 480x270 (play part runs at gui 4): hud line, two meters, boss bar, floor card text fits.
- the Big Batch must be clearly bigger than the district bosses (measure heights in the line-up; fit boxes in SugarMobs).
- tells readable in the strips; the Taffy Puller's body looked a little like a wrapped skeleton in the preview sheet /tmp/w7/cast1.png.
- crawlers see boss, floor and pieces at default brightness.

## Still open, in order
1. gt1, pics1: fix, look again (one more client script for what changed only).
2. Balance tuning, load numbers.
3. Own runs before the push: sugar_game_tests, tests of touched shared code (setpiece, npc, item unique, places tests: grep the tests that
   list all places, e.g. canteen, rescue, bounty, voice), tools/dev/prod.sh through q.
4. Report W7.md to at most 60 lines: results, balance table beside the bands, numbers of the states, lessons and how each was
   checked, shared changes (list below), open points. Sheets to /home/user/shots/W7.
5. Rebase, jc.sh, check_names, audio check, push HEAD:claude/determined-edison-xwiksi.

## Shared changes (for the report)
Ability, Abilities, Blows, CrawlMonster (field sugar), Kind.Shot.SYRUP, MobShot, MobStats.LOOK_BOUND, MobModule, Kinds; PlanModel,
MobClient, RulesClient, Ambience (one line each); FightMix, Uniques, People, RulesModule, Floor1Rule (hint id); setpiece Kind/PropSets/
PiecePlacement/SearchBlock/BountyBoard skin 6/Rescue skin 7/Fix; CombatLooks, RoomPainters, Shell, Themes, WorldModule, CrackedWallBlock;
BalanceSim.sugarCounter; tools/content/item/items.py (own_icons hook).

## Where things are
rules/floors/SugarRule, mob/SugarAbilities + SugarMobs, world/block/SugarBlocks, world/paint/Sugar + SugarLooks + SugarStages,
world/theme/SugarTheme, client/mob/SugarClient, client/rules/SugarHaze, test/SugarGameTests; art tools/content/world/sugarworks.py,
tools/content/mob/sugarworks.py + sugarworks_anim.py, audio/sugar_sounds.py, rules/sugarworks.py; crawltest gen_w7.py.
Commands: /crawl season set <d> sugar_works; /crawl sugar eat <n> | crash <s> | belts | pose <bits>.
For the open points: all other charms and rings of the mod still share one icon in different metals (own_icons.py is the place to draw).
