#!/bin/bash
# chain_b2.sh PID : after chain_bb.sh - the improved Bounce Bay once more (range with the larger second target, elevators, hut) in world w11
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS; export JAVA_HOME=/opt/jdk25/jdk-25.0.5.1+2
while kill -0 $1 2>/dev/null; do sleep 2; done
rm -rf $SP/srv/w11/datapacks/bounce; cp -r out/packB_new $SP/srv/w11/datapacks/bounce
echo "$(date -u +%H:%M:%S) bay again"
DC_TIMEOUT=2400 bash duo.sh bb2 > out/bb2.duo 2>&1; echo "exit $?"
echo "$(date -u +%H:%M:%S) done"
