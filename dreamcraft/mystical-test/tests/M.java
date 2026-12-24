package mt;

import net.kasax.matest.*;
import net.fabricmc.fabric.api.transfer.v1.item.*;
import net.fabricmc.fabric.api.transfer.v1.storage.Storage;
import net.fabricmc.fabric.api.transfer.v1.transaction.Transaction;
import com.blakebr0.cucumber.tileentity.BaseInventoryTileEntity;
import net.minecraft.core.*;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.item.*;
import net.minecraft.world.item.crafting.*;
import net.minecraft.world.level.block.entity.*;
import team.reborn.energy.api.EnergyStorage;
import java.lang.reflect.*;
import java.util.*;

/** Common helpers of the machine tests. */
public abstract class M extends T {
    static final List<String> NEW = List.of("mysticalagriculture", "mysticalagradditions", "matc", "cucumber", "mysticalcustomization");

    private final java.util.List<Object[]> notReady = new java.util.ArrayList<>();

    /** Like T.stage, and remembers the chunks: the next ticks(n) first waits until all of them really tick. */
    @Override
    protected void stage(ServerLevel l, int x0, int y0, int z0, int x1, int y1, int z1, String floor) {
        super.stage(l, x0, y0, z0, x1, y1, z1, floor);
        synchronized (notReady) {
            for (int cx = x0 >> 4; cx <= x1 >> 4; cx++) for (int cz = z0 >> 4; cz <= z1 >> 4; cz++) notReady.add(new Object[]{l, net.minecraft.world.level.ChunkPos.pack(cx, cz)});
        }
    }

    /** After a teleport the test place must tick and take entities before anything else is done there. */
    @Override
    protected void tp(Bot b, ServerLevel l, double x, double y, double z) throws Exception {
        super.tp(b, l, x, y, z);
        ticks(2);
    }

    @Override
    protected void ticks(long n) throws Exception {
        java.util.List<Object[]> a;
        synchronized (notReady) {
            a = new java.util.ArrayList<>(notReady);
            notReady.clear();
        }
        int w = 0;
        while (!a.isEmpty() && w < 600 && !on(() -> a.stream().allMatch(o -> ((ServerLevel) o[0]).shouldTickBlocksAt((long) (Long) o[1]) && ((ServerLevel) o[0]).areEntitiesLoaded((long) (Long) o[1])))) {
            super.ticks(1);
            w++;
        }
        if (w > 5) info("(waited {} ticks until the test place ticks)", w);
        super.ticks(n);
    }

    /** A test player that is alive and healthy (an earlier test may have killed it). */
    @Override
    protected Bot bot(String n) throws Exception {
        Bot b = super.bot(n);
        go(() -> {
            if (b.p.isRemoved() || b.p.isDeadOrDying()) {
                info("{} was dead, comes back", n);
                b.p.connection.handleClientCommand(new net.minecraft.network.protocol.game.ServerboundClientCommandPacket(net.minecraft.network.protocol.game.ServerboundClientCommandPacket.Action.PERFORM_RESPAWN));
                b.p = srv.getPlayerList().getPlayer(b.p.getUUID());
                b.pump();
            }
            b.p.setHealth(b.p.getMaxHealth());
            b.p.getFoodData().setFoodLevel(20);
            b.p.clearFire();
            // only the tests of armour and augments need a player that can be hurt
            b.p.getAbilities().invulnerable = !getClass().getSimpleName().matches("Gear|Misc");
        });
        super.ticks(3);
        return b;
    }

    static long insertItem(ServerLevel l, BlockPos p, Direction d, ItemStack s) {
        Storage<ItemVariant> st = ItemStorage.SIDED.find(l, p, d);
        if (st == null) return -1;
        try (Transaction tx = Transaction.openOuter()) {
            long n = st.insert(ItemVariant.of(s), s.getCount(), tx);
            tx.commit();
            return n;
        }
    }

    static EnergyStorage es(ServerLevel l, BlockPos p, Direction d) {
        return EnergyStorage.SIDED.find(l, p, d);
    }

    static long insertEnergy(ServerLevel l, BlockPos p, Direction d, long n) {
        EnergyStorage e = es(l, p, d);
        if (e == null) return Long.MIN_VALUE;
        try (Transaction tx = Transaction.openOuter()) {
            long r = e.insert(n, tx);
            return r;   // not committed
        }
    }

    // ---- inventories of the new mods (raw stacks, no rules)
    static void fill(BlockEntity be, int slot, ItemStack s) throws Exception {
        ((BaseInventoryTileEntity) be).getInventory().getStacks().set(slot, s);
        be.setChanged();
    }

    static ItemStack slot(BlockEntity be, int slot) {
        return ((BaseInventoryTileEntity) be).getInventory().getStacks().get(slot);
    }

