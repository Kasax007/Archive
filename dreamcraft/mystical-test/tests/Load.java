package mt;

import net.kasax.matest.*;
import com.blakebr0.mysticalagriculture.api.machine.IUpgradeableMachine;
import com.blakebr0.mysticalagriculture.init.ModRecipeTypes;
import net.minecraft.core.*;
import net.minecraft.world.entity.*;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.CropBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.phys.AABB;
import java.util.*;

/** Cost per tick: the same place empty, with crops, accelerators, harvesters, machines, altars, spawners, cans. */
public class Load extends M {
    static final int[][] PED = {{3, 0}, {0, 3}, {-3, 0}, {0, -3}, {2, 2}, {2, -2}, {-2, 2}, {-2, -2}};

    /** An Infusion Altar with its eight pedestals. */
    void altar(BlockPos a) {
        set(a, "mysticalagriculture:infusion_altar");
        for (int[] p : PED) set(a.offset(p[0], 0, p[1]), "mysticalagriculture:infusion_pedestal");
    }

    static final int X = 640, Y = 230, Z = 640;
    Bot b;
    final StringBuilder out = new StringBuilder();

    @Override
    public void run(String args) throws Exception {
        if (args.startsWith("long")) {
            longRun(args.length() > 5 ? Integer.parseInt(args.substring(5).trim()) : 24000);
            return;
        }
        b = bot("MaOwner");
        go(() -> {
            stage(ow(), X - 4, Y - 14, Z - 4, X + 44, Y + 6, Z + 44, "minecraft:stone");
            clearInv(b.p);
            b.p.setGameMode(net.minecraft.world.level.GameType.CREATIVE);
        });
        tp(b, ow(), X + 20.5, Y + 3, Z + 20.5);
        go(() -> {
            b.p.getAbilities().flying = true;
            b.p.onUpdateAbilities();
        });
        cmd("gamerule spawn_mobs false");
        ticks(600);
        double e = measure("empty place", 600);
        // 1. 800 crops
        go(() -> {
            for (int x = 0; x < 40; x++) for (int z = 0; z < 20; z++) {
                BlockPos f = new BlockPos(X + x, Y, Z + z);
                ow().setBlock(f, bs("mysticalagriculture:supremium_farmland[moisture=7]"), 2);
                ow().setBlock(f.above(), bs("mysticalagriculture:iron_crop[age=0]"), 2);
            }
        });
        measure("800 crops", 600);
        // 2. 200 accelerators below
        go(() -> {
            for (int x = 0; x < 40; x++) for (int z = 0; z < 5; z++) set(new BlockPos(X + x, Y - 1, Z + z), "mysticalagriculture:supremium_growth_accelerator");
        });
        measure("+ 200 supremium accelerators", 600);
        go(() -> {
            for (int k = 2; k <= 5; k++) for (int x = 0; x < 40; x++) for (int z = 0; z < 5; z++) set(new BlockPos(X + x, Y - k, Z + z), "mysticalagriculture:supremium_growth_accelerator");
        });
        measure("+ 1,000 supremium accelerators in all", 600);
        // 3. 6 harvesters at work: crops made ripe again and again
        List<BlockPos> hs = new ArrayList<>();
        go(() -> {
            for (int i = 0; i < 4; i++) {
                BlockPos h = new BlockPos(X + 5 + 10 * i, Y + 1, Z + 20);
                set(h.below(), "minecraft:stone");
                set(h, "mysticalagriculture:harvester[facing=north]");
                ((IUpgradeableMachine) be(ow(), h)).getUpgradeInventory().setStack(st("mysticalagriculture:awakened_supremium_upgrade"));
                hs.add(h);
            }
        });
        ticks(3);
        double w = 0;
        go(() -> feed(hs));
        long t0 = MaTest.tick;
        double[] sum = new double[2];
        for (int i = 0; i < 12; i++) {
            go(() -> {
                feed(hs);
                for (BlockPos h : hs) for (int s = 1; s <= 15; s++) fill(be(ow(), h), s, ItemStack.EMPTY);
                for (int x = 0; x < 40; x++) for (int z = 0; z < 20; z++) {
                    BlockPos p = new BlockPos(X + x, Y + 1, Z + z);
                    if (ow().getBlockState(p).getBlock() instanceof CropBlock c) ow().setBlock(p, c.getStateForAge(7), 2);
                }
            });
            ticks(50);
        }
        measure("+ 4 awakened harvesters at work", (int) (MaTest.tick - t0));
        // 4. 50 machines at work
        go(() -> stage(ow(), X - 4, Y - 14, Z - 4, X + 44, Y + 6, Z + 44, "minecraft:stone"));
        ticks(200);
        measure("empty again", 400);
        go(() -> {
            for (int i = 0; i < 50; i++) {
                BlockPos p = new BlockPos(X + 2 * (i % 10), Y, Z + 2 * (i / 10));
                set(p, i % 2 == 0 ? "mysticalagriculture:furnace" : "mysticalagriculture:seed_reprocessor");
                fill(be(ow(), p), 0, st(i % 2 == 0 ? "minecraft:raw_iron" : "mysticalagriculture:iron_seeds", 64));
            }
        });
        ticks(3);
        go(() -> {
            for (int i = 0; i < 50; i++) maSetEnergy(be(ow(), new BlockPos(X + 2 * (i % 10), Y, Z + 2 * (i / 10))), 80000);
            b.packets.clear();
        });
        long t1 = MaTest.tick;
        measure("50 machines at work", 400);
        info("packets to one player near 50 running machines in {} ticks: {}", MaTest.tick - t1, on(() -> top(b.packets)));
        go(() -> {
            for (int i = 0; i < 50; i++) set(new BlockPos(X + 2 * (i % 10), Y, Z + 2 * (i / 10)), "minecraft:air");
            sweep(ow(), new BlockPos(X + 20, Y, Z + 20), 50);
        });
        // 5. ten idle altars, then ten filled ones without a wand
        go(() -> {
            for (int i = 0; i < 10; i++) altar(new BlockPos(X + 4 + 8 * (i % 5), Y, Z + 4 + 8 * (i / 5)));
        });
        ticks(5);
        measure("10 empty infusion altars", 400);
        go(() -> {
            for (int i = 0; i < 10; i++) {
                BlockPos a = new BlockPos(X + 4 + 8 * (i % 5), Y, Z + 4 + 8 * (i / 5));
                fill(be(ow(), a), 0, st("mysticalagriculture:prosperity_seed_base"));
                for (int k = 0; k < 8; k++) fill(be(ow(), a.offset(PED[k][0], 0, PED[k][1])), 0, st("minecraft:dirt"));
            }
        });
        measure("10 filled infusion altars that match no recipe", 400);
        go(() -> stage(ow(), X - 4, Y - 14, Z - 4, X + 44, Y + 6, Z + 44, "minecraft:stone"));
        // 6. two awakened spawners
        go(() -> {
            for (int i = 0; i < 2; i++) {
                BlockPos p = new BlockPos(X + 10 + 20 * i, Y, Z + 10);
                set(p, "mysticalagriculture:soulium_spawner");
                ((IUpgradeableMachine) be(ow(), p)).getUpgradeInventory().setStack(st("mysticalagriculture:awakened_supremium_upgrade"));
                fill(be(ow(), p), 0, st("mysticalagriculture:zombie_essence", 512));
            }
        });
        ticks(3);
        for (int i = 0; i < 8; i++) {
            go(() -> {
                for (int k = 0; k < 2; k++) {
                    BlockPos p = new BlockPos(X + 10 + 20 * k, Y, Z + 10);
                    maSetEnergy(be(ow(), p), maMax(be(ow(), p)));
                    fill(be(ow(), p), 0, st("mysticalagriculture:zombie_essence", 512));
                }
            });
            ticks(50);
        }
        int mobs = on(() -> ow().getEntitiesOfClass(Mob.class, new AABB(X - 20, Y - 6, Z - 20, X + 60, Y + 10, Z + 60)).size());
        measure("2 awakened soulium spawners, " + mobs + " zombies stand there", 400);
        go(() -> {
            for (Mob m : ow().getEntitiesOfClass(Mob.class, new AABB(X - 20, Y - 6, Z - 20, X + 60, Y + 10, Z + 60))) m.discard();
            stage(ow(), X - 4, Y - 14, Z - 4, X + 44, Y + 6, Z + 44, "minecraft:stone");
            for (int x = 0; x < 40; x++) for (int z = 0; z < 40; z++) {
                BlockPos f = new BlockPos(X + x, Y, Z + z);
                ow().setBlock(f, bs("mysticalagriculture:supremium_farmland[moisture=7]"), 2);
                ow().setBlock(f.above(), bs("mysticalagriculture:iron_crop[age=0]"), 2);
            }
            ItemStack can = st("mysticalagriculture:awakened_supremium_watering_can");
            com.blakebr0.cucumber.item.BaseWateringCanItem.setFilled(can, true);
            com.blakebr0.mysticalagriculture.item.EssenceWateringCanItem.setActive(can, true);
            b.p.setGameMode(net.minecraft.world.level.GameType.SURVIVAL);
            b.p.teleportTo(ow(), X + 20.5, Y + 1, Z + 20.5, Set.of(), 0, 80, true);
            b.pump();
            b.p.setItemInHand(InteractionHand.MAIN_HAND, can);
        });
        measure("awakened watering can switched on over 1,600 crops", 400);
        go(() -> clearInv(b.p));
        go(() -> stage(ow(), X - 4, Y - 14, Z - 4, X + 44, Y + 6, Z + 44, "minecraft:stone"));
        cmd("gamerule spawn_mobs true");
        info("TABLE mean/median/p95 ms per tick: {}", out);
    }

