"""Stage the approved film and Short for handoff."""
import shutil

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from timeline import OUT
from short_l import NAME as SHORT

TITLE = "What If You Understood Every Language… Even Animals?"
VIDEO = "What If You Understood Every Language.mp4"
DESTINATION = OUT / "package"
DESCRIPTION = """Ben was born understanding every language on Earth, even dogs, prairie dogs and whales. At first it's amazing: a perfect French test, a dog who only ever says "Mailman", a lost boy found at gate twelve. Then Ben starts translating secrets on a livestream, and it costs him his best friend, his little sister's big night, and almost a whale's life.

Would you want to understand every language? Tell us in the comments.

#WhatIf #AnimatedStory #Languages

Is any of this real?
- Babies can tell apart the speech sounds of every language until roughly 10 months, then tune in to their own (Patricia Kuhl, University of Washington).
- Prairie dog alarm calls describe a predator's size, shape and even colour (Con Slobodchikoff, Northern Arizona University).
- There are about 7,000 living languages, and around 40 % of them are endangered (Ethnologue).
- Humpback whale songs can travel many kilometres underwater (NOAA)."""
TAGS = ("what if, what if you understood every language, every language, talk to animals, except ben, "
        "whale rescue, prairie dogs, languages, animated story, cartoon story, whatifville")
SHORT_TEXT = "In this town, everybody speaks just one language. Except Ben.\n\n#shorts #whatif #animation #languages"


def main():
    DESTINATION.mkdir(exist_ok=True)
    for source, name in (("final.mp4", VIDEO), (SHORT, SHORT), ("overview_real.jpg", "final_sheet.jpg")):
        target = DESTINATION / name
        temp = target.with_suffix(target.suffix+".partial")
        shutil.copyfile(OUT / source, temp)
        temp.replace(target)
    for name, value in (("title.txt", TITLE), ("description.txt", DESCRIPTION),
                        ("tags.txt", TAGS), ("short_text.txt", SHORT_TEXT)):
        (DESTINATION / name).write_text(value+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
