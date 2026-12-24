package net.kasax.matest;

import net.minecraft.commands.CommandSource;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.item.ItemEntity;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.entity.BlockEntity;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.Property;
import net.minecraft.world.phys.AABB;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;

import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;
import java.util.concurrent.Callable;
import java.util.concurrent.TimeUnit;

/** Base of the tests: linear code in its own thread, on(...) runs a step on the server thread, ticks(n) waits. */
public abstract class T {
    public String name = "?";
    public int pass, fail;
    protected final MinecraftServer srv = MaTest.server;

    public abstract void run(String args) throws Exception;

    @FunctionalInterface
    public interface Exec {
        void run() throws Exception;
    }

    protected <R> R on(Callable<R> c) throws Exception {
        return srv.submit(() -> {
            try {
                return c.call();
            } catch (Exception e) {
                throw new java.util.concurrent.CompletionException(e);
            }
        }).get(300, TimeUnit.SECONDS);
    }

    protected void go(Exec c) throws Exception {
        on(() -> {
            c.run();
            return null;
        });
    }

    protected void ticks(long n) throws Exception {
        long end = MaTest.tick + n;
        synchronized (MaTest.TICK) {
            while (MaTest.tick < end) {
                if (MaTest.server == null) throw new IllegalStateException("server stopped");
                MaTest.TICK.wait(1000);
            }
        }
    }

    /** Waits until the condition (checked on the server thread each tick) holds; returns the ticks or -1. */
    protected long until(long max, Callable<Boolean> c) throws Exception {
        long t = MaTest.tick;
        while (MaTest.tick - t < max) {
            if (on(c)) return MaTest.tick - t;
            ticks(1);
        }
        return -1;
    }

    protected void check(String what, boolean ok, Object evidence) {
        if (ok) pass++;
        else fail++;
        MaTest.LOG.info("[ma] {} {}: {} | {}", ok ? "PASS" : "FAIL", name, what, evidence);
    }

    protected void info(String s, Object... a) {
        MaTest.LOG.info("[ma] INFO " + name + ": " + s, a);
    }

    protected ServerLevel ow() {
        return srv.overworld();
    }

    protected ServerLevel dim(String id) {
        return srv.getLevel(ResourceKey.create(Registries.DIMENSION, Identifier.parse(id)));
    }

    /** Console command, returns its answer. */
    protected String cmd(String c) throws Exception {
        return on(() -> run(srv.createCommandSourceStack(), c));
    }

    protected String cmdAs(Bot b, String c) throws Exception {
        return on(() -> run(b.p.createCommandSourceStack(), c));
    }

    private String run(CommandSourceStack src, String c) {
        StringBuilder out = new StringBuilder();
        srv.getCommands().performPrefixedCommand(src.withSource(new CommandSource() {
            @Override
            public void sendSystemMessage(Component m) {
                if (out.length() > 0) out.append(" / ");
                out.append(m.getString());
            }

            @Override
            public boolean acceptsSuccess() {
                return true;
            }

            @Override
            public boolean acceptsFailure() {
                return true;
            }

            @Override
            public boolean shouldInformAdmins() {
                return false;
            }
        }), c);
        return out.toString();
    }

    protected Bot bot(String n) throws Exception {
        for (Bot b : MaTest.BOTS) if (b.name.equals(n) && !b.gone) return b;
        Bot b = on(() -> Bot.join(srv, n));
        ticks(5);
        return b;
    }

    protected void tp(Bot b, ServerLevel l, double x, double y, double z) throws Exception {
        go(() -> {
            b.p.teleportTo(l, x, y, z, java.util.Set.of(), b.p.getYRot(), b.p.getXRot(), true);
            b.pump();
        });
    }

    // ---- items and blocks

    protected static Item it(String id) {
        Identifier i = Identifier.parse(id);
        if (!BuiltInRegistries.ITEM.containsKey(i)) throw new IllegalArgumentException("no item " + id);
        return BuiltInRegistries.ITEM.getValue(i);
    }

    protected static ItemStack st(String id, int n) {
        return new ItemStack(it(id), n);
    }

    protected static ItemStack st(String id) {
        return st(id, 1);
    }

    protected static String id(ItemStack s) {
        return s.isEmpty() ? "-" : BuiltInRegistries.ITEM.getKey(s.getItem()).toString();
    }

    protected static String id(BlockState s) {
        return BuiltInRegistries.BLOCK.getKey(s.getBlock()).toString();
    }

    protected static Block bl(String id) {
        Identifier i = Identifier.parse(id);
        if (!BuiltInRegistries.BLOCK.containsKey(i)) throw new IllegalArgumentException("no block " + id);
        return BuiltInRegistries.BLOCK.getValue(i);
    }

    /** "mod:block" or "mod:block[prop=value,...]". */
    @SuppressWarnings({"unchecked", "rawtypes"})
    protected static BlockState bs(String s) {
        int k = s.indexOf('[');
        BlockState st = bl(k < 0 ? s : s.substring(0, k)).defaultBlockState();
        if (k < 0) return st;
        for (String kv : s.substring(k + 1, s.length() - 1).split(",")) {
            String[] a = kv.split("=");
            Property p = st.getBlock().getStateDefinition().getProperty(a[0]);
            if (p == null) throw new IllegalArgumentException("no property " + a[0] + " in " + s);
            st = (BlockState) st.setValue(p, (Comparable) p.getValue(a[1]).orElseThrow());
        }
        return st;
    }

    protected void set(ServerLevel l, BlockPos p, String s) {
        l.setBlock(p, bs(s), 3);
    }

