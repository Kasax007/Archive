package mt;

import net.kasax.matest.*;
import com.blakebr0.mysticalagriculture.api.crop.Crop;
import com.blakebr0.mysticalagriculture.registry.CropRegistry;
import net.minecraft.core.*;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.entity.*;
import net.minecraft.world.level.block.state.BlockState;
import java.util.*;

/** plant | grow | hand | rch | tools | harvester | accel | cans | fert | squat | green | farmland | tramp */
public class Crops extends M {
    static final int X = 200, Y = 230, Z = 400;

    @Override
    public void run(String args) throws Exception {
        for (String s : args.split(" ")) {
            switch (s) {
                case "plant" -> plant();
                case "hand" -> hand();
                case "rch" -> rch();
                case "tools" -> tools();
                case "harvester" -> harvester();
                case "accel" -> accel();
                case "cans" -> cans();
                case "fert" -> fert();
                case "squat" -> squat();
                case "green" -> green();
                case "tramp" -> tramp();
                case "rate" -> rate();
                default -> throw new IllegalArgumentException(s);
            }
        }
    }

    static List<Crop> crops() {
        return CropRegistry.getInstance().getCrops().stream().filter(Crop::isEnabled).sorted(Comparator.comparing(c -> c.getTier().getValue() + c.getName())).toList();
    }

    static String crop(String n) {
        return "mysticalagriculture:" + n + "_crop";
    }

    static int age(ServerLevel l, BlockPos p) {
        BlockState s = l.getBlockState(p);
        return s.getBlock() instanceof CropBlock c ? c.getAge(s) : -1;
    }

    void ripe(BlockPos p) {
        BlockState s = ow().getBlockState(p);
        if (s.getBlock() instanceof CropBlock c) ow().setBlock(p, c.getStateForAge(c.getMaxAge()), 2);
    }

    static final String LIGHT = "minecraft:glowstone";

    /** Every enabled crop: planted with its seeds by right click, grown by random ticks, dug up ripe. */
    void plant() throws Exception {
        List<Crop> cs = on(Crops::crops);
        info("{} crops enabled of {}; {}", cs.size(), on(() -> CropRegistry.getInstance().getCrops().size()), on(() -> {
            Map<Integer, Integer> t = new TreeMap<>();
            for (Crop c : cs) t.merge(c.getTier().getValue(), 1, Integer::sum);
            return "per tier " + t;
        }));
        Bot b = bot("MaOwner");
        int w = 40;
        go(() -> stage(ow(), X - 2, Y, Z - 2, X + 2 * w, Y + 4, Z + 2 * (cs.size() / w + 1), "minecraft:stone"));
        tp(b, ow(), X + 0.5, Y + 2, Z + 0.5);
        List<String> no = new ArrayList<>(), slow = new ArrayList<>(), noT6 = new ArrayList<>(), drops = new ArrayList<>();
        go(() -> {
            RandomSourceCount rs = new RandomSourceCount();
            for (int i = 0; i < cs.size(); i++) {
                Crop c = cs.get(i);
                BlockPos f = new BlockPos(X + 2 * (i % w), Y, Z + 2 * (i / w)), p = f.above();
                set(f, "mysticalagriculture:supremium_farmland[moisture=7]");
                b.p.teleportTo(ow(), p.getX() + 0.5, p.getY() + 1, p.getZ() + 1.5, Set.of(), 0, 0, true);
                b.pump();
                ItemStack seeds = new ItemStack(c.getSeedsItem(), 2);
                InteractionResult r = useOn(b, f, Direction.UP, seeds);
                BlockState s = ow().getBlockState(p);
                if (s.getBlock() != c.getCropBlock() || b.p.getMainHandItem().getCount() != 1) {
                    no.add(c.getName() + " " + r + " " + id(s));
                    continue;
                }
                // without the crux a tier 6 crop must not grow
                Block crux = c.getCruxBlock();
                if (crux != null) {
                    for (int k = 0; k < 400; k++) ow().getBlockState(p).randomTick(ow(), p, ow().getRandom());
                    if (age(ow(), p) != 0) noT6.add(c.getName() + " grows without its crux");
                    ow().setBlock(f.below(), crux.defaultBlockState(), 3);
                }
                ow().setBlock(p.above(2), bs(LIGHT), 3);
                int n = 0;
                while (n < 3000 && age(ow(), p) < 7 && age(ow(), p) >= 0) {
                    ow().getBlockState(p).randomTick(ow(), p, ow().getRandom());
                    n++;
                }
                if (age(ow(), p) != 7) {
                    slow.add(c.getName() + " age " + age(ow(), p) + " light " + ow().getRawBrightness(p, 0));
                    continue;
                }
                rs.n += n;
                rs.k++;
                List<ItemStack> d = Block.getDrops(ow().getBlockState(p), ow(), p, null);
                boolean seed = d.stream().anyMatch(x -> x.is(c.getSeedsItem())), ess = d.stream().anyMatch(x -> x.is(c.getEssenceItem()));
                if (!seed || !ess) drops.add(c.getName() + " " + d);
            }
            info("random ticks from planting to ripe: {} on average", rs.k == 0 ? -1 : rs.n / rs.k);
        });
        check("all enabled crops can be planted with their seeds", no.isEmpty(), (cs.size() - no.size()) + " of " + cs.size() + " " + no);
        check("all enabled crops become ripe", slow.isEmpty(), slow);
        check("tier 6 crops do not grow without their crux", noT6.isEmpty(), noT6);
        check("ripe crops drop their seed and their essence", drops.isEmpty(), drops);
        go(() -> {
            StringBuilder s = new StringBuilder();
            for (Crop c : cs) {
                var ing = c.getCraftingMaterial(srv.registryAccess());
                s.append(c.getTier().getValue()).append(c.getName()).append('=').append(ing == null ? "none" : ing.items().map(h -> id(new ItemStack(h))).limit(2).toList()).append("; ");
            }
            info("materials of the crops: {}", s);
        });
    }

