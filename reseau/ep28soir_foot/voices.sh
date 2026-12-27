#!/bin/bash
export SSL_CERT_FILE=$HOME/.ccr/ca-bundle.crt REQUESTS_CA_BUNDLE=$HOME/.ccr/ca-bundle.crt
export QWEN_LOCAL=/root/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-1.7B-Base/snapshots/fd4b254389122332181a7c3db7f27e918eec64e3
until /tmp/qwv/bin/python -c "import qwen_tts,faster_whisper" 2>/dev/null; do sleep 15; done
echo "start $(date +%T)" >> /tmp/w/voices.done
for p in "genou genou" "sieste sieste" "pasdebol pasdebol" "real real"; do set -- $p
  for t in 1 2 3; do
    /tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py /tmp/w/ep/$1/ qwen $2 > /tmp/w/voix_$1.log 2>&1 </dev/null && [ -s /tmp/w/ep/$1/voix.mp3 ] && { echo "$1 OK $(date +%T)" >> /tmp/w/voices.done; break; }
    echo "$1 FAIL $t $(date +%T)" >> /tmp/w/voices.done
  done
done
