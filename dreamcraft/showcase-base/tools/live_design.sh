#!/bin/sh
# live_design.sh : after the scan of the real server: merge, design on the real ground, build pack (with the scan functions in it), nobody inside a block.  PRIVATE outputs.
SP=/tmp/claude-0/s/227496826151/scratchpad; cd $SP/base || exit 1; export OPENBLAS_NUM_THREADS=2; R=chk/live
python3 merge.py $R/r.30.30.mca $R/r.30.32.mca $R/r.32.30.mca $R/command_storage.dat > out/merge_live.txt 2>&1 || { tail -3 out/merge_live.txt; exit 1; }
head -4 out/merge_live.txt | cut -c1-600
(cd design; BASE_TERRAIN=live BASE_OUT=live bash ../lim.sh 4500 python3 main.py > ../out/main_live.log 2>&1) || { tail -3 out/main_live.log; exit 1; }
grep "built by players\|conflict\|climate\|saved" out/main_live.log | cut -c1-900
rm -rf $SP/base/out/pack_live
BASE_TERRAIN=live BASE_OUT=live bash lim.sh 4500 python3 mkbase.py out/pack_live > out/mkbase_live.log 2>&1 || { tail -3 out/mkbase_live.log; exit 1; }
tail -2 out/mkbase_live.log | cut -c1-300
cp -r out/scan_new/data/base/function/. out/pack_live/data/base/function/
bash lim.sh 1900 python3 logouts.py live.npz 2>&1 | tail -4 | cut -c1-300
