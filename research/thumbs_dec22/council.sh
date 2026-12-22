#!/bin/bash
cd /home/rasul/Desktop/Animations; D=research/thumbs_dec22
for r in 1 2; do
  rm -f research/.done_th${r}?
  tools/relay.sh $D/r${r}_A.txt th${r}A hesab2 & tools/relay.sh $D/r${r}_B.txt th${r}B hesab3 &
  tools/cxrelay.sh $D/r${r}_C.txt th${r}C & sleep 8; tools/cxrelay.sh $D/r${r}_D.txt th${r}D &
  wait
  for a in A B C D; do [ -s $D/R${r}_$a.md ] || { echo "round $r: $a wrote nothing"; exit 1; }; done
done
echo COUNCIL DONE; wc -w $D/R?_?.md
