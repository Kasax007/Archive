#!/bin/bash
# chain_g4.sh : does the tide dragon stay in the hall? on the world copy w13, after the picture run hm3; waits for the lock
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; export SRV_ARGS="--world w13"
for n in $(seq 1 240); do pgrep -f 'chain_g3.sh' >/dev/null || break; sleep 10; done
flock $SP/ref/build.lock python3 srvrun.py lf4 proto/lf4.txt 5G
timeout 100 bash lim.sh 600 python3 lf4eval.py
echo "$(date -u +%H:%M:%S) end"
