#!/bin/bash
# after the release check (it holds the build lock): the Bounce Bay with server and client, then the server-only test of carts, bank and grove
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base
unset JAVA_TOOL_OPTIONS _JAVA_OPTIONS; export JAVA_HOME=/opt/jdk25/jdk-25.0.5.1+2
# wait until the release check is really over (its server run may let go of the lock for a moment)
while kill -0 $1 2>/dev/null; do sleep 5; done
echo "$(date -u +%H:%M:%S) bounce bay"
DC_TIMEOUT=2400 bash duo.sh bb1 > out/bb1.duo 2>&1; echo "exit $?"
echo "$(date -u +%H:%M:%S) mf1"
flock $SP/ref/build.lock python3 srvrun.py mf1 proto/mf1.txt > out/mf1.out 2>&1; echo "exit $?"
echo "$(date -u +%H:%M:%S) done"
