#!/bin/bash
d=$1; source /tmp/w/ep/$d/build.env
H=/tmp/host; mkdir -p $H/reseau/ep14soir_foot/$d
cp /tmp/w/ep/$d/${OUT}_dyn.mp4 $H/reseau/ep14soir_foot/
cp /tmp/w/ep/$d/{script.txt,plan.txt,legende.txt,build.env,cfg.json} $H/reseau/ep14soir_foot/$d/
cp /tmp/w/gen.py /tmp/w/*.sh $H/reseau/ep14soir_foot/
cd $H && git add reseau/ep14soir_foot >/dev/null && git commit -q -m "Ligue du Peuple Jour 14 soir (veille S2 J1) : $d

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017sBG4E7o4P32kg11UNAijE" >/dev/null
for i in 1 2 3 4; do git push -q -u origin claude/project-thread-2cb3qk 2>/dev/null && break; sleep $((i*3)); done
S=$(git rev-parse HEAD); U=https://raw.githubusercontent.com/pabloruiz1507-dev/la-ville-du-peuple/$S/reseau/ep14soir_foot/${OUT}_dyn.mp4
for i in 1 2 3 4 5 6; do c=$(curl -s -o /dev/null -w '%{http_code}' -I $U); [ "$c" = 200 ] && break; sleep 5; done
echo $U
