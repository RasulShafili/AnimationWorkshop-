export PATH="$PWD/research/night_dec30/bin:$PATH"
for f in wrongkid believe; do longform25/pipeline/fk longform25/$f finish --workers 5 > research/night_dec30/fix_$f.log 2>&1; echo "$f exit $?" >> research/night_dec30/fix1.done; done