    static class RandomSourceCount {
        long n, k;
    }

    /** Digging up ripe crops 400 times on different farmland: how many seeds and essences? Seeds may never be lost. */
    void hand() throws Exception {
        Bot b = bot("MaOwner");
        BlockPos f = new BlockPos(X, Y, Z + 20), p = f.above();
        go(() -> stage(ow(), X - 3, Y, f.getZ() - 3, X + 3, Y + 3, f.getZ() + 3, "minecraft:stone"));
        tp(b, ow(), X + 1.5, Y, f.getZ() + 1.5);
        String[][] t = {{"minecraft:farmland", "iron"}, {"mysticalagriculture:inferium_farmland", "iron"}, {"mysticalagriculture:tertium_farmland", "iron"}, {"mysticalagriculture:supremium_farmland", "iron"},
                {"minecraft:farmland", "inferium"}, {"mysticalagriculture:inferium_farmland", "inferium"}, {"mysticalagriculture:prudentium_farmland", "inferium"}, {"mysticalagriculture:tertium_farmland", "inferium"}, {"mysticalagriculture:imperium_farmland", "inferium"}, {"mysticalagriculture:supremium_farmland", "inferium"}, {"mysticalagradditions:insanium_farmland", "inferium"},
                {"mysticalagradditions:insanium_farmland", "nether_star"}};
        StringBuilder s = new StringBuilder();
        boolean[] lost = {false};
        for (String[] x : t) {
            go(() -> {
                set(p, "minecraft:air");
                set(f, x[0] + "[moisture=7]");
                sweep(ow(), p, 5);
                clearInv(b.p);
                Map<String, Integer> m = new TreeMap<>();
                int none = 0;
                for (int i = 0; i < 400; i++) {
                    set(p, crop(x[1]) + "[age=7]");
                    dig(b, p, ItemStack.EMPTY);
                    Map<String, Integer> d = lying(ow(), p, 5);
                    if (!d.containsKey("mysticalagriculture:" + x[1] + "_seeds")) none++;
                    d.forEach((k, v) -> m.merge(k, v, Integer::sum));
                    inv(b.p).forEach((k, v) -> m.merge(k, v, Integer::sum));
                    sweep(ow(), p, 5);
                    clearInv(b.p);
                }
                if (none > 0) lost[0] = true;
                s.append(x[1]).append(" on ").append(x[0].replaceAll(".*:", "")).append(": ");
                m.forEach((k, v) -> s.append(k.replaceAll(".*:", "")).append(' ').append(String.format("%.2f", v / 400.0)).append(' '));
                s.append("| ");
            });
        }
        check("digging up a ripe crop always gives the seed back", !lost[0], "average per harvest: " + s);
        // young crop
        go(() -> {
            set(f, "minecraft:farmland[moisture=7]");
            set(p, crop("iron") + "[age=3]");
            dig(b, p, ItemStack.EMPTY);
            info("young iron crop dug up: {} {}", lying(ow(), p, 5), inv(b.p));
        });
    }

    BlockPos field(int dz, int r, String farmland, String crop, int age) throws Exception {
        BlockPos c = new BlockPos(X + 60, Y, Z + dz);
        go(() -> {
            stage(ow(), c.getX() - r - 4, Y, c.getZ() - r - 4, c.getX() + r + 4, Y + 5, c.getZ() + r + 4, "minecraft:stone");
            for (BlockPos p : BlockPos.betweenClosed(c.offset(-r, 0, -r), c.offset(r, 0, r))) {
                set(p, farmland + "[moisture=7]");
                set(p.above(), crop(crop) + "[age=" + age + "]");
            }
        });
        return c;
    }

    int count(BlockPos c, int r, int age) {
        int n = 0;
        for (BlockPos p : BlockPos.betweenClosed(c.offset(-r, 1, -r), c.offset(r, 1, r))) if (age(ow(), p) == age) n++;
        return n;
    }

    int ages(BlockPos c, int r) {
        int n = 0;
        for (BlockPos p : BlockPos.betweenClosed(c.offset(-r, 1, -r), c.offset(r, 1, r))) n += Math.max(0, age(ow(), p));
        return n;
    }

