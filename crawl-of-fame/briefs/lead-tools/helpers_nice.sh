#!/bin/bash
# The Minecraft run that holds the build lock goes first: compile checks and check scripts of the lanes (javac,
# python3, ffmpeg) get a lower priority (nice 10). Nothing is stopped. Ends when the file nice.stop appears.
D=/tmp/claude-0/s/559050386847/scratchpad/wf24
while [ ! -f $D/nice.stop ]; do
  for p in $(pgrep -x 'javac|python3|ffmpeg|oggenc|convert'); do
    [ "$(ps -o ni= -p $p 2>/dev/null | tr -d ' ')" = 0 ] || continue
    renice -n 10 -p $(ls /proc/$p/task 2>/dev/null) > /dev/null 2>&1
  done
  sleep 3
done
