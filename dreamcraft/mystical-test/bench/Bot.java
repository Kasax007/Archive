package net.kasax.matest;

import com.mojang.authlib.GameProfile;
import io.netty.channel.embedded.EmbeddedChannel;
import net.minecraft.core.UUIDUtil;
import net.minecraft.network.Connection;
import net.minecraft.network.chat.Component;
import net.minecraft.network.protocol.Packet;
import net.minecraft.network.protocol.PacketFlow;
import net.minecraft.network.protocol.common.ClientboundDisconnectPacket;
import net.minecraft.network.protocol.common.ClientboundKeepAlivePacket;
import net.minecraft.network.protocol.common.ServerboundKeepAlivePacket;
import net.minecraft.network.protocol.game.ClientboundPlayerPositionPacket;
import net.minecraft.network.protocol.game.ClientboundSystemChatPacket;
import net.minecraft.network.protocol.game.ServerboundAcceptTeleportationPacket;
import net.minecraft.network.protocol.game.ServerboundPlayerLoadedPacket;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.server.network.CommonListenerCookie;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

/** A player that really joins (player list, join events, player data), with an in-memory connection that answers like a client. */
public final class Bot {
    public final String name;
    public final Connection conn;
    public final EmbeddedChannel ch;
    public ServerPlayer p;
    public final List<String> chat = new ArrayList<>();
    public final Map<String, Integer> packets = new HashMap<>();
    public long bytesHint;
    public boolean gone;
    public static volatile boolean joining;

    private Bot(String name, ServerPlayer p, Connection conn, EmbeddedChannel ch) {
        this.name = name;
        this.p = p;
        this.conn = conn;
        this.ch = ch;
    }

    /** Server thread only. */
    public static Bot join(MinecraftServer s, String name) {
        GameProfile gp = new GameProfile(UUIDUtil.createOfflinePlayerUUID(name), name);
        CommonListenerCookie cookie = CommonListenerCookie.createInitial(gp, false);
        ServerPlayer p = new ServerPlayer(s, s.overworld(), gp, cookie.clientInformation());
        try {   // the position and data of the last visit, like the login does
            var problems = new net.minecraft.util.ProblemReporter.Collector();
            var data = s.getPlayerList().loadPlayerData(p.nameAndId());
            if (data.isPresent()) {
                p.load(net.minecraft.world.level.storage.TagValueInput.create(problems, s.registryAccess(), data.get()));
                MaTest.LOG.info("[ma] {} loads its player data", name);
            }
        } catch (Throwable t) {
            MaTest.LOG.warn("[ma] player data of {}: {}", name, t.toString());
        }
        Connection c = new Connection(PacketFlow.SERVERBOUND);
        EmbeddedChannel ch = new EmbeddedChannel(c);
        Bot b = new Bot(name, p, c, ch);
        joining = true;
        try {
            s.getPlayerList().placeNewPlayer(c, p, cookie);
        } finally {
            joining = false;
        }
        b.pump();
        p.connection.handleAcceptPlayerLoad(new ServerboundPlayerLoadedPacket());
        MaTest.BOTS.add(b);
        return b;
    }

    /** Reads what the server sent and answers what a client must answer. */
    public void pump() {
        Object o;
        for (int n = 0; n < 3000 && (o = ch.readOutbound()) != null; n++) handle(o);
    }

    private void handle(Object o) {
        if (o instanceof net.minecraft.network.protocol.BundlePacket<?> bundle) {
            for (Packet<?> x : bundle.subPackets()) handle(x);
            return;
        }
        packets.merge(o.getClass().getSimpleName(), 1, Integer::sum);
        if (o instanceof ClientboundKeepAlivePacket k) p.connection.handleKeepAlive(new ServerboundKeepAlivePacket(k.getId()));
        else if (o instanceof ClientboundPlayerPositionPacket t && !gone) {
            p.connection.resetPosition();   // a real client answers after the next tick, which does this
            p.connection.handleAcceptTeleportPacket(new ServerboundAcceptTeleportationPacket(t.id(), p.getX(), p.getY(), p.getZ(), p.getYRot(), p.getXRot()));
        }
        else if (o instanceof ClientboundSystemChatPacket m) {
            chat.add(m.content().getString());
        } else if (o instanceof ClientboundDisconnectPacket d) {
            MaTest.LOG.info("[ma] {} was disconnected: {}", name, d.reason().getString());
            gone = true;
        }
    }

    /** After each server tick, on the server thread: the part of a connection's tick. */
    void tick() {
        if (gone) return;
        ServerPlayer now = p.level().getServer().getPlayerList().getPlayer(p.getUUID());
        if (now != null) p = now;
        pump();
        p.connection.tick();
        pump();
    }

    /** Server thread only: leaves like a player who quits. */
    public void leave() {
        gone = true;
        MaTest.BOTS.remove(this);
        p.connection.onDisconnect(new net.minecraft.network.DisconnectionDetails(Component.literal("bot leaves")));
    }
}
