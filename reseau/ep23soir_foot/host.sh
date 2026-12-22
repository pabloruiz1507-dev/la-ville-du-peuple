#!/bin/bash
d=$1; E=${2:-ep}; source /tmp/w/$E/$d/build.env
H=/tmp/host; P=reseau/ep23soir_foot; mkdir -p $H/$P/$d
cp /tmp/w/$E/$d/${OUT}_dyn.mp4 $H/$P/
cp /tmp/w/$E/$d/{script.txt,plan.txt,legende.txt,build.env,cfg.json} $H/$P/$d/
cp /tmp/w/gen.py /tmp/w/*.sh $H/$P/
cd $H && git add $P >/dev/null && git commit -q -m "Ligue du Peuple Jour 23 soir (match S2 J5) : $d

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_017sBG4CQ2K9pk6bFa4AJ5G7" >/dev/null
for i in 1 2 3 4; do git push -q -u origin claude/project-thread-y84mpx 2>/dev/null && break; sleep $((i*3)); done
S=$(git rev-parse HEAD); U=https://raw.githubusercontent.com/pabloruiz1507-dev/la-ville-du-peuple/$S/$P/${OUT}_dyn.mp4
for i in 1 2 3 4 5 6; do c=$(curl -s -o /dev/null -w '%{http_code}' -I $U); [ "$c" = 200 ] && break; sleep 5; done
echo $U
