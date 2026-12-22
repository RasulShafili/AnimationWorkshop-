#!/bin/bash
# short status of the lastplace jobs
cd /home/rasul/Desktop/Animations; date +%H:%M; ls research/.done_du_l[pq]? research/limit_hesab* 2>/dev/null | sed 's/.*\///' | tr '\n' ' '; echo
for n in lpD lpS lqA lqB lqC lqD review; do f=research/durable/$n.md; [ -f $f ] && echo "$n $(grep -c '\[x\]' $f)/$(grep -c '\[.\]' $f) $(stat -c %y $f | cut -c12-16) | $(tail -qn1 research/relay_du_$n.log research/cxrelay_du_$n.log 2>/dev/null | tr '\n' ' ')"; done
for f in research/limit_hesab* research/cxlimit_*; do [ -f $f ] && echo "$(basename $f) $(date -d @$(cat $f) '+%d %H:%M')"; done; free -h | sed -n 2p
