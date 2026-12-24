package net.kasax.matest;

import com.mojang.brigadier.arguments.StringArgumentType;
import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerLifecycleEvents;
import net.fabricmc.fabric.api.event.lifecycle.v1.ServerTickEvents;
import net.minecraft.commands.Commands;
import net.minecraft.server.MinecraftServer;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import java.io.File;
import java.net.URL;
import java.net.URLClassLoader;
import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;

/** Test server only: /ma CLASS [args] loads a test class from the folder -Dma.classes and runs it in its own thread. */
public final class MaTest implements ModInitializer {
    public static final Logger LOG = LoggerFactory.getLogger("ma");
    public static volatile MinecraftServer server;
    public static volatile long tick;
    public static final Object TICK = new Object();
    public static final List<Bot> BOTS = new CopyOnWriteArrayList<>();
    /** tick time in ns of the last ticks (ring) */
    public static final long[] NS = new long[24000];
    private static long t0;

    @Override
    public void onInitialize() {
        ServerLifecycleEvents.SERVER_STARTED.register(s -> server = s);
        ServerLifecycleEvents.SERVER_STOPPED.register(s -> {
            server = null;
            BOTS.clear();
        });
        ServerTickEvents.START_SERVER_TICK.register(s -> t0 = System.nanoTime());
        // a test player counts as a client that has all mods of the pack (otherwise Cardinal Components throws it out)
        net.fabricmc.fabric.api.networking.v1.ServerPlayConnectionEvents.INIT.register((h, srv) -> {
            if (!Bot.joining) return;
            try {
                Object addon = net.fabricmc.fabric.impl.networking.server.ServerNetworkingImpl.getAddon(h);
                java.lang.reflect.Field f = Class.forName("net.fabricmc.fabric.impl.networking.PayloadTypeRegistryImpl").getDeclaredField("packetTypes");
                f.setAccessible(true);
                java.lang.reflect.Field g = Class.forName("net.fabricmc.fabric.impl.networking.AbstractChanneledNetworkAddon").getDeclaredField("sendableChannels");
                g.setAccessible(true);
                java.util.Map<?, ?> all = (java.util.Map<?, ?>) f.get(net.fabricmc.fabric.impl.networking.PayloadTypeRegistryImpl.CLIENTBOUND_PLAY);
                @SuppressWarnings("unchecked") java.util.Set<Object> to = (java.util.Set<Object>) g.get(addon);
                for (Object k : all.keySet()) if (!k.toString().endsWith(":config_file")) to.add(k);   // Forge Config API Port expects an entry made while a real client logs in
            } catch (Throwable t) {
                LOG.error("[ma] channels", t);
            }
        });
        ServerTickEvents.END_SERVER_TICK.register(s -> {
            for (Bot b : BOTS) b.tick();
            NS[(int) (tick % NS.length)] = System.nanoTime() - t0;
            synchronized (TICK) {
                tick++;
                TICK.notifyAll();
            }
        });
        CommandRegistrationCallback.EVENT.register((d, r, e) -> d.register(Commands.literal("ma")
                .then(Commands.argument("cls", StringArgumentType.word())
                        .executes(c -> start(c.getSource().getServer(), StringArgumentType.getString(c, "cls"), ""))
                        .then(Commands.argument("args", StringArgumentType.greedyString())
                                .executes(c -> start(c.getSource().getServer(), StringArgumentType.getString(c, "cls"), StringArgumentType.getString(c, "args")))))));
    }

    public static int start(MinecraftServer s, String cls, String args) {
        server = s;
        Thread th = new Thread(() -> {
            long t = System.currentTimeMillis();
            LOG.info("[ma] START {} {}", cls, args);
            int[] r = {0, 0};
            try {
                File dir = new File(System.getProperty("ma.classes", "../tools/classes"));
                URLClassLoader cl = new URLClassLoader(new URL[]{dir.toURI().toURL()}, MaTest.class.getClassLoader()) {
                    @Override
                    protected Class<?> loadClass(String name, boolean resolve) throws ClassNotFoundException {
                        if (name.startsWith("mt.")) {   // test classes always fresh
                            Class<?> c = findLoadedClass(name);
                            return c != null ? c : findClass(name);
                        }
                        return super.loadClass(name, resolve);
                    }
                };
                T test = (T) cl.loadClass("mt." + cls).getConstructor().newInstance();
                test.name = cls;
                try {
                    test.run(args);
                } finally {
                    r[0] = test.pass;
                    r[1] = test.fail;
                }
            } catch (Throwable ex) {
                Throwable c = ex;
                while (c.getCause() != null && (c instanceof java.util.concurrent.ExecutionException || c instanceof java.lang.reflect.InvocationTargetException || c instanceof java.util.concurrent.CompletionException)) c = c.getCause();
                LOG.error("[ma] ERROR in {}: {}", cls, c.toString(), c);
                r[1]++;
            }
            LOG.info("[ma] END {} pass={} fail={} in {} ms", cls, r[0], r[1], System.currentTimeMillis() - t);
        }, "ma-" + cls);
        th.setDaemon(true);
        th.start();
        return 1;
    }
}
