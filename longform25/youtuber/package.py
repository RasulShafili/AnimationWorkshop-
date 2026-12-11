"""Stage the film, Short and publishing text in the film's output folder."""
import shutil

from short import NAME as SHORT
from timeline import EXPORT, FPS, OUT
from ycore import registry

TITLE = "What If You Were Reborn as a Famous YouTuber's Baby?"
VIDEO = "What If You Were Reborn as a Famous YouTuber's Baby.mp4"
CHAPTERS = (
    "The trapdoor", "Sam's last edit", "Welcome to the channel", "Last to fall asleep",
    "Hide and seek", "Family battle", "Mia's comic", "Leo's first edit",
    "A camera in every room", "Page four", "The maze", "Leo's first word",
    "A Saturday without cameras",
)
HOOK = """You fall asleep as Sam, an editor for the biggest channel on Earth. You wake up as Baby Leo, its newest star. You know every camera angle, every trick and exactly what happens when a video needs a bigger ending.

Then you find the script for the hundred-million-subscriber special. Your sister Mia is standing on a trapdoor, and Dad's hand is already on the button."""
TAGS = ("what if, reborn as a youtuber's baby, famous youtuber baby, animated story, "
        "family vlog, youtube fame, baby leo, super leo, childhood, what if animation")
SHORT_TEXT = """What If You Were Reborn as a Famous YouTuber's Baby? #Shorts

Baby Leo has never taken a step. Now he has three steps to reach a microphone before Dad presses the button.

Watch the full story on whatif.lab_daily.
#whatif #animation #shorts"""


def main():
    starts = {}
    for shot in registry().shots:
        starts.setdefault(shot.line["ch"], shot.start//FPS)
    chapters = "\n".join(
        f"{start//60}:{start%60:02} {chapter}"
        for start, chapter in zip(starts.values(), CHAPTERS, strict=True)
    )
    destination = OUT / ("package" if EXPORT == OUT else f"package_{EXPORT.name}")
    destination.mkdir(exist_ok=True)
    contents = {
        "title.txt": TITLE,
        "description.txt": f"{HOOK}\n\nChapters\n{chapters}\n\n#whatif #animation #story",
        "tags.txt": TAGS,
        "short_text.txt": SHORT_TEXT,
    }
    for filename, content in contents.items():
        (destination / filename).write_text(content+"\n", encoding="utf-8")
    for source, filename in (("final.mp4", VIDEO), (SHORT, SHORT)):
        partial = destination / (filename+".partial")
        shutil.copyfile(EXPORT / source, partial)
        partial.replace(destination / filename)


if __name__ == "__main__":
    main()