    /** Right Click Harvest of the pack: empty hand, vanilla hoe, scythe, sickle. */
    void rch() throws Exception {
        Bot b = bot("MaOwner");
        BlockPos c = field(20, 2, "mysticalagriculture:inferium_farmland", "iron", 7);
        tp(b, ow(), c.getX() + 0.5, Y + 1, c.getZ() + 3.5);
        go(() -> {
            clearInv(b.p);
            sweep(ow(), c, 8);
            InteractionResult r = useOn(b, c.above(), Direction.UP, ItemStack.EMPTY);
            info("right click on a ripe crop with an empty hand: {}, age now {}, drops {} {}, young plants {}", r, age(ow(), c.above()), lying(ow(), c, 6), inv(b.p), count(c, 2, 0));
            check("right click harvest: crop replanted, essence dropped, no seed lost", age(ow(), c.above()) == 0 && (lying(ow(), c, 6).containsKey("mysticalagriculture:iron_essence") || inv(b.p).containsKey("mysticalagriculture:iron_essence")), lying(ow(), c, 6) + " " + inv(b.p));
        });
        for (String tool : new String[]{"minecraft:diamond_hoe", "mysticalagriculture:diamond_scythe", "mysticalagriculture:supremium_scythe", "mysticalagriculture:diamond_sickle"}) {
            BlockPos d = field(20, 5, "mysticalagriculture:inferium_farmland", "iron", 7);
            tp(b, ow(), d.getX() + 0.5, Y + 1, d.getZ() + 1.5);
            go(() -> {
                clearInv(b.p);
                sweep(ow(), d, 10);
                InteractionResult r = useOn(b, d.above(), Direction.UP, st(tool));
                Map<String, Integer> m = new TreeMap<>(lying(ow(), d, 10));
                inv(b.p).forEach((k, v) -> m.merge(k, v, Integer::sum));
                info("right click with {}: {}, replanted {} of 121, still ripe {}, air {}, got {}", tool, r, count(d, 5, 0), count(d, 5, 7), count(d, 5, -1), m);
            });
            go(() -> {
                sweep(ow(), d, 10);
                for (BlockPos p : BlockPos.betweenClosed(d.offset(-5, 1, -5), d.offset(5, 1, 5))) set(p.immutable(), crop("iron") + "[age=7]");
                clearInv(b.p);
                sneak(b, true);
                InteractionResult r = useOn(b, d.above(), Direction.UP, st(tool));
                sneak(b, false);
                Map<String, Integer> m = new TreeMap<>(lying(ow(), d, 10));
                inv(b.p).forEach((k, v) -> m.merge(k, v, Integer::sum));
                info("SNEAKING right click with {}: {}, replanted {} of 121, still ripe {}, air {}, got {}", tool, r, count(d, 5, 0), count(d, 5, 7), count(d, 5, -1), m);
            });
            // the plant in the middle is not ripe yet / the farmland beside the field: does the tool's own area work there?
            for (int age : new int[]{3, -1}) for (boolean sneak : new boolean[]{false, true}) go(() -> {
                sweep(ow(), d, 10);
                for (BlockPos p : BlockPos.betweenClosed(d.offset(-5, 1, -5), d.offset(5, 1, 5))) set(p.immutable(), crop("iron") + "[age=7]");
                set(d.above(), age < 0 ? "minecraft:air" : crop("iron") + "[age=" + age + "]");
                clearInv(b.p);
                sneak(b, sneak);
                InteractionResult r = useOn(b, age < 0 ? d : d.above(), Direction.UP, st(tool));
                sneak(b, false);
                info("{} right click with {} on {}: {}, still ripe {} of 120", sneak ? "SNEAKING" : "normal", tool, age < 0 ? "the bare farmland in the middle" : "an unripe plant in the middle", r.getClass().getSimpleName(), count(d, 5, 7));
            });
            go(() -> {
                sweep(ow(), d, 10);
                for (BlockPos p : BlockPos.betweenClosed(d.offset(-5, 1, -5), d.offset(5, 1, 5))) set(p.immutable(), crop("iron") + "[age=7]");
                clearInv(b.p);
                dig(b, d.above(), st(tool));
                Map<String, Integer> m = new TreeMap<>(lying(ow(), d, 10));
                inv(b.p).forEach((k, v) -> m.merge(k, v, Integer::sum));
                info("left click (break) with {}: air {}, still ripe {}, got {}", tool, count(d, 5, -1), count(d, 5, 7), m);
            });
        }
    }

    /** Really crouching: other mods ask for the pose, not for the key. */
    static void sneak(Bot b, boolean on) {
        b.p.setShiftKeyDown(on);
        b.p.setPose(on ? net.minecraft.world.entity.Pose.CROUCHING : net.minecraft.world.entity.Pose.STANDING);
    }

    void tools() throws Exception {
    }

