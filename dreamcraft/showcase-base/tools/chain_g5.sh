#!/bin/bash
# chain_g5.sh : last look: the corrected chess board and the pet hall, on the world copy w13; after the pet test (chain_g4)
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; export SRV_ARGS="--world w13"
for n in $(seq 1 400); do pgrep -f 'chain_g4.sh' >/dev/null || break; sleep 10; done
echo "$(date -u +%H:%M:%S) pet test over, packs go in"
rm -rf $SP/srv/w13/datapacks/home $SP/srv/w13/datapacks/life; cp -r out/packH $SP/srv/w13/datapacks/home; cp -r out/packL_n $SP/srv/w13/datapacks/life
DC_TIMEOUT=1800 bash duo.sh hm4 2>&1 | tail -12 | cut -c1-300
timeout 100 bash lim.sh 600 python3 diffstate.py w13 d_bounce d_life d_home
echo "$(date -u +%H:%M:%S) end"
