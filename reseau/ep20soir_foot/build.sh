#!/bin/bash
# build.sh DIR HANDLE
d=$1; cd /tmp/w/ep/$d; source build.env
cd /tmp/w && SHAKE="$SHAKE" BANDEAU="$BANDEAU" python3 build2.py ep/$d/ $OUT.mp4 > /tmp/w/build_$d.log 2>&1 || exit 1
python3 dynamiser.py ep/$d/$OUT.mp4 ep/$d/${OUT}_dyn.mp4 --hook "$HOOK" --cta "$CTA" --cta2 "$CTA2" --teaser "$TEASER" >> /tmp/w/build_$d.log 2>&1
