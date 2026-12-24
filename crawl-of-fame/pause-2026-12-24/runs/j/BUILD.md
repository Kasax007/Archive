# Hand-over of lane J (BUILDS1B), written by the lead
The owner paused everything on 24.12. at 17:45 UTC, in the middle of leg 1. The engineer wrote no hand-over; below is a digest of what they did last.
Start with `git log -1`, `git status` and `git diff`: the uncommitted files are real, unfinished work (the item cards, the loadout with two weapon sets). Go on from there, do not start over.
Queued before the pause: `gt1` (state tests), `states` and `boss` (pictures). Ask with `QWAIT=0 /home/user/ref/qwait j`. They use the worktree as it is when they start.

# The last steps of the engineer before you (newest last)

17:35 DID Bash: cd /home/user/wt/j && sed -n 740,896p tools/content/ui/icons.py; sed -n 1,60p tools/content/ui/icons.py; sed -n 80,140p tools/content/build/sounds.py; sed -n 1,60p src/main/java/net/kasax/crawl/show/../mob/MonsterKind.java
      GOT 199
Abilities.java Ability.java ArcadeAbilities.java ArcadeMobs.java Arenas.java Blows.java BossPayloads.java CrawlMonster.java Deaths.java Director.java Floor10Abilities.java Floor10Mobs.java Floor4Abilities.java Floor4Mobs.java Floor5Abilities.java Floor5Mob [...] {'armor': 5}
the_vizier {'armor': 5}
ticket_taker {'armor': 3}
tin_soldier {'armor': 2}
tomb_guard {'armor': 4}
topiary_beast {'armor': 3}
torchbearer {'armor': 0}
trapsmith {'armor': 2}
underreacher {'armor': 1}
understudy {'armor': 1}
usher {'armor': 0}
warehouse_manager {'armor': 8}
wig_crawler {'armor': 0}
wind_up_soldier {'armor': 3}
      GOT Exit code 2
..###########...
.##+#########...
.##+#########...
..##+++++++##...
...##########...
...##+++++###...
...##########...
...##+++++###...
...##########...
...######*****..
...######*ooo**.
...######*ooo**.
....######****..
................
.......... [...] mbda: mix(0.3, *[(highpass(noise(0.03), 3500) * perc(0.03, 0.0005, 0.01) * 0.5, k * 0.04) for k in range(5)])
    T['fan.strike'] = lambda: mix(0.5, *[(whoosh(0.18, 1800, 6000, 647 + k) * 0.7, k * 0.025) for k in range(5)])
    # --- foci
