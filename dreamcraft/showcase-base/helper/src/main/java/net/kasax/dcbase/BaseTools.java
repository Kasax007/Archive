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
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.EmptyBlockGetter;
import net.minecraft.world.level.ScheduledTickAccess;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.EntityBlock;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.Property;
import net.minecraft.world.level.material.Fluid;
import net.minecraft.world.ticks.BlackholeTickAccess;
import net.minecraft.world.ticks.LevelTickAccess;
import net.minecraft.world.ticks.ScheduledTick;
import net.minecraft.world.ticks.TickPriority;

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
 * /dcbase burn FILE               which blocks lava can set on fire, and which ones a fire can jump to or burn away (for burn.py)
 * /dcbase save X Y Z X2 Y2 Z2 FILE   a volume (palette + ints) with block entities as SNBT
 * /dcbase load FILE               puts such a volume back (no neighbour updates)
 * /dcbase survive X Y Z X2 Y2 Z2 FILE   blocks that could not stay where they are, and block entities' data
 * /dcbase items X Y Z                   what the item storage at that block offers (all sides), as one sorted line
 * /dcbase terminal X Y Z FILE           what a storage terminal of Tom's Storage shows there (item id, amount), without any player
 * /dcbase shape X Y Z X2 Y2 Z2 FILE     blocks whose state would change on a neighbour update (only lists them)
 * /dcbase fluids X Y Z X2 Y2 Z2 x        every fluid in the volume gets its tick, as after a block update: shows what would flow
 * /dcbase mobs OX OZ                    hostile mobs near the players, in coordinates relative to OX/OZ, with the light where they stand
 * /dcbase reshape X Y Z X2 Y2 Z2 REGEX  gives the blocks whose id matches the state a neighbour update would give them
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
            .then(Commands.literal("burn").then(Commands.argument("file", StringArgumentType.greedyString())
                .executes(c -> job(c, () -> burn(Path.of(StringArgumentType.getString(c, "file")))))))
            .then(Commands.literal("load").then(Commands.argument("file", StringArgumentType.greedyString())
                .executes(c -> job(c, () -> load(c.getSource().getLevel(), Path.of(StringArgumentType.getString(c, "file")))))))
            .then(Commands.literal("save").then(box(c -> job(c, () -> save(c.getSource().getLevel(), lo(c), hi(c), Path.of(StringArgumentType.getString(c, "file")))))))
            .then(Commands.literal("items").then(Commands.argument("x", IntegerArgumentType.integer()).then(Commands.argument("y", IntegerArgumentType.integer())
                .then(Commands.argument("z", IntegerArgumentType.integer()).executes(c -> job(c, () -> items(c.getSource().getLevel(), new BlockPos(i(c, "x"), i(c, "y"), i(c, "z")))))))))
            .then(Commands.literal("terminal").then(Commands.argument("x", IntegerArgumentType.integer()).then(Commands.argument("y", IntegerArgumentType.integer())
                .then(Commands.argument("z", IntegerArgumentType.integer()).then(Commands.argument("file", StringArgumentType.greedyString())
                .executes(c -> job(c, () -> terminal(c.getSource().getLevel(), new BlockPos(i(c, "x"), i(c, "y"), i(c, "z")), Path.of(StringArgumentType.getString(c, "file"))))))))))
            .then(Commands.literal("shape").then(box(c -> job(c, () -> shape(c.getSource().getLevel(), lo(c), hi(c), Path.of(StringArgumentType.getString(c, "file")), null)))))
            .then(Commands.literal("reshape").then(box(c -> job(c, () -> shape(c.getSource().getLevel(), lo(c), hi(c), null, java.util.regex.Pattern.compile(StringArgumentType.getString(c, "file")))))))
            .then(Commands.literal("mobs").then(Commands.argument("x", IntegerArgumentType.integer()).then(Commands.argument("z", IntegerArgumentType.integer())
                .executes(c -> job(c, () -> mobs(c.getSource().getLevel(), i(c, "x"), i(c, "z")))))))
            .then(Commands.literal("fluids").then(box(c -> job(c, () -> fluids(c.getSource().getLevel(), lo(c), hi(c))))))
            .then(Commands.literal("soils").then(Commands.argument("x", IntegerArgumentType.integer()).then(Commands.argument("y", IntegerArgumentType.integer())
                .then(Commands.argument("z", IntegerArgumentType.integer()).then(Commands.argument("file", StringArgumentType.greedyString())
                .executes(c -> job(c, () -> soils(c.getSource().getLevel(), new BlockPos(i(c, "x"), i(c, "y"), i(c, "z")), Path.of(StringArgumentType.getString(c, "file"))))))))))
            .then(Commands.literal("tess").then(box(c -> job(c, () -> tess(c.getSource().getLevel(), new BlockPos(i(c, "x"), i(c, "y"), i(c, "z")), new BlockPos(i(c, "x2"), i(c, "y2"), i(c, "z2")))))))
            .then(Commands.literal("survive").then(box(c -> job(c, () -> survive(c.getSource().getLevel(), lo(c), hi(c), Path.of(StringArgumentType.getString(c, "file")))))))));
    }

    /** links two tesseracts to a new energy channel (a player does that in the screen) */
    @SuppressWarnings({"unchecked", "rawtypes"})
    static String tess(net.minecraft.server.level.ServerLevel l, BlockPos a, BlockPos b) throws Exception {
        Class type = Class.forName("com.supermartijn642.tesseract.EnumChannelType");
        Object energy = Enum.valueOf(type, "ENERGY");
        Object mgr = Class.forName("com.supermartijn642.tesseract.manager.TesseractChannelManager").getField("SERVER").get(null);
        Object ch = mgr.getClass().getMethod("addChannel", type, java.util.UUID.class, boolean.class, String.class).invoke(mgr, energy, new java.util.UUID(0, 1), false, "test");
        int id = ch.getClass().getField("id").getInt(ch);
        for (BlockPos p : java.util.List.of(a, b)) {
            Object be = l.getBlockEntity(p);
            Object ref = be.getClass().getMethod("getReference").invoke(be);
            ref.getClass().getMethod("setChannel", type, int.class).invoke(ref, energy, id);
        }
        return "TESSERACTS linked, channel " + id;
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

    static String mobs(ServerLevel level, int ox, int oz) {
        Map<String, Integer> n = new java.util.TreeMap<>();
        List<Object[]> list = new ArrayList<>();
        for (net.minecraft.world.entity.Entity e : level.getAllEntities()) {
            if (!(e instanceof net.minecraft.world.entity.Mob) || e.getType().getCategory() != net.minecraft.world.entity.MobCategory.MONSTER) continue;
            BlockPos p = e.blockPosition();
            int x = p.getX() - ox, z = p.getZ() - oz;
            if (x < -272 || x > 271 || z < -248 || z > 247) continue;
            n.merge(BuiltInRegistries.ENTITY_TYPE.getKey(e.getType()).toString(), 1, Integer::sum);
            list.add(new Object[]{p.getY(), " " + BuiltInRegistries.ENTITY_TYPE.getKey(e.getType()).getPath() + "@" + x + "/" + p.getY() + "/" + z
                + ":b" + level.getBrightness(net.minecraft.world.level.LightLayer.BLOCK, p) + "s" + level.getBrightness(net.minecraft.world.level.LightLayer.SKY, p)});
        }
        // the highest first: those on the isles must never fall off the end of the list
        list.sort((u, v) -> Integer.compare((int) v[0], (int) u[0]));
        StringBuilder where = new StringBuilder();
        for (int k = 0; k < Math.min(60, list.size()); k++) where.append(list.get(k)[1]);
        return "MONSTERS " + n + where;
    }

    /** lava: blocks that lava's random tick may set on fire; fire: blocks a fire can jump to or burn away (vanilla table and Fabric's registry) */
    static String burn(Path file) throws Exception {
        var ignite = net.minecraft.world.level.block.FireBlock.class.getDeclaredMethod("getIgniteOdds", BlockState.class);
        var burn = net.minecraft.world.level.block.FireBlock.class.getDeclaredMethod("getBurnOdds", BlockState.class);
        ignite.setAccessible(true); burn.setAccessible(true);
        Object fire = net.minecraft.world.level.block.Blocks.FIRE;
        JsonArray l = new JsonArray(), f = new JsonArray();
        for (Block b : BuiltInRegistries.BLOCK) {
            BlockState d = b.defaultBlockState();
            String id = BuiltInRegistries.BLOCK.getKey(b).toString();
            if (d.ignitedByLava()) l.add(id);
            if ((int) ignite.invoke(fire, d) > 0 || (int) burn.invoke(fire, d) > 0) f.add(id);
        }
        JsonObject o = new JsonObject(); o.add("lava", l); o.add("fire", f);
        Files.writeString(file, o.toString());
        return "BURN lava " + l.size() + " fire " + f.size();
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

    static String fluids(ServerLevel level, BlockPos lo, BlockPos hi) {
        int n = 0;
        for (BlockPos p : BlockPos.betweenClosed(lo, hi)) {
            net.minecraft.world.level.material.FluidState f = level.getFluidState(p);
            if (!f.isEmpty()) level.scheduleTick(p.immutable(), f.getType(), 1 + n++ % 40);
        }
        return n + " fluid ticks scheduled";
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

    static String terminal(ServerLevel level, BlockPos p, Path file) throws Exception {
        if (!level.isLoaded(p)) return "TERMINAL " + p.toShortString() + " is not loaded";
        net.minecraft.world.level.block.entity.BlockEntity be = level.getBlockEntity(p);
        if (be == null) return "TERMINAL " + p.toShortString() + " no block entity";
        java.lang.reflect.Method get = be.getClass().getMethod("getStacks"), tick = be.getClass().getMethod("updateServer");
        get.invoke(be); tick.invoke(be);
        java.util.TreeMap<String, Long> m = new java.util.TreeMap<>(); long n = 0; int e = 0;
        for (Object o : ((Map<?, ?>) get.invoke(be)).values()) {
            net.minecraft.world.item.ItemStack st = (net.minecraft.world.item.ItemStack) o.getClass().getMethod("getStack").invoke(o);
            long q = (Long) o.getClass().getMethod("getQuantity").invoke(o);
            m.merge(BuiltInRegistries.ITEM.getKey(st.getItem()).toString(), q, Long::sum); n += q; e++;
        }
        StringBuilder b = new StringBuilder(); m.forEach((k, v) -> b.append(k).append(' ').append(v).append('\n')); Files.writeString(file, b);
        return "TERMINAL " + e + " entries, " + m.size() + " item types, " + n + " items";
    }

    static String items(ServerLevel level, BlockPos p) {
        String best = "no item storage at " + p.toShortString();
        java.util.Set<Object> seen = new java.util.HashSet<>();
        for (net.minecraft.core.Direction d : new net.minecraft.core.Direction[]{null, net.minecraft.core.Direction.UP, net.minecraft.core.Direction.DOWN, net.minecraft.core.Direction.NORTH}) {
            net.fabricmc.fabric.api.transfer.v1.storage.Storage<net.fabricmc.fabric.api.transfer.v1.item.ItemVariant> st =
                net.fabricmc.fabric.api.transfer.v1.item.ItemStorage.SIDED.find(level, p, d);
            if (st == null) continue;
            java.util.TreeMap<String, Long> m = new java.util.TreeMap<>();
            int slots = 0, free = 0;
            for (net.fabricmc.fabric.api.transfer.v1.storage.StorageView<net.fabricmc.fabric.api.transfer.v1.item.ItemVariant> v : st) {
                slots++;
                if (v.isResourceBlank() || v.getAmount() == 0) { free++; continue; }
                m.merge(BuiltInRegistries.ITEM.getKey(v.getResource().getItem()).getPath(), v.getAmount(), Long::sum);
            }
            return p.toShortString() + " side " + d + ": " + slots + " slots, " + free + " free, " + m;
        }
        return best;
    }

    private static final Direction[] SHAPE_ORDER = {Direction.WEST, Direction.EAST, Direction.NORTH, Direction.SOUTH, Direction.DOWN, Direction.UP};

    /** takes every wish for a later tick and forgets it: water, leaves and sand ask for one each time their neighbours are looked at */
    private static final ScheduledTickAccess NO_TICKS = new ScheduledTickAccess() {
        @Override public <T> ScheduledTick<T> createTick(BlockPos pos, T type, int delay, TickPriority priority) { return new ScheduledTick<>(type, pos, delay, priority, 0L); }
        @Override public <T> ScheduledTick<T> createTick(BlockPos pos, T type, int delay) { return new ScheduledTick<>(type, pos, delay, 0L); }
        @Override public LevelTickAccess<Block> getBlockTicks() { return BlackholeTickAccess.emptyLevelList(); }
        @Override public LevelTickAccess<Fluid> getFluidTicks() { return BlackholeTickAccess.emptyLevelList(); }
    };

    /** Block.updateFromNeighbourShapes without scheduling anything (a whole sea of waiting water ticks once filled the memory) */
    static BlockState quietShape(BlockState state, ServerLevel level, BlockPos pos) {
        BlockPos.MutableBlockPos n = new BlockPos.MutableBlockPos();
        for (Direction d : SHAPE_ORDER) {
            n.setWithOffset(pos, d);
            state = state.updateShape(level, NO_TICKS, pos, d, n, level.getBlockState(n), level.getRandom());
        }
        return state;
    }

    static String shape(ServerLevel level, BlockPos lo, BlockPos hi, Path file, java.util.regex.Pattern only) throws Exception {
        int n = 0, diff = 0;
        List<String> out = new ArrayList<>();
        Map<BlockState, Boolean> match = new HashMap<>();
        for (int round = 0; round < (only == null ? 1 : 3); round++)
            for (BlockPos q : BlockPos.betweenClosed(lo, hi)) {
                BlockState s = level.getBlockState(q);
                if (s.isAir()) continue;
                if (only != null && !match.computeIfAbsent(s, k -> only.matcher(BuiltInRegistries.BLOCK.getKey(k.getBlock()).toString()).find())) continue;
                n++;
                BlockPos p = q.immutable();
                BlockState t;
                try { t = quietShape(s, level, p); } catch (Throwable e) { t = s; }
                if (t == s) continue;
                diff++;
                if (only == null) out.add(p.getX() + " " + p.getY() + " " + p.getZ() + " " + str(s) + " -> " + str(t));
                else level.setBlock(p, t, Block.UPDATE_CLIENTS | Block.UPDATE_KNOWN_SHAPE | Block.UPDATE_SUPPRESS_DROPS);
            }
        if (file != null) Files.write(file, out);
        return n + " blocks, " + diff + (only == null ? " would change -> " + file : " changed");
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

    /** for every block that needs a support below: the full blocks it can stand on (in daylight, dry) */
    static String soils(ServerLevel level, BlockPos at, Path file) throws Exception {
        int flags = Block.UPDATE_KNOWN_SHAPE | Block.UPDATE_SUPPRESS_DROPS;
        BlockPos up = at.above();
        BlockState o1 = level.getBlockState(at), o2 = level.getBlockState(up), air = net.minecraft.world.level.block.Blocks.AIR.defaultBlockState();
        level.setBlock(up, air, flags);
        level.setBlock(at, air, flags);
        List<BlockState> plants = new ArrayList<>(), grounds = new ArrayList<>();
        for (Block b : BuiltInRegistries.BLOCK) {
            BlockState s = b.defaultBlockState();
            if (s.isAir()) continue;
            boolean ok;
            try { ok = s.canSurvive(level, up); } catch (Throwable e) { ok = true; }
            if (!ok) plants.add(s);
            String id = BuiltInRegistries.BLOCK.getKey(b).toString();
            if (!(b instanceof net.minecraft.world.level.block.EntityBlock) && (s.isCollisionShapeFullBlock(level, at) || id.endsWith("farmland") || id.endsWith("dirt_path") || id.endsWith("soul_sand") || id.endsWith("mud"))) grounds.add(s);
        }
        Map<BlockState, List<Integer>> on = new java.util.LinkedHashMap<>();
        for (BlockState q : plants) on.put(q, new ArrayList<>());
        for (int g = 0; g < grounds.size(); g++) {
            level.setBlock(at, grounds.get(g), flags);
            for (BlockState q : plants) {
                try { if (q.canSurvive(level, up)) on.get(q).add(g); } catch (Throwable e) { }
            }
        }
        level.setBlock(at, o1, flags);
        level.setBlock(up, o2, flags);
        JsonObject o = new JsonObject();
        JsonArray a = new JsonArray();
        for (BlockState g : grounds) a.add(BuiltInRegistries.BLOCK.getKey(g.getBlock()).toString());
        o.add("grounds", a);
        JsonObject m = new JsonObject();
        for (Map.Entry<BlockState, List<Integer>> e : on.entrySet()) {
            String id = BuiltInRegistries.BLOCK.getKey(e.getKey().getBlock()).toString();
            if (e.getValue().size() * 2 > grounds.size()) { m.addProperty(id, "any"); continue; }
            JsonArray l = new JsonArray();
            for (int g : e.getValue()) l.add(g);
            m.add(id, l);
        }
        o.add("on", m);
        Files.writeString(file, o.toString());
        return "soils: " + plants.size() + " blocks on " + grounds.size() + " grounds -> " + file;
    }
}
