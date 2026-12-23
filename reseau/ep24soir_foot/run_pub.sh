#!/bin/bash
# run_pub.sh "genou 12:30" ... : attend la vérif (checked.txt), héberge puis publie à l'heure
for p in "$@"; do set -- $p
  until grep -q "^$1 OK" /tmp/w/checked.txt 2>/dev/null; do grep -q "^$1 KO" /tmp/w/checked.txt 2>/dev/null && continue 2; sleep 15; done
  U=$(/tmp/w/host.sh $1 | tail -1); echo "$1 $U" >> /tmp/w/urls.txt
  /tmp/w/pub_at.sh $2 $(source /tmp/w/ep/$1/build.env; echo ${OUT%_ep24soir}) $1 "$U"
done
