package mt;

import net.kasax.matest.*;
import com.blakebr0.mysticalagriculture.api.crafting.*;
import com.blakebr0.mysticalagriculture.init.*;
import net.minecraft.core.*;
import net.minecraft.core.component.DataComponents;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.util.context.ContextMap;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.inventory.*;
import net.minecraft.world.item.*;
import net.minecraft.world.item.crafting.*;
import net.minecraft.world.item.crafting.display.*;
import net.minecraft.world.level.GameType;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.BlockState;
import java.util.*;

/**
 * Walks through the mods like a player: ores with the right pickaxe, every item crafted by clicks in a real crafting table, seeds on the
 * real altar, crops planted and broken by hand. Only waiting is replaced (random ticks). Args: main | side | tables | all.
 */
public class Walk extends M {
    static final int X = 200, Y = 230, Z = 1400;
    static final String A = "mysticalagriculture:", G = "mysticalagradditions:", C = "matc:";
    static final List<String> TIER = List.of("inferium", "prudentium", "tertium", "imperium", "supremium", "insanium");
    Bot b;
    BlockPos table = new BlockPos(X, Y, Z), altar = new BlockPos(X + 10, Y, Z), aw = new BlockPos(X + 22, Y, Z), soil = new BlockPos(X, Y - 1, Z + 8), rock = new BlockPos(X + 4, Y, Z + 8);
    final List<ItemStack> bank = new ArrayList<>();
    final Map<String, Integer> vanilla = new TreeMap<>(), grown = new TreeMap<>(), mined = new TreeMap<>(), crafted = new LinkedHashMap<>();
    final List<String> steps = new ArrayList<>(), failed = new ArrayList<>();
    int depth;

    // ---- the player's stock
    void add(ItemStack s) {
        if (s.isEmpty()) return;
        for (ItemStack t : bank) if (ItemStack.isSameItemSameComponents(s, t)) {
            t.grow(s.getCount());
            return;
        }
        bank.add(s.copy());
    }

    int count(String id) {
        int n = 0;
        for (ItemStack t : bank) if (id(t).equals(id)) n += t.getCount();
        return n;
    }

    /** Takes up to n of an item out of the stock (one stack). */
    ItemStack pull(String id, int n) {
        for (Iterator<ItemStack> i = bank.iterator(); i.hasNext(); ) {
            ItemStack t = i.next();
            if (!id(t).equals(id)) continue;
            ItemStack r = t.split(n);
            if (t.isEmpty()) i.remove();
            return r;
        }
        return ItemStack.EMPTY;
    }

    static String ns(String id) {
        return id.substring(0, id.indexOf(':'));
    }

    static boolean ours(String id) {
        return NEW.contains(ns(id));
    }

    // ---- sources
    void ensure(String id, int n) throws Exception {
        int miss = n - count(id);
        if (miss <= 0) return;
        if (++depth > 40) throw new IllegalStateException("too deep at " + id);
        try {
            if (!ours(id)) {
                vanilla.merge(id, miss, Integer::sum);
                for (int k = miss; k > 0; k -= 64) add(st(id, Math.min(64, k)));
            } else if (id.equals(A + "prosperity_shard")) mine(id, miss, A + "prosperity_ore", "minecraft:iron_pickaxe", "minecraft:stone_pickaxe");
            else if (id.equals(A + "soulium_dust")) mine(id, miss, A + "soulium_ore", "minecraft:iron_pickaxe", null);
            else if (id.equals(A + "soulstone_cobble")) mine(id, miss, A + "soulstone", "minecraft:wooden_pickaxe", null);
            else if (id.equals(A + "soulstone")) smelt(id, miss, A + "soulstone_cobble");
            else if (id.equals(A + "soulstone_smooth")) smelt(id, miss, A + "soulstone");
            else if (id.equals(A + "soul_dust")) smelt(id, miss, A + "soulstone_smooth");
            else if (id.equals(A + "inferium_essence") && count(A + "inferium_seeds") == 0) mine(id, miss, A + "inferium_ore", "minecraft:stone_pickaxe", "minecraft:wooden_pickaxe");
            else if (id.equals(G + "dragon_scale") || id.equals(G + "withering_soul") || id.equals(A + "cognizant_dust")) {
                grown.merge("boss drop " + id, miss, Integer::sum);
                add(st(id, miss));
            } else if (tier(id) > 0) craft(id, miss);
            else if (id.endsWith("_essence")) grow(id, miss);
            else if (id.endsWith("_seeds") && !id.equals(A + "inferium_seeds")) infuse(id, miss);
            else craft(id, miss);
        } finally {
            depth--;
        }
        if (count(id) < n) {
            failed.add(id + " (" + count(id) + " of " + n + ")");
            add(st(id, n - count(id)));   // go on with the rest of the chain
        }
    }