    /** The mod's harvester: 5 fields, tiers of upgrades, seeds and essence counted. */
    void harvester() throws Exception {
        Bot b = bot("MaOwner");
        String[] up = {null, "inferium", "supremium", "awakened_supremium"};
        int[] rg = {1, 2, 6, 7};
        for (int i = 0; i < up.length; i++) {
            int r = rg[i], ii = i;
            BlockPos c = field(60, 7, "mysticalagriculture:inferium_farmland", "iron", 7);
            BlockPos h = c.offset(0, 1, r + 1);
            ticks(10);
            go(() -> {
                // once more: where the harvester of the round before stood it was dark for a moment and the crop fell off
                for (BlockPos p : BlockPos.betweenClosed(c.offset(-7, 1, -7), c.offset(7, 1, 7))) if (age(ow(), p) != 7) set(p.immutable(), crop("iron") + "[age=7]");
                sweep(ow(), c, 14);
                if (r < 7) for (BlockPos p : BlockPos.betweenClosed(c.offset(-7, 1, r + 1), c.offset(7, 1, 7))) set(p.immutable(), "minecraft:air");
                set(h, "mysticalagriculture:harvester[facing=north]");
                if (up[ii] != null) ((com.blakebr0.mysticalagriculture.api.machine.IUpgradeableMachine) be(ow(), h)).getUpgradeInventory().setStack(st("mysticalagriculture:" + up[ii] + "_upgrade"));
                if (ii == 1) {   // a hopper under the machine leads into a chest
                    set(h.below(2), "minecraft:chest");
                    set(h.below(), "minecraft:hopper[facing=down]");
                }
            });
            ticks(3);
            go(() -> maSetEnergy(be(ow(), h), 80000));
            int area = (2 * r + 1) * (2 * r + 1);
            long t0 = MaTest.tick;
            int e0 = on(() -> maEnergy(be(ow(), h)));
            long[] use = new long[3];   // used, last value, refills
            use[1] = e0;
            long t = until(up[i] == null ? 1100 : 2600, () -> {
                int n = 0, now = maEnergy(be(ow(), h));
                use[0] += use[1] - now;
                use[1] = now;
                if (now < 8000 && up[ii] != null) {   // like a cable: never empty
                    maSetEnergy(be(ow(), h), maMax(be(ow(), h)));
                    use[1] = maEnergy(be(ow(), h));
                    use[2]++;
                }
                for (BlockPos p : BlockPos.betweenClosed(c.offset(-r, 1, -r), c.offset(r, 1, r))) if (age(ow(), p) == 7) n++;
                return n == 0;
            });
            go(() -> {
                Map<String, Integer> m = new TreeMap<>();
                for (ItemStack s : ((com.blakebr0.cucumber.tileentity.BaseInventoryTileEntity) be(ow(), h)).getInventory().getStacks()) if (!s.isEmpty()) m.merge(id(s), s.getCount(), Integer::sum);
                Map<String, Integer> below = new TreeMap<>();
                if (ii == 1) for (BlockPos q : List.of(h.below(), h.below(2))) if (be(ow(), q) instanceof net.minecraft.world.Container ct) for (int j = 0; j < ct.getContainerSize(); j++) if (!ct.getItem(j).isEmpty()) {
                    below.merge(id(ct.getItem(j)), ct.getItem(j).getCount(), Integer::sum);
                    m.merge(id(ct.getItem(j)), ct.getItem(j).getCount(), Integer::sum);
                }
                if (ii == 1) check("a hopper under the harvester takes the harvest", below.getOrDefault("mysticalagriculture:iron_essence", 0) > 0, below);
                lying(ow(), c, 14).forEach((k, v) -> m.merge(k, v, Integer::sum));
                int young = 0, rest = 0;
                for (BlockPos p : BlockPos.betweenClosed(c.offset(-r, 1, -r), c.offset(r, 1, r))) {
                    if (age(ow(), p) >= 0 && age(ow(), p) < 7) young++;
                    if (age(ow(), p) == 7) rest++;
                    if (age(ow(), p) < 0) info("no crop any more at {}: {}, soil {}, creatures near {}", p.toShortString(), id(ow().getBlockState(p)), id(ow().getBlockState(p.below())), ow().getEntitiesOfClass(net.minecraft.world.entity.LivingEntity.class, new net.minecraft.world.phys.AABB(p.immutable()).inflate(24)).stream().map(e -> e.getType().toShortString()).toList());
                }
                check("harvester " + up[ii] + ": harvests its " + area + " crops, replants them, essence in the machine", rest == 0 && young == area && m.getOrDefault("mysticalagriculture:iron_essence", 0) >= area, "after " + (t < 0 ? "more than " + (MaTest.tick - t0) : "" + t) + " ticks: still ripe " + rest + ", replanted " + young + ", collected " + m + ", of it on the ground " + lying(ow(), c, 14) + ", energy used " + use[0] + " (" + use[0] / Math.max(1, area - rest) + " per crop, buffer " + maMax(be(ow(), h)) + ")");
            });
        }
    }