sed: can't read src/main/java/net/kasax/crawl/show/../mob/MonsterKind.java: No such file or directory
17:35 DID Bash: cd /home/user/wt/j && python3 - <<'EOF'
p='tools/content/ui/icons.py'; s=open(p).read()
s=s.replace("""	'pink': ((0xF0, 0x7A, 0xB4, 255), (0xB0, 0x48, 0x7E, 255)),
}
""","""	'pink': ((0xF0, 0x7A, 0xB4, 255), (0xB0, 0x48, 0x7E, 255)),
	# states on a monster (docs/DESIGN.md 5.2): each has a colour of its own, the same as its line and its numbers
	'fire': ((0xF0, 0x8A, 0x3C, 255), (0xC2, 0x4E, 0x24, 255)),
	'chill': ((0 [...] port Image
im=Image.open('/tmp/j/icons.png');print(im.size)
w,h=im.size;im.crop((0,int(h*0.45),w,int(h*0.85))).save('/tmp/j/ic.png')"; git diff --stat | tail -3
      GOT 8981
icons: 82 -> /home/user/wt/j/src/main/modules/ui/assets/crawloffame/textures/gui/ui/icons.png
(1120, 1694)
 .../assets/crawloffame/textures/gui/ui/icons.png   | Bin 2873 -> 4014 bytes
 tools/content/ui/icons.py                          | 195 ++++++++
 23 files changed, 895 insertions(+), 176 deletions(-)
17:35 DID Read: /tmp/j/ic.png
17:35 DID Bash: cd /home/user/wt/j && cat src/client/java/net/kasax/crawl/client/mob/Plates.java; sed -n 1,200p src/client/java/net/kasax/crawl/client/profile/DamageNumbers.java; cat src/client/java/net/kasax/crawl/client/ui/Icons.java
17:35 DID Bash: cd /home/user/wt/j && cat src/client/java/net/kasax/crawl/client/mob/MonsterRenderer.java; sed -n 1,400p src/client/java/net/kasax/crawl/client/mob/BossHud.java; sed -n 1,90p src/client/java/net/kasax/crawl/client/build/MarkFx.java; sed -n 1,200p src/client/java/net/kasax/crawl/client/build/ClientBuild.java
      GOT (picture)
      GOT package net.kasax.crawl.client.mob;

import net.kasax.crawl.mob.CrawlMonster;
import net.kasax.crawl.mob.Monster;
import net.minecraft.client.Minecraft;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.player.Player;
impo [...] ic void draw(GuiGraphicsExtractor g, Icon icon, int x, int y, float a) {
		draw(g, icon, x, y, ARGB.color(Math.round(255 * a), 0xFFFFFF));
	}

	/** Grey (secondary text colour) silhouette for disabled or inactive states. */
	public static void muted(GuiGraphicsExtractor g, Icon icon, int x, int y) {
		draw(g, icon, x, y, 0x99B8B0C4);
	}
}
      GOT <persisted-output>
Output too large (31.6KB). Full output saved to: /root/.claude/projects/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/tool-results/byyqwxav1.txt

Preview (start and end):
package net.kasax.crawl.client.mob;

import com.mojang.blaze3d.verte [...] y: the main hand's move, or the off hand's while sneaking (or when the main hand has none). */
	static void use() {
		Minecraft mc = Minecraft.getInstance();
		if (mc.player == null) return;
		net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking.send(new BuildPayloads.Use(mc.player.isShiftKeyDown()));
	}
}
</persisted-output>
17:35 DID Bash: cd /home/user/wt/j && F=/root/.claude/projects/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/tool-results/byyqwxav1.txt; wc -l $F; sed -n 14,230p $F
17:35 DID Bash: F=/root/.claude/projects/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/tool-results/byyqwxav1.txt; sed -n 230,600p $F
      GOT 761 /root/.claude/projects/-home-user/e2686f39-d632-56d3-aa9e-a2a2f832009c/tool-results/byyqwxav1.txt

/**
 * Renders a monster: its body plan ({@link PlanModel}) with the proportions and texture of its look. Elites are
 * tinted gold, enraged monsters red, sh [...] f a block above the attachment: scale about that point
		pose.pushPose();
		pose.translate(at.x, at.y + 0.5, at.z);
		pose.scale(k, k, k);
		pose.translate(-at.x, -(at.y + 0.5), -at.z);
		super.submitNameDisplay(s, pose, collector, camera);
		pose.popPose();
	}

	@Override
	protected boolean shouldShowName(CrawlMonster m, double distSq) {
      GOT protected boolean shouldShowName(CrawlMonster m, double distSq) {
		if (m.isInvisible() || !m.hasCustomName() || m.flag(CrawlMonster.DISGUISED)) return false;
		// Arcade Zero: the hitbox's name shows only while its outline is lit
		if (m.kind.has(net.kasax.cr [...] etInstance().getDeltaTracker().getGameTimeDeltaPartialTick(false);
	}

	static void add(BuildPayloads.Mark m) {
		int i = next;
		next = (next + 1) % MAX;
		SHAPE[i] = m.shape();
		X[i] = (float) m.x();
		Y[i] = (float) m.y();
		Z[i] = (float) m.z();
		YAW[i] = m.yaw();
		SIZE[i] = m.size();
		WIDTH[i] = m.width();
		TICKS[i] = m.ticks();
17:36 DID Bash: cd /home/user/wt/j && grep -n "public static RenderType [a-zA-Z]*(" /home/user/ref/mcsrc/net/minecraft/client/renderer/rendertype/RenderTypes.java | head -80; grep -rn "submitCustomGeometry\|textSeeThrough\|RenderTypes.text" src/client/java --include=*.java | head -20; sed -n 90,260p src/client/java/net/kasax/crawl/client/build/MarkFx.java; ls src/client/java/net/kasax/crawl/client/build; grep -n "tint\|Tint\|extract [...] obalReceiver" src/client/java/net/kasax/crawl/client/build/ClientBuild.java; grep -n "register()" src/client/java/net/kasax/crawl/client/build/*.java | head -30
17:36 DID Bash: cd /home/user/wt/j && grep -n "SEE_THROUGH\|textSeeThrough" -r /home/user/ref/mcsrc/net/minecraft/client/renderer/rendertype/ /home/user/ref/mcsrc/net/minecraft/client/renderer/RenderPipelines.java | head; grep -n "interface SubmitNodeCollector" -A5 -r /home/user/ref/mcsrc/net/minecraft/client/renderer/SubmitNodeCollector.java; grep -n "HOLD_FROZEN" -r src/client/java | head; cat src/client/java/net/kasax/crawl/client/mob/MonsterRenderState.java | tail -40; sed -n 1,40p src/main/java/net/kasax/crawl/build/Status.java; grep -rn "class.*BootstrapContext\|death.attack" tools/content/build -l
      GOT 539:	public static RenderType solidMovingBlock() {
543:	public static RenderType cutoutMovingBlock() {
547:	public static RenderType translucentMovingBlock() {
551:	public static RenderType armorCutoutNoCull(final Identifier texture) {
555:	public static Rende [...] t/kasax/crawl/client/build/MarkFx.java:32:	static void register() {
src/client/java/net/kasax/crawl/client/build/TechniqueCard.java:27:	static void register() {
src/client/java/net/kasax/crawl/client/build/TechniqueHud.java:52:	static void register() {
src/client/java/net/kasax/crawl/client/build/Whooshes.java:29:	static void register() {
      GOT /home/user/ref/mcsrc/net/minecraft/client/renderer/rendertype/RenderTypes.java:436:	private static final Function<Identifier, RenderType> TEXT_SEE_THROUGH = Util.memoize(
/home/user/ref/mcsrc/net/minecraft/client/renderer/rendertype/RenderTypes.java:438:			"te [...] d;
	/** Server: the monster's AI was taken by a state (and comes back). */
	boolean tookAi;
	/** Server: it bleeds and is poisoned, and that was announced. */
	boolean rot;
	/** Server: a boss's last reel. */
	long reeled = Long.MIN_VALUE / 2;
	/** Server: something changed since the clients were told. */
tools/content/build/techniques.py
17:37 DID Bash: cd /home/user/wt/j/src/client/java/net/kasax/crawl/client/build && cat > StateRow.java <<'EOF'
package net.kasax.crawl.client.build;

import com.mojang.blaze3d.vertex.PoseStack;
import com.mojang.blaze3d.vertex.VertexConsumer;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelRenderEvents;
import net.kasax.crawl.build.RehearsalDummy;
import net.kasax.crawl.build.State;
import net.kasax.crawl.build.States; [...] d -5; grep -n "record Mark" -B6 -A4 src/main/java/net/kasax/crawl/build/BuildPayloads.java; grep -n "multiply" /home/user/ref/mcsrc/net/minecraft/util/ARGB.java
      GOT ClientPlayNetworking.registerGlobalReceiver(BuildPayloads.State.TYPE, (p, c) -> c.client().execute(() -> ClientBuild.accept(p)));
		ClientPlayNetworking.registerGlobalReceiver(BuildPayloads.Flash.TYPE, (p, c) -> c.client().execute(() -> ClientBuild.flash(p.rea [...] 3-			buf.writeVarInt(m.shape);
82:	public static int multiply(final int lhs, final int rhs) {
90:	public static Vector3fc multiply(final Vector3fc lhs, final Vector3fc rhs) {
98:	public static Vector4fc multiply(final Vector4fc lhs, final Vector4fc rhs) {
130:	public static int multiplyAlpha(final int color, final float alphaMultiplier) {
17:37 SAID Now the data script, sounds, dummy bits, renderers, boss bar.
17:38 DID Bash: cd /home/user/wt/j && grep -n "BACKGROUND_SEE\|TEXT_BACKGROUND" -r /home/user/ref/mcsrc/net/minecraft/client/renderer/ | head -4; cat > tools/content/build/states.py <<'EOF'
"""States and combinations of module build (docs/DESIGN.md 5.2): the numbers, who resists what, and every text.

Writes, in src/main/modules/build:
  data/crawloffame/crawl/states/<state>.json, crawl/combos/<combo>.json, crawl/resists/<monster ki [...] tent/build/techniques.py; ls tools/content/audio/*.md; sed -n 1,40p tools/content/audio/synth.py; git status --short | head -80; tools/dev/jc.sh 2>&1 | tail -30
      GOT icons: 82 -> /home/user/wt/j/src/main/modules/ui/assets/crawloffame/textures/gui/ui/icons.png
build: 17 techniques, 201 lang keys
ls: cannot access 'tools/content/audio/*.md': No such file or directory
#!/usr/bin/env python3
"""The sound of the show: every sou [...] net/kasax/crawl/client/build/StateRow.java:111: error: cannot find symbol
		out.submitCustomGeometry(pose, RenderTypes.textBackgroundSeeThrough(), (q, buf) -> back(q, buf, x0 - 2, y0 - 2, x0 + w + 2, y0 + 11));
		                                          ^
  symbol:   method textBackgroundSeeThrough()
  location: class RenderTypes
1 error
17:38 DID Bash: cd /home/user/wt/j && python3 - <<'EOF'
p='src/client/java/net/kasax/crawl/client/build/StateRow.java'; s=open(p).read()
s=s.replace("out.submitCustomGeometry(pose, RenderTypes.textBackgroundSeeThrough(), (q, buf) -> back(q, buf, x0 - 2, y0 - 2, x0 + w + 2, y0 + 11));",
"// a dark plate behind them (the sheet's light pixel, tinted), under the icons\n		out.submitCustomGeometry(pose, RenderTypes.textSeeThrough(Icons.SH [...] synth.py build_combo_short_circuit build_combo_flambe build_combo_shatter build_combo_rot build_combo_highlight 2>&1 | tail -12; git status --short | grep audio
      GOT == main: ok (576 files, unchanged)
== client: ok (235 files)
== gametest: ok (70 files)
# crawltest – scripted client test

`tools/crawltest/run.sh <script.txt> <outdir>` builds the mod, starts a Minecraft client on a virtual display
(Xvfb, EGL, no sound unles [...] combo_flambe.ogg
?? src/main/modules/audio/assets/crawloffame/sounds/sfx/build_combo_highlight.ogg
?? src/main/modules/audio/assets/crawloffame/sounds/sfx/build_combo_rot.ogg
?? src/main/modules/audio/assets/crawloffame/sounds/sfx/build_combo_shatter.ogg
?? src/main/modules/audio/assets/crawloffame/sounds/sfx/build_combo_short_circuit.ogg
17:38 DID Bash: cd /home/user/wt/j && python3 - <<'EOF'
p='src/main/java/net/kasax/crawl/build/BuildCommands.java'; s=open(p).read()
s=s.replace("""				.then(Commands.literal("techniques")""","""				.then(Commands.literal("state").then(Commands.argument("state", StringArgumentType.word())
						.suggests((c, b) -> SharedSuggestionProvider.suggest(java.util.Arrays.stream(State.values()).map(State::id), b))
						.executes(c -> state( [...]  " src/gametest/java/net/kasax/crawl/test/BuildGameTests.java | wc -l; cat tools/dev/gametest.sh 2>/dev/null | head -40; ls tools/dev; tail -20 /home/user/ref/q
      GOT package net.kasax.crawl.test;

import net.fabricmc.fabric.api.gametest.v1.GameTest;
import net.kasax.crawl.build.Dummies;
import net.kasax.crawl.build.Moves;
import net.kasax.crawl.build.RehearsalDummy;
import net.kasax.crawl.build.States;
import net.kasax.cra [...] id"; "$@" > "$n.log" 2>&1; echo "exit $? at $(date -u +%H:%M:%S)" > "$n.done"' "$D/$N" "$@" > /dev/null 2>&1 < /dev/null &
echo "queued $N; log $D/$N.log"
echo "(the lead, 17:35 UTC: hand over after about 70 tool calls in a leg, not 150: your context is paid for again with every call, a fresh engineer with a good hand-over costs a third)"
17:39 DID Bash: cd /home/user/wt/j && grep -rn "BuildGameTests" src/gametest/resources | head; cat > src/gametest/java/net/kasax/crawl/test/StateGameTests.java <<'EOF'
package net.kasax.crawl.test;

import net.fabricmc.fabric.api.gametest.v1.GameTest;
import net.kasax.crawl.build.Combo;
import net.kasax.crawl.build.RehearsalDummy;
import net.kasax.crawl.build.State;
import net.kasax.crawl.build.StateDefs;
import net.kasax.crawl.buil [...] minecraft.world.entity.LivingEntity;/d' src/gametest/java/net/kasax/crawl/test/StateGameTests.java; tools/dev/jc.sh 2>&1 | grep -v "^Picked\|warning" | tail -30
      GOT src/gametest/resources/fabric.mod.json:17:      "net.kasax.crawl.test.ManorGameTests", "net.kasax.crawl.test.TombGameTests", "net.kasax.crawl.test.ArcadeGameTests", "net.kasax.crawl.test.ArcadeReviewGameTests", "net.kasax.crawl.test.ToyGameTests", "net.kasax.c [...]  cannot find symbol
			net.kasax.crawl.profile.Combat.forceCrit(() -> a.hurtServer(h.getLevel(), h.getLevel().damageSources().playerAttack(p), 6));
			                              ^
  symbol:   method forceCrit(()->a.hurt[...]), 6))
  location: class Combat
		ServerPlayer p = h.makeMockServerPlayerInLevel();
		                  ^
1 error
17:40 DID Bash: cd /home/user/wt/j && sed -i 's/net.kasax.crawl.profile.Combat.forceCrit(() -> \(a.hurtServer(.*, 6)\));/net.kasax.crawl.profile.Combat.forceCrit = true;\n			\1;/' src/gametest/java/net/kasax/crawl/test/StateGameTests.java && sed -i 's/"net.kasax.crawl.test.BuildGameTests", /"net.kasax.crawl.test.BuildGameTests", "net.kasax.crawl.test.StateGameTests", /' src/gametest/resources/fabric.mod.json; tools/dev/jc.sh 2>&1 | grep "^==\|error"; grep -n "testFilter" -B3 -A12 build.gradle | head -60; cat tools/crawltest/scripts/builds1_strips.txt | head -90; git log -3 --format='%h %an %s%n%b' | head -20
17:40 DID Bash: cd /home/user/wt/j && grep -n "\"spawn\"\|\"freeze\"\|literal(" src/main/java/net/kasax/crawl/mob/MobCommands.java | head -40; grep -n "literal(" src/main/java/net/kasax/crawl/item/ItemCommands.java | head -30; grep -n "boss_bar\|mob spawn\|mob boss" tools/crawltest/scripts/*.txt | head -12; QWAIT=0 /home/user/ref/qwait j; df -h / | tail -1
      GOT == main: ok (576 files, unchanged)
== client: ok (235 files, unchanged)
== gametest: ok (71 files)
66-			// tools/dev/load.sh: the load measurement of the test mod (BalanceSim.load) runs only with this
67-			if (project.hasProperty('load')) vmArg "-Dcrawl.load [...] ply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Fk46danY3K4UfAnhvNcHi6

6be5ebd3 Claude The sound check keeps what it measured in a file: seconds instead of minutes (same output, compared on all files)
Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Fk46danY3K4UfAnhvNcHi6
      GOT 42:				.then(Commands.literal("room").requires(CrawlCommands.OP)
49:				.then(Commands.literal("spawn").requires(CrawlCommands.OP)
55:				.then(Commands.literal("mobs").requires(CrawlCommands.OP).executes(MobCommands::mobs))
56:				.then(Commands.literal("moti [...] 43:shot c2_boss_bar_480
tools/crawltest/scripts/ui_tour.txt:308:shot a_16_boss_bar_numbers
tools/crawltest/scripts/ui_tour.txt:313:shot b_16_boss_bar_numbers
tools/crawltest/scripts/ui_tour.txt:318:shot c_16_boss_bar_numbers
tools/crawltest/scripts/ui_tour.txt:323:shot d_16_boss_bar_numbers
ALL DONE
/dev/vda        252G   47G   23G  68% /
17:40 DID Bash: cd /home/user/wt/j && cat > /tmp/j/gt.sh <<'EOF'
#!/bin/sh
# gt.sh <pattern>...: game tests whose class starts so, one run each; logs /tmp/j/gt_<pattern>.log
for p in "$@"; do echo "### $p"; CRAWL_GT_LOG=/tmp/j/gt_$p.log tools/dev/gametest.sh "-PtestFilter=*:${p}_game_tests_*"; done
exit 0
EOF
chmod +x /tmp/j/gt.sh
cat > /tmp/j/commit.sh <<'EOF'
#!/bin/sh
# commit.sh "message"
cd /home/user/wt/j && git add -A && git  [...] ommands.java; cat tools/crawltest/scripts/mob_boss.txt | head -40; grep -n '"strip"' -A25 src/gametest/java/net/kasax/crawl/test/client/CtScript.java | head -50
      GOT 0 hit(s)
3b745c04
queued gt1; log /home/user/ref/runs/j/gt1.log
(the lead, 17:35 UTC: hand over after about 70 tool calls in a leg, not 150: your context is paid for again with every call, a fresh engineer with a good hand-over costs a third)
	}

	static void  [...] ldMotion.holdClock(false);
365-								net.kasax.crawl.client.mob.anim.Animator.holdClock(false);
366-							});
367-							ctx.waitTicks(every);
368-							ctx.runOnClient(mc -> {
369-								net.kasax.crawl.client.item.motion.HeldMotion.holdClock(true);
370-								net.kasax.crawl.client.mob.anim.Animator.holdClock(true);
371-							});
17:41 DID Bash: cd /home/user/wt/j && python3 - <<'EOF'
import re
P='/home/user/wt/j/tools/crawltest/scripts/builds1b_states.txt'
s=open(P).read(); s=s[:s.index("cmd effect give Crawler minecraft:resistance")]
L=[s.rstrip(),'cmd effect give Crawler minecraft:resistance infinite 4 true']
w=lambda *l: L.extend(l)
def mobs(kind='grip_grunt', n=1, dist=0.0):
    w('cmd kill @e[type=!player]','wait 25')
    for i in range(n): w('pcmd tp  [...]  src/main/java/net/kasax/crawl/item/*.java src/main/java/net/kasax/crawl/profile/Rules.java src/client/java/net/kasax/crawl/client/item/ItemCard.java | head -50
17:41 DID Bash: cd /home/user/wt/j && cat src/main/java/net/kasax/crawl/item/Power.java; find src/main/modules -name "*weights*" | head; sed -n 1,140p src/main/java/net/kasax/crawl/item/GearStats.java; ls src/main/java/net/kasax/crawl/mixin src/main/java/net/kasax/crawl/*/mixin 2>/dev/null | head -80; grep -rn "launch\|class ThrownKnife" src/main/java/net/kasax/crawl/item --include=*.java -l
      GOT queued states; log /home/user/ref/runs/j/states.log
queued boss; log /home/user/ref/runs/j/boss.log
 * Fighting: skill training from hits and blocks, damage bonuses (crit, weapon skills) and kill XP shared by damage
 * dealt. Wired in {@link ProfileModule}; {@ [...] ks for melee hits, so say so and dim it
src/client/java/net/kasax/crawl/client/item/ItemCard.java:149:					t.row(Component.translatable("crawloffame.item.card.melee_only", statLabel(a.id())), Component.literal(value(a.id(), a.value(), true)),
src/client/java/net/kasax/crawl/client/item/ItemCard.java:187:	/** "One-handed sword – melee". */
      GOT package net.kasax.crawl.item;

import com.google.gson.JsonElement;
import com.google.gson.JsonObject;
import net.kasax.crawl.CrawlMod;
import net.minecraft.core.component.DataComponents;
import net.minecraft.resources.Identifier;
import net.minecraft.world.ent [...] awl/setpiece/mixin:
PlayerStrikeMixin.java

src/main/java/net/kasax/crawl/sidekick/mixin:
LivingEntityMixin.java

src/main/java/net/kasax/crawl/world/mixin:
BlockItemMixin.java
FireBlockMixin.java
GameRulesMixin.java
PlayerMixin.java
ServerExplosionMixin.java
ServerLevelMixin.java
src/main/java/net/kasax/crawl/item/entity/ThrownKnife.java
17:41 DID Bash: cat /home/user/ref/runs/j/gt1.log | cut -c1-260; QWAIT=0 /home/user/ref/qwait j; cd /home/user/wt/j; grep -n "BOW\b\|CROSSBOW\|THROWING_KNIFE" -r src/main/java/net/kasax/crawl --include=*.java | grep -v "^src/main/java/net/kasax/crawl/item/Power" | head -40
      GOT ### state
boss: not done yet
gt1: not done yet
states: not done yet
STILL WAITING for boss gt1 states (20 runs in the lock's queue, 17:41)
src/main/java/net/kasax/crawl/magic/role/Perks.java:440:							case 0 -> new ItemStack(GearItems.THROWING_KNIFE, 2);
src/ [...] (c)
src/main/java/net/kasax/crawl/build/TechniqueClips.java:134:		len = s(Technique.THROWING_KNIFE);
src/main/java/net/kasax/crawl/build/TechniqueClips.java:135:		c = contact(Technique.THROWING_KNIFE);
src/main/java/net/kasax/crawl/build/TechniqueClips.java:136:		Clips.add(rest(Clip.of(Technique.THROWING_KNIFE.clip(false), len).contact(c)
17:41 DID Bash: cd /home/user/wt/j; sed -n 40,150p src/main/java/net/kasax/crawl/item/ItemHooks.java; cat src/main/java/net/kasax/crawl/item/ThrowingKnifeItem.java src/main/java/net/kasax/crawl/item/entity/ThrownKnife.java | grep -v "^import"; sed -n 20,140p /home/user/ref/mcsrc/net/minecraft/world/item/BowItem.java; grep -n "getChargeDuration\|getUseDuration\|getPowerForTime" -r /home/user/ref/mcsrc/net/minecraft src/main/java src/client/java | head -30; sed -n 300,360p src/main/java/net/kasax/crawl/build/Traits.java
17:41 DID Bash: cd /home/user/wt/j; grep -n "crit" /home/user/ref/mcsrc/net/minecraft/world/entity/projectile/arrow/AbstractArrow.java; sed -n '/void onHitEntity/,/^	}/p' /home/user/ref/mcsrc/net/minecraft/world/entity/projectile/arrow/AbstractArrow.java; sed -n '/getChargeDuration/,/^	}/p' /home/user/ref/mcsrc/net/minecraft/world/item/CrossbowItem.java; grep -n "BOW\|draw\|CROSSBOW" src/client/java/net/kasax/crawl/client/item/motio [...] ad -60; grep -rn "BowItem\|CrossbowItem\|isCritArrow\|setCritArrow" src/main/java src/gametest/java src/client/java --include=*.java | grep -v import | head -30
      GOT if (source.is(DamageTypeTags.IS_EXPLOSION)) return false;
		Entity direct = source.getDirectEntity();
		return direct != null && (direct == source.getEntity() || direct instanceof net.minecraft.world.entity.projectile.Projectile);
	}

	public static float modi [...] SSBOW)) LOADED.remove(id);
		}
	}

	static void forget(UUID id) {
		SHADOW.remove(id);
		FOLLOWS.remove(id);
		RIPOSTES.remove(id);
		MOVED.remove(id);
		LAST_POS.remove(id);
		LOADED.remove(id);
	}

	static void clear() {
		SHADOW.clear();
		FOLLOWS.clear();
		RIPOSTES.clear();
		MOVED.clear();
		LAST_POS.clear();
		LOADED.clear();
	}

}
      GOT 600:		output.putBoolean("crit", this.isCritArrow());
