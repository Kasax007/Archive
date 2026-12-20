# Server hotfix: Quest Icons 1.3.11 on the community server (20.12.2026)

`QuestIcons-1.3.11-26.3.jar` is Quest Icons 1.3.11+26.3, built from commit 469a4ed (branch 26.3), for the Dreamcraft
community server **before** its CurseForge release. The server fetches it from here itself (the panel cannot take jar
uploads from the session).

- **Why:** Ledger 1.3.25 stopped saving anything after one action of a machine's fake player (it adds an unknown player
  without a name, the database refuses the row, and Ledger retries the same batch for good). From 19.12.2026 22:22 UTC on
  nothing was saved; `/ledger inspect` found nothing new.
- **Fix:** pack fix `ledger_fake_players` (switch in `config/questsicons/pack_options.json`, `"pack_fixes"`): the
  player is added with its name first. Test on the V1.7.2 server pack with fake players
  (`tools/dctest/ledger_check.py` in the modpack repo): switch on 9/9, switch off 5/5 (the failure reproduced).
- **On the server:** this jar in `/mods` (1.3.10 moved to `/alte-mods-vor-ledger-fix`), the switch on.
- **Next modpack update:** Quest Icons 1.3.11 goes to CurseForge with it and the switch into the pack's
  `pack_options.json`; the update then replaces this jar.

SHA-1 `257a6d8ccbae64de7cf1f185839e504ecce1d922`, 1219727 bytes.
