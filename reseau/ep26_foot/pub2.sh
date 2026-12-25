#!/bin/bash
# pub2.sh DIR HANDLE HH:MM
until [ "$(TZ=Europe/Paris date +%H:%M)" \> "$3" ] || [ "$(TZ=Europe/Paris date +%H:%M)" = "$3" ]; do sleep 15; done
E=ep; [ -f /tmp/w/ok2_$1 ] && E=ep2
U=$(/tmp/w/host.sh $1 $E | tail -1); echo "$1 $E $U" >> /tmp/w/urls.txt
cd /tmp/w; for i in 1 2; do python3 instagram_publier.py reel $2 "$U" "$(cat /tmp/w/ep/$1/legende.txt)" >> /tmp/w/pub_$1.log 2>&1 && break; sleep 30; done
echo "$1 $E $(TZ=Europe/Paris date +%T) $(tail -1 /tmp/w/pub_$1.log)" >> /tmp/w/pubs.done