616:		this.setCritArrow(input.getBooleanOr("crit", false));
676:	public void setCritArrow(final boolean critArrow) {
677:		this.setFlag(1, critArrow);
	protected void onHitEntity(final EntityHitResult hitRes [...] l().getGameTime());
src/main/java/net/kasax/crawl/build/Combos.java:156:			return a.getWeaponItem() != null && a.getWeaponItem().getItem() instanceof net.minecraft.world.item.CrossbowItem;
src/client/java/net/kasax/crawl/client/item/motion/HeldMotion.java:313:		boolean charged = main.is(GearItems.CROSSBOW) && CrossbowItem.isCharged(main);
17:41 DID Bash: cd /home/user/wt/j; grep -rn "MELEE_ONLY\|Power.works\|melee_only\|inDps(" src tools --include=*.java --include=*.py --include=*.json | grep -v "item/Power.java"; grep -n "PRIMED" -B2 -A12 src/main/java/net/kasax/crawl/build/Traits.java | sed -n 1,70p; cat src/main/modules/item/assets/crawloffame/items/shortbow.json | head -50; grep -n "BaseDamage" /home/user/ref/mcsrc/net/minecraft/world/entity/projectile/arrow/Abst [...] src/client/java --include=*.java | head -20; sed -n 135,160p src/client/java/net/kasax/crawl/client/item/ItemCard.java; QWAIT=0 /home/user/ref/qwait j | tail -1
      GOT src/main/modules/item/assets/crawloffame/lang/en_us.json:170:  "crawloffame.item.card.melee_only": "%s (melee only)",
src/main/java/net/kasax/crawl/item/Loadout.java:235:			if (Power.inDps(kind, a.id()) || (kind == GearKind.FOCUS && a.id().equals("spell_power" [...] ull) {
			Minecraft mc = Minecraft.getInstance();
			int count = mc.player == null ? 0 : set.worn(mc.player);
			t.rule();
			t.header(Component.translatable("crawloffame.item.card.set", Component.translatable(set.langKey()), count), Tokens.ACCENT);
			if (level < 2) {
STILL WAITING for boss gt1 states (20 runs in the lock's queue, 17:41)
17:42 DID Bash: cd /home/user/wt/j; grep -rn "use_duration" tools/content -l; grep -rn "use_duration" tools/content | head -5; grep -rn "'attack_speed'\|'attack_damage'\|\"attack_speed\"" tools/content | head; sed -n 466,500p src/main/java/net/kasax/crawl/build/Moves.java; grep -n "extraCrit" -A8 -r src/main/java/net/kasax/crawl/build | head -30; sed -n 165,180p src/main/java/net/kasax/crawl/magic/role/Abilities.java; grep -n "recor [...] Loadout.java; cat src/main/java/net/kasax/crawl/item/mixin/ServerPlayerDropMixin.java | head -30; grep -n "ENTITY_LOAD" -r src/main/java --include=*.java | head
      GOT tools/content/canteen/food.py
tools/content/item/items.py
tools/content/canteen/food.py:12:(minecraft:use_duration), so the plate empties bite by bite in first and third person.
tools/content/canteen/food.py:1021:        stages = {'type': 'minecraft:range_disp [...] hime.java:22:		ServerEntityEvents.ENTITY_LOAD.register((entity, level) -> {
src/main/java/net/kasax/crawl/build/BuildModule.java:128:		ServerEntityEvents.ENTITY_LOAD.register((entity, level) -> {
src/main/java/net/kasax/crawl/setpiece/SetpieceModule.java:80:		ServerEntityEvents.ENTITY_LOAD.register((entity, level) -> Keys.loaded(entity));
17:42 DID Bash: cd /home/user/wt/j; sed -n 72,150p src/main/java/net/kasax/crawl/build/Moves.java; sed -n 30,60p tools/content/item/affixes.py; sed -n 545,580p tools/content/item/items.py; sed -n 100,120p tools/content/item/cards.py; sed -n '/^def main/,$p' tools/content/item/affixes.py | head -40; grep -n "clamp\|MELEE\|ranged" src/main/java/net/kasax/crawl/item/Affixes.java | head
      GOT /** Mark colours: a blow (warm white), a heavy blow (amber), a shot (pale blue). */
	static final int MARK_BLOW = 0xFFF2ECE2, MARK_HEAVY = 0xFFF2B84B, MARK_SHOT = 0xFF8FC8F0;

	private Moves() {
	}

	// --------------------------------------------------------- [...] lse 'suffix', 'group': aid})
        assets.write_json(M, f'data/crawloffame/crawl/affixes/{aid}.json', data)
        lang[f'crawloffame.item.affix.{aid}'] = line
        lang[f'crawloffame.item.affix.{aid}.part'] = name
    assets.lang(M, lang)
    assets.flush(M)
    print(f'{len(TABLE)} affixes')


if __name__ == '__main__':
    main()
17:43 DID Bash: cd /home/user/wt/j; cat > src/main/java/net/kasax/crawl/item/Shots.java <<'EOF'
package net.kasax.crawl.item;

import net.kasax.crawl.run.Runs;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.AttributeInstance;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net. [...] /crawl/build/Traits.java; grep -n "Rules\." src/main/java/net/kasax/crawl/build/Traits.java | head -3; ls tools/content/item; git diff --stat -- tools | tail -5
      GOT src/main/resources/crawloffame-item.mixins.json
200:    ('long_shot', 'shortbow', '#9aff7a', 'Long Shot',
202:    ('plot_twist', 'crossbow', '#c06aff', 'Plot Twist',
558:    if kind == 'bow':
564:    if kind == 'crossbow':
577:    parent = {'bow': 'minecraft:i [...] nd) * DEEP_WELL);
affixes.py
armour.py
cards.py
crates.py
fp_rest.py
icon_paint.py
items.py
lang.py
loot.py
models.py
models3d.py
sprites.py
trunk.py
uniques3d.py
 tools/content/item/affixes.py |  4 ++--
 tools/content/item/cards.py   | 11 +++++------
 tools/content/item/items.py   |  2 +-
 3 files changed, 8 insertions(+), 9 deletions(-)
17:43 DID Bash: cd /home/user/wt/j; sed -i 's/minecraft:use_duration/crawloffame:draw/' src/main/modules/item/assets/crawloffame/items/shortbow.json; grep -rl "use_duration" src/main/modules/item/assets | head; sed -i 's/"LivingEntityMixin", "ItemEntityMixin"/"LivingEntityMixin", "CrossbowItemMixin", "ItemEntityMixin"/' src/main/resources/crawloffame-item.mixins.json
sed -i 's|^\t\tnet.kasax.crawl.item.motion.MotionPayloads.init();| [...] -rn "arrow\|SHORTBOW\|numbers(" src/gametest/java/net/kasax/crawl/test/ItemsGameTests.java src/gametest/java/net/kasax/crawl/test/TextsGameTests.java | head -20
      GOT 54 affixes
289 lang lines, power weights
 M src/main/modules/item/assets/crawloffame/items/shortbow.json
 M src/main/modules/item/assets/crawloffame/lang/en_us.json
 M src/main/modules/item/data/crawloffame/crawl/affixes/attack_damage.json
 M src/main/modules/ [...] w).main()
src/gametest/java/net/kasax/crawl/test/ItemsGameTests.java:429:				+ " dps, crossbow " + Power.numbers(cross).main());
src/gametest/java/net/kasax/crawl/test/ItemsGameTests.java:431:		ItemStack critBow = Gear.make(GearItems.SHORTBOW, 1, 10, Rarity.COMMON, List.of(AffixRoll.of("crit_chance", 4), AffixRoll.of("crit_damage", 20)));
17:43 DID Bash: cd /home/user/wt/j; python3 - <<'EOF'
import re
p='src/main/java/net/kasax/crawl/build/Traits.java'; s=open(p).read()
i=s.index('Perks.KINDS.put("trait_primed"'); print(s[i-200:i+160])
s=s[:i]+re.sub(r'new Perks\.Kind\(\) \{\n\t\t\t@Override\n\t\t\}\);','new Perks.Kind() {\n			// a bolt that sat loaded always crits: alwaysCrits\n		});',s[i:],1)
open(p,'w').write(s)
EOF
grep -n "melee_only" -r src/main/modules/item/as [...] ols/dev/jc.sh 2>&1 | grep "^==\|error"; grep -rn "melee" src/main/modules/*/assets/crawloffame/lang/en_us.json | grep -v "sub\.\|voice" | cut -c1-220 | head -30
      GOT () {
			@Override
			public double outgoing(ServerPlayer p, LivingEntity v, DamageSource s, Perk k) {
				return s.getDirectEntity() instanceof AbstractArrow && moving(p) ? SKIRMISH : 0;
			}
		});
		Perks.KINDS.put("trait_primed", new Perks.Kind() {
			@Overr [...] n the whites of their eyes, and some of them had no eyes.",
src/main/modules/show/assets/crawloffame/lang/en_us.json:1285:  "crawloffame.show.sponsor.cat.melee": "blades and clubs",
src/main/modules/show/assets/crawloffame/lang/en_us.json:1298:  "crawloffame.show.sponsor.crunchwell.challenge.1": "Knock out %s elites with a melee weapon.",
17:44 DID Bash: cd /home/user/wt/j; grep -rn "fast melee attacks" tools src | head -4; grep -n "stat.agility.desc" -r src/main/modules tools | head -4; cat > src/gametest/java/net/kasax/crawl/test/RangedGameTests.java <<'EOF'
package net.kasax.crawl.test;

import net.fabricmc.fabric.api.gametest.v1.GameTest;
import net.kasax.crawl.build.Techniques;
import net.kasax.crawl.item.AffixRoll;
import net.kasax.crawl.item.Gear;
import net.k [...] ources/fabric.mod.json; tools/dev/jc.sh 2>&1 | grep "^==\|error"; tail -25 /home/user/ref/runs/j/gt1.log | cut -c1-300; QWAIT=0 /home/user/ref/qwait j | tail -1
      GOT tools/content/item/cards.py:241:    'crawloffame.item.build.agility': 'fast melee attacks, crits',
src/main/modules/item/assets/crawloffame/lang/en_us.json:154:  "crawloffame.item.build.agility": "fast melee attacks, crits",
src/main/modules/profile/assets/cra [...] loffame/lang/en_us.json:405:  "crawloffame.item.stat.agility.desc": "Each point is +1.5%% attack speed (draws, reloads and throws too) and +0.5%% crit chance.",
== main: ok (578 files, unchanged)
== client: ok (236 files, unchanged)
== gametest: ok (72 files)
### state
STILL WAITING for boss gt1 states (20 runs in the lock's queue, 17:44)
