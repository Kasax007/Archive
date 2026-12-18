#!/bin/sh
# server_e.sh (under the build lock): the admin test again with the final server configs (FastRTP for /rtp,
# Essential Commands' own /rtp off): the test client joins as an operator, then as a normal player.
SP=/tmp/claude-0/s/227496826151/scratchpad
T=$SP/maj/tools; S=$SP/maj/srv; R=$SP/maj/runs
export UNDER_LOCK=1 XMX=4G   # with the test client (5G) beside it: 6G left too little memory (OOM kill, 17.12.)
say() { echo "[$(date -u +%T)] $*"; }
cp -r $SP/p1/wt/pack/overrides/config/. $S/config/
rm -rf $S/world   # a fresh world: no spawn point or player state from earlier runs
python3 - <<'PY'
import json
d='/tmp/claude-0/s/227496826151/scratchpad/maj/srv'
u={'uuid': '1e8593f6-fe5a-3a33-8619-c997be992168', 'name': 'DcTester'}
json.dump([dict(u, level=4, bypassesPlayerLimit=False)], open(f'{d}/ops.json', 'w'))
json.dump([u], open(f'{d}/whitelist.json', 'w'))
PY
sh $T/srvctl.sh $S start
sh $T/srvctl.sh $S wait 'Done (' 900 || { say "server did not start"; sh $T/srvctl.sh $S stop; exit 1; }
cp $S/server.out $R/srvE.boot.log; say "srvE up: $(grep -c ERROR $S/server.out) ERROR lines"
rm -rf "$SP/p1/wt/tools/dctest/build/run/client/saves/New World"
(cd $SP/p1/wt/tools/dctest && SP=$SP DC_OUT=$R DC_XMX=4G DC_SCREEN=1920x1080x24 DC_TIMEOUT=1500 sh ./dcrun.sh adm9 -Pscene=newmods -Pplan=$SP/maj/admin_plan.json -Pserver=127.0.0.1:25598 -Puser=DcTester -Pnodev)
grep -E "RESULT" $R/adm9.latest.log | tail -1
sh $T/srvctl.sh $S stop; cp $S/server.out $R/srvE.log
say "server E done"
