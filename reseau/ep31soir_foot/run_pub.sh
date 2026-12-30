#!/bin/bash
# run_pub.sh DIR HANDLE HH:MM  (après vérif)
U=$(/tmp/w/host.sh $1 | tail -1); echo "$1 $U" >> /tmp/w/urls.txt
/tmp/w/pub_at.sh $3 $2 $1 "$U"
