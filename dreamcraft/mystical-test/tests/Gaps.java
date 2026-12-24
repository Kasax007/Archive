package mt;

import net.kasax.matest.*;
import net.minecraft.core.*;

/** Which places of the harvester's test field hold no crop, and why? */
public class Gaps extends Crops {
    void gaps(String when, BlockPos c, int r) throws Exception {
        go(() -> {
            int n = 0;
            for (BlockPos p : BlockPos.betweenClosed(c.offset(-r, 1, -r), c.offset(r, 1, r))) if (age(ow(), p) < 0) {
                n++;
                info("{}: no crop at {} {}: {} on {}", when, p.getX() - c.getX(), p.getZ() - c.getZ(), ow().getBlockState(p), ow().getBlockState(p.below()));
            }
            info("{}: {} gaps", when, n);
        });
    }

    @Override
    public void run(String args) throws Exception {
        gaps("after the last test", new BlockPos(X + 60, Y, Z + 60), 7);
        BlockPos c = field(60, 7, "mysticalagriculture:inferium_farmland", "iron", 7);
        ticks(60);
        gaps("fresh field, no machine", c, 7);
        BlockPos h = c.offset(0, 1, 5);
        go(() -> {
            for (BlockPos p : BlockPos.betweenClosed(c.offset(-7, 1, 5), c.offset(7, 1, 7))) set(p.immutable(), "minecraft:air");
            set(h, "mysticalagriculture:harvester[facing=north]");
            ((com.blakebr0.mysticalagriculture.api.machine.IUpgradeableMachine) be(ow(), h)).getUpgradeInventory().setStack(st("mysticalagriculture:tertium_upgrade"));
        });
        ticks(3);
        long t = -1;
        for (int k = 0; k < 60 && t < 0; k++) {
            go(() -> maSetEnergy(be(ow(), h), 80000));
            ticks(60);
            if (on(() -> count(c, 4, 7)) == 0) t = k;
        }
        gaps("after a harvester with 9x9 crops, " + t, c, 4);
        int young = on(() -> { int n = 0; for (BlockPos p : BlockPos.betweenClosed(c.offset(-4, 1, -4), c.offset(4, 1, 4))) if (age(ow(), p) >= 0 && age(ow(), p) < 7) n++; return n; });
        check("a harvester with 9x9 crops leaves no gap", young == 81, young + " of 81 crops stand again");
    }
}
