package mt;

import net.kasax.matest.*;
import net.minecraft.core.BlockPos;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.ChunkPos;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.chunk.*;
import java.util.*;

/** Ores DIM CX CZ R: counts the ores in the chunks around a place (block coordinates, radius in blocks), per chunk and height. */
public class Ores extends M {
    @Override
    public void run(String args) throws Exception {
        String[] a = args.split(" ");
        ServerLevel l = dim(a[0]);
        int x0 = (Integer.parseInt(a[1]) - Integer.parseInt(a[3])) >> 4, x1 = (Integer.parseInt(a[1]) + Integer.parseInt(a[3])) >> 4;
        int z0 = (Integer.parseInt(a[2]) - Integer.parseInt(a[3])) >> 4, z1 = (Integer.parseInt(a[2]) + Integer.parseInt(a[3])) >> 4;
        boolean all = a.length > 4;
        Map<String, int[]> count = new TreeMap<>();       // id -> [n, chunks with it, exposed to air]
        Map<String, TreeMap<Integer, Integer>> byY = new TreeMap<>();
        Map<String, Integer> veins = new TreeMap<>();
        int[] chunks = {0}, best = {0};
        for (int cx = x0; cx <= x1; cx++) {
            for (int cz = z0; cz <= z1; cz++) {
                int fx = cx, fz = cz;
                go(() -> {
                    ChunkAccess c = l.getChunk(fx, fz, net.minecraft.world.level.chunk.status.ChunkStatus.FULL, true);
                    chunks[0]++;
                    Map<String, Integer> here = new HashMap<>();
                    Map<String, List<BlockPos>> pos = new HashMap<>();
                    for (int s = 0; s < c.getSectionsCount(); s++) {
                        LevelChunkSection sec = c.getSection(s);
                        if (sec.hasOnlyAir()) continue;
                        if (!sec.maybeHas(b -> want(b, all))) continue;
                        int by = c.getSectionYFromSectionIndex(s) << 4;
                        for (int y = 0; y < 16; y++) for (int z = 0; z < 16; z++) for (int x = 0; x < 16; x++) {
                            BlockState b = sec.getBlockState(x, y, z);
                            if (!want(b, all)) continue;
                            String i = id(b);
                            here.merge(i, 1, Integer::sum);
                            byY.computeIfAbsent(i, k -> new TreeMap<>()).merge(Math.floorDiv(by + y, 8) * 8, 1, Integer::sum);
                            BlockPos p = new BlockPos((fx << 4) + x, by + y, (fz << 4) + z);
                            pos.computeIfAbsent(i, k -> new ArrayList<>()).add(p);
                            for (var d : net.minecraft.core.Direction.values()) {
                                BlockPos q = p.relative(d);
                                if ((q.getX() >> 4) == fx && (q.getZ() >> 4) == fz && c.getBlockState(q).isAir()) {
                                    count.computeIfAbsent(i, k -> new int[3])[2]++;
                                    break;
                                }
                            }
                        }
                    }
                    here.forEach((k, v) -> {
                        int[] n = count.computeIfAbsent(k, q -> new int[3]);
                        n[0] += v;
                        n[1]++;
                    });
                    // connected groups
                    pos.forEach((k, list) -> {
                        Set<BlockPos> left = new HashSet<>(list);
                        int g = 0;
                        while (!left.isEmpty()) {
                            Deque<BlockPos> q = new ArrayDeque<>();
                            BlockPos f = left.iterator().next();
                            left.remove(f);
                            q.add(f);
                            g++;
                            while (!q.isEmpty()) {
                                BlockPos p = q.poll();
                                for (BlockPos n : BlockPos.betweenClosed(p.offset(-1, -1, -1), p.offset(1, 1, 1))) if (left.remove(n)) q.add(n.immutable());
                            }
                        }
                        veins.merge(k, g, Integer::sum);
                    });
                });
            }
        }
        StringBuilder s = new StringBuilder();
        for (var e : count.entrySet()) {
            int[] n = e.getValue();
            TreeMap<Integer, Integer> y = byY.get(e.getKey());
            int lo = y.firstKey(), hi = y.lastKey() + 7;
            var top = y.entrySet().stream().max(Map.Entry.comparingByValue()).get();
            info("{} {}: {} blocks = {}/chunk, in {} of {} chunks, {} veins/chunk, {} % touch air, y {}..{}, most at y {}..{} ({}/chunk per 8 layers)", a[0], e.getKey(), n[0], String.format("%.1f", n[0] / (double) chunks[0]), n[1], chunks[0],
                    String.format("%.1f", veins.get(e.getKey()) / (double) chunks[0]), n[0] == 0 ? 0 : 100 * n[2] / n[0], lo, hi, top.getKey(), top.getKey() + 7, String.format("%.1f", top.getValue() / (double) chunks[0]));
        }
        info("{} chunks {}..{} / {}..{} scanned, {} kinds", chunks[0], x0, x1, z0, z1, count.size());
    }

    static boolean want(BlockState b, boolean all) {
        String i = id(b);
        if (NEW.contains(i.substring(0, i.indexOf(':')))) return true;
        return all && (i.endsWith("_ore") || i.contains("ancient_debris")) && (i.startsWith("minecraft:") || i.startsWith("techreborn:"));
    }
}
