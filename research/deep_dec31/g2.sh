# whole films (360p) of same-topic pairs; a pair is kept only when both sides load; stops at a bot check
cd ~/Desktop/Animations/research/deep_dec31/tw; n=0
python3 -c "
import json
for h,m in json.load(open('../twins.json')): print(h['id'],m['id'])" | while read a b; do
 [ $(ls *.mp4 2>/dev/null | wc -l) -ge 40 ] && break
 [ $(df --output=avail -m . | tail -1) -lt 3500 ] && { echo "STOP disk"; break; }
 for i in $a $b; do [ -s $i.mp4 ] || timeout 170 yt-dlp -q --no-warnings --no-playlist -f "bv*[height<=360][vcodec^=avc1]+ba[ext=m4a]/18/b[height<=360]" --merge-output-format mp4 -o "$i.%(ext)s" -- "$i" 2> $i.err
  grep -qiE "not a bot|429|captcha" $i.err 2>/dev/null && { echo "STOP bot check"; exit 3; }; [ -s $i.mp4 ] || { echo "fail $i"; [ $i = $a ] && break; }; sleep 2; done
 [ -s $a.mp4 ] && [ -s $b.mp4 ] && echo "pair $a $b"; done; echo DONE
