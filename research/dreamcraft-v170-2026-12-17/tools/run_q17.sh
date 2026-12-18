#!/bin/sh
# the quest book of 1.7: registry dump for qcheck and screenshots of every chapter (1920x1080, GUI 3)
cd /tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest
rm -rf "/tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest/build/run/client/saves/New World"
SP=/tmp/claude-0/s/227496826151/scratchpad DC_OUT=/tmp/claude-0/s/227496826151/scratchpad/maj/runs DC_SCREEN=1920x1080x24 DC_TIMEOUT=1800 sh ./dcrun.sh q17 -Pscene=quests -Pdump=/tmp/claude-0/s/227496826151/scratchpad/maj/regdump17.json -Pchapters=all -Pwin=1920x1080 -Pgui=3
