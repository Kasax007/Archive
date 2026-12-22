package net.kasax.dcbase;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.mojang.brigadier.arguments.IntegerArgumentType;
import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.context.CommandContext;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.commands.arguments.blocks.BlockStateParser;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.EmptyBlockGetter;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.Property;

import java.io.BufferedOutputStream;
import java.io.BufferedWriter;
import java.io.DataInputStream;
import java.io.DataOutputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.zip.GZIPInputStream;
import java.util.zip.GZIPOutputStream;

/**
 * /dcbase blocks FILE             every block: properties, default state, light, full cube, block entity
 * /dcbase save X Y Z X2 Y2 Z2 FILE   a volume (palette + ints) with block entities as SNBT
 * /dcbase load FILE               puts such a volume back (no neighbour updates)
 * /dcbase survive X Y Z X2 Y2 Z2 FILE   blocks that could not stay where they are, and block entities' data
 */
public class BaseTools implements ModInitializer {
    interface Job { String run() throws Exception; }

    static int job(CommandContext<CommandSourceStack> c, Job j) {
        long t = System.currentTimeMillis();
        String r;
        try { r = j.run(); } catch (Throwable e) { e.printStackTrace(); r = "ERROR " + e; }
        String msg = "[dcbase] " + r + " (" + (System.currentTimeMillis() - t) + " ms)";
        System.out.println(msg);
        c.getSource().sendSystemMessage(Component.literal(msg));
        return 1;
    }

    static int i(CommandContext<CommandSourceStack> c, String n) { return IntegerArgumentType.getInteger(c, n); }

    static BlockPos lo(CommandContext<CommandSourceStack> c) {
        return new BlockPos(Math.min(i(c, "x"), i(c, "x2")), Math.min(i(c, "y"), i(c, "y2")), Math.min(i(c, "z"), i(c, "z2")));
    }

    static BlockPos hi(CommandContext<CommandSourceStack> c) {
        return new BlockPos(Math.max(i(c, "x"), i(c, "x2")), Math.max(i(c, "y"), i(c, "y2")), Math.max(i(c, "z"), i(c, "z2")));
    }

    static com.mojang.brigadier.builder.RequiredArgumentBuilder<CommandSourceStack, ?> box(com.mojang.brigadier.Command<CommandSourceStack> run) {
        return Commands.argument("x", IntegerArgumentType.integer()).then(Commands.argument("y", IntegerArgumentType.integer())
            .then(Commands.argument("z", IntegerArgumentType.integer()).then(Commands.argument("x2", IntegerArgumentType.integer())
            .then(Commands.argument("y2", IntegerArgumentType.integer()).then(Commands.argument("z2", IntegerArgumentType.integer())
            .then(Commands.argument("file", StringArgumentType.greedyString()).executes(run)))))));
    }

    @Override
    public void onInitialize() {
        CommandRegistrationCallback.EVENT.register((d, ctx, env) -> d.register(Commands.literal("dcbase")
            .then(Commands.literal("blocks").then(Commands.argument("file", StringArgumentType.greedyString())
                .executes(c -> job(c, () -> blocks(Path.of(StringArgumentType.getString(c, "file")))))))
            .then(Commands.literal("load").then(Commands.argument("file", StringArgumentType.greedyString())
                .executes(c -> job(c, () -> load(c.getSource().getLevel(), Path.of(StringArgumentType.getString(c, "file")))))))
            .then(Commands.literal("save").then(box(c -> job(c, () -> save(c.getSource().getLevel(), lo(c), hi(c), Path.of(StringArgumentType.getString(c, "file")))))))
            .then(Commands.literal("survive").then(box(c -> job(c, () -> survive(c.getSource().getLevel(), lo(c), hi(c), Path.of(StringArgumentType.getString(c, "file")))))))));
    }

    static <T extends Comparable<T>> String val(BlockState s, Property<T> p) { return p.getName(s.getValue(p)); }

