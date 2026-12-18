#!/bin/sh
# Euphoria Patches: the patched Complementary shader is switched on for one run (screenshot by day and at dusk), then off again.
RUN=/tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest/build/run/client
cp $RUN/config/iris.properties /tmp/claude-0/s/227496826151/scratchpad/maj/iris.properties.bak
python3 - <<'PY'
p='/tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest/build/run/client/config/iris.properties'
s=open(p).read().splitlines()
s=[l for l in s if not l.startswith(('shaderPack=','enableShaders='))]+['enableShaders=true','shaderPack=ComplementaryReimagined_r5.10.1 + EuphoriaPatches_1.11.7']
open(p,'w').write('\n'.join(s)+'\n')
PY
rm -rf "$RUN/saves/New World"
cd /tmp/claude-0/s/227496826151/scratchpad/p1/wt/tools/dctest && SP=/tmp/claude-0/s/227496826151/scratchpad DC_OUT=/tmp/claude-0/s/227496826151/scratchpad/maj/runs DC_SCREEN=1920x1080x24 DC_TIMEOUT=1500 sh ./dcrun.sh sh1 -Pscene=newmods -Pplan=/tmp/claude-0/s/227496826151/scratchpad/maj/shader_plan.json
cp /tmp/claude-0/s/227496826151/scratchpad/maj/iris.properties.bak $RUN/config/iris.properties
