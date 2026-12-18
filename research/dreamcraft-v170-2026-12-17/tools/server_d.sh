#!/bin/sh
# server_d.sh (under the build lock): the fixed RPG Series loot config (no armour from the fallback injector either):
# the fallback report must name no armour tier, and 68 + 152 chest tables x 15 rolls must give no RPG armour.
SP=/tmp/claude-0/s/227496826151/scratchpad
T=$SP/maj/tools; S=$SP/maj/srv; R=$SP/maj/runs
export UNDER_LOCK=1 XMX=6G
say() { echo "[$(date -u +%T)] $*"; }
cp $SP/p1/wt/pack/overrides/config/rpg_series/loot_equipment_v2.json $S/config/rpg_series/loot_equipment_v2.json
sh $T/srvctl.sh $S start
sh $T/srvctl.sh $S wait 'Done (' 900 || { say "server did not start"; sh $T/srvctl.sh $S stop; exit 1; }
cp $S/server.out $R/srvD.boot.log; say "srvD up: $(grep -c ERROR $S/server.out) ERROR lines"
say "armour tiers in the fallback report: $(grep -c 'loot_tier/tier_[0-9]_armors' $S/config/rpg_series/loot_fallback_report.json)"
python3 $T/loottest.py $S $R/loot_fixed.json 15 $SP/maj/fallback_armor_tables.json > $R/loot_fixed.txt 2>&1; tail -1 $R/loot_fixed.txt
sh $T/srvctl.sh $S stop; cp $S/server.out $R/srvD.log
say "server D done"
