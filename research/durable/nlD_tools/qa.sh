#!/bin/bash
# qa.sh "group one" "group two"  : at most two parts at once, together within the 1.5 GB budget of this helper
S=/home/rasul/Desktop/Animations/longform25/nolook; cd /tmp/nld/nolook
for b in cast sets shots audio_cfg motionqa_cfg; do cmp -s $S/$b.py $b.py || { rm -f $b.py; cp $S/$b.py $b.py; }; done
export OPENBLAS_NUM_THREADS=1 PYTHONPATH=/home/rasul/Desktop/Animations/longform25/pipeline:. PYTHONDONTWRITEBYTECODE=1 FK_WORKERS=1
N=$#; [ $N -gt 2 ] && exit 9; i=0; pids=()
for g in "$@"; do [ -z "$g" ] && continue; i=$((i+1))
 ( ulimit -v $((1500000/N)); SECONDS=0; timeout ${T:-80} python3 -W ignore -m filmkit /tmp/nld/nolook qa --stride 1 --out /tmp/nld/q$i --shots $g > /tmp/nld/q$i.log 2>&1; r=$?; echo "exit $r ${SECONDS}s" >> /tmp/nld/q$i.log ) & pids+=($!); done
wait "${pids[@]}"
for k in $(seq $i); do echo "== part $k"; grep -v '^$' /tmp/nld/q$k.log | tail -22 | cut -c1-200; done
