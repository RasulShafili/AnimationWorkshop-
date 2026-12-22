#!/bin/bash
# rzC2: contact sheet from RENDERED frames (4 per shot, 400 px, one row per shot): look.sh OUT.jpg shot_id...   (ffmpeg only)
# needs out/c2_shots.txt = `python3 tools_c1/sheet.py x --list c0`  (id start stop dur stage action)
cd "$(dirname "$0")/.."; out=$1; shift; t=$(mktemp -d); n=0; r=0
for id in "$@"; do
  while read s e; do r=$((r+1))
    for q in 5 35 65 96; do f=$(printf %05d $((s + (e-s-1)*q/100))); ln -s "$PWD/out/frames/$f.jpg" "$t/$(printf %04d $n).jpg"; n=$((n+1)); done
  done < <(awk -v id=$id 'index($1,id"_")==1 || $1==id || $NF==id {print $2,$3}' out/c2_shots.txt)
done
ffmpeg -v error -y -i "$t/%04d.jpg" -vf "scale=400:-1,tile=4x$r:padding=3" -frames:v 1 -q:v 3 "$out"; rm -r "$t"
