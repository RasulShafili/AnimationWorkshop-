#!/bin/bash
# New film on filmkit + lib_anime (2026-12-22):   pipeline/newfilm.sh <name>
#   copies pipeline/filmkit/skeleton to longform25/<name>/ (film.toml, lines, cast, sets, shots, shots_c01, audio_cfg,
#   motionqa_cfg, NOTES). No engine copies, no imports from other films. It renders at once:
#   longform25/pipeline/fk longform25/<name> timeline fake → render --fake-ok → qa. Next steps: NOTES.md of the new film.
# Legacy (old 2.5D films only):  pipeline/newfilm.sh <from_project> <new_project>  copies that film's engine.
set -e; cd "$(dirname "$0")/.."
if [ $# -eq 2 ]; then
  F=$1; N=$2; mkdir -p $N/out
  echo "legacy engine copy (prefer the filmkit skeleton: pipeline/newfilm.sh <name>)"
  for f in rlib core show shlib tpl props cast sets timeline audio assemble strips strips2 crop package thumb teaser fsets rsets zsets ssets fcast rcast rshlib slib beasts; do
    [ -f $F/$f.py ] && { [ -f $N/$f.py ] && echo "keep $N/$f.py" || cp $F/$f.py $N/; }; done
  sed -i "s#/longform25/$F#/longform25/$N#g" $N/*.py; echo "engine copied $F → $N"; exit 0
fi
[ $# -eq 1 ] || { echo "usage: pipeline/newfilm.sh <name>"; exit 1; }
N=$1
LC_ALL=C; [[ "$N" =~ ^[a-z][a-z0-9_]*$ ]] || { echo "name: lowercase letters, digits, _"; exit 1; }
[ -e "$N" ] && { echo "longform25/$N exists — not touching it"; exit 1; }
mkdir -p "$N/out" "$N/vo16"
for f in pipeline/filmkit/skeleton/*; do [ -f "$f" ] && sed "s/@NAME@/$N/g" "$f" > "$N/$(basename "$f")"; done
echo "film skeleton: longform25/$N  (next: pipeline/fk longform25/$N timeline fake)"
