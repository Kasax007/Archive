#!/bin/bash
# chain_lf.sh PID : after chain_bb.sh - the world group of the release check once more (this time with access to the internet), then the creatures: one day on the server, then pictures
SP=/tmp/claude-0/s/227496826151/scratchpad; W=$SP/weekly-2026-12-23-v181
while kill -0 $1 2>/dev/null; do sleep 5; done
echo "$(date -u +%H:%M:%S) world group with internet"
( cd $SP/p1/wt; export SP JAVA_HOME=/opt/jdk25/jdk-25.0.5.1+2 DC_BASELINES=$SP/arc/research/dreamcraft-releases; python3 tools/dctest/release_check.py --client-zip "$W/Dreamcraft 26.3 V1.8.1.zip" --server-zip "$W/Dreamcraft 26.3 V1.8.1 Server Pack.zip" --jars $SP/maj/jars181 --out $SP/maj/rc181w --only world --lock $SP/ref/build.lock > $SP/maj/rc181w.out 2>&1 ); echo "exit $?"
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS; export JAVA_HOME=/opt/jdk25/jdk-25.0.5.1+2; cd $SP/base; export SRV_ARGS="--world w12"
echo "$(date -u +%H:%M:%S) creatures: one day"
flock $SP/ref/build.lock python3 srvrun.py lf1 proto/lf1.txt 6G > out/lf1.out 2>&1; echo "exit $?"
echo "$(date -u +%H:%M:%S) creatures: pictures"
DC_TIMEOUT=2400 bash duo.sh lf2 > out/lf2.duo 2>&1; echo "exit $?"
echo "$(date -u +%H:%M:%S) done"
