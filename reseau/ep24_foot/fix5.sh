#!/bin/bash
until grep -q "^real OK" /tmp/w/voices.done; do grep -q "^real FAIL 2" /tmp/w/voices.done && break; sleep 10; done
/tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py /tmp/w/fix5 qwen pasdebol > /tmp/w/fix5.log 2>&1 </dev/null || exit 1
python3 /tmp/w/splice.py >> /tmp/w/fix5.log 2>&1 || exit 1
until grep -q "^real BUILT\|^real BUILDFAIL" /tmp/w/builds.done; do sleep 10; done
/tmp/w/build.sh pasdebol && echo "pasdebol REBUILT $(date +%T)" >> /tmp/w/builds.done
