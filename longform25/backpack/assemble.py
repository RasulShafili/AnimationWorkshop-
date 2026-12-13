"""Join silent chapter encodes and mux the mastered audio once."""
from collections import Counter
from difflib import SequenceMatcher
import json
import re
import subprocess

from bcore import FPS, OUT, registry
from yaudio import FFMPEG


def stamp(seconds):
    sec, milli = divmod(round(seconds * 1000), 1000)
    minute, sec = divmod(sec, 60)
    hour, minute = divmod(minute, 60)
    return f"{hour:02}:{minute:02}:{sec:02},{milli:03}"


def subtitles(film):
    def token(word):
        return re.sub(r"[^\w]", "", word.casefold())
    cues = []
    supplement = OUT / "finish_subtitle_alignment.json"
    realigned = json.loads(supplement.read_text()) if supplement.is_file() else {}
    for line in film.lines.values():
        sentences = re.split(r"(?<!\bMr\.)(?<!\bMrs\.)(?<!\bMs\.)(?<!\bDr\.)(?<=[.!?…])\s+", line["text"])
        script = [token(w) for w in line["text"].split()]
        aligned = [(a, b, token(w)) for a, b, w in realigned.get(line["id"], line["words"])
                   if a < line["t1"] and token(w)]
        if not aligned:
            print(f"No usable word timings for {line['id']}; using the real voice interval")
            cues.append((line["t0"], line["t1"], line["text"]))
            continue
        matches = SequenceMatcher(None, script, [w for a,b,w in aligned], autojunk=False)
        mapped = {i+k: j+k for i,j,n in matches.get_matching_blocks() for k in range(n)}
        mapped[-1] = -1
        mapped[len(script)] = len(aligned)
        keys = sorted(mapped)

        def position(i):
            if i in mapped:
                return mapped[i]
            lo = max(k for k in keys if k < i)
            hi = min(k for k in keys if k > i)
            return max(0, min(len(aligned)-1, round(mapped[lo]+(mapped[hi]-mapped[lo])*(i-lo)/(hi-lo))))

        index = 0
        for sentence in sentences:
            first = position(index)
            index += len(sentence.split())
            last = position(index-1)
            start = max(line["t0"], aligned[first][0], cues[-1][1] if cues else 0)
            end = min(line["t1"], aligned[last][1])
            if end == start:
                end = min(line["t1"], start + .30)
            if index < len(script):
                end = min(end, aligned[position(index)][0])
            if end <= start:
                raise ValueError(f"Overlapping or missing alignment for {line['id']}: {sentence}")
            cues.append((start, end, sentence))
    (OUT / "backpack_final.srt").write_text("\n".join(
        f"{i}\n{stamp(a)} --> {stamp(b)}\n{sentence}\n"
        for i,(a,b,sentence) in enumerate(cues, 1)
    ), encoding="utf-8")


def main():
    film = registry()
    assert film.real
    subtitles(film)
    chapters = Counter()
    for shot in film.shots:
        chapters[shot.line["ch"]] += shot.stop-shot.start
    concat = OUT / "finish_chapters.txt"
    concat.write_text("".join(f"file '{ch}.mp4'\nduration {frames/FPS:.9f}\n"
                              for ch,frames in chapters.items()))
    temp = OUT / "backpack_final.partial.mp4"
    subprocess.run(FFMPEG + [
        "-v", "error", "-y", "-f", "concat", "-safe", "1", "-i", str(concat),
        "-i", str(OUT / "audio.wav"), "-map", "0:v:0", "-map", "1:a:0",
        "-t", f"{film.shots[-1].stop/FPS:.9f}", "-c:v", "copy",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(temp),
    ], check=True)
    temp.replace(OUT / "backpack_final.mp4")


if __name__ == "__main__":
    main()
