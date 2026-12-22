#!/bin/bash
# exits when a helper finishes or a limit line is new
cd /home/rasul/Desktop/Animations; D=research/durable
while :; do
 for n in cast fx sets pipe scripts sound review proof critic moves2 lastsets lpplaces lpkit lpA lpB lpC lpD lqA lqB lqC lqD lpS; do [ -f research/.done_du_$n ] && [ ! -f $D/.seen_$n ] && { touch $D/.seen_$n; echo "DONE $n"; exit 0; }; done
 grep -hE 'limited until|LOGIN LOST|gave up' research/relay_du_*.log > $D/.lim 2>/dev/null
 if [ -s $D/.lim ] && ! cmp -s $D/.lim $D/.lim_seen; then cp $D/.lim $D/.lim_seen; cat $D/.lim; exit 0; fi
 sleep 30
done
