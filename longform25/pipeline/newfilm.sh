#!/bin/bash
# New longform25 film from the last finished one:  pipeline/newfilm.sh <from_project> <new_project>
# Copies the engine (rlib/core/show/shlib/props/cast/sets/timeline/audio/assemble/strips/crop/package/thumb/teaser),
# never the story files (lines.py, sh_*.py), voices or renders. Then: write lines.py (+VOICES), start
# `python3 pipeline/voices.py <new> all` in the background, `python3 timeline.py fake`, build shots, `python3 pipeline/qa.py <new>`.
set -e; cd "$(dirname "$0")/.."; F=$1; N=$2; mkdir -p $N/out
for f in rlib core show shlib tpl props cast sets timeline audio assemble strips strips2 crop package thumb teaser fsets rsets zsets ssets fcast rcast rshlib slib beasts; do
  [ -f $F/$f.py ] && { [ -f $N/$f.py ] && echo "keep $N/$f.py" || cp $F/$f.py $N/; }; done
sed -i "s#/longform25/$F#/longform25/$N#g" $N/*.py; echo "engine copied $F → $N"
