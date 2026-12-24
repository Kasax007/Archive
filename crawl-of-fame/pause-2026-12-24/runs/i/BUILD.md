# Hand-over of lane I (ROOMS2A), written by the lead
The owner paused everything on 24.12. at 17:45 UTC, in the middle of leg 1. The engineer wrote no hand-over; below is a digest of what they did last.
Start with `git status`, `git diff` and the new files (`src/main/java/net/kasax/crawl/games/`, `world/BonusRooms.java`): all of it is real, unfinished work. Go on from there, do not start over.
Nothing of this lane has been run in the game yet; no run is queued.

# The last steps of the engineer before you (newest last)

17:29 DID Bash: cd /home/user/wt/i && cat tools/dev/layout.sh; sed -n 25,188p src/main/java/net/kasax/crawl/layout/LayoutRender.java; grep -n "LayoutGenerator.generate\|Plans.open(" -r src --include=*.java | grep -v "^src/gametest" ; grep -rn "Plans.open(\|LayoutGenerator.generate" src/gametest --include=*.java | wc -l; cat tools/dev/jc.sh | head -30; grep -n "static" src/main/java/net/kasax/crawl/layout/Rng.java
      GOT #!/bin/sh
# Offline preview of the floor layout generator (no game needed).
#   tools/dev/layout.sh png <seed> <out.png> [field=value ...]     one pixel per block, scaled x2
#   tools/dev/layout.sh stats <count> [field=value ...]            failures, time, ave [...] 0
	n=$(wc -l < "$OUT/$1.list")
	key=$({ echo "$below $JAVAC $3"; xargs -d '\n' sha1sum < "$OUT/$1.list"; } | sha1sum | cut -c1-40)
	if [ -z "$CRAWL_JC_ALL" ] && [ "$(cat "$OUT/$1.ok" 2>/dev/null)" = "$key" ]; then
		echo "== $1: ok ($n files, unchanged)"
