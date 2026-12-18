#!/bin/bash
for d in genou pasdebol sieste real; do
  until grep -q "^$d OK" /tmp/w/voices.done 2>/dev/null; do grep -q "^$d FAIL 2" /tmp/w/voices.done 2>/dev/null && continue 2; sleep 20; done
  nice -n 5 /tmp/w/build.sh $d && echo "$d BUILT $(date +%T)" >> /tmp/w/builds.done || echo "$d BUILDFAIL" >> /tmp/w/builds.done
done
