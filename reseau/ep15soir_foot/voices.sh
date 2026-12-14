#!/bin/bash
export SSL_CERT_FILE=$HOME/.ccr/ca-bundle.crt REQUESTS_CA_BUNDLE=$HOME/.ccr/ca-bundle.crt
for p in "genou genou" "sieste sieste" "pasdebol pasdebol" "real real"; do set -- $p
  for t in 1 2; do
    /tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py /tmp/w/ep/$1/ qwen $2 > /tmp/w/voix_$1.log 2>&1 </dev/null && [ -s /tmp/w/ep/$1/voix.mp3 ] && { echo "$1 OK $(date +%T)" >> /tmp/w/voices.done; break; }
    echo "$1 FAIL $t $(date +%T)" >> /tmp/w/voices.done
  done
done
