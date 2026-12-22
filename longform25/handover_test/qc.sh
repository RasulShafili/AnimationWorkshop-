#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/out"
ffprobe -v error -show_streams -show_format -of json final.mp4 > probe.json
python3 - <<'PY'
import json
d=json.load(open('probe.json'))
v,a=d['streams']
assert (v['width'],v['height'],int(v['nb_frames']),v['avg_frame_rate'])==(1920,1080,900,'30/1')
assert a['codec_type']=='audio' and abs(float(a['duration'])-30)<.04
assert abs(float(d['format']['duration'])-30)<.04
PY
ffmpeg -v error -xerror -i final.mp4 -f null -
ffmpeg -hide_banner -nostats -i final.mp4 -vf blackdetect=d=0.1:pix_th=0.1,freezedetect=d=0.5 -af ebur128=peak=true -f null - 2>qc.log
grep -E 'black_start|freeze_start|Summary:' qc.log || true
tail -12 qc.log
ffmpeg -v error -y -i final.mp4 -vf "select='eq(n,20)+eq(n,65)+eq(n,146)+eq(n,276)+eq(n,351)+eq(n,374)+eq(n,406)+eq(n,449)+eq(n,530)+eq(n,592)+eq(n,666)+eq(n,730)+eq(n,813)+eq(n,875)',scale=640:-2,tile=2x7" -frames:v 1 -q:v 2 final_sheet.jpg