    static int tier(String id) {
        for (int i = 0; i < TIER.size(); i++) if (id.equals((i == 5 ? G : A) + TIER.get(i) + "_essence")) return i;
        return -1;
    }

    /** Breaks real ore blocks with the named pickaxe until enough lies on the ground. */
    void mine(String id, int n, String ore, String pick, String tooWeak) throws Exception {
        boolean first = !mined.containsKey(ore);
        if (first && tooWeak != null) {
            go(() -> {
                sweep(ow(), rock, 4);
                set(rock, ore);
                dig(b, rock, st(tooWeak));
            });
            ticks(1);
            check(tooWeak + " is too weak for " + ore, on(() -> lying(ow(), rock, 4)).isEmpty(), on(() -> lying(ow(), rock, 4)));
        }
        int[] got = {0, 0};
        while (got[0] < n && got[1] < 4000) {
            go(() -> {
                ItemStack p = st(pick);
                for (int i = 0; i < 40 && got[0] < n; i++) {
                    set(rock, ore);
                    dig(b, rock, p);
                    got[1]++;
                    for (var e : ow().getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, new net.minecraft.world.phys.AABB(rock).inflate(4))) {
                        if (id(e.getItem()).equals(id)) got[0] += e.getItem().getCount();
                        add(e.getItem());
                        e.discard();
                    }
                }
                b.p.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
            });
            ticks(1);
        }
        mined.merge(ore, got[1], Integer::sum);
        if (first) steps.add("mined " + got[1] + " " + ore + " with " + pick + " -> " + got[0] + " " + id);
    }

    void smelt(String id, int n, String from) throws Exception {
        ensure(from, n);
        SingleRecipeInput in = new SingleRecipeInput(st(from));
        ItemStack r = on(() -> srv.getRecipeManager().getRecipeFor(RecipeType.SMELTING, in, ow()).map(h -> h.value().assemble(in)).orElse(ItemStack.EMPTY));
        if (!id(r).equals(id)) {
            failed.add("smelting " + from + " gives " + r);
            return;
        }
        pull(from, n);
        add(st(id, n));
        if (crafted.merge("smelted " + id, n, Integer::sum) == n) steps.add("smelted " + from + " -> " + id);
    }

    /** Plants the seed by a right click, lets it grow by random ticks, breaks the ripe crop by hand; larger amounts are only counted. */
    void grow(String essence, int n) throws Exception {
        String seeds = essence.replace("_essence", "_seeds");
        ensure(seeds, 1);
        boolean t6 = seeds.contains("nether_star") || seeds.contains("dragon_egg");
        String crux = seeds.contains("nether_star") ? G + "nether_star_crux" : G + "dragon_egg_crux";
        boolean first = !grown.containsKey(essence);
        if (first && t6) ensure(crux, 1);
        int real = 0, tries = first ? 3 : 0;
        for (int k = 0; k < tries; k++) {
            ItemStack seed = pull(seeds, 1);
            if (seed.isEmpty()) break;
            long[] t = new long[1];
            int[] kk = {k};
            go(() -> {
                ow().setBlock(soil.above(), Blocks.AIR.defaultBlockState(), 3);
                ow().setBlock(soil, bs((t6 ? G + "insanium" : A + "inferium") + "_farmland[moisture=7]"), 3);
                ow().setBlock(soil.below(), t6 ? bs(crux) : Blocks.STONE.defaultBlockState(), 3);
                b.p.setItemInHand(InteractionHand.MAIN_HAND, seed);
                b.p.getInventory().setChanged();
                useOn(b, soil, Direction.UP, seed);
                b.p.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
                RandomSourceHolder.r = ow().getRandom();
                for (int i = 0; i < 20000; i++) {
                    BlockState s = ow().getBlockState(soil.above());
                    if (!(s.getBlock() instanceof CropBlock c) || c.isMaxAge(s)) break;
                    s.randomTick(ow(), soil.above(), RandomSourceHolder.r);
                    t[0]++;
                }
                sweep(ow(), soil, 4);
                BlockState s = ow().getBlockState(soil.above());
                if (kk[0] == 0) steps.add("planted " + seeds + ": " + s + " after " + t[0] + " random ticks" + (t6 ? " with " + crux + " below the insanium farmland" : ""));
                dig(b, soil.above(), ItemStack.EMPTY);
            });
            ticks(1);
            Map<String, Integer> l = on(() -> {
                Map<String, Integer> m = lying(ow(), soil, 4);
                sweep(ow(), soil, 4);
                return m;
            });
            l.forEach((i, c) -> add(st(i, c)));
            real += l.getOrDefault(essence, 0);
            if (!l.containsKey(essence) || !l.containsKey(seeds)) failed.add("harvest of " + seeds + " gave " + l);
            if (k == 0) steps.add("harvest by hand: " + l);
        }
        int rest = Math.max(0, n - real);
        grown.merge(essence, n, Integer::sum);
        if (rest > 0) add(st(essence, rest));
    }

    /** The seed on the real altar: right clicks with the items, wand, right click with an empty hand. */
    void infuse(String seeds, int n) throws Exception {
        RecipeHolder<?> h = on(() -> recipes(ModRecipeTypes.INFUSION).stream().filter(x -> {
            try {
                return id(((ItemStackTemplate) get(x.value(), "result")).create()).equals(seeds);
            } catch (Exception e) {
                return false;
            }
        }).findFirst().orElse(null));
        if (h == null) {
            failed.add("no infusion recipe for " + seeds);
            return;
        }
        IInfusionRecipe r = (IInfusionRecipe) h.value();
        Map<String, Integer> need = new LinkedHashMap<>();
        List<String> ped = new ArrayList<>();
        String base = id(on(() -> one(r.getAltarIngredient())));
        for (Ingredient i : r.getPedestalIngredients()) {
            String x = pick(on(() -> i.items().map(q -> new ItemStack(q)).toList()));
            ped.add(x);
            need.merge(x, 1, Integer::sum);
        }
        if (!crafted.containsKey("altar")) {
            ensure(A + "infusion_altar", 1);
            ensure(A + "infusion_pedestal", 8);
            ensure(A + "wand", 1);
            crafted.put("altar", 1);
            go(() -> {
                useOn(b, altar.below(), Direction.UP, pull(A + "infusion_altar", 1));
                for (int[] p : Load.PED) useOn(b, altar.offset(p[0], -1, p[1]), Direction.UP, pull(A + "infusion_pedestal", 1));
                b.p.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
            });
            ticks(2);
            check("altar and 8 pedestals placed by hand", on(() -> {
                int c = id(ow().getBlockState(altar)).equals(A + "infusion_altar") ? 1 : 0;
                for (int[] p : Load.PED) if (id(ow().getBlockState(altar.offset(p[0], 0, p[1]))).equals(A + "infusion_pedestal")) c++;
                return c;
            }) == 9, "9 blocks expected");
        }
        for (int k = 0; k < n; k++) {
            for (int pass = 0; pass < 6; pass++) {
                ensure(base, 1);
                for (var e : need.entrySet()) ensure(e.getKey(), e.getValue());
                boolean all = count(base) > 0;
                for (var e : need.entrySet()) if (count(e.getKey()) < e.getValue()) all = false;
                if (all) break;
            }
            go(() -> {
                put(b, altar, pull(base, 1));
                for (int i = 0; i < 8; i++) put(b, altar.offset(Load.PED[i][0], 0, Load.PED[i][1]), pull(ped.get(i), 1));
                ItemStack w = pull(A + "wand", 1);
                useOn(b, altar, Direction.UP, w);
                b.p.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
                add(w);
            });
            long t = until(200, () -> !slot(be(ow(), altar), 1).isEmpty());
            go(() -> {
                clearInv(b.p);
                useOn(b, altar, Direction.UP, ItemStack.EMPTY);
            });
            ticks(15);
            go(() -> {
                for (ItemStack s : b.p.getInventory()) if (!s.isEmpty()) add(s.copy());
                clearInv(b.p);
                for (var e : ow().getEntitiesOfClass(net.minecraft.world.entity.item.ItemEntity.class, new net.minecraft.world.phys.AABB(altar).inflate(6))) {
                    add(e.getItem());
                    e.discard();
                }
            });
            if (k == 0) steps.add("infused " + seeds + " from " + base + " + " + need + " in " + t + " ticks");
        }
        crafted.merge("infused " + seeds, n, Integer::sum);
    }

    /** Which of the possible items is used: one in the stock, else one of vanilla or the pack, else the first. */
    String pick(List<ItemStack> alt) {
        String best = null;
        for (ItemStack s : alt) if (count(id(s)) > 0) return id(s);
        for (ItemStack s : alt) {
            String i = id(s);
            if (i.startsWith("minecraft:") && best == null) best = i;
        }
        if (best == null) for (ItemStack s : alt) if (!ours(id(s)) && best == null) best = id(s);
        return best != null ? best : alt.isEmpty() ? "minecraft:air" : id(alt.get(0));
    }

    record Plan(String rid, int w, int h, List<String> cells, ItemStack out) {
    }

    /** The recipe a player would use for this item: matc's first (it replaces the others), no "uncraft" or block recipes. */
    Plan plan(String out) throws Exception {
        return on(() -> {
            ContextMap ctx = SlotDisplayContext.fromLevel(ow());
            List<Plan> l = new ArrayList<>();
            for (RecipeHolder<?> h : srv.getRecipeManager().getRecipes()) {
                if (!(h.value() instanceof CraftingRecipe r) || !NEW.contains(h.id().identifier().getNamespace()) || r.display().isEmpty()) continue;
                RecipeDisplay d = r.display().get(0);
                List<SlotDisplay> in;
                int w, he;
                if (d instanceof ShapedCraftingRecipeDisplay s) {
                    in = s.ingredients();
                    w = s.width();
                    he = s.height();
                } else if (d instanceof ShapelessCraftingRecipeDisplay s) {
                    in = s.ingredients();
                    w = in.size() == 1 ? 1 : in.size() <= 4 ? 2 : 3;
                    he = (in.size() + w - 1) / w;
                } else continue;
                ItemStack res = d.result().resolveForFirstStack(ctx);
                String rid = rid(h);
                if (!id(res).equals(out) || rid.contains("uncraft") || rid.contains("recraft") || rid.contains("seed/crafting")) continue;
                List<String> cells = new ArrayList<>();
                for (int i = 0; i < w * he; i++) cells.add(i >= in.size() || in.get(i) instanceof SlotDisplay.Empty ? "" : pick(in.get(i).resolveForStacks(ctx)));
                l.add(new Plan(rid, w, he, cells, res));
            }
            l.sort(Comparator.comparing((Plan p) -> p.rid.startsWith("matc:") ? 0 : 1).thenComparing(p -> p.rid));
            return l.isEmpty() ? null : l.get(0);
        });
    }

    static boolean crystal(String id) {
        return id.startsWith(C) || id.equals(A + "master_infusion_crystal") || id.equals(A + "infusion_crystal");
    }

    /** Crafts with real clicks in a crafting table; stacks in the grid and one shift-click on the result. */
    void craft(String out, int n) throws Exception {
        Plan p = plan(out);
        if (p == null) {
            failed.add("no crafting recipe for " + out);
            return;
        }
        int t = tier(out);
        if (t > 0 && !p.cells.isEmpty()) {
            // essence of the next tier: the crystal of the tier below
            String c = C + TIER.get(t - 1) + "_crystal";
            if (count(A + "master_infusion_crystal") > 0) c = A + "master_infusion_crystal";
            for (int i = 0; i < p.cells.size(); i++) if (crystal(p.cells.get(i))) p.cells.set(i, c);
        }
        int times = (n + p.out.getCount() - 1) / p.out.getCount();
        while (times > 0) {
            int[] batch = {Math.min(times, 64)};
            Map<String, Integer> per = new LinkedHashMap<>();
            for (String c : p.cells) if (!c.isEmpty()) {
                per.merge(c, 1, Integer::sum);
                batch[0] = Math.min(batch[0], Math.max(1, crystal(c) ? 64 : it(c).getDefaultMaxStackSize()));
            }
            // making one ingredient can use up another one: until all are there at the same time
            for (int pass = 0; pass < 6; pass++) {
                boolean all = true;
                for (var e : per.entrySet()) if (count(e.getKey()) < (crystal(e.getKey()) ? 1 : e.getValue() * batch[0])) all = false;
                if (all) break;
                for (var e : per.entrySet()) ensure(e.getKey(), crystal(e.getKey()) ? 1 : e.getValue() * batch[0]);
            }
            for (String c : per.keySet()) if (c.startsWith(C) && !out.startsWith(C)) {   // no more than the crystal can do
                for (ItemStack t2 : bank) if (id(t2).equals(c)) {
                    batch[0] = Math.max(1, Math.min(batch[0], t2.getMaxDamage() - t2.getDamageValue()));
                    break;
                }
            }
            String res = click(p, batch[0], out);
            if (res != null) {
                failed.add(p.rid + ": " + res);
                return;
            }
            times -= batch[0];
        }
        if (crafted.merge(out, n, Integer::sum) == n) {
            Map<String, Integer> per = new LinkedHashMap<>();
            for (String c : p.cells) if (!c.isEmpty()) per.merge(c, 1, Integer::sum);
            steps.add("crafted " + p.out.getCount() + " " + out + " from " + per + " [" + p.rid + "]");
        }
    }

    String click(Plan p, int batch, String out) throws Exception {
        for (int i = 0; i < 5; i++) {
            String m0 = on(() -> {
                clearInv(b.p);
                b.p.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
                String before = b.p.containerMenu.getClass().getSimpleName();
                Object r = useOn(b, table, Direction.UP, ItemStack.EMPTY);
                String now = b.p.containerMenu.getClass().getSimpleName();
                String how = before + " -> " + r + " -> " + now + ", slots " + b.p.containerMenu.slots.size() + ", block " + id(ow().getBlockState(table)) + ", player " + b.p.position() + ", hand " + b.p.getMainHandItem() + ", mode " + b.p.gameMode.getGameModeForPlayer() + ", range " + b.p.blockInteractionRange();
                if (b.p.containerMenu != b.p.inventoryMenu) b.p.closeContainer();
                return how;
            });
            if (m0.contains("CraftingMenu, slots 46") && m0.contains("visualworkbench:")) break;
            info("the crafting table did not open: {}", m0);
            ticks(1);
        }
        return on(() -> {
            clearInv(b.p);
            b.p.setItemInHand(InteractionHand.MAIN_HAND, ItemStack.EMPTY);
            useOn(b, table, Direction.UP, ItemStack.EMPTY);
            AbstractContainerMenu m = b.p.containerMenu;
            if (!(m instanceof AbstractCraftingMenu)) return "crafting table opened " + m.getClass();
            for (int i = 1; i <= 9; i++) m.getSlot(i).set(ItemStack.EMPTY);
            // one stack per cell in the main inventory (slots 10-36 of the menu)
            List<int[]> moves = new ArrayList<>();
            int k = 0;
            int crystalBefore = -1;
            for (int i = 0; i < p.cells.size(); i++) {
                String c = p.cells.get(i);
                if (c.isEmpty()) continue;
                ItemStack s = pull(c, crystal(c) ? 1 : batch);
                if (crystal(c)) crystalBefore = s.getDamageValue();
                m.getSlot(10 + k).set(s);
                moves.add(new int[]{10 + k, 1 + (i / p.w) * 3 + i % p.w});
                k++;
            }
            for (int[] x : moves) {
                m.clicked(x[0], 0, ContainerInput.PICKUP, b.p);
                m.clicked(x[1], 0, ContainerInput.PICKUP, b.p);
            }
            ItemStack shown = m.getSlot(0).getItem().copy();
            String err = null;
            if (!id(shown).equals(out)) err = "the grid shows " + shown;
            m.clicked(0, 0, ContainerInput.QUICK_MOVE, b.p);
            ItemStack left = ItemStack.EMPTY;
            for (int i = 1; i <= 9; i++) {
                ItemStack s = m.getSlot(i).getItem();
                if (crystal(id(s))) left = s.copy();
                m.clicked(i, 0, ContainerInput.QUICK_MOVE, b.p);
            }
            int got = 0;
            for (ItemStack s : b.p.getInventory()) if (!s.isEmpty()) {
                if (id(s).equals(out)) got += s.getCount();
                add(s.copy());
            }
            b.p.closeContainer();
            clearInv(b.p);
            if (err == null && got != batch * p.out.getCount()) err = "one shift-click made " + got + " instead of " + batch * p.out.getCount();
            if (crystalBefore >= 0 && !left.isEmpty() && left.getDamageValue() != crystalBefore + (id(left).startsWith(C) ? batch : 0)) err = "crystal damage " + crystalBefore + " -> " + left.getDamageValue() + " after " + batch + " crafts";
            return err;
        });
    }

    @Override
    public void run(String args) throws Exception {
        go(() -> stage(ow(), X - 6, Y - 2, Z - 6, X + 30, Y + 4, Z + 14, "minecraft:stone"));
        go(() -> {
            for (BlockPos p : BlockPos.betweenClosed(X - 6, Y - 1, Z - 6, X + 30, Y - 1, Z + 14)) ow().setBlock(p, Blocks.STONE.defaultBlockState(), 2);
            set(table, "minecraft:crafting_table");
        });
        b = bot("MaOwner");
        tp(b, ow(), X + 1.5, Y, Z + 1.5);
        go(() -> {
            b.p.setGameMode(GameType.SURVIVAL);
            clearInv(b.p);
            b.p.getAttribute(net.minecraft.world.entity.ai.attributes.Attributes.BLOCK_INTERACTION_RANGE).setBaseValue(64);
            b.p.getAttribute(net.minecraft.world.entity.ai.attributes.Attributes.BLOCK_BREAK_SPEED).setBaseValue(1000);
        });
        if (args.isEmpty() || args.contains("main") || args.contains("all")) {
            goal("the basics: seeds, farmland, watering can, wand", A + "inferium_seeds", A + "inferium_farmland", A + "watering_can", A + "wand");
            goal("first crystal", C + "inferium_crystal");
            goal("first infused seeds", A + "air_seeds", A + "nature_seeds");
            goal("tier 2 crystal", C + "prudentium_crystal");
            goal("tier 3 crystal, iron seeds", C + "tertium_crystal", A + "iron_seeds");
            goal("tier 4 crystal", C + "imperium_crystal", A + "gold_seeds");
            goal("tier 5 crystal", C + "supremium_crystal", A + "diamond_seeds");
            goal("insanium gemstone", G + "insanium_gemstone");
            totals("everything up to the insanium gemstone");
            goal("master infusion crystal", A + "master_infusion_crystal");
            totals("everything up to the master infusion crystal");
            goal("dragon egg seeds", A + "dragon_egg_seeds");
            goal("a farmed dragon egg", G + "dragon_egg_chunk");
            goal("a farmed nether star", A + "nether_star_seeds", G + "nether_star_shard");
            totals("everything up to a farmed dragon egg and nether star");
        }
        if (args.contains("side") || args.contains("all")) {
            goal("machines", A + "machine_frame", A + "soulium_dagger", A + "soul_jar", A + "seed_reprocessor", A + "ore_infuser", A + "soul_extractor", A + "furnace", A + "harvester", A + "soulium_spawner", A + "supremium_upgrade");
            goal("gear", A + "tinkering_table", A + "blank_augment", A + "enchanter", A + "supremium_pickaxe", A + "supremium_chestplate", A + "experience_capsule");
            goal("awakening", A + "awakening_altar", A + "awakening_pedestal", A + "essence_vessel");
            goal("farm help", A + "inferium_growth_accelerator", A + "supremium_growth_accelerator", A + "supremium_watering_can", A + "mystical_fertilizer", A + "supremium_scythe", A + "supremium_sickle");
            totals("side lines");
        }
        if (args.contains("tables") || args.contains("all")) lastUse();
        check("the whole chain worked", failed.isEmpty(), failed);
    }

    void goal(String what, String... ids) throws Exception {
        steps.clear();
        int f = failed.size();
        for (String i : ids) {
            try {
                ensure(i, 1);
            } catch (Exception e) {
                failed.add(i + ": " + e);
            }
        }
        check(what, failed.size() == f, String.join(", ", ids) + (failed.size() == f ? "" : " FAILED " + failed.subList(f, failed.size())));
        for (String s : steps) info("  {}", s);
    }

    void totals(String what) {
        info("TOTAL for {}: ores {}, harvests {}, vanilla and pack items {}", what, mined, grown, vanilla);
        StringBuilder s = new StringBuilder();
        for (ItemStack t : bank) if (crystal(id(t))) s.append(id(t)).append(' ').append(t.getMaxDamage() - t.getDamageValue()).append('/').append(t.getMaxDamage()).append("  ");
        info("crystals now: {}", s);
    }

    /** A crystal with 3 uses left and 64 essence in each cell: 3 crafts, then the crystal is gone and nothing more is made. */
    void lastUse() throws Exception {
        for (String c : List.of(C + "inferium_crystal", C + "supremium_crystal", A + "master_infusion_crystal")) for (int left : new int[]{3, 24, 0}) for (int stack : new int[]{10, 64}) {
            String r = on(() -> {
                clearInv(b.p);
                useOn(b, table, Direction.UP, ItemStack.EMPTY);
                AbstractContainerMenu m = b.p.containerMenu;
                for (int i = 1; i <= 9; i++) m.getSlot(i).set(ItemStack.EMPTY);
                ItemStack x = st(c);
                if (x.isDamageableItem()) x.setDamageValue(x.getMaxDamage() - left);
                String e = c.contains("supremium") ? A + "supremium_essence" : A + "inferium_essence";
                for (int i : new int[]{2, 4, 6, 8}) m.getSlot(i).set(st(e, stack));
                m.getSlot(5).set(x);
                m.clicked(0, 0, ContainerInput.QUICK_MOVE, b.p);
                String s = "after one shift-click: made " + inv(b.p) + ", crystal " + m.getSlot(5).getItem() + " damage " + m.getSlot(5).getItem().getDamageValue() + ", essence left in a cell " + m.getSlot(2).getItem().getCount();
                for (int i = 1; i <= 9; i++) m.getSlot(i).set(ItemStack.EMPTY);
                b.p.closeContainer();
                clearInv(b.p);
                return s;
            });
            info("{} with {} uses left and {} essence per cell: {}", c, left, stack, r);
        }
    }

    static class RandomSourceHolder {
        static net.minecraft.util.RandomSource r;
    }
}