    static String props(BlockState s) {
        StringBuilder b = new StringBuilder();
        for (Property<?> p : s.getProperties()) b.append(b.isEmpty() ? "" : ",").append(p.getName()).append('=').append(val(s, p));
        return b.toString();
    }

    static String str(BlockState s) {
        String p = props(s);
        return BuiltInRegistries.BLOCK.getKey(s.getBlock()) + (p.isEmpty() ? "" : "[" + p + "]");
    }

    static <T extends Comparable<T>> JsonArray values(Property<T> p) {
        JsonArray a = new JsonArray();
        for (T v : p.getPossibleValues()) a.add(p.getName(v));
        return a;
    }

    static String blocks(Path file) throws Exception {
        int n = 0;
        try (BufferedWriter w = Files.newBufferedWriter(file)) {
            for (Block b : BuiltInRegistries.BLOCK) {
                JsonObject o = new JsonObject();
                BlockState def = b.defaultBlockState();
                o.addProperty("id", BuiltInRegistries.BLOCK.getKey(b).toString());
                JsonObject ps = new JsonObject();
                for (Property<?> p : def.getProperties()) ps.add(p.getName(), values(p));
                o.add("p", ps);
                o.addProperty("d", props(def));
                JsonObject light = new JsonObject();
                int max = 0;
                for (BlockState s : b.getStateDefinition().getPossibleStates()) max = Math.max(max, s.getLightEmission());
                if (max > 0) {
                    o.addProperty("lmax", max);
                    if (b.getStateDefinition().getPossibleStates().size() <= 512)
                        for (BlockState s : b.getStateDefinition().getPossibleStates()) if (s.getLightEmission() > 0) light.addProperty(props(s), s.getLightEmission());
                    o.add("l", light);
                }
                try { o.addProperty("full", def.isCollisionShapeFullBlock(EmptyBlockGetter.INSTANCE, BlockPos.ZERO)); } catch (Throwable t) { o.addProperty("full", false); }
                o.addProperty("occ", def.canOcclude());
                try { o.addProperty("solid", def.isSolidRender()); } catch (Throwable t) { o.addProperty("solid", false); }
                try { o.addProperty("col", def.getMapColor(EmptyBlockGetter.INSTANCE, BlockPos.ZERO).col); } catch (Throwable ignored) { }
                if (b instanceof EntityBlock eb) {
                    try {
                        BlockEntity be = eb.newBlockEntity(BlockPos.ZERO, def);
                        o.addProperty("be", be == null ? "null" : String.valueOf(BuiltInRegistries.BLOCK_ENTITY_TYPE.getKey(be.getType())));
                    } catch (Throwable t) { o.addProperty("be", "?"); }
                }
                o.addProperty("cls", b.getClass().getName());
                w.write(o.toString()); w.write('\n'); n++;
            }
        }
        return n + " blocks -> " + file;
    }

    static String save(ServerLevel level, BlockPos lo, BlockPos hi, Path file) throws Exception {
        int sx = hi.getX() - lo.getX() + 1, sy = hi.getY() - lo.getY() + 1, sz = hi.getZ() - lo.getZ() + 1;
        Map<BlockState, Integer> pal = new HashMap<>();
        List<String> names = new ArrayList<>();
        int[] data = new int[sx * sy * sz];
        List<String> bes = new ArrayList<>();
        BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
        for (int z = 0; z < sz; z++) for (int x = 0; x < sx; x++) for (int y = 0; y < sy; y++) {
            p.set(lo.getX() + x, lo.getY() + y, lo.getZ() + z);
            BlockState s = level.getBlockState(p);
            Integer id = pal.get(s);
            if (id == null) { id = names.size(); pal.put(s, id); names.add(str(s)); }
            data[(y * sz + z) * sx + x] = id;
            if (s.hasBlockEntity()) {
                BlockEntity be = level.getBlockEntity(p);
                if (be != null) bes.add(p.getX() + " " + p.getY() + " " + p.getZ() + " " + be.saveWithFullMetadata(level.registryAccess()));
            }
        }
        try (DataOutputStream o = new DataOutputStream(new BufferedOutputStream(new GZIPOutputStream(Files.newOutputStream(file)), 1 << 16))) {
            for (int v : new int[]{lo.getX(), lo.getY(), lo.getZ(), sx, sy, sz, names.size()}) o.writeInt(v);
            for (String n : names) o.writeUTF(n);
            for (int v : data) o.writeInt(v);
            o.writeInt(bes.size());
            for (String b : bes) { byte[] u = b.getBytes(java.nio.charset.StandardCharsets.UTF_8); o.writeInt(u.length); o.write(u); }
        }
        return "saved " + sx + "x" + sy + "x" + sz + ", " + names.size() + " states, " + bes.size() + " block entities -> " + file;
    }

