#!/usr/bin/env bash
set -eu
film=$(cd "$(dirname "$0")" && pwd)
output="$film/out3d/buildB"
mkdir -p "$output"
export LP_NUM_THREADS=3
blender_bin=${BLENDER_BIN:-/home/rasul/Applications/blender-4.5.16-linux-x64/blender}
exec 9>/tmp/sets3d-proof-blender.lock
flock 9
mapfile -t names < <(cd "$film" && python3 -B -c '
import sys
from bplates import OUT, PLATES
for name in sys.argv[1:] or PLATES:
    config = PLATES[name]
    directory = OUT/name
    frames = (directory/"plate"/f"{f:04d}.png" for f in range(1,config["frames"]+1))
    if not (directory/"marks.json").is_file() or any(not p.is_file() or not p.stat().st_size for p in frames):
        print(name)
' "$@")
for plate in "${names[@]}"; do
    attempt=1
    while true; do
        start=$SECONDS
        code=0
        "$blender_bin" -b -t 3 --python-exit-code 1 -P "$film/bplates.py" -- "$plate" > "$output/$plate.log" 2>&1 || code=$?
        elapsed=$((SECONDS-start))
        if [ "$code" -eq 0 ]; then
            printf '%s %s seconds\n' "$plate" "$elapsed" | tee -a "$output/times.txt"
            break
        fi
        printf '%s %s seconds (exit %s, attempt %s)\n' "$plate" "$elapsed" "$code" "$attempt" | tee -a "$output/times.txt"
        if [ "$code" -ne 143 ] || [ "$attempt" -ge 3 ]; then
            tail -n 12 "$output/$plate.log"
            exit "$code"
        fi
        attempt=$((attempt+1))
    done
done
