"""Stage the YouTube deliverables using the chapter boundaries in the real timeline."""
import errno
import os
from pathlib import Path
import shutil

from mcore import registry
from short import NAME as SHORT
from timeline import OUT

TITLE = "What If Your Money Doubled Every Day?"
VIDEO = "What If Your Money Doubled Every Day.mp4"
DESTINATION = Path.home() / "Desktop/YouTube_uzun_videolar/money"
CHAPTERS = (
    "A mountain of pennies", "Rosie's lucky penny", "It doubles", "Fifty pennies",
    "A bike of your own", "Rent paid in full", "The floor gives way", "Penny Boy",
    "Money falls from the sky", "The empty lemonade stand", "Kai's bike",
    "The bakery changes hands", "What money can't buy", "The penny avalanche",
    "Forty feet of pennies", "Ten seconds to decide", "Two pennies",
)
HOOK = """You start with one penny. Every morning it doubles. Soon there's enough to pay the rent, buy your best friend a bike, and make it rain money over the whole town. Then prices start climbing, the floor gives way, and your little sister disappears under an avalanche of pennies.

At 5:59 a.m., you're standing over the piggy bank with a hammer. Would you let it double one more time?"""
SOURCES = """The facts behind the story
• A modern U.S. penny weighs 2.50 g, according to the U.S. Mint.
https://www.usmint.gov/learn/coins-and-medals/circulating-coins/penny
• One cent on day 1 becomes $5,368,709.12 on day 30 after 29 doublings (0.01 × 2²⁹).
• Steve H. Hanke and Nicholas Krus, World Hyperinflations. At Germany's October 1923 peak, prices doubled in about 3.7 days.
https://www.cato.org/sites/cato.org/files/pubs/pdf/hanke-krus-hyperinflation-table.pdf#page=1"""
THUMB = """Gemini thumbnail prompt

Use refs_watch/THUMBNAIL_STYLE_REF.png as the visual reference for lighting, framing, facial readability, and the outlined stat banner. Create a new 16:9 YouTube thumbnail at 1920 × 1080 for What If Your Money Doubled Every Day?

Show the answer instantly. Owen, the only character in a saturated royal-blue hoodie, stands halfway up an enormous copper penny mountain with a shiny pink ceramic piggy bank in his hands. A few pennies spill around his white sneakers. Use a low camera angle so the pile fills the lower half and the individual pennies read as cents. On either side, tuck in two shocked friends wearing red and green hoodies. Give each character a glossy black ball head, expressive white eyes with crisp catchlights, open mouth, pink cheeks, navy trousers, and white shoes where visible.

Use bright warm warehouse daylight behind them, golden rim light, jewel-tone clothes, and separated silhouettes with pronounced foreground scale. Keep the background simple enough that faces, piggy bank, and coins read at phone size. Place a black rounded stat banner with a vivid green outline at the top, just like the reference's treatment. Set the only text in bold white and green, exactly “DAY 39”. Keep it away from faces and inside the safe margin. Omit the video-duration badge, logos, title text, and extra statistics."""
SHORT_TEXT = """What If Your Money Doubled Every Day? #Shorts

One lucky penny doubles every morning. By day 39, Owen is standing on a mountain of pennies with a hammer in his hands.

Watch the full story on whatif.lab_daily.
#whatif #animation #shorts"""


def main():
    film = registry()
    starts = {}
    for shot in film.shots:
        starts.setdefault(shot.line["ch"], shot.start//30)
    chapters = "\n".join(
        f"{starts[key]//60}:{starts[key]%60:02} {name}"
        for key, name in zip(starts, CHAPTERS, strict=True)
    )
    try:
        DESTINATION.mkdir(parents=True, exist_ok=True)
        if not os.access(DESTINATION, os.W_OK):
            raise PermissionError(errno.EACCES, "Directory is not writable", DESTINATION)
        destination = DESTINATION
    except OSError as error:
        if error.errno not in (errno.EACCES, errno.EPERM, errno.EROFS):
            raise
        print(f"Desktop package unavailable ({error}). Using out/package.")
        destination = OUT / "package"
        destination.mkdir(exist_ok=True)

    contents = {
        "title.txt": TITLE,
        "description.txt": f"{HOOK}\n\nChapters\n{chapters}\n\n{SOURCES}\n\n#whatif #animation #story",
        "tags.txt": "what if, money doubles every day, penny doubles every day, animated story, "
                    "exponential growth, compound growth, penny challenge, hyperinflation, penny avalanche, piggy bank",
        "thumbnail_prompt.txt": THUMB,
        "short_text.txt": SHORT_TEXT,
    }
    for filename, content in contents.items():
        (destination / filename).write_text(content+"\n", encoding="utf-8")
    for source, filename in (("final.mp4", VIDEO), (SHORT, SHORT)):
        shutil.copyfile(OUT / source, destination / filename)
    print(destination)


if __name__ == "__main__":
    main()