    static ItemStack one(Ingredient i) {
        ItemStack d = i.display().resolveForFirstStack(net.minecraft.world.item.crafting.display.SlotDisplayContext.fromLevel(net.kasax.matest.MaTest.server.overworld()));
        if (!d.isEmpty() && i.test(d)) return d.copyWithCount(1);
        return i.items().map(h -> new ItemStack(h)).filter(s -> !s.isEmpty()).findFirst().orElse(ItemStack.EMPTY);
    }

    static int maEnergy(BlockEntity be) throws Exception {
        return ((Number) call(call(be, "getEnergy"), "getEnergyStored")).intValue();
    }

    static int maMax(BlockEntity be) throws Exception {
        return ((Number) call(call(be, "getEnergy"), "getMaxEnergyStored")).intValue();
    }

    static void maSetEnergy(BlockEntity be, int n) throws Exception {
        call(call(be, "getEnergy"), "setEnergyStored", n);
        be.setChanged();
    }

    // ---- energy of any mod: looks for the energy field of the block entity
    static Object store(BlockEntity be) throws Exception {
        for (String n : new String[]{"energyContainer", "energyStorage", "energy", "energyStorageInternal", "storage"}) {
            try {
                Object o = get(be, n);
                if (o != null) return o;
            } catch (NoSuchFieldException e) {
                // next
            }
        }
        return null;
    }

    static Field amount(Object s) throws Exception {
        for (String n : new String[]{"amount", "energy", "stored", "energyStored"}) {
            try {
                Field f = field(s.getClass(), n);
                if (f.getType() == long.class || f.getType() == int.class) return f;
            } catch (NoSuchFieldException e) {
                // next
            }
        }
        return null;
    }

    static String setAnyEnergy(BlockEntity be, long n) {
        try {
            for (Class<?> c = be.getClass(); c != null; c = c.getSuperclass()) for (Field g : c.getDeclaredFields()) if (g.getName().equals("energy") && (g.getType() == int.class || g.getType() == long.class)) {
                g.setAccessible(true);
                if (g.getType() == long.class) g.setLong(be, n);
                else g.setInt(be, (int) n);
                be.setChanged();
                return "ok";
            }
            Object s = store(be);
            if (s == null) return "no energy field in " + be.getClass().getSimpleName();
            Field f = amount(s);
            if (f == null) return "no amount field in " + s.getClass();
            if (f.getType() == long.class) f.setLong(s, n);
            else f.setInt(s, (int) n);
            be.setChanged();
            return "ok";
        } catch (Exception e) {
            return e.toString();
        }
    }

    static long anyEnergy(BlockEntity be) {
        try {
            for (Class<?> c = be.getClass(); c != null; c = c.getSuperclass()) for (Field g : c.getDeclaredFields()) if (g.getName().equals("energy") && (g.getType() == int.class || g.getType() == long.class)) {
                g.setAccessible(true);
                return ((Number) g.get(be)).longValue();
            }
            Object s = store(be);
            Field f = s == null ? null : amount(s);
            return f == null ? -1 : ((Number) f.get(s)).longValue();
        } catch (Exception e) {
            return -2;
        }
    }

    // ---- Neruina (catches exceptions in ticks and stops the block)
    static Object neruina() throws Exception {
        Object n = Class.forName("com.bawnorton.neruina.Neruina").getMethod("getInstance").invoke(null);
        return call(n, "getTickHandler");
    }

    static boolean errored(BlockEntity be) {
        try {
            Object h = neruina();
            for (Method m : h.getClass().getDeclaredMethods()) {
                if (m.getName().equals("isErrored") && m.getParameterCount() == 1 && m.getParameterTypes()[0].isInstance(be)) {
                    m.setAccessible(true);
                    return (Boolean) m.invoke(h, be);
                }
            }
        } catch (Exception e) {
            MaTest.LOG.warn("[ma] neruina: {}", e.toString());
        }
        return false;
    }

    static List<?> recent() throws Exception {
        return (List<?>) get(neruina(), "recentErrors");
    }

    static void clearErrors() throws Exception {
        recent().clear();
    }

    static String bid(BlockEntity be) {
        return be == null ? "none" : BuiltInRegistries.BLOCK_ENTITY_TYPE.getKey(be.getType()).toString();
    }

    static String rid(RecipeHolder<?> h) {
        return h.id().identifier().toString();
    }

    List<RecipeHolder<?>> recipes(RecipeType<?> t) {
        List<RecipeHolder<?>> l = new ArrayList<>();
        for (RecipeHolder<?> h : srv.getRecipeManager().getRecipes()) if (h.value().getType() == t) l.add(h);
        l.sort(Comparator.comparing(M::rid));
        return l;
    }

    @Override
    public abstract void run(String args) throws Exception;
}
