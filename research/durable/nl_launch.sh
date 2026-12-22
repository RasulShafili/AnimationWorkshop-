#!/bin/bash
# start one nolook helper: nl_launch.sh <job> <claude account|cx>
cd /home/rasul/Desktop/Animations; rm -f research/.done_$1
[ "$2" = cx ] && C="tools/cxrelay.sh research/durable/job_$1.txt $1" || C="tools/relay.sh research/durable/job_$1.txt $1 $2"
systemd-run --user --scope -q --slice=film.slice --unit=$1 -p MemoryMax=2G systemd-inhibit --what=sleep --why="film $1" $C > /dev/null 2>&1 < /dev/null &
