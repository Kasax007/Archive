package mt;

import net.kasax.matest.*;
import com.blakebr0.mysticalagriculture.api.crop.Crop;
import com.blakebr0.mysticalagriculture.registry.CropRegistry;
import net.minecraft.core.*;
import net.minecraft.core.registries.*;
import net.minecraft.resources.*;
import net.minecraft.util.context.ContextMap;
import net.minecraft.world.item.*;
import net.minecraft.world.item.crafting.*;
import net.minecraft.world.item.crafting.display.*;
import net.minecraft.world.level.block.*;
import net.minecraft.world.level.block.state.BlockState;
import java.util.*;

/** The pack's own files for the new mods: crops on and off, recipes, loot, tags, the Dream Star. */
public class PackFiles extends Facts {
    static final int Y = 233;

    RecipeHolder<?> recipe(String id) {
        return srv.getRecipeManager().getRecipes().stream().filter(h -> h.id().identifier().toString().equals(id)).findFirst().orElse(null);
    }

    @Override
    public void run(String args) throws Exception {
        go(() -> {
            List<String> on = new ArrayList<>(), off = new ArrayList<>(), no = new ArrayList<>();
            Map<String, String> mat = new TreeMap<>();
            for (Crop c : CropRegistry.getInstance().getCrops()) {
                String n = c.getId().getPath();
                if (!c.isEnabled()) {
                    off.add(n);
                    continue;
                }
                on.add(n);
                Ingredient ing = null;
                try {
                    ing = c.getCraftingMaterial(srv.registryAccess());
                } catch (Exception e) {
                    // no material
                }
                ItemStack one = ing == null ? ItemStack.EMPTY : one(ing);
                if (one.isEmpty()) no.add(n);
                else mat.put(n, id(one));
            }
            info("{} crops on, {} off, on but without a material {}", on.size(), off.size(), no);
            List<String> six = List.of("limestone", "marble", "basalt", "apatite", "graphite", "constantan");
            check("the six crops without a use are off", off.containsAll(six), "off of the six: " + six.stream().filter(off::contains).toList());
            check("rubber and uranium can be grown", "techreborn:rubber".equals(mat.get("rubber")) && "techreborn:raw_uranium".equals(mat.get("uranium")), "rubber " + mat.get("rubber") + ", uranium " + mat.get("uranium"));
            info("materials: {}", mat);
            for (String s : new String[]{"rubber", "uranium"}) {
                RecipeHolder<?> h = recipe("mysticalagriculture:seed/infusion/" + s);
                check(s + " seeds have an infusion recipe", h != null, h == null ? "none; " + srv.getRecipeManager().getRecipes().stream().map(M::rid).filter(x -> x.contains(s) && x.contains("mystical")).toList() : rid(h));
            }
            want("8 uranium essences make 2 raw uranium", grid("EEE/E E/EEE", "E", A + "uranium_essence"), "techreborn:raw_uranium", 2);
            want("3 rubber essences make 8 rubber", grid("EEE/   /   ", "E", A + "rubber_essence"), "techreborn:rubber", 8);
            check("the two recipes without a result are gone", recipe("mysticalagriculture:essence/chisel/limestone") == null && recipe("mysticalagriculture:essence/chisel/marble") == null, "limestone " + (recipe("mysticalagriculture:essence/chisel/limestone") != null) + ", marble " + (recipe("mysticalagriculture:essence/chisel/marble") != null));

            // the glass that dropped nothing
            stage(ow(), 1600, Y, 1600, 1610, Y + 3, 1610, "minecraft:stone");
            BlockPos p = new BlockPos(1604, Y, 1604);
            set(p, "mysticalagriculture:soul_glass");
            List<ItemStack> d = Block.getDrops(ow().getBlockState(p), ow(), p, null);
            check("soul glass drops itself", d.size() == 1 && id(d.get(0)).equals("mysticalagriculture:soul_glass"), d);

            // the Dream Star needs the gemstone now
            RecipeHolder<?> star = recipe("questsicons:dream_star");
            if (star == null || !(star.value() instanceof CraftingRecipe r) || !(r.display().get(0) instanceof ShapedCraftingRecipeDisplay s)) {
                check("the Dream Star has its recipe", false, star == null ? "none" : star.value().getClass());
                return;
            }
            ContextMap ctx = SlotDisplayContext.fromLevel(ow());
            List<ItemStack> nine = new ArrayList<>();
            for (SlotDisplay x : s.ingredients()) nine.add(x.resolveForFirstStack(ctx).copyWithCount(1));
            CraftingInput in = CraftingInput.of(3, 3, nine);
            ItemStack made = srv.getRecipeManager().getRecipeFor(RecipeType.CRAFTING, in, ow()).map(h -> h.value().assemble(in)).orElse(ItemStack.EMPTY);
            check("the Dream Star is made of its nine treasures", id(made).equals("questsicons:dream_star"), made + " of " + nine.stream().map(T::id).toList());
            int g = -1;
            for (int i = 0; i < 9; i++) if (id(nine.get(i)).equals("mysticalagradditions:insanium_gemstone")) g = i;
            check("one of them is the insanium gemstone", g >= 0, "place " + g);
            if (g >= 0) {
                nine.set(g, st("mysticalagriculture:supremium_gemstone"));
                CraftingInput without = CraftingInput.of(3, 3, nine);
                check("without the gemstone there is no Dream Star", srv.getRecipeManager().getRecipeFor(RecipeType.CRAFTING, without, ow()).isEmpty(), "supremium gemstone in its place");
            }
        });
    }
}