    /** Growth with 0, 1, 4 and 12 accelerators under the farmland, measured in real ticks (tick sprint). */
    void accel() throws Exception {
        int z = Z + 100;
        int[] n = {0, 1, 2, 4, 12};
        String[] kind = {"inferium", "supremium"};
        go(() -> stage(ow(), X - 2, Y - 14, z - 2, X + 40, Y + 4, z + 20, "minecraft:stone"));
        go(() -> {
            for (int i = 0; i < n.length; i++) for (int k = 0; k < 10; k++) {
                BlockPos f = new BlockPos(X + 3 * i, Y, z + k);
                set(f, "mysticalagriculture:inferium_farmland[moisture=7]");
                set(f.above(), crop("iron") + "[age=0]");
                set(f.above(4), LIGHT);
                for (int a = 0; a < n[i]; a++) set(f.below(1 + a), "mysticalagriculture:inferium_growth_accelerator");
            }
        });
        // range: four accelerators 10 to 13 blocks below the farmland (inferium reaches 9, supremium 45), and four supremium ones close by
        String[][] far = {{"inferium", "10"}, {"supremium", "10"}, {"supremium", "1"}, {"supremium", "38"}};
        go(() -> {
            stage(ow(), X + 18, Y - 44, z - 2, X + 32, Y - 14, z + 12, "minecraft:stone");
            for (int i = 0; i < far.length; i++) for (int k = 0; k < 10; k++) {
                BlockPos f = new BlockPos(X + 20 + 3 * i, Y, z + k);
                set(f, "mysticalagriculture:inferium_farmland[moisture=7]");
                set(f.above(), crop("iron") + "[age=0]");
                set(f.above(4), LIGHT);
                for (int a = 0; a < 4; a++) set(f.below(Integer.parseInt(far[i][1]) + a), "mysticalagriculture:" + far[i][0] + "_growth_accelerator");
            }
        });
        int[][] far1 = new int[far.length][3];
        String sprint = cmd("tick sprint 12000");
        long t0 = MaTest.tick;
        long[] done = new long[n.length];
        int[] at = new int[n.length];
        for (int step = 0; step < 60; step++) {
            ticks(200);
            go(() -> {
                for (int i = 0; i < n.length; i++) {
                    int r = 0;
                    for (int k = 0; k < 10; k++) if (age(ow(), new BlockPos(X + 3 * i, Y + 1, z + k)) == 7) r++;
                    at[i] = r;
                    if (r >= 5 && done[i] == 0) done[i] = MaTest.tick - t0;
                }
                for (int i = 0; i < far.length; i++) {
                    int st = 0, r = 0;
                    for (int k = 0; k < 10; k++) {
                        int ag = age(ow(), new BlockPos(X + 20 + 3 * i, Y + 1, z + k));
                        st += Math.max(0, ag);
                        if (ag == 7) r++;
                    }
                    if (MaTest.tick - t0 <= 2100) far1[i][0] = st;
                    far1[i][1] = r;
                    if (r >= 5 && far1[i][2] == 0) far1[i][2] = (int) (MaTest.tick - t0);
                }
            });
        }
        StringBuilder s = new StringBuilder();
        for (int i = 0; i < n.length; i++) s.append(n[i]).append(" accelerators: half ripe after ").append(done[i] == 0 ? ">" + (MaTest.tick - t0) : "" + done[i]).append(" ticks, ripe at the end ").append(at[i]).append("/10; ");
        StringBuilder fs = new StringBuilder();
        for (int i = 0; i < far.length; i++) fs.append("4 ").append(far[i][0]).append(" accelerators from ").append(far[i][1]).append(" blocks below: ").append(far1[i][0]).append(" of 70 stages after 2000 ticks, half ripe after ").append(far1[i][2] == 0 ? "never" : "" + far1[i][2]).append(", ripe at the end ").append(far1[i][1]).append("/10; ");
        info("range of the accelerators: {}", fs);
        check("growth accelerators work", done[4] > 0 && done[3] > 0 && (done[0] == 0 || done[0] > done[4]), "sprint: " + sprint + "; " + s);
    }

    /** Watering cans: right clicks and the switched-on can. */
    void cans() throws Exception {
        Bot b = bot("MaOwner");
        String[] cans = {"mysticalagriculture:watering_can", "mysticalagriculture:inferium_watering_can", "mysticalagriculture:prudentium_watering_can", "mysticalagriculture:tertium_watering_can", "mysticalagriculture:imperium_watering_can", "mysticalagriculture:supremium_watering_can", "mysticalagriculture:awakened_supremium_watering_can"};
        StringBuilder s = new StringBuilder();
        for (String can : cans) {
            BlockPos c = field(140, 7, "mysticalagriculture:inferium_farmland", "iron", 0);
            // the player looks down on the middle of the field
            go(() -> {
                b.p.setYRot(0);
                b.p.setXRot(80);
                b.p.teleportTo(ow(), c.getX() + 0.5, Y + 1, c.getZ() + 0.5, Set.of(), 0, 80, true);
                b.pump();
                clearInv(b.p);
                ItemStack x = st(can);
                call0(x);
                b.p.setItemInHand(InteractionHand.MAIN_HAND, x);
            });
            // fill it at a water source like a player: standing before it
            String filled = on(() -> {
                BlockPos w = c.offset(0, 2, 2);
                ow().setBlock(w, Blocks.WATER.defaultBlockState(), 2 | 16);
                b.p.teleportTo(ow(), c.getX() + 0.5, Y + 1, c.getZ() + 0.5, Set.of(), 0, 0, true);
                b.pump();
                InteractionResult r = b.p.gameMode.useItem(b.p, ow(), b.p.getMainHandItem(), InteractionHand.MAIN_HAND);
                ow().setBlock(w, Blocks.AIR.defaultBlockState(), 2 | 16);
                b.p.teleportTo(ow(), c.getX() + 0.5, Y + 1, c.getZ() + 0.5, Set.of(), 0, 80, true);
                b.pump();
                return r + " " + b.p.getMainHandItem().getComponentsPatch();
            });
            for (int i = 0; i < 20; i++) {
                go(() -> {
                    useOnHeld(b, c, Direction.UP);
                });
                ticks(6);
            }
            int grown = on(() -> ages(c, 7)), touched = on(() -> 225 - count(c, 7, 0));
            s.append(can.substring(20)).append(": ").append(grown).append(" stages on ").append(touched).append(" crops with 20 clicks; ");
            if (can.endsWith("tertium_watering_can") || s.length() < 200) info("{} filled: {}", can, filled);
        }
        {   // ordinary wheat
            BlockPos c = field(140, 7, "mysticalagriculture:inferium_farmland", "iron", 0);
            go(() -> {
                for (BlockPos q : BlockPos.betweenClosed(c.offset(-1, 0, -1), c.offset(1, 0, 1))) {
                    set(q, "minecraft:farmland[moisture=7]");
                    set(q.above(), "minecraft:wheat[age=0]");
                }
                b.p.teleportTo(ow(), c.getX() + 0.5, Y + 1, c.getZ() + 0.5, Set.of(), 0, 80, true);
                b.pump();
                b.p.setItemInHand(InteractionHand.MAIN_HAND, full("mysticalagriculture:watering_can"));
            });
            for (int i = 0; i < 20; i++) {
                go(() -> useOnHeld(b, c, Direction.UP));
                ticks(6);
            }
            s.append("basic can on 9 wheat, 20 clicks: ages ").append(on(() -> {
                StringBuilder w = new StringBuilder();
                for (BlockPos q : BlockPos.betweenClosed(c.offset(-1, 1, -1), c.offset(1, 1, 1))) w.append(ow().getBlockState(q).getBlock() instanceof CropBlock cb ? "" + cb.getAge(ow().getBlockState(q)) : "x");
                return w;
            }));
        }
        s.append("; can after 20 uses: ").append(on(() -> "" + b.p.getMainHandItem().getComponentsPatch()));
        // a tier 6 crop on its crux
        {
            BlockPos c = field(140, 7, "mysticalagradditions:insanium_farmland", "iron", 0);
            go(() -> {
                set(c.below(), "mysticalagradditions:nether_star_crux");
                set(c.above(), crop("nether_star") + "[age=0]");
                b.p.teleportTo(ow(), c.getX() + 0.5, Y + 1, c.getZ() + 1.5, Set.of(), 0, 80, true);
                b.pump();
                b.p.setItemInHand(InteractionHand.MAIN_HAND, full("mysticalagriculture:supremium_watering_can"));
            });
            for (int i = 0; i < 60; i++) {
                go(() -> useOnHeld(b, c, Direction.UP));
                ticks(6);
            }
            info("supremium can on a nether star crop with its crux, 60 clicks: age {}; iron crops around it {} stages", on(() -> age(ow(), c.above())), on(() -> ages(c, 5)));
        }
        check("watering cans make the crops grow", !s.toString().contains(": 0 stages"), s);
        // switched on
        BlockPos c = field(140, 7, "mysticalagriculture:inferium_farmland", "iron", 0);
        go(() -> {
            ItemStack x = full("mysticalagriculture:awakened_supremium_watering_can");
            b.p.setItemInHand(InteractionHand.MAIN_HAND, x);
            com.blakebr0.mysticalagriculture.item.EssenceWateringCanItem.setActive(x, true);
            b.p.teleportTo(ow(), c.getX() + 0.5, Y + 1, c.getZ() + 0.5, Set.of(), 0, 80, true);
            b.pump();
        });
        ticks(200);
        check("switched-on watering can (awakened supremium) waters by itself", on(() -> ages(c, 7)) > 0, on(() -> ages(c, 7)) + " stages after 200 ticks, holding " + on(() -> b.p.getMainHandItem().toString()));
        go(() -> clearInv(b.p));
    }

