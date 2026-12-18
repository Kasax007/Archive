#!/bin/sh
# server_session.sh: the server tests of the 1.7 update, one after the other, run under the build lock (flock).
#  A  loot of 64 chest tables x 15 with the ORIGINAL RPG Series loot config (srv/config/rpg_series as generated)
#  B  the pack's 1.7 configs (no RPG armour in chests, /rtp, Structurify villages) on a fresh world:
#     loot again, /locate villages from 25 points, the admin test with the test client (DcTester joins)
#  C  the V1.6.12 server pack (srvbase), same seed: /locate villages from the same 25 points
SP=/tmp/claude-0/s/227496826151/scratchpad
T=$SP/maj/tools; S=$SP/maj/srv; B=$SP/maj/srvbase; R=$SP/maj/runs
export UNDER_LOCK=1 XMX=6G
say() { echo "[$(date -u +%T)] $*"; }
boot() {  # boot DIR NAME
  sh $T/srvctl.sh "$1" start
  sh $T/srvctl.sh "$1" wait 'Done (' 900 || { say "$2 did not start"; tail -30 "$1/server.out"; sh $T/srvctl.sh "$1" stop; return 1; }
  cp "$1/server.out" "$R/$2.boot.log"; say "$2 up: $(grep -c 'ERROR' "$1/server.out") ERROR lines"
}

say "A: original loot config"
cmp -s $S/config/rpg_series/loot_equipment_v2.json $SP/maj/loot_equipment_v2.original.json || cp $SP/maj/loot_equipment_v2.original.json $S/config/rpg_series/loot_equipment_v2.json
boot $S srvA && { python3 $T/loottest.py $S $R/loot_old.json 15 > $R/loot_old.txt 2>&1; tail -1 $R/loot_old.txt; sh $T/srvctl.sh $S stop; cp $S/server.out $R/srvA.log; }

say "B: 1.7 configs, fresh world"
cp -r $SP/p1/wt/pack/overrides/config/. $S/config/
rm -rf $S/world
python3 - <<'PY'
import json
d='/tmp/claude-0/s/227496826151/scratchpad/maj/srv'
u={'uuid': '1e8593f6-fe5a-3a33-8619-c997be992168', 'name': 'DcTester'}
json.dump([dict(u, level=4, bypassesPlayerLimit=False)], open(f'{d}/ops.json', 'w'))
json.dump([u], open(f'{d}/whitelist.json', 'w'))
PY
boot $S srvB && {
  python3 $T/loottest.py $S $R/loot_new.json 15 > $R/loot_new.txt 2>&1; tail -1 $R/loot_new.txt
  python3 $T/villages.py $S $R/villages_17.json > $R/villages_17.txt 2>&1; say "villages 1.7: $(grep -c ' -> \[' $R/villages_17.txt) found"
  rm -rf "$SP/p1/wt/tools/dctest/build/run/client/saves/New World"
  (cd $SP/p1/wt/tools/dctest && SP=$SP DC_OUT=$R DC_SCREEN=1920x1080x24 DC_TIMEOUT=1500 sh ./dcrun.sh adm1 -Pscene=newmods -Pplan=$SP/maj/admin_plan.json -Pserver=127.0.0.1:25598 -Puser=DcTester -Pnodev)
  grep -E "RESULT" $R/adm1.latest.log | tail -1
  sh $T/srvctl.sh $S stop; cp $S/server.out $R/srvB.log
}

say "C: V1.6.12 server, same seed"
rm -rf $B/world
boot $B srvC && { python3 $T/villages.py $B $R/villages_1612.json > $R/villages_1612.txt 2>&1; say "villages 1.6.12: $(grep -c ' -> \[' $R/villages_1612.txt) found"; sh $T/srvctl.sh $B stop; cp $B/server.out $R/srvC.log; }
say "server session done"
