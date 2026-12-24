#!/bin/bash
export SSL_CERT_FILE=$HOME/.ccr/ca-bundle.crt REQUESTS_CA_BUNDLE=$HOME/.ccr/ca-bundle.crt
until /tmp/qwv/bin/python -c "import qwen_tts,faster_whisper" 2>/dev/null; do sleep 15; done
echo "start $(date +%T)" >> /tmp/w/voices.done
for d in real sieste genou pasdebol; do
  for t in 1 2; do
    /tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py /tmp/w/ep2/$d/ qwen $d > /tmp/w/voix_$d.log 2>&1 </dev/null && [ -s /tmp/w/ep2/$d/voix.mp3 ] && { echo "$d OK $(date +%T)" >> /tmp/w/voices.done; break; }
    echo "$d FAIL $t $(date +%T)" >> /tmp/w/voices.done
  done
  ( cd /tmp/w/ep2/$d && source build.env && cd /tmp/w && SHAKE="$SHAKE" BANDEAU="$BANDEAU" nice -n 5 python3 build2.py ep2/$d/ $OUT.mp4 > /tmp/w/build2_$d.log 2>&1 && nice -n 5 python3 dynamiser.py ep2/$d/$OUT.mp4 ep2/$d/${OUT}_dyn.mp4 --hook "$HOOK" --cta "$CTA" --cta2 "$CTA2" --teaser "$TEASER" >> /tmp/w/build2_$d.log 2>&1 && echo "$d BUILT $(date +%T)" >> /tmp/w/builds2.done ) &
done
