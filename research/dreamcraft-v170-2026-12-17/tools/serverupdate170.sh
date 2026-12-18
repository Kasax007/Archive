#!/bin/sh
# Community server to V1.7.0 as soon as Bisect's catalog has it (after the server pack is marked on CurseForge).
# With players online the update tool counts down 30 minutes in the chat first (author 18.12.2026). Every step stops
# the chain on a STOP. Log: $SP/maj/serverupdate170.log
SP=/tmp/claude-0/s/227496826151/scratchpad
T=$SP/p1/wt/tools/community-server
Z="$SP/maj/out/Dreamcraft 26.3 V1.7.0 Server Pack.zip"
SNAP=$SP/maj/server-snapshot-1.7.0
cd $T || exit 1
echo "start $(date -u +%T)"
i=0
while [ $i -lt 144 ]; do   # at most 12 hours, every 5 minutes
  v=$(timeout 100 python3 -c "
import sys; sys.path.insert(0, '.')
import server_update as su
s = su.Server('cea4ac7f', '1.7.0', sys.argv[1], sys.argv[2]); a = s.catalog(); print(a and a['modpack_version'])" "$Z" "$SNAP" 2>/dev/null | tail -1)
  [ "$v" = "1.7.0" ] && break
  [ $((i % 6)) -eq 0 ] && echo "$(date -u +%T) catalog at $v"
  sleep 300
  i=$((i + 1))
done
[ "$v" = "1.7.0" ] || { echo "STOP: catalog never reached 1.7.0"; exit 3; }
echo "$(date -u +%T) catalog at 1.7.0"
sleep 60   # let Bisect finish publishing the jar
timeout 600 python3 server_update.py cea4ac7f 1.7.0 "$Z" snapshot --snap "$SNAP" || { echo "STOP: snapshot"; exit 4; }
timeout 9000 python3 server_update.py cea4ac7f 1.7.0 "$Z" all --announce 30 --snap "$SNAP" || { echo "STOP: all"; exit 5; }
echo "UPDATED $(date -u +%T)"
