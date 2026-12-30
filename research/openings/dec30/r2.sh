export PATH="$PWD/research/night_dec30/bin:$PATH"; O=research/openings/dec30
while [ "$(systemctl --user is-active ${WAIT:-rb1})" = active ]; do sleep 3; done
for f in "$@"; do
  longform25/pipeline/fk longform25/$f finish --workers 5 > $O/fin_$f.log 2>&1; r=$?
  if grep -q "STOP at qa\|STOP at render" $O/fin_$f.log; then echo "$f QA-STOP $(date +%H:%M)" >> $O/fin.done; continue; fi
  python3 longform25/pipeline/recut.py longform25/$f > $O/cut_$f.log 2>&1; echo "$f finish $r recut $? $(date +%H:%M)" >> $O/fin.done
done
