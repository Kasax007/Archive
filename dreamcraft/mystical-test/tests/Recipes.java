package mt;

import net.kasax.matest.*;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.util.context.ContextMap;
import net.minecraft.world.item.*;
import net.minecraft.world.item.crafting.*;
import net.minecraft.world.item.crafting.display.*;
import java.util.*;

/** Every recipe of the new mods: known to the game, ingredients exist, what the crafting grid really gives, conflicts. */
public class Recipes extends M {
    @Override
    public void run(String args) throws Exception {
        go(() -> {
            RecipeManager rm = srv.getRecipeManager();
            Map<String, Integer> types = new TreeMap<>();
            List<RecipeHolder<?>> mine = new ArrayList<>();
            List<RecipeHolder<CraftingRecipe>> craft = new ArrayList<>();
            int all = 0;
            for (RecipeHolder<?> h : rm.getRecipes()) {
                all++;
                if (h.value() instanceof CraftingRecipe) craft.add((RecipeHolder<CraftingRecipe>) (RecipeHolder<?>) h);
                if (!NEW.contains(h.id().identifier().getNamespace())) continue;
                mine.add(h);
                types.merge(BuiltInRegistries.RECIPE_SERIALIZER.getKey(h.value().getSerializer()).toString(), 1, Integer::sum);
            }
            info("{} recipes in the pack, {} of the new mods: {}", all, mine.size(), types);
            StringBuilder ids = new StringBuilder();
            mine.stream().map(M::rid).sorted().forEach(s -> ids.append(s).append('\n'));
            java.nio.file.Files.writeString(java.nio.file.Path.of(System.getProperty("ma.classes")).resolveSibling("recipes_known.txt"), ids.toString());

            ContextMap ctx = SlotDisplayContext.fromLevel(ow());
            int tested = 0, right = 0;
            List<String> wrong = new ArrayList<>(), empty = new ArrayList<>(), conflicts = new ArrayList<>(), other = new ArrayList<>();
            long t0 = System.nanoTime();
            for (RecipeHolder<?> h : mine) {
                if (!(h.value() instanceof CraftingRecipe r)) continue;
                tested++;
                boolean ok = true;
                List<RecipeDisplay> ds = r.display();
                if (ds.isEmpty()) {
                    other.add(rid(h) + " has no display (" + r.getClass().getSimpleName() + ")");
                    continue;
                }
                for (int variant = 0; variant < 3 && ok; variant++) {
                    int w, he;
                    List<SlotDisplay> in;
                    ItemStack want;
                    if (ds.get(0) instanceof ShapedCraftingRecipeDisplay s) {
                        w = s.width();
                        he = s.height();
                        in = s.ingredients();
                        want = s.result().resolveForFirstStack(ctx);
                    } else if (ds.get(0) instanceof ShapelessCraftingRecipeDisplay s) {
                        in = s.ingredients();
                        w = in.size() <= 4 ? 2 : 3;
                        he = (in.size() + w - 1) / w;
                        want = s.result().resolveForFirstStack(ctx);
                    } else {
                        other.add(rid(h) + " " + ds.get(0).getClass().getSimpleName());
                        break;
                    }
                    List<ItemStack> grid = new ArrayList<>();
                    boolean miss = false;
                    for (int i = 0; i < w * he; i++) {
                        if (i >= in.size() || in.get(i) instanceof SlotDisplay.Empty) {
                            grid.add(ItemStack.EMPTY);
                            continue;
                        }
                        List<ItemStack> alt = in.get(i).resolveForStacks(ctx);
                        if (alt.isEmpty()) {
                            miss = true;
                            grid.add(ItemStack.EMPTY);
                        } else grid.add(alt.get(variant % alt.size()).copy());
                    }
                    if (miss) {
                        empty.add(rid(h));
                        ok = false;
                        break;
                    }
                    CraftingInput ci = CraftingInput.of(w, he, grid);
                    if (!r.matches(ci, ow())) {
                        wrong.add(rid(h) + " does not match its own ingredients " + grid);
                        ok = false;
                        break;
                    }
                    ItemStack made = r.assemble(ci);
                    if (made.isEmpty() || made.is(Items.BARRIER) || !ItemStack.isSameItem(made, want)) {
                        wrong.add(rid(h) + " makes " + made + ", shown " + want);
                        ok = false;
                    }
                    List<String> also = new ArrayList<>();
                    for (RecipeHolder<CraftingRecipe> o : craft) if (o.id() != h.id() && o.value().matches(ci, ow())) also.add(rid(o) + "=" + o.value().assemble(ci));
                    Optional<RecipeHolder<CraftingRecipe>> first = rm.getRecipeFor(RecipeType.CRAFTING, ci, ow());
                    ItemStack got = first.map(x -> x.value().assemble(ci)).orElse(ItemStack.EMPTY);
                    if (!also.isEmpty()) {
                        String s = rid(h) + " (" + made + ") also matches " + also + "; the grid gives " + got;
                        if (!conflicts.contains(s)) conflicts.add(s);
                    }
                }
                if (ok) right++;
            }
            info("crafting recipes tested {} with up to 3 alternatives per ingredient in {} ms", tested, (System.nanoTime() - t0) / 1000000);
            check("every crafting recipe of the new mods works in the grid", wrong.isEmpty() && empty.isEmpty(), right + " of " + tested + "; wrong " + wrong + "; ingredient without any item " + empty.size() + " " + empty.subList(0, Math.min(40, empty.size())));
            check("no recipe conflict", conflicts.isEmpty(), conflicts.size() + " " + conflicts.subList(0, Math.min(30, conflicts.size())));
            if (!other.isEmpty()) info("other: {}", other);

            // the other way round: do recipes of the pack now hit one of the new mods? (all recipes whose result is of another mod but use the same grid)
            List<String> bar = new ArrayList<>();
            for (RecipeHolder<?> h : mine) for (RecipeDisplay d : h.value().display()) if (d.result().resolveForFirstStack(ctx).is(Items.BARRIER)) bar.add(rid(h));
            check("no recipe shows a barrier as its result", bar.isEmpty(), bar);

            // recipes that lead to materials: which items do the tag outputs give?
            StringBuilder tags = new StringBuilder();
            for (RecipeHolder<?> h : mine) {
                String n = h.value().getClass().getSimpleName();
                if (n.contains("Tag") || n.contains("OreInfusion")) {
                    ItemStack s = h.value().display().isEmpty() ? ItemStack.EMPTY : h.value().display().get(0).result().resolveForFirstStack(ctx);
                    if (s.isEmpty() && n.contains("OreInfusion")) s = ((net.minecraft.world.item.ItemStack) call(call(get(h.value(), "result"), "resolve"), "create"));
                    tags.append(rid(h).substring(rid(h).indexOf(':') + 1)).append("=").append(s.getCount()).append('x').append(id(s)).append("; ");
                }
            }
            info("tag outputs: {}", tags);
        });
    }
}
