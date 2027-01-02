#!/bin/bash
export SSL_CERT_FILE=$HOME/.ccr/ca-bundle.crt REQUESTS_CA_BUNDLE=$HOME/.ccr/ca-bundle.crt
until grep -q "whisper ok" /tmp/w/dl.log 2>/dev/null; do sleep 10; done
export QWEN_LOCAL=$(grep snapshots /tmp/w/dl.log | tail -1)
echo "start $(date +%T) $QWEN_LOCAL" >> /tmp/w/voices.done
for p in "genou genou" "sieste sieste" "pasdebol pasdebol" "real real"; do set -- $p
  for t in 1 2 3; do
    /tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py /tmp/w/ep/$1/ qwen $2 > /tmp/w/voix_$1.log 2>&1 </dev/null && [ -s /tmp/w/ep/$1/voix.mp3 ] && { echo "$1 OK $(date +%T)" >> /tmp/w/voices.done; break; }
    echo "$1 FAIL $t $(date +%T)" >> /tmp/w/voices.done
  done
done
