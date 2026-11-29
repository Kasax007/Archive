# End-Fehler 29.11.2026 – Entwürfe für Fehlerberichte an die Mod-Autoren

Nicht abgeschickt. Der Nutzer entscheidet, ob und wo sie gepostet werden (jeweils der Issue-Tracker, den die
CurseForge-Seite des Mods verlinkt).

## 1. BetterEnd

**Title:** World generation thread hangs forever in `EndTreeHelper.pruneUnsupportedFur` when a fur block cannot be removed (26.3)

**Versions:** BetterEnd 26.302.1 (same code in 26.302.2), BCLib 26.302.1, WorldWeaver 26.302.1, Fabric, Minecraft 26.3.

**What happens:** `pruneUnsupportedFur` repeats its pass `while (changed)`. `dropIfUnsupported` returns `true` after
`BlocksHelper.setWithoutUpdate(level, pos, AIR)` without checking that the block really changed. In 26.3,
`WorldGenRegion.setBlock` into a neighbour chunk that is already FULL ends in `ImposterProtoChunk.setBlockState`,
which returns `null` and writes nothing (`allowWrites` is false for finished chunks, also for chunks loaded from
disk). The same loose fur block is then "removed" in every pass, the loop never ends, and one `Worker-Main` thread
spins forever. The chunks around it never finish, players see chunks that do not load, teleports into the End hang,
and the server cannot stop.

**When it happens:** Vanilla never decorates a chunk next to a FULL chunk. It does happen when partly generated
chunks are not saved and get generated again, for example with Smooth Chunk Save (`disableProtoSave`, default true).

**Stack (jstack, thread at 100 % CPU):**
```
at org.betterx.bclib.blocks.BaseAttachedBlock.canSurvive(BaseAttachedBlock.java:54)
at net.minecraft.world.level.block.state.BlockBehaviour$BlockStateBase.canSurvive(BlockBehaviour.java:1221)
at org.betterx.betterend.world.features.trees.EndTreeHelper.dropIfUnsupported(EndTreeHelper.java:151)
at org.betterx.betterend.world.features.trees.EndTreeHelper.pruneUnsupportedFur(EndTreeHelper.java:136)
at org.betterx.betterend.world.features.trees.LucerniaFeature.place(LucerniaFeature.java:114)
at net.minecraft.world.level.levelgen.placement.FeaturePlacer.place...
at net.minecraft.world.level.chunk.ChunkGenerator.applyBiomeDecoration(ChunkGenerator.java:396)
```

**Suggested fix:** only count a removal when it worked, e.g. return `level.getBlockState(pos).isAir()` after the set
(or the result of `level.setBlock`), and/or cap the number of passes. Callers: LucerniaFeature, TenaneaFeature,
TenaneaBushFeature, BushWithOuterFeature.

**Second, smaller bug: `betterend:surface_vent`.** The placed feature has `minecraft:in_square`, but
`SurfaceVentFeature.place` adds `random.nextInt(16)` to x and z again, and the vents spread about two blocks around
that point. The centre can be 30 blocks from the chunk corner, so the vents read up to two chunks away, and 26.3 logs
"Detected unsafe terrain read during worldgen: reading from chunk [74, 21] while generating chunk [72, 21] (distance:
2, write radius: 1) … currently generating: betterend:surface_vent". Removing `in_square` from the placed feature (or
the extra offset in the feature) fixes it; the number of vents stays the same.

## 2. Smooth Chunk Save

**Title:** `disableProtoSave` (default true) makes partly generated chunks generate again next to finished chunks

**What happens (Minecraft 26.3, smoothchunk-fabric-26.1-4.4):** A partly generated chunk that already got its
features (status `features` to `spawn`) is unloaded without being saved. When it is needed again, it is generated
from scratch while its neighbours are already FULL. Minecraft refuses world generation writes into FULL chunks, so
trees and other features of the regenerated chunk are cut at the chunk border, and the parts that the neighbours'
features had placed into it are lost. With BetterEnd it also caused an endless loop in world generation (see above).

**Suggestion:** default `disableProtoSave` to false, or at least keep chunks that already have features.
