package mt;

import net.kasax.matest.*;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.Container;
import net.minecraft.world.item.*;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.entity.*;
import java.io.*;
import java.nio.file.*;
import java.util.*;

/** plant | check NAME | plantma | write NAME: things that must survive an update, compared through a text snapshot. */
public class Canary extends T {
    static final List<String> NEW = List.of("mysticalagriculture", "mysticalagradditions", "matc", "cucumber", "mysticalcustomization");
    static final int X = 4, Y = 200, Z = 4;

    @Override
    public void run(String args) throws Exception {
        String[] a = args.split(" ");
        switch (a[0]) {
            case "plant" -> plant();
            case "plantma" -> plantma();
            case "write" -> write(a[1]);
            case "check" -> check(a[1]);
        }
    }

    void plant() throws Exception {
        go(() -> {
            stage(ow(), X, Y, Z, X + 24, Y + 6, Z + 24, "minecraft:stone_bricks");
            String[] blocks = {"minecraft:chest", "techreborn:solid_fuel_generator", "farmersdelight:rich_soil", "minecraft:diamond_block", "storagedrawers:oak_full_drawers_1", "raft:makeshift_battery", "minecraft:furnace", "minecraft:hopper", "tesseract:tesseract", "minecraft:wheat"};
            int i = 0;
            for (String b : blocks) {
                if (!BuiltInRegistries.BLOCK.containsKey(net.minecraft.resources.Identifier.parse(b))) {
                    info("no block {}", b);
                    continue;
                }
                ow().setBlock(new BlockPos(X + 1 + 2 * (i % 10), Y, Z + 1 + 2 * (i / 10)), bs(b), 2 | 16 | 32);
                i++;
            }
            // chests with the first 27*12 items of the pack that are not blocks of the new mods
            ChestBlockEntity c = null;
            int n = 0, chest = 0;
            List<Item> items = BuiltInRegistries.ITEM.stream().filter(x -> !NEW.contains(BuiltInRegistries.ITEM.getKey(x).getNamespace()) && x != Items.AIR).toList();
            int step = Math.max(1, items.size() / (27 * 12));
            for (int k = 0; k < items.size() && chest <= 12; k += step) {
                if (n % 27 == 0) {
                    BlockPos p = new BlockPos(X + 1 + 2 * (chest % 10), Y, Z + 8 + 2 * (chest / 10));
                    ow().setBlock(p, Blocks.CHEST.defaultBlockState(), 2 | 16 | 32);
                    c = (ChestBlockEntity) ow().getBlockEntity(p);
                    chest++;
                }
                c.setItem(n % 27, new ItemStack(items.get(k), Math.min(3, items.get(k).getDefaultMaxStackSize())));
                n++;
            }
            info("planted {} blocks and {} items in {} chests", i, n, chest);
        });
        Bot b = bot("MaOwner");
        go(() -> {
            clearInv(b.p);
            b.p.getInventory().add(st("minecraft:netherite_ingot", 5));
            b.p.getInventory().add(st("techreborn:iridium_ingot", 3));
            b.p.setItemSlot(net.minecraft.world.entity.EquipmentSlot.CHEST, st("minecraft:diamond_chestplate"));
            b.p.teleportTo(ow(), X + 12, Y, Z + 12, Set.of(), 0, 0, true);
            b.p.giveExperienceLevels(30);
        });
        ticks(20);
        info("bot inventory {} chat {} packets {}", on(() -> inv(b.p)), b.chat, b.packets.size());
    }

