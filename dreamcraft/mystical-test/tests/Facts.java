package mt;

import net.kasax.matest.*;
import com.blakebr0.mysticalagriculture.api.util.AugmentUtils;
import com.blakebr0.mysticalagriculture.registry.AugmentRegistry;
import net.minecraft.core.*;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.*;
import net.minecraft.resources.*;
import net.minecraft.world.item.*;
import net.minecraft.world.item.crafting.*;
import net.minecraft.world.item.enchantment.*;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import java.util.*;

/** Facts that the quest texts name: amounts of recipes, what stays on upgraded gear, durability, ore drops, tooltips. */
public class Facts extends M {
    static final String A = "mysticalagriculture:", G = "mysticalagradditions:", C = "matc:";

    ItemStack grid(ItemStack... nine) {
        List<ItemStack> l = new ArrayList<>(List.of(nine));
        while (l.size() < 9) l.add(ItemStack.EMPTY);
        CraftingInput in = CraftingInput.of(3, 3, l);
        return srv.getRecipeManager().getRecipeFor(RecipeType.CRAFTING, in, ow()).map(h -> h.value().assemble(in)).orElse(ItemStack.EMPTY);
    }

    ItemStack grid(String pattern, Object... key) {
        ItemStack[] n = new ItemStack[9];
        String p = pattern.replace("/", "");
        for (int i = 0; i < 9; i++) {
            char c = i < p.length() ? p.charAt(i) : ' ';
            n[i] = ItemStack.EMPTY;
            for (int k = 0; k < key.length; k += 2) if (key[k].toString().charAt(0) == c) n[i] = key[k + 1] instanceof ItemStack s ? s.copy() : st(key[k + 1].toString());
        }
        return grid(n);
    }

    void want(String what, ItemStack got, String id, int n) {
        check(what, id(got).equals(id) && got.getCount() == n, got.getCount() + " " + id(got));
    }

    Holder<Enchantment> en(String n) {
        return srv.registryAccess().lookupOrThrow(Registries.ENCHANTMENT).getOrThrow(ResourceKey.create(Registries.ENCHANTMENT, Identifier.parse("minecraft:" + n)));
    }

