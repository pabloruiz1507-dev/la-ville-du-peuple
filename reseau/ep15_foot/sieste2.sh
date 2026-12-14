#!/bin/bash
until grep -qE "^real (OK|FAIL 2)" /tmp/w/voices.done; do sleep 15; done
for t in 1 2; do HF_HUB_OFFLINE=1 /tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py /tmp/w/ep/sieste qwen sieste > /tmp/w/voix_sieste.log 2>&1 </dev/null && [ -s /tmp/w/ep/sieste/voix.mp3 ] && { echo "sieste2 OK $(date +%T)" >> /tmp/w/voices.done; break; }; echo "sieste2 FAIL $t" >> /tmp/w/voices.done; done
until grep -qE "^real (BUILT|BUILDFAIL)" /tmp/w/builds.done; do sleep 10; done
/tmp/w/build.sh sieste && echo "sieste BUILT $(date +%T)" >> /tmp/w/builds.done