    void plantma() throws Exception {
        int[] n = {0, 0, 0};
        go(() -> {
            stage(ow(), X, Y + 20, Z, X + 60, Y + 26, Z + 40, "minecraft:stone_bricks");
            int i = 0;
            for (Block b : BuiltInRegistries.BLOCK) {
                if (!NEW.contains(BuiltInRegistries.BLOCK.getKey(b).getNamespace())) continue;
                BlockPos p = new BlockPos(X + 1 + (i % 58), Y + 20, Z + 1 + 2 * (i / 58));
                ow().setBlock(p, b.defaultBlockState(), 2 | 16 | 32);
                if (ow().getBlockState(p).getBlock() == b) n[0]++;
                else info("block {} is not there", b);
                i++;
            }
            int k = 0, chest = 0;
            ChestBlockEntity c = null;
            for (Item it : BuiltInRegistries.ITEM) {
                if (!NEW.contains(BuiltInRegistries.ITEM.getKey(it).getNamespace())) continue;
                if (k % 26 == 0) {
                    BlockPos p = new BlockPos(X + 1 + 2 * (chest % 28), Y + 20, Z + 20 + 2 * (chest / 28));
                    ow().setBlock(p, Blocks.CHEST.defaultBlockState(), 2 | 16 | 32);
                    c = (ChestBlockEntity) ow().getBlockEntity(p);
                    c.setItem(26, new ItemStack(Items.DIAMOND, 7));   // must stay when the mods go
                    chest++;
                }
                c.setItem(k % 26, new ItemStack(it, 1));
                n[1]++;
                k++;
            }
            n[2] = chest;
        });
        Bot b = bot("MaOwner");
        go(() -> {
            b.p.getInventory().add(st("mysticalagriculture:inferium_essence", 33));
            b.p.getInventory().add(st("mysticalagriculture:supremium_sword"));
            b.p.setItemSlot(net.minecraft.world.entity.EquipmentSlot.HEAD, st("mysticalagriculture:supremium_helmet"));
        });
        info("planted {} blocks and {} items in {} chests of the new mods; bot {}", n[0], n[1], n[2], on(() -> inv(b.p)));
    }

    /** All blocks and container contents of the two stages and the player, one line each. */
    TreeMap<String, String> snap() throws Exception {
        TreeMap<String, String> m = new TreeMap<>();
        go(() -> {
            for (int cx = X >> 4; cx <= (X + 60) >> 4; cx++) for (int cz = Z >> 4; cz <= (Z + 40) >> 4; cz++) ow().setChunkForced(cx, cz, true);
            for (BlockPos p : BlockPos.betweenClosed(X, Y - 1, Z, X + 60, Y + 26, Z + 40)) {
                var s = ow().getBlockState(p);
                if (s.isAir()) continue;
                m.put("block " + p.toShortString(), id(s));
                if (ow().getBlockEntity(p) instanceof Container c) {
                    for (int i = 0; i < c.getContainerSize(); i++) if (!c.getItem(i).isEmpty()) m.put("slot " + p.toShortString() + " #" + i, c.getItem(i).getCount() + " " + id(c.getItem(i)));
                }
            }
        });
        Bot b = bot("MaOwner");
        go(() -> {
            for (int i = 0; i < b.p.getInventory().getContainerSize(); i++) {
                ItemStack s = b.p.getInventory().getItem(i);
                if (!s.isEmpty()) m.put("player #" + i, s.getCount() + " " + id(s));
            }
            m.put("player level", "" + b.p.experienceLevel);
        });
        return m;
    }

    static Path file(String n) {
        return Path.of(System.getProperty("ma.classes")).resolveSibling("snap_" + n + ".txt");
    }

    void write(String n) throws Exception {
        var m = snap();
        StringBuilder s = new StringBuilder();
        m.forEach((k, v) -> s.append(k).append('\t').append(v).append('\n'));
        Files.writeString(file(n), s.toString());
        info("snapshot {}: {} lines", n, m.size());
    }

    void check(String n) throws Exception {
        TreeMap<String, String> old = new TreeMap<>();
        for (String l : Files.readAllLines(file(n))) old.put(l.split("\t")[0], l.split("\t")[1]);
        var now = snap();
        int same = 0, goneNew = 0;
        List<String> bad = new ArrayList<>();
        Map<String, Integer> repl = new TreeMap<>();
        for (var e : old.entrySet()) {
            String v = now.get(e.getKey());
            if (e.getValue().equals(v)) same++;
            else {
                String ov = e.getValue().contains(" ") ? e.getValue().split(" ")[1] : e.getValue();
                if (NEW.contains(ov.split(":")[0])) {
                    goneNew++;
                    repl.merge((e.getKey().startsWith("block") ? "block" : "item") + " of the new mods -> " + v, 1, Integer::sum);
                } else bad.add(e.getKey() + ": " + e.getValue() + " -> " + v);
            }
        }
        List<String> extra = new ArrayList<>();
        for (var e : now.entrySet()) if (!old.containsKey(e.getKey())) extra.add(e.getKey() + ": " + e.getValue());
        check("snapshot " + n + ": nothing of the pack lost", bad.isEmpty(), same + " of " + old.size() + " same, " + goneNew + " of the new mods gone " + repl + ", lost of others " + bad.size() + " " + bad.subList(0, Math.min(8, bad.size())) + ", new lines " + extra.size() + " " + extra.subList(0, Math.min(5, extra.size())));
    }
}