    static String load(ServerLevel level, Path file) throws Exception {
        int set = 0, bad = 0, nbe = 0;
        try (DataInputStream in = new DataInputStream(new java.io.BufferedInputStream(new GZIPInputStream(Files.newInputStream(file)), 1 << 16))) {
            int x0 = in.readInt(), y0 = in.readInt(), z0 = in.readInt(), sx = in.readInt(), sy = in.readInt(), sz = in.readInt(), n = in.readInt();
            BlockState[] pal = new BlockState[n];
            for (int k = 0; k < n; k++) {
                String s = in.readUTF();
                if (s.equals("-")) continue; // leave the world as it is there
                try { pal[k] = BlockStateParser.parseForBlock(BuiltInRegistries.BLOCK, s, false).blockState(); }
                catch (Exception e) { System.out.println("[dcbase] unknown state " + s + ": " + e.getMessage()); bad++; }
            }
            BlockPos.MutableBlockPos p = new BlockPos.MutableBlockPos();
            for (int y = 0; y < sy; y++) for (int z = 0; z < sz; z++) for (int x = 0; x < sx; x++) {
                BlockState s = pal[in.readInt()];
                if (s == null) continue;
                p.set(x0 + x, y0 + y, z0 + z);
                if (level.getBlockState(p) != s) { level.setBlock(p, s, Block.UPDATE_CLIENTS | Block.UPDATE_KNOWN_SHAPE | Block.UPDATE_SUPPRESS_DROPS); set++; }
            }
            int m = in.readInt();
            for (int k = 0; k < m; k++) {
                byte[] u = in.readNBytes(in.readInt());
                String[] a = new String(u, java.nio.charset.StandardCharsets.UTF_8).split(" ", 4);
                p.set(Integer.parseInt(a[0]), Integer.parseInt(a[1]), Integer.parseInt(a[2]));
                CompoundTag tag = net.minecraft.nbt.TagParser.parseCompoundFully(a[3]);
                BlockEntity be = BlockEntity.loadStatic(p.immutable(), level.getBlockState(p), tag, level.registryAccess());
                if (be != null) { level.setBlockEntity(be); nbe++; }
            }
        }
        return "loaded " + set + " blocks, " + nbe + " block entities, " + bad + " unknown states";
    }

    static String survive(ServerLevel level, BlockPos lo, BlockPos hi, Path file) throws Exception {
        int bad = 0, n = 0;
        try (BufferedWriter w = Files.newBufferedWriter(file)) {
            for (BlockPos p : BlockPos.betweenClosed(lo, hi)) {
                BlockState s = level.getBlockState(p);
                if (s.isAir()) continue;
                n++;
                boolean ok;
                try { ok = s.canSurvive(level, p); } catch (Throwable t) { ok = true; }
                if (!ok) { bad++; w.write(p.getX() + " " + p.getY() + " " + p.getZ() + " " + str(s) + "\n"); }
            }
        }
        return n + " blocks, " + bad + " cannot stay -> " + file;
    }
}
