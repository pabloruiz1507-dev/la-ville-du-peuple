#!/bin/bash
d=$1; source /tmp/w/ep/$d/build.env
H=/tmp/host; B=claude/project-thread-yk38wi; mkdir -p $H/reseau/ep25_foot/$d
cp /tmp/w/ep/$d/${OUT}_dyn.mp4 $H/reseau/ep25_foot/
cp /tmp/w/ep/$d/{script.txt,plan.txt,legende.txt,build.env,cfg.json} $H/reseau/ep25_foot/$d/
cp /tmp/w/gen.py /tmp/w/*.sh $H/reseau/ep25_foot/
cd $H && git add reseau/ep25_foot >/dev/null && git commit -q -m "Ligue du Peuple Jour 25 midi (jour de match J6) : $d

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017sBG4Ds14YwWaTv7bx8aBn" >/dev/null
for i in 1 2 3 4; do git push -q -u origin $B 2>/dev/null && break; sleep $((i*3)); done
S=$(git rev-parse HEAD); U=https://raw.githubusercontent.com/pabloruiz1507-dev/la-ville-du-peuple/$S/reseau/ep25_foot/${OUT}_dyn.mp4
for i in 1 2 3 4 5 6; do c=$(curl -s -o /dev/null -w '%{http_code}' -I $U); [ "$c" = 200 ] && break; sleep 5; done
echo $U
