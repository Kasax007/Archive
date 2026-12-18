#!/bin/sh
# nm4 (chair + JEI settings) and the loading-screen scene, one after the other, under the build lock
cd /tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest
export SP=/tmp/claude-0/s/227496826151/scratchpad DC_OUT=/tmp/claude-0/s/227496826151/scratchpad/maj/runs DC_TIMEOUT=1500
DC_SCREEN=1920x1080x24 sh ./dcrun.sh nm4 -Pscene=newmods -Pplan=/tmp/claude-0/s/227496826151/scratchpad/maj/newmods_plan4.json
rm -rf "/tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest/build/run/client/saves/New World"
DC_SCREEN=1920x1080x24 sh ./dcrun.sh ls1 -Pscene=loadscreens
