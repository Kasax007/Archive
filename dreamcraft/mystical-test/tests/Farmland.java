package mt;

import net.kasax.matest.*;
import net.minecraft.core.*;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.BlockState;
import java.util.*;

/** Farming for Blockheads' fertilized farmland: what stands on farmland stands on it too, and it grows at least as fast. "off" = the counter-test without the pack's two tag files. */
public class Farmland extends Crops {
    static final String F = "farmingforblockheads:fertilized_farmland_";
    static final String[] KINDS = {"healthy", "healthy_stable", "rich", "rich_stable", "stable"};

    @Override
    public void run(String args) throws Exception {
        boolean off = args.contains("off");
        BlockPos d = new BlockPos(X - 60, Y, Z + 400);
        go(() -> {
            stage(ow(), d.getX() - 4, Y, d.getZ() - 4, d.getX() + 130, Y + 7, d.getZ() + 30, "minecraft:stone");
            for (int x = 0; x <= 126; x += 6) for (int z = 0; z <= 24; z += 6) set(d.offset(x, 6, z), LIGHT);
        });
        ticks(40);
        stands(d.above(), off);
        use(d.offset(6, 1, 0), off);
        grows(d.offset(3, 1, 12), off);
    }

    void stands(BlockPos soil, boolean off) throws Exception {
        go(() -> {
            BlockPos p = soil.above();
            List<BlockState> plants = new ArrayList<>();
            Set<BlockState> onStone = new HashSet<>();
            set(soil, "minecraft:stone");
            for (Block b : BuiltInRegistries.BLOCK) if (can(b.defaultBlockState(), p)) onStone.add(b.defaultBlockState());
            set(soil, "minecraft:farmland[moisture=7]");
            for (Block b : BuiltInRegistries.BLOCK) if (!onStone.contains(b.defaultBlockState()) && can(b.defaultBlockState(), p)) plants.add(b.defaultBlockState());
            Map<String, List<String>> lost = new LinkedHashMap<>();
            for (String k : KINDS) {
                set(soil, F + k + "[moisture=7]");
                for (BlockState s : plants) if (!can(s, p)) lost.computeIfAbsent(BuiltInRegistries.BLOCK.getKey(s.getBlock()).toString(), x -> new ArrayList<>()).add(k);
            }
            check("every plant that stands on farmland stands on the five kinds of fertilized farmland", off != lost.isEmpty(),
                    plants.size() + " plants, " + lost.size() + " cannot stand on it: " + lost.keySet());
            set(soil, "minecraft:stone");
        });
    }

    private boolean can(BlockState s, BlockPos p) {
        try {
            return s.canSurvive(ow(), p);
        } catch (Throwable t) {
            return true;
        }
    }

    void use(BlockPos at, boolean off) throws Exception {
        Bot b = bot("MaOwner");
        tp(b, ow(), at.getX() + 0.5, Y + 1, at.getZ() + 3.5);
        String[] plants = {"minecraft:wheat", "minecraft:pumpkin_stem", "minecraft:melon_stem", "farmersdelight:budding_tomatoes", "mysticalagriculture:iron_crop"};
        String[] fert = {"green", "red", "yellow"};
        StringBuilder o = new StringBuilder();
        int[] gone = {0};
        for (String f : fert) for (String plant : plants) {
            go(() -> {
                clearInv(b.p);
                set(at, "minecraft:farmland[moisture=7]");
                set(at.above(), plant);
            });
            ticks(2);
            go(() -> useOn(b, at.above(), Direction.UP, st("farmingforblockheads:" + f + "_fertilizer", 4)));
            ticks(3);
            go(() -> {
                String is = BuiltInRegistries.BLOCK.getKey(ow().getBlockState(at.above()).getBlock()).toString(), soil = BuiltInRegistries.BLOCK.getKey(ow().getBlockState(at).getBlock()).getPath();
                boolean ok = is.equals(plant) && soil.startsWith("fertilized");
                if (!ok) gone[0]++;
                o.append(f).append(" on ").append(plant).append(": ").append(is).append(" on ").append(soil).append(", ").append(b.p.getMainHandItem().getCount()).append(" left; ");
                set(at.above(), "minecraft:air");
                sweep(ow(), at, 6);
            });
        }
        check("the three fertilizers used on a growing plant leave it standing", off != (gone[0] == 0), gone[0] + " of 15 plants gone: " + o);
    }

    void grows(BlockPos at, boolean off) throws Exception {
        String[] crops = {"minecraft:wheat", "mysticalagriculture:iron_crop"};
        String[] soils = {"minecraft:farmland", F + "healthy", F + "rich", F + "stable"};
        go(() -> {
            for (int c = 0; c < crops.length; c++) for (int s = 0; s < soils.length; s++) for (int n = 0; n < 2; n++) {
                BlockPos m = at.offset((c * soils.length + s) * 12, 0, n * 9);
                for (BlockPos q : BlockPos.betweenClosed(m.offset(-3, 0, -3), m.offset(3, 0, 3))) {
                    set(q.immutable(), soils[s] + "[moisture=7]");
                    set(q.above().immutable(), crops[c]);
                }
            }
        });
        ticks(5);
        double[][] v = new double[crops.length][soils.length];
        go(() -> {
            for (int c = 0; c < crops.length; c++) for (int s = 0; s < soils.length; s++) {
                int plants = 0, stages = 0;
                for (int n = 0; n < 2; n++) {
                    BlockPos m = at.offset((c * soils.length + s) * 12, 1, n * 9);
                    for (BlockPos q0 : BlockPos.betweenClosed(m.offset(-2, 0, -2), m.offset(2, 0, 2))) {
                        BlockPos q = q0.immutable();
                        if (!(ow().getBlockState(q).getBlock() instanceof CropBlock crop)) continue;
                        plants++;
                        int before = crop.getAge(ow().getBlockState(q));
                        for (int i = 0; i < 12; i++) ow().getBlockState(q).randomTick(ow(), q, ow().getRandom());
                        stages += crop.getAge(ow().getBlockState(q)) - before;
                    }
                }
                v[c][s] = plants == 0 ? 0 : stages / (double) plants;
            }
        });
        for (int c = 0; c < crops.length; c++) {
            boolean faster = v[c][1] > 1.4 * v[c][0], same = v[c][2] > 0.75 * v[c][0] && v[c][3] > 0.75 * v[c][0];
            check(crops[c] + " grows faster on healthy farmland and not slower on rich and stable farmland", off ? !faster && !same : faster && same,
                    String.format(Locale.ROOT, "stages in 12 random ticks: farmland %.2f, healthy %.2f, rich %.2f, stable %.2f", v[c][0], v[c][1], v[c][2], v[c][3]));
        }
    }
}
