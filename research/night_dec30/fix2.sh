export PATH="$PWD/research/night_dec30/bin:$PATH"
while systemctl --user is-active -q nfix1; do sleep 5; done
for f in lend weakest tensec; do longform25/pipeline/fk longform25/$f finish --workers 5 > research/night_dec30/fix_$f.log 2>&1; echo "$f exit $?" >> research/night_dec30/fix2.done; done
