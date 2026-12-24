#!/bin/bash
until grep -q "^real OK" /tmp/w/voices.done; do grep -q "^real FAIL 2" /tmp/w/voices.done && break; sleep 10; done
/tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py /tmp/w/fix6 qwen pasdebol > /tmp/w/fix6.log 2>&1 </dev/null || exit 1
echo "fix6 VOICE $(date +%T)" >> /tmp/w/builds.done
