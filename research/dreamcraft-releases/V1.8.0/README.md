# Release check V1.8.0: how the parts belong together

V1.8.0 was checked in four runs, all on the client zip that was uploaded (or its content-identical build):

| Run | Content | Result |
| --- | --- | --- |
| 1 (`report-full-run.md`) | everything, server pack with 272 mods | 111 of 114; three FAILs, all explained below |
| 2 (`report-repeat.md`) | the changed and failed groups again | 91 of 92; one FAIL, explained below |
| 3 | update of V1.7.3's world with the corrected test | 6 of 6 |
| 4 (`report.md`) | the uploaded server pack (269 mods, 497.95 MiB): new world, chunks, V1.7.3's world, crafting, rejoin | 63 of 63 |

The FAILs of runs 1 and 2:

- *31 crafting recipes not found*: the test tool did not know the three wrapper recipe types of RFTools (`mcjtylib:copy_components`,
  `rftoolsutility:syringe`, `rftoolsdim:dimlet_cycle_recipe`). Fixed in the tool, 0 not found in run 2.
- *A key with a second binding*: Chunk Loaders 1.3.0 moved its key from F10 to C (a real finding). The pack sets it back to F10; green in run 2.
- *Server crafting without results*: the kernel stopped the test client for lack of memory while pictures were rendered on the same machine. Green in run 4.
- *Blocks of V1.7.3's canary gone* (run 2): forced chunks of the old test world ticked for four seconds before the test froze the ticks.
  The test now compares with what V1.7.3 itself had saved; green in runs 3 and 4.

The baseline files come from: `release.json` run 4 (269 server mods), `registry.json.gz` and `canary.tar.gz` run 1, `keys.json`, `options.txt` and
the two journals run 2.
