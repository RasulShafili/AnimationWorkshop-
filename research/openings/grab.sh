#!/bin/bash
# first 130 s of each film, one after another (small file, cut locally); stops for good at the first bot check / 429
cd "$(dirname "$0")"; T=$(mktemp -d)
tail -n +2 pairs.csv | while IFS=, read -r c k i; do
  [ -s rivals/$i.mp4 ] && continue
  yt-dlp -q --no-warnings --no-playlist -f "bv*[height<=360][vcodec^=avc1]+ba[ext=m4a]/18/b[height<=360]" --merge-output-format mp4 --write-info-json -o "$T/%(id)s.%(ext)s" -- "$i" 2> rivals/$i.err
  if grep -qiE "not a bot|429|captcha" rivals/$i.err; then echo "STOP bot check at $i"; exit 3; fi
  f="$T/$i.mp4"
  if [ -s "$f" ]; then ffmpeg -v error -y -nostdin -i "$f" -t 130 -c:v libx264 -preset veryfast -crf 24 -c:a aac "rivals/$i.mp4"; mv "$T/$i.info.json" rivals/; rm -f "$f"; echo "ok $c $k $i $(date +%T)"
  else echo "fail $i $(tail -1 rivals/$i.err | cut -c1-150)"; fi
  sleep 3
done
echo done
