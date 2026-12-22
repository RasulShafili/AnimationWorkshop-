#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
scope=/sys/fs/cgroup$(cut -d: -f3 /proc/self/cgroup)
cat "$scope"/memory.{high,max}
test "$(cat "$scope"/memory.max)" = 3758096384
test "$(cat "$scope"/memory.high)" = 2684354560
/usr/bin/time -f 'wall %e s maxRSS %M KiB' ../pipeline/fk . "$@"
cat "$scope"/memory.peak