    protected void set(BlockPos p, String s) {
        set(ow(), p, s);
    }

    /** Force-loads the chunks of a box and makes it empty with a stone floor at y0-1. Server thread. */
    protected void stage(ServerLevel l, int x0, int y0, int z0, int x1, int y1, int z1, String floor) {
        for (int cx = x0 >> 4; cx <= x1 >> 4; cx++) for (int cz = z0 >> 4; cz <= z1 >> 4; cz++) l.setChunkForced(cx, cz, true);
        for (Entity e : l.getEntitiesOfClass(Entity.class, new AABB(x0 - 2, y0 - 2, z0 - 2, x1 + 3, y1 + 3, z1 + 3))) if (!(e instanceof ServerPlayer)) e.discard();
        BlockState f = bs(floor);
        for (BlockPos p : BlockPos.betweenClosed(x0, y0 - 1, z0, x1, y1, z1)) {
            BlockState want = p.getY() == y0 - 1 ? f : Blocks.AIR.defaultBlockState();
            if (l.getBlockState(p) != want) l.setBlock(p, want, 2 | 16 | 32);
        }
        for (Entity e : l.getEntitiesOfClass(ItemEntity.class, new AABB(x0 - 2, y0 - 2, z0 - 2, x1 + 3, y1 + 3, z1 + 3))) e.discard();
    }

    protected InteractionResult useOn(Bot b, BlockPos pos, Direction face, ItemStack held) {
        b.p.setItemInHand(InteractionHand.MAIN_HAND, held);
        BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(pos).add(face.getStepX() * 0.5, face.getStepY() * 0.5, face.getStepZ() * 0.5), face, pos, false);
        return b.p.gameMode.useItemOn(b.p, b.p.level(), b.p.getMainHandItem(), InteractionHand.MAIN_HAND, hit);
    }

    /** Puts one item on an altar, pedestal or vessel the way a player does (right click). */
    protected void put(Bot b, BlockPos pos, ItemStack s) {
        useOn(b, pos, Direction.UP, s);
        b.p.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
    }

    protected boolean dig(Bot b, BlockPos pos, ItemStack tool) {
        b.p.setItemInHand(InteractionHand.MAIN_HAND, tool);
        return b.p.gameMode.destroyBlock(pos);
    }

    /** Item entities around a place: id -> count. */
    protected Map<String, Integer> lying(ServerLevel l, BlockPos p, double r) {
        Map<String, Integer> m = new TreeMap<>();
        for (ItemEntity e : l.getEntitiesOfClass(ItemEntity.class, new AABB(p).inflate(r))) m.merge(id(e.getItem()), e.getItem().getCount(), Integer::sum);
        return m;
    }

    protected void sweep(ServerLevel l, BlockPos p, double r) {
        for (ItemEntity e : l.getEntitiesOfClass(ItemEntity.class, new AABB(p).inflate(r))) e.discard();
    }

    protected Map<String, Integer> inv(ServerPlayer p) {
        Map<String, Integer> m = new TreeMap<>();
        for (int i = 0; i < p.getInventory().getContainerSize(); i++) {
            ItemStack s = p.getInventory().getItem(i);
            if (!s.isEmpty()) m.merge(id(s), s.getCount(), Integer::sum);
        }
        return m;
    }

    protected void clearInv(ServerPlayer p) {
        p.getInventory().clearContent();
        p.containerMenu.setCarried(ItemStack.EMPTY);
    }

    // ---- reflection

    protected static Object get(Object o, String field) throws Exception {
        return field(o.getClass(), field).get(o);
    }

    protected static void put(Object o, String field, Object v) throws Exception {
        field(o.getClass(), field).set(o, v);
    }

    protected static Field field(Class<?> c, String n) throws Exception {
        for (Class<?> k = c; k != null; k = k.getSuperclass()) {
            for (Field f : k.getDeclaredFields()) {
                if (f.getName().equals(n)) {
                    f.setAccessible(true);
                    return f;
                }
            }
        }
        throw new NoSuchFieldException(c + "." + n);
    }

    protected static Object call(Object o, String method, Object... a) throws Exception {
        for (Class<?> k = o.getClass(); k != null; k = k.getSuperclass()) {
            for (Method m : k.getDeclaredMethods()) {
                if (m.getName().equals(method) && m.getParameterCount() == a.length) {
                    m.setAccessible(true);
                    return m.invoke(o, a);
                }
            }
        }
        throw new NoSuchMethodException(o.getClass() + "." + method);
    }

    protected BlockEntity be(ServerLevel l, BlockPos p) {
        return l.getBlockEntity(p);
    }

    protected static List<BlockPos> box(BlockPos a, BlockPos b) {
        List<BlockPos> r = new ArrayList<>();
        for (BlockPos p : BlockPos.betweenClosed(a, b)) r.add(p.immutable());
        return r;
    }

    /** Mean, median and 95th percentile of the time per tick in the last n ticks, in ms. */
    protected double[] mspt(int n) {
        long t = MaTest.tick;
        n = (int) Math.min(Math.min(n, t), MaTest.NS.length);
        double[] a = new double[n];
        double sum = 0;
        for (int i = 0; i < n; i++) {
            a[i] = MaTest.NS[(int) ((t - 1 - i) % MaTest.NS.length)] / 1e6;
            sum += a[i];
        }
        java.util.Arrays.sort(a);
        return new double[]{sum / n, a[n / 2], a[(int) (n * 0.95)]};
    }
}
