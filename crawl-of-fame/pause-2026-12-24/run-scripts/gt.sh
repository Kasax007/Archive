#!/bin/sh
# gt.sh <pattern>...: game tests whose class starts so, one run each; logs /tmp/j/gt_<pattern>.log
for p in "$@"; do echo "### $p"; CRAWL_GT_LOG=/tmp/j/gt_$p.log tools/dev/gametest.sh "-PtestFilter=*:${p}_game_tests_*"; done
exit 0
