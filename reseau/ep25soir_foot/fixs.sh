#!/bin/bash
export SSL_CERT_FILE=$HOME/.ccr/ca-bundle.crt REQUESTS_CA_BUNDLE=$HOME/.ccr/ca-bundle.crt
until grep -q "^real OK\|^real FAIL 3" /tmp/w/voices.done; do sleep 10; done
cp /tmp/w/ep/sieste/voix.mp3 /tmp/w/fixs/orig_voix.mp3; cp /tmp/w/ep/sieste/voix_raw.json /tmp/w/fixs/orig_raw.json; cp /tmp/w/ep/sieste/script.txt /tmp/w/fixs/orig_script.txt
/tmp/qwv/bin/python /tmp/voix_clone/voix_clone.py /tmp/w/fixs/ qwen sieste > /tmp/w/fixs.log 2>&1 </dev/null || { echo "fixs FAIL" >> /tmp/w/builds.done; exit 1; }
python3 /tmp/w/splice2.py /tmp/w/ep/sieste /tmp/w/fixs 11,13 >> /tmp/w/fixs.log 2>&1 || { echo "fixs SPLICEFAIL" >> /tmp/w/builds.done; exit 1; }
until grep -q "^real BUILT\|^real BUILDFAIL" /tmp/w/builds.done; do sleep 10; done
/tmp/w/build.sh sieste && echo "sieste REBUILT $(date +%T)" >> /tmp/w/builds.done