    static long heap() {
        System.gc();
        System.gc();
        return java.lang.management.ManagementFactory.getMemoryMXBean().getHeapMemoryUsage().getUsed() >> 20;
    }

    static int suspended() throws Exception {
        Object h = neruina();
        for (java.lang.reflect.Field f : h.getClass().getDeclaredFields()) if (f.getName().toLowerCase().contains("ticking") && Map.class.isAssignableFrom(f.getType())) {
            f.setAccessible(true);
            return ((Map<?, ?>) f.get(h)).size();
        }
        return -1;
    }

    /** A busy farm for a whole Minecraft day (as fast as the server can): does anything stop, get lost, get slower or eat memory? */
    void longRun(int total) throws Exception {
        b = bot("MaOwner");
        cmd("gamerule spawn_mobs false");
        List<com.blakebr0.mysticalagriculture.api.crop.Crop> cs = on(() -> Crops.crops().stream().filter(c -> c.getCruxBlock() == null).toList());
        List<BlockPos> hs = new ArrayList<>(), ms = new ArrayList<>(), as = new ArrayList<>();
        String[] kind = {"furnace", "seed_reprocessor", "ore_infuser", "soul_extractor"};
        String[][] food = {{"minecraft:raw_iron"}, {"mysticalagriculture:iron_seeds"}, {"mysticalagriculture:iron_essence", "minecraft:stone"}, {"minecraft:rotten_flesh"}};
        go(() -> {
            stage(ow(), X - 4, Y - 14, Z - 4, X + 44, Y + 6, Z + 48, "minecraft:stone");
            clearInv(b.p);
            b.p.setGameMode(net.minecraft.world.level.GameType.SURVIVAL);
            for (int x = 0; x < 40; x++) for (int z = 0; z < 20; z++) {
                BlockPos f = new BlockPos(X + x, Y, Z + z);
                ow().setBlock(f, bs("mysticalagriculture:supremium_farmland[moisture=7]"), 2);
                ow().setBlock(f.above(), cs.get((x + z * 40) % cs.size()).getCropBlock().defaultBlockState(), 2);
                for (int k = 1; k <= 2; k++) set(f.below(k), "mysticalagriculture:supremium_growth_accelerator");
            }
            for (int i = 0; i < 4; i++) {
                BlockPos h = new BlockPos(X + 5 + 10 * i, Y + 1, Z + 20);
                set(h.below(), "minecraft:stone");
                set(h, "mysticalagriculture:harvester[facing=north]");
                ((IUpgradeableMachine) be(ow(), h)).getUpgradeInventory().setStack(st("mysticalagriculture:awakened_supremium_upgrade"));
                hs.add(h);
            }
            for (int i = 0; i < 40; i++) {
                BlockPos m = new BlockPos(X + 2 * (i % 20), Y, Z + 24 + 2 * (i / 20));
                set(m, "mysticalagriculture:" + kind[i % 4]);
                if (i % 3 == 0) ((IUpgradeableMachine) be(ow(), m)).getUpgradeInventory().setStack(st("mysticalagriculture:supremium_upgrade"));
                ms.add(m);
            }
            for (int i = 0; i < 5; i++) {
                BlockPos a = new BlockPos(X + 4 + 8 * i, Y, Z + 34);
                altar(a);
                as.add(a);
            }
        });
        tp(b, ow(), X + 20.5, Y + 1, Z + 10.5);
        go(() -> {
            ItemStack can = st("mysticalagriculture:supremium_watering_can");
            com.blakebr0.cucumber.item.BaseWateringCanItem.setFilled(can, true);
            com.blakebr0.mysticalagriculture.item.EssenceWateringCanItem.setActive(can, true);
            b.p.setItemInHand(InteractionHand.MAIN_HAND, can);
            for (var x : new Object[][]{{EquipmentSlot.HEAD, "helmet"}, {EquipmentSlot.CHEST, "chestplate"}, {EquipmentSlot.LEGS, "leggings"}, {EquipmentSlot.FEET, "boots"}}) b.p.setItemSlot((EquipmentSlot) x[0], st("mysticalagriculture:awakened_supremium_" + x[1]));
            b.p.getInventory().setItem(20, st("mysticalagriculture:experience_capsule"));
        });
        ticks(5);
        int susp = on(Load::suspended);
        long h0 = heap();
        int parts = 6, step = 100;
        List<String> rows = new ArrayList<>();
        long[] first = new long[3], last = new long[3];
        long tAll = System.nanoTime();
        for (int q = 0; q < parts; q++) {
            long[] got = new long[3];
            cmd("tick sprint " + (total / parts + 200));
            long t0 = System.nanoTime(), k0 = MaTest.tick;
            while (MaTest.tick - k0 < total / parts) {
                go(() -> {
                    for (BlockPos h : hs) {
                        BlockEntity e = be(ow(), h);
                        maSetEnergy(e, maMax(e));
                        for (int s = 1; s <= 15; s++) {
                            got[0] += slot(e, s).getCount();
                            fill(e, s, ItemStack.EMPTY);
                        }
                    }
                    for (int i = 0; i < ms.size(); i++) {
                        BlockEntity e = be(ow(), ms.get(i));
                        maSetEnergy(e, maMax(e));
                        String[] f = food[i % 4];
                        for (int s = 0; s < f.length; s++) fill(e, s, st(f[s], 64));
                        int o = i % 4 == 2 ? 3 : 2;
                        ItemStack r = slot(e, o);
                        if (i % 4 == 3) {
                            if (r.isEmpty()) fill(e, o, st("mysticalagriculture:soul_jar"));
                            else if (com.blakebr0.mysticalagriculture.api.util.MobSoulUtils.isJarFull(r)) {
                                got[1]++;
                                fill(e, o, st("mysticalagriculture:soul_jar"));
                            }
                        } else if (!r.isEmpty()) {
                            got[1] += r.getCount();
                            fill(e, o, ItemStack.EMPTY);
                        }
                    }
                    for (BlockPos a : as) {
                        BlockEntity e = be(ow(), a);
                        if (!slot(e, 1).isEmpty()) {
                            got[2] += slot(e, 1).getCount();
                            fill(e, 1, ItemStack.EMPTY);
                        }
                        if (slot(e, 0).isEmpty()) {
                            fill(e, 0, st("mysticalagriculture:prosperity_seed_base"));
                            for (int k = 0; k < 8; k++) fill(be(ow(), a.offset(PED[k][0], 0, PED[k][1])), 0, st(k % 2 == 0 ? "mysticalagriculture:supremium_essence" : "minecraft:diamond"));
                            call(e, "activate");
                        }
                    }
                });
                ticks(step);
            }
            double ms1 = (System.nanoTime() - t0) / 1e6 / (MaTest.tick - k0);
            if (q == 0) System.arraycopy(got, 0, first, 0, 3);
            System.arraycopy(got, 0, last, 0, 3);
            long hp = heap();
            int items = on(() -> ow().getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, new AABB(X - 20, Y - 20, Z - 20, X + 60, Y + 20, Z + 70)).size());
            String r = String.format("part %d: %d ticks, %.1f ms real time per tick, harvested %d, machines %d, seeds from the altars %d, heap after GC %d MB, items on the ground %d", q + 1, MaTest.tick - k0, ms1, got[0], got[1], got[2], hp, items);
            info("{}", r);
            rows.add(r);
        }
        int[] crops = {0, 0};
        go(() -> {
            for (int x = 0; x < 40; x++) for (int z = 0; z < 20; z++) {
                if (ow().getBlockState(new BlockPos(X + x, Y + 1, Z + z)).getBlock() instanceof CropBlock) crops[0]++;
                else crops[1]++;
            }
        });
        int susp2 = on(Load::suspended);
        long h1 = heap();
        check("a busy farm runs " + total + " ticks: no crop lost, nothing stopped, the same yield at the end as at the start", crops[1] == 0 && susp2 == susp && last[0] > first[0] / 2 && last[1] > first[1] / 2 && last[2] >= first[2] - 5,
                "crops standing " + crops[0] + " of 800, blocks suspended by Neruina " + susp + " -> " + susp2 + ", first part " + Arrays.toString(first) + ", last part " + Arrays.toString(last) + ", " + (System.nanoTime() - tAll) / 1000000000L + " s");
        check("memory does not grow with the running farm", h1 - h0 < 150, "heap after GC " + h0 + " MB -> " + h1 + " MB");
        go(() -> {
            clearInv(b.p);
            stage(ow(), X - 4, Y - 14, Z - 4, X + 44, Y + 6, Z + 48, "minecraft:stone");
        });
        cmd("gamerule spawn_mobs true");
        info("heap after the farm is gone {} MB", heap());
    }

    static String top(Map<String, Integer> m) {
        return m.entrySet().stream().sorted((x, y) -> y.getValue() - x.getValue()).limit(5).map(Object::toString).toList().toString();
    }

    void feed(List<BlockPos> hs) throws Exception {
        for (BlockPos h : hs) maSetEnergy(be(ow(), h), maMax(be(ow(), h)));
    }

    double measure(String what, int n) throws Exception {
        ticks(n);
        double[] m = mspt(n);
        String s = String.format("%s: %.2f / %.2f / %.2f", what, m[0], m[1], m[2]);
        info("{}", s);
        out.append(s).append(" | ");
        return m[1];
    }
}
