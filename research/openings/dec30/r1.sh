export PATH="$PWD/research/night_dec30/bin:$PATH"
for f in "$@"; do longform25/pipeline/fk longform25/$f finish --workers 5 > research/openings/dec30/fin_$f.log 2>&1; echo "$f exit $? $(date +%H:%M)" >> research/openings/dec30/fin.done; done