53:	public static Rng of(long seed, long salt) {
57:	public static long mix(long z) {
17:30 DID Bash: cd /home/user/wt/i && python3 - <<'E'
import re
def sub(p,a,b,n=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,n))
L='src/main/java/net/kasax/crawl/layout/'
sub(L+'RoomType.java','''	/** Winner's exit after the floor boss. */
	EXIT(1, true);''','''	/** Winner's exit after the floor boss. */
	EXIT(1, true),
	/** Bonus round: a game of the show (module games). Always a dead end with one  [...] 2,1x1
tools/dev/layout.sh png 77 /tmp/i/l.png $C bonus=1x1,2x2,1x2,1x1 || { mkdir -p /tmp/i; tools/dev/layout.sh png 77 /tmp/i/l.png $C bonus=1x1,2x2,1x2,1x1; }
      GOT for (int i = list.size() - 1; i > 0; i--) {
			int j = nextInt(i + 1);
			T t = list.get(i);
			list.set(i, list.get(j));
			list.set(j, t);
		}
	}

	public <T> T pick(List<T> list) {
		return list.get(nextInt(list.size()));
	}

	/** An independent generator d [...] ntrinsic=_base64_encodeBlock,_base64_decodeBlock
Picked up _JAVA_OPTIONS: -XX:+UnlockDiagnosticVMOptions -XX:DisableIntrinsic=_base64_encodeBlock,_base64_decodeBlock
30x30 tiles, 141 rooms, 172 corridor tiles, max depth 55, attempt 0
  ENTRY 1  SAFE 4  STAIRS 3  COMBAT 113  BOSS 6  ZONE_BOSS 1  VAULT 3  SECRET 2  SHRINE 2  TRAP 2  BONUS 4
17:31 DID Bash: cd /tmp/i && python3 -c "
from PIL import Image
im=Image.open('/tmp/i/l.png'); im.resize((960,960)).save('/tmp/i/l2.png')"; cd /home/user/wt/i/src/main/java/net/kasax/crawl; grep -rn "GreenRooms\.\(targetable\|inside\|peacefulAt\)" --include=*.java . | cut -c1-190; grep -rn "switch (.*type" --include=*.java . ../../../../../client | cut -c1-170; cat mob/Director.java | sed -n 100,330p
17:31 DID Read: /tmp/i/l2.png
      GOT ./sidekick/Sidekicks.java:339:			if (enabled() && GreenRooms.inside(p)) comeBack(p, m);
./sidekick/SidekickHooks.java:18:		if (GreenRooms.inside(p)) return damage;
./sidekick/Sidekick.java:372:		if (!bypass && GreenRooms.inside(this)) return false;
./sidekick/ [...] number) + Math.min(3, plan.depth(tile[0], tile[1]) * 4 / Math.max(1, plan.maxDepth)) + bonus(run, fs);
		boolean pair = RANDOM.nextBoolean();
		for (int i = 0; i < (pair ? 2 : 1); i++) {
			CrawlMonster m = spawnNear(level, pair ? f.minion() : f.regular(), at, 1, lvl, cast, null, null);
			if (m != null) m.belongTo(run.id, fs.number, -1);
      GOT (picture)
17:31 DID Bash: cd /home/user/wt/i/src/main/java/net/kasax/crawl && grep -hno 'public static.*Block [A-Z_, ]*;' world/block/SetBlocks.java world/block/StudioBlocks.java world/block/WorldBlocks.java; grep -hn 'Reg.block' world/block/SetBlocks.java world/block/StudioBlocks.java | cut -c1-200; cat world/block/PropBlock.java | sed -n 25,200p; ls /home/user/wt/i/tools/lib /home/user/wt/i/tools/content/canteen; cat /home/user/ref/runs/*/BUILD.md 2>/dev/null | grep -il "bonus" | head
17:31 DID Bash: cd /home/user/wt/i/tools && sed -n 1,80p lib/README* 2>/dev/null; grep -n "^def \|^class " lib/*.py | cut -c1-160; sed -n 1,140p content/canteen/blocks.py
      GOT 33:public static Block STAGE_TAPE, BLACK_BOX_FLOOR, SCENERY_FLAT, DRAPE, PAINTED_TRIM, TRUSS, CATWALK_GRATING, GOLD_TRIM, FOOTLIGHT, AUDIENCE_CUTOUT;
22:public static Block CURTAIN, GOLD_CURTAIN, SET_GATE, CRACKED_WALL, MARQUEE_BULB;
43:		STAGE_TAPE = Reg.bloc [...]  {
		return state.rotate(mirror.getRotation(state.getValue(FACING)));
	}
}
/home/user/wt/i/tools/content/canteen:
blockview.py
cook.py
dishes.py
food.py
kitchen.py
sounds.py
texts.py

/home/user/wt/i/tools/lib:
README.md
__init__.py
assets.py
extrude.py
gui.py
loot26.py
nbt.py
paths.py
preview.py
sprite.py
stock.py
tex.py
(standard input)
      GOT Exit code 2
# tools/lib – asset library (Python 3 + Pillow)

Writes 26.3 resource and data files into a module folder `src/main/modules/<module>/` (module `resources` means
`src/main/resources`). Namespace `crawloffame`; ids without a namespace get it. Vanilla [...] (img, module, rel):
lib/tex.py:255:def save_animated(frames, module, rel, frametime=4, interpolate=False):
lib/tex.py:270:def load(ident):
lib/tex.py:276:def sheet(items, out_png, scale=6, cols=8, label=True):
lib/tex.py:305:def tile_preview(item, out_png, n=3, scale=6):
sed: can't read content/canteen/blocks.py: No such file or directory
17:31 DID Bash: cd /home/user/wt/i && git add -A && git commit -qm "Add bonus rooms to the layout: dead ends in solid ground, the rest of the floor stays the same

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Fk46danY3K4UfAnhvNcHi6"; cat tools/content/canteen/blockview.py | head -60; grep -n "^def " tools/content/canteen/blockview.py tools/content/canteen/kitchen.py; sed -n 1,130p tools/content/canteen/kitchen.py; cat tools/content/canteen/sounds.py | head -90
17:31 DID Bash: cd /home/user/wt/i && grep -n "Set<\|registerThemed\|Backlot.outdoor" -r src/main/java/net/kasax/crawl/world/paint/*.java | cut -c1-200 | head -80; grep -n "bonus\|class RunConfig" -n src/main/java/net/kasax/crawl/run/RunConfig.java; sed -n 1,135p src/main/java/net/kasax/crawl/run/RunConfig.java
      GOT """A small software view of block models (elements, faces, UVs, the game's face shading) to look at props without the
game: python3 tools/content/canteen/blockview.py <out.png> <model> [<model> ...] (models of src/main/modules/*/assets,
'crawloffame:block/x' o [...] 0.05), 2600, 1.2) * perc(0.05, 0.0003, 0.012) * 0.9
            rattle = [(bandpass(noise(0.02), 3800, 3) * perc(0.02, 0.0003, 0.006) * 0.4 / (k + 1), 0.09 + k * 0.06) for k in range(4)]
            return reverb(mix(1.2, (thump, 0), (ring, 0.002), (crack, 0), *rattle), 0.4, 0.16)
        return make

    def wipe():
        dsp.seed(990)
      GOT src/main/java/net/kasax/crawl/world/paint/Arcade.java:66:		Painters.registerThemed(THEME, RoomType.COMBAT, (ctx, c) -> {
src/main/java/net/kasax/crawl/world/paint/Arcade.java:71:		Painters.registerThemed(THEME, RoomType.BOSS, ArcadeStages::district);
src/main/ [...] first floor with sponsor offers: the configured one, capped at the deepest floor of a run. */
	public int sponsorFloor() {
		return Math.min(sponsorsFromFloor, lastFloor());
	}

	/** The deepest floor of a run: the configured number, capped at the depths that exist. */
	public int lastFloor() {
		return Math.min(floors, Places.DEPTHS);
	}
17:32 DID Bash: cd /home/user/wt/i && grep -rn "roomHeight\|new Theme(" src/main/java/net/kasax/crawl/world/theme/*.java | cut -c1-200 | head -40; sed -n 1,60p src/main/java/net/kasax/crawl/world/paint/Backlot.java | grep -n "outdoor" ; grep -n "static boolean outdoor" -A8 src/main/java/net/kasax/crawl/world/paint/Backlot.java; cat src/main/java/net/kasax/crawl/canteen/Seats.java | sed -n 25,140p; cat src/main/java/net/kasax/crawl/audio/Sfx.java | tail -60; cat src/main/java/net/kasax/crawl/setpiece/mixin/*.java | grep -v import; grep -n "AttackBlockCallback" -r src/main/java | head
17:32 DID Bash: cd /home/user/wt/i && python3 - <<'E'
def sub(p,a,b,n=1):
    s=open(p).read(); assert a in s,(p,a); open(p,'w').write(s.replace(a,b,n))
W='src/main/java/net/kasax/crawl/'
open(W+'world/BonusRooms.java','w').write('''package net.kasax.crawl.world;

import net.kasax.crawl.layout.Room;
import net.kasax.crawl.layout.RoomType;
import net.kasax.crawl.world.paint.Canvas;
import net.kasax.crawl.world.paint.RoomContext;
impo [...] RoundsLarge = Math.clamp(bonusRoundsLarge, 0, 6);
''')
E
sed -n 40,75p src/main/java/net/kasax/crawl/world/paint/HighRoller.java; tools/dev/jc.sh 2>&1 | tail -8
      GOT src/main/java/net/kasax/crawl/world/theme/ArcadeTheme.java:67:		return new Theme(ID, pal, 6, 5,
src/main/java/net/kasax/crawl/world/theme/ArchiveTheme.java:66:		return new Theme(ID, pal, 6, 5,
src/main/java/net/kasax/crawl/world/theme/ColdTheme.java:66:		retur [...] pieceModule.java:72:		net.fabricmc.fabric.api.event.player.AttackBlockCallback.EVENT.addPhaseOrdering(phase, net.fabricmc.fabric.api.event.Event.DEFAULT_PHASE);
src/main/java/net/kasax/crawl/setpiece/SetpieceModule.java:73:		net.fabricmc.fabric.api.event.player.AttackBlockCallback.EVENT.register(phase, (player, level, hand, pos, dir) -> {
      GOT private HighRoller() {
	}

	public static void register() {
		Painters.registerThemed(THEME, RoomType.COMBAT, (ctx, c) -> {
			CombatLooks.paint(ctx, c);
			character(ctx, c, CombatLooks.look(ctx));
			roomWheel(ctx, c);
		});
		Painters.registerThemed(THEME,  [...] l/client/map/MapDraw.java:43: error: the switch expression does not cover all possible input values
		return switch (type) {
		       ^
/home/user/wt/i/src/client/java/net/kasax/crawl/client/map/MapDraw.java:61: error: the switch expression does not cover all possible input values
		String name = switch (type) {
		              ^
2 errors
17:33 DID Bash: cd /home/user/wt/i/src/main/java/net/kasax/crawl && sed -n 1,200p item/ThrowingKnifeItem.java | grep -v ^import; ls item/entity; sed -n 1,140p item/entity/ThrownKnife.java | grep -v ^import; cat canteen/Seat.java | grep -v ^import; grep -n "split" item/MonsterDrops.java mob/CrawlMonster.java profile/*.java | head -20; grep -rn "cosmetic" --include=*.java . | head -5
17:33 DID Bash: cd /home/user/wt/i/src/client/java/net/kasax/crawl/client && grep -rln "KnifeRenderer\|ThrownKnife" . ; cat item/*Knife*Renderer*.java | grep -v ^import | head -90; sed -n 25,140p map/MapDraw.java; grep -rn "KeyHint\.\|hint(" setpiece/*.java | head -20; ls setpiece mob show ui; grep -n "roomDone\|public static" ../../../../../../main/java/net/kasax/crawl/map/Maps.java
17:33 DID Bash: cd /home/user/wt/i && cat src/client/java/net/kasax/crawl/client/setpiece/SearchHud.java 2>/dev/null | head -220 || true; ls src/client/java/net/kasax/crawl/client/setpiece; grep -n "ROOM_LINES\|MARKS" -r src/client/java | head; sed -n 180,240p src/client/java/net/kasax/crawl/client/map/MapScreen.java; grep -n "done\|Done" src/main/java/net/kasax/crawl/map/MapServer.java | head -20
      GOT ./item/KnifeRenderer.java
./item/ItemClient.java
package net.kasax.crawl.client.item;


/**
 * A thrown knife in flight: the knife's own model (not a sprite facing the camera), turned along its path and
 * tumbling end over end, about two and a half turns a se [...] s(MinecraftServer server, int runId, int floor, int tx, int tz, int radius) {
77:	public static int revealAll(MinecraftServer server, int runId, int floor) {
83:	public static boolean explored(MinecraftServer server, int runId, int floor, int tx, int tz) {
89:	public static int exploredCount(MinecraftServer server, int runId, int floor) {
      GOT package net.kasax.crawl.client.setpiece;

import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.hud.VanillaHudElements;
import net.kasax.crawl.CrawlMod;
import net.kasax.crawl.client.mob.B [...] ng.
	 */
	public interface SideNote {
		/** Height in pixels for a panel of inner width w (0 = nothing to show now). */
		int height(Font font, int w);

		void draw(GuiGraphicsExtractor g, Font font, int x, int y, int w);
	}

	public static @Nullable SideNote sideNote;
278:			if (Maps.roomDone.test(fs, id)) flags |= MapPayloads.ROOM_DONE;
      GOT package net.kasax.crawl.item;


/** Throwing knives: right click throws one ({@link ThrownKnife}); trains Throwing. */
public class ThrowingKnifeItem extends Item {
	public ThrowingKnifeItem(Properties properties) {
		super(properties);
	}

	@Override
	public  [...] lit copy dies its own small death (its plan's death.half): it has nothing left to split
mob/CrawlMonster.java:871:			if (split && Deaths.own(kind.id())) motion(Motion.DEATH, 1, Blows.deathTicks(kind.id()) + 10);
mob/CrawlMonster.java:960:		out.putBoolean("Split", split);
mob/CrawlMonster.java:985:		split = in.getBooleanOr("Split", false);
17:34 DID Bash: cd /home/user/wt/i && sed -n 80,125p src/main/java/net/kasax/crawl/show/Emcee.java; grep -n "Emcee\.\|Crowd\.\|Hype\.\|Stats\.\|Crates\.\|Coins\.\|Fans\." src/main/java/net/kasax/crawl/setpiece/bounty/Bounties.java src/main/java/net/kasax/crawl/setpiece/rescue/Rescues.java | cut -c1-230; head -40 tools/content/voice/lines/emcee_more.txt; tail -20 tools/content/voice/lines/emcee_more.txt; sed -n 1,60p tools/content/setpiece/bounty.py | head -80; sed -n 1,60p src/main/java/net/kasax/crawl/run/RunManager.java | grep public; sed -n 28,60p src/main/java/net/kasax/crawl/profile/ProfileEvents.java
17:34 DID Bash: cd /home/user/wt/i && sed -n 1,75p src/main/java/net/kasax/crawl/setpiece/SearchBlock.java | grep -v ^import; grep -n "attack\|onProjectileHit" -r src/main/java --include=*.java | grep "protected void\|public void" | head; sed -n 1,60p src/main/java/net/kasax/crawl/world/block/Boxes.java; grep -n "static" src/main/java/net/kasax/crawl/setpiece/SetpieceEvents.java src/main/java/net/kasax/crawl/world/Cells.java; sed -n [...] d; cat src/main/resources/fabric.mod.json | grep -n mixin; cat src/main/modules/setpiece/*.mixins.json src/main/resources/*setpiece*.json 2>/dev/null | head -20
      GOT .append(Component.translatable("crawloffame.show.emcee.mark").withStyle(s -> s.withColor(GOLD).withBold(true)))
				.append(Component.literal(" » ").withStyle(ChatFormatting.DARK_GRAY))
				.append(text.copy().withStyle(s -> s.getColor() == null ? s.withColor( [...] 
	public static final Event<LevelUp> LEVEL_UP = EventFactory.createArrayBacked(LevelUp.class,
			ls -> (p, pr, n) -> { for (LevelUp l : ls) l.onLevelUp(p, pr, n); });
	public static final Event<SkillUp> SKILL_UP = EventFactory.createArrayBacked(SkillUp.class,
			ls -> (p, pr, s, n) -> { for (SkillUp l : ls) l.onSkillUp(p, pr, s, n); });
}
      GOT package net.kasax.crawl.setpiece;



/**
 * A searchable prop (task ROOMS1): holding use searches it ({@link Searches}). The server never changes {@link #SEARCHED}
 * in the dungeon: each crawler's client shows the props they searched themselves as searched ({ [...] fame-sidekick.mixins.json",
36:		"crawloffame-setpiece.mixins.json",
37:		"crawloffame-canteen.mixins.json",
38:		"crawloffame-ui.mixins.json"
{
	"required": true,
	"package": "net.kasax.crawl.setpiece.mixin",
	"compatibilityLevel": "JAVA_25",
	"mixins": [
		"PlayerStrikeMixin"
	],
	"client": [],
	"injectors": {
		"defaultRequire": 1
	}
}
17:35 DID Bash: cd /home/user/wt/i && ls src/main/modules/setpiece src/main/resources; cat src/main/java/net/kasax/crawl/show/prop/HallOfFameBlockEntity.java | sed -n 26,110p; G=src/main/java/net/kasax/crawl/games; mkdir -p $G/mixin src/client/java/net/kasax/crawl/client/games src/main/modules/games tools/content/games
cat > $G/Stage.java <<'E'
package net.kasax.crawl.games;

import net.kasax.crawl.layout.Dir;
import net.kasax.crawl [...] void sound(Level level, BlockPos pos, String name, float volume, float pitch) {
		Sfx.at(level, pos, "games." + name, SoundSource.BLOCKS, volume, pitch);
	}
}
E
      GOT src/main/modules/setpiece:
assets
data

src/main/resources:
assets
crawloffame-audio.mixins.json
crawloffame-canteen.mixins.json
crawloffame-item.mixins.json
crawloffame-magic.mixins.json
crawloffame-mob.mixins.json
crawloffame-npc.mixins.json
crawloffame-prof [...] .getStringOr("top", "");
		top = s.isEmpty() ? List.of() : List.of(s.split("\n"));
	}

	@Override
	public Packet<ClientGamePacketListener> getUpdatePacket() {
		return ClientboundBlockEntityDataPacket.create(this);
	}

	@Override
	public CompoundTag getUpdateTag(HolderLookup.Provider registries) {
		return saveCustomOnly(registries);
	}
}
17:35 DID Bash: cd /home/user/wt/i && G=src/main/java/net/kasax/crawl/games; grep -n "void inventoryTick" -A3 /home/user/ref/mcsrc/net/minecraft/world/item/Item.java; grep -n "isPickable\|getPickRadius\|canBeHitByProjectile\|saveAsPassenger\|boolean addTag\|entityTags\|getTags" /home/user/ref/mcsrc/net/minecraft/world/entity/Entity.java; grep -n "canHitEntity\|getDefaultGravity" /home/user/ref/mcsrc/net/minecraft/world/entity/projec [...] .java | head -30; sed -n 60,100p src/main/java/net/kasax/crawl/setpiece/SetpieceModule.java; tail -40 src/main/java/net/kasax/crawl/canteen/CanteenCommands.java
      GOT 303:	public void inventoryTick(final ItemStack itemStack, final ServerLevel level, final Entity owner, final @Nullable EquipmentSlot slot) {
304-	}
305-
306-	public void onCraftedBy(final ItemStack itemStack, final Player player) {
405:	public Set<String> enti [...] ockPos q : BlockPos.betweenClosed(p.blockPosition().offset(-3, -1, -3), p.blockPosition().offset(3, 1, 3))) {
			if (!Seats.isSeat(p.level().getBlockState(q))) continue;
			if (best == null || q.distSqr(p.blockPosition()) < best.distSqr(p.blockPosition())) best = q.immutable();
		}
		return best != null && Seats.sit(p, best) ? 1 : 0;
	}
}
17:35 DID Bash: cd /home/user/wt/i && git status --short | head -30; git log --oneline -3; git diff src/client | head -40; ls /home/user/ref/runs/i 2>/dev/null; sed -n 35,75p src/client/java/net/kasax/crawl/client/map/MapDraw.java
17:35 DID Bash: cd /home/user/wt/i && cat src/main/java/net/kasax/crawl/mob/GreenRooms.java | sed -n 20,260p; sed -n 60,330p src/main/java/net/kasax/crawl/mob/Director.java
17:35 DID Bash: cd /home/user/wt/i && cat src/main/java/net/kasax/crawl/canteen/Seats.java src/main/java/net/kasax/crawl/canteen/Seat.java | grep -v ^import; sed -n 1,200p src/main/java/net/kasax/crawl/canteen/CanteenModule.java | grep -v ^import; cat src/main/java/net/kasax/crawl/world/map/Maps.java 2>/dev/null | grep -v ^import | head -230 || grep -rl "class Maps" src/main/java
      GOT M src/main/java/net/kasax/crawl/run/FloorState.java
 M src/main/java/net/kasax/crawl/run/RunConfig.java
 M src/main/java/net/kasax/crawl/run/RunFlow.java
 M src/main/java/net/kasax/crawl/world/Plans.java
 M src/main/java/net/kasax/crawl/world/paint/Painters.ja [...] e STAIRS -> "stairs";
			case BOSS, ZONE_BOSS, FLOOR_BOSS -> "boss";
			case VAULT -> "vault";
			case SECRET -> "secret";
			case SHOP -> "shop";
			case SHRINE -> "shrine";
			case TRAP -> "trap";
			case OBJECTIVE -> "objective";
			case EXIT -> "exit";
			case COMBAT -> null;
		};
		return name == null ? null : sprite("icon/" + name);
      GOT /**
 * Green rooms (peaceful room types: entry, green room, booths, shops, inhabitants, exit): monsters never target a
 * crawler inside, do not path in, are pushed out through the nearest doorway when they get in, and crawlers inside
 * take no damage from mo [...] number) + Math.min(3, plan.depth(tile[0], tile[1]) * 4 / Math.max(1, plan.maxDepth)) + bonus(run, fs);
		boolean pair = RANDOM.nextBoolean();
		for (int i = 0; i < (pair ? 2 : 1); i++) {
			CrawlMonster m = spawnNear(level, pair ? f.minion() : f.regular(), at, 1, lvl, cast, null, null);
			if (m != null) m.belongTo(run.id, fs.number, -1);
      GOT package net.kasax.crawl.canteen;



/**
 * Sitting: the canteen chair, every sofa and the folding and director's chairs of the sets are seats. Use one to sit
 * (it must be free and have room above it), sneak to stand. A meal eaten sitting lasts a fifth longer [...] , 0, 0).lean(0)
				.build());
	}

	private static void joined(ServerPlayer p) {
		CanteenNet.sendMenu(p);
		CanteenNet.sendKnown(p);
		var m = Runs.member(p);
		if (m != null) CanteenNet.syncMeal(p, m);
		// a seat does not outlive a relog: whoever comes back riding one stands up
		if (p.getVehicle() instanceof Seat) p.stopRiding();
	}
}
17:36 DID Bash: cd /home/user/wt/i && F=$(grep -rl "class Maps\b" src/main/java); echo $F; grep -v ^import $F | head -190; grep -rn "roomDone" src/main/java | head; grep -v ^import src/main/java/net/kasax/crawl/world/BonusRooms.java; grep -n "BONUS\|bare\|BARE" src/main/java/net/kasax/crawl/world/paint/Painters.java
17:36 DID Bash: cd /home/user/wt/i && grep -n "public" src/main/java/net/kasax/crawl/run/Runs.java src/main/java/net/kasax/crawl/run/RunState.java src/main/java/net/kasax/crawl/run/FloorState.java src/main/java/net/kasax/crawl/run/Member.java | cut -d: -f1,3- | sed 's#src/main/java/net/kasax/crawl/run/##' | cut -c1-190; cat src/main/java/net/kasax/crawl/run/RunEvents.java | grep -n "void\|public static final"; cat src/main/java/net/ [...] en/BoardEntity.java; cat src/main/java/net/kasax/crawl/canteen/DishListener.java 2>/dev/null || sed -n 80,170p src/main/java/net/kasax/crawl/canteen/Dishes.java
17:36 DID Bash: cd /home/user/wt/i && grep -v ^import src/main/java/net/kasax/crawl/world/paint/RoomContext.java | head -150; grep -v ^import src/main/java/net/kasax/crawl/world/paint/Frame.java; grep "public\|static" src/main/java/net/kasax/crawl/world/paint/Shell.java src/main/java/net/kasax/crawl/world/paint/Canvas.java| cut -d: -f2 ; grep -n "public static" src/main/java/net/kasax/crawl/world/block/SetBlocks.java | head -60; gre [...] /crawl/setpiece/mixin/PlayerStrikeMixin.java; grep -n "createBlockStateDefinition\|class PropBlock" -A6 src/main/java/net/kasax/crawl/world/block/PropBlock.java
      GOT src/main/java/net/kasax/crawl/map/Maps.java
package net.kasax.crawl.map;



/**
 * The map's API for other modules: reveal tiles of a floor to the whole cast of a run (a district, a square around a
 * tile, the whole floor, or any tiles). Revealed tiles count  [...] al(() -> false);
65:	 * may register a painter for {@link RoomType#BONUS} itself instead; then only that one runs.
69:		RoomPainter own = themed.get(RoomType.BONUS);
72:		BARE.set(true);
76:			BARE.set(false);
91:			case BONUS -> base + 2;
100:		if (ctx.room.type == RoomType.BONUS) {
103:			PAINTERS.get(RoomType.BONUS).paint(ctx, canvas);
      GOT Runs.java:public final class Runs {
Runs.java:	public interface Access {
Runs.java:	public interface StairsGate {
Runs.java:	public interface Arrival {
Runs.java:	public record Arrived(net.minecraft.core.BlockPos pos, float yaw) {
Runs.java:	public static void [...] ).getAsString()), strip(in.get(1).getAsString())));
				} catch (RuntimeException e) {
					CrawlMod.LOG.error("canteen: recipe {}: {}", k, e.toString());
				}
			});
			recipes = Map.copyOf(out);
		}

		private static String strip(String id) {
			return id.startsWith("crawloffame:") ? id.substring("crawloffame:".length()) : id;
		}
	}
}
      GOT package net.kasax.crawl.world.paint;



/**
 * Everything a painter knows about the room it draws: plan, room, theme, world position and the doors. Positions are
 * world block coordinates. Painters must decide from this alone (random numbers from {@link #rand [...] Shape north, boolean wall, boolean solid) {
31-		super(properties);
--
39:	protected void createBlockStateDefinition(StateDefinition.Builder<Block, BlockState> builder) {
40-		builder.add(FACING);
41-	}
42-
43-	@Override
44-	public BlockState getStateForPlacement(BlockPlaceContext context) {
45-		Direction face = context.getClickedFace();
17:37 DID Bash: cd /home/user/wt/i && grep -n "TRUSS =\|class Truss" -A12 src/main/java/net/kasax/crawl/world/block/SetBlocks.java | head -50; grep -v ^import src/main/java/net/kasax/crawl/item/ThrowingKnifeItem.java | head -80; F=$(grep -rl "class .*Knife.* extends .*Projectile\|class ThrownKnife" src/main/java | head -1); echo $F; grep -v ^import $F; grep -v ^import src/client/java/net/kasax/crawl/client/item/KnifeRenderer.java; s [...] d; grep -rln "class .*Cosmetic\|unlockCosmetic\|Wardrobe" src/main/java | head; grep -n "public static" $(grep -rl "class Cosmetics\b" src/main/java) | head -30
17:37 DID Bash: cd /home/user/wt/i && grep -v ^import src/client/java/net/kasax/crawl/client/setpiece/SearchHud.java | head -200; grep -v ^import src/client/java/net/kasax/crawl/client/canteen/BoardRenderer.java; grep -v ^import src/client/java/net/kasax/crawl/client/canteen/CanteenClient.java | head -60
17:37 DID Bash: cd /home/user/wt/i && ls src/gametest/java/net/kasax/crawl/gametest | head -80; F=$(ls src/gametest/java/net/kasax/crawl/gametest/*Canteen*.java | head -1); sed -n 1,140p $F; grep -rn "class .*Season\|record Season" -A25 src/main/java/net/kasax/crawl/show/ShowData.java | head -60; grep -rn "rescue\.freed\|bounty\.paid" src/main/java src/client/java tools/content/show src/main/modules --include=*.java --include=*.py --include=*.json | grep -v "setpiece/" | cut -c1-220 | head
      GOT 48:		TRUSS = Reg.blockWithItem("truss", RotatedPillarBlock::new, solid(MapColor.METAL, SoundType.METAL, 3.0F).noOcclusion(), Tabs.Tab.SET);
49-		CATWALK_GRATING = simple("catwalk_grating", MapColor.METAL, SoundType.METAL);
50-		GOLD_TRIM = simple("gold_trim",  [...] rs/ArcadeRule.java:387:	 * ALLOW_DEATH: a crawler of an arcade floor who falls with a token of this floor uses it and stands up again at the
src/main/java/net/kasax/crawl/orientation/OrientationModule.java:120:		ServerLivingEntityEvents.ALLOW_DEATH.register((entity, source, amount) -> {
src/main/java/net/kasax/crawl/orientation/Props.java
      GOT package net.kasax.crawl.client.setpiece;


/**
 * The searching HUD (kit, layer {@code search}): looking at a prop from close shows a chip under the crosshair, "[use]
 * Search · Tool Chest" (a lock: "[sneak] + [use] Pick the lock", searched: the name dimmed); [...] int a = before.height();
				if (a > 0) before.draw(g, font, x, y, w);
				if (hud.height() > 0) hud.draw(g, font, x, y + a + (a > 0 ? 1 : 0), w);
			}

			@Override
			public int minWidth(Font font) {
				return before.minWidth(font);
			}
		};
	}

	private static void offer(CanteenNet.Offer o) {
		Minecraft mc = Minecraft.getInstance();
      GOT ls: cannot access 'src/gametest/java/net/kasax/crawl/gametest': No such file or directory
ls: cannot access 'src/gametest/java/net/kasax/crawl/gametest/*Canteen*.java': No such file or directory
51:	public record Season(UUID id, String name, int floor, long fa [...] nty.paid', 1), 'iron'),
src/main/modules/show/data/crawloffame/crawl/achievements/off_the_hook.json:4:  "stat": "rescue.freed",
src/main/modules/show/data/crawloffame/crawl/achievements/crew_favourite.json:4:  "stat": "rescue.freed",
src/main/modules/show/data/crawloffame/crawl/achievements/wanted_and_found.json:4:  "stat": "bounty.paid",
17:39 DID Bash: cd /home/user/wt/i && G=src/main/java/net/kasax/crawl/games
cat > $G/GameDef.java <<'E'
package net.kasax.crawl.games;

import com.google.gson.JsonArray;
import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import net.kasax.crawl.CrawlMod;
import net.kasax.crawl.item.crate.CrateTier;
import net.fabricmc.fabric.api.resource.v1.ResourceLoader;
import net.minecraft.resources.FileToIdConverter;
import n [...] -n "static.*wardrobe\|unlock" -ri src/main/java/net/kasax/crawl/show/*.java | head; grep -rn "\"cosmetic\"\|cosmetics" src/main/java --include=*.java -il | head
      GOT src/main/java/net/kasax/crawl/layout/LayoutRender.java:125:			Field f = LayoutParams.class.getField(kv[0]);
src/main/java/net/kasax/crawl/games/Games.java:45:		int size = finale ? 2 : net.kasax.crawl.layout.LayoutParams.sizeClass(depth);
53-		open(slot, floor, [...] reached. */
src/main/java/net/kasax/crawl/show/Achievements.java:120:		for (Achievement a : list) if (value + 1e-9 >= a.at()) unlock(server, m, player, a);
src/main/java/net/kasax/crawl/show/Achievements.java:134:		for (Achievement a : list) if (a.matches(ctx)) unlock(server, m, player, a);
src/main/java/net/kasax/crawl/games/GameDef.java
17:39 DID Bash: cd /home/user/wt/i && grep -n "static.*params\|size" src/main/java/net/kasax/crawl/world/Places.java | head -20; grep -n "(\"" src/main/java/net/kasax/crawl/item/crate/CrateKind.java; grep -rn "COSMETIC\|Cosmetic\|vanity" src/main/java --include=*.java | head -5; grep -n "TRIPOD_SPOT =" -A3 src/main/java/net/kasax/crawl/world/block/StudioBlocks.java; grep -n "class.*Payload\|enum Cue" -A30 src/main/java/net/kasax/cra [...] st" src --include=*.java | head -40; grep -n "ops\|createSerializationContext" -r src/main/java --include=*.java | grep -i "itemstack\|OPTIONAL_CODEC" | head -5
      GOT 138:						CrawlMod.LOG.info("world: {} places ({} in the pool)", m.size(), m.values().stream().filter(p -> p.weight() > 0 && !p.finale()).count());
217:			String pin = d - 1 < fixed.size() ? fixed.get(d - 1) : "";
271:	/** The size class of a depth: 0 small (d [...] Context(NbtOps.INSTANCE), stack)
src/main/java/net/kasax/crawl/item/stash/ItemNbt.java:23:		return ItemStack.CODEC.parse(registries.createSerializationContext(NbtOps.INSTANCE), tag)
src/main/java/net/kasax/crawl/show/ShowCommands.java:136:		var stack = new net.minecraft.world.item.ItemStack(net.kasax.crawl.show.prop.ShowProps.FAN_LETTER);
17:40 DID Bash: cd /home/user/wt/i && G=src/main/java/net/kasax/crawl/games
python3 - <<'E'
p='src/main/java/net/kasax/crawl/games/GameDef.java'
s=open(p).read()
s=s.replace("coins, Fans, a crate (or none), and the chance of a piece for the wardrobe","coins, Fans and a crate (or none)").replace("@Nullable CrateTier crate, double cosmetic)","@Nullable CrateTier crate)")
s=s.replace("crate,\n				o.has(\"cosmetic\") ? o.get(\"cosmetic\ [...] nt/java/net/kasax/crawl/client/canteen/CookRenderer.java | head -3; grep -n "getIntArray" /home/user/ref/mcsrc/net/minecraft/world/level/storage/ValueInput.java
      GOT static Tag save(HolderLookup.Provider registries, ItemStack stack) {
	static ItemStack load(HolderLookup.Provider registries, Tag tag) {

	/** Rooms of at least this height are halls: upper wall, high windows, trusses, lamps on chains. */
	public static final  [...] all((school, cue) -> new MagicSounds.Sound(Sfx.of("magic." + school.name().toLowerCase(Locale.ROOT) + "."
54:		CrawlCommands.register(root -> root.then(Commands.literal("credits").executes(c -> {
55:			c.getSource().sendSuccess(() -> Component.translatable("crawloffame.audio.credits"), false);
50:	Optional<int[]> getIntArray(String name);
17:42 DID Bash: cd /home/user/wt/i && G=src/main/java/net/kasax/crawl/games
cat > $G/GameLog.java <<'E'
package net.kasax.crawl.games;

import net.kasax.crawl.run.FloorState;
import net.kasax.crawl.run.RunState;
import net.minecraft.nbt.CompoundTag;

import java.util.UUID;

/**
 * What is saved about the bonus rounds: per floor and room who played it with which medal (and what still waits on the
 * plinth), per run the cast's best s [...] ) + 0.8, m.getZ(), 10, 0.3, 0.5, 0.3, 0.02);
			m.discard();
		}
		if (light != null && level.getEntity(light) != null) level.getEntity(light).discard();
	}
}
E
      GOT (Bash completed with no output)
