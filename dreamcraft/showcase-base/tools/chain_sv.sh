#!/bin/bash
# chain_sv.sh PID : after chain_lf.sh - the server group of the release check once more with access to the internet, then the rehearsal of tonight's installation of the two additions
SP=/tmp/claude-0/s/227496826151/scratchpad; W=$SP/weekly-2026-12-23-v181
while kill -0 $1 2>/dev/null; do sleep 5; done
echo "$(date -u +%H:%M:%S) server group with internet"
( cd $SP/p1/wt; export SP JAVA_HOME=/opt/jdk25/jdk-25.0.5.1+2 DC_BASELINES=$SP/arc/research/dreamcraft-releases; python3 tools/dctest/release_check.py --client-zip "$W/Dreamcraft 26.3 V1.8.1.zip" --server-zip "$W/Dreamcraft 26.3 V1.8.1 Server Pack.zip" --jars $SP/maj/jars181 --out $SP/maj/rc181w --only server --lock $SP/ref/build.lock > $SP/maj/rc181s.out 2>&1 ); echo "exit $?"
echo "$(date -u +%H:%M:%S) done"
