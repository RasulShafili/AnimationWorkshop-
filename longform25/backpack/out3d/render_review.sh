#!/usr/bin/env bash
set -eu
out=$(cd "$(dirname "$0")" && pwd)
blender_bin=${BLENDER_BIN:-blender}
export LP_NUM_THREADS=${LP_NUM_THREADS:-6}
mkdir -p "$out/review_logs"
exec 9>/tmp/sets3d-proof-blender.lock
flock 9
for name in "$@"; do
    printf 'START %s %s\n' "$name" "$(date +%T)"
    "$blender_bin" -b -t "$LP_NUM_THREADS" --python-exit-code 1 \
        -P "$out/render_local.py" -- "$name" > "$out/review_logs/$name.log" 2>&1
    tail -3 "$out/review_logs/$name.log"
done
