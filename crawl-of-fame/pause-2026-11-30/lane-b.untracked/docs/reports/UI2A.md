# UI2A – the HUD in play

Rules in docs/UI.md ("The HUD in a fight", "One sentence, one place", "The show's own card", "The end of a run"), client
options in docs/CONFIG.md. No rule of the game changed; new payloads: `show.ShowCardPayload`, `show.DeathPayload`.

## What exists

- **Compact HUD** (`CrawlerHud.compact`, under 300 GUI rows): tighter block, Hype and the sidekick on one row each (the
  sidekick's line is on the kit now), an all but opaque plate under the name. Option `hudSize` Auto / 100 % / 85 %
  (Auto: 85 % under 300 rows; covers the column, the floor strip and the minimap). Column ≤ a third of the height from
  240 rows up (at 480x270 about 28 %).
- **Power row**: "Power N · par P", par = a whole plain kit of the depth above; red only below three quarters of it;
  "No weapon yet" before the first weapon; no par on floor 1; words on hover in the Gear tab and the inventory panel
  (`PowerHud.explain`); the Gaffer's new line `orientation.arms.power` after the weapon beat (text only until recorded).
- **One sentence, one place** (`ui.ChatLines` + `ChatComponentMixin`): banner lines to the chat's history only, given
  back to the overlay when the banner never showed; no gaps; option `chatAllLines`. In a run: the chat keeps to the left
  two fifths, starts above the status line, at most 4 (small GUI) / 6 rows, below the column, banner, show card and
  caption, steps aside for cards and the Gaffer, paces a burst to one line a second; reported to `Layers` as "chat".
- Room hints (`Floor1Rule.hint`) in the Emcee's banner with their voice; hints on arrival to the history only.
- **Status line** (`ui.StatusLine`): the action bar in a run, above the spell bar.
- **Line-up card**: compact form under 300 rows (one title line, rows of 10, finale on one line).
- **Toasts**: the game's recipe/tutorial toasts dropped in a run, its advancements in the show's stack (`ui.GameToasts`);
  toasts wait while any screen is open; old news (40 s unseen) dropped; earpiece hints, then important news
  (`Toasts.pushImportant`: co-star, role, level), newest first.
- **Show card** (`client.show.ShowCard`): wheel spin (names flash by) and result, Lost Episode clips, the rerun. No
  module sends the game's title packets any more (`grep -rn ClientboundSetTitle src/` is empty).
- **Death screen of a run** (`RunDeathScreen`, `DeathPayload`): Emcee's line, Remains, what is kept, "To the recap";
  the Season Recap on the kit.
- **Couch**: unlocks of one hold in one line (`Emcee.earnedUnlocks`), burst paced in the overlay, chat aside under the
  floor card, "+m:ss couch" beside the clock when it jumps, three seconds between two earpiece hints.
- **Name plates of a pack** (`mob.Plates`): aimed at, hurt by / hit in the last 4 s, elites and bosses, a lone monster.

## Commands

```
python3 tools/crawltest/gen_ui2a_tour.py [--quick]        # scripts/ui2a_tour.txt (seven sizes) or ui2a_quick.txt
tools/crawltest/run.sh tools/crawltest/scripts/ui2a_tour.txt /tmp/ct-ui2a
python3 tools/crawltest/ui2a_sheets.py /tmp/ct-ui2a /home/user/shots/UI2A /tmp/ui2a-before
tools/crawltest/run.sh tools/crawltest/scripts/ui2a_before.txt <out>   # the scenes, for old-next-to-new
tools/crawltest/mp.sh tools/crawltest/scripts/ui2a_couch_host.txt tools/crawltest/scripts/ui2a_couch_guest.txt <out>
```
New hcheck kinds: `plates <n>`, `chatrows <n>`, `novanillatoast`, `rundeath`; hud_layers cases H, I, J.
Game tests: `UiGameTests` (death card, merged unlocks, a room's hint in the banner).

## Checks

RESULTS

## Open points

OPEN
