#!/bin/sh
# srvctl.sh DIR start|stop|cmd "<command>"|wait PATTERN [SECONDS] : a test dedicated server in DIR (console via FIFO).
D=$1; shift
J=$(ls -d /opt/jdk25/jdk-25* | head -1)/bin/java
cd "$D" || exit 1
case "$1" in
  start)
    # UNDER_LOCK=1: the caller holds the build lock itself (a server + client test session)
    [ -n "$UNDER_LOCK" ] || flock -n /tmp/claude-0/s/227496826151/scratchpad/ref/build.lock true || { echo "build lock held"; exit 9; }
    rm -f console.fifo; mkfifo console.fifo; : > server.out
    ( sleep 100000000 > console.fifo & echo $! > hold.pid )
    $J -Xmx${XMX:-7G} -XX:+UseG1GC -jar fabric-server-launch.jar nogui < console.fifo > server.out 2>&1 &
    echo $! > java.pid; echo "started $(cat java.pid)";;
  cmd)
    timeout 5 sh -c "printf '%s\n' \"$2\" > console.fifo";;
  wait)
    T=${3:-600}; i=0
    while [ $i -lt $T ]; do
      grep -q -- "$2" server.out 2>/dev/null && { echo "found after ${i}s"; exit 0; }
      kill -0 $(cat java.pid 2>/dev/null) 2>/dev/null || { echo "server died"; exit 2; }
      sleep 2; i=$((i+2))
    done; echo "timeout"; exit 1;;
  stop)
    [ -f java.pid ] && kill -0 $(cat java.pid) 2>/dev/null && { timeout 5 sh -c "echo stop > console.fifo"; for i in $(seq 1 60); do kill -0 $(cat java.pid) 2>/dev/null || break; sleep 2; done; kill $(cat java.pid) 2>/dev/null; }
    [ -f hold.pid ] && kill $(cat hold.pid) 2>/dev/null
    rm -f java.pid hold.pid; echo stopped;;
esac
