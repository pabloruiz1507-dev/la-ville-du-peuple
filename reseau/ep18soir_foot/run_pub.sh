#!/bin/bash
# run_pub.sh "genou 20:16" ... : héberge puis publie à l'heure
for p in "$@"; do set -- $p
  until grep -q "^$1 BUILT" /tmp/w/builds.done 2>/dev/null; do sleep 15; done
  U=$(/tmp/w/host.sh $1 | tail -1); echo "$1 $U" >> /tmp/w/urls.txt
  /tmp/w/pub_at.sh $2 $(source /tmp/w/ep/$1/build.env; echo ${OUT%_ep18soir}) $1 "$U"
done
