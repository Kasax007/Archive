#!/bin/sh
rm -rf "/tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest/build/run/client/saves/New World"
cd /tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest && SP=/tmp/claude-0/s/227496826151/scratchpad DC_OUT=/tmp/claude-0/s/227496826151/scratchpad/maj/runs DC_SCREEN=1920x1080x24 DC_TIMEOUT=1500 sh ./dcrun.sh nm5 -Pscene=newmods -Pplan=/tmp/claude-0/s/227496826151/scratchpad/maj/newmods_plan5.json
