#!/bin/bash
# chain_g3.sh : third look at the furniture (the four round cellars) on the world copy w13; waits for the lock
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; export SRV_ARGS="--world w13"
for n in $(seq 1 120); do pgrep -f 'srvrun.py lf3' >/dev/null || break; sleep 10; done
echo "$(date -u +%H:%M:%S) endurance over, pack goes in"
rm -rf $SP/srv/w13/datapacks/home; cp -r out/packH $SP/srv/w13/datapacks/home
DC_TIMEOUT=1800 bash duo.sh hm3 2>&1 | tail -12 | cut -c1-300
timeout 100 bash lim.sh 600 python3 diffstate.py w13 d_bounce d_life d_home
echo "$(date -u +%H:%M:%S) end"
