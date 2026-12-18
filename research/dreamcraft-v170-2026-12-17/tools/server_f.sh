#!/bin/sh
# server_f.sh (under the build lock): RPG Series loot with roll factors from the real tag sizes (each item of a tag
# carries the entry's weight): 68 chest tables x 30 rolls; weapons + jewellery should come as often as with the
# V1.6.12 config (300 in 68 x 15), armour never; tables that only had armour must stay out of the fallback injector.
SP=/tmp/claude-0/s/227496826151/scratchpad
T=$SP/maj/tools; S=$SP/maj/srv; R=$SP/maj/runs
export UNDER_LOCK=1 XMX=6G
say() { echo "[$(date -u +%T)] $*"; }
cp $SP/p1/wt/pack/overrides/config/rpg_series/loot_equipment_v2.json $S/config/rpg_series/loot_equipment_v2.json
sh $T/srvctl.sh $S start
sh $T/srvctl.sh $S wait 'Done (' 900 || { say "server did not start"; sh $T/srvctl.sh $S stop; exit 1; }
cp $S/server.out $R/srvF.boot.log; say "srvF up: $(grep -c ERROR $S/server.out) ERROR lines"
say "armour tiers in the fallback report: $(grep -c 'loot_tier/tier_[0-9]_armors' $S/config/rpg_series/loot_fallback_report.json)"
say "lone_citadel forge chest in the fallback: $(grep -c 'lone_citadel/c_forge_chest' $S/config/rpg_series/loot_fallback_report.json)"
python3 $T/loottest.py $S $R/loot_final.json 30 > $R/loot_final.txt 2>&1; tail -1 $R/loot_final.txt
sh $T/srvctl.sh $S stop; cp $S/server.out $R/srvF.log
say "server F done"
