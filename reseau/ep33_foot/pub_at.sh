#!/bin/bash
# pub_at.sh HH:MM HANDLE DIR URL
until [ "$(TZ=Europe/Paris date +%H:%M)" \> "$1" ] || [ "$(TZ=Europe/Paris date +%H:%M)" = "$1" ]; do sleep 15; done
cd /tmp/w; for i in 1 2; do python3 instagram_publier.py reel $2 "$4" "$(cat /tmp/w/ep/$3/legende.txt)" >> /tmp/w/pub_$3.log 2>&1 && break; sleep 30; done
echo "$3 $(TZ=Europe/Paris date +%T) $(tail -1 /tmp/w/pub_$3.log)" >> /tmp/w/pubs.done