    @Override
    public void run(String args) throws Exception {
        go(() -> {
            want("8 iron essences make 6 iron ingots", grid("EEE/E E/EEE", "E", A + "iron_essence"), "minecraft:iron_ingot", 6);
            want("8 gold essences", grid("EEE/E E/EEE", "E", A + "gold_essence"), "minecraft:gold_ingot", 4);
            want("9 diamond essences make 1 diamond", grid("EEE/EEE/EEE", "E", A + "diamond_essence"), "minecraft:diamond", 1);
            want("8 netherite essences", grid("EEE/E E/EEE", "E", A + "netherite_essence"), "minecraft:netherite_ingot", 1);
            want("9 dragon egg essences make 1 chunk", grid("EEE/EEE/EEE", "E", A + "dragon_egg_essence"), G + "dragon_egg_chunk", 1);
            want("9 nether star essences make 1 shard", grid("EEE/EEE/EEE", "E", A + "nether_star_essence"), G + "nether_star_shard", 1);
            for (String[] t : new String[][]{{"dragon_egg_chunk", "minecraft:dragon_egg"}, {"nether_star_shard", "minecraft:nether_star"}}) {
                String s = "";
                for (String p : new String[]{"EEE/   /   ", "E  /E  /E  ", " E /EE /   ", " E /E E/   "}) s += p.replace(" ", ".") + "=" + grid(p, "E", G + t[0]) + " ";
                check("three " + t[0] + " make " + t[1], s.contains(t[1].substring(10)), s);
            }
            want("experience essences make 8 droplets", grid("EEE/E E/EEE", "E", A + "experience_essence"), A + "experience_droplet", 8);
            want("master crystal turns blocks of essence", grid(" E /ECE/ E ", "E", A + "inferium_block", "C", A + "master_infusion_crystal"), A + "prudentium_block", 1);
            info("tier crystal with blocks of essence: {}", grid(" E /ECE/ E ", "E", A + "inferium_block", "C", C + "inferium_crystal"));
            want("prudentium by the inferium crystal", grid(" E /ECE/ E ", "E", A + "inferium_essence", "C", C + "inferium_crystal"), A + "prudentium_essence", 1);
            StringBuilder cr = new StringBuilder();
            for (String t : new String[]{"inferium", "prudentium", "tertium", "imperium", "supremium"})
                for (String e : new String[]{"inferium", "prudentium", "tertium", "imperium", "supremium"}) {
                    ItemStack r = grid(" E /ECE/ E ", "E", A + e + "_essence", "C", C + t + "_crystal");
                    if (!r.isEmpty()) cr.append(t).append("_crystal + ").append(e).append(" = ").append(r).append("; ");
                }
            info("which crystal does what: {}", cr);
            info("master crystal by insanium: {}, by supremium: {}", grid("EPE/PGP/EPE", "P", A + "prosperity_shard", "E", G + "insanium_essence", "G", C + "supremium_crystal"), grid("EPE/PGP/EPE", "P", A + "prosperity_shard", "E", A + "supremium_essence", "G", C + "supremium_crystal"));
            info("the mod's own infusion crystal (switched off by matc?): {}", grid("EPE/PGP/EPE", "P", A + "prosperity_shard", "E", A + "inferium_essence", "G", A + "prosperity_gemstone"));
            StringBuilder un = new StringBuilder();
            for (String e : new String[]{A + "prudentium", A + "tertium", A + "imperium", A + "supremium", G + "insanium"}) un.append(e).append(" -> ").append(grid("E  /   /   ", "E", e + "_essence")).append("; ");
            info("one essence back into the lower tier: {}", un);
            want("fertilizer with bone meal", grid("ExE/xDx/ExE", "E", A + "inferium_essence", "x", "minecraft:bone_meal", "D", "minecraft:diamond"), A + "mystical_fertilizer", 4);
            want("fertilizer with fertilized essence", grid("ExE/xDx/ExE", "E", A + "inferium_essence", "x", A + "fertilized_essence", "D", "minecraft:diamond"), A + "mystical_fertilizer", 8);
            want("insanium gemstone", grid("GEE/   /   ", "G", A + "prosperity_gemstone", "E", G + "insanium_essence"), G + "insanium_gemstone", 1);
            want("awakened block gives 9 essences", grid("B  /   /   ", "B", A + "awakened_supremium_block"), A + "awakened_supremium_essence", 9);
            // the hoe stays
            for (String soil : new String[]{"minecraft:dirt", "minecraft:grass_block", "minecraft:farmland"}) {
                ItemStack hoe = st("minecraft:iron_hoe");
                CraftingInput in = CraftingInput.of(3, 1, List.of(hoe, st(A + "inferium_essence"), st(soil)));
                var h = srv.getRecipeManager().getRecipeFor(RecipeType.CRAFTING, in, ow());
                info("iron hoe + inferium essence + {}: {} left over {}", soil, h.map(x -> x.value().assemble(in)).orElse(ItemStack.EMPTY), h.map(x -> x.value().getRemainingItems(in).toString()).orElse("-"));
            }
            info("inferium essence + farmland: {}", grid("EF /   /   ", "E", A + "inferium_essence", "F", "minecraft:farmland"));
        });
        // what stays on the gear when it is upgraded
        go(() -> {
            ItemStack d = st("minecraft:diamond_pickaxe");
            d.enchant(en("efficiency"), 5);
            d.enchant(en("mending"), 1);
            d.set(DataComponents.CUSTOM_NAME, net.minecraft.network.chat.Component.literal("Old Friend"));
            d.setDamageValue(700);
            ItemStack r = d;
            for (String t : new String[]{"inferium", "prudentium", "tertium", "imperium", "supremium"}) {
                ItemStack before = r;
                r = grid(" G /ISI/ G ", "G", A + t + "_gemstone", "I", A + t + "_ingot", "S", r);
                info("upgrade to {}: {} max damage {} damage {} enchantments {} name {} augments {}", t, id(r), r.getMaxDamage(), r.getDamageValue(), r.getEnchantments().size(), r.getHoverName().getString(), r.isEmpty() ? "-" : AugmentUtils.getAugments(r).size());
                if (r.isEmpty()) break;
                if (t.equals("inferium")) {
                    check("enchantments and name stay when diamond gear becomes inferium gear", r.getEnchantments().size() == before.getEnchantments().size() && r.getHoverName().getString().equals("Old Friend"), r.getComponentsPatch());
                }
                if (t.equals("prudentium")) {
                    AugmentUtils.addAugment(r, AugmentRegistry.getInstance().getAugmentById(Identifier.parse(A + "mining_aoe_i")), 0);
                    info("augment mining_aoe_i on prudentium pickaxe: {}", AugmentUtils.getAugments(r).size());
                    if (AugmentUtils.getAugments(r).isEmpty()) continue;
                }
                if (t.equals("tertium")) check("augments stay when the gear is upgraded", AugmentUtils.getAugments(before).size() == 1 && AugmentUtils.getAugments(r).size() == 1, AugmentUtils.getAugments(before).size() + " before, " + AugmentUtils.getAugments(r).size() + " after");
            }
            check("supremium pickaxe cannot break", !r.isDamageableItem(), id(r) + " max damage " + r.getMaxDamage());
            StringBuilder s = new StringBuilder();
            for (String t : new String[]{"inferium", "prudentium", "tertium", "imperium", "supremium", "awakened_supremium"}) {
                s.append(t).append(": ");
                for (String g : new String[]{"sword", "pickaxe", "axe", "shovel", "hoe", "bow", "crossbow", "shears", "fishing_rod", "sickle", "scythe", "spear", "helmet", "chestplate", "leggings", "boots"}) {
                    ItemStack x = st(A + t + "_" + g);
                    s.append(g).append(' ').append(x.isDamageableItem() ? x.getMaxDamage() : "never breaks").append(", ");
                }
                s.append("| ");
            }
            info("durability: {}", s);
        });
        // ore drops
        go(() -> {
            BlockPos p = new BlockPos(200, 200, 200);
            ItemStack iron = st("minecraft:iron_pickaxe"), stone = st("minecraft:stone_pickaxe"), f3 = st("minecraft:diamond_pickaxe"), silk = st("minecraft:diamond_pickaxe");
            f3.enchant(en("fortune"), 3);
            silk.enchant(en("silk_touch"), 1);
            for (String o : new String[]{A + "inferium_ore", A + "deepslate_inferium_ore", A + "prosperity_ore", A + "deepslate_prosperity_ore", A + "soulium_ore", G + "nether_inferium_ore", G + "nether_prosperity_ore", G + "end_inferium_ore", G + "end_prosperity_ore", A + "soul_glass", A + "soulstone"}) {
                BlockState b = bs(o);
                StringBuilder s = new StringBuilder();
                for (ItemStack t : new ItemStack[]{stone, iron, f3, silk}) {
                    int n = 0;
                    TreeSet<String> ids = new TreeSet<>();
                    int min = 99, max = 0;
                    for (int i = 0; i < 1000; i++) {
                        int one = 0;
                        for (ItemStack x : Block.getDrops(b, ow(), p, null, null, t)) {
                            ids.add(id(x));
                            one += x.getCount();
                        }
                        n += one;
                        min = Math.min(min, one);
                        max = Math.max(max, one);
                    }
                    s.append(t == stone ? "stone" : t == iron ? "iron" : t == f3 ? "fortune 3" : "silk touch").append(" (correct tool ").append(t.isCorrectToolForDrops(b)).append(") ").append(n / 1000.0).append(" (").append(min).append('-').append(max).append(") ").append(ids).append("; ");
                }
                info("drops of {}: {}", o, s);
            }
        });
        // tooltips
        go(() -> {
            for (String i : new String[]{A + "iron_seeds", A + "nether_star_seeds", A + "inferium_seeds", C + "inferium_crystal", A + "master_infusion_crystal", A + "watering_can", A + "supremium_watering_can", A + "mining_aoe_ii_augment", A + "inferium_growth_accelerator", A + "supremium_growth_accelerator", A + "soulium_dagger", A + "inferium_farmland", A + "wand", A + "diamond_scythe", A + "supremium_scythe", A + "supremium_pickaxe", A + "experience_capsule", A + "soul_jar", A + "supremium_upgrade", A + "harvester"}) {
                StringBuilder s = new StringBuilder();
                try {
                    for (var c : st(i).getTooltipLines(Item.TooltipContext.of(ow()), null, TooltipFlag.NORMAL)) s.append(c.getString()).append(" | ");
                } catch (Throwable t) {
                    s.append(t);
                }
                info("tooltip {}: {}", i, s);
            }
        });
    }
}