    /** Inferium essences per minute of a player who holds the can on a field as big as the can's area and harvests what is ripe. */
    void rate() throws Exception {
        Bot b = bot("MaOwner");
        String A = "mysticalagriculture:";
        Object[][] r = {{"", 1, "minecraft:farmland"}, {A + "watering_can", 1, "minecraft:farmland"}, {A + "prudentium_watering_can", 2, A + "prudentium_farmland"},
                {A + "tertium_watering_can", 3, A + "tertium_farmland"}, {A + "supremium_watering_can", 5, A + "supremium_farmland"}};
        StringBuilder s = new StringBuilder();
        String sprint = cmd("tick sprint 9000");
        for (Object[] x : r) {
            int rad = (int) x[1];
            BlockPos c = field(140, 7, (String) x[2], "inferium", 0);
            go(() -> {
                clearInv(b.p);
                b.p.teleportTo(ow(), c.getX() + 0.5, Y + 1, c.getZ() + 0.5, Set.of(), 0, 80, true);
                b.pump();
                if (!((String) x[0]).isEmpty()) b.p.setItemInHand(InteractionHand.MAIN_HAND, full((String) x[0]));
            });
            int[] got = new int[3];
            long t0 = MaTest.tick;
            while (MaTest.tick - t0 < 1200) {
                go(() -> {
                    if (!((String) x[0]).isEmpty()) useOnHeld(b, c, Direction.UP);
                    for (BlockPos p : BlockPos.betweenClosed(c.offset(-rad, 1, -rad), c.offset(rad, 1, rad))) {
                        BlockState st = ow().getBlockState(p);
                        if (age(ow(), p) != 7) continue;
                        got[2]++;
                        for (ItemStack d : Block.getDrops(st, ow(), p, null, b.p, ItemStack.EMPTY)) got[id(d).endsWith("_seeds") ? 1 : 0] += d.getCount();
                        ow().setBlock(p, ((CropBlock) st.getBlock()).getStateForAge(0), 2);
                    }
                });
                ticks(5);
            }
            long t = MaTest.tick - t0;
            s.append(String.format(Locale.ROOT, "%s on %d plants (%s): %d harvests, %d essences, %d seeds in %d ticks = %.0f essences per minute; ", ((String) x[0]).isEmpty() ? "no can" : id(b.p.getMainHandItem()), (2 * rad + 1) * (2 * rad + 1), x[2], got[2], got[0], got[1], t, got[0] * 1200.0 / t));
        }
        cmd("tick sprint stop");
        info("inferium per minute, can held all the time (sprint: {}): {}", sprint, s);
        go(() -> clearInv(b.p));
    }

    static ItemStack full(String can) {
        ItemStack x = st(can);
        com.blakebr0.cucumber.item.BaseWateringCanItem.setFilled(x, true);
        return x;
    }

    static void call0(ItemStack x) {
    }

    InteractionResult useOnHeld(Bot b, BlockPos pos, Direction face) {
        return useOn(b, pos, face, b.p.getMainHandItem());
    }

