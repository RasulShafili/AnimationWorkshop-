#!/usr/bin/env python3
"""Build the local Pinewood YouTube package from the final video and real timing."""
import argparse
import json
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
DESTINATION = Path.home() / 'Desktop/YouTube_uzun_videolar/mayor'
TITLE = 'What If You Were Elected Mayor at 12?'
CHAPTERS = (
    'The election nobody saw coming', 'The perks of being mayor',
    'Owen Fest goes viral', 'The bus that never came', 'The cost of a signature',
    'An empty front-row seat', 'A birthday alone', 'The night the river rose',
    'The town rebuilds', 'One write-in vote',
)
TAGS = 'what if, mayor at 12, kid mayor, animated story, what if animation, Pinewood, Owen Fest, election, flood, family, friendship, storytelling'
INTRO = """You ran for mayor on a dare. Your campaign promise? Free pizza. Probably. Then 9,406 people voted for you.

At first, being twelve and in charge of Pinewood means two-hour recess and a waterslide from City Hall to the river. Then a bus route disappears, the river starts rising, and the papers you signed without reading catch up with you.

Would you take the job?"""
SOURCES = """The real facts behind the story
• The Los Angeles Times on Brian Zimmerman, elected at age 11 in Crabb, Texas, in an unofficial 1983 election
https://www.latimes.com/archives/la-xpm-1996-09-26-mn-47843-story.html
• Alaska’s News Source on Stubbs, Talkeetna’s honorary cat mayor for about two decades until 2017
https://www.alaskasnewssource.com/2022/03/01/telling-alaskas-story-talkeetnas-furry-mayors/
• U.S. Geological Survey on rainfall volume, approximately 27,154 gallons per acre-inch
https://www.usgs.gov/water-science-school/science/rain-and-precipitation
• U.S. Army Corps of Engineers flood response manual on properly filled 35–40 lb sandbags and passing lines
https://www.mvp.usace.army.mil/Portals/57/docs/Operations%20Center/USACE%20Flood%20Response%20Manual%202023.pdf#page=21"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=DESTINATION)
    parser.add_argument('--metadata-only', action='store_true')
    args = parser.parse_args()
    timing = json.loads((ROOT / 'out/global.json').read_text())
    starts = {}
    for line in timing['lines']:
        starts.setdefault(line['ch'], int(line['t0']))
    starts['c01'] = 0
    chapter_list = '\n'.join(
        f'{starts[f"c{index:02}"] // 60}:{starts[f"c{index:02}"] % 60:02} {name}'
        for index, name in enumerate(CHAPTERS, 1)
    )
    final = ROOT / 'out/final.mp4'
    if not args.metadata_only and not final.is_file():
        parser.error(f'Final video is missing: {final}')
    destination = args.output
    destination.mkdir(parents=True, exist_ok=True)
    files = {
        'title.txt': TITLE,
        'description.txt': f'{INTRO}\n\nChapters\n{chapter_list}\n\n{SOURCES}\n\n#whatif #animation #story',
        'tags.txt': TAGS,
        'chapters.txt': chapter_list,
        'thumbnail_prompt.txt': (ROOT / 'gemini_thumb_prompt.txt').read_text().rstrip(),
    }
    for name, content in files.items():
        (destination / name).write_text(content + '\n', encoding='utf-8')
    shutil.copyfile(ROOT.parents[1] / 'refs_watch/THUMBNAIL_STYLE_REF.png', destination / 'style_reference.png')
    if not args.metadata_only:
        shutil.copyfile(final, destination / 'what_if_you_were_elected_mayor_at_12.mp4')
    print(destination)


if __name__ == '__main__':
    main()
