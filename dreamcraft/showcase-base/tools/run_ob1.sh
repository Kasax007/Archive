#!/bin/bash
# run_ob1.sh : skis, telescope and planets with the right key, on the test world w15 (bounce, life and home stand there); waits for the build lock
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base; export SRV_ARGS="--world w15"
DC_TIMEOUT=1200 bash duo.sh ob1 2>&1 | tail -12 | cut -c1-300; echo "$(date -u +%H:%M:%S) end"