    void fert() throws Exception {
        Bot b = bot("MaOwner");
        BlockPos f = new BlockPos(X, Y, Z + 180);
        go(() -> stage(ow(), X - 3, Y - 1, f.getZ() - 3, X + 8, Y + 4, f.getZ() + 3, "minecraft:stone"));
        tp(b, ow(), X + 1.5, Y + 1, f.getZ() + 1.5);
        String[] items = {"minecraft:bone_meal", "mysticalagriculture:fertilized_essence", "mysticalagriculture:mystical_fertilizer"};
        String[] crop = {"inferium", "diamond", "nether_star"};
        StringBuilder s = new StringBuilder();
        for (String it : items) for (String c : crop) {
            go(() -> {
                set(f.below(), c.equals("nether_star") ? "mysticalagradditions:nether_star_crux" : "minecraft:stone");
                set(f, "mysticalagriculture:supremium_farmland[moisture=7]");
                set(f.above(), crop(c) + "[age=0]");
                ItemStack x = st(it, 64);
                int n = 0;
                b.p.setItemInHand(InteractionHand.MAIN_HAND, x);
                while (n < 10 && age(ow(), f.above()) < 7) {
                    useOnHeld(b, f.above(), Direction.UP);
                    n++;
                }
                s.append(it.replaceAll(".*:", "")).append(" on ").append(c).append(": age ").append(age(ow(), f.above())).append(" after ").append(n).append(" uses, ").append(64 - b.p.getMainHandItem().getCount()).append(" used up; ");
            });
        }
        go(() -> {   // ordinary plants
            for (String it : items) for (String pl : new String[]{"minecraft:oak_sapling", "minecraft:wheat[age=0]", "minecraft:carrots[age=0]"}) {
                set(f.below(), "minecraft:dirt");
                set(f, pl.contains("sapling") ? "minecraft:grass_block" : "minecraft:farmland[moisture=7]");
                set(f.above(), pl);
                b.p.setItemInHand(InteractionHand.MAIN_HAND, st(it, 8));
                useOnHeld(b, f.above(), Direction.UP);
                s.append("one ").append(it.replaceAll(".*:", "")).append(" on ").append(pl).append(": ").append(ow().getBlockState(f.above()).toString().replace("Block{", "").replace("}", "")).append(", ").append(8 - b.p.getMainHandItem().getCount()).append(" used; ");
            }
            for (BlockPos q : BlockPos.betweenClosed(f.offset(-3, 1, -3), f.offset(3, 12, 3))) ow().setBlock(q, Blocks.AIR.defaultBlockState(), 2);
        });
        info("fertilizers: {}", s);
        check("mystical fertilizer ripens a crop at once", s.toString().contains("mystical_fertilizer on diamond: age 7 after 1 uses"), "see above");
        check("bone meal is not wasted on the crops", !s.toString().matches(".*bone_meal on inferium: age 0 after 10 uses, 10 used up.*"), "see above");
        go(() -> clearInv(b.p));
    }

    void squat() throws Exception {
        Bot b = bot("MaOwner");
        StringBuilder s = new StringBuilder();
        for (String crop : new String[]{"iron", "netherite", "nether_star"}) {
            BlockPos c = field(220, 4, "mysticalagriculture:inferium_farmland", crop, 0);
            tp(b, ow(), c.getX() + 0.5, Y + 1, c.getZ() + 0.5);
            ticks(5);
            int[] a = new int[4];
            for (int i = 0; i < 12; i++) {
                go(() -> b.p.setShiftKeyDown(true));
                ticks(3);
                go(() -> b.p.setShiftKeyDown(false));
                ticks(3);
                if (i % 3 == 2) a[i / 3] = on(() -> ages(c, 4));
            }
            s.append(crop).append(": growth stages of 81 crops after 3/6/9/12 sneaks ").append(Arrays.toString(a)).append(" of 567, ripe ").append(on(() -> count(c, 4, 7))).append("; ");
        }
        check("sneaking (Squat Grow) does not grow the crops", s.toString().contains("[0, 0, 0, 0]"), s);
    }

    /** Tech Reborn greenhouse controller with a 9x9 field of crops: grows, harvests, puts everything out. */
    void green() throws Exception {
        int z = Z + 260;
        BlockPos g = new BlockPos(X + 20, Y + 1, z);
        go(() -> {
            stage(ow(), X, Y, z - 8, X + 30, Y + 8, z + 8, "minecraft:stone");
            set(g, "techreborn:greenhouse_controller[facing=east]");
            BlockPos m = g.west(5);
            for (BlockPos p : BlockPos.betweenClosed(m.offset(-4, -1, -4), m.offset(4, -1, 4))) {
                set(p.immutable(), "mysticalagriculture:inferium_farmland[moisture=7]");
                set(p.above().immutable(), crop("iron") + "[age=6]");
            }
            // the lamps of the multiblock (3x3, three blocks above)
            for (int i = 0; i < 3; i++) for (int j = -1; j < 2; j++) {
                BlockPos l = g.offset(-(i * 3 + 2), 3, j * 3);
                set(l, "techreborn:lamp_incandescent[facing=down]");
            }
        });
        for (int i = 0; i < 40; i++) {
            go(() -> {
                setAnyEnergy(be(ow(), g), 1000000);
                BlockPos m = g.west(5);
                for (BlockPos p : BlockPos.betweenClosed(m.offset(-4, 2, -4), m.offset(4, 2, 4))) if (be(ow(), p) != null) setAnyEnergy(be(ow(), p), 100000);
            });
            ticks(50);
        }
        go(() -> {
            BlockPos m = g.west(5);
            Map<String, Integer> out = new TreeMap<>();
            net.minecraft.world.Container c = (net.minecraft.world.Container) get(be(ow(), g), "inventory");
            for (int i = 0; i < c.getContainerSize(); i++) if (!c.getItem(i).isEmpty()) out.merge(id(c.getItem(i)), c.getItem(i).getCount(), Integer::sum);
            int plants = 0, a = 0;
            for (BlockPos p : BlockPos.betweenClosed(m.offset(-4, 0, -4), m.offset(4, 0, 4))) {
                if (age(ow(), p) >= 0) plants++;
                a += Math.max(0, age(ow(), p));
            }
            check("Tech Reborn greenhouse grows and harvests the crops", out.getOrDefault("mysticalagriculture:iron_essence", 0) > 0 && plants == 81, "after 2000 ticks: output " + out + ", plants " + plants + " of 81, stages " + a + " of 567, boost " + get(be(ow(), g), "growthBoost") + ", energy " + anyEnergy(be(ow(), g)));
        });
    }

