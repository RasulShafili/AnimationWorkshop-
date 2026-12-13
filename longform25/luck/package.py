"""Stage the approved film and Short for handoff."""
import shutil

from short import NAME as SHORT
from timeline import OUT

TITLE = "What If Your Luck Doubled Every Day?"
VIDEO = "What If Your Luck Doubled Every Day.mp4"
DESTINATION = OUT / "package"
DESCRIPTION = """Ben's luck doubles every day, taking him from two heads in a row to a jackpot and a brand-new car. Then his little sister gets stranded at the top of a breaking Ferris wheel, and Ben has to find out if he can give his luck away.

Would you double your luck every day if someone else had to pay for it? Tell us in the comments.

#WhatIf #AnimatedStory #Luck

Is any of this real?
- Four-leaf clover frequency is about 1 in 5,000, according to a 2017 clover survey.
- Ten heads in ten flips of a fair coin has odds of 1 in 1,024.
- The Powerball jackpot has odds of about 1 in 292.2 million per ticket.
- In the United States, the yearly odds of being struck by lightning are roughly 1 in a million, according to the CDC."""
TAGS = ("what if, what if your luck doubled every day, except ben, luck, lucky clover, "
        "four leaf clover, coin flip, probability, animated story, cartoon story, ferris wheel, whatif.lab_daily")
SHORT_TEXT = "In this town, everybody is unlucky. Except Ben.\n\n#shorts #whatif #animation #luck"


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
