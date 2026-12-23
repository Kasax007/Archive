#!/bin/bash
# chain_g2.sh : second look at the furniture (tree houses) on the world copy w13, then the second endurance test of the creatures (two days at full speed)
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; export SRV_ARGS="--world w13"
echo "$(date -u +%H:%M:%S) client"
DC_TIMEOUT=1800 bash duo.sh hm2 2>&1 | tail -12 | cut -c1-300
timeout 100 bash lim.sh 600 python3 diffstate.py w13 d_bounce d_life d_home
echo "$(date -u +%H:%M:%S) endurance"
flock $SP/ref/build.lock python3 srvrun.py lf3 proto/lf3.txt 6G > out/lf3.out 2>&1; tail -4 out/lf3.out | cut -c1-200
timeout 100 bash lim.sh 600 python3 diffstate.py w13 d_bounce d_life d_home
echo "$(date -u +%H:%M:%S) end"
