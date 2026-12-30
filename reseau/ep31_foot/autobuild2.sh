#!/bin/bash
for d in genou sieste pasdebol real; do
  until grep -q "^$d OK" /tmp/w/voices.done 2>/dev/null; do grep -q "^$d FAIL 3" /tmp/w/voices.done 2>/dev/null && continue 2; sleep 20; done
  nice -n 5 /tmp/w/build.sh $d && echo "$d BUILT2 $(date +%T)" >> /tmp/w/builds.done || echo "$d BUILDFAIL" >> /tmp/w/builds.done
done
