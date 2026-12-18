#!/bin/sh
# run_qnew.sh (under the build lock): the new quests of 18.12. in the game.
#  1. qrun: every new quest fulfilled like a player (QuestRun), rewards claimed  -> $SP/maj/qnew/qrun_report.json
#  2. quests: screenshots of the changed chapters (1920x1080, GUI 3)
#  3. newmods: the inventory screen (Muffler button, accessory slots)
SP=/tmp/claude-0/s/227496826151/scratchpad
D=$SP/p1/wt/tools/dctest; RUN=$D/build/run/client; R=$SP/maj/runs; Q=$SP/maj/qnew
say() { echo "[$(date -u +%T)] $*"; }
rm -rf $RUN/config/questsicons/quests && cp -r $SP/p1/wt/pack/overrides/config/questsicons/quests $RUN/config/questsicons/quests
rm -rf $RUN/wover-packs/dreamcraft-fixes && cp -r $SP/p1/wt/pack/overrides/wover-packs/dreamcraft-fixes $RUN/wover-packs/dreamcraft-fixes
cp $SP/p1/wt/pack/overrides/config/structurify.json $RUN/config/structurify.json
cp $SP/p1/wt/pack/overrides/config/extremesoundmuffler.json5 $RUN/config/extremesoundmuffler.json5
(cd $SP/p1/wt/tools && python3 qrun_plan.py $Q/qrun_plan.json)
ONLY=${QONLY:-energized,industry:ep_pointer,qol:muffler,qol:barter,qol:melodies,qol:accessories,kitchen:squat,builder:chisel_reborn,creatures:axolotls,atlas:formations}
rm -rf "$RUN/saves/New World"
(cd $D && SP=$SP DC_OUT=$R DC_SCREEN=1920x1080x24 DC_TIMEOUT=2400 sh ./dcrun.sh qnew4 -Pscene=qrun -Pplan=$Q/qrun_plan.json -Pout=$Q -Pqonly=$ONLY)
say "qrun done: $(grep -c '\[qrun\]' $R/qnew4.latest.log) qrun lines"
rm -rf "$RUN/saves/New World"
(cd $D && SP=$SP DC_OUT=$R DC_SCREEN=1920x1080x24 DC_TIMEOUT=1800 sh ./dcrun.sh qnew5 -Pscene=quests -Pdump=$Q/regdump17b.json -Pchapters=energized,industry,qol,kitchen,builder,creatures,atlas -Pwin=1920x1080 -Pgui=3)
say "chapter shots: $(ls $R/qnew5 | wc -l)"
rm -rf "$RUN/saves/New World"
(cd $D && SP=$SP DC_OUT=$R DC_SCREEN=1920x1080x24 DC_TIMEOUT=900 sh ./dcrun.sh qnew6 -Pscene=newmods -Pplan=$Q/inv_plan.json)
say "inventory shot: $(ls $R/qnew6 | wc -l)"
