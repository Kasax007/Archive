#!/bin/bash
# every 15 s: time, waiting runs, the holder's age and what it runs, load, the game JVM's processor share
L=/tmp/claude-0/s/559050386847/scratchpad/wf24/lock.csv
while [ ! -f /tmp/claude-0/s/559050386847/scratchpad/wf24/lock.stop ]; do
  w=0; h=none; a=0
  for p in $(pgrep -x flock); do
    c=$(pgrep -P $p | head -1)
    if [ -n "$c" ]; then a=$(ps -o etimes= -p $c | tr -d ' '); h=$(tr '\0' ' ' < /proc/$p/cmdline | grep -oE "PctScript='[^']*'|PtestFilter=[^ ]*|Pbalance=[^ ]*|runGameTest|animcheck|runProductionServer|/home/user/wt/[a-z-]*" | head -1 | cut -c1-90); d=$(readlink /proc/$p/cwd); h="$(basename "$d") $h"
    else w=$((w+1)); fi
  done
  echo "$(date -u +%H:%M:%S),$w,$a,$h,$(cut -d' ' -f1 /proc/loadavg)" >> $L
  sleep 15
done