    void tramp() throws Exception {
        Bot b = bot("MaOwner");
        BlockPos f = new BlockPos(X, Y, Z + 300);
        go(() -> {
            stage(ow(), X - 3, Y, f.getZ() - 3, X + 3, Y + 12, f.getZ() + 3, "minecraft:stone");
            for (BlockPos p : BlockPos.betweenClosed(f.offset(-3, 0, -3), f.offset(3, 0, 3))) set(p.immutable(), "mysticalagriculture:inferium_farmland[moisture=7]");
        });
        for (int i = 0; i < 10; i++) {
            go(() -> f0(b, f));
            ticks(1);
        }
        int n = on(() -> {
            int k = 0;
            for (BlockPos p : BlockPos.betweenClosed(f.offset(-3, 0, -3), f.offset(3, 0, 3))) if (id(ow().getBlockState(p)).contains("inferium_farmland")) k++;
            return k;
        });
        check("falling on essence farmland does not destroy it", n == 49, n + " of 49 left");
        go(() -> {
            set(f, "mysticalagriculture:supremium_farmland[moisture=7]");
            set(f.above(), "minecraft:stone");
            set(f.offset(2, 0, 0), "mysticalagriculture:supremium_farmland[moisture=7]");
            set(f.offset(2, 1, 0), "mysticalagriculture:harvester[facing=north]");
            set(f.offset(-2, 0, 0), "mysticalagriculture:supremium_farmland[moisture=7]");
            set(f.offset(-2, 1, 0), "mysticalagriculture:essence_vessel");
        });
        ticks(5);
        info("supremium farmland with a block on top becomes: under stone {}, under a harvester {}, under an essence vessel {}", on(() -> id(ow().getBlockState(f))), on(() -> id(ow().getBlockState(f.offset(2, 0, 0)))), on(() -> id(ow().getBlockState(f.offset(-2, 0, 0)))));
        go(() -> {
            for (int x = -2; x <= 2; x += 2) set(f.offset(x, 1, 0), "minecraft:air");
        });
        int dry = on(() -> {
            int k = 0;
            for (BlockPos p : BlockPos.betweenClosed(f.offset(-3, 0, -3), f.offset(3, 0, 3))) {
                BlockPos q = p.immutable();
                set(q, "mysticalagriculture:inferium_farmland[moisture=0]");
                for (int i = 0; i < 60; i++) ow().getBlockState(q).randomTick(ow(), q, ow().getRandom());
                if (id(ow().getBlockState(q)).contains("inferium_farmland")) k++;
            }
            return k;
        });
        check("essence farmland without water does not turn into dirt", dry == 49, dry + " of 49 left after 60 random ticks each");
        // hoe with essence on dirt and on farmland (farmland_till recipes)
        go(() -> {
            BlockPos d = f.offset(0, 1, 0);
            set(d, "minecraft:dirt");
            clearInv(b.p);
            b.p.setItemInHand(InteractionHand.OFF_HAND, st("mysticalagriculture:inferium_essence", 5));
            useOn(b, d, Direction.UP, st("minecraft:diamond_hoe"));
            String r1 = id(ow().getBlockState(d));
            int left = b.p.getOffhandItem().getCount();
            set(d, "minecraft:farmland");
            b.p.setItemInHand(InteractionHand.OFF_HAND, ItemStack.EMPTY);
            useOn(b, d, Direction.UP, st("mysticalagriculture:inferium_essence", 5));
            String r2 = id(ow().getBlockState(d));
            int left2 = b.p.getMainHandItem().getCount();
            set(d, "mysticalagriculture:inferium_farmland");
            useOn(b, d, Direction.UP, st("mysticalagriculture:prudentium_essence", 5));
            String r3 = id(ow().getBlockState(d));
            info("hoe + inferium essence in the off hand on dirt: {} ({} essence left); essence on farmland: {} ({} left); prudentium essence on inferium farmland: {} ({} left), on the ground {}", r1, left, r2, left2, r3, b.p.getMainHandItem().getCount(), lying(ow(), d, 4));
            clearInv(b.p);
        });
    }

    static void f0(Bot b, BlockPos f) {
        ServerLevel l = b.p.level();
        BlockState s = l.getBlockState(f);
        s.getBlock().fallOn(l, s, f, b.p, 10);
    }
}
