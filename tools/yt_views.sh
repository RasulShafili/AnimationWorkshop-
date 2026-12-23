#!/bin/bash
# public view counts of the channel -> research/yt/views.csv (no login): tools/yt_views.sh
F="$(dirname "$0")/../research/yt/views.csv"
timeout 100 yt-dlp --flat-playlist -J "https://www.youtube.com/channel/UC_xu2znsq6bMu4XTtijAuuw/videos" 2>/dev/null | python3 -c '
import json,sys,time
t=time.strftime("%F %H:%M")
with open(sys.argv[1],"a") as f:
  for e in json.load(sys.stdin)["entries"][:14]:
    f.write("%s,%s,%s,\"%s\"\n"%(t,e["id"],e.get("view_count"),e["title"])); print(e.get("view_count"),e["title"],sep=" | ")' "$F"
