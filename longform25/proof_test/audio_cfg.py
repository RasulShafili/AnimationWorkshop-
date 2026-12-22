"""Sounds: every shot gets them from its action name (c01_rosie_run, c02_door_shut), length and set.
Gaps: python3 longform25/pipeline/sound_index.py draft longform25/<film>; then CUES["action"] = [("sound", place 0..1, seconds)]."""
import pathlib
import sys

sys.path.append(str(pathlib.Path(__file__).resolve().parents[1] / "pipeline"))
from sound_index import film_audio      # noqa: E402

CUES, BED, BED_FILE, GAINS, BED_LEVEL = film_audio()
CUES["c01_runner_stands_up"] = [("crowd_gasp", .1, 1.2)]
