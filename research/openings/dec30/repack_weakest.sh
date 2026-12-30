export PATH="$PWD/research/night_dec30/bin:$PATH"; O=research/openings/dec30
python3 longform25/pipeline/recut.py longform25/weakest > $O/cut_weakest.log 2>&1 && python3 $O/pack.py weakest > $O/pack_weakest.log 2>&1; echo "weakest recut2+pack $? $(date +%H:%M)" >> $O/fin.done
